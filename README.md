# Codex 業務スキル早見表

太字の作業名から探します。Codexでは右列の `$スキル名` に続けて依頼を書きます。例 `$code-review この変更で起きそうな問題を指摘して`。

[日々の仕事](#日々の仕事) · [案件・PCの準備](#案件pcの準備) · [プロジェクトへの参画](#プロジェクトへの参画) · [コードの変更・提出](#コードの変更提出) · [仕組みと作り方](#仕組みと作り方) · [連絡・文書](#連絡文書) · [手作業・Webツール](#手作業webツール) · [Codexスキル](#codexスキル)

## 日々の仕事

| やりたいこと | 呼ぶスキル |
|---|---|
| **今日の仕事に順番をつける**<br/>締切と新しい依頼を見て決める | [`$work-manager`](daily-work/work-manager/SKILL.md) |
| **自分への依頼を探す**<br/>チャットから返事や対応が必要なものを拾う | [`$task-discovery`](daily-work/task-discovery/SKILL.md) |
| **次の会議に備える**<br/>前回の約束と今回決めることを整理 | [`$meeting-follow-up`](daily-work/meeting-follow-up/SKILL.md) |
| **会議で決まった作業を登録する**<br/>担当と期限をチームの作業一覧に記録 | [`$meeting-follow-up`](daily-work/meeting-follow-up/SKILL.md) |
| **作業を中断・再開する**<br/>変更したことと次にやることを残す | [`$work-session`](daily-work/work-session/SKILL.md) |
| **仕事を終える前に残りを整理する**<br/>今日残った仕事と明日最初にやること | [`$work-manager`](daily-work/work-manager/SKILL.md) |
| **仕事の成果を日誌に書く**<br/>自分が担当したことと、その結果 | [`$work-journal`](daily-work/work-journal/SKILL.md) |

## 案件・PCの準備

| やりたいこと | 呼ぶスキル |
|---|---|
| **新しい案件を理解する**<br/>何を作っていて、どこから作業するか | [`$project-context`](setup/project-context/SKILL.md) |
| **案件の開発用ファイルをそろえる**<br/>開発メモとコミット前の自動チェック | [`$prepare-project-workspace`](setup/prepare-project-workspace/SKILL.md) |
| **借りたPCを準備する**<br/>共通ルールを入れ、端末からGitHubを使える状態にする | [`$prepare-borrowed-computer`](setup/prepare-borrowed-computer/SKILL.md) |
| **開発ツールを入れる・直す**<br/>必要なツールを入れる、今の設定を直す | [`$environment-manager`](setup/environment-manager/SKILL.md) |
| **PCを返す前に設定を戻す**<br/>自分が借りている間に変えた設定だけ | [`$environment-manager`](setup/environment-manager/SKILL.md) |
| **担当する機能を持ち続ける**<br/>仕様・障害・既知の課題・関係者の地図を作って更新 | [`$project-context`](setup/project-context/SKILL.md) |

## プロジェクトへの参画

| やりたいこと | 呼ぶスキル |
|---|---|
| **先輩の判断基準を身につける**<br/>過去に送ったメッセージから逆算し、先輩に確かめる | [`$feedback-learning`](project-onboarding/feedback-learning/SKILL.md) |
| **受けた指摘をその場で残す**<br/>「遅れそうなら分かった時点で言え」と言われた | [`$feedback-learning`](project-onboarding/feedback-learning/SKILL.md) |
| **関係者と期待をつかむ**<br/>誰が決め、委託先が何を重視しているか | [`$stakeholder-understanding`](project-onboarding/stakeholder-understanding/SKILL.md) |
| **プロダクトと事業を理解する**<br/>顧客、収益、方針、業務用語と実装の対応 | [`$product-understanding`](project-onboarding/product-understanding/SKILL.md) |
| **担当に必要な技術を学ぶ**<br/>プロジェクトのコードを教材に、演習と理解度の確認 | [`$learning-support`](project-onboarding/learning-support/SKILL.md) |
| **工数と完了時期を見積もる**<br/>前提と幅の付いた見通しを委託先に伝える | [`$effort-estimation`](project-onboarding/effort-estimation/SKILL.md) |
| **既存のやり方に沿って実装する**<br/>既存の書き方に合わせ、範囲を絞ってテストまで | [`$implementation`](project-onboarding/implementation/SKILL.md) |
| **頼まれた外の問題や改善点を見つける**<br/>担当領域の潜在的な不具合と改善案を提案にまとめる | [`$improvement-discovery`](project-onboarding/improvement-discovery/SKILL.md) |

## コードの変更・提出

| やりたいこと | 呼ぶスキル |
|---|---|
| **着手前に作業の範囲を整理する**<br/>何を変え、どうなれば完了か | [`$task-preparation`](changes/task-preparation/SKILL.md) |
| **不具合の原因を調べる**<br/>画面のエラーやテストの失敗を再現 | [`$debugging`](changes/debugging/SKILL.md) |
| **修正後の動作を確かめる**<br/>直した機能と、前から使えていた機能を試す | [`$change-verification`](changes/change-verification/SKILL.md) |
| **コードをレビューする**<br/>提出前の変更を読んで、認可の漏れやN+1なども含めて問題を指摘 | [`$code-review`](changes/code-review/SKILL.md) |
| **PRを出す・指摘に対応する**<br/>GitHubで変更のレビューを依頼 | [`$pull-request-manager`](changes/pull-request-manager/SKILL.md) |
| **公開後に確かめることを整理する**<br/>変更を取り込んだあと、本番で何を見るか | [`$pull-request-manager`](changes/pull-request-manager/SKILL.md) |

## 仕組みと作り方

| やりたいこと | 呼ぶスキル |
|---|---|
| **処理の流れを図にする**<br/>画面操作からデータ保存までの流れ | [`$structure-understanding`](technical-decisions/structure-understanding/SKILL.md) |
| **設定やコマンドの動きを調べる**<br/>今使っている版で設定が効くか | [`$technical-research`](technical-decisions/technical-research/SKILL.md) |
| **変更の影響を調べる**<br/>データの形式を変えると、どの画面や処理に影響するか | [`$impact-analysis`](technical-decisions/impact-analysis/SKILL.md) |
| **作り方を比べて決める**<br/>実装案を比べ、選ぶ理由を整理 | [`$design-decision`](technical-decisions/design-decision/SKILL.md) |

## 連絡・文書

| やりたいこと | 呼ぶスキル |
|---|---|
| **報告や相談の文面を書く**<br/>進捗や遅れ、判断してほしいことを伝える | [`$technical-communication`](sharing/technical-communication/SKILL.md) |
| **手順書や仕様書を作る**<br/>担当が代わっても分かる文書を残す | [`$technical-documentation`](sharing/technical-documentation/SKILL.md) |

## 手作業・Webツール

| やりたいこと | 呼ぶスキル |
|---|---|
| **毎回の手作業を減らす**<br/>同じ数字を2つの表に入力する手間など | [`$workflow-optimization`](improvement/workflow-optimization/SKILL.md) |
| **新しい手順を広げるか決める**<br/>新しい手順で時間やミスが減ったかを確認 | [`$workflow-optimization`](improvement/workflow-optimization/SKILL.md) |
| **業務用のWebツールを作る・直す**<br/>ブラウザーでCSVを集計する道具など | [`$web-tool`](improvement/web-tool/SKILL.md) |
| **画面を見やすく・使いやすくする**<br/>使いやすい製品を参考に画面や操作を見直す | [`$modern-web-tool`](improvement/modern-web-tool/SKILL.md) |

## Codexスキル

| やりたいこと | 呼ぶスキル |
|---|---|
| **Codexに仕事の手順を教える**<br/>繰り返す作業をスキルにし、使えるか試す | [`$design-agent-skill`](skill-authoring/design-agent-skill/SKILL.md) |

## 複数のスキルを使うとき

たとえば、会議で「注文番号の表示を変える」と決まった場合、`$meeting-follow-up` で決まった内容を整理し、`$impact-analysis` で進行中のコード変更やテストのどこを直す必要があるか調べます。

## 配置する場所

- 個人で使う場合は `~/.agents/skills/` の配下に置きます。プロジェクトで使う場合は、そのリポジトリの `.agents/skills/popyson/` にスキル集を配置します。
- 個別に持ち運ぶ場合は `SKILL.md` と同梱の資料・スクリプトをまとめて移します。`modern-web-tool` を使う場合は、参照先の `web-tool` も同じ `improvement/` に置きます。
