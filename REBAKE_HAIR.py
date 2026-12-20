# DeepSeek draft, reviewed: remove spurious twist from pure vertical travel and filter acceleration.
import math
def strand_sway(points, angles, fps=24, stiffness=1.0, damping=.75, strength=1.):
    if fps<=0: raise ValueError("fps must be positive")
    n = min(len(points), len(angles))
    if not n: return []
    dt = 1.0 / fps
    uy = [angles[0]]
    for a in angles[1:n]:
        d = (a - uy[-1] + math.pi) % (2 * math.pi) - math.pi
        uy.append(uy[-1] + d)
    w = 2 * math.pi * math.sqrt(max(stiffness, 1e-9))
    z = min(max(damping, 0.0), 0.999999)
    wd = w * math.sqrt(1 - z * z); al = z * w
    e = math.exp(-al * dt); c = math.cos(wd * dt); s = math.sin(wd * dt)
    x = [0.0, 0.0, 0.0]; v = [0.0, 0.0, 0.0]; out = []
    filt=[0.0]*3
    for i in range(n):
        a = [0.0, 0.0, 0.0]; ay = 0.0
        if 0 < i < n - 1:
            a = [(points[i+1][j] - 2 * points[i][j] + points[i-1][j]) / (dt * dt) for j in range(3)]
            ay = (uy[i+1] - 2 * uy[i] + uy[i-1]) / (dt * dt)
        tar = [max(-.27, min(.27, -strength * .05 * a[j])) for j in range(3)]
        tar[2] = max(-.27, min(.27, -strength * .007 * ay))
        for j in range(3):
            filt[j] += (tar[j]-filt[j])*(1-math.exp(-40*dt))
            tar[j]=filt[j]
            y = x[j] - tar[j]
            x[j] = tar[j] + e * (y * c + (v[j] + al * y) / wd * s)
            v[j] = e * (v[j] * c - (al * v[j] + w * w * y) / wd * s)
        out.append(tuple(max(-.27, min(.27, q)) for q in x))
    return out

# Select the character rig, then run this Text in Blender after animating the body.
# Operates ONLY on Hair_* local rotation curves. By default it preserves the old action.
import bpy,math
from mathutils import Vector
def bake_sway(rig,scene,copy_action=True):
    first=scene.frame_start;last=scene.frame_end;now=scene.frame_current
    if last<=first:raise ValueError("Select a frame range")
    if not rig or rig.type!='ARMATURE' or 'Hair_0_0' not in rig.pose.bones:raise ValueError('Select the character rig')
    if rig.animation_data is None or rig.animation_data.action is None:raise ValueError('Create the body animation first')
    if copy_action:
        prev=rig.animation_data.action;prev.use_fake_user=True
        rig.animation_data.action=prev.copy();rig.animation_data.action.name=prev.name+' + Hair'
    action=rig.animation_data.action
    for fc in list(action.fcurves):
        if fc.data_path.startswith('pose.bones["Hair_') and fc.data_path.endswith('rotation_euler'):action.fcurves.remove(fc)
    pb=rig.pose.bones
    for p in pb:
        if p.name.startswith('Hair_'):p.rotation_mode='XYZ';p.rotation_euler=(0,0,0)
    P=[];A=[];bases=[]
    try:
        for fr in range(first,last+1):
            scene.frame_set(fr)
            m=rig.matrix_world @ pb['head'].matrix
            p=m @ Vector((0,.048,.072))
            f=m.to_3x3() @ Vector((0,0,1))
            P.append(tuple(p));A.append(math.atan2(f.x,-f.y))
            bases.append((rig.matrix_world @ pb['head'].matrix @ pb['head'].bone.matrix_local.inverted()).to_3x3().normalized().transposed())
        fps=scene.render.fps/scene.render.fps_base
        for k in range(4):
            swings=strand_sway(P,A,fps,rig.get('Hair stiffness',3.1)/(1+.36*k),rig.get('Hair damping',.73),rig.get('Hair strength',1.))
            for j in range(5):
                p=pb['Hair_%d_%d'%(j,k)]
                rest=p.bone.matrix_local.to_3x3().normalized().transposed()
                for i,basis in enumerate(bases):
                    x,y,z=swings[max(0,i-k-(1 if j in (0,4) else 0))]
                    rv=rest @ (basis @ Vector((y,-x,z)))
                    p.rotation_euler=rv*((.69-.07*k)*(1+.04*(j-2)))
                    p.keyframe_insert('rotation_euler',frame=i+first,group=p.name)
        print('Baked five four-bone chains,',last-first+1,'samples,',action.name)
    finally:scene.frame_set(now)
if __name__=='__main__':bake_sway(bpy.context.active_object,bpy.context.scene)
