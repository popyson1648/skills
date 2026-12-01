# Codex 業務スキル早見表

太字の作業名から探します。Codexには作業名の横にある `$スキル名` に続けて依頼を書きます。例 `$code-review この変更で起きそうな問題を指摘して`。

[日々の仕事](#日々の仕事) · [案件・PCの準備](#案件pcの準備) · [コードの変更・提出](#コードの変更提出) · [仕組みと作り方](#仕組みと作り方) · [連絡・文書](#連絡文書) · [手作業・Webツール](#手作業webツール) · [Codexスキル](#codexスキル)

## 日々の仕事

- **今日の仕事に順番をつける** → [`$work-manager`](daily-work/work-manager/SKILL.md)

  締切と新しい依頼を見て、まず何をするか決める。

- **自分への依頼を探す** → [`$task-discovery`](daily-work/task-discovery/SKILL.md)

  チャットや作業一覧から、返事や対応が必要なものを拾う。

- **次の会議に備える** → [`$meeting-follow-up`](daily-work/meeting-follow-up/SKILL.md)

  前回の約束と今回決めたいことを整理する。

- **会議で決まった作業を登録する** → [`$meeting-follow-up`](daily-work/meeting-follow-up/SKILL.md)

  担当と期限を確認し、チームの作業一覧を更新する。

- **作業を中断・再開する** → [`$work-session`](daily-work/work-session/SKILL.md)

  変更したことと、次にやることを残しておく。

- **仕事を終える前に残りを整理する** → [`$work-manager`](daily-work/work-manager/SKILL.md)

  今日残った仕事と、明日最初にやることを決める。

- **仕事の成果を日誌に書く** → [`$work-journal`](daily-work/work-journal/SKILL.md)

  自分が何をして、何ができたかを記録する。

## 案件・PCの準備

- **新しい案件を理解する** → [`$project-context`](setup/project-context/SKILL.md)

  何を作っていて、どこから作業を始めるか確認する。

- **案件の開発用ファイルをそろえる** → [`$prepare-project-workspace`](setup/prepare-project-workspace/SKILL.md)

  自分用の開発メモや、コミット前に動く自動チェックを用意する。

- **借りたPCを準備する** → [`$prepare-borrowed-computer`](setup/prepare-borrowed-computer/SKILL.md)

  作業ルールを入れ、端末からGitHubを使えるようにする。

- **開発ツールを入れる・直す** → [`$environment-manager`](setup/environment-manager/SKILL.md)

  必要なツールを入れるか、今の設定を調べて直す。

- **PCを返す前に設定を戻す** → [`$environment-manager`](setup/environment-manager/SKILL.md)

  借りている間に自分が変えた設定だけ元に戻す。

## コードの変更・提出

- **着手前に作業の範囲を整理する** → [`$task-preparation`](changes/task-preparation/SKILL.md)

  依頼された変更と、どうなれば完了かを確かめる。

- **不具合の原因を調べる** → [`$debugging`](changes/debugging/SKILL.md)

  画面のエラーやテストの失敗を再現し、原因を探す。

- **修正後の動作を確かめる** → [`$change-verification`](changes/change-verification/SKILL.md)

  修正した機能と、以前から使えていた機能の両方を試す。

- **コードをレビューする** → [`$code-review`](changes/code-review/SKILL.md)

  提出前の変更を読み、今回の変更で起きる問題を見つける。

- **PRを出す・指摘に対応する** → [`$pull-request-manager`](changes/pull-request-manager/SKILL.md)

  GitHubで変更のレビューを依頼し、提出後の指摘に対応する。

- **公開後に確かめることを整理する** → [`$pull-request-manager`](changes/pull-request-manager/SKILL.md)

  PRの変更を取り込んだあと、本番で見るべき箇所を洗い出す。

## 仕組みと作り方

- **処理の流れを図にする** → [`$structure-understanding`](technical-decisions/structure-understanding/SKILL.md)

  たとえば画面操作からデータ保存まで、どの処理を通るか図で追う。

- **設定やコマンドの動きを調べる** → [`$technical-research`](technical-decisions/technical-research/SKILL.md)

  使っているライブラリの版で、指定した設定が効くか確認する。

- **変更の影響を調べる** → [`$impact-analysis`](technical-decisions/impact-analysis/SKILL.md)

  たとえばデータ形式を変えると、どの画面や処理に影響するか確認する。

- **作り方を比べて決める** → [`$design-decision`](technical-decisions/design-decision/SKILL.md)

  実装方法を比べ、選ぶ理由と、どんな条件なら選び直すかを整理する。

## 連絡・文書

- **報告や相談の文面を書く** → [`$technical-communication`](sharing/technical-communication/SKILL.md)

  進捗や遅れ、判断してほしいことを相手に伝える。

- **手順書や仕様書を作る** → [`$technical-documentation`](sharing/technical-documentation/SKILL.md)

  担当が代わっても、作業の進め方や使い方が分かる文書にする。

## 手作業・Webツール

- **毎回の手作業を減らす** → [`$workflow-optimization`](improvement/workflow-optimization/SKILL.md)

  たとえば毎日同じ数字を2つの表に入力する手間を減らす。

- **新しい手順を広げるか決める** → [`$workflow-optimization`](improvement/workflow-optimization/SKILL.md)

  試した手順で時間やミスが減ったかを見て、ほかの担当にも使ってもらうか決める。

- **業務用のWebツールを作る・直す** → [`$web-tool`](improvement/web-tool/SKILL.md)

  たとえばブラウザーでCSVを集計する道具を作る。

- **画面を見やすく・使いやすくする** → [`$modern-web-tool`](improvement/modern-web-tool/SKILL.md)

  使いやすい製品を参考に、画面の見た目や操作を見直す。

## Codexスキル

- **Codexに仕事の手順を教える** → [`$design-agent-skill`](skill-authoring/design-agent-skill/SKILL.md)

  繰り返す作業用のスキルを作り、実際に使えるか試す。

## 複数のスキルを使うとき

たとえば、会議で「注文番号の表示を変える」と決まった場合、`$meeting-follow-up` で決まった内容を整理し、`$impact-analysis` で進行中のコード変更やテストのどこを直す必要があるか調べます。

## 配置する場所

- 個人で使う場合は `~/.agents/skills/` の配下に置きます。プロジェクトで使う場合は、そのリポジトリの `.agents/skills/popyson/` にスキル集を配置します。
- 個別に持ち運ぶ場合は `SKILL.md` と同梱の資料・スクリプトをまとめて移します。`modern-web-tool` を使う場合は、参照先の `web-tool` も同じ `improvement/` に置きます。
