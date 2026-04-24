from __future__ import annotations

import math
import re
from collections import Counter, defaultdict
from dataclasses import asdict, dataclass
from typing import Dict, Iterable, List, Tuple

STOPWORDS_RU = {
    "а", "без", "более", "больше", "будет", "будто", "бы", "был", "была", "были", "было", "быть",
    "в", "вам", "вас", "весь", "во", "вот", "все", "всего", "всех", "вы", "где", "да", "даже",
    "для", "до", "его", "ее", "её", "если", "есть", "еще", "ещё", "же", "за", "здесь", "и",
    "из", "или", "им", "их", "к", "как", "какая", "какие", "какой", "когда", "который", "которые",
    "кто", "ли", "либо", "мне", "может", "мы", "на", "над", "надо", "наш", "не", "него", "нее",
    "ней", "нельзя", "нет", "ни", "них", "но", "ну", "о", "об", "однако", "он", "она", "они",
    "оно", "от", "очень", "по", "под", "при", "про", "раз", "с", "сам", "себя", "сейчас", "со",
    "сразу", "так", "также", "такой", "там", "те", "тем", "то", "тогда", "того", "тоже", "только",
    "том", "тот", "ты", "у", "уже", "хотя", "чего", "чей", "чем", "через", "что", "чтобы",
    "эта", "эти", "это", "этого", "этот", "я", "мы", "они", "она", "ему", "ей", "их", "былo",
    "после", "перед", "между", "также", "лишь", "впрочем", "один", "одна", "одно", "несколько",
    "можно", "нужно", "следует", "кроме", "потому", "поэтому", "таким", "образом", "вместе", "лишь",
    "именно", "например", "таком", "такую", "такие", "такая", "этом", "эту", "этим", "этими",
    "каждый", "каждая", "каждое", "каждые", "свой", "своя", "свои", "своё", "свою",
    "вокруг", "само", "такая", "такого", "такому", "таких", "таким", "просто", "значительно", "лучше"
}

STOPWORDS_EN = {
    "a", "an", "and", "are", "as", "at", "be", "been", "being", "but", "by", "can", "could",
    "did", "do", "does", "for", "from", "had", "has", "have", "he", "her", "hers", "him", "his",
    "how", "i", "if", "in", "into", "is", "it", "its", "itself", "just", "like", "may", "might",
    "more", "most", "much", "must", "my", "no", "not", "of", "on", "or", "our", "ours", "out",
    "over", "she", "should", "so", "some", "such", "than", "that", "the", "their", "theirs", "them",
    "then", "there", "these", "they", "this", "those", "through", "to", "too", "under", "up", "us",
    "very", "was", "we", "were", "what", "when", "where", "which", "while", "who", "why", "will",
    "with", "would", "you", "your", "yours", "because", "therefore", "thus", "also", "however",
    "about", "after", "before", "during", "within", "without", "between", "across", "using", "used",
    "around", "overall", "mainly", "only"
}

GENERIC_RU = {
    "пример", "случай", "вещь", "часть", "уровень", "способ", "сторона", "момент", "время", "форма",
    "слово", "текст", "автор", "идея", "система", "процесс", "данные", "метод", "подход", "результат",
    "развитие", "элемент", "основа", "роль", "проблема", "решение", "значение", "область"
}

GENERIC_EN = {
    "example", "case", "thing", "part", "level", "way", "time", "form", "text", "author", "idea",
    "system", "process", "data", "method", "approach", "result", "development", "element", "role",
    "problem", "solution", "area", "context"
}

RU_VERBISH_SUFFIXES = (
    "ать", "ять", "ить", "еть", "ывать", "ировать", "ется", "ются", "ится", "ятся", "овать", "ует",
    "уют", "ал", "ала", "али", "ило", "или", "ет", "ют", "ит", "ят", "ться", "тся"
)

EN_VERBISH_SUFFIXES = (
    "ing", "ed", "ize", "ise", "ify", "ates", "ated", "ating"
)

RU_CONNECTORS = {"потому", "поэтому", "следовательно", "в результате", "из-за", "таким образом", "если", "когда", "чтобы"}
EN_CONNECTORS = {"because", "therefore", "thus", "as a result", "if", "when", "so that", "leads to", "causes"}

PHRASE_EDGE_BLOCKLIST_RU = {"вокруг", "через", "между", "после", "перед", "само", "такая", "такого", "такую", "такой", "таком", "таким", "если", "поэтому", "однако", "главная", "современные", "просто"}
PHRASE_EDGE_BLOCKLIST_EN = {"around", "through", "between", "after", "before", "overall", "however", "if", "therefore"}

TOKEN_RE = re.compile(r"[A-Za-zА-Яа-яЁё0-9][A-Za-zА-Яа-яЁё0-9\-']*")
CAPITALIZED_RE = re.compile(r"(?:[A-ZА-ЯЁ][A-Za-zА-Яа-яЁё0-9\-]+(?:\s+[A-ZА-ЯЁ][A-Za-zА-Яа-яЁё0-9\-]+){0,2}|[A-Z]{2,})")


@dataclass
class ImportantTerm:
    term: str
    role: str


@dataclass
class QuizQuestion:
    id: int
    question_type: str
    question: str
    options: List[str]
    correct_index: int
    explanation: str


@dataclass
class Flashcard:
    id: int
    front: str
    back: str


