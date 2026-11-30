<div align="center">

# Mudaqqiq · مدقّق

**ChatGPT Work 的动态 AI 伙伴**

<img src="../../mudaqqiq-idle-preview.gif" alt="待机" width="240">

[下载 V2 精灵图](https://raw.githubusercontent.com/abinadwan/mudaqqiq-pet/main/mudaqqiq-v2.png)

[English](../../README.md) · [العربية](./README.ar.md) · **简体中文** · [Español](./README.es.md) · [Français](./README.fr.md) · [Deutsch](./README.de.md) · [Português](./README.pt.md) · [Русский](./README.ru.md) · [日本語](./README.ja.md) · [한국어](./README.ko.md) · [हिन्दी](./README.hi.md) · [Türkçe](./README.tr.md) · [Bahasa Indonesia](./README.id.md)

</div>

## 简介

Mudaqqiq 是专为 ChatGPT Work 设计的自定义动态宠物，灵感来自精准、好奇心和对细节的关注。它是视觉伙伴，并非独立的 AI 模型、插件或任务执行引擎。

| 规格 | 数值 |
| --- | --- |
| 精灵图版本 | V2 |
| 格式 | 透明 PNG |
| 尺寸 | 1536 × 2288 像素 |
| 文件大小 | 3,117,916 字节（约 2.97 MiB） |
| 动画状态 | 9 |
| 视线方向 | 16 |

## 安装

### 网页版 ChatGPT Work

1. [mudaqqiq-v2.png](https://raw.githubusercontent.com/abinadwan/mudaqqiq-pet/main/mudaqqiq-v2.png) — 下载原始 PNG，不要调整尺寸或转换格式。
2. [ChatGPT](https://chatgpt.com/) — 打开 ChatGPT 并登录。
3. 进入下方所示的设置。 **Settings → Personalization → Pet → Select pet → Upload pet**.
4. 在上传窗口中填写名称 Mudaqqiq、下方的可选描述，并选择精灵图文件。

   - **Pet name:** Mudaqqiq
   - **Pet description (optional):** Mudaqqiq 是一个以精准、好奇心和细节为灵感的动态 AI 伙伴，由 ABINADWAN 为 ChatGPT Work 设计，包含九种动画状态和十六个视线方向。
   - **Sprite sheet:** `mudaqqiq-v2.png`

5. 点击 Upload，然后在宠物选择器中选中 Mudaqqiq。
6. 打开支持宠物的 Work 对话即可查看。

> 兼容性：本项目观察到的上传窗口支持透明 PNG 或 WebP，尺寸为 1536 × 1872（V1）或 1536 × 2288（V2），最大 20 MiB。部分官方网页文档版本仅列出 V1。请确认你的上传窗口明确支持 V2，否则可能拒绝此文件；不要随意缩放。可用性取决于账户、工作区和界面。此处尚未独立验证安装成功。

上传宠物无需解压 ZIP、编写代码或安装插件。

### ChatGPT 桌面应用

本项目推荐桌面端使用本地安装。维护者已确认 Windows 本地加载成功；新安装脚本采用相同方式。尚未测试 macOS 应用中的加载。下载并审查对应脚本，在下载目录打开 PowerShell 或终端，执行相应命令。重启应用，在 Settings → Pets（如可用）中选择 Mudaqqiq，然后使用 /pet。不会覆盖现有宠物。网页版与桌面端可能不同步。

- [Windows 安装脚本](../../scripts/install-windows.ps1) — `.\install-windows.ps1`
- [macOS 安装脚本](../../scripts/install-macos.sh) — `bash ./install-macos.sh`

[详细安装与故障排查](../../docs/installation.md) · [OpenAI Pets](https://learn.chatgpt.com/docs/pets)

## 预览

| 动作 | 待机 |
| --- | --- |
| <img src="../../mudaqqiq-motion.gif" alt="动作" width="320"> | <img src="../../mudaqqiq-idle-preview.gif" alt="待机" width="160"> |

- [动画帧总览](../../mudaqqiq-contact-sheet.png)
- [十六个视线方向](../../mudaqqiq-directions.png)
- [静态帧](../../mudaqqiq-stills.png)
- [完整 V2 精灵图](../../mudaqqiq-v2.png)

## 项目文件

七个原始压缩包已解压为可浏览的目录，原始 ZIP 仍可下载。归档包含最终素材、源图、生成提示词、提取帧、预览和验证报告。

| 部分 | 浏览解压文件 | 原始压缩包 |
| --- | --- | --- |
| 1 | [浏览](../../extracted/mudaqqiq-project-01/) | [ZIP](../../mudaqqiq-project-01.zip) |
| 2 | [浏览](../../extracted/mudaqqiq-project-02/) | [ZIP](../../mudaqqiq-project-02.zip) |
| 3 | [浏览](../../extracted/mudaqqiq-project-03/) | [ZIP](../../mudaqqiq-project-03.zip) |
| 4 | [浏览](../../extracted/mudaqqiq-project-04/) | [ZIP](../../mudaqqiq-project-04.zip) |
| 5 | [浏览](../../extracted/mudaqqiq-project-05/) | [ZIP](../../mudaqqiq-project-05.zip) |
| 6 | [浏览](../../extracted/mudaqqiq-project-06/) | [ZIP](../../mudaqqiq-project-06.zip) |
| 7 | [浏览](../../extracted/mudaqqiq-project-07/) | [ZIP](../../mudaqqiq-project-07.zip) |

## 质量与验证

[本地质量报告](../../mudaqqiq-quality.json)

报告记录验证成功，无错误，但存在视线过渡和透明度相关警告。下方是已验证精灵图的 SHA-256。报告不保证所有 ChatGPT 客户端均能接受该文件。

```text
88d37e41fc4d77cc957d77679b05da3fc44a14b9fc2f02c3c338b454b3ff7aee
```

## 开发与验证

使用 Python 3 在仓库根目录运行以下只读检查。它们验证发布的 PNG、校验和、透明像素、布局元数据及七个压缩包与解压副本的匹配情况。不重现历史视觉质量检查，也不测试实际安装。

```sh
python3 -m unittest discover -s tests -v
python3 scripts/validate_project.py
```

[架构](../../ARCHITECTURE.md) · [变更日志](../../CHANGELOG.md) · [贡献指南](../../CONTRIBUTING.md) · [无障碍](../../ACCESSIBILITY.md) · [安全](../../SECURITY.md) · [发布清单](../../docs/release-checklist.md)

## 许可

原创软件采用 MIT 许可；创作者有权许可的原创美术素材采用 CC BY 4.0。请查看许可与署名说明了解范围及第三方材料例外。 [许可与署名](../../LICENSING.md).

## 故障排查

| 问题 | 检查事项 |
| --- | --- |
| 上传被拒绝 | 确认支持 V2、原始尺寸、PNG 格式及 20 MiB 限制。 |
| 没有宠物选项 | 确认账户和工作区支持 Pets 与 Work。 |
| 看不到动画 | 打开支持的 Work 对话；桌面端唤醒宠物并检查减少动态效果设置。 |
| 下载了错误文件 | 下载原始精灵图，而不是 GIF 预览或 ZIP。 |

## 致谢

创作者 [ABINADWAN](https://github.com/abinadwan).

独立自定义宠物项目，并非 OpenAI 官方产品。

[官方宠物指南](https://learn.chatgpt.com/docs/pets) · [报告问题](https://github.com/abinadwan/mudaqqiq-pet/issues)
