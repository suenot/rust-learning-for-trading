<p align="center">
  <img src="assets/cover-ru.svg" alt="Rust для алготрейдинга: 365 глав от cargo new до боевой торговой системы" width="100%">
</p>

<p align="center"><a href="README.md">English</a> · <b>Русский</b></p>

# Rust для алготрейдинга

Курс на целый год: учим Rust, пока пишем торговые программы. Одна глава в день, от `cargo new` до боевой торговой системы. Каждая идея Rust привязана к тому, что трейдер уже знает: владение это "кто держит актив", время жизни это "сколько живет ордер", канал это лента между столами.

**Написано 326 глав из 365.** Каждая есть целиком на русском и на английском. Пробелы описаны в разделе [Статус](#статус).

## Для кого

- Вы пишете код на любом языке и хотите, чтобы Rust запомнился, на задачах, похожих на настоящую работу.
- Вы торгуете или делаете софт для трейдеров и хотите увидеть, как собирается быстрая и безопасная торговая система.
- Знать Rust и финансы не нужно. Каждая глава начинается с аналогии и идет маленькими шагами.

## Как устроена глава

Глава это Markdown-файл на каждый язык: `chapters/<день>-<тема>/ru.md` и `en.md`.

1. **Аналогия из трейдинга.** Идея на языке рынка, до любого синтаксиса.
2. **Понятие маленькими шагами**, с кодом.
3. **Практический пример из трейдинга**, где оно работает.
4. **Что мы узнали**, затем **Домашнее задание**.
5. **Навигация** к предыдущему и следующему дню.

## Маршрут

Двенадцать месяцев, у каждого своя тема. Каждый месяц заканчивается проектом, и к 365 дню проекты складываются в торговую систему.

| Месяц | Дни | Тема | Что строим |
|---|---|---|---|
| 1 | 1–31 | **Первые шаги.** Установка, Cargo, переменные, типы, функции, ветвления и циклы, ввод данных. | Калькулятор размера позиции (в плане) |
| 2 | 32–59 | **Владение.** Владение, заимствование, времена жизни, срезы, Rc и RefCell: главная идея Rust. | [Менеджер торговых позиций](chapters/059-project-trading-position-manager/ru.md) |
| 3 | 60–90 | **Структуры данных.** Структуры, перечисления, Option и Result, Vec, HashMap, BTreeMap, очереди. | [Стакан заявок](chapters/090-project-order-book/ru.md) |
| 4 | 91–120 | **Обработка ошибок.** panic, цепочки Result, thiserror, anyhow, повторы запросов, circuit breaker. | [Устойчивый клиент биржевого API](chapters/120-robust-exchange-api-client/ru.md) |
| 5 | 121–151 | **Работа с данными.** Файлы, JSON, CSV, serde, часовые пояса, конфигурация, логирование. | [Загрузчик исторических данных](chapters/151-historical-data-loader/ru.md) |
| 6 | 152–181 | **Многопоточность.** Потоки, каналы, Arc и Mutex, атомики, rayon, crossbeam. | [Сборщик данных с нескольких бирж](chapters/181-multi-exchange-data-collector/ru.md) |
| 7 | 182–212 | **Async и сети.** tokio, HTTP-клиенты, WebSocket, асинхронные каналы. | [Монитор цен в реальном времени](chapters/212-realtime-price-monitor/ru.md) |
| 8 | 213–243 | **Базы данных.** SQL, транзакции, PostgreSQL, sqlx, Diesel, Redis. | [Хранилище торговой истории](chapters/243-trading-history-storage/ru.md) |
| 9 | 244–274 | **Алгоритмы трейдинга.** Свечи OHLCV, SMA, MACD, стохастик, стратегии, размер позиции, волатильность. | [Библиотека индикаторов](chapters/274-project-indicators-library/ru.md) |
| 10 | 275–304 | **Бэктестинг.** Прогон по свечам, комиссии, метрики, walk-forward, перебор параметров, Монте-Карло. | [Движок бэктестинга](chapters/304-project-backtesting-engine/ru.md) |
| 11 | 305–334 | **Оптимизация.** Профилирование, микрооптимизации, SIMD, PGO, zero-copy, хвостовая задержка. | [Высокопроизводительный матчер](chapters/334-project-high-performance-matcher/ru.md) |
| 12 | 335–365 | **Продакшн.** Архитектура бота, graceful shutdown, трассировка, Docker, CI, мониторинг, Kubernetes, пост-мортемы. | [Вся система целиком](chapters/365-final-putting-it-all-together/ru.md) |

## Как заниматься

1. Установите Rust. Как это сделать, показывает день 1.
2. Читайте одну главу в день. Код набирайте в свежем проекте `cargo new`, а не копируйте.
3. Меняйте код, ломайте его нарочно, читайте, что говорит компилятор.
4. Сделайте домашнее задание, затем соберите проект месяца.

Главы это Markdown с кодом, а не один Cargo workspace, поэтому одной команды `cargo run` на весь курс нет. У нескольких глав есть папка `experiments/` с тестовым кодом.

## Статус

Написано 326 глав из 365, осталось 39: дни 16, 18–21, 23–43, 65, 125, 155, 157–158, 186, 204–205, 208, 210–211, 250, 263.

Больнее всего пробелы в месяцах 1 и 2 (ветвления, константы, ввод данных, начало владения): с них начинает новичок. Недостающие главы собраны в [#599](https://github.com/suenot/rust-learning-for-trading/issues/599); названия в таблицах ниже это план.

## Все главы

<details>
<summary>Месяц 1 · Первые шаги · дни 1–31 · написано 17/31</summary>

| День | Тема |
|---|---|
| 001 | [Установка Rust: готовим рабочее место трейдера](chapters/001-installing-rust/ru.md) |
| 002 | [Hello, Trading World! Первая программа](chapters/002-hello-trading-world/ru.md) |
| 003 | [Cargo: менеджер проектов как управляющий портфелем](chapters/003-cargo-project-manager/ru.md) |
| 004 | [Переменные: храним цену актива](chapters/004-variables-asset-prices/ru.md) |
| 005 | [Неизменяемость: цена сделки зафиксирована](chapters/005-immutability-locked-price/ru.md) |
| 006 | [Типы данных: цена, количество, название тикера](chapters/006-data-types/ru.md) |
| 007 | [Целые числа: считаем количество акций](chapters/007-integers-counting-shares/ru.md) |
| 008 | [Числа с плавающей точкой: точная цена биткоина](chapters/008-floating-point-bitcoin-price/ru.md) |
| 009 | [Булевы значения: рынок открыт или закрыт?](chapters/009-booleans-market-status/ru.md) |
| 010 | [Символы и строки: тикеры AAPL, BTC, ETH](chapters/010-strings-tickers/ru.md) |
| 011 | [Кортежи: цена покупки и продажи вместе](chapters/011-tuples-bid-ask/ru.md) |
| 012 | [Массивы: последние 10 цен закрытия](chapters/012-arrays-closing-prices/ru.md) |
| 013 | [Функции: рассчитываем прибыль сделки](chapters/013-functions-trade-profit/ru.md) |
| 014 | [Параметры функций: передаем цену входа и выхода](chapters/014-function-parameters/ru.md) |
| 015 | [Возврат значений: функция возвращает PnL](chapters/015-return-values-pnl/ru.md) |
| 016 | Комментарии: документируем торговую логику *(в плане)* |
| 017 | [Условия if: покупать или продавать?](chapters/017-if-conditions-buy-or-sell/ru.md) |
| 018 | else и else if: три сценария рынка *(в плане)* |
| 019 | Цикл loop: бесконечный мониторинг цены *(в плане)* |
| 020 | Цикл while: ждем пока цена достигнет цели *(в плане)* |
| 021 | Цикл for: проходим по всем сделкам дня *(в плане)* |
| 022 | [Range: цены от 100 до 200](chapters/022-range-prices/ru.md) |
| 023 | break: выходим когда достигли тейк-профита *(в плане)* |
| 024 | continue: пропускаем убыточные сделки в отчете *(в плане)* |
| 025 | match: определяем тип ордера *(в плане)* |
| 026 | Константы: фиксированная комиссия биржи *(в плане)* |
| 027 | Shadowing: обновляем цену тем же именем *(в плане)* |
| 028 | Ввод пользователя: трейдер вводит размер позиции *(в плане)* |
| 029 | Парсинг строк: преобразуем ввод в число *(в плане)* |
| 030 | Простой калькулятор прибыли *(в плане)* |
| 031 | Проект: Калькулятор размера позиции *(в плане)* |

</details>

<details>
<summary>Месяц 2 · Владение · дни 32–59 · написано 16/28</summary>

| День | Тема |
|---|---|
| 032 | Стек и куча: быстрые и долгосрочные инвестиции *(в плане)* |
| 033 | Владение: кто держит актив *(в плане)* |
| 034 | Передача владения: продажа актива *(в плане)* |
| 035 | Clone: копируем портфель *(в плане)* |
| 036 | Copy: легкие типы как наличные *(в плане)* |
| 037 | Ссылки: смотрим на чужой портфель *(в плане)* |
| 038 | Заимствование: временный доступ к данным *(в плане)* |
| 039 | Изменяемые ссылки: редактируем чужой ордер *(в плане)* |
| 040 | Правило одной изменяемой ссылки *(в плане)* |
| 041 | Правило: нельзя смешивать ссылки *(в плане)* |
| 042 | Dangling References: висячие указатели *(в плане)* |
| 043 | Время жизни: сколько живет ордер *(в плане)* |
| 044 | [Аннотации времени жизни: 'a в функциях](chapters/044-lifetime-annotations/ru.md) |
| 045 | [Lifetime elision: когда Rust сам разберется](chapters/045-lifetime-elision/ru.md) |
| 046 | [Несколько параметров времени жизни](chapters/chapter-046-multiple-lifetime-parameters/ru.md) |
| 047 | ['static: данные живут вечно как история рынка](chapters/047-static-lifetime/ru.md) |
| 048 | [Слайсы строк: часть названия биржи](chapters/048-string-slices/ru.md) |
| 049 | [Слайсы массивов: часть ценового ряда](chapters/049-array-slices/ru.md) |
| 050 | [Практика владения: функция анализа сделки](chapters/050-ownership-practice-trade-analysis-function/ru.md) |
| 051 | [Практика ссылок: передаем портфель на анализ](chapters/051-reference-practice-portfolio-analysis/ru.md) |
| 052 | [Практика слайсов: анализ части истории](chapters/052-slice-practice/ru.md) |
| 053 | [Паттерн: данные входят и выходят](chapters/053-pattern-data-in-out/ru.md) |
| 054 | [Паттерн: заимствуем, не владеем](chapters/054-borrow-dont-own/ru.md) |
| 055 | [Отладка проблем владения](chapters/055-debugging-ownership-issues/ru.md) |
| 056 | [Rc: несколько владельцев одного актива](chapters/056-rc-shared-ownership/ru.md) |
| 057 | [RefCell: изменяем через неизменяемую ссылку](chapters/057-refcell-mutate-through-immutable/ru.md) |
| 058 | [Weak: слабые ссылки на связанные ордера](chapters/058-weak/ru.md) |
| 059 | [Проект: Менеджер торговых позиций](chapters/059-project-trading-position-manager/ru.md) |

</details>

<details>
<summary>Месяц 3 · Структуры данных · дни 60–90 · написано 30/31</summary>

| День | Тема |
|---|---|
| 060 | [Структуры: создаем тип Order](chapters/060-structs-order-type/ru.md) |
| 061 | [Поля структур: цена, объем, направление](chapters/061-struct-fields/ru.md) |
| 062 | [Создание экземпляра: новый ордер](chapters/062-creating-instance-new-order/ru.md) |
| 063 | [Методы: order.execute()](chapters/063-methods/ru.md) |
| 064 | [Ассоциированные функции: Order::new()](chapters/064-associated-functions-order-new/ru.md) |
| 065 | Несколько блоков impl *(в плане)* |
| 066 | [Tuple structs: Price(f64)](chapters/066-tuple-structs/ru.md) |
| 067 | [Unit-like structs: маркеры состояний](chapters/067-unit-like-structs-state-markers/ru.md) |
| 068 | [Приватность полей: скрываем внутреннее состояние](chapters/068-field-privacy/ru.md) |
| 069 | [Геттеры и сеттеры: контролируем доступ к цене](chapters/069-getters-and-setters/ru.md) |
| 070 | [Enum: OrderSide — Buy или Sell](chapters/070-enum-order-side/ru.md) |
| 071 | [Enum с данными: OrderType с параметрами](chapters/071-enum-with-data-order-type/ru.md) |
| 072 | [Option: цена может отсутствовать](chapters/072-option-price-missing/ru.md) |
| 073 | [Option методы: unwrap, expect, unwrap_or](chapters/073-option-methods-unwrap-expect-unwrap-or/ru.md) |
| 074 | [Option с map и and_then](chapters/074-option-map-and-then/ru.md) |
| 075 | [Result: операция может провалиться](chapters/075-result-operation-can-fail/ru.md) |
| 076 | [Result методы: работаем с ошибками](chapters/076-result-methods/ru.md) |
| 077 | [Оператор ?: пробрасываем ошибку вверх](chapters/077-question-operator-error-propagation/ru.md) |
| 078 | [Собственные типы ошибок: TradingError](chapters/078-custom-error-types-trading-error/ru.md) |
| 079 | [Vec: динамический список сделок](chapters/079-vec-dynamic-list-of-trades/ru.md) |
| 080 | [Vec методы: push, pop, get, len](chapters/080-vec-methods/ru.md) |
| 081 | [Итерация по Vec: проходим все ордера](chapters/081-iterating-vec-orders/ru.md) |
| 082 | [HashMap: портфель актив → количество](chapters/082-hashmap-portfolio-asset-quantity/ru.md) |
| 083 | [HashMap методы: insert, get, remove](chapters/083-hashmap-methods/ru.md) |
| 084 | [Entry API: обновляем или вставляем](chapters/084-entry-api-update-or-insert/ru.md) |
| 085 | [HashSet: уникальные тикеры в портфеле](chapters/085-hashset-unique-tickers/ru.md) |
| 086 | [BTreeMap: отсортированные цены](chapters/086-btreemap-sorted-prices/ru.md) |
| 087 | [VecDeque: очередь ордеров](chapters/087-vecdeque-order-queue/ru.md) |
| 088 | [BinaryHeap: приоритетная очередь](chapters/088-binary-heap/ru.md) |
| 089 | [Комбинируем структуры: Exchange содержит Orders](chapters/089-combining-structs-exchange-contains-orders/ru.md) |
| 090 | [Проект: Стакан заявок (Order Book)](chapters/090-project-order-book/ru.md) |

</details>

<details>
<summary>Месяц 4 · Обработка ошибок · дни 91–120 · написано 30/30</summary>

| День | Тема |
|---|---|
| 091 | [panic!: что-то пошло совсем не так](chapters/091-panic-something-went-wrong/ru.md) |
| 092 | [Когда паниковать: невосстановимые ошибки](chapters/092-when-to-panic/ru.md) |
| 093 | [RUST_BACKTRACE: расследуем крах](chapters/093-rust-backtrace/ru.md) |
| 094 | [Result глубже: Ok и Err](chapters/094-result-deeper-ok-err/ru.md) |
| 095 | [match на Result: обрабатываем оба случая](chapters/095-match-on-result/ru.md) |
| 096 | [if let с Result: когда нужен только успех](chapters/096-if-let-with-result/ru.md) |
| 097 | [while let: обрабатываем пока успешно](chapters/097-while-let/ru.md) |
| 098 | [Цепочки методов Result](chapters/098-result-method-chaining/ru.md) |
| 099 | [map_err: преобразуем тип ошибки](chapters/099-map-err-transforming-error-type/ru.md) |
| 100 | [ok_or: превращаем Option в Result](chapters/100-ok-or/ru.md) |
| 101 | [Множественные типы ошибок в функции](chapters/101-multiple-error-types/ru.md) |
| 102 | [Box<dyn Error>: любая ошибка](chapters/102-box-dyn-error/ru.md) |
| 103 | [thiserror: создаем красивые ошибки](chapters/103-thiserror-beautiful-errors/ru.md) |
| 104 | [anyhow: простая обработка ошибок](chapters/104-anyhow/ru.md) |
| 105 | [Контекст ошибок: with_context()](chapters/105-error-context-with-context/ru.md) |
| 106 | [Логирование ошибок при торговле](chapters/106-logging-trading-errors/ru.md) |
| 107 | [Восстановление после ошибок](chapters/107-recovering-from-errors/ru.md) |
| 108 | [Retry логика: повторяем неудавшийся запрос](chapters/108-retry-logic/ru.md) |
| 109 | [Circuit breaker: защита от каскадных сбоев](chapters/109-circuit-breaker/ru.md) |
| 110 | [Graceful degradation: работаем без части данных](chapters/110-graceful-degradation/ru.md) |
| 111 | [Валидация входных данных: проверяем ордер](chapters/111-input-validation-order-check/ru.md) |
| 112 | [Паттерн newtype для валидации](chapters/112-newtype-validation/ru.md) |
| 113 | [Паттерн builder для сложных структур](chapters/113-builder-pattern/ru.md) |
| 114 | [Тестирование ошибок: проверяем обработку](chapters/114-testing-errors-verifying-handling/ru.md) |
| 115 | [Моки ошибок в тестах](chapters/115-mocking-errors-tests/ru.md) |
| 116 | [Документируем возможные ошибки](chapters/116-documenting-possible-errors/ru.md) |
| 117 | [Ошибки в асинхронном коде (превью)](chapters/117-errors-async-code/ru.md) |
| 118 | [Паттерн: fail fast](chapters/118-pattern-fail-fast/ru.md) |
| 119 | [Паттерн: ошибка как значение](chapters/119-error-as-value/ru.md) |
| 120 | [Проект: Робастный API клиент биржи](chapters/120-robust-exchange-api-client/ru.md) |

</details>

<details>
<summary>Месяц 5 · Работа с данными · дни 121–151 · написано 30/31</summary>

| День | Тема |
|---|---|
| 121 | [Чтение файла: загружаем историю цен](chapters/121-reading-file-price-history/ru.md) |
| 122 | [Запись в файл: сохраняем сделки](chapters/122-writing-to-file-saving-trades/ru.md) |
| 123 | [Построчное чтение: парсим CSV вручную](chapters/123-line-by-line-csv/ru.md) |
| 124 | [BufReader и BufWriter: эффективный I/O](chapters/124-bufreader-bufwriter-efficient-io/ru.md) |
| 125 | std::fs: операции с файлами *(в плане)* |
| 126 | [Path и PathBuf: пути к файлам](chapters/126-path-pathbuf-file-paths/ru.md) |
| 127 | [Сериализация: serde введение](chapters/127-serde-introduction/ru.md) |
| 128 | [JSON: формат биржевых API](chapters/128-json-exchange-api/ru.md) |
| 129 | [serde_json: парсим ответ биржи](chapters/129-serde-json-exchange-response/ru.md) |
| 130 | [Вложенные структуры JSON](chapters/130-nested-json-structures/ru.md) |
| 131 | [Опциональные поля в JSON](chapters/131-optional-json-fields/ru.md) |
| 132 | [#[serde(rename)]: разные имена полей](chapters/132-serde-rename/ru.md) |
| 133 | [CSV: загружаем исторические данные](chapters/133-csv-loading-historical-data/ru.md) |
| 134 | [csv crate: читаем OHLCV](chapters/134-csv-crate-reading-ohlcv/ru.md) |
| 135 | [Парсинг дат: chrono crate](chapters/135-date-parsing-chrono/ru.md) |
| 136 | [Таймзоны: UTC и локальное время](chapters/136-timezones-utc-local/ru.md) |
| 137 | [Timestamp: unix время для бирж](chapters/137-timestamp-unix-time/ru.md) |
| 138 | [Duration: время между сделками](chapters/138-duration-time-between-trades/ru.md) |
| 139 | [Форматирование времени](chapters/139-time-formatting/ru.md) |
| 140 | [TOML: конфигурация торгового бота](chapters/140-toml-trading-bot-config/ru.md) |
| 141 | [Переменные окружения: секреты API](chapters/141-environment-variables-api-secrets/ru.md) |
| 142 | [dotenv: удобные конфиги разработки](chapters/142-dotenv-convenient-dev-configs/ru.md) |
| 143 | [Аргументы командной строки: clap](chapters/143-clap-command-line-arguments/ru.md) |
| 144 | [Логирование: log и env_logger](chapters/144-logging-log-env-logger/ru.md) |
| 145 | [Уровни логирования для трейдинга](chapters/145-logging-levels-trading/ru.md) |
| 146 | [Структурированные логи: tracing](chapters/146-structured-logs-tracing/ru.md) |
| 147 | [Ротация логов: логи по дням](chapters/147-log-rotation-daily/ru.md) |
| 148 | [Сжатие данных: работа с большими файлами](chapters/148-data-compression-large-files/ru.md) |
| 149 | [Потоковая обработка данных](chapters/149-streaming-data-processing/ru.md) |
| 150 | [Мемоизация: кешируем результаты](chapters/150-memoization-caching/ru.md) |
| 151 | [Проект: Загрузчик исторических данных](chapters/151-historical-data-loader/ru.md) |

</details>

<details>
<summary>Месяц 6 · Многопоточность · дни 152–181 · написано 27/30</summary>

| День | Тема |
|---|---|
| 152 | [Потоки: параллельно следим за биржами](chapters/152-threads-watching-exchanges/ru.md) |
| 153 | [std::thread::spawn: запускаем поток](chapters/153-thread-spawn/ru.md) |
| 154 | [join: ждем завершения потока](chapters/154-join-thread-completion/ru.md) |
| 155 | move closures: передаем данные в поток *(в плане)* |
| 156 | [Каналы mpsc: очередь ордеров](chapters/156-channels-mpsc-order-queue/ru.md) |
| 157 | Sender и Receiver: кто отправляет, кто получает *(в плане)* |
| 158 | Множественные отправители *(в плане)* |
| 159 | [sync_channel: ограниченная очередь](chapters/159-sync-channel-bounded-queue/ru.md) |
| 160 | [Mutex: один трейдер редактирует позицию](chapters/160-mutex-one-trader-edits-position/ru.md) |
| 161 | [Arc: общий доступ между потоками](chapters/161-arc-shared-access/ru.md) |
| 162 | [Arc<Mutex<T>>: общая изменяемая структура](chapters/162-arc-mutex-shared-state/ru.md) |
| 163 | [RwLock: много читателей, один писатель](chapters/163-rwlock-many-readers-one-writer/ru.md) |
| 164 | [Deadlock: когда потоки заблокировали друг друга](chapters/164-deadlock-threads-block/ru.md) |
| 165 | [Избегаем deadlock: порядок блокировок](chapters/165-avoiding-deadlock-lock-ordering/ru.md) |
| 166 | [Atomics: атомарные операции](chapters/166-atomics-atomic-operations/ru.md) |
| 167 | [AtomicBool: флаг остановки бота](chapters/167-atomicbool-bot-stop-flag/ru.md) |
| 168 | [AtomicU64: счетчик сделок](chapters/168-atomicu64-trade-counter/ru.md) |
| 169 | [Ordering: гарантии видимости](chapters/169-ordering-visibility-guarantees/ru.md) |
| 170 | [crossbeam: продвинутая многопоточность](chapters/170-crossbeam-advanced-concurrency/ru.md) |
| 171 | [crossbeam channels: быстрее mpsc](chapters/171-crossbeam-channels/ru.md) |
| 172 | [crossbeam scope: потоки с заимствованием](chapters/172-crossbeam-scope-threads-borrowing/ru.md) |
| 173 | [rayon: параллельные итераторы](chapters/173-rayon-parallel-iterators/ru.md) |
| 174 | [par_iter: параллельная обработка сделок](chapters/174-par-iter-parallel-trade-processing/ru.md) |
| 175 | [Пул потоков: ограничиваем параллелизм](chapters/175-thread-pool-limiting-parallelism/ru.md) |
| 176 | [Отмена операций: graceful shutdown](chapters/176-operation-cancellation-graceful-shutdown/ru.md) |
| 177 | [Паттерн: producer-consumer](chapters/177-producer-consumer/ru.md) |
| 178 | [Паттерн: fan-out fan-in](chapters/178-fan-out-fan-in/ru.md) |
| 179 | [Бенчмарки многопоточности](chapters/179-concurrency-benchmarks/ru.md) |
| 180 | [Профилирование потоков](chapters/180-thread-profiling/ru.md) |
| 181 | [Проект: Мульти-биржевой сборщик данных](chapters/181-multi-exchange-data-collector/ru.md) |

</details>

<details>
<summary>Месяц 7 · Async и сети · дни 182–212 · написано 25/31</summary>

| День | Тема |
|---|---|
| 182 | [Sync vs Async: блокирующий vs неблокирующий код](chapters/182-sync-vs-async-blocking/ru.md) |
| 183 | [async/await синтаксис](chapters/183-async-await-syntax/ru.md) |
| 184 | [Future: обещание результата](chapters/184-future-promise-of-result/ru.md) |
| 185 | [tokio runtime: движок асинхронности](chapters/185-tokio-runtime-async-engine/ru.md) |
| 186 | #[tokio::main]: входная точка *(в плане)* |
| 187 | [tokio::spawn: асинхронные задачи](chapters/187-tokio-spawn-async-tasks/ru.md) |
| 188 | [tokio::select!: первый кто ответит](chapters/188-tokio-select-first-to-respond/ru.md) |
| 189 | [tokio::join!: ждем всех](chapters/189-tokio-join-wait-all/ru.md) |
| 190 | [tokio::time: таймеры и задержки](chapters/190-tokio-time-timers-delays/ru.md) |
| 191 | [tokio::timeout: ограничиваем ожидание](chapters/191-tokio-timeout-limiting-wait-time/ru.md) |
| 192 | [tokio::interval: периодические задачи](chapters/192-tokio-interval/ru.md) |
| 193 | [Async mutex: tokio::sync::Mutex](chapters/193-async-mutex-tokio/ru.md) |
| 194 | [Async channels: tokio::sync::mpsc](chapters/194-async-channels-mpsc/ru.md) |
| 195 | [broadcast channel: всем подписчикам](chapters/195-broadcast-channel-subscribers/ru.md) |
| 196 | [watch channel: последнее значение](chapters/196-watch-channel-latest-value/ru.md) |
| 197 | [HTTP basics: reqwest GET](chapters/197-http-basics-reqwest-get/ru.md) |
| 198 | [HTTP POST: отправляем ордер](chapters/198-http-post-sending-order/ru.md) |
| 199 | [HTTP headers: авторизация API](chapters/199-http-headers-api-auth/ru.md) |
| 200 | [HTTP client: connection pooling](chapters/200-http-client-connection-pooling/ru.md) |
| 201 | [Rate limiting: ограничение запросов](chapters/201-rate-limiting-request-throttling/ru.md) |
| 202 | [Retry с backoff: повторяем запросы](chapters/202-retry-with-backoff/ru.md) |
| 203 | [WebSocket: потоковые данные](chapters/203-websocket-streaming-data/ru.md) |
| 204 | tokio-tungstenite: WebSocket клиент *(в плане)* |
| 205 | Подключение к стриму цен *(в плане)* |
| 206 | [Пинг-понг: поддержание соединения](chapters/206-ping-pong-connection-alive/ru.md) |
| 207 | [Реконнект: восстанавливаем соединение](chapters/207-reconnect-restoring-connection/ru.md) |
| 208 | Обработка WebSocket сообщений *(в плане)* |
| 209 | [Параллельные WebSocket подписки](chapters/209-parallel-websocket-subscriptions/ru.md) |
| 210 | Graceful shutdown асинхронных задач *(в плане)* |
| 211 | Отладка асинхронного кода *(в плане)* |
| 212 | [Проект: Real-time монитор цен](chapters/212-realtime-price-monitor/ru.md) |

</details>

<details>
<summary>Месяц 8 · Базы данных · дни 213–243 · написано 31/31</summary>

| День | Тема |
|---|---|
| 213 | [Зачем БД: персистентность данных](chapters/213-why-db-data-persistence/ru.md) |
| 214 | [SQLite: встроенная база для бота](chapters/214-sqlite-embedded-database/ru.md) |
| 215 | [rusqlite: подключение к SQLite](chapters/215-rusqlite-connecting-sqlite/ru.md) |
| 216 | [CREATE TABLE: таблица сделок](chapters/216-create-table-trades/ru.md) |
| 217 | [INSERT: записываем сделку](chapters/217-insert-recording-trade/ru.md) |
| 218 | [SELECT: читаем историю сделок](chapters/218-select-trade-history/ru.md) |
| 219 | [UPDATE: обновляем статус ордера](chapters/219-update-order-status/ru.md) |
| 220 | [DELETE: удаляем отмененный ордер](chapters/220-delete-removing-cancelled-order/ru.md) |
| 221 | [Prepared statements: безопасные запросы](chapters/221-prepared-statements/ru.md) |
| 222 | [Транзакции: атомарные операции](chapters/222-transactions-atomic-operations/ru.md) |
| 223 | [Индексы: быстрый поиск по дате](chapters/223-indexes-fast-search-by-date/ru.md) |
| 224 | [Миграции: эволюция схемы](chapters/224-migrations-schema-evolution/ru.md) |
| 225 | [PostgreSQL: продакшн база](chapters/225-postgresql-production-database/ru.md) |
| 226 | [tokio-postgres: асинхронный клиент](chapters/226-tokio-postgres-async-client/ru.md) |
| 227 | [sqlx: компилируемые запросы](chapters/227-sqlx-compile-time-queries/ru.md) |
| 228 | [sqlx миграции](chapters/228-sqlx-migrations/ru.md) |
| 229 | [Connection pool: пул соединений](chapters/229-connection-pool/ru.md) |
| 230 | [ORM vs raw SQL](chapters/230-orm-vs-raw-sql/ru.md) |
| 231 | [Diesel ORM: введение](chapters/231-diesel-orm-introduction/ru.md) |
| 232 | [Diesel: модели и схемы](chapters/232-diesel-models-and-schemas/ru.md) |
| 233 | [SeaORM: асинхронный ORM](chapters/233-seaorm-async-orm/ru.md) |
| 234 | [Redis: кеш и очереди](chapters/234-redis-cache-queues/ru.md) |
| 235 | [redis-rs: подключение](chapters/235-redis-rs-connection/ru.md) |
| 236 | [Redis: кешируем последние цены](chapters/236-redis-caching-latest-prices/ru.md) |
| 237 | [Redis pub/sub: уведомления](chapters/237-redis-pubsub-notifications/ru.md) |
| 238 | [TimescaleDB: временные ряды](chapters/238-timescaledb-time-series/ru.md) |
| 239 | [ClickHouse: аналитика больших данных](chapters/239-clickhouse-big-data-analytics/ru.md) |
| 240 | [Репликация и отказоустойчивость](chapters/240-replication-fault-tolerance/ru.md) |
| 241 | [Бэкапы: сохраняем историю](chapters/241-backups-preserving-history/ru.md) |
| 242 | [Мониторинг производительности БД](chapters/242-database-performance-monitoring/ru.md) |
| 243 | [Проект: Хранилище торговой истории](chapters/243-trading-history-storage/ru.md) |

</details>

<details>
<summary>Месяц 9 · Алгоритмы трейдинга · дни 244–274 · написано 29/31</summary>

| День | Тема |
|---|---|
| 244 | [Свечи OHLCV: базовая структура](chapters/244-ohlcv-candles-basic-structure/ru.md) |
| 245 | [Расчет свечей из тиков](chapters/245-calculating-candles-from-ticks/ru.md) |
| 246 | [Moving Average: скользящая средняя](chapters/246-moving-average/ru.md) |
| 247 | [SMA: простая скользящая средняя](chapters/247-sma-simple-moving-average/ru.md) |
| 248 | [EMA: экспоненциальная средняя](chapters/248-ema-exponential-moving-average/ru.md) |
| 249 | [RSI: индекс относительной силы](chapters/249-rsi-relative-strength-index/ru.md) |
| 250 | MACD: схождение/расхождение средних *(в плане)* |
| 251 | [Bollinger Bands: полосы Боллинджера](chapters/251-bollinger-bands/ru.md) |
| 252 | [ATR: средний истинный диапазон](chapters/252-atr-average-true-range/ru.md) |
| 253 | [Stochastic: стохастический осциллятор](chapters/253-stochastic-oscillator/ru.md) |
| 254 | [Volume: анализ объемов](chapters/254-volume-analysis/ru.md) |
| 255 | [VWAP: средневзвешенная по объему цена](chapters/255-vwap-volume-weighted-average-price/ru.md) |
| 256 | [Паттерн: индикатор как trait](chapters/256-indicator-as-trait/ru.md) |
| 257 | [Комбинирование индикаторов](chapters/257-combining-indicators/ru.md) |
| 258 | [Сигналы: когда покупать/продавать](chapters/258-signals-when-to-buy-sell/ru.md) |
| 259 | [Стратегия: SMA crossover](chapters/259-sma-crossover-strategy/ru.md) |
| 260 | [Стратегия: Mean reversion](chapters/260-mean-reversion-strategy/ru.md) |
| 261 | [Стратегия: Momentum](chapters/261-strategy-momentum/ru.md) |
| 262 | [Стратегия: Breakout](chapters/262-strategy-breakout/ru.md) |
| 263 | Риск-менеджмент: размер позиции *(в плане)* |
| 264 | [Stop-Loss: ограничение убытков](chapters/264-stop-loss-limiting-losses/ru.md) |
| 265 | [Take-Profit: фиксация прибыли](chapters/265-take-profit-locking-profits/ru.md) |
| 266 | [Trailing Stop: скользящий стоп](chapters/266-trailing-stop/ru.md) |
| 267 | [Risk/Reward ratio](chapters/267-risk-reward-ratio/ru.md) |
| 268 | [Kelly Criterion: оптимальный размер ставки](chapters/268-kelly-criterion-optimal-bet-size/ru.md) |
| 269 | [Портфельная аллокация](chapters/269-portfolio-allocation/ru.md) |
| 270 | [Корреляция активов](chapters/270-asset-correlation/ru.md) |
| 271 | [Volatility: измеряем волатильность](chapters/271-volatility-measuring/ru.md) |
| 272 | [Drawdown: просадка портфеля](chapters/272-drawdown-portfolio-decline/ru.md) |
| 273 | [Sharpe Ratio: доходность с учетом риска](chapters/273-sharpe-ratio/ru.md) |
| 274 | [Проект: Библиотека индикаторов](chapters/274-project-indicators-library/ru.md) |

</details>

<details>
<summary>Месяц 10 · Бэктестинг · дни 275–304 · написано 30/30</summary>

| День | Тема |
|---|---|
| 275 | [Что такое бэктестинг](chapters/275-what-is-backtesting/ru.md) |
| 276 | [Event-driven архитектура бэктестера](chapters/276-event-driven-backtester-architecture/ru.md) |
| 277 | [Загрузка исторических данных](chapters/277-loading-historical-data/ru.md) |
| 278 | [Итерация по свечам](chapters/278-iterating-through-candles/ru.md) |
| 279 | [Эмуляция исполнения ордеров](chapters/279-order-execution-emulation/ru.md) |
| 280 | [Проскальзывание: slippage модель](chapters/280-slippage-model/ru.md) |
| 281 | [Комиссии: учитываем издержки](chapters/281-commissions-accounting-costs/ru.md) |
| 282 | [Equity curve: кривая капитала](chapters/282-equity-curve/ru.md) |
| 283 | [Метрики: общая прибыль](chapters/283-metrics-total-profit/ru.md) |
| 284 | [Метрики: количество сделок](chapters/284-metrics-number-of-trades/ru.md) |
| 285 | [Метрики: win rate](chapters/285-metrics-win-rate/ru.md) |
| 286 | [Метрики: profit factor](chapters/286-metrics-profit-factor/ru.md) |
| 287 | [Метрики: максимальная просадка](chapters/287-metrics-maximum-drawdown/ru.md) |
| 288 | [Генерация отчета](chapters/288-report-generation/ru.md) |
| 289 | [Визуализация результатов](chapters/289-results-visualization/ru.md) |
| 290 | [Walk-forward анализ](chapters/290-walk-forward-analysis/ru.md) |
| 291 | [Out-of-sample тестирование](chapters/291-out-of-sample-testing/ru.md) |
| 292 | [Оптимизация параметров](chapters/292-parameter-optimization/ru.md) |
| 293 | [Grid search: перебор параметров](chapters/293-grid-search-parameter-sweep/ru.md) |
| 294 | [Overfitting: переобучение стратегии](chapters/294-overfitting-strategy-optimization/ru.md) |
| 295 | [Cross-validation для стратегий](chapters/295-cross-validation-strategies/ru.md) |
| 296 | [Monte Carlo симуляция](chapters/296-monte-carlo-simulation/ru.md) |
| 297 | [Bootstrap: оценка стабильности](chapters/297-bootstrap-stability-assessment/ru.md) |
| 298 | [Мульти-таймфрейм тестирование](chapters/298-multi-timeframe-testing/ru.md) |
| 299 | [Мульти-инструмент тестирование](chapters/299-multi-instrument-testing/ru.md) |
| 300 | [Stress testing: экстремальные условия](chapters/300-stress-testing-extreme-conditions/ru.md) |
| 301 | [Paper trading: виртуальная торговля](chapters/301-paper-trading/ru.md) |
| 302 | [Сравнение стратегий](chapters/302-comparing-strategies/ru.md) |
| 303 | [Документирование результатов](chapters/303-documenting-results/ru.md) |
| 304 | [Проект: Бэктестинг движок](chapters/304-project-backtesting-engine/ru.md) |

</details>

<details>
<summary>Месяц 11 · Оптимизация · дни 305–334 · написано 30/30</summary>

| День | Тема |
|---|---|
| 305 | [Профилирование: где тратится время](chapters/305-profiling-where-time-is-spent/ru.md) |
| 306 | [cargo flamegraph: визуализация производительности](chapters/306-cargo-flamegraph/ru.md) |
| 307 | [Бенчмарки: criterion crate](chapters/307-benchmarks-criterion/ru.md) |
| 308 | [Микрооптимизации: алокации](chapters/308-micro-optimizations-allocations/ru.md) |
| 309 | [String vs &str в горячих путях](chapters/309-string-vs-str-hot-paths/ru.md) |
| 310 | [Vec с предаллокацией](chapters/310-vec-preallocation/ru.md) |
| 311 | [Итераторы vs циклы: что быстрее](chapters/311-iterators-vs-loops/ru.md) |
| 312 | [SIMD: параллельные вычисления](chapters/312-simd-parallel-computations/ru.md) |
| 313 | [unsafe: когда оправдано](chapters/313-unsafe-when-justified/ru.md) |
| 314 | [FFI: интеграция с C библиотеками](chapters/314-ffi-c-library-integration/ru.md) |
| 315 | [Компиляция в release mode](chapters/315-compiling-release-mode/ru.md) |
| 316 | [LTO: Link Time Optimization](chapters/316-lto-link-time-optimization/ru.md) |
| 317 | [PGO: Profile Guided Optimization](chapters/317-pgo-profile-guided-optimization/ru.md) |
| 318 | [Размер бинарника: уменьшаем](chapters/318-binary-size-reducing/ru.md) |
| 319 | [Память: отслеживание утечек](chapters/319-memory-tracking-leaks/ru.md) |
| 320 | [valgrind и heaptrack](chapters/320-valgrind-and-heaptrack/ru.md) |
| 321 | [Кеширование результатов](chapters/321-result-caching/ru.md) |
| 322 | [Lazy evaluation: ленивые вычисления](chapters/322-lazy-evaluation/ru.md) |
| 323 | [Zero-copy: избегаем копирования](chapters/323-zero-copy-avoiding-copies/ru.md) |
| 324 | [Custom allocators: свои аллокаторы](chapters/324-custom-allocators/ru.md) |
| 325 | [jemalloc и mimalloc](chapters/325-jemalloc-mimalloc/ru.md) |
| 326 | [Async vs threading: выбор модели](chapters/326-async-vs-threading/ru.md) |
| 327 | [Оптимизация запросов к БД](chapters/327-database-query-optimization/ru.md) |
| 328 | [Оптимизация сетевого кода](chapters/328-network-code-optimization/ru.md) |
| 329 | [Батчинг операций](chapters/329-operation-batching/ru.md) |
| 330 | [Lock-free структуры данных](chapters/330-lock-free-data-structures/ru.md) |
| 331 | [Latency vs Throughput](chapters/331-latency-vs-throughput/ru.md) |
| 332 | [Tail latency: p99 оптимизация](chapters/332-tail-latency-p99-optimization/ru.md) |
| 333 | [Нагрузочное тестирование](chapters/333-load-testing/ru.md) |
| 334 | [Проект: Высокопроизводительный матчер](chapters/334-project-high-performance-matcher/ru.md) |

</details>

<details>
<summary>Месяц 12 · Продакшн · дни 335–365 · написано 31/31</summary>

| День | Тема |
|---|---|
| 335 | [Архитектура торгового бота](chapters/335-trading-bot-architecture/ru.md) |
| 336 | [Конфигурация для разных сред](chapters/336-environment-configuration/ru.md) |
| 337 | [Feature flags: включаем функции](chapters/337-feature-flags/ru.md) |
| 338 | [Graceful shutdown: корректное завершение](chapters/338-graceful-shutdown/ru.md) |
| 339 | [Health checks: проверка здоровья](chapters/339-health-checks/ru.md) |
| 340 | [Metrics: prometheus метрики](chapters/340-metrics-prometheus-metrics/ru.md) |
| 341 | [Трейсинг распределенных систем](chapters/341-distributed-tracing/ru.md) |
| 342 | [Алерты: уведомления о проблемах](chapters/342-alerts-problem-notifications/ru.md) |
| 343 | [Docker: контейнеризация бота](chapters/343-docker-bot-containerization/ru.md) |
| 344 | [Docker Compose: локальное окружение](chapters/344-docker-compose-local-environment/ru.md) |
| 345 | [CI/CD: автоматический деплой](chapters/345-cicd-automatic-deployment/ru.md) |
| 346 | [GitHub Actions для Rust](chapters/346-github-actions-for-rust/ru.md) |
| 347 | [Тестирование в CI](chapters/347-testing-in-ci/ru.md) |
| 348 | [Линтеры: clippy](chapters/348-linters-clippy/ru.md) |
| 349 | [Форматирование: rustfmt](chapters/349-formatting-rustfmt/ru.md) |
| 350 | [Security audit: cargo audit](chapters/350-security-audit-cargo-audit/ru.md) |
| 351 | [Документация: rustdoc](chapters/351-documentation-rustdoc/ru.md) |
| 352 | [Публикация на crates.io](chapters/352-publishing-crates-io/ru.md) |
| 353 | [Мониторинг в продакшене](chapters/353-production-monitoring/ru.md) |
| 354 | [Логи в продакшене](chapters/354-production-logging/ru.md) |
| 355 | [Ротация секретов](chapters/355-secret-rotation/ru.md) |
| 356 | [Резервное копирование](chapters/356-backups/ru.md) |
| 357 | [Disaster recovery](chapters/357-disaster-recovery/ru.md) |
| 358 | [Масштабирование горизонтальное](chapters/358-horizontal-scaling/ru.md) |
| 359 | [Kubernetes: оркестрация](chapters/359-kubernetes-orchestration/ru.md) |
| 360 | [Canary deployments](chapters/360-canary-deployments/ru.md) |
| 361 | [A/B тестирование стратегий](chapters/361-ab-strategy-testing/ru.md) |
| 362 | [Пост-мортем: анализ инцидентов](chapters/362-post-mortem-incident-analysis/ru.md) |
| 363 | [Compliance: соответствие требованиям](chapters/363-compliance/ru.md) |
| 364 | [Рефакторинг: эволюция системы](chapters/364-refactoring-system-evolution/ru.md) |
| 365 | [Финал: собираем все вместе](chapters/365-final-putting-it-all-together/ru.md) |

</details>


## Устройство репозитория

```
chapters/       по папке на день: ru.md, en.md (у некоторых еще experiments/)
assets/         обложки, их собирает scripts/readme/gen_cover.py
scripts/readme/ таблицы программы и генератор этого README
scripts/        инструменты для задач по главам
examples/       самостоятельный код к одной главе (ch285)
experiments/    старые черновые крейты; новые эксперименты кладем в chapters/<день>-<тема>/experiments/
```

## Как помочь

- **Написать недостающую главу.** Выберите ее в [#599](https://github.com/suenot/rust-learning-for-trading/issues/599), следуйте структуре выше, добавьте `ru.md` и `en.md`, откройте pull request.
- **Исправить ошибку или слабое объяснение.** Достаточно pull request с правкой.
- **README и обложки генерируются.** Правьте `scripts/readme/` и запускайте `python3 scripts/readme/gen_readme.py` и `python3 scripts/readme/gen_cover.py`, а не готовые файлы.

## Дисклеймер

Это учебный материал. Код не является финансовой рекомендацией и не готов торговать реальными деньгами. Проверяйте все сами, прежде чем подпускать его к боевому счету.
