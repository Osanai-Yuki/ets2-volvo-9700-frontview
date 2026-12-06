# 开发脚本

运行 `powershell -ExecutionPolicy Bypass -File scripts/check-environment.ps1` 可查看常用工具是否能通过 PATH 找到。结果仅用于提示，不会修改游戏或安装软件；SCS 工具可能未加入 PATH，需要手动检查。

运行 `powershell -NoProfile -File scripts/stage-front-feed-probe.ps1` 可构建前镜诊断包，并将其放入项目内的隔离测试目录。脚本会输出对应的 ETS2 启动参数。[实验步骤](../docs/experiment-plan.md)
