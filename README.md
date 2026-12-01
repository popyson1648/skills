# 業務スキル集

Codexで、日々の予定整理から開発、レビュー、引き継ぎまで進めるためのスキル集です。やりたいことをそのまま伝えるか、使うスキルが決まっていればチャットで `$スキル名` を指定します。表にあるリンクを開くと、各スキルの用途と手順を確認できます。

## やりたいことから探す

| やりたいこと | 最初に使うスキルと依頼例 |
|---|---|
| 今日の仕事を回す | [`$work-manager`](daily-work/work-manager/SKILL.md)「今日まず何をやるべきか、昨日からの変更も見て決めて」 |
| 新しい案件やPCで作業を始める | 案件を理解するなら [`$project-context`](setup/project-context/SKILL.md)「この案件の目的と、最初に動かすものを教えて」。端末やツールを整えるなら [`$environment-manager`](setup/environment-manager/SKILL.md) を使う。 |
| 変更を仕上げる | 着手前なら [`$task-preparation`](changes/task-preparation/SKILL.md)「このIssueの作業範囲と完了条件を整理して」。修正済みなら [`$change-verification`](changes/change-verification/SKILL.md)「受入条件と回帰を確かめて」。 |
| 技術的な疑問を解く | [`$technical-research`](technical-decisions/technical-research/SKILL.md)「今の版でこの設定がどう効くか調べて」。案が複数あり、選びたいときは [`$design-decision`](technical-decisions/design-decision/SKILL.md) を使う。 |
| 人に伝える・文書に残す | [`$technical-communication`](sharing/technical-communication/SKILL.md)「担当者に判断を頼む文面を作って」。後から繰り返し使う手順書は [`$technical-documentation`](sharing/technical-documentation/SKILL.md) で更新する。 |
| 繰り返しの仕事を楽にする | [`$workflow-optimization`](improvement/workflow-optimization/SKILL.md)「毎回の転記を減らしたい。今の作業記録から改善案を出して」。画面を作る、直す依頼は [`$web-tool`](improvement/web-tool/SKILL.md) を使う。 |
| スキルを作る・直す・評価する | [`$design-agent-skill`](skill-authoring/design-agent-skill/SKILL.md)「この手順をスキルにして、実際の成果で評価できるようにして」。 |

複数の工程がある場合は、最後に何を受け取りたいかまで伝えます。たとえば「会議で確定した変更を整理し、進行中のPRと受入条件への影響を見て。必要な変更の案までほしい」なら、会議の整理に `meeting-follow-up`、PRへの影響確認に `impact-analysis` を使えます。実ファイルへの反映やPRの作成まで頼む場合は、その操作と対象も伝えてください。

## フォルダー別一覧

| フォルダー | スキルと用途 |
|---|---|
| 日々の仕事 `daily-work/` | [work-manager](daily-work/work-manager/SKILL.md) 優先順位と始業・終業、[task-discovery](daily-work/task-discovery/SKILL.md) 自分への依頼の発見、[meeting-follow-up](daily-work/meeting-follow-up/SKILL.md) 会議の準備と決定の反映、[work-session](daily-work/work-session/SKILL.md) 中断・再開・引き継ぎ、[work-journal](daily-work/work-journal/SKILL.md) 貢献と成果の記録 |
| 作業準備 `setup/` | [project-context](setup/project-context/SKILL.md) 新担当への案件案内、[environment-manager](setup/environment-manager/SKILL.md) 開発環境の設定・修復、[prepare-project-workspace](setup/prepare-project-workspace/SKILL.md) プロジェクト用の資料・検証フックの準備、[prepare-borrowed-computer](setup/prepare-borrowed-computer/SKILL.md) 借用PCでのGitHub CLIと共通ルールの準備 |
| 変更 `changes/` | [task-preparation](changes/task-preparation/SKILL.md) 着手範囲と完了条件、[debugging](changes/debugging/SKILL.md) 不具合の再現と原因、[change-verification](changes/change-verification/SKILL.md) 受入条件と回帰、[code-review](changes/code-review/SKILL.md) 差分への指摘、[pull-request-manager](changes/pull-request-manager/SKILL.md) PR提出とレビュー対応 |
| 技術判断 `technical-decisions/` | [structure-understanding](technical-decisions/structure-understanding/SKILL.md) 構造の図解、[technical-research](technical-decisions/technical-research/SKILL.md) 仕様と実装の調査、[impact-analysis](technical-decisions/impact-analysis/SKILL.md) 変更の影響範囲、[design-decision](technical-decisions/design-decision/SKILL.md) 設計案の比較と採用判断 |
| 共有 `sharing/` | [technical-communication](sharing/technical-communication/SKILL.md) 相手に届ける連絡文、[technical-documentation](sharing/technical-documentation/SKILL.md) 継続利用する手順書・仕様書 |
| 業務改善 `improvement/` | [workflow-optimization](improvement/workflow-optimization/SKILL.md) 作業の負担と改善効果、[web-tool](improvement/web-tool/SKILL.md) ブラウザーで使う道具の実装・検証、[modern-web-tool](improvement/modern-web-tool/SKILL.md) UIと操作体験の設計 |
| スキル作成 `skill-authoring/` | [design-agent-skill](skill-authoring/design-agent-skill/SKILL.md) スキルの設計・改修・品質評価 |

## Codexから使う

- 個人で使う場合は、フォルダー一式を `~/.agents/skills/` 配下に置きます。プロジェクト内で使う場合は、そのリポジトリの `.agents/skills/popyson/` にこのスキル集を配置します。
- 用途別フォルダーの中に各スキルのディレクトリがあります。別の場所へ持っていくときは、`SKILL.md` と同梱の資料やスクリプトをまとめて移します。`modern-web-tool` と `web-tool` は前者が後者を参照するため同じ `improvement/` 内に置きます。
- 配置したら、対象のプロジェクトでCodexを開き、チャットに `$` を入力してスキル名で探します。フォルダー名を付けず、たとえば `$code-review この差分を見て` と指定します。
