"""
tracker.py
Daily Calorie Tracker - CLI Tool
Author : Neha
Roll No: 2501730466
Course : Programming for Problem Solving Using Python (ETCCPP102)
Faculty: Ms. Neha Kaushik
"""

from datetime import datetime

def welcome():
    print("=======================================")
    print("   Daily Calorie Tracker (CLI Tool)    ")
    print("=======================================")
    print("This tool records meal names and calorie values,")
    print("computes total and average calories, compares")
    print("the total against a daily limit, and can save")
    print("a session summary to a text file.
")

def get_number(prompt):
    while True:
        value = input(prompt).strip()
        try:
            if value == "":
                print("Input cannot be empty. Please enter a number.")
                continue
            if '.' in value:
                num = float(value)
            else:
                num = int(value)
            if num < 0:
                print("Please enter a non-negative number.")
                continue
            return num
        except ValueError:
            print("Invalid input. Enter a number like 350 or 350.5.")

def collect_meals():
    meals = []
    calories = []
    while True:
        n = input("How many meals would you like to enter? ").strip()
        if n.isdigit() and int(n) >= 0:
            n = int(n)
            break
        else:
            print("Please enter a valid non-negative integer.")
    for i in range(1, n+1):
        name = input(f"Enter name for meal #{i} (e.g., Breakfast): ").strip()
        if name == "":
            name = f"Meal_{i}"
        cal = get_number(f"Enter calories for '{name}': ")
        meals.append(name)
        calories.append(float(cal))
    return meals, calories

def compute_stats(calories):
    total = sum(calories)
    average = total / len(calories) if len(calories) > 0 else 0.0
    return total, average

def print_report(meals, calories, total, average, limit):
    print("
======== Daily Calorie Summary ========
")
    print(f"{'Meal Name':<20} {'Calories':>10}")
    print("-" * 36)
    for m, c in zip(meals, calories):
        print(f"{m:<20} {c:10.2f}")
    print("-" * 36)
    print(f"{'Total:':<20} {total:10.2f}")
    print(f"{'Average:':<20} {average:10.2f}")
    print(f"{'Daily Limit:':<20} {limit:10.2f}")
    if total > limit:
        print("
WARNING: You have exceeded your daily calorie limit!")
    else:
        print("
Status: Within your daily calorie limit.")

def save_log(meals, calories, total, average, limit, filename='calorie_log.txt'):
    ts = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    with open(filename, 'a') as f:
        f.write(f"==== Session at {ts} ====
")
        f.write(f"{'Meal Name':<20} {'Calories':>10}
")
        f.write("-" * 40 + "
")
        for m, c in zip(meals, calories):
            f.write(f"{m:<20} {c:10.2f}
")
        f.write("-" * 40 + "
")
        f.write(f"{'Total:':<20} {total:10.2f}
")
        f.write(f"{'Average:':<20} {average:10.2f}
")
        f.write(f"{'Daily Limit:':<20} {limit:10.2f}
")
        if total > limit:
            f.write("Status: EXCEEDED DAILY LIMIT
")
        else:
            f.write("Status: WITHIN DAILY LIMIT
")
        f.write("\n")
    print(f"Session saved to '{filename}'.")

def main():
    welcome()
    meals, calories = collect_meals()
    if len(meals) == 0:
        print("\nNo meals entered. Exiting program.")
        return
    total, avg = compute_stats(calories)
    limit = get_number("Enter your daily calorie limit (e.g., 2000): ")
    print_report(meals, calories, total, avg, limit)
    choice = input("\nDo you want to save this session to a text file? (y/n): ").strip().lower()
    if choice in ('y', 'yes'):
        fname = input("Enter filename (default: calorie_log.txt): ").strip()
        if fname == "":
            fname = "calorie_log.txt"
        save_log(meals, calories, total, avg, limit, fname)
    else:
        print("Session not saved.")

if __name__ == '__main__':
    main()
