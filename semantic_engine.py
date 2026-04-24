<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>AI Study Companion</title>
    <link rel="stylesheet" href="/static/styles.css" />
</head>
<body>
    <div class="page-shell">
        <header class="hero-card">
            <div>
                <p class="eyebrow">Demo-ready FastAPI app</p>
                <h1>AI Study Companion</h1>
                <p class="hero-text">
                    Вставьте учебный текст и получите смысловое краткое содержание, содержательный тест и концептуальные карточки.
                    Каждая генерация автоматически сохраняется в SQLite.
                </p>
            </div>
            <div class="hero-badges">
                <span class="pill">FastAPI</span>
                <span class="pill">SQLite</span>
                <span class="pill">Semantic analysis</span>
            </div>
        </header>

        <main class="layout-grid">
            <section class="input-panel card">
                <div class="section-header">
                    <div>
                        <h2>Исходный текст</h2>
                        <p>Для демо уже подставлен пример. Его можно отредактировать или заменить своим материалом.</p>
                    </div>
                    <div class="mini-actions">
                        <button id="load-demo-btn" class="ghost-button" type="button">Загрузить demo</button>
                        <button id="clear-btn" class="ghost-button" type="button">Очистить</button>
                    </div>
                </div>

                <textarea id="text-input" placeholder="Вставьте сюда учебный текст на русском или английском языке..."></textarea>

                <div class="action-grid">
                    <button id="summary-btn" class="action-button primary" type="button">Сделать краткое содержание</button>
                    <button id="quiz-btn" class="action-button secondary" type="button">Создать тест</button>
                    <button id="flashcards-btn" class="action-button accent" type="button">Создать карточки</button>
                </div>

                <div class="tips-box">
                    <h3>Что делает движок</h3>
                    <ul>
                        <li>Определяет главную тему текста.</li>
                        <li>Выделяет ключевые идеи и сущности.</li>
                        <li>Создаёт вопросы по смыслу, а не по случайным словам.</li>
                        <li>Формирует карточки, проверяющие понимание идеи.</li>
                    </ul>
                </div>
            </section>

            <section class="results-panel">
                <div id="status" class="status-card">Готово к работе. Нажмите любую кнопку генерации.</div>

                <article class="card result-card" id="summary-card">
                    <div class="section-header">
                        <div>
                            <h2>Краткое содержание</h2>
                            <p>Главная идея, ключевые идеи и важные термины.</p>
                        </div>
                        <div id="summary-meta" class="result-meta"></div>
                    </div>
                    <div id="summary-output" class="placeholder">
                        Здесь появится смысловое краткое содержание текста.
                    </div>
                </article>

                <article class="card result-card" id="quiz-card">
                    <div class="section-header">
                        <div>
                            <h2>Тест</h2>
                            <p>6 содержательных вопросов с вариантами ответов и автоматическим подсчётом результата.</p>
                        </div>
                        <div id="quiz-meta" class="result-meta"></div>
                    </div>
                    <div id="quiz-output" class="placeholder">
                        Здесь появится тест по смыслу текста.
                    </div>
                </article>

                <article class="card result-card" id="flashcards-card">
                    <div class="section-header">
                        <div>
                            <h2>Flashcards</h2>
                            <p>Нажмите на карточку, чтобы перевернуть её и увидеть объяснение.</p>
                        </div>
                        <div id="flashcards-meta" class="result-meta"></div>
                    </div>
                    <div id="flashcards-output" class="placeholder">
                        Здесь появятся карточки для повторения.
                    </div>
                </article>
            </section>
        </main>
    </div>

    <script src="/static/script.js"></script>
</body>
</html>
