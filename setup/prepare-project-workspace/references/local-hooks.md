# ローカル検証フック

## 検証の実体

`.githooks/precommit` は、確認したテンプレートの `scripts/verify.py` の内容を持つ実行ファイル。リポジトリのルートで `.githooks/precommit` を実行すると、テンプレートの標準フックと同じ全体検証が走る。`.project/verification.toml` を読み、定義された検証を実行して、失敗時は終了コードを返す。`scripts/verify.py` はプロジェクトに作成しない。既存の `.githooks/precommit` が異なる場合は内容を確認し、必要な変更を決めてから登録する。

Python はテンプレートの要件に合わせて 3.11 以上を使う。Git を実行する環境で `python3 --version` を確認する。`python3` が古く、別の場所に要件を満たす Python がある場合は、フックの起動コマンドを `"<Python の絶対パス>" .githooks/precommit` にする。`.githooks/precommit --list` で有効なフェーズを確認し、通常実行で結果を確かめる。`--list` や、全フェーズ無効時の終了コード 0 は、プロジェクトの検証コマンドが成功した証拠にはならない。

## Git に登録する

Git のイベント名は `pre-commit`。検証を行うファイルの名前は `.githooks/precommit`。

### 名前付きフックが使える場合

`git hook list pre-commit` が有効な Git では、名前付きフックを使えば既存の `core.hooksPath` とほかのフックを維持できる。フックが未登録の場合は `git hook list` 自体が終了コード 1 を返す。コマンドのヘルプや一時的な `git -c` 設定で、サブコマンドの有無を確認できる。

`git config --show-origin --get-regexp '^hook\.popyson-project-verify\.'` で既存設定を確認する。同名で内容が異なる場合は別の名前を使う。同じ登録があれば再利用する。`extensions.worktreeConfig` が有効なら `git config --worktree` で `hook.popyson-project-verify.command` に `.githooks/precommit`、`hook.popyson-project-verify.event` に `pre-commit` を設定する。無効なら、対象リポジトリのルートで現在の作業ツリーにだけ適用する設定を登録する。

```sh
git_dir=$(git rev-parse --absolute-git-dir) || exit 1
hook_config="$git_dir/popyson-project-verify.config"
include_key="includeIf.gitdir:$git_dir.path"
git config --file "$hook_config" hook.popyson-project-verify.command .githooks/precommit &&
git config --file "$hook_config" hook.popyson-project-verify.event pre-commit &&
if ! git config --local --fixed-value --get-all "$include_key" "$hook_config" >/dev/null; then
  git config --local --add "$include_key" "$hook_config"
fi
git hook list --show-scope pre-commit
```

`popyson-project-verify.config` が別用途に使われていれば新しい名前を選ぶ。複数の作業ツリーがある場合は、別の作業ツリーから `git hook list pre-commit` を実行して新しい登録が見えないことも確認する。

### 従来型フックを使う場合

`git config --show-origin --get core.hooksPath` と `git rev-parse --git-path hooks/pre-commit` で実際のフックパスを確認する。既存のパスを維持し、管理下のパスに次のような実行可能な `pre-commit` があれば使う。フックが未作成で、プロジェクト内のローカル除外対象ディレクトリ、または対象リポジトリ専用の Git メタデータ内が有効な場合は新規作成できる。プロジェクト内に新しく作るフック用ディレクトリも `info/exclude` に登録する。

```sh
#!/bin/sh
exec ./.githooks/precommit
```

すでに検証以外のフックがある場合は、そのフックや管理ツールの追加手段を確認し、既存処理と終了コードを保てる箇所で `.githooks/precommit` を呼ぶ。共有フック、追跡済みフック、ほかの作業ツリーにも効く設定で、ローカルだけに追加する手段が確認できない場合は、登録の保留と理由を報告する。`.githooks/precommit` は単体で確認できる。

## 確認する

登録後、リポジトリのルートで `git hook run pre-commit` を使う。利用中の Git が `hook run` を持たない場合は有効な従来型フックをルートから直接実行する。成功を報告するときは、検証の出力から実行されたフェーズを挙げる。既存フックがある場合は、登録前後で有効なフックを見比べる。

[Git の名前付きフック](https://git-scm.com/docs/git-hook) · [Git のフックパスとイベント](https://git-scm.com/docs/githooks)
