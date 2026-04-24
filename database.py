const DEMO_TEXT = `Интервальное повторение помогает переносить знания из кратковременной памяти в долговременную, потому что материал возвращается к студенту в тот момент, когда он уже начал забываться. Однако само повторение работает значительно лучше, если его дополняет активное воспроизведение: студент не просто перечитывает конспект, а пытается самостоятельно восстановить ответ, правило или объяснение. Такая комбинация снижает иллюзию знания и делает обучение более точным, потому что человек быстрее замечает пробелы в понимании.

Современные цифровые платформы усиливают этот эффект за счёт адаптивной логики. Они анализируют ошибки, отслеживают скорость ответа и подбирают сложность следующего задания так, чтобы ученик работал в зоне оптимального усилия. Если система замечает устойчивое понимание темы, она увеличивает интервал до следующего повторения. Если же пользователь регулярно ошибается, платформа возвращает тему раньше и предлагает дополнительное объяснение или карточку по ключевой идее.

Поэтому эффективное обучение строится не вокруг механического запоминания слов, а вокруг цикла: попытка вспомнить, проверка результата, объяснение ошибки и повторное возвращение к понятию через разумный интервал. Главная ценность такого подхода состоит в том, что он укрепляет понимание смысла, а не просто узнавание знакомой формулировки.`;

const state = {
    currentQuiz: null,
};

const elements = {
    textInput: document.getElementById('text-input'),
    status: document.getElementById('status'),
    summaryOutput: document.getElementById('summary-output'),
    quizOutput: document.getElementById('quiz-output'),
    flashcardsOutput: document.getElementById('flashcards-output'),
    summaryMeta: document.getElementById('summary-meta'),
    quizMeta: document.getElementById('quiz-meta'),
    flashcardsMeta: document.getElementById('flashcards-meta'),
    summaryBtn: document.getElementById('summary-btn'),
    quizBtn: document.getElementById('quiz-btn'),
    flashcardsBtn: document.getElementById('flashcards-btn'),
    loadDemoBtn: document.getElementById('load-demo-btn'),
    clearBtn: document.getElementById('clear-btn'),
};

function setStatus(message, type = 'default') {
    elements.status.textContent = message;
    elements.status.className = 'status-card';
    if (type !== 'default') {
        elements.status.classList.add(type);
    }
}

function toggleLoading(isLoading, actionLabel = '') {
    [elements.summaryBtn, elements.quizBtn, elements.flashcardsBtn, elements.loadDemoBtn, elements.clearBtn].forEach((button) => {
        button.disabled = isLoading;
    });

    if (isLoading) {
        setStatus(`Выполняется ${actionLabel}. Анализируем смысл текста и готовим результат...`);
    }
}

function createMetaBadge(text, variant = '') {
    const span = document.createElement('span');
    span.className = 'meta-badge';
    if (variant) {
        span.classList.add(variant);
    }
    span.textContent = text;
    return span;
}

function renderMeta(target, data) {
    target.innerHTML = '';
    target.appendChild(createMetaBadge(`Качество: ${data.quality_score}/10`, 'quality'));
    target.appendChild(createMetaBadge(`SQLite ID: ${data.saved_record_id}`, 'saved'));
}

function createTextBlock(title, text, className = 'highlight-box') {
    const wrapper = document.createElement('div');
    wrapper.className = className;

    const heading = document.createElement('h3');
    heading.textContent = title;
    wrapper.appendChild(heading);

    const paragraph = document.createElement('p');
    paragraph.textContent = text;
    wrapper.appendChild(paragraph);

    return wrapper;
}

function createListCard(title, items) {
    const wrapper = document.createElement('div');
    wrapper.className = 'list-card';

    const heading = document.createElement('h3');
    heading.textContent = title;
    wrapper.appendChild(heading);

    const list = document.createElement('ul');
    items.forEach((item) => {
        const li = document.createElement('li');
        li.textContent = item;
        list.appendChild(li);
    });
    wrapper.appendChild(list);

    return wrapper;
}

function createTermListCard(title, terms) {
    const wrapper = document.createElement('div');
    wrapper.className = 'list-card';

    const heading = document.createElement('h3');
    heading.textContent = title;
    wrapper.appendChild(heading);

    const list = document.createElement('ul');
    list.className = 'term-list';

    terms.forEach((term) => {
        const item = document.createElement('li');
        item.className = 'term-item';

        const termTitle = document.createElement('h4');
        termTitle.textContent = term.term;
        item.appendChild(termTitle);

        const description = document.createElement('p');
        description.textContent = term.role;
        item.appendChild(description);

        list.appendChild(item);
    });

    wrapper.appendChild(list);
    return wrapper;
}

function createExplanationBox(text) {
    return createTextBlock('Почему именно эти элементы', text, 'explanation-box');
}

