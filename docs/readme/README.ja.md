<div align="center">

# Foxi · فوكسي

**ChatGPT Work のためのアニメーション AI コンパニオン**

<img src="../../mudaqqiq-idle-preview.gif" alt="待機" width="240">

[V2 スプライトをダウンロード](https://raw.githubusercontent.com/abinadwan/Foxi-pet/main/foxi-v2.png)

[English](../../README.md) · [العربية](./README.ar.md) · [简体中文](./README.zh-CN.md) · [Español](./README.es.md) · [Français](./README.fr.md) · [Deutsch](./README.de.md) · [Português](./README.pt.md) · [Русский](./README.ru.md) · **日本語** · [한국어](./README.ko.md) · [हिन्दी](./README.hi.md) · [Türkçe](./README.tr.md) · [Bahasa Indonesia](./README.id.md)

</div>

## 概要

Foxi は ChatGPT Work のための好奇心旺盛な小さなアニメーションのキツネです。視覚的なコンパニオンであり、独立した AI モデル、プラグイン、タスク実行エンジンではありません。

| 仕様 | 値 |
| --- | --- |
| スプライトのバージョン | V2 |
| 形式 | 透過 PNG |
| 寸法 | 1536 × 2288 ピクセル |
| ファイルサイズ | 3,117,916 バイト（約 2.97 MiB） |
| アニメーション状態 | 9 |
| 視線方向 | 16 |

## インストール

### ウェブ版 ChatGPT Work

1. [foxi-v2.png](https://raw.githubusercontent.com/abinadwan/Foxi-pet/main/foxi-v2.png) — 元の PNG をサイズ変更や形式変換せずダウンロードします。
2. [ChatGPT](https://chatgpt.com/) — ChatGPT を開き、サインインします。
3. 下記の設定に移動します。 **Settings → Personalization → Pet → Select pet → Upload pet**.
4. アップロード画面で名前に Foxi、任意の説明に下記の文章を入力し、スプライトファイルを選択します。

   - **Pet name:** Foxi
   - **Pet description (optional):** Foxi は ABINADWAN が ChatGPT Work 向けに制作した遊び心のあるアニメーションのキツネで、9 種類のアニメーション状態と 16 方向の視線を備えています。
   - **Sprite sheet:** `foxi-v2.png`

5. Upload を押し、ペット選択画面で Foxi を選びます。
6. 対応する Work チャットを開いてペットを確認します。

> 互換性：本プロジェクトで確認されたアップロード画面では、1536 × 1872（V1）または 1536 × 2288（V2）の透過 PNG または WebP（最大 20 MiB）を受け付けます。公式ウェブ文書には V1 のみを記載している版もあります。お使いの画面が V2 に明示的に対応していることを確認してください。非対応の場合は拒否されることがあります。任意にリサイズしないでください。利用可否はアカウント、ワークスペース、インターフェースによります。インストール成功の独立した検証は行っていません。

ペットのアップロードに ZIP の解凍、コーディング、プラグインのインストールは不要です。

### ChatGPT デスクトップアプリ

デスクトップではローカルインストールを推奨します。メンテナーは Windows でのローカル読み込み成功を確認しており、新しいインストーラーは同じ方法を使用します。macOS アプリでの読み込みは未検証です。OS に合ったスクリプトをダウンロードして内容を確認し、ダウンロード先で PowerShell または Terminal を開き、対応するコマンドを実行します。アプリを再起動し、Settings → Pets が利用可能なら Foxi を選択して /pet を使用します。既存のペットは上書きされません。Web とデスクトップは同期されない場合があります。

Foxi の旧名称は Mudaqqiq です。メインのスプライトは `foxi-v2.png` に改名し、互換性のためローカルペット ID は変更していません。既存のインストールは上書きされず、以前の表示名が残る場合があります。

- [Windows インストーラー](../../scripts/install-windows.ps1) — `.\install-windows.ps1`
- [macOS インストーラー](../../scripts/install-macos.sh) — `bash ./install-macos.sh`

[詳細なインストールとトラブルシューティング](../../docs/installation.md) · [OpenAI Pets](https://learn.chatgpt.com/docs/pets)

## プレビュー

| 動作 | 待機 |
| --- | --- |
| <img src="../../mudaqqiq-motion.gif" alt="動作" width="320"> | <img src="../../mudaqqiq-idle-preview.gif" alt="待機" width="160"> |

- [アニメーションフレーム一覧](../../mudaqqiq-contact-sheet.png)
- [16 方向の視線](../../mudaqqiq-directions.png)
- [静止フレーム](../../mudaqqiq-stills.png)
- [完全な V2 スプライトシート](../../foxi-v2.png)

## プロジェクトファイル

7 個の元アーカイブは閲覧可能なフォルダーに展開され、元の ZIP もダウンロードできます。完成素材、元の画像、生成指示、抽出フレーム、プレビュー、検証レポートが含まれます。

| パート | 展開済みファイル | 元のアーカイブ |
| --- | --- | --- |
| 1 | [閲覧](../../extracted/mudaqqiq-project-01/) | [ZIP](../../mudaqqiq-project-01.zip) |
| 2 | [閲覧](../../extracted/mudaqqiq-project-02/) | [ZIP](../../mudaqqiq-project-02.zip) |
| 3 | [閲覧](../../extracted/mudaqqiq-project-03/) | [ZIP](../../mudaqqiq-project-03.zip) |
| 4 | [閲覧](../../extracted/mudaqqiq-project-04/) | [ZIP](../../mudaqqiq-project-04.zip) |
| 5 | [閲覧](../../extracted/mudaqqiq-project-05/) | [ZIP](../../mudaqqiq-project-05.zip) |
| 6 | [閲覧](../../extracted/mudaqqiq-project-06/) | [ZIP](../../mudaqqiq-project-06.zip) |
| 7 | [閲覧](../../extracted/mudaqqiq-project-07/) | [ZIP](../../mudaqqiq-project-07.zip) |

## 品質と検証

[ローカル品質レポート](../../mudaqqiq-quality.json)

レポートには検証成功、エラーなし、視線遷移および透明度に関する警告が記録されています。検証済みスプライトの SHA-256 は下記のとおりです。すべての ChatGPT クライアントでの受理を保証するものではありません。

```text
88d37e41fc4d77cc957d77679b05da3fc44a14b9fc2f02c3c338b454b3ff7aee
```

## 開発と検証

Python 3 を使い、リポジトリのルートで次の読み取り専用チェックを実行してください。公開 PNG、チェックサム、アルファピクセル、レイアウト情報、7 個のアーカイブと展開済みコピーの一致を確認します。過去の視覚的品質検証の再現や実際のインストール検証は行いません。

```sh
python3 -m unittest discover -s tests -v
python3 scripts/validate_project.py
```

[アーキテクチャ](../../ARCHITECTURE.md) · [変更履歴](../../CHANGELOG.md) · [貢献](../../CONTRIBUTING.md) · [アクセシビリティ](../../ACCESSIBILITY.md) · [セキュリティ](../../SECURITY.md) · [リリースチェックリスト](../../docs/release-checklist.md)

## ライセンス

オリジナルのソフトウェアは MIT、制作者が許諾権を持つオリジナルのアート素材は CC BY 4.0 です。適用範囲、クレジット表示、第三者素材の除外についてはライセンス情報を参照してください。 [ライセンスとクレジット](../../LICENSING.md).

## トラブルシューティング

| 問題 | 確認事項 |
| --- | --- |
| アップロード拒否 | V2 対応、元の寸法、PNG 形式、20 MiB 制限。 |
| ペット項目がない | アカウントとワークスペースで Pets と Work が利用可能か確認。 |
| アニメーションが見えない | 対応する Work チャットを開き、デスクトップではペットを起こして動きを減らす設定を確認。 |
| ファイルが違う | GIF や ZIP ではなく元のスプライトシートをダウンロード。 |

## クレジット

制作 [ABINADWAN](https://github.com/abinadwan).

独立したカスタムペットプロジェクトで、OpenAI の公式製品ではありません。

[公式ペットガイド](https://learn.chatgpt.com/docs/pets) · [問題を報告](https://github.com/abinadwan/Foxi-pet/issues)
