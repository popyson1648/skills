---
name: prepare-borrowed-computer
description: 借りた Mac や他の人の PC で作業を始めるとき、指定の共通ルールを対象リポジトリの AGENTS.md と CLAUDE.md に導入し、GitHub CLI のインストールまたはログインを行う。自分のプロジェクト専用のローカルセットアップには prepare-project-workspace を使う。
---

# 借りた PC の作業準備

対象の Git リポジトリのルートを `git rev-parse --show-toplevel` で特定し、そこの `AGENTS.md` と `CLAUDE.md` を確認する。新規作成が必要なファイルは、置き場所と用途を作業前に伝える。既存の指示や編集中の内容を残す。

## 共通ルールを導入する

1. [指定の Gist](https://gist.github.com/popyson1648/b6280861453cae0984a982e3cc03d15a) の `AGENTS.md` 本文を取得する。API を使う場合は `https://api.github.com/gists/b6280861453cae0984a982e3cc03d15a` の `.files["AGENTS.md"].content` を使い、`truncated` が真なら同項目の `raw_url` から全文を取る。一時ファイルはリポジトリ外に置き、反映後に片付ける。取得できなければ共通ルールの反映だけを保留し、CLI の確認は続ける。
2. 既存のファイルと照合する。すでに同じ本文があるファイルはそのまま使う。別内容の共通ルールや矛盾する指示があれば、該当箇所を照合して判断を確認する。
3. 対象リポジトリのルートで `python3 <このスキルのディレクトリ>/scripts/add-gist-rules.py <取得した本文ファイル>` を実行する。新規ファイルには本文を入れ、既存ファイルには空行を挟んで末尾に追加する。合意した挿入位置が別にあれば、その位置を手動で使う。
4. 両ファイルに Gist の本文が一度だけ存在し、既存の内容が保たれていることを読む。追跡済みのファイルへの追加は `git diff` でも確認する。

## GitHub CLI を準備する

- `command -v gh` で導入の有無を確認する。未導入の場合は `brew` が使えることを確認して `brew install gh` を実行し、`gh --version` で確認する。`brew` も使えない場合はその状況を報告する。
- 導入済みの場合は `gh auth status --hostname github.com` で認証を確認する。作業に使うアカウントが認証済みならその認証を使用する。未認証なら対話可能な端末で `gh auth login --hostname github.com --web` を開始し、利用者がブラウザで認証した後に `gh auth status --hostname github.com` を再確認する。
- 他の人のアカウントが有効な場合は、そのアカウントで作業せず、使用するアカウントを利用者と確認する。既存アカウントのログアウトや認証情報の削除は行わない。認証トークンは表示しない。

最後に、共通ルールを反映したファイルと、`gh` の導入または認証を何で確認したかを報告する。認証待ちや未反映があれば明記する。

[GitHub CLI のインストール](https://cli.github.com/) · [GitHub CLI の認証手順](https://cli.github.com/manual/gh_auth_login)
