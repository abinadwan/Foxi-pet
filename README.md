<div align="center">

# Foxi · فوكسي

**Your curious little fox companion for ChatGPT Work**

ثعلبك الصغير الفضولي ورفيقك المتحرك في ChatGPT Work

<img src="./mudaqqiq-idle-preview.gif" alt="Foxi idle animation" width="240">

[![Download Sprite V2](https://img.shields.io/badge/Download-Sprite%20V2-2563eb?style=for-the-badge&logo=github)](https://raw.githubusercontent.com/abinadwan/Foxi-pet/main/foxi-v2.png)

**English** · [العربية](./docs/readme/README.ar.md) · [简体中文](./docs/readme/README.zh-CN.md) · [Español](./docs/readme/README.es.md) · [Français](./docs/readme/README.fr.md) · [Deutsch](./docs/readme/README.de.md) · [Português](./docs/readme/README.pt.md) · [Русский](./docs/readme/README.ru.md) · [日本語](./docs/readme/README.ja.md) · [한국어](./docs/readme/README.ko.md) · [हिन्दी](./docs/readme/README.hi.md) · [Türkçe](./docs/readme/README.tr.md) · [Bahasa Indonesia](./docs/readme/README.id.md)

[English installation](#installation) · [طريقة التثبيت بالعربي](#arabic-installation) · [Project files](#project-files)

</div>

## About

Foxi is a curious little animated fox companion for ChatGPT Work, with nine animation states and sixteen look directions. It is a visual companion, not a separate AI model, plugin, or task-execution engine.

| Specification | Value |
| --- | --- |
| Sprite version | V2 |
| Format | Transparent PNG |
| Dimensions | 1536 × 2288 px |
| File size | 3,117,916 bytes (approximately 2.97 MiB) |
| Animation states | 9 |
| Look directions | 16 |

## Installation

### ChatGPT Work on the web

1. [Download foxi-v2.png](https://raw.githubusercontent.com/abinadwan/Foxi-pet/main/foxi-v2.png). Save the original PNG without resizing or converting it.
2. Open [ChatGPT](https://chatgpt.com/) and sign in.
3. Go to **Settings → Personalization → Pet → Select pet → Upload pet**.
4. Fill in the upload dialog:

   | Field | Value |
   | --- | --- |
   | Pet name | Foxi |
   | Pet description (optional) | Foxi is a playful animated fox companion for ChatGPT Work, created by ABINADWAN, with nine animation states and sixteen look directions. |
   | Sprite sheet | `foxi-v2.png` |

5. Click **Upload**, then select Foxi in the pet picker.
6. Open a supported Work chat to see the pet.

> **Compatibility:** The upload dialog observed during this project accepts transparent PNG or WebP files at 1536 × 1872 (V1) or 1536 × 2288 (V2), up to 20 MiB. Some versions of the official web documentation list V1 only. Check that your own upload dialog explicitly supports V2. If it does not, this V2 file may be rejected; do not resize it arbitrarily. Availability depends on your account, workspace, and interface. A fresh web upload has not been independently verified; Windows local loading is documented separately below.

No ZIP extraction, coding, or plugin installation is required to upload the pet.

### ChatGPT desktop app

Local installation is recommended for desktop. The maintainer confirmed Windows local loading; the new installers use the same approach. macOS app loading is not yet tested. Download and review your system's script, open PowerShell or Terminal in the download folder and run the appropriate command. Restart the app, select Foxi under Settings → Pets if available, then use /pet. Existing pets are not overwritten. Web and desktop installations may not sync.

- [Windows installer](./scripts/install-windows.ps1) — `.\install-windows.ps1`
- [macOS installer](./scripts/install-macos.sh) — `bash ./install-macos.sh`

[Detailed installation and troubleshooting](./docs/installation.md) · [OpenAI Pets](https://learn.chatgpt.com/docs/pets)

<a id="arabic-installation"></a>

## طريقة التثبيت بالعربي

<div dir="rtl">

1. حمّل [ملف الشخصية الأصلي foxi-v2.png](https://raw.githubusercontent.com/abinadwan/Foxi-pet/main/foxi-v2.png) واحفظه دون تغيير أبعاده.
2. افتح [ChatGPT](https://chatgpt.com/) وسجّل الدخول.
3. من الإعدادات، اختر التخصيص ثم Pet ثم Select pet ثم Upload pet.
4. اكتب اسم الشخصية **Foxi** أو **فوكسي**.
5. أضف الوصف الاختياري التالي: «فوكسي ثعلب متحرك مرح ورفيق بصري لوضع Work. يضم تسع حالات حركة وستة عشر اتجاهًا للنظر، من تصميم ABINADWAN».
6. في خانة Sprite sheet اختر ملف `foxi-v2.png`.
7. اضغط Upload ثم اختر الشخصية وافتح محادثة Work مدعومة.

**ملاحظة التوافق:** تأكد من أن نافذة الرفع تدعم V2 بأبعاد 1536 × 2288 بكسل. الحد الأقصى الظاهر في نافذة الرفع هو 20 MiB. بعض الواجهات قد تدعم V1 فقط. لا تحتاج إلى تحميل الأرشيفات أو فك ضغطها لتثبيت الشخصية.

التثبيت المحلي هو الطريقة الموصى بها لسطح المكتب. أكد صاحب المشروع نجاح التحميل محليًا على Windows؛ والمثبتات الجديدة تعتمد الطريقة نفسها. لم يُختبر تحميل الشخصية داخل تطبيق macOS بعد. حمّل سكربت نظامك وراجعه، وافتح PowerShell أو Terminal في مجلد التنزيل، ونفّذ الأمر المناسب. أعد تشغيل التطبيق واختر Foxi من Settings → Pets إن توفر، ثم استخدم /pet. لا تُستبدل الشخصيات الحالية. قد لا تتزامن نسختا الويب وسطح المكتب. [تفاصيل التثبيت واستكشاف الأخطاء](./docs/readme/README.ar.md).

</div>

## Previews

| Motion | Idle |
| --- | --- |
| <img src="./mudaqqiq-motion.gif" alt="Motion preview" width="320"> | <img src="./mudaqqiq-idle-preview.gif" alt="Idle preview" width="160"> |

- [Animation contact sheet](./mudaqqiq-contact-sheet.png)
- [Sixteen look directions](./mudaqqiq-directions.png)
- [Still frames](./mudaqqiq-stills.png)
- [Full V2 sprite sheet](./foxi-v2.png)

## Project files

Foxi was originally called Mudaqqiq. The repository is now Foxi-pet; the canonical sprite is now `foxi-v2.png`; other asset filenames and local pet IDs remain unchanged for compatibility. Existing installations may retain the former display name.

The seven original archives have been extracted into browsable folders. The original ZIP files remain available for download.

| Part | Browse extracted files | Original archive |
| --- | --- | --- |
| 1 | [Browse](./extracted/mudaqqiq-project-01/) | [ZIP](./mudaqqiq-project-01.zip) |
| 2 | [Browse](./extracted/mudaqqiq-project-02/) | [ZIP](./mudaqqiq-project-02.zip) |
| 3 | [Browse](./extracted/mudaqqiq-project-03/) | [ZIP](./mudaqqiq-project-03.zip) |
| 4 | [Browse](./extracted/mudaqqiq-project-04/) | [ZIP](./mudaqqiq-project-04.zip) |
| 5 | [Browse](./extracted/mudaqqiq-project-05/) | [ZIP](./mudaqqiq-project-05.zip) |
| 6 | [Browse](./extracted/mudaqqiq-project-06/) | [ZIP](./mudaqqiq-project-06.zip) |
| 7 | [Browse](./extracted/mudaqqiq-project-07/) | [ZIP](./mudaqqiq-project-07.zip) |

The project archive includes final assets, source artwork, generation prompts, extracted frames, previews, and validation reports.

## Quality and validation

The [local quality report](./mudaqqiq-quality.json) records a successful validation (`ok: true`) with no errors and several warnings related to look-direction transitions and transparency. It records the following SHA-256 for the validated sprite:

```text
88d37e41fc4d77cc957d77679b05da3fc44a14b9fc2f02c3c338b454b3ff7aee
```

The report records 16 historical warnings. See the [conditional visual QA decision](docs/visual-qa.md). It is not a guarantee of acceptance by every ChatGPT client.

## Development and validation

Run the read-only checks from the repository root with Python 3:

```sh
python3 -m unittest discover -s tests -v
python3 scripts/validate_project.py
```

The checks validate the published PNG, recorded checksum, alpha pixels, layout metadata, and the seven original archives against the browsable copies. They do not reproduce historical visual QA or test live installation.

See [architecture](ARCHITECTURE.md), [changelog](CHANGELOG.md), [contributing](CONTRIBUTING.md), [accessibility](ACCESSIBILITY.md), [security](SECURITY.md), and [release checklist](docs/release-checklist.md).

## License

Original software is MIT licensed; original artwork is CC BY 4.0 where the creator has authority to license it. See [licensing and attribution](LICENSING.md) for scope and third-party exclusions.

الكود الأصلي بترخيص MIT والأصول الفنية الأصلية بترخيص CC BY 4.0 ضمن الحقوق التي يملكها صاحب المشروع، مع نسب العمل إليه. راجع [تفاصيل الترخيص](LICENSING.md).

## Troubleshooting

| Issue | What to check |
| --- | --- |
| Upload rejected | Confirm V2 support, original dimensions, PNG format, and the 20 MiB limit. |
| Pet option missing | Confirm that Pets and Work are available for your account and workspace. |
| Animation not visible | Open a supported Work chat; in the desktop app, wake the pet and check reduced-motion settings. |
| Wrong file downloaded | Download the original sprite sheet rather than the GIF preview or ZIP archives. |

## Credits

Created by [ABINADWAN](https://github.com/abinadwan).

An independent custom pet project; not an official OpenAI product.

[Official ChatGPT Pets documentation](https://learn.chatgpt.com/docs/pets) · [Report an issue](https://github.com/abinadwan/Foxi-pet/issues)
