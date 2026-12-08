# ComfyUI 生图（测试版）

**测试版 · 暂无正式可用的 QQ 生图功能。** 已在 Windows 秋叶版 ComfyUI 上生成并取回一张 768 × 768 的图片。通过真实 QQ 私聊或群聊提出画图请求，再由同一会话收到图片，这一步仍待验收。

本插件依赖 TelyinCore 与同一 Bot 上的「QQ 连接」。本地工具 `comfyui_generate` 将画面描述交给使用者选择的 ComfyUI 服务与工作流，`qq_send_image` 是 QQ 连接提供的回图工具。

## 下载和安装 ComfyUI（Windows）

本插件支持的唯一生图环境是**秋葉aaaki 发布的 Windows 秋叶版 ComfyUI 整合包**。首次安装请按作者的发布说明下载、解压整合包。已经装好秋叶版的用户可以直接打开包内的绘世启动器，启动 ComfyUI，记下它显示的访问地址。[秋葉aaaki 的整合包发布说明](https://www.bilibili.com/opus/1233418589167419397)

此要求针对运行 ComfyUI 的机器。TelyinCore 可以在同一台 Windows 电脑上运行，也可以从另一台机器连接。模型和工作流由使用者选择。

## Windows 首次部署

安装插件后，打开目标 Bot 的「ComfyUI 生图 → 插件页面 → 首次部署」。即使插件尚未启用、Core 尚未安装 Pillow，也能打开。需要支持 `configPage` 和 `pageBackendApi: 1` 的 Windows Core。文件和目录选择框出现在运行 Core 的交互式 Windows 桌面。

1. 点「重新检查」。页面会显示检查时间和下一步操作。已选整合包尚未启动时，也会调用包内 Python 检查 PyTorch 和 CUDA 设备。页面使用当前配置的本机地址，核对监听进程是否来自带有秋叶作者标记的整合包，读取运行中的 Python、PyTorch 和推理设备，并实际验证 Core 的 Pillow 能读写 PNG。
2. 在「获取秋叶整合包」选择一种方式。「导入本地整合包」支持已解压目录或本地压缩包；「下载秋叶整合包」会打开作者发布页，下载完成后点「下载完成，导入压缩包」，选择文件和目标上级目录。两种方式均仅接入秋叶版整合包。解压需要 7-Zip，页面提供安装入口。下载中断可以在原下载工具中继续。导入会检查目录结构、可用空间和解压结果，失败清理本次暂存内容；已有目录仅在确认是完整布局后复用。作者包由用户从原发布渠道取得，插件未提供发布者签名验证。所需可用空间取决于所选压缩包的展开大小，以及后续模型所需空间。
3. 无论采用哪种方式，都可点「打开绘世启动器选择版本」，在「版本管理」选择自己需要的 ComfyUI 版本并启动。已有安装可以继续使用当前版本。页面读取实际运行的 ComfyUI 版本；整合包版本与 ComfyUI 内核版本分别由各自项目管理。不同版本能否执行所选工作流，以服务接口、节点检查和试图结果为准。
4. 如果提示缺少 Pillow，点「安装图片依赖」。修复使用实际运行 Core 的解释器；缺少 pip 时先用该解释器自带的 ensurepip 补齐。图片依赖仅处理 `Pillow>=11,<13`；它影响使用同一 Core 环境的 Bot。随后重新启用生图插件。首次部署不另装系统 Python、CUDA 或替换显卡驱动。
5. 在「常规配置」保存自己的 API 工作流及提示词、种子、成品节点，或使用下方基础工作流，然后重新检查。通过后可点「生成测试图」，页面显示真实缩略图和本机文件位置。这个按钮会消耗一次推理资源。测试图只保存到本 Bot 的图片发送目录。
6. 启用同一 Bot 的「QQ 连接」和「ComfyUI 生图」，在目标 QQ 会话请 Bot 画一张图并核对回图。操作者页面不会代发消息。

检查、安装和试图的进度保存在本 Bot 插件的 `runtime/setup/`。执行中可重新打开页面查看结果。配置变化后旧自检结果失效，需重新检查才能试图。操作中断后先刷新核对；试图的提交状态不确定时，先查看 ComfyUI 执行历史。

## 安装与连接

1. 先将 Core 更新到 Windows beta.0.5.6.8、Linux beta.0.2.7 或更高版本。在插件市场刷新列表，搜索 `infinity-comfyui`，选择来源为 `AR15MOD3/infinity-comfyui-preview` 的条目并安装。安装后显示「ComfyUI 生图（测试版）」，初始为停用。仅安装时无需启动 ComfyUI、准备模型或登录 QQ。离线时解压源码，在插件管理中从包含 `package.json` 的本机目录安装。
2. 准备在 QQ 使用时，在目标 Bot 上配置并启用随 Core 提供的「QQ 连接」，确认能收到目标私聊或群聊的消息。市场安装生图插件不会代为配置 QQ。
3. 在同一 Bot 的「ComfyUI 生图」配置页填写服务地址，并选用下文的一种工作流。保存后启用插件。基础工作流在生图前查询 ComfyUI 实际可见的 checkpoint。测试 QQ 链路时，可在已配置的会话发起画图请求，再到原会话核对实际收到的图片。
4. TelyinCore 与 ComfyUI 都在 Windows 上时，保留默认服务地址 `http://127.0.0.1:8188`。如果启动器显示其他端口，以实际地址为准。
5. TelyinCore 在 Linux、ComfyUI 在 Windows 时，在生图插件的配置页填入 Linux 可以访问的地址，然后保存。如果 Windows 服务已监听局域网，可填 `http://<Windows 局域网 IP>:8188`。如果只监听回环地址且已有 SSH 登录，可在 Linux 执行下列命令并保持连接，插件地址填 `http://127.0.0.1:18188`。

```bash
ssh -N -L 127.0.0.1:18188:127.0.0.1:8188 用户名@Windows主机
```

## 工作流

新安装默认留空。可使用自己的 API 工作流，或为内置 SD 1.5 工作流选择兼容的 checkpoint。只有一个 checkpoint 时，基础工作流会取该名称；存在多个时由用户选择，Bot 可以通过 `comfyui_models` 查询名称。由 0.1.0 升级且原先依赖默认 Anima 预设的用户，请在「API 工作流」中明确填写 `anima.json`。

可选示例 `anima.json` 使用标准节点，每次生成一张 768 × 768 图片，12 步采样，随机种子。要使用这个示例，在「API 工作流」中填写 `anima.json`，并在 ComfyUI 准备以下三个文件。

| ComfyUI 模型目录 | 文件 |
| --- | --- |
| models/unet | miaomiaoHarem_anima15.safetensors |
| models/text_encoders | qwen_3_06b_base.safetensors |
| models/vae | qwen_image_vae.safetensors |

要沿用自己的采样、LoRA 或尺寸，在 ComfyUI 中先运行工作流，再导出 **API 格式** JSON，将文件放到 TelyinCore 所在机器。在配置页填写「API 工作流」的文件路径、正向提示词位置（如 `6.text`）、随机种子位置（如 `3.seed`，留空保留原值）和成品输出节点 ID（如 `9`）。提示词位置应指向可直接写文本的输入，种子位置应指向整数输入。插件读取指定节点返回的第一张 output 图片。API 调用方式见 [ComfyUI 官方示例](https://github.com/Comfy-Org/ComfyUI/blob/master/script_examples/websockets_api_example.py)。

使用 SD 1.5 checkpoint 时，清空「API 工作流」，填写 ComfyUI 下拉框中模型的完整文件名。配套的基础工作流使用 512 × 512，三个节点位置沿用默认值。

## 部署页面

在 Core 中打开「ComfyUI 生图」。支持一体化页面桥接的 Core 会直接显示「基础配置 / 环境 / 工作流」：分别设置连接、准备本机环境、配置工作流并试图。六个配置字段统一通过宿主 revision 保存，切换页签保留未保存输入；保存失败时保留草稿。旧版 Core 仍从「插件页面」进入同一编辑器。

「环境」内的能力说明只读展示现有 `comfyui_generate` 工具说明，尚未新增独立的环境文本追加接口。插件不会修改 QQ 的环境文件、消息来源前缀、会话范围或主对话历史。

导入本地包与下载均只面向 Windows 秋叶整合包；下载入口打开作者发布页，不自动下载或决定 ComfyUI 版本。版本由你在绘世启动器中选择。

## 运行环境

TelyinCore 需要支持 Infinity API 1、异步工具和当前 Bot 的 QQ 发图目录。已在 Windows（Python 3.11.9）和 Linux（Python 3.14）上使用 TelyinCore beta.0.5.3 系列代码、httpx 0.28.1 和 Pillow 12.3.0 进行集成测试。插件使用 Python 3.11 及以上版本提供的异步超时接口。请在宿主 Python 环境中准备 httpx（>=0.27）和 Pillow（>=11,<13），并启用提供 `qq_send_image` 的 QQ 连接。

推理在 Windows 秋叶整合包启动的 ComfyUI 服务上完成。请按模型发布方的说明和授权准备模型，或使用自己已有的 API 工作流。已配置的服务直接复用现有权重，插件额外下载的权重为 0 字节。新装服务所需磁盘空间取决于模型版本与精度，还应为每次生成的原图和发送副本预留空间。

## 停用、升级与数据

- 在目标 Bot 的插件页停用「ComfyUI 生图」后，宿主撤下绘图工具。ComfyUI 服务由其操作者管理，已经提交的任务仍可在服务端执行历史中核对。
- 插件包名仍为 `infinity-comfyui`。仓库更名后，已安装的用户请先将 Core 更新到支持此次仓库迁移的版本，再从插件市场或插件版本页更新。保留原安装目录与 Bot 配置，升级前等待绘图任务结束并备份自定义工作流。
- 插件程序由所有 Bot 共用，卸载会先在各档案停用该插件。安装完成后按原先需要重新启用，不会自动恢复所有 Bot 的启用状态。自定义工作流请存放在插件安装目录之外。
- 0.2.4 的配置与部署页都包含在插件内；去掉外层「常规配置 / 插件页面」需要 Core 同时支持一体化页面桥接。旧版 Core 可在「插件页面」中使用三个内层页签，不会仅因升级插件而改变 Core 外层界面。
- 使用档案隔离的宿主将配置保存在当前 Bot 的 Infinity 插件目录，QQ 发送副本保存在该 Bot 的 `infinity/plugins/core-infinity-qq/runtime/media/outbox/`。旧式宿主使用插件目录的 `config.json` 和 Core 的 `data/media/outbox/`。升级旧式安装前须单独备份该配置文件。
- 原图在 ComfyUI 的输出目录中。卸载插件会移除共享安装副本；已配置的模型、ComfyUI 原图和 QQ outbox 的现有图片由各自的操作者管理。

## 运行与排查

- 排队和生成最多等待五分钟。已取得任务编号时，取图错误会附上该编号，可以在 ComfyUI 执行历史核对。服务端可能在等待超时后继续生成。
- ComfyUI 的原图按工作流的 SaveImage 配置保存。用于发送的副本按 QQ 图片策略处理，写入当前 Bot 的 QQ outbox。普通 HTTP 地址即可跨机取图，双方无需共享文件夹。
- 如果启用时提示缺少 Pillow，在运行 Core 的 Python 环境中准备该依赖。例如在 Windows 的 Core 源码目录使用 PowerShell 执行 `.\.venv\Scripts\python.exe -m pip install "Pillow>=11,<13"`，然后重新启用。
- 模型拒绝加载时，检查对应文件是否能在 ComfyUI 节点的下拉框选到。生图已完成但 QQ 未返回消息编号时，先检查原会话的发送权限和 QQ 连接状态。


## 测试与反馈

使用 TelyinCore 的 Python 环境，在本仓库根目录将 `PYTHONPATH` 指向宿主的 `core` 源码目录，然后运行 `python -m pytest tests`。测试在临时 Bot 档案中运行，使用真实插件装载器与 QQ 插件，ComfyUI 和 OneBot 的网络响应由测试提供。回归测试覆盖私聊与群聊回执、配置保存与冲突、重载、Bot 隔离、取消、超时和失败处理。另已在 Windows 秋叶版 ComfyUI 0.31.1、RTX 5070 上通过真实首次部署动作安装 Pillow 12.3.0，使用自带 Anima 示例生成并取回 768 × 768 的测试图。真实 QQ 收图需在目标会话单独验收。

本项目是独立开发的 TelyinCore 附属插件，运行时依赖宿主提供的工具与发图能力。仓库仅分发插件源码、工作流参数、文档与测试。TelyinCore、QQ 连接、ComfyUI、依赖及模型各自适用其授权。本插件由 AR15MOD3 发布与维护，借助 Codex 开发。反馈时请提供插件与宿主版本、复现步骤和已脱敏的错误信息。[提交问题](https://github.com/AR15MOD3/infinity-comfyui/issues)

## 许可证

本插件以 MIT 许可证发布，可用于商业项目。复制或再分发时须保留版权声明和许可声明。[许可证全文](LICENSE)
