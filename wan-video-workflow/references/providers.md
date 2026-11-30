# 提供元別の生成手順

入力準備・生成・再生成時に読む。数値・画面項目は2026年10月28日（日本時間）に公開資料を確認した時点の情報。利用時には当日の提供元資料と実画面で再確認する。ログイン後の決済、有料生成、実出力はスキル作成時には試していない。

## 元資料の役割と設定差

- `Wan3_20秒動画_制作手順書_v2.md`：プロットから結果修正までの創作工程と、fal.ai／Alibaba公式APIを使う案。1080p、必要に応じた音声・動画参照を含む。
- `Wan_API_20秒リール制作手順.md`：wanapi.appのPlaygroundで20秒・9:16・720p、音声なし、静止画参照で生成する具体的な運用案。

このスキルは前者を創作工程、後者を初期の実行プリセットとして統合した。雨の路地や折り鶴など元資料の記入例は作品要件ではない。原本のローカル保存場所には依存しない。

## Wan API Playground（初期提案）

Wan API（wanapi.app）はAlibaba公式とは別の独立したサービス。提供元の[モデル資料](https://wanapi.app/docs/wan-3-0)、[Playground](https://wanapi.app/models/wan-3-0#playground)、[統合ガイド](https://wanapi.app/docs/integration)、[料金表](https://wanapi.app/pricing)を参照する。

### 入力準備

開始・終了画像、清書絵コンテ、必要な追加参照画像をPNG/JPEG等で揃える。確認時点では画像は合計10枚以内、各20MB以下。コマを個別画像に分けた場合も全枚数に含める。開始・終了画像を9:16に揃え、実寸法を確認する。

Referencesでは開始・終了画像は参照であり、first/last指定による固定ではない。両方式は併用しない。テキスト絵コンテは英語プロンプトに統合し、標準運用ではDocument／Web pageを使わない。

### 設定表

| 項目 | 制作プリセット |
| --- | --- |
| モデル | `wan3.0-video`（Wan 3.0） |
| 入力画面 | Form |
| Input mode | References |
| Reference images | 確定した番号表の順番 |
| Resolution | 720p |
| Aspect ratio | 9:16 |
| Duration / Seconds | Fixed / 20 |
| Generate audio | No |
| nsfw checker | On |
| Seed | 空欄。後で返却値があれば記録 |
| Enhance prompt | No。詳細な時間指示を自動拡張させない初期案 |
| Reference videos / audio / Document / Web page | 空欄 |

ユーザーが変更した条件は明示的に上書きする。サービスの初期値のままにせず、比率・尺・解像度・音声を入力後に読み直す。Image Nの指示は実際の内容説明を添える。

### 費用と送信

2026年10月28日の料金確認例：720p・checker Onは1秒$0.055、動画参照なしの20秒は **$1.10**。料金表の比較用Official list priceと取り違えない。固定価格として約束せず、画面のEstimated maximumを優先する。入力動画を追加する場合はその秒数も課金対象。音声をオフにしても単価は下がらない。[料金の根拠](https://wanapi.app/pricing)

1. ログイン・必要な入金をユーザーに行ってもらう。Playgroundはアカウント残高を使用し、ブラウザへAPIキーを貼り付ける必要はない。
2. 入力素材、プロンプト、設定、表示見積が承認範囲内であることを確認する。見積が違えば設定と当日の料金を照合する。
3. Generate videoを1回押し、タスクIDとモデルを記録する。送信結果不明なら履歴を確認する。
4. 既存タスクを追跡する。失敗時の課金・予約残高はタスクと残高画面で確認し、返金済みと推測しない。
5. 自分のタスクの完成動画を保存する。生成前のPreviewはサンプルであり、成果物ではない。結果URLの期限にも注意する。

## fal.aiを選んだ場合

[Wan 3.0 Reference-to-Video](https://fal.ai/models/alibaba/wan-3.0/reference-to-video)と[API資料](https://fal.ai/models/alibaba/wan-3.0/reference-to-video/api)を使う。元資料の1080p案をユーザーの確定した720p等に勝手に適用しない。

現行のスキーマ／画面で、画像の入力順、20秒指定、比率、解像度、音声、Prompt Expansion相当の項目を確認する。Thinking等の項目は存在と意味を確認できるまで操作を指示しない。スキル作成時はAPIページの動的スキーマを取得できておらず、具体的なリクエスト例は固定していない。

料金、入力制限、タスク状態、結果の保存はfal.ai自身の仕様を使う。Wan APIのフィールド名や価格を流用しない。厳密な端点指定が必要なら、[Image-to-Video](https://fal.ai/models/alibaba/wan-3.0/image-to-video)側の現在の対応を確認する。

## Alibaba公式APIを選んだ場合

[Wan3.0 API仕様](https://www.alibabacloud.com/help/en/model-studio/wan3-video-generation-api-reference)と[プロンプトガイド](https://www.alibabacloud.com/help/en/model-studio/wan3-video-generation-prompt-guide)を確認する。

確認時点では`wan3.0-video`、`input.media`に参照素材、`parameters`に尺・比率・解像度等を渡す。公式の解像度表記は`720P`／`1080P`のように大文字。リージョン、エンドポイント、資格情報の対応、現在のリクエスト構造を確認し、Wan APIのJSONを流用しない。

静止画は最大10枚。動画参照を使う場合、確認時点では入力動画合計＋出力尺が30秒以内なので、20秒出力なら入力動画合計は10秒以内。画像・動画は種類ごとに番号が付く。制限は生成時に再確認する。[入力と時間の根拠](https://www.alibabacloud.com/help/en/model-studio/wan3-video-generation-api-reference)

API実装が必要になった場合のみ、検証した最小リクエストとタスク照会処理を用意する。利用環境の安全な資格情報設定を使い、サンプルに実キーを埋め込まない。

## 共通の停止条件

提供元の仕様が確認できない、要求された入力方式が両立しない、見積が承認額を超える、前回タスクの結果が不明、同じ失敗が繰り返される場合は、有料送信を止めて問題と選択肢を示す。準備済みの素材・プロンプト・記録は維持する。勝手に提供元・モデル・チェック設定を切り替えない。