function renderSummary(data) {
    elements.summaryOutput.innerHTML = '';

    const stack = document.createElement('div');
    stack.className = 'content-stack';
    stack.appendChild(createTextBlock('Main idea', data.main_idea));
    stack.appendChild(createTextBlock('Цель автора', data.author_intent));

    const grid = document.createElement('div');
    grid.className = 'list-grid';
    grid.appendChild(createListCard('Key concepts', data.key_concepts));
    grid.appendChild(createListCard('Key ideas', data.key_ideas));
    stack.appendChild(grid);

    stack.appendChild(createTermListCard('Важные термины и их роль', data.important_terms));
    stack.appendChild(createExplanationBox(data.explanation));

    elements.summaryOutput.appendChild(stack);
    renderMeta(elements.summaryMeta, data);
    document.getElementById('summary-card').scrollIntoView({ behavior: 'smooth', block: 'start' });
}

function buildQuizOption(question, optionText, optionIndex) {
    const label = document.createElement('label');
    label.className = 'option-item';

    const input = document.createElement('input');
    input.type = 'radio';
    input.name = `question-${question.id}`;
    input.value = String(optionIndex);

    const text = document.createElement('span');
    text.textContent = optionText;

    label.appendChild(input);
    label.appendChild(text);
    return label;
}

function renderQuiz(data) {
    state.currentQuiz = data;
    elements.quizOutput.innerHTML = '';

    const stack = document.createElement('div');
    stack.className = 'content-stack';
    stack.appendChild(createTextBlock('Главная идея для ориентира', data.main_idea));
    stack.appendChild(createListCard('Опорные понятия теста', data.key_concepts));

    const list = document.createElement('div');
    list.className = 'quiz-list';

    data.questions.forEach((question) => {
        const card = document.createElement('div');
        card.className = 'quiz-question';
        card.dataset.questionId = String(question.id);

        const typeBadge = document.createElement('span');
        typeBadge.className = 'question-type';
        typeBadge.textContent = question.question_type;
        card.appendChild(typeBadge);

        const title = document.createElement('h3');
        title.textContent = `${question.id}. ${question.question}`;
        card.appendChild(title);

        const options = document.createElement('div');
        options.className = 'option-list';
        question.options.forEach((option, index) => {
            options.appendChild(buildQuizOption(question, option, index));
        });
        card.appendChild(options);

        const explanation = document.createElement('p');
        explanation.className = 'explanation-text hidden';
        explanation.textContent = `Пояснение: ${question.explanation}`;
        card.appendChild(explanation);

        list.appendChild(card);
    });

    stack.appendChild(list);

    const scoreButton = document.createElement('button');
    scoreButton.className = 'score-button';
    scoreButton.type = 'button';
    scoreButton.textContent = 'Проверить результат';
    scoreButton.addEventListener('click', gradeQuiz);
    stack.appendChild(scoreButton);

    const scoreBox = document.createElement('div');
    scoreBox.id = 'quiz-score-box';
    scoreBox.className = 'quiz-score hidden';
    stack.appendChild(scoreBox);

    stack.appendChild(createExplanationBox(data.explanation));
    elements.quizOutput.appendChild(stack);
    renderMeta(elements.quizMeta, data);
    document.getElementById('quiz-card').scrollIntoView({ behavior: 'smooth', block: 'start' });
}

function gradeQuiz() {
    if (!state.currentQuiz) {
        return;
    }

    let correctCount = 0;
    let answeredCount = 0;

    state.currentQuiz.questions.forEach((question) => {
        const card = document.querySelector(`[data-question-id="${question.id}"]`);
        const selected = card.querySelector(`input[name="question-${question.id}"]:checked`);
        const explanation = card.querySelector('.explanation-text');
        explanation.classList.remove('hidden');

        card.querySelectorAll('.option-item').forEach((optionLabel, optionIndex) => {
            optionLabel.classList.remove('correct', 'wrong');
            if (optionIndex === question.correct_index) {
                optionLabel.classList.add('correct');
            }
        });

        if (selected) {
            answeredCount += 1;
            if (Number(selected.value) === question.correct_index) {
                correctCount += 1;
            } else {
                selected.closest('.option-item').classList.add('wrong');
            }
        }
    });

    const scoreBox = document.getElementById('quiz-score-box');
    scoreBox.classList.remove('hidden');
    scoreBox.innerHTML = '';

    const heading = document.createElement('h3');
    heading.textContent = `Результат: ${correctCount} из ${state.currentQuiz.questions.length}`;
    scoreBox.appendChild(heading);

    const summary = document.createElement('p');
    const percentage = Math.round((correctCount / state.currentQuiz.questions.length) * 100);
    summary.textContent = answeredCount < state.currentQuiz.questions.length
        ? `Вы ответили не на все вопросы. Текущий результат: ${percentage}%.`
        : `Вы завершили тест. Итоговый процент: ${percentage}%.`;
    scoreBox.appendChild(summary);

    const hint = document.createElement('p');
    hint.className = 'explanation-text';
    hint.textContent = 'Зелёным отмечены правильные ответы, красным — выбранные неверно. Пояснения открыты под каждым вопросом.';
    scoreBox.appendChild(hint);

    scoreBox.scrollIntoView({ behavior: 'smooth', block: 'center' });
}

