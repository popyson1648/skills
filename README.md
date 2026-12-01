# Codex 業務スキル早見表

やりたいことの行を見つけて、右列の `$スキル名` を依頼の先頭に付けます。たとえば `$code-review この差分を見て` と入力します。リンク先には各スキルの詳しい手順があります。

- [日々の仕事](#日々の仕事)
- [作業環境・新規参画](#作業環境新規参画)
- [着手・不具合・PR](#着手不具合pr)
- [技術調査・設計判断](#技術調査設計判断)
- [連絡・文書](#連絡文書)
- [業務改善・Webツール](#業務改善webツール)
- [スキルの作成・評価](#スキルの作成評価)

## 日々の仕事

| やりたいこと | 呼ぶスキル |
|---|---|
| 朝、昨日からの変更を見て、まず何をやるか決めたい | [`$work-manager`](daily-work/work-manager/SKILL.md) |
| 割り込みが来たので、今日の優先順位を見直したい | [`$work-manager`](daily-work/work-manager/SKILL.md) |
| 自分宛ての依頼、未回答のレビュー、担当に関わる仕様変更を拾いたい | [`$task-discovery`](daily-work/task-discovery/SKILL.md) |
| 次の会議に向けて、前回の約束・未決事項・判断材料を揃えたい | [`$meeting-follow-up`](daily-work/meeting-follow-up/SKILL.md) |
| 会議で決まった作業を既存タスクと照合し、確定分を登録・更新したい | [`$meeting-follow-up`](daily-work/meeting-follow-up/SKILL.md) |
| いまの変更や検証結果を残して別件に移りたい。前の続きに戻りたい | [`$work-session`](daily-work/work-session/SKILL.md) |
| 終業時に残件と明日の最初の仕事を整理したい | [`$work-manager`](daily-work/work-manager/SKILL.md) |
| 今日の貢献を日誌に残したい。週の振り返りや職務経歴書用に実績を拾いたい | [`$work-journal`](daily-work/work-journal/SKILL.md) |

## 作業環境・新規参画

| やりたいこと | 呼ぶスキル |
|---|---|
| 新しい案件の目的、開発の入口、最初の確認手順を知りたい | [`$project-context`](setup/project-context/SKILL.md) |
| 新しい担当者が最初の作業まで進められる案内を整えたい | [`$project-context`](setup/project-context/SKILL.md) |
| 既存リポジトリに、自分用の指示・資料・検証フックをセットアップしたい | [`$prepare-project-workspace`](setup/prepare-project-workspace/SKILL.md) |
| 借りたPCに共通ルールを入れ、GitHub CLIを使える状態にしたい | [`$prepare-borrowed-computer`](setup/prepare-borrowed-computer/SKILL.md) |
| 開発ツールやランタイムを導入したい。今の設定を調べて直したい | [`$environment-manager`](setup/environment-manager/SKILL.md) |
| 借用PCを返す前に、借りている間に変えた設定を片付けたい | [`$environment-manager`](setup/environment-manager/SKILL.md) |

## 着手・不具合・PR

| やりたいこと | 呼ぶスキル |
|---|---|
| Issueの背景、着手箇所、完了条件を整理したい | [`$task-preparation`](changes/task-preparation/SKILL.md) |
| 仕様が変わった、または依頼が撤回されたので、残る作業を整理したい | [`$task-preparation`](changes/task-preparation/SKILL.md) |
| 不具合を再現し、どの条件・処理で起きるか突き止めたい | [`$debugging`](changes/debugging/SKILL.md) |
| 失敗したテストやCIの原因を調べたい | [`$debugging`](changes/debugging/SKILL.md) |
| 修正が受入条件を満たし、既存機能に回帰がないか確認したい | [`$change-verification`](changes/change-verification/SKILL.md) |
| 自分の差分やPRをレビューして、具体的な問題を指摘してほしい | [`$code-review`](changes/code-review/SKILL.md) |
| PRを作成・更新したい。レビュー対応、CIや承認の残件を整理したい | [`$pull-request-manager`](changes/pull-request-manager/SKILL.md) |
| マージ済みのPRについて、公開後に自分が確認することを知りたい | [`$pull-request-manager`](changes/pull-request-manager/SKILL.md) |

## 技術調査・設計判断

| やりたいこと | 呼ぶスキル |
|---|---|
| コードやデータの流れを図で把握し、実装の位置までたどりたい | [`$structure-understanding`](technical-decisions/structure-understanding/SKILL.md) |
| API・ライブラリ・CLIが、対象の版でどう動くか確かめたい | [`$technical-research`](technical-decisions/technical-research/SKILL.md) |
| 仕様やコードを変えると、どの利用者・処理・データに影響するか知りたい | [`$impact-analysis`](technical-decisions/impact-analysis/SKILL.md) |
| 実装案を比較し、採用理由と判断が変わる条件を整理したい | [`$design-decision`](technical-decisions/design-decision/SKILL.md) |

## 連絡・文書

| やりたいこと | 呼ぶスキル |
|---|---|
| 相手に進捗、障害、予定変更を伝える文面を作りたい | [`$technical-communication`](sharing/technical-communication/SKILL.md) |
| 他の担当者に技術相談や判断依頼をする文面を作りたい | [`$technical-communication`](sharing/technical-communication/SKILL.md) |
| 仕様書、設計書、ADR、運用手順を作りたい。実装とずれた箇所を更新したい | [`$technical-documentation`](sharing/technical-documentation/SKILL.md) |

## 業務改善・Webツール

| やりたいこと | 呼ぶスキル |
|---|---|
| 毎回の転記・確認・手戻りがどこで起きるか調べ、作業を減らしたい | [`$workflow-optimization`](improvement/workflow-optimization/SKILL.md) |
| 試した改善を続けるか、実績を見て全件に広げるか決めたい | [`$workflow-optimization`](improvement/workflow-optimization/SKILL.md) |
| 入力・集計・比較・帳票出力ができるWebツールを作りたい | [`$web-tool`](improvement/web-tool/SKILL.md) |
| 画面の選択状態や出力のずれを直し、ブラウザーで操作を確かめたい | [`$web-tool`](improvement/web-tool/SKILL.md) |
| 複数の製品の実例を参考に、画面の見た目や操作感を磨きたい | [`$modern-web-tool`](improvement/modern-web-tool/SKILL.md) |

## スキルの作成・評価

| やりたいこと | 呼ぶスキル |
|---|---|
| 繰り返す仕事を、判断基準と手順を備えたスキルにしたい | [`$design-agent-skill`](skill-authoring/design-agent-skill/SKILL.md) |
| 既存スキルが適切に呼ばれ、使える成果を出すか確かめて改善したい | [`$design-agent-skill`](skill-authoring/design-agent-skill/SKILL.md) |

## 複数のスキルを使うとき

最後に欲しい結果まで伝えます。たとえば「会議の決定が進行中のPRにどう影響するか、修正案まで出して」なら、`$meeting-follow-up` で決定を整理し、`$impact-analysis` で差分と受入条件への影響を確かめます。

## 配置する場所

- 個人で使う場合は `~/.agents/skills/` の配下に置きます。プロジェクトで使う場合は、そのリポジトリの `.agents/skills/popyson/` にスキル集を配置します。
- 個別に持ち運ぶ場合は `SKILL.md` と同梱の資料・スクリプトをまとめて移します。`modern-web-tool` を使う場合は、参照先の `web-tool` も同じ `improvement/` に置きます。
