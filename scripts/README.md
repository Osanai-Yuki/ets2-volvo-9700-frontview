# 开发脚本

运行 `powershell -ExecutionPolicy Bypass -File scripts/check-environment.ps1` 可查看常用工具是否能通过 PATH 找到。结果仅用于提示，不会修改游戏或安装软件；SCS 工具可能未加入 PATH，需要手动检查。

构建本地安装包：`python scripts/build-mount-prototype.py <SCS Conversion Tools 2.21 目录>`。

生成工坊上传目录：`python scripts/build-workshop-package.py`。它读取当前本地 ZIP 中的版本与兼容范围，并通过 FFmpeg 导出工坊封面和游戏内图标。[工坊准备与上传](../workshop/README.md)

`stage-front-feed-probe.ps1` 保留供复现早期诊断，见 [历史实验记录](../docs/experiment-plan.md)。
