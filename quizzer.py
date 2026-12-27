import random

def load_cards(filename):
    cards = []
    current_part = ""
    current_chapter = "General"
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            clean_line = line.strip()
            if not clean_line:
                continue
            if "|" in clean_line:
                q, a = clean_line.lstrip("• ").split("|", 1)
                topic = f"{current_part} - {current_chapter}" if current_part else current_chapter
                cards.append((topic, q.strip(), a.strip()))
            elif clean_line.lower().startswith("part "):
                current_part = clean_line
            else:
                current_chapter = clean_line
    return cards

def is_correct(user_ans, correct_ans):
    u = user_ans.lower().replace("-", " ").strip()
    if not u:
        return False
    valid_options = [opt.lower().replace("-", " ").strip() for opt in correct_ans.split("/")]
    for c in valid_options:
        if u == c or (c in u) or (u in c and len(u) >= 4):
            return True
    return False

def run_quiz(cards, limit=15):
    if not cards:
        print("No matching questions found! Check your filter name.")
        return

    random.shuffle(cards)
    quiz_deck = cards[:limit]
    score = 0
    missed = []

    print(f"\n--- Revision Quiz ({len(quiz_deck)} Questions) ---")

    for i, (topic, q, a) in enumerate(quiz_deck, start=1):
        user_ans = input(f"\nQ{i} [{topic}]:\n{q}\nYour Answer: ").strip()
        if is_correct(user_ans, a):
            print("Correct!")
            score += 1
        else:
            print(f"Incorrect. Correct answer: {a}")
            missed.append((topic, q, a))

    print(f"\nFirst Round Score: {score}/{len(quiz_deck)}")

    if missed:
        retry = input(f"\nYou missed {len(missed)} card(s). Review them now? (y/n): ").strip().lower()
        if retry == "y":
            print("\n--- Missed Cards Review Round ---")
            recovered = 0
            for i, (topic, q, a) in enumerate(missed, start=1):
                user_ans = input(f"\nReview Q{i} [{topic}]:\n{q}\nYour Answer: ").strip()
                if is_correct(user_ans, a):
                    print("Got it right this time!")
                    recovered += 1
                else:
                    print(f"Still incorrect. Correct answer: {a}")
            print(f"\nReview Complete! You recovered {recovered}/{len(missed)} missed cards.")

def add_card(filename):
    if filename == "sst.txt":
        part = input("Enter Part (e.g., Part 1 or Part 2): ").strip()
        chapter = input("Enter Chapter (e.g., Chapter 2: Shaping of the Earth's Surface): ").strip()
        header = f"\n\n{part}\n\n{chapter}"
    else:
        chapter = input("Enter Chapter (e.g., Chapter 4: Describing Motion Around Us): ").strip()
        header = f"\n\n{chapter}"

    q = input("Enter the new question: ").strip()
    a = input("Enter the correct answer: ").strip()

    with open(filename, "a", encoding="utf-8") as file:
        file.write(f"{header}\n{q} | {a}")
    print(f"\nFlashcard saved successfully to {filename}!")

if __name__ == "__main__":
    print("--- CBSE Class 9 Revision Engine ---")
    subj = input("Choose Subject:\n1. Science\n2. Social Science (SST)\nEnter 1 or 2: ").strip()
    filename = "science.txt" if subj == "1" else "sst.txt"

    action = input("\n1. Start Quiz\n2. Add New Flashcard\nEnter 1 or 2: ").strip()
    if action == "1":
        deck = load_cards(filename)
        filter_text = input("Type a filter (e.g., 'Chapter 6', 'Part 1', or press Enter for ALL): ").strip().lower()
        if filter_text:
            deck = [card for card in deck if filter_text in card[0].lower()]
        run_quiz(deck)
    elif action == "2":
        add_card(filename)
    else:
        print("Invalid choice. Please run again and enter 1 or 2.")