@dataclass
class AnalysisResult:
    language: str
    main_idea: str
    key_ideas: List[str]
    key_concepts: List[str]
    important_terms: List[ImportantTerm]
    author_intent: str
    questions: List[QuizQuestion]
    flashcards: List[Flashcard]
    explanation: str
    quality_score: int

    def to_dict(self) -> Dict:
        return asdict(self)


class SemanticEngine:
    """Local semantic analysis engine with deterministic quality control."""

    def build_study_pack(self, text: str) -> AnalysisResult:
        normalized = self._normalize_text(text)
        language = self._detect_language(normalized)
        sentences = self._split_sentences(normalized)

        if len(sentences) < 2:
            raise ValueError(
                "Нужно минимум два осмысленных предложения, чтобы построить качественный анализ."
                if language == "ru"
                else "Please provide at least two meaningful sentences for reliable analysis."
            )

        sentence_rows = self._prepare_sentences(sentences, language)
        word_frequency, sentence_occurrence = self._build_word_statistics(sentence_rows)
        scored_rows = self._score_sentences(sentence_rows, word_frequency, language)

        concepts, concept_support = self._extract_concepts(
            scored_rows,
            word_frequency,
            sentence_occurrence,
            language,
        )
        if not concepts:
            concepts = self._fallback_concepts(scored_rows, word_frequency, sentence_occurrence, language)

        key_ideas = self._extract_key_ideas(scored_rows, concepts)
        main_idea = self._build_main_idea(key_ideas, concepts, concept_support, scored_rows)
        author_intent = self._infer_author_intent(scored_rows, concepts, language)
        important_terms = self._build_important_terms(concepts, concept_support, main_idea, language)

        questions = self._generate_questions(
            main_idea=main_idea,
            key_ideas=key_ideas,
            concepts=concepts,
            important_terms=important_terms,
            author_intent=author_intent,
            scored_rows=scored_rows,
            language=language,
            strict=False,
        )
        flashcards = self._generate_flashcards(
            main_idea=main_idea,
            key_ideas=key_ideas,
            concepts=concepts,
            important_terms=important_terms,
            author_intent=author_intent,
            scored_rows=scored_rows,
            language=language,
            strict=False,
        )

        explanation = self._build_selection_explanation(language)
        quality_score = self._quality_control(questions, flashcards, key_ideas, concepts, language)

        if quality_score < 9:
            questions = self._generate_questions(
                main_idea=main_idea,
                key_ideas=key_ideas,
                concepts=concepts,
                important_terms=important_terms,
                author_intent=author_intent,
                scored_rows=scored_rows,
                language=language,
                strict=True,
            )
            flashcards = self._generate_flashcards(
                main_idea=main_idea,
                key_ideas=key_ideas,
                concepts=concepts,
                important_terms=important_terms,
                author_intent=author_intent,
                scored_rows=scored_rows,
                language=language,
                strict=True,
            )
            quality_score = self._quality_control(questions, flashcards, key_ideas, concepts, language)

        return AnalysisResult(
            language=language,
            main_idea=main_idea,
            key_ideas=key_ideas,
            key_concepts=concepts,
            important_terms=important_terms,
            author_intent=author_intent,
            questions=questions,
            flashcards=flashcards,
            explanation=explanation,
            quality_score=quality_score,
        )

    def _normalize_text(self, text: str) -> str:
        cleaned = text.replace("\r", "\n")
        cleaned = re.sub(r"\n{2,}", "\n\n", cleaned)
        cleaned = re.sub(r"[ \t]+", " ", cleaned)
        cleaned = cleaned.strip()
        return cleaned

    def _detect_language(self, text: str) -> str:
        cyrillic = len(re.findall(r"[А-Яа-яЁё]", text))
        latin = len(re.findall(r"[A-Za-z]", text))
        return "ru" if cyrillic >= latin else "en"

    def _split_sentences(self, text: str) -> List[str]:
        prepared = text.replace("\n", " ")
        parts = re.split(r"(?<=[.!?])\s+(?=[\"'«»“”()\[\]A-ZА-ЯЁ0-9])", prepared)
        sentences = [self._clean_sentence(part) for part in parts if self._clean_sentence(part)]
        if len(sentences) == 1:
            secondary = [self._clean_sentence(item) for item in re.split(r"[;:]\s+", prepared) if self._clean_sentence(item)]
            return secondary if len(secondary) > 1 else sentences
        return sentences

    def _clean_sentence(self, sentence: str) -> str:
        sentence = re.sub(r"\s+", " ", sentence).strip(" \t\n\r-—")
        if sentence and sentence[-1] not in ".!?":
            sentence += "."
        return sentence

    def _prepare_sentences(self, sentences: List[str], language: str) -> List[Dict]:
        rows: List[Dict] = []
        stopwords = STOPWORDS_RU if language == "ru" else STOPWORDS_EN
        for index, sentence in enumerate(sentences):
            words_original = TOKEN_RE.findall(sentence)
            words_lower = [word.lower() for word in words_original]
            content_tokens = [
                token
                for token in words_lower
                if len(token) >= 3 and token not in stopwords and any(char.isalpha() for char in token)
            ]
            rows.append(
                {
                    "index": index,
                    "text": sentence,
                    "words_original": words_original,
                    "words_lower": words_lower,
                    "content_tokens": content_tokens,
                    "content_set": set(content_tokens),
                    "score": 0.0,
                }
            )
        return rows

    def _build_word_statistics(self, sentence_rows: List[Dict]) -> Tuple[Counter, Dict[str, int]]:
        frequency: Counter = Counter()
        sentence_occurrence: Dict[str, int] = defaultdict(int)
        for row in sentence_rows:
            frequency.update(row["content_tokens"])
            for token in set(row["content_tokens"]):
                sentence_occurrence[token] += 1
        return frequency, sentence_occurrence

    def _score_sentences(self, sentence_rows: List[Dict], word_frequency: Counter, language: str) -> List[Dict]:
        connectors = RU_CONNECTORS if language == "ru" else EN_CONNECTORS
        scored: List[Dict] = []
        for row in sentence_rows:
            length = max(8, len(row["words_original"]))
            token_weight = sum(1.0 + math.log1p(word_frequency[token]) for token in row["content_tokens"])
            diversity_bonus = min(len(row["content_set"]) / 6.0, 1.8)
            position_bonus = 1.2 if row["index"] == 0 else 0.8 if row["index"] == 1 else 0.25 if row["index"] <= 3 else 0.0
            connector_bonus = 0.6 if any(connector in row["text"].lower() for connector in connectors) else 0.0
            row["score"] = round((token_weight / math.sqrt(length)) + diversity_bonus + position_bonus + connector_bonus, 4)
            scored.append(row)
        return sorted(scored, key=lambda item: item["score"], reverse=True)

    def _select_focus_rows(self, scored_rows: List[Dict], target_count: int = 5) -> List[Dict]:
        if not scored_rows:
            return []

        by_index = sorted(scored_rows, key=lambda item: item["index"])
        selected: List[Dict] = []

        def add_row(row: Dict | None) -> None:
            if row is None:
                return
            if all(existing["index"] != row["index"] for existing in selected):
                selected.append(row)

        add_row(by_index[0])
        closing = next(
            (
                row
                for row in reversed(by_index)
                if any(marker in row["text"].lower() for marker in ["поэтому", "главная", "thus", "therefore", "overall", "in conclusion"])
            ),
            by_index[-1],
        )
        add_row(closing)

        while len(selected) < min(target_count, len(scored_rows)):
            best_row = None
            best_value = float("-inf")
            for row in scored_rows:
                if any(existing["index"] == row["index"] for existing in selected):
                    continue
                similarity_penalty = max(self._jaccard(row["content_set"], existing["content_set"]) for existing in selected) if selected else 0.0
                intro_bonus = 0.9 if row["index"] <= 1 else 0.35 if row["index"] <= 3 else 0.0
                closing_bonus = 0.55 if row["index"] >= by_index[-1]["index"] - 1 else 0.0
                value = row["score"] + intro_bonus + closing_bonus - (0.9 * similarity_penalty)
                if value > best_value:
                    best_row = row
                    best_value = value
            if best_row is None:
                break
            add_row(best_row)

        return sorted(selected, key=lambda item: item["index"])

    def _extract_concepts(
        self,
        scored_rows: List[Dict],
        word_frequency: Counter,
        sentence_occurrence: Dict[str, int],
        language: str,
    ) -> Tuple[List[str], Dict[str, str]]:
        stopwords = STOPWORDS_RU if language == "ru" else STOPWORDS_EN

        candidate_scores: Dict[str, float] = {}
        candidate_lengths: Dict[str, int] = {}
        surface_forms: Dict[str, str] = {}
        concept_support: Dict[str, str] = {}

        focus_rows = self._select_focus_rows(scored_rows, target_count=5)

        for row in focus_rows:
            sentence = row["text"]
            lowered_sentence = sentence.lower()
            row_candidates: List[Tuple[str, float, str, int, str]] = []

            for original_segment, lower_segment in self._iter_phrase_segments(sentence):
                for n in (2, 3):
                    for index in range(len(lower_segment) - n + 1):
                        gram_original = original_segment[index:index + n]
                        gram_lower = lower_segment[index:index + n]
                        if not self._valid_phrase(gram_lower, language):
                            continue
                        phrase_key = " ".join(gram_lower)
                        phrase_surface = " ".join(gram_original)
                        repeated_support = sum(1 for token in gram_lower if word_frequency[token] >= 2 or sentence_occurrence[token] >= 2)
                        intro_bonus = 2.2 if row["index"] == 0 else 1.1 if row["index"] <= 1 else 0.4 if row["index"] <= 3 else 0.0
                        closing_bonus = 1.2 if any(marker in lowered_sentence for marker in ["поэтому", "главная", "thus", "therefore", "overall", "in conclusion"]) else 0.0
                        position_bonus = 1.0 if index == 0 else 0.45 if index == 1 else 0.0
                        specificity_bonus = sum(0.2 for token in gram_lower if len(token) >= 8)
                        rare_penalty = -0.7 if repeated_support == 0 and row["index"] > 2 else 0.0
                        n_bonus = 1.4 if n == 2 else 1.0
                        score = (
                            row["score"] * 0.45
                            + n_bonus
                            + intro_bonus
                            + closing_bonus
                            + position_bonus
                            + (repeated_support * 0.35)
                            + specificity_bonus
                            + rare_penalty
                        )
                        row_candidates.append((phrase_key, score, phrase_surface, len(gram_lower), sentence))

            for entity in CAPITALIZED_RE.findall(sentence):
                normalized = entity.lower().strip()
                if len(normalized) < 4:
                    continue
                if " " not in normalized and not entity.isupper():
                    continue
                if normalized.split()[0] in stopwords:
                    continue
                row_candidates.append((normalized, row["score"] + 1.1, entity.strip(), len(normalized.split()), sentence))

            local_selected: List[str] = []
            for candidate, score, surface, length, supporting_sentence in sorted(
                row_candidates,
                key=lambda item: (item[3] > 1, item[1], len(item[2])),
                reverse=True,
            ):
                if self._should_skip_concept(surface, local_selected):
                    continue
                local_selected.append(surface)
                candidate_scores[candidate] = max(candidate_scores.get(candidate, 0.0), score)
                candidate_lengths[candidate] = length
                surface_forms.setdefault(candidate, surface)
                concept_support.setdefault(candidate, supporting_sentence)
                if len(local_selected) == 2:
                    break

        for token, count in word_frequency.items():
            if not self._valid_single_concept(token, count, sentence_occurrence[token], language):
                continue
            supporting_sentence = next((row["text"] for row in focus_rows if token in row["content_set"]), scored_rows[0]["text"])
            score = (count * 0.85) + (sentence_occurrence[token] * 0.65) + 0.1
            candidate_scores[token] = max(candidate_scores.get(token, 0.0), score)
            candidate_lengths[token] = 1
            surface_forms.setdefault(token, token)
            concept_support.setdefault(token, supporting_sentence)

        ranked = sorted(
            candidate_scores.items(),
            key=lambda item: (candidate_lengths.get(item[0], 1) > 1, candidate_scores[item[0]], len(item[0])),
            reverse=True,
        )
        multiword_ranked = [item for item in ranked if candidate_lengths.get(item[0], 1) > 1]
        single_ranked = [item for item in ranked if candidate_lengths.get(item[0], 1) == 1]

        selected: List[str] = []
        for bucket in (multiword_ranked, single_ranked, ranked):
            for candidate, _score in bucket:
                surface = surface_forms[candidate]
                if self._should_skip_concept(surface, selected):
                    continue
                selected.append(surface)
                if len(selected) == 6:
                    break
            if len(selected) == 6:
                break

        support_by_surface = {}
        for candidate, sentence in concept_support.items():
            surface = surface_forms.get(candidate, candidate)
            if surface in selected:
                support_by_surface[surface] = sentence

        return selected, support_by_surface

    def _fallback_concepts(
        self,
        scored_rows: List[Dict],
        word_frequency: Counter,
        sentence_occurrence: Dict[str, int],
        language: str,
    ) -> List[str]:
        fallback: List[str] = []
        for token, _count in word_frequency.most_common(15):
            if self._valid_single_concept(token, word_frequency[token], sentence_occurrence[token], language):
                if not self._should_skip_concept(token, fallback):
                    fallback.append(token)
            if len(fallback) == 5:
                break
        if not fallback and scored_rows:
            fallback = [word for word in scored_rows[0]["content_tokens"][:5] if len(word) >= 5]
        return fallback

    def _valid_single_concept(self, token: str, count: int, sentence_count: int, language: str) -> bool:
        if len(token) < 5:
            return False
        generic = GENERIC_RU if language == "ru" else GENERIC_EN
        edge_blocklist = PHRASE_EDGE_BLOCKLIST_RU if language == "ru" else PHRASE_EDGE_BLOCKLIST_EN
        if token in generic or token in edge_blocklist:
            return False
        if token.isdigit():
            return False
        if self._is_verbish(token, language):
            return False
        return count >= 2 or sentence_count >= 2

    def _iter_phrase_segments(self, sentence: str) -> List[Tuple[List[str], List[str]]]:
        segments: List[Tuple[List[str], List[str]]] = []
        for segment in re.split(r"[,;:()—-]", sentence):
            words_original = TOKEN_RE.findall(segment)
            if len(words_original) < 2:
                continue
            words_lower = [word.lower() for word in words_original]
            segments.append((words_original, words_lower))
        return segments

    def _valid_phrase(self, gram_lower: List[str], language: str) -> bool:
        stopwords = STOPWORDS_RU if language == "ru" else STOPWORDS_EN
        generic = GENERIC_RU if language == "ru" else GENERIC_EN
        edge_blocklist = PHRASE_EDGE_BLOCKLIST_RU if language == "ru" else PHRASE_EDGE_BLOCKLIST_EN

        if len(gram_lower) < 2:
            return False
        if gram_lower[0] in edge_blocklist or gram_lower[-1] in edge_blocklist:
            return False
        if any(token in stopwords or len(token) < 4 for token in gram_lower):
            return False
        if sum(1 for token in gram_lower if token in generic) > 1:
            return False
        if sum(1 for token in gram_lower if self._is_verbish(token, language)) > 0:
            return False
        return True

    def _is_verbish(self, token: str, language: str) -> bool:
        suffixes = RU_VERBISH_SUFFIXES if language == "ru" else EN_VERBISH_SUFFIXES
        token = token.lower()
        return any(token.endswith(suffix) for suffix in suffixes)

    def _should_skip_concept(self, candidate: str, selected: List[str]) -> bool:
        normalized = candidate.lower()
        for existing in selected:
            existing_normalized = existing.lower()
            existing_tokens = set(existing_normalized.split())
            candidate_tokens = set(normalized.split())
            overlap = len(existing_tokens & candidate_tokens)
            if normalized == existing_normalized:
                return True
            if normalized in existing_normalized or existing_normalized in normalized:
                return True
            if overlap and overlap / max(len(existing_tokens), len(candidate_tokens)) >= 0.75:
                return True
        return False

    def _extract_key_ideas(self, scored_rows: List[Dict], concepts: List[str]) -> List[str]:
        selected: List[Dict] = []
        candidates = [row for row in scored_rows if 6 <= len(row["words_original"]) <= 40]
        target_count = 5 if len(candidates) >= 5 else max(3, min(5, len(candidates)))

        while len(selected) < target_count and candidates:
            best_row = None
            best_value = float("-inf")
            for row in candidates:
                similarity_penalty = 0.0
                if selected:
                    similarity_penalty = max(self._jaccard(row["content_set"], existing["content_set"]) for existing in selected)
                concept_bonus = sum(0.15 for concept in concepts if concept.lower() in row["text"].lower())
                mmr_score = row["score"] + concept_bonus - (0.85 * similarity_penalty)
                if mmr_score > best_value:
                    best_row = row
                    best_value = mmr_score
            if best_row is None:
                break
            selected.append(best_row)
            candidates = [row for row in candidates if row["index"] != best_row["index"]]

        ideas = [self._compress_sentence(row["text"], max_words=26) for row in selected]
        if not ideas and scored_rows:
            ideas = [self._compress_sentence(scored_rows[0]["text"], max_words=24)]
        return ideas[:7]

    def _jaccard(self, left: Iterable[str], right: Iterable[str]) -> float:
        left_set = set(left)
        right_set = set(right)
        if not left_set or not right_set:
            return 0.0
        return len(left_set & right_set) / len(left_set | right_set)

    def _compress_sentence(self, sentence: str, max_words: int = 24) -> str:
        sentence = re.sub(
            r"^(Таким образом|Итак|Во-первых|Во-вторых|В итоге|Кроме того|Однако|Overall|In conclusion|Moreover|However),?\s+",
            "",
            sentence,
            flags=re.IGNORECASE,
        )
        words = sentence.split()
        if len(words) <= max_words:
            return sentence.strip()
        shortened = " ".join(words[:max_words]).rstrip(",;:")
        if shortened[-1] not in ".!?":
            shortened += "..."
        return shortened

    def _build_main_idea(
        self,
        key_ideas: List[str],
        concepts: List[str],
        concept_support: Dict[str, str],
        scored_rows: List[Dict],
    ) -> str:
        if not key_ideas:
            return ""

        lead_sentence = concept_support.get(concepts[0], key_ideas[0]) if concepts else key_ideas[0]
        lead_sentence = self._compress_sentence(lead_sentence, max_words=24)

        closing_sentence = None
        ordered_by_index = sorted(scored_rows, key=lambda item: item["index"], reverse=True)
        for row in ordered_by_index:
            lowered = row["text"].lower()
            if any(marker in lowered for marker in ["поэтому", "главная", "в итоге", "thus", "therefore", "overall", "in conclusion"]):
                closing_sentence = self._compress_sentence(row["text"], max_words=24)
                break
        if closing_sentence is None and len(key_ideas) > 1:
            closing_sentence = key_ideas[1]

        first = lead_sentence.rstrip(".") + "."
        if not closing_sentence:
            return first
        if self._jaccard(set(TOKEN_RE.findall(first.lower())), set(TOKEN_RE.findall(closing_sentence.lower()))) > 0.55:
            return first
        return f"{first} {closing_sentence}"

    def _infer_author_intent(self, scored_rows: List[Dict], concepts: List[str], language: str) -> str:
        combined = " ".join(row["text"] for row in scored_rows[:4]).lower()
        primary = concepts[0] if concepts else ("тема" if language == "ru" else "the topic")
        closing_row = next(
            (
                row
                for row in sorted(scored_rows, key=lambda item: item["index"], reverse=True)
                if any(marker in row["text"].lower() for marker in ["поэтому", "главная", "thus", "therefore", "overall", "in conclusion"])
            ),
            scored_rows[0],
        )
        conclusion = self._compress_sentence(closing_row["text"], max_words=18)

        if language == "ru":
            if any(marker in combined for marker in ["сравни", "в отличие", "разница", "сходств"]):
                return f"Автор стремится сравнить {primary} с другими аспектами текста и подвести читателя к выводу: {conclusion}"
            if any(marker in combined for marker in ["нужно", "следует", "важно", "рекомендуется"]):
                return f"Автор хочет показать, как идеи о {primary} применяются на практике и к какому выводу это ведёт: {conclusion}"
            if any(marker in combined for marker in ["потому", "поэтому", "в результате", "приводит"]):
                return f"Автор стремится объяснить, почему {primary} важно для темы и к какому выводу это приводит: {conclusion}"
            return f"Автор хочет раскрыть центральную тему через {primary} и подвести читателя к выводу: {conclusion}"

        if any(marker in combined for marker in ["compare", "contrast", "difference", "similar"]):
            return f"The author aims to compare {primary} with other parts of the text and lead the reader to this conclusion: {conclusion}"
        if any(marker in combined for marker in ["should", "need to", "must", "recommended"]):
            return f"The author shows how ideas around {primary} can be applied in practice and what conclusion follows: {conclusion}"
        if any(marker in combined for marker in ["because", "therefore", "as a result", "leads to", "causes"]):
            return f"The author explains why {primary} matters to the topic and what conclusion it leads to: {conclusion}"
        return f"The author clarifies the central theme through {primary} and guides the reader to this conclusion: {conclusion}"

    def _build_important_terms(
        self,
        concepts: List[str],
        concept_support: Dict[str, str],
        main_idea: str,
        language: str,
    ) -> List[ImportantTerm]:
        terms: List[ImportantTerm] = []
        for concept in concepts[:5]:
            support_sentence = concept_support.get(concept, main_idea)
            support_sentence = self._compress_sentence(support_sentence, max_words=20)
            if language == "ru":
                if any(marker in support_sentence.lower() for marker in ["потому", "поэтому", "в результате", "приводит"]):
                    role = f"Через это понятие текст объясняет причинно-следственную связь: {support_sentence}"
                elif any(marker in support_sentence.lower() for marker in ["позволяет", "помогает", "обеспечивает", "используется"]):
                    role = f"Это понятие описывает важный механизм или инструмент текста: {support_sentence}"
                else:
                    role = f"Это опорное понятие, через которое раскрывается главный тезис: {support_sentence}"
            else:
                if any(marker in support_sentence.lower() for marker in ["because", "therefore", "as a result", "leads to", "causes"]):
                    role = f"This concept carries a cause-and-effect link in the text: {support_sentence}"
                elif any(marker in support_sentence.lower() for marker in ["helps", "allows", "supports", "enables", "used"]):
                    role = f"This concept describes a key mechanism or tool in the text: {support_sentence}"
                else:
                    role = f"This is a core concept used to explain the main thesis: {support_sentence}"
            terms.append(ImportantTerm(term=concept, role=role))
        return terms

    def _relation_summary(self, left: str, right: str, scored_rows: List[Dict], language: str) -> str:
        left_lower = left.lower()
        right_lower = right.lower()
        supporting_sentence = next(
            (
                row["text"]
                for row in scored_rows
                if left_lower in row["text"].lower() and right_lower in row["text"].lower()
            ),
            None,
        )
        if supporting_sentence:
            short = self._compress_sentence(supporting_sentence, max_words=20)
            if language == "ru":
                return f"Текст связывает «{left}» и «{right}» через общую логику аргумента: {short}"
            return f"The text links “{left}” and “{right}” within the same line of reasoning: {short}"
        if language == "ru":
            return f"Оба понятия работают вместе, потому что через «{left}» автор раскрывает тему, а через «{right}» показывает её развитие или последствия."
        return f"The two concepts work together because “{left}” frames the theme while “{right}” shows its development or consequences."

    def _generate_questions(
        self,
        main_idea: str,
        key_ideas: List[str],
        concepts: List[str],
        important_terms: List[ImportantTerm],
        author_intent: str,
        scored_rows: List[Dict],
        language: str,
        strict: bool,
    ) -> List[QuizQuestion]:
        questions: List[QuizQuestion] = []
        concept_a = concepts[0] if concepts else ("главная тема" if language == "ru" else "the main theme")
        concept_b = concepts[1] if len(concepts) > 1 else concept_a
        concept_c = concepts[2] if len(concepts) > 2 else concept_b
        relation = self._relation_summary(concept_a, concept_b, scored_rows, language)

        if language == "ru":
            q1 = self._make_question(
                qid=1,
                question_type="понимание смысла",
                question="В чём основная идея текста?",
                correct=main_idea,
                distractors=[
                    f"Текст сосредоточен только на частном аспекте «{concept_b}», не выводя общей идеи.",
                    f"Автор в основном перечисляет факты о «{concept_c}» без объяснения связей.",
                    f"Главная цель текста — дать словарь терминов про «{concept_a}».",
                ],
                explanation="Правильный ответ охватывает центральный тезис, а не отдельный пример или термин.",
            )
            q2 = self._make_question(
                qid=2,
                question_type="понимание смысла",
                question="Какова цель автора?",
                correct=author_intent,
                distractors=[
                    f"Показать только исторический фон вокруг «{concept_a}» без вывода для читателя.",
                    f"Ограничиться перечислением отдельных терминов, связанных с «{concept_b}».",
                    f"Свести текст к одному частному примеру про «{concept_c}».",
                ],
                explanation="Цель автора выводится из того, какие идеи и связи он последовательно подчеркивает.",
            )
            role_one = important_terms[0].role if important_terms else f"Это понятие помогает раскрыть основной тезис текста о «{concept_a}»."
            role_two = important_terms[1].role if len(important_terms) > 1 else f"Это понятие связано с развитием главной темы через «{concept_b}»."
            role_three = important_terms[2].role if len(important_terms) > 2 else f"Это понятие используется как второстепенный контекст вокруг «{concept_c}»."
            q3 = self._make_question(
                qid=3,
                question_type="концептуальный вопрос",
                question=f"Почему понятие «{concept_a}» важно для понимания текста?",
                correct=role_one,
                distractors=[role_two, role_three, f"Оно упомянуто изолированно и не помогает раскрыть главный тезис текста."],
                explanation="Вопрос проверяет, понимает ли пользователь роль ключевого понятия в общей аргументации.",
            )
            q4 = self._make_question(
                qid=4,
                question_type="аналитический вопрос",
                question=f"Как в тексте связаны «{concept_a}» и «{concept_b}»?",
                correct=relation,
                distractors=[
                    f"Текст подчёркивает, что «{concept_a}» и «{concept_b}» никак не связаны и обсуждаются отдельно.",
                    f"Автор использует эти понятия только как формальный список терминов.",
                    f"Понятие «{concept_b}» представлено как полная замена «{concept_a}», а не как связанный элемент аргумента.",
                ],
                explanation="Правильный ответ должен описывать смысловую связь, а не случайное соседство слов.",
            )
            analytic_correct = (
                f"Из текста следует, что понимание «{concept_a}» помогает точнее объяснить ключевой вывод автора и связать его с «{concept_b}»."
                if strict
                else f"Текст подводит к выводу, что «{concept_a}» имеет смысл рассматривать вместе с «{concept_b}», а не изолированно."
            )
            q5 = self._make_question(
                qid=5,
                question_type="аналитический вопрос",
                question=f"Какой вывод лучше всего следует из обсуждения «{concept_a}»?",
                correct=analytic_correct,
                distractors=[
                    f"«{concept_a}» не влияет на общий смысл текста и упоминается только для примера.",
                    f"Основной вывод текста состоит в том, что нужно запомнить определение «{concept_a}» без понимания контекста.",
                    f"Текст показывает, что все части темы сводятся только к «{concept_c}».",
                ],
                explanation="Здесь проверяется умение сделать вывод из ключевых идей, а не воспроизвести отдельную фразу.",
            )
            key_support = key_ideas[2] if len(key_ideas) > 2 else key_ideas[-1]
            q6 = self._make_question(
                qid=6,
                question_type="концептуальный вопрос",
                question=f"Какую функцию в аргументации выполняет идея, связанная с «{concept_b}»?",
                correct=f"Она усиливает центральный тезис текста и конкретизирует его через такую мысль: {key_support}",
                distractors=[
                    f"Она нужна только для того, чтобы ввести новый термин без объяснения его значения.",
                    f"Она противоречит основной идее и не поддерживает главный вывод автора.",
                    f"Она служит лишь декоративным примером и не влияет на понимание «{concept_a}».",
                ],
                explanation="Правильный ответ показывает, как частная идея поддерживает общий замысел текста.",
            )
        else:
            q1 = self._make_question(
                qid=1,
                question_type="meaning",
                question="What is the main idea of the text?",
                correct=main_idea,
                distractors=[
                    f"The text focuses only on the narrow topic of “{concept_b}” without drawing a broader conclusion.",
                    f"The author mainly lists facts about “{concept_c}” without showing connections.",
                    f"The main goal is simply to define terms related to “{concept_a}”.",
                ],
                explanation="The correct answer captures the central thesis rather than a minor detail.",
            )
            q2 = self._make_question(
                qid=2,
                question_type="meaning",
                question="What is the author trying to achieve?",
                correct=author_intent,
                distractors=[
                    f"Provide only historical background around “{concept_a}” with no takeaway.",
                    f"List separate terms related to “{concept_b}” without linking them.",
                    f"Reduce the whole text to one narrow example about “{concept_c}”.",
                ],
                explanation="The author’s purpose is inferred from the relationships the text emphasizes.",
            )
            role_one = important_terms[0].role if important_terms else f"This concept helps explain the main thesis around “{concept_a}”."
            role_two = important_terms[1].role if len(important_terms) > 1 else f"This concept supports the development of the main theme through “{concept_b}”."
            role_three = important_terms[2].role if len(important_terms) > 2 else f"This concept appears only as supporting context around “{concept_c}”."
            q3 = self._make_question(
                qid=3,
                question_type="conceptual",
                question=f"Why is “{concept_a}” important in the text?",
                correct=role_one,
                distractors=[role_two, role_three, f"It appears in isolation and does not support the main argument of the text."],
                explanation="This checks whether the learner understands the role of the concept, not just the label.",
            )
            q4 = self._make_question(
                qid=4,
                question_type="analytical",
                question=f"How are “{concept_a}” and “{concept_b}” connected in the text?",
                correct=relation,
                distractors=[
                    f"The text treats “{concept_a}” and “{concept_b}” as unrelated topics.",
                    f"The author uses both only as a list of terms.",
                    f"“{concept_b}” is presented as a full replacement for “{concept_a}”, not as a related idea.",
                ],
                explanation="The correct answer reflects a meaning-level relationship between the ideas.",
            )
            analytic_correct = (
                f"The text suggests that understanding “{concept_a}” makes it easier to explain the author’s main conclusion and its connection to “{concept_b}”."
                if strict
                else f"The text implies that “{concept_a}” should be interpreted together with “{concept_b}”, not in isolation."
            )
            q5 = self._make_question(
                qid=5,
                question_type="analytical",
                question=f"What conclusion best follows from the discussion of “{concept_a}”?",
                correct=analytic_correct,
                distractors=[
                    f"“{concept_a}” has no influence on the text’s overall meaning and is used only as an example.",
                    f"The main takeaway is simply to memorize the definition of “{concept_a}”.",
                    f"The entire topic can be reduced only to “{concept_c}”.",
                ],
                explanation="This question measures inference, not word-level recall.",
            )
            key_support = key_ideas[2] if len(key_ideas) > 2 else key_ideas[-1]
            q6 = self._make_question(
                qid=6,
                question_type="conceptual",
                question=f"What function does the idea linked to “{concept_b}” serve in the argument?",
                correct=f"It strengthens the core thesis and makes it more concrete through this idea: {key_support}",
                distractors=[
                    "It only introduces a new label without clarifying its meaning.",
                    "It contradicts the main thesis instead of supporting it.",
                    f"It is only decorative and does not influence how “{concept_a}” is understood.",
                ],
                explanation="The answer should show how a supporting idea contributes to the overall argument.",
            )

        questions.extend([q1, q2, q3, q4, q5, q6])
        return questions[:6]

    def _make_question(
        self,
        qid: int,
        question_type: str,
        question: str,
        correct: str,
        distractors: List[str],
        explanation: str,
    ) -> QuizQuestion:
        slot = qid % 4
        cleaned_correct = self._ensure_sentence(correct)
        cleaned_distractors = []
        seen = {cleaned_correct.lower()}
        for distractor in distractors:
            cleaned = self._ensure_sentence(distractor)
            normalized = cleaned.lower()
            if normalized not in seen and len(cleaned) > 10:
                cleaned_distractors.append(cleaned)
                seen.add(normalized)
            if len(cleaned_distractors) == 3:
                break
        fallback_option = (
            "This option does not reflect the meaning of the text precisely."
            if re.search(r"[A-Za-z]", question) and not re.search(r"[А-Яа-яЁё]", question)
            else "Этот вариант недостаточно точно отражает смысл текста."
        )
        while len(cleaned_distractors) < 3:
            cleaned_distractors.append(fallback_option)
        options = cleaned_distractors.copy()
        options.insert(slot, cleaned_correct)
        return QuizQuestion(
            id=qid,
            question_type=question_type,
            question=self._ensure_sentence(question),
            options=options,
            correct_index=slot,
            explanation=self._ensure_sentence(explanation),
        )

    def _ensure_sentence(self, text: str) -> str:
        text = re.sub(r"\s+", " ", text).strip()
        if not text:
            return text
        if text[-1] not in ".!?":
            text += "."
        return text

    def _generate_flashcards(
        self,
        main_idea: str,
        key_ideas: List[str],
        concepts: List[str],
        important_terms: List[ImportantTerm],
        author_intent: str,
        scored_rows: List[Dict],
        language: str,
        strict: bool,
    ) -> List[Flashcard]:
        cards: List[Flashcard] = []
        concept_a = concepts[0] if concepts else ("главная тема" if language == "ru" else "the main theme")
        concept_b = concepts[1] if len(concepts) > 1 else concept_a
        concept_c = concepts[2] if len(concepts) > 2 else concept_b
        relation = self._relation_summary(concept_a, concept_b, scored_rows, language)

        if language == "ru":
            prompts = [
                ("В чём заключается главная идея текста?", main_idea),
                (f"Почему понятие «{concept_a}» является ключевым для текста?", important_terms[0].role if important_terms else main_idea),
                (f"Какую роль играет «{concept_b}» в логике автора?", important_terms[1].role if len(important_terms) > 1 else key_ideas[1 if len(key_ideas) > 1 else 0]),
                (f"Как связаны «{concept_a}» и «{concept_b}»?", relation),
                ("Какова цель автора?", author_intent),
                (
                    f"Какой общий вывод объединяет идеи о «{concept_a}» и «{concept_c}»?",
                    key_ideas[0] if strict or len(key_ideas) == 1 else f"Общий вывод текста строится вокруг такой идеи: {key_ideas[0]}",
                ),
            ]
        else:
            prompts = [
                ("What is the main idea of the text?", main_idea),
                (f"Why is “{concept_a}” a key concept in the text?", important_terms[0].role if important_terms else main_idea),
                (f"What role does “{concept_b}” play in the author’s reasoning?", important_terms[1].role if len(important_terms) > 1 else key_ideas[1 if len(key_ideas) > 1 else 0]),
                (f"How are “{concept_a}” and “{concept_b}” connected?", relation),
                ("What is the author’s goal?", author_intent),
                (
                    f"What conclusion links the ideas around “{concept_a}” and “{concept_c}”?",
                    key_ideas[0] if strict or len(key_ideas) == 1 else f"The overall conclusion is built around this idea: {key_ideas[0]}",
                ),
            ]

        for index, (front, back) in enumerate(prompts, start=1):
            cards.append(Flashcard(id=index, front=self._ensure_sentence(front), back=self._ensure_sentence(back)))
        return cards[:8]

    def _build_selection_explanation(self, language: str) -> str:
        if language == "ru":
            return (
                "Элементы выбраны по трём критериям: повторяемость содержательных понятий, смысловая нагрузка ключевых предложений и связи между причиной, процессом и выводом. "
                "Служебные слова, случайные фрагменты и задания формата «вставьте слово» исключаются."
            )
        return (
            "The output is built from three signals: repeated content-bearing concepts, high-value sentences, and links between cause, process, and conclusion. "
            "Function words, random fragments, and fill-in-the-blank style prompts are excluded."
        )

    def _quality_control(
        self,
        questions: List[QuizQuestion],
        flashcards: List[Flashcard],
        key_ideas: List[str],
        concepts: List[str],
        language: str,
    ) -> int:
        score = 10
        banned_ru = ["вставьте", "пропуск", "какое слово", "какой термин используется", "случайное слово"]
        banned_en = ["fill in", "blank", "which word", "random word"]
        banned = banned_ru if language == "ru" else banned_en

        if len(questions) < 5:
            score -= 2
        if len(flashcards) < 5:
            score -= 2
        if len(set(question.question.lower() for question in questions)) != len(questions):
            score -= 2
        if len(set(card.front.lower() for card in flashcards)) != len(flashcards):
            score -= 1

        concept_refs = 0
        tracked_concepts = [concept.lower() for concept in concepts[:4]]
        for question in questions:
            question_blob = " ".join([question.question] + question.options + [question.explanation]).lower()
            if any(bad in question_blob for bad in banned):
                score -= 2
            if any(concept in question_blob for concept in tracked_concepts):
                concept_refs += 1
        if concept_refs < max(3, len(questions) - 2):
            score -= 2

        idea_refs = sum(1 for card in flashcards if any(concept in (card.front + " " + card.back).lower() for concept in tracked_concepts))
        if idea_refs < 3:
            score -= 1
        if len(key_ideas) < 3 or len(concepts) < 3:
            score -= 1

        return max(1, min(score, 10))


engine = SemanticEngine()
