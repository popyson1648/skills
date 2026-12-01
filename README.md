# Codex 業務スキル早見表

右列の `$スキル名` を依頼の先頭に付けます。例 `$code-review この差分を見て`

[日々の仕事](#日々の仕事) · [作業環境・新規参画](#作業環境新規参画) · [着手・不具合・PR](#着手不具合pr) · [技術調査・設計判断](#技術調査設計判断) · [連絡・文書](#連絡文書) · [業務改善・Webツール](#業務改善webツール) · [スキルの作成・評価](#スキルの作成評価)

## 日々の仕事

| やりたいこと | 呼ぶスキル |
|---|---|
| 今日の優先順位を決める | [`$work-manager`](daily-work/work-manager/SKILL.md) |
| 自分宛ての依頼を探す | [`$task-discovery`](daily-work/task-discovery/SKILL.md) |
| 会議の準備をする | [`$meeting-follow-up`](daily-work/meeting-follow-up/SKILL.md) |
| 会議の決定をタスクに反映する | [`$meeting-follow-up`](daily-work/meeting-follow-up/SKILL.md) |
| 作業を中断・再開する | [`$work-session`](daily-work/work-session/SKILL.md) |
| 終業時に残件と明日の一手を整理する | [`$work-manager`](daily-work/work-manager/SKILL.md) |
| 日誌を書く・実績を振り返る | [`$work-journal`](daily-work/work-journal/SKILL.md) |

## 作業環境・新規参画

| やりたいこと | 呼ぶスキル |
|---|---|
| 案件を理解する・参画案内を作る | [`$project-context`](setup/project-context/SKILL.md) |
| 案件の資料と検証フックを整える | [`$prepare-project-workspace`](setup/prepare-project-workspace/SKILL.md) |
| 借用PCの準備（ルール・GitHub CLI） | [`$prepare-borrowed-computer`](setup/prepare-borrowed-computer/SKILL.md) |
| 開発ツールを導入・修復する | [`$environment-manager`](setup/environment-manager/SKILL.md) |
| 借用中に変えた設定を元に戻す | [`$environment-manager`](setup/environment-manager/SKILL.md) |

## 着手・不具合・PR

| やりたいこと | 呼ぶスキル |
|---|---|
| Issueの着手範囲と完了条件を整理する | [`$task-preparation`](changes/task-preparation/SKILL.md) |
| 不具合・テスト失敗の原因を調べる | [`$debugging`](changes/debugging/SKILL.md) |
| 修正後の動作と回帰を確かめる | [`$change-verification`](changes/change-verification/SKILL.md) |
| コードの差分をレビューする | [`$code-review`](changes/code-review/SKILL.md) |
| PRを作る・レビューやCIに対応する | [`$pull-request-manager`](changes/pull-request-manager/SKILL.md) |
| マージ後の確認事項を洗い出す | [`$pull-request-manager`](changes/pull-request-manager/SKILL.md) |

## 技術調査・設計判断

| やりたいこと | 呼ぶスキル |
|---|---|
| コードや処理の流れを図にする | [`$structure-understanding`](technical-decisions/structure-understanding/SKILL.md) |
| API・ライブラリの挙動を調べる | [`$technical-research`](technical-decisions/technical-research/SKILL.md) |
| 変更の影響範囲を調べる | [`$impact-analysis`](technical-decisions/impact-analysis/SKILL.md) |
| 設計案を比較して決める | [`$design-decision`](technical-decisions/design-decision/SKILL.md) |

## 連絡・文書

| やりたいこと | 呼ぶスキル |
|---|---|
| 報告・相談・依頼の文面を作る | [`$technical-communication`](sharing/technical-communication/SKILL.md) |
| 仕様書・設計書・手順書を整える | [`$technical-documentation`](sharing/technical-documentation/SKILL.md) |

## 業務改善・Webツール

| やりたいこと | 呼ぶスキル |
|---|---|
| 転記・確認・手戻りを減らす | [`$workflow-optimization`](improvement/workflow-optimization/SKILL.md) |
| 試行結果から展開を判断する | [`$workflow-optimization`](improvement/workflow-optimization/SKILL.md) |
| Webツールを作る・直す | [`$web-tool`](improvement/web-tool/SKILL.md) |
| 画面の見た目や操作感を磨く | [`$modern-web-tool`](improvement/modern-web-tool/SKILL.md) |

## スキルの作成・評価

| やりたいこと | 呼ぶスキル |
|---|---|
| スキルを作る・直す・評価する | [`$design-agent-skill`](skill-authoring/design-agent-skill/SKILL.md) |

## 複数のスキルを使うとき

最後に欲しい結果まで伝えます。たとえば「会議の決定が進行中のPRにどう影響するか、修正案まで出して」なら、`$meeting-follow-up` で決定を整理し、`$impact-analysis` で差分と受入条件への影響を確かめます。

## 配置する場所

- 個人で使う場合は `~/.agents/skills/` の配下に置きます。プロジェクトで使う場合は、そのリポジトリの `.agents/skills/popyson/` にスキル集を配置します。
- 個別に持ち運ぶ場合は `SKILL.md` と同梱の資料・スクリプトをまとめて移します。`modern-web-tool` を使う場合は、参照先の `web-tool` も同じ `improvement/` に置きます。
