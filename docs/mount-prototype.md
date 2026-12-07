# 右前补盲独立屏

实机反馈的目标位置是原厂右电子镜正下方的红框。原型使用独立黑色横屏，给原厂右电子镜保留完整显示面积。屏幕位置沿用此前实机截图确认的坐标，主要覆盖右前方近地和路缘。

## 安装与观察

1. 在 MOD 管理器启用 **沃尔沃 9700 DD 右前补盲 | Volvo 9700 DD FrontView**。如果启用过本地版或早期诊断包，切换时先停用旧包。
2. 确认车辆使用官方 Volvo 9700 DD 左舵和原厂 **Mirrors → Factory Camera Mirrors**。本 MOD 的配件只在已安装该原厂电子镜时出现。
3. 在配件改装中找到新的 **FrontView Right-Front Camera** 条目并应用配置。它不会出现在 Mirrors 改装点里，也不会替换原厂电子镜选项。上一版装过的 `cup_holder` 槽配件需要先移除。安装摄像头会通过 `overrides[]` 自动装上显示屏，显示屏占用 `set_glass` 槽位。
4. 回到驾驶室加电。在原厂右电子镜下方确认新横屏位置和间隙，检查原厂四路电子镜及导航是否正常。
5. 在 `v0.2.4` 中，从驾驶位和斜侧对比新屏与上方原厂右电子镜的朝向。在正常视角、转动视角和中键临时放大时观察新屏左缘，并用车道线确认画面边缘连续。更新时先退出游戏，再用同名 ZIP 覆盖。完整项目见 [测试与验收](testing.md)。
6. 验证结束后，在原测试档移除该配件并保存，再禁用 MOD。

## 实现状态

两个配件，各自使用确定可用的槽位：

- `v9700fv.volvo.9700_23.flag_r`（`accessory_addon_data`）：外视模型 `/vehicle/bus/v9700fv/camera.pmd` 使用车厢右前顶角定位点，壳体位于挡风玻璃侧缘。数字镜头 `cam_f` 单独设在车头前方，朝内偏转 17° 并下俯 82°。镜面定位点 `cam_m_f` 与新屏平面对齐。`overrides[]` 自动安装显示屏，`suitable_for[]` 限定为原厂电子镜配置。
- `v9700fv.volvo.9700_23.set_glass`（`accessory_addon_int_ui_data`）：原厂右电子镜正下方的横屏由 `vehicle_interior` 供电。UI 直接采样 `front_1x1_ui.mat`，输出到原创的 512 × 256 可绘制纹理。显示面网格负责水平校正和轻度桶形变形，边框材质引用原厂内饰的粗纹塑料和柔化反射。

关键约束：配件的 `interior_model` 由**内饰模型** `standard_143d6_int.pmd` 的定位点决定，`exterior_model` 由车厢模型 `cab_143d6.pmd` 的定位点决定。因此不能用只存在于车厢模型的 `flag_r` 挂内视屏（v0.0.4 失败原因），也不要用从未被原厂使用过的槽位名（v0.0.5 的 `cup_holder` 在菜单里不出现）。

原厂 `mirror` 槽和 `int_display` 槽不被覆盖。代价是显示屏占用 `set_glass` 槽位，会替换原厂装饰玻璃件。四路画面黑屏的原因见 [调查记录](investigation.md)。

## 如何判读

| 观察结果 | 排查方向 |
| --- | --- |
| 全屏实时 | 用带文字的路标检查左右方向，并观察自车占比和右前近地视野 |
| 放大后出现黑屏或镜面占位图 | 记录占位字样、新屏是否完整在视野内，以及松开中键时实时画面是否恢复 |
| 正常驾驶时持续黑屏 | 核对活动版本、摄像头和显示屏是否已选装，并检查日志中的材质与模型加载错误 |
| 可见实时画面但车体破面 | 分辨是 Volvo 自车还是前方车辆，记录距离、裁切所在区域和内外视角 |

## 构建

运行 `python scripts/build-mount-prototype.py <SCS Conversion Tools 2.21目录>` 生成 `dist/v9700fv_mount_prototype.zip`。构建在项目的 `reference/prototype-builds/` 内创建转换目录，仅归档原创定义、模型、材质和纹理。构建依赖 [SCS Conversion Tools](https://modding.scssoft.com/wiki/Documentation/Tools/Conversion_Tools)。
