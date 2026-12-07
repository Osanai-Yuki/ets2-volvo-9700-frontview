# 沃尔沃 9700 DD 右前补盲 | Volvo 9700 DD FrontView

为《欧洲卡车模拟 2》官方 Volvo 9700 DD 的左舵原厂电子后视镜配置，探索增加独立的右前方盲区摄像头和车内显示屏。项目以轻量化、原厂风格和尽量减少对原厂资源的覆盖为目标，保留导航、电子后视镜及其他车辆的功能。

**当前版本 `v0.2.4`。** 调整前视画面边缘采样以处理左侧绿线，并按原厂右电子镜屏对齐新屏朝向。显示屏占用 `set_glass` 槽位，会替换原厂装饰玻璃件。[复测步骤](docs/mount-prototype.md) · [调查记录](docs/investigation.md)

[Steam 创意工坊](https://steamcommunity.com/sharedfiles/filedetails/?id=3852224944) · [GitHub 预发布](https://github.com/Osanai-Yuki/ets2-volvo-9700-frontview/releases) · [工坊发布资料](workshop/README.md)

## 项目概况

- 目标：ETS2 1.62、官方 Coaches DLC、Volvo 9700 DD；版本与实际依赖须以本地游戏及资源检查结果为准。
- ZIP 包 `v9700fv_mount_prototype.zip`，工坊版本目录 `v9700fv_mount_prototype`，资源前缀 `v9700fv`。
- 已在常规视角观察到独立的右前实时画面。开发测试使用 ETS2 1.62.3.3，临时放大时可能显示镜面占位图。

## 从这里开始

1. 按 [安装与测试](docs/mount-prototype.md) 配置车辆并安装补盲摄像头。
2. 本地构建和工坊打包见 [开发脚本](scripts/README.md)。解包资料保存在 `reference/`。
3. 按 [测试与验收](docs/testing.md) 记录版本、车辆配置和游戏内结果。

## 目录

| 目录 | 用途 |
| --- | --- |
| `src/` | MOD 元数据、配件和屏幕 UI 定义 |
| `assets/` | 原创模型、纹理和源工程 |
| `reference/` | 本地参考和解包资料，不提交 |
| `scripts/` | 开发与检查脚本 |
| `tests/` | 测试记录及辅助文件 |
| `docs/` | 需求、技术调查、路线和验收 |
| `workshop/` | 创意工坊文案、封面和上传说明 |
| `dist/` | 本地构建产物，不提交 |

## 许可

本项目原创代码及原创资源采用 [MIT License](LICENSE)。SCS Software 的游戏、DLC 和其他第三方资源不受本项目许可证授权；不得仅因本项目采用 MIT 就复制或再分发这些资源。ETS2、Volvo 及相关名称和标志属于各自权利人。
