import random

def load_cards(filename):
    cards = []
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            if "|" in line:
                q, a = line.strip().split("|", 1)
                cards.append((q.strip(), a.strip()))
    return cards

def is_correct(user_ans, correct_ans):
    # Clean spaces, hyphens, and capitalization
    u = user_ans.lower().replace("-", " ").strip()
    if not u:
        return False

    # Support multiple valid answers separated by '/'
    valid_options = [opt.lower().replace("-", " ").strip() for opt in correct_ans.split("/")]

    for c in valid_options:
        if u == c or (c in u) or (u in c and len(u) >= 4):
            return True
    return False

def run_quiz(cards, limit=15):
    random.shuffle(cards)
    quiz_deck = cards[:limit]
    score = 0

    print(f"\n--- Class 9 Science Revision Quiz ({len(quiz_deck)} Questions) ---")

    for i, (q, a) in enumerate(quiz_deck, start=1):
        user_ans = input(f"\nQ{i}: {q}\nYour Answer: ").strip()
        if is_correct(user_ans, a):
            print("Correct!")
            score += 1
        else:
            print(f"Incorrect. Correct answer: {a}")

    print(f"\nFinal Score: {score}/{len(quiz_deck)}")

if __name__ == "__main__":
    deck = load_cards("cards.txt")
    run_quiz(deck)
