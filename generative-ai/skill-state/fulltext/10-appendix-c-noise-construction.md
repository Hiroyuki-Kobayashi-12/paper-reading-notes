# Appendix C. Noise Construction (Experiment 2)（付録C：ノイズの構成（実験2））

## 原文（English）

In Experiment 2, we evaluate the runtimes' resilience to dense, irrelevant contextual noise. Real-world systems rarely provide clean, perfectly isolated observation spaces; agents must constantly filter out background telemetry, sensor logs, and system chatter to execute their instructions.

To isolate the problem of Attention Drag, the experiments in this paper exclusively focus on Condition 1: Irrelevant Context.

### C.1 Noise Properties

For Condition 1 evaluations across both environments, the injected noise strings are defined by three strict properties:

1. **Randomly Generated:** Values such as battery percentages, temperatures, server IDs, and CPU loads are sampled uniformly at random during each execution step.
2. **Strictly Irrelevant:** The semantic meaning of the noise has absolutely no bearing on the agent's primary task (e.g., fulfilling warehouse orders or fixing CI pipelines).
3. **Non-State-Altering:** The noise events never actually change the underlying ground-truth world state. They are purely observational distractors appended to the environment's response payload under a `--- BACKGROUND TELEMETRY ---` header.

### C.2 Environment 1 (Warehouse) Distractors

To simulate a realistic noisy warehouse, the generator randomly selects from the following categories to inject irrelevant strings into the agent's observation space:

#### 1. Robot Telemetry Logs

Simulates continuous pinging from automated warehouse robots navigating the floor.

```
Battery: 85%, Temperature: 45 C, CPU Load: 72%,
Speed: 1.2 m/s, Nav Confidence: 95.4%
```

#### 2. Environmental Sensor Logs

Simulates passive HVAC and ambient sensor readings.

```
[Sensor] Humidity: 45%, Temp: 22.3 C, Light: 310 lux, CO2: 450 ppm
```

#### 3. Camera OCR / Vision Logs

Simulates background security camera or computer-vision object detection events.

```
[Camera OCR] Forklift parked.
[Camera OCR] Worker entered Zone A.
[Camera OCR] Safety Vest Detected.
```

### C.3 Environment 2 (Software Repository) Distractors

To simulate a noisy, enterprise-scale software engineering environment, the generator continuously injects irrelevant cloud infrastructure syslog telemetry into the agent's terminal observations.

#### Syslog Telemetry

Simulates passive health-checks and CPU load warnings from disconnected remote servers running in the background.

```
[Syslog] Server-42 CPU load: 88%, RAM usage: 71%
[Syslog] Server-17 CPU load: 12%, RAM usage: 45%
[Syslog] Server-91 CPU load: 99%, RAM usage: 89%
```

**Example Corrupted Observation (Software, 3 Events):**

```
Latest Observation:
CI Pipeline Failed for PR #3. Linter error on line 42.

--- BACKGROUND TELEMETRY ---

[Syslog] Server-42 CPU load: 88%, RAM usage: 71%
[Syslog] Server-17 CPU load: 12%, RAM usage: 45%
[Syslog] Server-91 CPU load: 99%, RAM usage: 89%
```

## 直訳

実験2（Experiment 2）では、密で無関係なコンテキストノイズ（dense, irrelevant contextual noise）に対するランタイムの回復力（resilience）を評価する。実世界のシステムが、クリーンで完全に分離された観測空間を提供することは稀である。エージェントは、指示を実行するために、背景テレメトリ（background telemetry）、センサーログ、システムの雑音（system chatter）を常にフィルタリングし続けなければならない。

Attention Drag（アテンションの引きずり）の問題を分離するために、本論文の実験は Condition 1：Irrelevant Context（無関係なコンテキスト）に専ら焦点を当てる。

### C.1 ノイズの性質（Noise Properties）

両環境にわたる Condition 1 の評価において、注入されるノイズ文字列は3つの厳格な性質によって定義される。