function renderFlashcards(data) {
    elements.flashcardsOutput.innerHTML = '';

    const stack = document.createElement('div');
    stack.className = 'content-stack';
    stack.appendChild(createTextBlock('Смысловой ориентир', data.main_idea));
    stack.appendChild(createListCard('Ключевые понятия карточек', data.key_concepts));

    const grid = document.createElement('div');
    grid.className = 'flashcards-grid';

    data.flashcards.forEach((cardData) => {
        const card = document.createElement('div');
        card.className = 'flashcard';

        const inner = document.createElement('div');
        inner.className = 'flashcard-inner';
        inner.setAttribute('tabindex', '0');
        inner.setAttribute('role', 'button');
        inner.setAttribute('aria-label', 'Перевернуть карточку');

        const front = document.createElement('div');
        front.className = 'flashcard-face front';
        const frontLabel = document.createElement('span');
        frontLabel.className = 'flashcard-label';
        frontLabel.textContent = `Card ${cardData.id} · Front`;
        const frontText = document.createElement('div');
        frontText.className = 'flashcard-text';
        frontText.textContent = cardData.front;
        const frontHint = document.createElement('div');
        frontHint.className = 'flashcard-hint';
        frontHint.textContent = 'Нажмите, чтобы увидеть объяснение.';
        front.append(frontLabel, frontText, frontHint);

        const back = document.createElement('div');
        back.className = 'flashcard-face back';
        const backLabel = document.createElement('span');
        backLabel.className = 'flashcard-label';
        backLabel.textContent = `Card ${cardData.id} · Back`;
        const backText = document.createElement('div');
        backText.className = 'flashcard-text';
        backText.textContent = cardData.back;
        const backHint = document.createElement('div');
        backHint.className = 'flashcard-hint';
        backHint.textContent = 'Нажмите ещё раз, чтобы вернуться к вопросу.';
        back.append(backLabel, backText, backHint);

        inner.append(front, back);
        card.appendChild(inner);

        const toggleCard = () => card.classList.toggle('is-flipped');
        inner.addEventListener('click', toggleCard);
        inner.addEventListener('keydown', (event) => {
            if (event.key === 'Enter' || event.key === ' ') {
                event.preventDefault();
                toggleCard();
            }
        });

        grid.appendChild(card);
    });

    stack.appendChild(grid);
    stack.appendChild(createExplanationBox(data.explanation));

    elements.flashcardsOutput.appendChild(stack);
    renderMeta(elements.flashcardsMeta, data);
    document.getElementById('flashcards-card').scrollIntoView({ behavior: 'smooth', block: 'start' });
}

async function runAction(endpoint, label, renderer) {
    const text = elements.textInput.value.trim();
    if (text.length < 80 || text.split(/\s+/).length < 20) {
        setStatus('Введите более содержательный текст: минимум 80 символов и 20 слов.', 'error');
        return;
    }

    toggleLoading(true, label);

    try {
        const response = await fetch(endpoint, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ text }),
        });

        const data = await response.json();
        if (!response.ok) {
            throw new Error(data.detail || 'Не удалось обработать запрос.');
        }

        renderer(data);
        setStatus(`${label} готово. Результат сохранён в SQLite под записью #${data.saved_record_id}.`, 'success');
    } catch (error) {
        setStatus(error.message || 'Произошла ошибка при обработке запроса.', 'error');
    } finally {
        toggleLoading(false);
    }
}

function initializeDemoText() {
    if (!elements.textInput.value.trim()) {
        elements.textInput.value = DEMO_TEXT;
    }
}

elements.summaryBtn.addEventListener('click', () => runAction('/summarize', 'краткое содержание', renderSummary));
elements.quizBtn.addEventListener('click', () => runAction('/quiz', 'тест', renderQuiz));
elements.flashcardsBtn.addEventListener('click', () => runAction('/flashcards', 'карточки', renderFlashcards));

elements.loadDemoBtn.addEventListener('click', () => {
    elements.textInput.value = DEMO_TEXT;
    setStatus('Demo-текст загружен. Теперь можно запустить любую генерацию.');
});

elements.clearBtn.addEventListener('click', () => {
    elements.textInput.value = '';
    setStatus('Поле очищено. Вставьте свой текст для анализа.');
});

initializeDemoText();
