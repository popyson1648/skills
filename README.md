# Codex 業務スキル早見表

太字の作業名から探します。Codexでは右列の `$スキル名` に続けて依頼を書きます。例 `$code-review この変更で起きそうな問題を指摘して`。

[日々の仕事](#日々の仕事) · [案件・PCの準備](#案件pcの準備) · [コードの変更・提出](#コードの変更提出) · [仕組みと作り方](#仕組みと作り方) · [連絡・文書](#連絡文書) · [手作業・Webツール](#手作業webツール) · [Codexスキル](#codexスキル)

## 日々の仕事

| やりたいこと | 呼ぶスキル |
|---|---|
| **今日の仕事に順番をつける**（締切と新しい依頼を見て決める） | [`$work-manager`](daily-work/work-manager/SKILL.md) |
| **自分への依頼を探す**（チャットから返事や対応が必要なものを拾う） | [`$task-discovery`](daily-work/task-discovery/SKILL.md) |
| **次の会議に備える**（前回の約束と今回決めることを整理） | [`$meeting-follow-up`](daily-work/meeting-follow-up/SKILL.md) |
| **会議で決まった作業を登録する**（担当と期限をチームの作業一覧に記録） | [`$meeting-follow-up`](daily-work/meeting-follow-up/SKILL.md) |
| **作業を中断・再開する**（変更したことと次にやることを残す） | [`$work-session`](daily-work/work-session/SKILL.md) |
| **仕事を終える前に残りを整理する**（今日残った仕事と明日最初にやること） | [`$work-manager`](daily-work/work-manager/SKILL.md) |
| **仕事の成果を日誌に書く**（自分が担当したことと、その結果） | [`$work-journal`](daily-work/work-journal/SKILL.md) |

## 案件・PCの準備

| やりたいこと | 呼ぶスキル |
|---|---|
| **新しい案件を理解する**（何を作っていて、どこから作業するか） | [`$project-context`](setup/project-context/SKILL.md) |
| **案件の開発用ファイルをそろえる**（開発メモとコミット前の自動チェック） | [`$prepare-project-workspace`](setup/prepare-project-workspace/SKILL.md) |
| **借りたPCを準備する**（共通ルールを入れ、端末からGitHubを使える状態にする） | [`$prepare-borrowed-computer`](setup/prepare-borrowed-computer/SKILL.md) |
| **開発ツールを入れる・直す**（必要なツールを入れる、今の設定を直す） | [`$environment-manager`](setup/environment-manager/SKILL.md) |
| **PCを返す前に設定を戻す**（自分が借りている間に変えた設定だけ） | [`$environment-manager`](setup/environment-manager/SKILL.md) |

## コードの変更・提出

| やりたいこと | 呼ぶスキル |
|---|---|
| **着手前に作業の範囲を整理する**（何を変え、どうなれば完了か） | [`$task-preparation`](changes/task-preparation/SKILL.md) |
| **不具合の原因を調べる**（画面のエラーやテストの失敗を再現） | [`$debugging`](changes/debugging/SKILL.md) |
| **修正後の動作を確かめる**（直した機能と、前から使えていた機能を試す） | [`$change-verification`](changes/change-verification/SKILL.md) |
| **コードをレビューする**（提出前の変更を読んで問題を指摘） | [`$code-review`](changes/code-review/SKILL.md) |
| **PRを出す・指摘に対応する**（GitHubで変更のレビューを依頼） | [`$pull-request-manager`](changes/pull-request-manager/SKILL.md) |
| **公開後に確かめることを整理する**（変更を取り込んだあと、本番で何を見るか） | [`$pull-request-manager`](changes/pull-request-manager/SKILL.md) |

## 仕組みと作り方

| やりたいこと | 呼ぶスキル |
|---|---|
| **処理の流れを図にする**（画面操作からデータ保存までの流れ） | [`$structure-understanding`](technical-decisions/structure-understanding/SKILL.md) |
| **設定やコマンドの動きを調べる**（今使っている版で設定が効くか） | [`$technical-research`](technical-decisions/technical-research/SKILL.md) |
| **変更の影響を調べる**（データの形式を変えると、どの画面や処理に影響するか） | [`$impact-analysis`](technical-decisions/impact-analysis/SKILL.md) |
| **作り方を比べて決める**（実装案を比べ、選ぶ理由を整理） | [`$design-decision`](technical-decisions/design-decision/SKILL.md) |

## 連絡・文書

| やりたいこと | 呼ぶスキル |
|---|---|
| **報告や相談の文面を書く**（進捗や遅れ、判断してほしいことを伝える） | [`$technical-communication`](sharing/technical-communication/SKILL.md) |
| **手順書や仕様書を作る**（担当が代わっても分かる文書を残す） | [`$technical-documentation`](sharing/technical-documentation/SKILL.md) |

## 手作業・Webツール

| やりたいこと | 呼ぶスキル |
|---|---|
| **毎回の手作業を減らす**（同じ数字を2つの表に入力する手間など） | [`$workflow-optimization`](improvement/workflow-optimization/SKILL.md) |
| **新しい手順を広げるか決める**（新しい手順で時間やミスが減ったかを確認） | [`$workflow-optimization`](improvement/workflow-optimization/SKILL.md) |
| **業務用のWebツールを作る・直す**（ブラウザーでCSVを集計する道具など） | [`$web-tool`](improvement/web-tool/SKILL.md) |
| **画面を見やすく・使いやすくする**（使いやすい製品を参考に画面や操作を見直す） | [`$modern-web-tool`](improvement/modern-web-tool/SKILL.md) |

## Codexスキル

| やりたいこと | 呼ぶスキル |
|---|---|
| **Codexに仕事の手順を教える**（繰り返す作業をスキルにし、使えるか試す） | [`$design-agent-skill`](skill-authoring/design-agent-skill/SKILL.md) |

## 複数のスキルを使うとき

たとえば、会議で「注文番号の表示を変える」と決まった場合、`$meeting-follow-up` で決まった内容を整理し、`$impact-analysis` で進行中のコード変更やテストのどこを直す必要があるか調べます。

## 配置する場所

- 個人で使う場合は `~/.agents/skills/` の配下に置きます。プロジェクトで使う場合は、そのリポジトリの `.agents/skills/popyson/` にスキル集を配置します。
- 個別に持ち運ぶ場合は `SKILL.md` と同梱の資料・スクリプトをまとめて移します。`modern-web-tool` を使う場合は、参照先の `web-tool` も同じ `improvement/` に置きます。
