import json

scores = []
target_score = None


def load_scores(path="sat_scores.json"):
    global scores, target_score
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        if isinstance(data.get("scores"), list):
            scores[:] = data["scores"]
        if "target_score" in data:
            target_score = data["target_score"]
        print(f"Loaded data from {path}")
    except FileNotFoundError:
        print(f"No save file found at {path}. Starting fresh.")
    except Exception as e:
        print("Failed to load:", e)


# Attempt to load saved data at startup
load_scores()

while True:
    print("\n===== SAT TRACKER =====")
    print("1. Add your score")
    print("2. View scores")
    print("3. Show best score")
    print("4. Show average score")
    print("5. Set target score")
    print("6. Progress to target score")
    print("7. Exit")
    print("8. Save progress")
    print("9. Load from file")

    choice = input("Choose an option: ")

    if choice == "1":
        try:
            score = int(input("Enter SAT score: "))
            scores.append(score)
        except ValueError:
            print("Invalid score. Please enter a whole number.")

    elif choice == "2":
        if scores:
            print("Scores:", scores)
        else:
            print("No scores available.")

    elif choice == "3":
        if scores:
            print("Best score:", max(scores))
        else:
            print("No scores available.")

    elif choice == "4":
        if scores:
            average = sum(scores) / len(scores)
            print(f"Average score: {average:.2f}")
        else:
            print("No scores available.")

    elif choice == "5":
        try:
            target_score = int(input("Enter your target score: "))
            if target_score > 0:
                print("Target score updated to", target_score)
            else:
                print("Target score must be greater than 0.")
                target_score = None
        except ValueError:
            print("Invalid target score. Please enter a whole number.")
            target_score = None

    elif choice == "6":
        if target_score is None:
            print("Target score not set.")
        elif not scores:
            print("No scores available.")
        else:
            progress = (max(scores) / target_score) * 100
            print(f"Progress to target score: {progress:.2f}%")

    elif choice == "8":
        if not scores and target_score is None:
            print("Nothing to save.")
        else:
            try:
                data = {"scores": scores, "target_score": target_score}
                with open("sat_scores.json", "w", encoding="utf-8") as f:
                    json.dump(data, f, indent=2)
                print("Saved to sat_scores.json")
            except Exception as e:
                print("Failed to save:", e)

    elif choice == "9":
        load_scores()

    elif choice == "7":
        print("Goodbye!")
        break

    else:
        print("Invalid option. Please try again.")
