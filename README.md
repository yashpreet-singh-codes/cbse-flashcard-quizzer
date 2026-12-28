# cbse-flashcard-quizzer
Active recall flashcard quiz engine with questions from Class 9 Science and SST
# CBSE Class 9 Flashcard & Active-Recall Revision Engine

A Python command-line study tool built to automate active-recall revision across **390 flashcards** covering **CBSE Class 9 Science** (180 questions) and **Social Science (SST Parts 1 & 2)** (210 questions).

## Features
- **Multi-Subject & Multi-Part Study Decks:** Organizes 390 Q&A pairs across `science.txt` (Chapters 2–13) and `sst.txt` (Part 1 Chapters 2–9 & Part 2 Chapters 1–6).
- **Topic & Chapter Filtering:** Dynamically parses document headers so users can filter quizzes by part (e.g., `Part 1`), chapter (e.g., `Chapter 6`), keyword, or run a randomized 15-question mixed mock test.
- **Smart Answer Validator:** Normalizes casing, punctuation, and hyphens, supports multiple valid answers separated by `/`, and recognizes core keywords inside longer student responses (e.g., accepting `"Greenhouse gases"` when the stored keyword is `"Greenhouse"`).
- **Missed-Card Review Loop:** Tracks incorrect answers during the initial round and runs a targeted follow-up review session on weak concepts.
- **Interactive Card Builder:** Appends new flashcards with proper Part/Chapter headers directly from the terminal without manual file editing.

## Repository Structure
- `quizzer.py` — Main Python quiz engine, parser, validator, and interactive CLI menu.
- `science.txt` — 180 flashcards across 12 chapters of Class 9 Science.
- `sst.txt` — 210 flashcards across 14 chapters of Class 9 Social Science (Parts 1 & 2).

## How to Run
1. Ensure Python 3 is installed and `quizzer.py`, `science.txt`, and `sst.txt` are in the same directory.
2. Run the program in your terminal:
   ```bash
   python quizzer.py
   ```
3. Choose **Science** or **Social Science (SST)**, then pick **Start Quiz** (with an optional chapter/part filter) or **Add New Flashcard**.

## What I Learned
- Building stateful file parsers in Python to track nested section headers (`Part` and `Chapter`) while loading structured `Question | Answer` pairs.
- Solving strict string-matching edge cases by designing a flexible keyword and synonym validation function.
- Using list tracking (`missed`) to implement a spaced-repetition review loop.
