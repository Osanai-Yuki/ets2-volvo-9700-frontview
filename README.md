# Volvo 9700 DD FrontView

为《欧洲卡车模拟 2》官方 Volvo 9700 DD 的左舵原厂电子后视镜配置，探索增加独立的右前方盲区摄像头和车内显示屏。项目以轻量化、原厂风格和尽量减少对原厂资源的覆盖为目标，保留导航、电子后视镜及其他车辆的功能。

**当前状态 `v0.2.3` 测试版。** 修正 `v0.2.2` 边框网格缺失切线的问题。保留低反光内饰材质和轻度广角变形。新版测试包由本地构建生成在 `dist/`。显示屏占用 `set_glass` 槽位，会替换原厂装饰玻璃件。[复测步骤](docs/mount-prototype.md) · [调查记录](docs/investigation.md)

[下载 v0.2.3 测试包（ZIP）](https://github.com/Osanai-Yuki/ets2-volvo-9700-frontview/releases/download/v0.2.3/v9700fv_mount_prototype.zip) · [全部预发布版本](https://github.com/Osanai-Yuki/ets2-volvo-9700-frontview/releases)

## 项目概况

- 目标：ETS2 1.62、官方 Coaches DLC、Volvo 9700 DD；版本与实际依赖须以本地游戏及资源检查结果为准。
- 计划文件名：`9700dd_frontview.scs`；资源标识前缀：`v9700fv`。
- 首个原型目标：验证右前盲区实时画面，同时确认不会影响原厂电子后视镜。
- 发布渠道：`v0.1.0` 至 `v0.2.1` 各版本已作为 GitHub 预发布上传；Steam Workshop 尚未发布。
- 本目录是项目根目录；方案中另一个建议路径仅供参考，无需迁移。

## 从这里开始

1. 阅读 [项目需求](docs/requirements.md) 和 [开发路线](docs/roadmap.md)。
2. 按 [可行性调查](docs/feasibility.md) 检查本机游戏、官方工具和解包资源，记录证据与不确定项。
3. 用 `powershell -ExecutionPolicy Bypass -File scripts/check-environment.ps1` 检查常用命令是否可在 PATH 中找到。工具不在 PATH 不代表未安装。
4. 将本地解包资料仅放在 `reference/`；不要提交或发布未获授权的原厂资源。实际资源结构应以调查结果为准。
5. 实现原型后，按照 [测试与验收](docs/testing.md) 记录游戏内测试结果。

## 目录

| 目录 | 用途 |
| --- | --- |
| `src/` | MOD 自有源文件；内部游戏资源路径待确认 |
| `assets/` | 原创模型、纹理和源工程 |
| `reference/` | 本地参考和解包资料，不提交 |
| `scripts/` | 开发与检查脚本 |
| `tests/` | 测试记录及辅助文件 |
| `docs/` | 需求、技术调查、路线和验收 |
| `workshop/` | 后续创意工坊发布资料 |
| `dist/` | 本地构建产物，不提交 |

## 许可

本项目原创代码及原创资源采用 [MIT License](LICENSE)。SCS Software 的游戏、DLC 和其他第三方资源不受本项目许可证授权；不得仅因本项目采用 MIT 就复制或再分发这些资源。ETS2、Volvo 及相关名称和标志属于各自权利人。
