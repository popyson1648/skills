# 記録・プロンプトの型

必要な型だけ使う。角括弧は記入位置であり、完成したプロンプトには残さない。表はユーザーへの一括質問票ではなく、エージェントが会話から埋める作業資料。

## 制作記録 `production.md`

```markdown
# [作品名]

## 現在地
- 工程・状態：[提案中／レビュー待ち／確定／生成待ち／修正中／採用]
- 最新の確定版：[版]
- ユーザーの確定事項：[内容]
- 仮定・未確定：[内容]
- 次の作業と必要な判断：[内容]

## 制作条件
- 用途・見せたいこと：[内容]
- 尺／比率／解像度：[値]
- 提供元／モデル／入力方式：[値]
- 画風・光・色：[内容]
- ワンカット／複数ショット：[値]
- セリフ・音声・後付けBGM：[内容]
- 維持する人物・商品・小物・背景：[内容]
- 許可された実行範囲：[素材制作／アップロード／有料生成など]
- 有料生成の上限：[金額・通貨、回数、承認された設定と版]
- 使用済み回数／確認済み料金／結果不明のタスク：[値]
- 仕様・料金の確認日と参照URL：[内容]

## プロット
[開始状態 → きっかけ → 必須の出来事 → 終了状態]

## ビートシート
| ID | 時間 | 画面内の動作 | カメラ・画角 | 終了状態 | 対応するコマ・画像 |
| --- | --- | --- | --- | --- | --- |
| B1 | [開始–終了秒] | [動作] | [画角] | [状態] | [参照] |

## 入力素材（実際のアップロード順）
| 番号 | ファイルと版 | 役割・内容 | 優先する特徴 | 寸法・容量・確認状態 |
| --- | --- | --- | --- | --- |
| Image 1 | [実パス] | [役割・内容] | [特徴] | [実測値] |

## プロンプトと設定
- 英語プロンプト：[ファイルと版]
- 確定した設定：[設定表またはファイル]

## 生成履歴
| 実行 | 提供元・モデル | タスクID | 素材・プロンプト版 | 設定・seed | 見積／実額 | 状態・出力パス |
| --- | --- | --- | --- | --- | --- | --- |
| [番号] | [値] | [返却値] | [版] | [値] | [確認できた額] | [状態] |

## レビューと変更
| 時刻 | 期待 | 実際 | 修正対象・変更内容 | ユーザー判断 |
| --- | --- | --- | --- | --- |
| [秒] | [状態] | [観察] | [内容] | [採用／修正など] |

## 最終確認
- 尺・解像度・比率：[実測値と確認方法]
- 映像・必要な音声：[確認方法と範囲]
- 採用ファイル：[パス]
- 未解決事項：[内容]
```

支払い情報・APIキー・セッション情報を記録しない。実料金が不明なら見積と区別する。タスクが結果不明なら、予算計算上は未使用扱いに戻さず確認する。

## 英語プロンプト

ビートシートから時間区間を転記し、各区間に見える動作と終了状態を書く。以下の3画像構成は例で、実際の画像数と役割に合わせて書き換える。

```text
Create a [duration]-second [single continuous take / cinematic multi-shot sequence].
Aspect ratio: [ratio].
Visual style: [style].
Lighting and mood: [lighting, palette, mood].

REFERENCE ROLES, IN UPLOAD ORDER
Image 1 shows [concrete description]. Use it as the visual target for the opening composition and initial state.
Image 2 shows [concrete description]. Use it as the visual target for the ending composition and final state.
Image 3 shows [concrete description of the ordered storyboard]. Follow its action order, framing and spatial relationships. Do not render its panel grid, borders, labels or annotations.
[Add one line for each actual additional reference, explaining its role and the details it should preserve.]

TIMELINE
[start]–[end]s: [subject, observable action, camera/framing, resulting state].
[Repeat for every approved beat, covering the complete duration.]

CONTINUITY
Keep [specific identity, outfit, prop shape, environment layout, lighting and screen direction] consistent.
[Explain which reference controls appearance and which controls motion if they differ.]

[AUDIO — include only when enabled and wanted]
[Speaker, exact dialogue if needed, timing, ambience and sound effects.]

AVOID
[Only concrete unwanted elements relevant to the scene.]
```

生成音声なしならAUDIO節を削除し、音声設定との矛盾をなくす。文字を後編集で入れる作品なら、映像生成には追加文字・字幕を入れない指示を付ける。動画参照を実際に使う場合だけ、`Video 1`などの役割を加える。

## 生成前に提示する短い確認

> 入力は［素材版と画像番号表］、プロンプトは［版］です。［提供元・モデル・入力方式］で、［尺・比率・解像度・音声］を生成します。現在の見積は1回［額］、予定は［回数］回で最大［額］です。

承認が未取得なら、この具体的な内容を確認してもらう。既に同条件・同予算で承認済みなら、承認範囲の記録と照合して実行する。
