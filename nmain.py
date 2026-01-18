import random


def load_questions_from_txt(filename):
    questions = []
    with open(filename, 'r', encoding='utf-8') as f:
        lines = [line.strip() for line in f if line.strip()]

    i = 0
    while i < len(lines):
        question = lines[i]
        i += 1

        if i + 3 >= len(lines):
            print(f"Предупреждение: не хватает вариантов для вопроса '{question}'")
            break

        options = lines[i:i+4]
        questions.append((question, options[:]))
        i += 4

    return questions


def run_test(questions):
    correct_count = 0
    wrong_questions = []

    random.shuffle(questions)

    for i, (q_text, opts) in enumerate(questions, 1):
        correct_text = opts[0]

        shuffled_opts = opts[:]
        random.shuffle(shuffled_opts)

        correct_letter = chr(65 + shuffled_opts.index(correct_text))

        print(f"Вопрос {i}/{len(questions)}:")
        print(q_text)
        print()

        for j, opt in enumerate(shuffled_opts):
            print(f"{chr(65 + j)}. {opt}")
        print()

        while True:
            ans = input("Твой ответ: ").strip().upper()
            if ans in ["A", "B", "C", "D"]:
                break
            print("Только A, B, C или D!")

        if ans == correct_letter:
            print("Правильно! ✅\n")
            correct_count += 1
        else:
            print(f"Неправильно ❌. Правильный: {correct_letter}\n")
            wrong_questions.append((q_text, opts))

    print("=" * 50)
    print(f"Правильных ответов: {correct_count} из {len(questions)}")
    print(f"Процент: {correct_count / len(questions) * 100:.1f}%")
    print("=" * 50)

    return wrong_questions


def run_quiz():
    filename = "test.txt"

    try:
        all_questions = load_questions_from_txt(filename)
    except FileNotFoundError:
        print(f"Файл {filename} не найден!")
        return
    except Exception as e:
        print(f"Ошибка: {e}")
        return

    if not all_questions:
        print("Вопросы не найдены.")
        return

    total_available = len(all_questions)
    print(f"Всего в файле: {total_available} вопросов.\n")

    while True:
        try:
            num = int(input(f"Сколько вопросов хочешь пройти? (1–{total_available}): "))
            if 1 <= num <= total_available:
                break
            print("Неверный диапазон.")
        except ValueError:
            print("Введи число.")

    random.shuffle(all_questions)
    selected = all_questions[:num]

    print("\nЗапускаем тест\n")
    wrong = run_test(selected)

    while wrong:
        choice = input("Хочешь пройти только ошибки? (y/n): ").strip().lower()
        if choice != "y":
            break

        print("\nПовторяем только ошибки!\n")
        wrong = run_test(wrong)

    print("Тест полностью завершён.")


if __name__ == "__main__":
    run_quiz()
