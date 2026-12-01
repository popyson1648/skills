# Codex 業務スキル早見表

太字の作業名から探します。Codexには右列の `$スキル名` に続けて依頼を書きます。例 `$code-review この変更で起きそうな問題を指摘して`。

[日々の仕事](#日々の仕事) · [案件・PCの準備](#案件pcの準備) · [コードの変更・提出](#コードの変更提出) · [仕組みと作り方](#仕組みと作り方) · [連絡・文書](#連絡文書) · [手作業・Webツール](#手作業webツール) · [Codexスキル](#codexスキル)

## 日々の仕事

| やりたいこと | 呼ぶスキル |
|---|---|
| **今日の仕事に順番をつける**<br>締切と新しい依頼を見て、まず何をするか決める。 | [`$work-manager`](daily-work/work-manager/SKILL.md) |
| **自分への依頼を探す**<br>チャットや作業一覧から、返事や対応が必要なものを拾う。 | [`$task-discovery`](daily-work/task-discovery/SKILL.md) |
| **次の会議に備える**<br>前回の約束と今回決めたいことを整理する。 | [`$meeting-follow-up`](daily-work/meeting-follow-up/SKILL.md) |
| **会議で決まった作業を登録する**<br>担当と期限を確認し、チームの作業一覧を更新する。 | [`$meeting-follow-up`](daily-work/meeting-follow-up/SKILL.md) |
| **作業を中断・再開する**<br>変更したことと、次にやることを残しておく。 | [`$work-session`](daily-work/work-session/SKILL.md) |
| **仕事を終える前に残りを整理する**<br>今日残った仕事と、明日最初にやることを決める。 | [`$work-manager`](daily-work/work-manager/SKILL.md) |
| **仕事の成果を日誌に書く**<br>自分が何をして、何ができたかを記録する。 | [`$work-journal`](daily-work/work-journal/SKILL.md) |

## 案件・PCの準備

| やりたいこと | 呼ぶスキル |
|---|---|
| **新しい案件を理解する**<br>何を作っていて、どこから作業を始めるか確認する。 | [`$project-context`](setup/project-context/SKILL.md) |
| **案件の開発用ファイルをそろえる**<br>自分用の開発メモや、コミット前に動く自動チェックを用意する。 | [`$prepare-project-workspace`](setup/prepare-project-workspace/SKILL.md) |
| **借りたPCを準備する**<br>作業ルールを入れ、端末からGitHubを使えるようにする。 | [`$prepare-borrowed-computer`](setup/prepare-borrowed-computer/SKILL.md) |
| **開発ツールを入れる・直す**<br>必要なツールを入れるか、今の設定を調べて直す。 | [`$environment-manager`](setup/environment-manager/SKILL.md) |
| **PCを返す前に設定を戻す**<br>借りている間に自分が変えた設定だけ元に戻す。 | [`$environment-manager`](setup/environment-manager/SKILL.md) |

## コードの変更・提出

| やりたいこと | 呼ぶスキル |
|---|---|
| **着手前に作業の範囲を整理する**<br>依頼された変更と、どうなれば完了かを確かめる。 | [`$task-preparation`](changes/task-preparation/SKILL.md) |
| **不具合の原因を調べる**<br>画面のエラーやテストの失敗を再現し、原因を探す。 | [`$debugging`](changes/debugging/SKILL.md) |
| **修正後の動作を確かめる**<br>修正した機能と、以前から使えていた機能の両方を試す。 | [`$change-verification`](changes/change-verification/SKILL.md) |
| **コードをレビューする**<br>提出前の変更を読み、今回の変更で起きる問題を見つける。 | [`$code-review`](changes/code-review/SKILL.md) |
| **PRを出す・指摘に対応する**<br>GitHubで変更のレビューを依頼し、提出後の指摘に対応する。 | [`$pull-request-manager`](changes/pull-request-manager/SKILL.md) |
| **公開後に確かめることを整理する**<br>PRの変更を取り込んだあと、本番で見るべき箇所を洗い出す。 | [`$pull-request-manager`](changes/pull-request-manager/SKILL.md) |

## 仕組みと作り方

| やりたいこと | 呼ぶスキル |
|---|---|
| **処理の流れを図にする**<br>たとえば画面操作からデータ保存まで、どの処理を通るか図で追う。 | [`$structure-understanding`](technical-decisions/structure-understanding/SKILL.md) |
| **設定やコマンドの動きを調べる**<br>使っているライブラリの版で、指定した設定が効くか確認する。 | [`$technical-research`](technical-decisions/technical-research/SKILL.md) |
| **変更の影響を調べる**<br>たとえばデータ形式を変えると、どの画面や処理に影響するか確認する。 | [`$impact-analysis`](technical-decisions/impact-analysis/SKILL.md) |
| **作り方を比べて決める**<br>実装方法を比べ、選ぶ理由と、どんな条件なら選び直すかを整理する。 | [`$design-decision`](technical-decisions/design-decision/SKILL.md) |

## 連絡・文書

| やりたいこと | 呼ぶスキル |
|---|---|
| **報告や相談の文面を書く**<br>進捗や遅れ、判断してほしいことを相手に伝える。 | [`$technical-communication`](sharing/technical-communication/SKILL.md) |
| **手順書や仕様書を作る**<br>担当が代わっても、作業の進め方や使い方が分かる文書にする。 | [`$technical-documentation`](sharing/technical-documentation/SKILL.md) |

## 手作業・Webツール

| やりたいこと | 呼ぶスキル |
|---|---|
| **毎回の手作業を減らす**<br>たとえば毎日同じ数字を2つの表に入力する手間を減らす。 | [`$workflow-optimization`](improvement/workflow-optimization/SKILL.md) |
| **新しい手順を広げるか決める**<br>試した手順で時間やミスが減ったかを見て、ほかの担当にも使ってもらうか決める。 | [`$workflow-optimization`](improvement/workflow-optimization/SKILL.md) |
| **業務用のWebツールを作る・直す**<br>たとえばブラウザーでCSVを集計する道具を作る。 | [`$web-tool`](improvement/web-tool/SKILL.md) |
| **画面を見やすく・使いやすくする**<br>使いやすい製品を参考に、画面の見た目や操作を見直す。 | [`$modern-web-tool`](improvement/modern-web-tool/SKILL.md) |

## Codexスキル

| やりたいこと | 呼ぶスキル |
|---|---|
| **Codexに仕事の手順を教える**<br>繰り返す作業用のスキルを作り、実際に使えるか試す。 | [`$design-agent-skill`](skill-authoring/design-agent-skill/SKILL.md) |

## 複数のスキルを使うとき

たとえば、会議で「注文番号の表示を変える」と決まった場合、`$meeting-follow-up` で決まった内容を整理し、`$impact-analysis` で進行中のコード変更やテストのどこを直す必要があるか調べます。

## 配置する場所

- 個人で使う場合は `~/.agents/skills/` の配下に置きます。プロジェクトで使う場合は、そのリポジトリの `.agents/skills/popyson/` にスキル集を配置します。
- 個別に持ち運ぶ場合は `SKILL.md` と同梱の資料・スクリプトをまとめて移します。`modern-web-tool` を使う場合は、参照先の `web-tool` も同じ `improvement/` に置きます。