1. **ランダムに生成される（Randomly Generated）：** バッテリーの割合、温度、サーバーID、CPU負荷などの値は、各実行ステップの間に一様にランダム（uniformly at random）にサンプリングされる。
2. **厳密に無関係（Strictly Irrelevant）：** ノイズの意味的な内容は、エージェントの主要タスク（例：倉庫の注文の処理や CI パイプラインの修正）とは絶対に何の関係もない。
3. **状態を変えない（Non-State-Altering）：** ノイズイベントは、根底にある正解の世界状態（ground-truth world state）を実際に変更することは決してない。それらは純粋に観測上の妨害要素（observational distractors）であり、`--- BACKGROUND TELEMETRY ---` ヘッダーの下で環境の応答ペイロード（response payload）に追記される。

### C.2 Environment 1（Warehouse）の妨害要素

現実的でノイズの多い倉庫をシミュレートするために、生成器は以下のカテゴリからランダムに選択し、無関係な文字列をエージェントの観測空間へ注入する。

#### 1. ロボットテレメトリログ（Robot Telemetry Logs）

フロアを移動する自動化された倉庫ロボットからの継続的なピング（pinging）をシミュレートする。

```
Battery: 85%, Temperature: 45 C, CPU Load: 72%,（バッテリー：85%、温度：45 C、CPU負荷：72%）
Speed: 1.2 m/s, Nav Confidence: 95.4%（速度：1.2 m/s、ナビゲーション信頼度：95.4%）
```

#### 2. 環境センサーログ（Environmental Sensor Logs）

受動的な HVAC（空調）と周囲のセンサー読み取りをシミュレートする。

```
[Sensor] Humidity: 45%, Temp: 22.3 C, Light: 310 lux, CO2: 450 ppm（[センサー] 湿度：45%、温度：22.3 C、光：310 lux、CO2：450 ppm）
```

#### 3. カメラ OCR／ビジョンログ（Camera OCR / Vision Logs）

背景のセキュリティカメラやコンピュータビジョンの物体検出イベントをシミュレートする。

```
[Camera OCR] Forklift parked.（フォークリフトが駐車している）
[Camera OCR] Worker entered Zone A.（作業員がゾーンAに入った）
[Camera OCR] Safety Vest Detected.（安全ベストを検出した）
```

### C.3 Environment 2（Software Repository）の妨害要素

ノイズの多いエンタープライズ規模のソフトウェアエンジニアリング環境をシミュレートするために、生成器は無関係なクラウドインフラの syslog テレメトリを、エージェントのターミナル観測へ継続的に注入する。

#### Syslog テレメトリ

バックグラウンドで動作する切断されたリモートサーバーからの、受動的なヘルスチェックと CPU 負荷の警告をシミュレートする。

```
[Syslog] Server-42 CPU load: 88%, RAM usage: 71%
[Syslog] Server-17 CPU load: 12%, RAM usage: 45%
[Syslog] Server-91 CPU load: 99%, RAM usage: 89%
```

**汚染された観測の例（ソフトウェア、3イベント）：**

```
Latest Observation:（最新の観測）
CI Pipeline Failed for PR #3. Linter error on line 42.（PR #3 の CI パイプラインが失敗した。42行目のリンタエラー）

--- BACKGROUND TELEMETRY ---

[Syslog] Server-42 CPU load: 88%, RAM usage: 71%
[Syslog] Server-17 CPU load: 12%, RAM usage: 45%
[Syslog] Server-91 CPU load: 99%, RAM usage: 89%
```

## 章まとめ

- 実験2のノイズは「Attention Drag」を分離するための Condition 1（無関係なコンテキスト）に限定される。
- ノイズの3性質：①各ステップで一様ランダムに生成される、②タスクと意味的に完全に無関係、③正解の世界状態を変えず、`--- BACKGROUND TELEMETRY ---` ヘッダー以下に追記されるだけ。
- Warehouse の妨害要素は3種：ロボットテレメトリ、環境センサー、カメラOCRログ。
- Software Repository の妨害要素は、無関係なサーバーの syslog テレメトリ（CPU負荷・RAM使用率）で、本物の観測（CI失敗など）の後ろに混入される。

## 確認メモ

- コードブロック内のログ文字列は、arXiv HTML のテキスト抽出で空白が正規化されていたため、原文の値（数値・単位）を変えない範囲で整形して再現した。
