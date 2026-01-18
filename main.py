import random

def load_questions_from_txt(filename):
    questions = []
    with open(filename, 'r', encoding='utf-8') as f:
        lines = [line.strip() for line in f if line.strip()]  # убираем все пустые строки

    i = 0
    while i < len(lines):
        if i >= len(lines):
            break
        question = lines[i]
        i += 1
        if i + 3 >= len(lines):
            print(f"Предупреждение: не хватает вариантов для вопроса '{question}'")
            break
        options = lines[i:i+4]
        questions.append((question, options[:]))
        i += 4
    return questions

def run_quiz():
    filename = "test.txt"  # ← если файл называется по-другому — измени здесь

    try:
        all_questions = load_questions_from_txt(filename)
    except FileNotFoundError:
        print(f"Файл {filename} не найден!")
        return
    except Exception as e:
        print(f"Ошибка: {e}")
        return

    if not all_questions:
        print("Вопросы не найдены. Проверь файл.")
        return

    total_available = len(all_questions)
    print(f"Всего в файле: {total_available} вопросов.\n")

    # Пользователь выбирает количество
    while True:
        try:
            num = input(f"Сколько вопросов хочешь пройти? (1–{total_available}): ").strip()
            num_questions = int(num)
            if 1 <= num_questions <= total_available:
                break
            else:
                print(f"Введите число от 1 до {total_available}!")
        except ValueError:
            print("Введи нормальное число!")

    print(f"\nЗапускаем тест на {num_questions} вопросов. Порядок случайный!\n")
    print("Отвечай буквой A, B, C или D\n")

    # Перемешиваем и берём нужное количество
    random.shuffle(all_questions)
    selected = all_questions[:num_questions]

    correct_count = 0

    for i, (q_text, opts) in enumerate(selected, 1):
        correct_text = opts[0]  # правильный — первый

        shuffled_opts = opts[:]
        random.shuffle(shuffled_opts)

        correct_letter = chr(65 + shuffled_opts.index(correct_text))

        print(f"Вопрос {i}/{num_questions}:")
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

    print("=" * 50)
    print(f"Тест завершён!")
    print(f"Правильных ответов: {correct_count} из {num_questions}")
    print(f"Процент: {correct_count / num_questions * 100:.1f}%")
    if correct_count == num_questions:
        print("Отличный результат! Всё правильно! 🎉")
    print("=" * 50)

if __name__ == "__main__":
    run_quiz()
