# Contribution Glow

[![License: MIT](https://img.shields.io/badge/license-MIT-97ca00?style=flat)](LICENSE)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-3776ab?style=flat&logo=python&logoColor=white)](https://www.python.org/)

GitHubのコントリビューションカレンダーに、やわらかな光のアニメーションを加えます。自分のリポジトリで画像を生成し、プロフィールのREADMEに表示できます。GitHub Pagesでは日付ごとの詳細も確認できます。

[デモ](https://doraemyon.github.io/contribution-glow/) · [テンプレートから始める](https://github.com/new?template_name=contribution-glow&template_owner=doraemyon) · [English](README.md) · [한국어](README.ko.md)

[![Contribution Glow プレビュー](assets/contributions.gif)](https://doraemyon.github.io/contribution-glow/#gh-dark-mode-only)
[![Contribution Glow プレビュー](assets/contributions-light.gif)](https://doraemyon.github.io/contribution-glow/#gh-light-mode-only)

プレビューは作者の活動です。初回の実行後、自分のアカウントのデータに置き換わります。

## 主な機能

- README用のアニメーションSVG・GIFと静止SVGを生成
- 日付ごとの詳細、ホバー、キーボード操作、一時停止に対応した独立ページ
- ライト・ダークテーマに対応
- GitHubの活動レベルに合わせて緑 → 青 → 黄 → ピンクで表示
- 毎日自動更新。個人アクセストークンや外部サービスへの登録は不要
- 最後の週は土曜日まで空のマスを表示。未取得の日付は集計に含めません

公開プロフィールのカレンダーを読み取ります。非公開リポジトリの内容にはアクセスしません。READMEでは画像のアニメーションを表示し、日付ごとの操作は独立ページで利用できます。GitHub標準のカレンダーを置き換えるものではありません。

## 使い方

### 1. テンプレートまたはフォークで取得

個人用には **Use this template** を推奨します。ファイルとフォルダーを自分の独立したリポジトリにコピーできます。

| 方法 | 用途 | 元のプロジェクトの更新 |
| --- | --- | --- |
| [Use this template](https://github.com/new?template_name=contribution-glow&template_owner=doraemyon) | 自分のプロフィール用として独立して運用 | 必要な変更を手動で反映 |
| [Fork](https://github.com/doraemyon/contribution-glow/fork) | 元のプロジェクトとのつながりを維持し、更新の取得や開発への参加 | **Sync fork** を使用 |

**テンプレートの場合**

1. **Use this template → Create a new repository** を選びます。
2. **Owner** に自分のアカウントを指定し、リポジトリ名を決めます。
3. **Public** を選び、**Create repository from template** を押します。

**フォークの場合**

1. **Fork** を押し、**Owner** を指定して **Create fork** を押します。
2. フォークの **Actions** に有効化の案内が出たら、ワークフローを有効にします。公開フォークでは予約実行が初期状態で無効です。
3. 以下の手順を続けます。

どちらも既定の `main` ブランチを維持してください。表示するアカウントはリポジトリの所有者です。別のアカウントを表示するには [`glow.json`](glow.json) の `username` を変更します。

テンプレートは新しいコミット履歴で開始し、フォークは元の履歴とつながりを維持します。テンプレートには元のコードの更新が自動適用されません。[GitHub公式ドキュメント](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template)

### 2. GitHub Pagesを有効にする

**Settings → Pages → Source → GitHub Actions** を選びます。READMEの画像だけを使う場合は省略できます。Pagesが無効でも画像は生成され、ページのデプロイだけがスキップされます。

### 3. 初回実行

**Actions → Build contribution calendar → Run workflow** を選びます。以降は毎日 `00:17 UTC`（日本時間9時17分）に更新されます。GitHubの状況によって遅延する場合があります。

ファイルの書き込みがポリシーなどで制限される場合は、[トラブルシューティング](docs/troubleshooting.md)を確認してください。

### 4. プロフィールに追加

初回実行の成功後、**自分のリポジトリの [`EMBED.md`](EMBED.md)** を開きます。アカウントとリポジトリに合わせたコードをコピーし、プロフィールREADMEに貼り付けます。プロフィールREADMEはユーザー名と同じ名前の公開リポジトリに置きます。

## カスタマイズ

[`glow.json`](glow.json) を編集してコミットすると、自動で再生成されます。

```json
{
  "username": "",
  "colors": ["#7ee787", "#79c0ff", "#e3c26e", "#e8a1c0"],
  "min_width": 1180
}
```

| 設定 | 既定値 | 説明 |
| --- | --- | --- |
| `username` | リポジトリの所有者 | 表示するアカウント。空文字列で自動設定 |
| `colors` | 緑 → 青 → 黄 → ピンク | 活動の少ない順に4色を指定 |
| `min_width` | `1180` | 独立ページで横スクロールが必要になるカレンダーの最小幅（px） |

詳細は[設定ドキュメント](docs/configuration.md)を参照してください。

## 更新の仕組み

GitHub Actionsが公開カレンダーの日付と件数を検証し、画像と静的ページを生成します。画像とデータは `github-actions[bot]` がコミットし、ページはPagesにデプロイします。

取得に失敗した場合は、同じアカウントの検証済みデータと元の更新日時を保持します。初回取得に失敗した際に作者のデータを自分の活動として公開することはありません。週末までの補完用マスは表示だけに使用し、実際の件数や保存データには追加しません。

バックエンドサーバー、解析ツール、外部フォントへのリクエストはありません。公開リポジトリで標準LinuxランナーとGitHub Pagesを利用する構成です。[GitHub Actionsの料金](https://docs.github.com/en/billing/concepts/product-billing/github-actions) · [GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages)

## 開発

Python 3.11以上とPillowが必要です。

```sh
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python scripts/build.py --repository YOUR_NAME/YOUR_REPOSITORY
python -m http.server 8000 --bind 127.0.0.1 --directory dist
```

`http://127.0.0.1:8000/` を開きます。変更の提案については [CONTRIBUTING.md](CONTRIBUTING.md) を参照してください。

## ライセンス

制作者: [doraemyon](https://github.com/doraemyon) · Copyright © 2026 doraemyon.

ソースコードは [MIT](LICENSE)、同梱のInterフォントは [SIL Open Font License](fonts/OFL.txt) です。GitHubとは提携していない独立プロジェクトです。
