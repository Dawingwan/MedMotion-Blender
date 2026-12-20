# MedMotion | Blender 4.5 LTS

V3 运动装版 · 进入顶部 Scene → 02 Anatomy → View Layer → 00 Superficial muscles。按数字键盘 0 看相机，Z 选择材质预览或渲染，F12 为正式渲染。按空格播放 96 帧示例。第 1 帧是原生解剖站姿，第 32 帧对照抬臂转身。

01 Character 保留穿衣模型、脸和头发。02 Anatomy 用图谱站姿。一个控制骨架里有两套静息骨链，Atlas 骨集合为约束跟随层，默认隐藏。直接给原来的角色控制骨打关键帧即可同步带动内部。身体长度和手臂静止角度不同，切换场景并检查同一帧，不要把两种姿态当成完全重合的皮下切面。人物中的内部集合默认排除。
02 Anatomy | 00 肌肉展示保留骨架和眼部，默认移开筋膜、腹直肌前鞘及脏器遮挡。01 Anatomy 含全部原图谱层，可单独切换。02 骨骼，03 单看肌肉和眼部，04 器官，05 循环，06 中枢与神经，07 深部器官，08 主要血管和中枢。细分支、筋膜和覆盖组织是可单独开启的子集合。选其他视图层出图须在 View Layer 属性开启该层的 Use for Rendering，关闭 00 的相同选项。对象保留 P 编号顶点组。
03 青色为另外补充的神经走向示意，渲染附图例。不能由此推断完整周围神经解剖。

## 外观
男女均为无袖汗衫、运动短裤和运动鞋。Tank 和 Shorts 是独立衣物。面部和肢体使用匹配肤色的纹理及次表面散射。皮肤延伸到衣料下方，胸部及骨盆保留不透明内衬。Arms and shoulders 和 Legs 的材质节点 Vein strength 第二个数值控制青筋，0 关闭。透光由 Principled BSDF 的 Subsurface Weight 与 Scale 调节。青筋为美术绘制的色调示意，不对应内部血管。内部结构使用哑光分色，肌腱另加浅色区分。

## 动画
按空格播放 1–96 帧示例。第 1 帧为中立姿势。时间轴上方切换到 Action Editor，可以保留、复制或取消关联 DEMO 再创建自己的动作。场景各自保存帧号，切换后请跳到同一帧对照。两个人物分别在两个文件中，主控同名，但体型不同，交换动作要校正手脚接触。
选中 MM_MALE 或 MM_FEMALE，Ctrl+Tab 进入 Pose Mode。骨架数据属性 → 视口显示 → 在前面，显示被模型遮住的骨骼。用骨骼集合显示 Fingers、Hair、Viscera 和 IK。材质预览或渲染才能看到完整贴图。相机有 Full body、Close up、Thorax，可在场景属性中切换。
身体默认 FK，用 R 旋转，Root 用 G 平移。选 lowerarm 或 calf，在骨骼约束中把 IK 的 Influence 调为 1，用 G 移动 IK_Hand 或 IK_Foot。切换前先对齐手脚目标，未实现自动吸附和自动脚锁。
面部用 G 微移 BrowInner、BrowOuter、Cheek、MouthCorner、LipUpper、LipLower、NoseWing。用 R 转动 Eye 和 Jaw。Blink.L / Blink.R 和 Pucker 用 G Y Y 沿局部 Y 下移 0 到 0.010 米，驱动闭眼和嘟嘴。按 I 插入关键帧。嘴唇为肖像表面，适合克制表情，不含完整口腔发音系统。
Viscera 集合中 Heart、Lung.L、Lung.R 可用 S 轻微缩放，Diaphragm 可用 G Z 沿上下方向移动。示例是示意节律，不是生理仿真。
男女默认视口使用 Long hair | PREVIEW（约六分之一发束，已绑定），正式渲染使用 Long hair 全部发束。要在视口看完整版，用大纲眼睛开关隐藏 PREVIEW，显示 Long hair。不要对完整版禁用渲染相机。
男女头发根部跟头部骨骼，发尾分五束、每束四节，也混合部分胸背权重。动作变化后需要更新惯性。选人物骨架，切换到 Scripting，打开内置 REBAKE_HAIR.py，设好起止帧，再按 Alt+P。脚本会复制当前动作，重算 Hair_ 骨旋转，保留原动作。脚本读取当前场景的起止帧和帧率，仅覆盖副本中 Hair_ 开头骨骼的旋转曲线。先在骨架对象自定义属性设置 Hair strength、Hair stiffness、Hair damping。大幅度动作可能与肩背穿插，可手调 Hair 骨。无需启用全局自动运行脚本。
短裤有腿部权重，不含布料碰撞。大跨步、深蹲和大幅抬手需手调。动画卡顿时先在大纲中关闭发丝或不需要的系统。

## 医学内容
在 02 场景中可按系统隐藏或显示集合。默认仅 00 参与渲染。也可在 01 层直接用大纲的相机开关控制各系统。选中某个网格，进入编辑模式，取消选择，在顶点组中查找 P 开头的名称并点 Select 可选中原结构，必要时用 P → Selection 分离，建议先备份。
结构索引内置为 Structure index.tsv，也提供 CSV。Source flag 是上游标记，0 为原图谱来源，1 为重建，2 为从男性适配，3 为女性形体修改。所有结构另经过姿态和比例配准。示意神经使用 5，不算在原图谱总数中。名字、ID 和侧别沿用图谱，可能有重复或错误。
内部和人物不是同一人的扫描。模型用于医学动画设计、预演和教学示意，未做临床解剖校验。软组织为权重形变，关节附近、血管、牙列、器官边界可能交叉或分离。器官的缩放不会模拟血液流动。用于正式医学内容前必须由相应专业人员审核。

## 署名
BodyParts3D, © The Database Center for Life Science licensed under CC Attribution 4.0 International. https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html
Human Reference Atlas, United Female v1.10, HuBMAP, CC BY 4.0. https://humanatlas.io
https://creativecommons.org/licenses/by/4.0/
MakeHuman / MPFB assets, CC0. https://static.makehumancommunity.org
图谱经过简化、平滑、部分重建、姿态配准、分组、着色与绑定。传播图谱或衍生画面请保留署名和修改说明。人物肖像来自用户提供的图片，发布前请确认肖像和图像授权。
