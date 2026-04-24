:root {
    --bg: #0f172a;
    --bg-soft: #111827;
    --card: rgba(255, 255, 255, 0.92);
    --card-strong: #ffffff;
    --text: #0f172a;
    --muted: #475569;
    --line: rgba(148, 163, 184, 0.25);
    --primary: #2563eb;
    --secondary: #7c3aed;
    --accent: #0891b2;
    --success: #047857;
    --danger: #dc2626;
    --warning: #d97706;
    --shadow: 0 20px 45px rgba(15, 23, 42, 0.18);
    --radius-xl: 24px;
    --radius-lg: 18px;
    --radius-md: 14px;
}

* {
    box-sizing: border-box;
}

body {
    margin: 0;
    font-family: Inter, Arial, Helvetica, sans-serif;
    background:
        radial-gradient(circle at top left, rgba(37, 99, 235, 0.28), transparent 28%),
        radial-gradient(circle at top right, rgba(124, 58, 237, 0.22), transparent 22%),
        linear-gradient(135deg, #020617 0%, #0f172a 38%, #111827 100%);
    color: #f8fafc;
    min-height: 100vh;
}

button,
textarea,
input {
    font: inherit;
}

.page-shell {
    width: min(1380px, calc(100% - 32px));
    margin: 24px auto 48px;
}

.hero-card {
    display: flex;
    justify-content: space-between;
    gap: 24px;
    padding: 28px;
    border-radius: var(--radius-xl);
    background: linear-gradient(135deg, rgba(15, 23, 42, 0.86), rgba(30, 41, 59, 0.82));
    border: 1px solid rgba(255, 255, 255, 0.08);
    box-shadow: var(--shadow);
    backdrop-filter: blur(14px);
}

.eyebrow {
    margin: 0 0 10px;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #93c5fd;
    font-size: 0.82rem;
    font-weight: 700;
}

h1 {
    margin: 0;
    font-size: clamp(2rem, 4vw, 3.2rem);
    line-height: 1.05;
}

.hero-text {
    margin: 16px 0 0;
    max-width: 760px;
    font-size: 1.02rem;
    line-height: 1.65;
    color: rgba(248, 250, 252, 0.88);
}

.hero-badges {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    align-content: flex-start;
    justify-content: flex-end;
    min-width: 220px;
}

.pill,
.badge,
.meta-badge {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 9px 14px;
    border-radius: 999px;
    font-size: 0.92rem;
    font-weight: 700;
}

.pill {
    background: rgba(148, 163, 184, 0.16);
    color: #e2e8f0;
    border: 1px solid rgba(255, 255, 255, 0.08);
}

.layout-grid {
    margin-top: 22px;
    display: grid;
    grid-template-columns: minmax(320px, 460px) minmax(0, 1fr);
    gap: 22px;
}

.card {
    background: var(--card);
    color: var(--text);
    border-radius: var(--radius-xl);
    box-shadow: var(--shadow);
    border: 1px solid rgba(255, 255, 255, 0.6);
}

.input-panel {
    padding: 22px;
    position: sticky;
    top: 22px;
    align-self: start;
}

.section-header {
    display: flex;
    justify-content: space-between;
    gap: 16px;
    align-items: flex-start;
    margin-bottom: 18px;
}

.section-header h2 {
    margin: 0;
    font-size: 1.35rem;
}

.section-header p {
    margin: 6px 0 0;
    color: var(--muted);
    line-height: 1.55;
}

.mini-actions {
    display: flex;
    gap: 10px;
    flex-wrap: wrap;
}

textarea {
    width: 100%;
    min-height: 400px;
    border-radius: var(--radius-lg);
    padding: 18px;
    border: 1px solid rgba(148, 163, 184, 0.4);
    background: rgba(248, 250, 252, 0.95);
    color: var(--text);
    line-height: 1.65;
    resize: vertical;
    transition: border-color 0.2s ease, box-shadow 0.2s ease;
}

textarea:focus {
    outline: none;
    border-color: rgba(37, 99, 235, 0.55);
    box-shadow: 0 0 0 4px rgba(37, 99, 235, 0.12);
}

.action-grid {
    display: grid;
    grid-template-columns: 1fr;
    gap: 12px;
    margin-top: 16px;
}

.action-button,
.ghost-button,
.score-button {
    border: none;
    cursor: pointer;
    transition: transform 0.18s ease, box-shadow 0.18s ease, opacity 0.18s ease;
}

.action-button:hover,
.ghost-button:hover,
.score-button:hover {
    transform: translateY(-1px);
}

.action-button:disabled,
.ghost-button:disabled,
.score-button:disabled {
    cursor: not-allowed;
    opacity: 0.65;
    transform: none;
}

.action-button {
    color: #fff;
    padding: 16px 18px;
    border-radius: var(--radius-md);
    font-weight: 700;
    box-shadow: 0 12px 24px rgba(15, 23, 42, 0.14);
}

.action-button.primary {
    background: linear-gradient(135deg, #2563eb, #1d4ed8);
}

.action-button.secondary {
    background: linear-gradient(135deg, #7c3aed, #6d28d9);
}

.action-button.accent {
    background: linear-gradient(135deg, #0891b2, #0f766e);
}

.ghost-button {
    padding: 10px 14px;
    border-radius: 999px;
    background: rgba(15, 23, 42, 0.06);
    color: var(--text);
    font-weight: 700;
}

.tips-box {
    margin-top: 18px;
    padding: 18px;
    border-radius: var(--radius-lg);
    background: linear-gradient(135deg, rgba(37, 99, 235, 0.08), rgba(124, 58, 237, 0.07));
    border: 1px solid rgba(37, 99, 235, 0.12);
}

.tips-box h3 {
    margin: 0 0 12px;
    font-size: 1rem;
}

.tips-box ul {
    margin: 0;
    padding-left: 20px;
    color: var(--muted);
    line-height: 1.6;
}

.results-panel {
    display: flex;
    flex-direction: column;
    gap: 18px;
}

.status-card {
    padding: 16px 18px;
    border-radius: var(--radius-lg);
    background: rgba(255, 255, 255, 0.1);
    border: 1px solid rgba(255, 255, 255, 0.08);
    color: #e2e8f0;
    box-shadow: 0 10px 24px rgba(15, 23, 42, 0.18);
}

.status-card.success {
    background: rgba(4, 120, 87, 0.16);
    border-color: rgba(16, 185, 129, 0.28);
}

.status-card.error {
    background: rgba(220, 38, 38, 0.18);
    border-color: rgba(248, 113, 113, 0.28);
}

.result-card {
    padding: 22px;
}

.result-meta {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    justify-content: flex-end;
}

.meta-badge {
    background: rgba(15, 23, 42, 0.06);
    color: var(--text);
}

.meta-badge.quality {
    background: rgba(37, 99, 235, 0.1);
    color: #1d4ed8;
}

.meta-badge.saved {
    background: rgba(4, 120, 87, 0.1);
    color: var(--success);
}

.placeholder {
    padding: 20px;
    border-radius: var(--radius-lg);
    border: 1px dashed rgba(148, 163, 184, 0.45);
    color: var(--muted);
    background: rgba(248, 250, 252, 0.72);
}

.content-stack {
    display: grid;
    gap: 16px;
}

.highlight-box {
    padding: 18px;
    border-radius: var(--radius-lg);
    background: linear-gradient(135deg, rgba(37, 99, 235, 0.08), rgba(14, 165, 233, 0.08));
    border: 1px solid rgba(37, 99, 235, 0.12);
}

.highlight-box h3,
.list-card h3,
.explanation-box h3,
.quiz-score h3 {
    margin: 0 0 10px;
    font-size: 1rem;
}

.highlight-box p,
.list-card li,
.explanation-box p,
.quiz-question p,
.term-item p,
.quiz-score p {
    margin: 0;
    line-height: 1.65;
    color: var(--text);
}

.list-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: 14px;
}

.list-card,
.explanation-box,
.quiz-question,
.term-item,
.quiz-score {
    padding: 18px;
    border-radius: var(--radius-lg);
    background: var(--card-strong);
    border: 1px solid var(--line);
}

.list-card ul,
.term-list {
    margin: 0;
    padding-left: 20px;
    display: grid;
    gap: 10px;
}

.term-list {
    padding-left: 0;
    list-style: none;
}

.term-item h4 {
    margin: 0 0 8px;
    font-size: 1rem;
}

.quiz-list {
    display: grid;
    gap: 16px;
}

.quiz-question h3 {
    margin: 0 0 12px;
    font-size: 1rem;
}

.question-type {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    margin-bottom: 12px;
    padding: 7px 12px;
    border-radius: 999px;
    background: rgba(124, 58, 237, 0.08);
    color: #6d28d9;
    font-size: 0.84rem;
    font-weight: 700;
}

.option-list {
    display: grid;
    gap: 10px;
    margin-top: 12px;
}

.option-item {
    display: flex;
    gap: 12px;
    align-items: flex-start;
    padding: 12px 14px;
    border-radius: 14px;
    border: 1px solid rgba(148, 163, 184, 0.3);
    background: rgba(248, 250, 252, 0.9);
}

.option-item.correct {
    border-color: rgba(16, 185, 129, 0.5);
    background: rgba(16, 185, 129, 0.1);
}

.option-item.wrong {
    border-color: rgba(239, 68, 68, 0.45);
    background: rgba(239, 68, 68, 0.08);
}

.option-item input {
    margin-top: 4px;
}

.score-button {
    margin-top: 18px;
    padding: 14px 18px;
    border-radius: var(--radius-md);
    background: linear-gradient(135deg, #0f766e, #0891b2);
    color: #fff;
    font-weight: 700;
}

.quiz-score {
    margin-top: 18px;
    background: linear-gradient(135deg, rgba(8, 145, 178, 0.1), rgba(15, 118, 110, 0.08));
}

.explanation-text {
    margin-top: 10px;
    color: var(--muted);
    font-size: 0.95rem;
}

.flashcards-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: 16px;
}

.flashcard {
    perspective: 1200px;
    min-height: 220px;
}

.flashcard-inner {
    position: relative;
    width: 100%;
    min-height: 220px;
    transform-style: preserve-3d;
    transition: transform 0.55s ease;
    cursor: pointer;
}

.flashcard.is-flipped .flashcard-inner {
    transform: rotateY(180deg);
}

.flashcard-face {
    position: absolute;
    inset: 0;
    padding: 18px;
    border-radius: var(--radius-lg);
    backface-visibility: hidden;
    border: 1px solid var(--line);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 18px;
    box-shadow: 0 12px 30px rgba(15, 23, 42, 0.08);
}

.flashcard-face.front {
    background: linear-gradient(135deg, rgba(37, 99, 235, 0.1), rgba(124, 58, 237, 0.12));
}

.flashcard-face.back {
    background: linear-gradient(135deg, rgba(8, 145, 178, 0.12), rgba(15, 118, 110, 0.12));
    transform: rotateY(180deg);
}

.flashcard-label {
    font-size: 0.82rem;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--muted);
    font-weight: 700;
}

.flashcard-text {
    font-size: 1rem;
    line-height: 1.6;
    color: var(--text);
}

.flashcard-hint {
    color: var(--muted);
    font-size: 0.92rem;
}

.hidden {
    display: none;
}

@media (max-width: 1080px) {
    .layout-grid {
        grid-template-columns: 1fr;
    }

    .input-panel {
        position: static;
    }
}

@media (max-width: 720px) {
    .page-shell {
        width: min(100% - 20px, 1380px);
        margin-top: 12px;
    }

    .hero-card,
    .section-header {
        flex-direction: column;
    }

    .hero-badges,
    .result-meta {
        justify-content: flex-start;
    }

    textarea {
        min-height: 320px;
    }
}
