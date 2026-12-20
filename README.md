# MedMotion V3 · Blender 4.5 LTS

[下载两套 Blender 工程与示例 · Download the character pack](https://github.com/Dawingwan/MedMotion-Blender/releases/latest/download/MedMotion-V3.zip)　·　[操作手册](Guide.md)　·　[文件校验](SHA256.txt)

Two rigged characters with separate anatomy layers, editable hair motion and a 96-frame demonstration. For animation planning and educational illustration. Anatomical relationships and movement have not been clinically validated.

| 男性 · Male | 女性 · Female |
|:---:|:---:|
| ![男角色](male-Look.png) | ![女角色](female-Look.png) |
| ![男性肌肉](male-Muscles.png) | ![女性肌肉](female-Muscles.png) |

## 从这里开始

1. 在 Releases 的 Assets 中下载 **MedMotion-V3.zip**。GitHub 自动生成的 Source code 压缩包只包含仓库内的文档、预览和辅助脚本。
2. 在 Blender 4.5 LTS 打开 MedMotion3-male.blend 或 MedMotion3-female.blend。按空格播放第 1–96 帧。打开材质预览或按 F12 查看贴图、衣物包边和肤色。无需启用自动运行脚本。
3. 在顶部 Scene 菜单切换 01 Character、02 Anatomy 和 03 Nerve schematic。切换后选同一帧对照。02 提供九个视图层，默认显示浅层肌肉。完整结构位于 01 Anatomy 视图层。

两套角色穿无袖汗衫、运动短裤和运动鞋。皮肤延伸至衣物边缘内侧，胸部与骨盆保留不透明内衬。皮肤颜色取自各自面部，使用微表面纹理、可调青筋遮罩和次表面散射。内部结构简化了材质，保留 V2 结构及三角面。头发采用五组四节骨链，示例已烘焙。修改动作后可执行内置 REBAKE_HAIR.py。

## 模型统计

| 资产 | 男性 | 女性 |
| --- | ---: | ---: |
| 骨架控制及跟随骨合计 | 170 | 170 |
| 图谱条目 | 2,269 | 1,798 |
| 肌肉及筋膜条目 | 490 | 489 |
| 器官及细分条目 | 309 | 264 |
| 血管条目 | 1,029 | 381 |
| 中枢与神经条目 | 146 | 353 |
| 图谱三角面 | 3,746,404 | 3,535,418 |
| 主模型三角面 | 5,062,439 | 4,810,115 |

主模型统计排除视口头发代理和另列的 16 条示意神经路径。以较少面数为基准，两者相差 5.25%。CSV 的 ID 和 P 编号顶点组可用于定位结构。部分名称或结构包含细分区域，条目数不等于独立器官数量。

## 用途和限制

- 两套图谱的血管与神经划分颗粒度不同，条目不能逐一对应。每人约 500 万三角面。预演时请使用默认的长发代理，在大纲中关闭不需要的图层。
- 角色外形与内部图谱的体型、静息姿态不同。两者共享动作控制，不能用于精确皮下定位。部分结构由程序重建，女性图谱部分区域由男性数据适配。皮肤青筋为美术效果，青色周围神经仅示意走向。
- 关节变形、衣料、发丝未做完整碰撞仿真。较大幅度的动作需逐镜检查。呼吸和心跳是示意节律。正式医学内容请交由相应专业人员审校，不用于诊断、手术、测量或治疗决策。
- 人物面部基于参考照片制作，成品含可辨认的肖像纹理。公开下载不代表授予肖像、照片或商用授权。使用者须自行确认相关权利。

## 来源和署名 · Credits

- BodyParts3D, © The Database Center for Life Science licensed under [CC Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). [Source](https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html)
- [Human Reference Atlas](https://humanatlas.io), United Female v1.10, HuBMAP, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- [MakeHuman / MPFB](https://static.makehumancommunity.org) assets, CC0.

图谱经过姿态和比例配准、平滑、局部重建、简化、分组、着色与绑定。传播衍生图谱或相应画面时请保留来源、署名、许可及修改说明。上述许可分别适用于对应素材。
