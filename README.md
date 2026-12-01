# Codex 業務スキル早見表

Codexで仕事を頼むとき、場面に合う右列の `$スキル名` を入力し、対象とやってほしいことを続けます。例 `$code-review このブランチの変更で起きそうな問題を指摘して`。

[日々の仕事](#日々の仕事) · [新しい案件とPCの準備](#新しい案件とpcの準備) · [コードの変更・確認・提出](#コードの変更確認提出) · [仕組みを調べる・作り方を決める](#仕組みを調べる作り方を決める) · [連絡・文書](#連絡文書) · [手作業を減らす・Webツールを作る](#手作業を減らすwebツールを作る) · [Codexに仕事の手順を教える](#codexに仕事の手順を教える)

## 日々の仕事

| やりたいこと | 呼ぶスキル |
|---|---|
| 締切と新しい依頼を見て、今日どの仕事から始めるか決めたい | [`$work-manager`](daily-work/work-manager/SKILL.md) |
| チャットや作業一覧から、自分が返事・対応すべき依頼を探したい | [`$task-discovery`](daily-work/task-discovery/SKILL.md) |
| 次の会議までに、前回の約束と今回決めることを整理したい | [`$meeting-follow-up`](daily-work/meeting-follow-up/SKILL.md) |
| 会議で決まった作業を、チームの作業一覧に登録・更新したい | [`$meeting-follow-up`](daily-work/meeting-follow-up/SKILL.md) |
| 途中で別の仕事に移るので、変更内容と次にやることを残したい | [`$work-session`](daily-work/work-session/SKILL.md) |
| 仕事を終える前に、今日残った作業と明日最初にやることを決めたい | [`$work-manager`](daily-work/work-manager/SKILL.md) |
| 自分がどんな仕事をして、何ができたかを日誌に残したい | [`$work-journal`](daily-work/work-journal/SKILL.md) |

## 新しい案件とPCの準備

| やりたいこと | 呼ぶスキル |
|---|---|
| 新しく入った案件で、何を作っていて、どこから作業を始めるか知りたい | [`$project-context`](setup/project-context/SKILL.md) |
| 既存のコードに、自分用の開発メモとコミット前の自動チェックを用意したい | [`$prepare-project-workspace`](setup/prepare-project-workspace/SKILL.md) |
| 借りたPCで、共通の作業ルールと端末からGitHubを使う準備をしたい | [`$prepare-borrowed-computer`](setup/prepare-borrowed-computer/SKILL.md) |
| 開発に必要なツールを入れたい。すでに入っているツールの設定を直したい | [`$environment-manager`](setup/environment-manager/SKILL.md) |
| PCを返す前に、自分が借りている間に変えた設定だけ元に戻したい | [`$environment-manager`](setup/environment-manager/SKILL.md) |

## コードの変更・確認・提出

| やりたいこと | 呼ぶスキル |
|---|---|
| 実装を始める前に、依頼された変更と、どうなれば完了かを整理したい | [`$task-preparation`](changes/task-preparation/SKILL.md) |
| 画面が落ちる、テストが失敗するなどの問題を再現して、原因を知りたい | [`$debugging`](changes/debugging/SKILL.md) |
| 修正した機能が期待どおりに動き、前から使えていた機能も動くか確かめたい | [`$change-verification`](changes/change-verification/SKILL.md) |
| 提出前のコードを読んで、今回の変更で起きる問題を指摘してほしい | [`$code-review`](changes/code-review/SKILL.md) |
| GitHubで変更のレビュー依頼（PR）を出したい。提出後の指摘にも対応したい | [`$pull-request-manager`](changes/pull-request-manager/SKILL.md) |
| レビュー済みの変更を取り込んだ後、本番で何を確かめるか知りたい | [`$pull-request-manager`](changes/pull-request-manager/SKILL.md) |

## 仕組みを調べる・作り方を決める

| やりたいこと | 呼ぶスキル |
|---|---|
| 画面の操作からデータの保存まで、どの処理を通るか図で知りたい | [`$structure-understanding`](technical-decisions/structure-understanding/SKILL.md) |
| 使っているライブラリの版で、設定やコマンドがどう動くか確かめたい | [`$technical-research`](technical-decisions/technical-research/SKILL.md) |
| データの形式などを変えると、どの画面や処理に影響するか知りたい | [`$impact-analysis`](technical-decisions/impact-analysis/SKILL.md) |
| 実装方法の候補を比べ、どれを選ぶと何が得られるか知りたい | [`$design-decision`](technical-decisions/design-decision/SKILL.md) |

## 連絡・文書

| やりたいこと | 呼ぶスキル |
|---|---|
| 遅れの報告や判断の相談を、相手が次に動ける文面にしたい | [`$technical-communication`](sharing/technical-communication/SKILL.md) |
| 担当が代わっても作業できるよう、手順書や仕様書を作りたい | [`$technical-documentation`](sharing/technical-documentation/SKILL.md) |

## 手作業を減らす・Webツールを作る

| やりたいこと | 呼ぶスキル |
|---|---|
| 同じ数字を毎日2つの表に入力している。二度入力する手間を減らしたい | [`$workflow-optimization`](improvement/workflow-optimization/SKILL.md) |
| 試した手順で時間やミスが減ったか確かめ、ほかの担当にも広げるか決めたい | [`$workflow-optimization`](improvement/workflow-optimization/SKILL.md) |
| ブラウザーでCSVを集計する道具を作りたい。業務画面の操作や出力を直したい | [`$web-tool`](improvement/web-tool/SKILL.md) |
| 使いやすい製品を参考に、Web画面の見た目や操作を改善したい | [`$modern-web-tool`](improvement/modern-web-tool/SKILL.md) |

## Codexに仕事の手順を教える

| やりたいこと | 呼ぶスキル |
|---|---|
| 繰り返す仕事をCodexに任せる手順を作り、実際に使えるか試したい | [`$design-agent-skill`](skill-authoring/design-agent-skill/SKILL.md) |

## 複数のスキルを使うとき

たとえば、会議で「注文番号の表示を変える」と決まった場合、`$meeting-follow-up` で決まった内容を整理し、`$impact-analysis` で進行中のコード変更やテストのどこを直す必要があるか調べます。

## 配置する場所

- 個人で使う場合は `~/.agents/skills/` の配下に置きます。プロジェクトで使う場合は、そのリポジトリの `.agents/skills/popyson/` にスキル集を配置します。
- 個別に持ち運ぶ場合は `SKILL.md` と同梱の資料・スクリプトをまとめて移します。`modern-web-tool` を使う場合は、参照先の `web-tool` も同じ `improvement/` に置きます。
