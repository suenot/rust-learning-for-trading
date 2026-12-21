<p align="center">
  <img src="assets/cover-en.svg" alt="Rust for Algorithmic Trading: 365 chapters from cargo new to a production trading system" width="100%">
</p>

<p align="center"><b>English</b> · <a href="README.ru.md">Русский</a></p>

# Rust for Algorithmic Trading

A year-long course that teaches Rust by building trading software. One chapter a day, from `cargo new` to a production trading system. Every Rust idea is tied to something a trader already knows: ownership is who holds the asset, a lifetime is how long an order lives, a channel is a feed between desks.

**326 of 365 chapters are written.** Each one exists in full in English and in Russian. See [Status](#status) for the gaps.

## Who it is for

- You can program in any language and want Rust to stick, through tasks that look like real work.
- You trade, or build for traders, and want to see how a fast and safe trading system is put together.
- You do not need to know Rust or finance. Each chapter opens with an analogy and moves in small steps.

## What a chapter looks like

Every chapter is a Markdown file per language: `chapters/<day>-<topic>/en.md` and `ru.md`.

1. **Trading analogy.** The idea in market terms, before any syntax.
2. **The concept in small steps**, with code.
3. **A practical trading example** that uses it.
4. **What we learned**, then **Homework**.
5. **Navigation** to the previous and next day.

## The path

Twelve months, one theme each. Every month ends with a project, and the projects add up to a trading system by Day 365.

| Month | Days | Theme | You build |
|---|---|---|---|
| 1 | 1–31 | **First Steps.** Install, Cargo, variables, types, functions, branching and loops, user input. | Position Size Calculator (planned) |
| 2 | 32–59 | **Ownership.** Ownership, borrowing, lifetimes, slices, Rc and RefCell: the core idea of Rust. | [Trading Position Manager](chapters/059-project-trading-position-manager/en.md) |
| 3 | 60–90 | **Data Structures.** Structs, enums, Option and Result, Vec, HashMap, BTreeMap, queues and heaps. | [Order Book](chapters/090-project-order-book/en.md) |
| 4 | 91–120 | **Error Handling.** panic, Result chains, thiserror, anyhow, retries, circuit breaker. | [Resilient Exchange API Client](chapters/120-robust-exchange-api-client/en.md) |
| 5 | 121–151 | **Working with Data.** Files, JSON, CSV, serde, time zones, configuration, logging. | [Historical Data Loader](chapters/151-historical-data-loader/en.md) |
| 6 | 152–181 | **Concurrency.** Threads, channels, Arc and Mutex, atomics, rayon, crossbeam. | [Multi-Exchange Data Collector](chapters/181-multi-exchange-data-collector/en.md) |
| 7 | 182–212 | **Async and Networking.** tokio, HTTP clients, WebSocket, async channels. | [Real-Time Price Monitor](chapters/212-realtime-price-monitor/en.md) |
| 8 | 213–243 | **Databases.** SQL, transactions, PostgreSQL, sqlx, Diesel, Redis. | [Trading History Storage](chapters/243-trading-history-storage/en.md) |
| 9 | 244–274 | **Trading Algorithms.** OHLCV candles, SMA, MACD, stochastic, strategies, position sizing, volatility. | [Indicators Library](chapters/274-project-indicators-library/en.md) |
| 10 | 275–304 | **Backtesting.** Replaying candles, commissions, metrics, walk-forward, grid search, Monte Carlo. | [Backtesting Engine](chapters/304-project-backtesting-engine/en.md) |
| 11 | 305–334 | **Optimization.** Profiling, micro-optimizations, SIMD, PGO, zero-copy, tail latency. | [High-Performance Matcher](chapters/334-project-high-performance-matcher/en.md) |
| 12 | 335–365 | **Production.** Bot architecture, graceful shutdown, tracing, Docker, CI, monitoring, Kubernetes, post-mortems. | [The Whole System](chapters/365-final-putting-it-all-together/en.md) |

## How to use it

1. Install Rust. Day 1 walks through it.
2. Read one chapter a day. Type the code into a fresh `cargo new` project instead of pasting it.
3. Change the code, break it on purpose, read what the compiler says.
4. Do the homework, then build the month project.

Chapters are Markdown with code, not one Cargo workspace, so there is no single `cargo run` for the whole course. A few chapters carry an `experiments/` folder with test code.

## Status

326 of 365 chapters are written; 39 are still to do: days 16, 18–21, 23–43, 65, 125, 155, 157–158, 186, 204–205, 208, 210–211, 250, 263.

Gaps hurt most in Month 1 and Month 2 (control flow, constants, input, the start of ownership), because that is where a beginner starts. Missing chapters are tracked in [#599](https://github.com/suenot/rust-learning-for-trading/issues/599); the titles in the tables below are the plan.

## All chapters

<details>
<summary>Month 1 · First Steps · 1–31 · 17/31 written</summary>

| Day | Theme |
|---|---|
| 001 | [Installing Rust: Setting Up Your Trading Workstation](chapters/001-installing-rust/en.md) |
| 002 | [Hello, Trading World! Your First Program](chapters/002-hello-trading-world/en.md) |
| 003 | [Cargo: Project Manager Like a Portfolio Manager](chapters/003-cargo-project-manager/en.md) |
| 004 | [Variables: Storing Asset Prices](chapters/004-variables-asset-prices/en.md) |
| 005 | [Immutability: The Deal Price is Locked](chapters/005-immutability-locked-price/en.md) |
| 006 | [Data Types: Price, Quantity, Ticker Symbol](chapters/006-data-types/en.md) |
| 007 | [Integers: Counting Shares](chapters/007-integers-counting-shares/en.md) |
| 008 | [Floating Point: Precise Bitcoin Price](chapters/008-floating-point-bitcoin-price/en.md) |
| 009 | [Booleans: Is the Market Open or Closed?](chapters/009-booleans-market-status/en.md) |
| 010 | [Characters and Strings: Tickers AAPL, BTC, ETH](chapters/010-strings-tickers/en.md) |
| 011 | [Tuples: Bid and Ask Price Together](chapters/011-tuples-bid-ask/en.md) |
| 012 | [Arrays: Last 10 Closing Prices](chapters/012-arrays-closing-prices/en.md) |
| 013 | [Functions: Calculating Trade Profit](chapters/013-functions-trade-profit/en.md) |
| 014 | [Function Parameters: Entry and Exit Price](chapters/014-function-parameters/en.md) |
| 015 | [Return Values: Function Returns PnL](chapters/015-return-values-pnl/en.md) |
| 016 | Comments: Documenting Trading Logic *(planned)* |
| 017 | [If Conditions: To Buy or To Sell?](chapters/017-if-conditions-buy-or-sell/en.md) |
| 018 | else and else if: Three Market Scenarios *(planned)* |
| 019 | loop: Endless Price Monitoring *(planned)* |
| 020 | while: Waiting for Target Price *(planned)* |
| 021 | for: Iterating Through Daily Trades *(planned)* |
| 022 | [Range: Prices from 100 to 200](chapters/022-range-prices/en.md) |
| 023 | break: Exit at Take Profit *(planned)* |
| 024 | continue: Skip Losing Trades in Report *(planned)* |
| 025 | match: Determining Order Type *(planned)* |
| 026 | Constants: Fixed Exchange Fee *(planned)* |
| 027 | Shadowing: Updating Price with Same Name *(planned)* |
| 028 | User Input: Trader Enters Position Size *(planned)* |
| 029 | String Parsing: Converting Input to Number *(planned)* |
| 030 | Simple Profit Calculator *(planned)* |
| 031 | Project: Position Size Calculator *(planned)* |

</details>

<details>
<summary>Month 2 · Ownership · 32–59 · 16/28 written</summary>

| Day | Theme |
|---|---|
| 032 | Stack and Heap: Short and Long-term Investments *(planned)* |
| 033 | Ownership: Who Holds the Asset *(planned)* |
| 034 | Move: Selling the Asset *(planned)* |
| 035 | Clone: Copying the Portfolio *(planned)* |
| 036 | Copy: Light Types Like Cash *(planned)* |
| 037 | References: Looking at Someone's Portfolio *(planned)* |
| 038 | Borrowing: Temporary Data Access *(planned)* |
| 039 | Mutable References: Editing Someone's Order *(planned)* |
| 040 | One Mutable Reference Rule *(planned)* |
| 041 | Rule: No Mixing References *(planned)* |
| 042 | Dangling References *(planned)* |
| 043 | Lifetimes: How Long Does an Order Live *(planned)* |
| 044 | [Lifetime Annotations: 'a in Functions](chapters/044-lifetime-annotations/en.md) |
| 045 | [Lifetime Elision: When Rust Figures It Out](chapters/045-lifetime-elision/en.md) |
| 046 | [Multiple Lifetime Parameters](chapters/chapter-046-multiple-lifetime-parameters/en.md) |
| 047 | ['static: Data Lives Forever Like Market History](chapters/047-static-lifetime/en.md) |
| 048 | [String Slices: Part of Exchange Name](chapters/048-string-slices/en.md) |
| 049 | [Array Slices: Part of Price Series](chapters/049-array-slices/en.md) |
| 050 | [Ownership Practice: Trade Analysis Function](chapters/050-ownership-practice-trade-analysis-function/en.md) |
| 051 | [Reference Practice: Portfolio Analysis](chapters/051-reference-practice-portfolio-analysis/en.md) |
| 052 | [Slice Practice: Partial History Analysis](chapters/052-slice-practice/en.md) |
| 053 | [Pattern: Data In and Out](chapters/053-pattern-data-in-out/en.md) |
| 054 | [Pattern: Borrow, Don't Own](chapters/054-borrow-dont-own/en.md) |
| 055 | [Debugging Ownership Issues](chapters/055-debugging-ownership-issues/en.md) |
| 056 | [Rc: Multiple Owners of One Asset](chapters/056-rc-shared-ownership/en.md) |
| 057 | [RefCell: Mutate Through Immutable Reference](chapters/057-refcell-mutate-through-immutable/en.md) |
| 058 | [Weak: Weak References to Related Orders](chapters/058-weak/en.md) |
| 059 | [Project: Trading Position Manager](chapters/059-project-trading-position-manager/en.md) |

</details>

<details>
<summary>Month 3 · Data Structures · 60–90 · 30/31 written</summary>

| Day | Theme |
|---|---|
| 060 | [Structs: Creating Order Type](chapters/060-structs-order-type/en.md) |
| 061 | [Struct Fields: Price, Volume, Direction](chapters/061-struct-fields/en.md) |
| 062 | [Creating Instance: New Order](chapters/062-creating-instance-new-order/en.md) |
| 063 | [Methods: order.execute()](chapters/063-methods/en.md) |
| 064 | [Associated Functions: Order::new()](chapters/064-associated-functions-order-new/en.md) |
| 065 | Multiple impl Blocks *(planned)* |
| 066 | [Tuple Structs: Price(f64)](chapters/066-tuple-structs/en.md) |
| 067 | [Unit-like Structs: State Markers](chapters/067-unit-like-structs-state-markers/en.md) |
| 068 | [Field Privacy: Hiding Internal State](chapters/068-field-privacy/en.md) |
| 069 | [Getters and Setters: Controlling Price Access](chapters/069-getters-and-setters/en.md) |
| 070 | [Enum: OrderSide — Buy or Sell](chapters/070-enum-order-side/en.md) |
| 071 | [Enum with Data: OrderType with Parameters](chapters/071-enum-with-data-order-type/en.md) |
| 072 | [Option: Price Might Be Missing](chapters/072-option-price-missing/en.md) |
| 073 | [Option Methods: unwrap, expect, unwrap_or](chapters/073-option-methods-unwrap-expect-unwrap-or/en.md) |
| 074 | [Option with map and and_then](chapters/074-option-map-and-then/en.md) |
| 075 | [Result: Operation Can Fail](chapters/075-result-operation-can-fail/en.md) |
| 076 | [Result Methods: Handling Errors](chapters/076-result-methods/en.md) |
| 077 | [? Operator: Propagating Errors Up](chapters/077-question-operator-error-propagation/en.md) |
| 078 | [Custom Error Types: TradingError](chapters/078-custom-error-types-trading-error/en.md) |
| 079 | [Vec: Dynamic List of Trades](chapters/079-vec-dynamic-list-of-trades/en.md) |
| 080 | [Vec Methods: push, pop, get, len](chapters/080-vec-methods/en.md) |
| 081 | [Iterating Vec: Going Through All Orders](chapters/081-iterating-vec-orders/en.md) |
| 082 | [HashMap: Portfolio Asset → Quantity](chapters/082-hashmap-portfolio-asset-quantity/en.md) |
| 083 | [HashMap Methods: insert, get, remove](chapters/083-hashmap-methods/en.md) |
| 084 | [Entry API: Update or Insert](chapters/084-entry-api-update-or-insert/en.md) |
| 085 | [HashSet: Unique Tickers in Portfolio](chapters/085-hashset-unique-tickers/en.md) |
| 086 | [BTreeMap: Sorted Prices](chapters/086-btreemap-sorted-prices/en.md) |
| 087 | [VecDeque: Order Queue](chapters/087-vecdeque-order-queue/en.md) |
| 088 | [BinaryHeap: Priority Queue](chapters/088-binary-heap/en.md) |
| 089 | [Combining Structs: Exchange Contains Orders](chapters/089-combining-structs-exchange-contains-orders/en.md) |
| 090 | [Project: Order Book](chapters/090-project-order-book/en.md) |

</details>

<details>
<summary>Month 4 · Error Handling · 91–120 · 30/30 written</summary>

| Day | Theme |
|---|---|
| 091 | [panic!: Something Went Very Wrong](chapters/091-panic-something-went-wrong/en.md) |
| 092 | [When to Panic: Unrecoverable Errors](chapters/092-when-to-panic/en.md) |
| 093 | [RUST_BACKTRACE: Investigating the Crash](chapters/093-rust-backtrace/en.md) |
| 094 | [Result Deeper: Ok and Err](chapters/094-result-deeper-ok-err/en.md) |
| 095 | [match on Result: Handling Both Cases](chapters/095-match-on-result/en.md) |
| 096 | [if let with Result: When You Only Need Success](chapters/096-if-let-with-result/en.md) |
| 097 | [while let: Process While Successful](chapters/097-while-let/en.md) |
| 098 | [Result Method Chaining](chapters/098-result-method-chaining/en.md) |
| 099 | [map_err: Transforming Error Type](chapters/099-map-err-transforming-error-type/en.md) |
| 100 | [ok_or: Converting Option to Result](chapters/100-ok-or/en.md) |
| 101 | [Multiple Error Types in Function](chapters/101-multiple-error-types/en.md) |
| 102 | [Box<dyn Error>: Any Error](chapters/102-box-dyn-error/en.md) |
| 103 | [thiserror: Creating Beautiful Errors](chapters/103-thiserror-beautiful-errors/en.md) |
| 104 | [anyhow: Simple Error Handling](chapters/104-anyhow/en.md) |
| 105 | [Error Context: with_context()](chapters/105-error-context-with-context/en.md) |
| 106 | [Logging Trading Errors](chapters/106-logging-trading-errors/en.md) |
| 107 | [Recovering from Errors](chapters/107-recovering-from-errors/en.md) |
| 108 | [Retry Logic: Repeating Failed Requests](chapters/108-retry-logic/en.md) |
| 109 | [Circuit Breaker: Cascade Failure Protection](chapters/109-circuit-breaker/en.md) |
| 110 | [Graceful Degradation: Working Without Some Data](chapters/110-graceful-degradation/en.md) |
| 111 | [Input Validation: Checking Order](chapters/111-input-validation-order-check/en.md) |
| 112 | [Newtype Pattern for Validation](chapters/112-newtype-validation/en.md) |
| 113 | [Builder Pattern for Complex Structs](chapters/113-builder-pattern/en.md) |
| 114 | [Testing Errors: Verifying Handling](chapters/114-testing-errors-verifying-handling/en.md) |
| 115 | [Mocking Errors in Tests](chapters/115-mocking-errors-tests/en.md) |
| 116 | [Documenting Possible Errors](chapters/116-documenting-possible-errors/en.md) |
| 117 | [Errors in Async Code (Preview)](chapters/117-errors-async-code/en.md) |
| 118 | [Pattern: Fail Fast](chapters/118-pattern-fail-fast/en.md) |
| 119 | [Pattern: Error as Value](chapters/119-error-as-value/en.md) |
| 120 | [Project: Robust Exchange API Client](chapters/120-robust-exchange-api-client/en.md) |

</details>

<details>
<summary>Month 5 · Working with Data · 121–151 · 30/31 written</summary>

| Day | Theme |
|---|---|
| 121 | [Reading File: Loading Price History](chapters/121-reading-file-price-history/en.md) |
| 122 | [Writing to File: Saving Trades](chapters/122-writing-to-file-saving-trades/en.md) |
| 123 | [Line by Line: Parsing CSV Manually](chapters/123-line-by-line-csv/en.md) |
| 124 | [BufReader and BufWriter: Efficient I/O](chapters/124-bufreader-bufwriter-efficient-io/en.md) |
| 125 | std::fs: File Operations *(planned)* |
| 126 | [Path and PathBuf: File Paths](chapters/126-path-pathbuf-file-paths/en.md) |
| 127 | [Serialization: serde Introduction](chapters/127-serde-introduction/en.md) |
| 128 | [JSON: Exchange API Format](chapters/128-json-exchange-api/en.md) |
| 129 | [serde_json: Parsing Exchange Response](chapters/129-serde-json-exchange-response/en.md) |
| 130 | [Nested JSON Structures](chapters/130-nested-json-structures/en.md) |
| 131 | [Optional JSON Fields](chapters/131-optional-json-fields/en.md) |
| 132 | [#[serde(rename)]: Different Field Names](chapters/132-serde-rename/en.md) |
| 133 | [CSV: Loading Historical Data](chapters/133-csv-loading-historical-data/en.md) |
| 134 | [csv Crate: Reading OHLCV](chapters/134-csv-crate-reading-ohlcv/en.md) |
| 135 | [Date Parsing: chrono Crate](chapters/135-date-parsing-chrono/en.md) |
| 136 | [Timezones: UTC and Local Time](chapters/136-timezones-utc-local/en.md) |
| 137 | [Timestamp: Unix Time for Exchanges](chapters/137-timestamp-unix-time/en.md) |
| 138 | [Duration: Time Between Trades](chapters/138-duration-time-between-trades/en.md) |
| 139 | [Time Formatting](chapters/139-time-formatting/en.md) |
| 140 | [TOML: Trading Bot Configuration](chapters/140-toml-trading-bot-config/en.md) |
| 141 | [Environment Variables: API Secrets](chapters/141-environment-variables-api-secrets/en.md) |
| 142 | [dotenv: Convenient Dev Configs](chapters/142-dotenv-convenient-dev-configs/en.md) |
| 143 | [Command Line Arguments: clap](chapters/143-clap-command-line-arguments/en.md) |
| 144 | [Logging: log and env_logger](chapters/144-logging-log-env-logger/en.md) |
| 145 | [Logging Levels for Trading](chapters/145-logging-levels-trading/en.md) |
| 146 | [Structured Logs: tracing](chapters/146-structured-logs-tracing/en.md) |
| 147 | [Log Rotation: Daily Logs](chapters/147-log-rotation-daily/en.md) |
| 148 | [Data Compression: Large Files](chapters/148-data-compression-large-files/en.md) |
| 149 | [Streaming Data Processing](chapters/149-streaming-data-processing/en.md) |
| 150 | [Memoization: Caching Results](chapters/150-memoization-caching/en.md) |
| 151 | [Project: Historical Data Loader](chapters/151-historical-data-loader/en.md) |

</details>

<details>
<summary>Month 6 · Concurrency · 152–181 · 27/30 written</summary>

| Day | Theme |
|---|---|
| 152 | [Threads: Watching Exchanges in Parallel](chapters/152-threads-watching-exchanges/en.md) |
| 153 | [std::thread::spawn: Starting a Thread](chapters/153-thread-spawn/en.md) |
| 154 | [join: Waiting for Thread Completion](chapters/154-join-thread-completion/en.md) |
| 155 | move Closures: Passing Data to Thread *(planned)* |
| 156 | [Channels mpsc: Order Queue](chapters/156-channels-mpsc-order-queue/en.md) |
| 157 | Sender and Receiver: Who Sends, Who Receives *(planned)* |
| 158 | Multiple Senders *(planned)* |
| 159 | [sync_channel: Bounded Queue](chapters/159-sync-channel-bounded-queue/en.md) |
| 160 | [Mutex: One Trader Edits Position](chapters/160-mutex-one-trader-edits-position/en.md) |
| 161 | [Arc: Shared Access Between Threads](chapters/161-arc-shared-access/en.md) |
| 162 | [Arc<Mutex<T>>: Shared Mutable Structure](chapters/162-arc-mutex-shared-state/en.md) |
| 163 | [RwLock: Many Readers, One Writer](chapters/163-rwlock-many-readers-one-writer/en.md) |
| 164 | [Deadlock: When Threads Block Each Other](chapters/164-deadlock-threads-block/en.md) |
| 165 | [Avoiding Deadlock: Lock Ordering](chapters/165-avoiding-deadlock-lock-ordering/en.md) |
| 166 | [Atomics: Atomic Operations](chapters/166-atomics-atomic-operations/en.md) |
| 167 | [AtomicBool: Bot Stop Flag](chapters/167-atomicbool-bot-stop-flag/en.md) |
| 168 | [AtomicU64: Trade Counter](chapters/168-atomicu64-trade-counter/en.md) |
| 169 | [Ordering: Visibility Guarantees](chapters/169-ordering-visibility-guarantees/en.md) |
| 170 | [crossbeam: Advanced Concurrency](chapters/170-crossbeam-advanced-concurrency/en.md) |
| 171 | [crossbeam Channels: Faster Than mpsc](chapters/171-crossbeam-channels/en.md) |
| 172 | [crossbeam Scope: Threads with Borrowing](chapters/172-crossbeam-scope-threads-borrowing/en.md) |
| 173 | [rayon: Parallel Iterators](chapters/173-rayon-parallel-iterators/en.md) |
| 174 | [par_iter: Parallel Trade Processing](chapters/174-par-iter-parallel-trade-processing/en.md) |
| 175 | [Thread Pool: Limiting Parallelism](chapters/175-thread-pool-limiting-parallelism/en.md) |
| 176 | [Operation Cancellation: Graceful Shutdown](chapters/176-operation-cancellation-graceful-shutdown/en.md) |
| 177 | [Pattern: Producer-Consumer](chapters/177-producer-consumer/en.md) |
| 178 | [Pattern: Fan-out Fan-in](chapters/178-fan-out-fan-in/en.md) |
| 179 | [Concurrency Benchmarks](chapters/179-concurrency-benchmarks/en.md) |
| 180 | [Thread Profiling](chapters/180-thread-profiling/en.md) |
| 181 | [Project: Multi-Exchange Data Collector](chapters/181-multi-exchange-data-collector/en.md) |

</details>

<details>
<summary>Month 7 · Async and Networking · 182–212 · 25/31 written</summary>

| Day | Theme |
|---|---|
| 182 | [Sync vs Async: Blocking vs Non-Blocking](chapters/182-sync-vs-async-blocking/en.md) |
| 183 | [async/await Syntax](chapters/183-async-await-syntax/en.md) |
| 184 | [Future: Promise of Result](chapters/184-future-promise-of-result/en.md) |
| 185 | [tokio Runtime: Async Engine](chapters/185-tokio-runtime-async-engine/en.md) |
| 186 | #[tokio::main]: Entry Point *(planned)* |
| 187 | [tokio::spawn: Async Tasks](chapters/187-tokio-spawn-async-tasks/en.md) |
| 188 | [tokio::select!: First to Respond](chapters/188-tokio-select-first-to-respond/en.md) |
| 189 | [tokio::join!: Wait for All](chapters/189-tokio-join-wait-all/en.md) |
| 190 | [tokio::time: Timers and Delays](chapters/190-tokio-time-timers-delays/en.md) |
| 191 | [tokio::timeout: Limiting Wait Time](chapters/191-tokio-timeout-limiting-wait-time/en.md) |
| 192 | [tokio::interval: Periodic Tasks](chapters/192-tokio-interval/en.md) |
| 193 | [Async Mutex: tokio::sync::Mutex](chapters/193-async-mutex-tokio/en.md) |
| 194 | [Async Channels: tokio::sync::mpsc](chapters/194-async-channels-mpsc/en.md) |
| 195 | [Broadcast Channel: To All Subscribers](chapters/195-broadcast-channel-subscribers/en.md) |
| 196 | [Watch Channel: Latest Value](chapters/196-watch-channel-latest-value/en.md) |
| 197 | [HTTP Basics: reqwest GET](chapters/197-http-basics-reqwest-get/en.md) |
| 198 | [HTTP POST: Sending Order](chapters/198-http-post-sending-order/en.md) |
| 199 | [HTTP Headers: API Authorization](chapters/199-http-headers-api-auth/en.md) |
| 200 | [HTTP Client: Connection Pooling](chapters/200-http-client-connection-pooling/en.md) |
| 201 | [Rate Limiting: Request Throttling](chapters/201-rate-limiting-request-throttling/en.md) |
| 202 | [Retry with Backoff: Repeating Requests](chapters/202-retry-with-backoff/en.md) |
| 203 | [WebSocket: Streaming Data](chapters/203-websocket-streaming-data/en.md) |
| 204 | tokio-tungstenite: WebSocket Client *(planned)* |
| 205 | Connecting to Price Stream *(planned)* |
| 206 | [Ping-Pong: Keeping Connection Alive](chapters/206-ping-pong-connection-alive/en.md) |
| 207 | [Reconnect: Restoring Connection](chapters/207-reconnect-restoring-connection/en.md) |
| 208 | Processing WebSocket Messages *(planned)* |
| 209 | [Parallel WebSocket Subscriptions](chapters/209-parallel-websocket-subscriptions/en.md) |
| 210 | Graceful Shutdown of Async Tasks *(planned)* |
| 211 | Debugging Async Code *(planned)* |
| 212 | [Project: Real-time Price Monitor](chapters/212-realtime-price-monitor/en.md) |

</details>

<details>
<summary>Month 8 · Databases · 213–243 · 31/31 written</summary>

| Day | Theme |
|---|---|
| 213 | [Why DB: Data Persistence](chapters/213-why-db-data-persistence/en.md) |
| 214 | [SQLite: Embedded Database for Bot](chapters/214-sqlite-embedded-database/en.md) |
| 215 | [rusqlite: Connecting to SQLite](chapters/215-rusqlite-connecting-sqlite/en.md) |
| 216 | [CREATE TABLE: Trades Table](chapters/216-create-table-trades/en.md) |
| 217 | [INSERT: Recording a Trade](chapters/217-insert-recording-trade/en.md) |
| 218 | [SELECT: Reading Trade History](chapters/218-select-trade-history/en.md) |
| 219 | [UPDATE: Updating Order Status](chapters/219-update-order-status/en.md) |
| 220 | [DELETE: Removing Cancelled Order](chapters/220-delete-removing-cancelled-order/en.md) |
| 221 | [Prepared Statements: Safe Queries](chapters/221-prepared-statements/en.md) |
| 222 | [Transactions: Atomic Operations](chapters/222-transactions-atomic-operations/en.md) |
| 223 | [Indexes: Fast Search by Date](chapters/223-indexes-fast-search-by-date/en.md) |
| 224 | [Migrations: Schema Evolution](chapters/224-migrations-schema-evolution/en.md) |
| 225 | [PostgreSQL: Production Database](chapters/225-postgresql-production-database/en.md) |
| 226 | [tokio-postgres: Async Client](chapters/226-tokio-postgres-async-client/en.md) |
| 227 | [sqlx: Compile-time Checked Queries](chapters/227-sqlx-compile-time-queries/en.md) |
| 228 | [sqlx Migrations](chapters/228-sqlx-migrations/en.md) |
| 229 | [Connection Pool](chapters/229-connection-pool/en.md) |
| 230 | [ORM vs Raw SQL](chapters/230-orm-vs-raw-sql/en.md) |
| 231 | [Diesel ORM: Introduction](chapters/231-diesel-orm-introduction/en.md) |
| 232 | [Diesel: Models and Schemas](chapters/232-diesel-models-and-schemas/en.md) |
| 233 | [SeaORM: Async ORM](chapters/233-seaorm-async-orm/en.md) |
| 234 | [Redis: Cache and Queues](chapters/234-redis-cache-queues/en.md) |
| 235 | [redis-rs: Connection](chapters/235-redis-rs-connection/en.md) |
| 236 | [Redis: Caching Latest Prices](chapters/236-redis-caching-latest-prices/en.md) |
| 237 | [Redis Pub/Sub: Notifications](chapters/237-redis-pubsub-notifications/en.md) |
| 238 | [TimescaleDB: Time Series](chapters/238-timescaledb-time-series/en.md) |
| 239 | [ClickHouse: Big Data Analytics](chapters/239-clickhouse-big-data-analytics/en.md) |
| 240 | [Replication and Fault Tolerance](chapters/240-replication-fault-tolerance/en.md) |
| 241 | [Backups: Preserving History](chapters/241-backups-preserving-history/en.md) |
| 242 | [Database Performance Monitoring](chapters/242-database-performance-monitoring/en.md) |
| 243 | [Project: Trading History Storage](chapters/243-trading-history-storage/en.md) |

</details>

<details>
<summary>Month 9 · Trading Algorithms · 244–274 · 29/31 written</summary>

| Day | Theme |
|---|---|
| 244 | [OHLCV Candles: Basic Structure](chapters/244-ohlcv-candles-basic-structure/en.md) |
| 245 | [Calculating Candles from Ticks](chapters/245-calculating-candles-from-ticks/en.md) |
| 246 | [Moving Average](chapters/246-moving-average/en.md) |
| 247 | [SMA: Simple Moving Average](chapters/247-sma-simple-moving-average/en.md) |
| 248 | [EMA: Exponential Moving Average](chapters/248-ema-exponential-moving-average/en.md) |
| 249 | [RSI: Relative Strength Index](chapters/249-rsi-relative-strength-index/en.md) |
| 250 | MACD: Moving Average Convergence Divergence *(planned)* |
| 251 | [Bollinger Bands](chapters/251-bollinger-bands/en.md) |
| 252 | [ATR: Average True Range](chapters/252-atr-average-true-range/en.md) |
| 253 | [Stochastic Oscillator](chapters/253-stochastic-oscillator/en.md) |
| 254 | [Volume Analysis](chapters/254-volume-analysis/en.md) |
| 255 | [VWAP: Volume Weighted Average Price](chapters/255-vwap-volume-weighted-average-price/en.md) |
| 256 | [Pattern: Indicator as Trait](chapters/256-indicator-as-trait/en.md) |
| 257 | [Combining Indicators](chapters/257-combining-indicators/en.md) |
| 258 | [Signals: When to Buy/Sell](chapters/258-signals-when-to-buy-sell/en.md) |
| 259 | [Strategy: SMA Crossover](chapters/259-sma-crossover-strategy/en.md) |
| 260 | [Strategy: Mean Reversion](chapters/260-mean-reversion-strategy/en.md) |
| 261 | [Strategy: Momentum](chapters/261-strategy-momentum/en.md) |
| 262 | [Strategy: Breakout](chapters/262-strategy-breakout/en.md) |
| 263 | Risk Management: Position Sizing *(planned)* |
| 264 | [Stop-Loss: Limiting Losses](chapters/264-stop-loss-limiting-losses/en.md) |
| 265 | [Take-Profit: Locking Profits](chapters/265-take-profit-locking-profits/en.md) |
| 266 | [Trailing Stop](chapters/266-trailing-stop/en.md) |
| 267 | [Risk/Reward Ratio](chapters/267-risk-reward-ratio/en.md) |
| 268 | [Kelly Criterion: Optimal Bet Size](chapters/268-kelly-criterion-optimal-bet-size/en.md) |
| 269 | [Portfolio Allocation](chapters/269-portfolio-allocation/en.md) |
| 270 | [Asset Correlation](chapters/270-asset-correlation/en.md) |
| 271 | [Volatility: Measuring Volatility](chapters/271-volatility-measuring/en.md) |
| 272 | [Drawdown: Portfolio Decline](chapters/272-drawdown-portfolio-decline/en.md) |
| 273 | [Sharpe Ratio: Risk-Adjusted Returns](chapters/273-sharpe-ratio/en.md) |
| 274 | [Project: Indicators Library](chapters/274-project-indicators-library/en.md) |

</details>

<details>
<summary>Month 10 · Backtesting · 275–304 · 30/30 written</summary>

| Day | Theme |
|---|---|
| 275 | [What is Backtesting](chapters/275-what-is-backtesting/en.md) |
| 276 | [Event-Driven Backtester Architecture](chapters/276-event-driven-backtester-architecture/en.md) |
| 277 | [Loading Historical Data](chapters/277-loading-historical-data/en.md) |
| 278 | [Iterating Through Candles](chapters/278-iterating-through-candles/en.md) |
| 279 | [Order Execution Emulation](chapters/279-order-execution-emulation/en.md) |
| 280 | [Slippage Model](chapters/280-slippage-model/en.md) |
| 281 | [Commissions: Accounting for Costs](chapters/281-commissions-accounting-costs/en.md) |
| 282 | [Equity Curve](chapters/282-equity-curve/en.md) |
| 283 | [Metrics: Total Profit](chapters/283-metrics-total-profit/en.md) |
| 284 | [Metrics: Number of Trades](chapters/284-metrics-number-of-trades/en.md) |
| 285 | [Metrics: Win Rate](chapters/285-metrics-win-rate/en.md) |
| 286 | [Metrics: Profit Factor](chapters/286-metrics-profit-factor/en.md) |
| 287 | [Metrics: Maximum Drawdown](chapters/287-metrics-maximum-drawdown/en.md) |
| 288 | [Report Generation](chapters/288-report-generation/en.md) |
| 289 | [Results Visualization](chapters/289-results-visualization/en.md) |
| 290 | [Walk-Forward Analysis](chapters/290-walk-forward-analysis/en.md) |
| 291 | [Out-of-Sample Testing](chapters/291-out-of-sample-testing/en.md) |
| 292 | [Parameter Optimization](chapters/292-parameter-optimization/en.md) |
| 293 | [Grid Search: Parameter Sweep](chapters/293-grid-search-parameter-sweep/en.md) |
| 294 | [Overfitting: Strategy Over-Optimization](chapters/294-overfitting-strategy-optimization/en.md) |
| 295 | [Cross-Validation for Strategies](chapters/295-cross-validation-strategies/en.md) |
| 296 | [Monte Carlo Simulation](chapters/296-monte-carlo-simulation/en.md) |
| 297 | [Bootstrap: Stability Assessment](chapters/297-bootstrap-stability-assessment/en.md) |
| 298 | [Multi-Timeframe Testing](chapters/298-multi-timeframe-testing/en.md) |
| 299 | [Multi-Instrument Testing](chapters/299-multi-instrument-testing/en.md) |
| 300 | [Stress Testing: Extreme Conditions](chapters/300-stress-testing-extreme-conditions/en.md) |
| 301 | [Paper Trading](chapters/301-paper-trading/en.md) |
| 302 | [Comparing Strategies](chapters/302-comparing-strategies/en.md) |
| 303 | [Documenting Results](chapters/303-documenting-results/en.md) |
| 304 | [Project: Backtesting Engine](chapters/304-project-backtesting-engine/en.md) |

</details>

<details>
<summary>Month 11 · Optimization · 305–334 · 30/30 written</summary>

| Day | Theme |
|---|---|
| 305 | [Profiling: Where Time is Spent](chapters/305-profiling-where-time-is-spent/en.md) |
| 306 | [cargo flamegraph: Performance Visualization](chapters/306-cargo-flamegraph/en.md) |
| 307 | [Benchmarks: criterion Crate](chapters/307-benchmarks-criterion/en.md) |
| 308 | [Micro-Optimizations: Allocations](chapters/308-micro-optimizations-allocations/en.md) |
| 309 | [String vs &str in Hot Paths](chapters/309-string-vs-str-hot-paths/en.md) |
| 310 | [Vec with Pre-allocation](chapters/310-vec-preallocation/en.md) |
| 311 | [Iterators vs Loops: What's Faster](chapters/311-iterators-vs-loops/en.md) |
| 312 | [SIMD: Parallel Computations](chapters/312-simd-parallel-computations/en.md) |
| 313 | [unsafe: When Justified](chapters/313-unsafe-when-justified/en.md) |
| 314 | [FFI: C Library Integration](chapters/314-ffi-c-library-integration/en.md) |
| 315 | [Compiling in Release Mode](chapters/315-compiling-release-mode/en.md) |
| 316 | [LTO: Link Time Optimization](chapters/316-lto-link-time-optimization/en.md) |
| 317 | [PGO: Profile Guided Optimization](chapters/317-pgo-profile-guided-optimization/en.md) |
| 318 | [Binary Size: Reducing](chapters/318-binary-size-reducing/en.md) |
| 319 | [Memory: Tracking Leaks](chapters/319-memory-tracking-leaks/en.md) |
| 320 | [valgrind and heaptrack](chapters/320-valgrind-and-heaptrack/en.md) |
| 321 | [Result Caching](chapters/321-result-caching/en.md) |
| 322 | [Lazy Evaluation](chapters/322-lazy-evaluation/en.md) |
| 323 | [Zero-Copy: Avoiding Copies](chapters/323-zero-copy-avoiding-copies/en.md) |
| 324 | [Custom Allocators](chapters/324-custom-allocators/en.md) |
| 325 | [jemalloc and mimalloc](chapters/325-jemalloc-mimalloc/en.md) |
| 326 | [Async vs Threading: Choosing Model](chapters/326-async-vs-threading/en.md) |
| 327 | [Database Query Optimization](chapters/327-database-query-optimization/en.md) |
| 328 | [Network Code Optimization](chapters/328-network-code-optimization/en.md) |
| 329 | [Operation Batching](chapters/329-operation-batching/en.md) |
| 330 | [Lock-Free Data Structures](chapters/330-lock-free-data-structures/en.md) |
| 331 | [Latency vs Throughput](chapters/331-latency-vs-throughput/en.md) |
| 332 | [Tail Latency: p99 Optimization](chapters/332-tail-latency-p99-optimization/en.md) |
| 333 | [Load Testing](chapters/333-load-testing/en.md) |
| 334 | [Project: High-Performance Matcher](chapters/334-project-high-performance-matcher/en.md) |

</details>

<details>
<summary>Month 12 · Production · 335–365 · 31/31 written</summary>

| Day | Theme |
|---|---|
| 335 | [Trading Bot Architecture](chapters/335-trading-bot-architecture/en.md) |
| 336 | [Environment Configuration](chapters/336-environment-configuration/en.md) |
| 337 | [Feature Flags: Enabling Features](chapters/337-feature-flags/en.md) |
| 338 | [Graceful Shutdown](chapters/338-graceful-shutdown/en.md) |
| 339 | [Health Checks](chapters/339-health-checks/en.md) |
| 340 | [Metrics: Prometheus Metrics](chapters/340-metrics-prometheus-metrics/en.md) |
| 341 | [Distributed Tracing](chapters/341-distributed-tracing/en.md) |
| 342 | [Alerts: Problem Notifications](chapters/342-alerts-problem-notifications/en.md) |
| 343 | [Docker: Bot Containerization](chapters/343-docker-bot-containerization/en.md) |
| 344 | [Docker Compose: Local Environment](chapters/344-docker-compose-local-environment/en.md) |
| 345 | [CI/CD: Automatic Deployment](chapters/345-cicd-automatic-deployment/en.md) |
| 346 | [GitHub Actions for Rust](chapters/346-github-actions-for-rust/en.md) |
| 347 | [Testing in CI](chapters/347-testing-in-ci/en.md) |
| 348 | [Linters: clippy](chapters/348-linters-clippy/en.md) |
| 349 | [Formatting: rustfmt](chapters/349-formatting-rustfmt/en.md) |
| 350 | [Security Audit: cargo audit](chapters/350-security-audit-cargo-audit/en.md) |
| 351 | [Documentation: rustdoc](chapters/351-documentation-rustdoc/en.md) |
| 352 | [Publishing to crates.io](chapters/352-publishing-crates-io/en.md) |
| 353 | [Production Monitoring](chapters/353-production-monitoring/en.md) |
| 354 | [Production Logging](chapters/354-production-logging/en.md) |
| 355 | [Secret Rotation](chapters/355-secret-rotation/en.md) |
| 356 | [Backups](chapters/356-backups/en.md) |
| 357 | [Disaster Recovery](chapters/357-disaster-recovery/en.md) |
| 358 | [Horizontal Scaling](chapters/358-horizontal-scaling/en.md) |
| 359 | [Kubernetes: Orchestration](chapters/359-kubernetes-orchestration/en.md) |
| 360 | [Canary Deployments](chapters/360-canary-deployments/en.md) |
| 361 | [A/B Strategy Testing](chapters/361-ab-strategy-testing/en.md) |
| 362 | [Post-Mortem: Incident Analysis](chapters/362-post-mortem-incident-analysis/en.md) |
| 363 | [Compliance](chapters/363-compliance/en.md) |
| 364 | [Refactoring: System Evolution](chapters/364-refactoring-system-evolution/en.md) |
| 365 | [Final: Putting It All Together](chapters/365-final-putting-it-all-together/en.md) |

</details>


## Repository layout

```
chapters/       one folder per day: en.md, ru.md (some also have experiments/)
assets/         cover images, generated by scripts/readme/gen_cover.py
scripts/readme/ curriculum tables and the generator of this README
scripts/        tooling for chapter issues
examples/       standalone code for one chapter (ch285)
experiments/    old scratch crates; new experiments go into chapters/<day>-<topic>/experiments/
```

## Contributing

- **Write a missing chapter.** Pick one from [#599](https://github.com/suenot/rust-learning-for-trading/issues/599), follow the layout above, add both `en.md` and `ru.md`, open a pull request.
- **Fix a mistake or a weak explanation.** A pull request with the change is enough.
- **README and cover are generated.** Edit `scripts/readme/` and run `python3 scripts/readme/gen_readme.py` and `python3 scripts/readme/gen_cover.py`, not the output files.

## Disclaimer

This is educational material. The code is not financial advice and is not ready to trade real money. Test everything yourself before it goes near a live account.
