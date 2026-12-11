from datetime import datetime
from storage import ExpenseStorage

MAIN_KEYBOARD = {
    "keyboard": [
        [{"text": "Додати витрату"}, {"text": "Останні записи"}],
        [{"text": "Формат вводу"}],
    ],
    "resize_keyboard": True,
}


def parse_expense(raw_text: str) -> dict:
    parts = raw_text.strip().split()
    if len(parts) != 3:
        raise ValueError("Очікую 3 частини: <сума> <дата> <категорія>, наприклад: 100 23.06.2026 eat")

    try:
        amount = float(parts[0].replace(",", "."))
    except ValueError as exc:
        raise ValueError("Сума має бути числом, наприклад: 100 або 45.5") from exc

    date_str = parts[1]
    try:
        datetime.strptime(date_str, "%d.%m.%Y")
    except ValueError as exc:
        raise ValueError("Дата має бути у форматі ДД.ММ.РРРР, наприклад: 23.06.2026") from exc

    category = parts[2].strip()
    if not category:
        raise ValueError("Категорія не може бути порожньою")

    return {
        "amount": amount,
        "date": date_str,
        "category": category,
        "raw_text": raw_text,
    }


def handle_message(chat_id: int, text: str, storage: ExpenseStorage) -> tuple[str, dict | None]:
    clean_text = text.strip()

    if clean_text in ("/start", "Формат вводу"):
        return (
            "Формат запису витрати:\n"
            "`100 23.06.2026 eat`\n\n"
            "Або просто надішли рядок з витратою — я збережу його в базу.",
            MAIN_KEYBOARD,
        )

    if clean_text == "Додати витрату":
        return (
            "Введи витрату в одному повідомленні:\n"
            "100 23.06.2026 eat",
            MAIN_KEYBOARD,
        )

    if clean_text == "Останні записи":
        rows = storage.get_recent(chat_id=chat_id, limit=5)
        if not rows:
            return "База поки порожня.", MAIN_KEYBOARD
        lines = ["Останні записи:"]
        for row in rows:
            lines.append(f"#{row['id']} | {row['amount']} | {row['date']} | {row['category']}")
        return "\n".join(lines), MAIN_KEYBOARD

    try:
        parsed = parse_expense(clean_text)
    except ValueError as exc:
        return f"Помилка: {exc}", MAIN_KEYBOARD

    record_id = storage.add_expense(
        chat_id=chat_id,
        amount=parsed["amount"],
        date=parsed["date"],
        category=parsed["category"],
        raw_text=parsed["raw_text"],
    )
    return (
        f"Збережено (#{record_id}): {parsed['amount']} — {parsed['category']} ({parsed['date']})",
        MAIN_KEYBOARD,
    )