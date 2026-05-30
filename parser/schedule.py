# parser/schedule.py
import requests
from bs4 import BeautifulSoup
import re

def get_schedule(group_url: str) -> str:
    headers = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)"}
    try:
        response = requests.get(group_url, headers=headers, timeout=10)
        response.raise_for_status()
    except requests.RequestException as e:
        return f"❌ Ошибка загрузки сайта: {e}"

    soup = BeautifulSoup(response.text, "html.parser")
    # 1. Берём ВЕСЬ текст со страницы, заменяем теги на пробелы
    raw_text = soup.get_text(separator=" ", strip=True)
    raw_text = re.sub(r'\s+', ' ', raw_text)  # склеиваем переносы в 1 пробел

    # 2. Вырезаем шапку и футер по точным фразам
    for phrase in [
        "Расписание занятий", "по группе", "по преподавателю", "Институт энергетики",
        "Группа №", "Расписание с", "Сетка", "iCal", "Печать", "Предыдущая неделя",
        "Следующая неделя", "Расписание учебных занятий", "Вопросы по расписанию",
        "О любых ошибках", "ruz@spbstu.ru", "Служба поддержки пользователей",
        "support@spbstu.ru", "© СПбПУ", "Личный кабинет", "Политика конфиденциальности",
        "Мы используем cookies", "Принять"
    ]:
        raw_text = raw_text.replace(phrase, "")

    # 3. Ищем маркеры дней: "25 мая, пн" или "31 мая, пт"
    day_pattern = re.compile(r'(\d{1,2}\s+\w+,\s*\w{2,3})')
    matches = list(day_pattern.finditer(raw_text))

    if not matches:
        # Если паттерн не сработал, отдаём очищенный текст (для отладки)
        clean = re.sub(r'\[.*?\]|\(.*?\)', '', raw_text).strip()
        return f"⚠️ Дни недели не распознаны. Вот что нашлось:\n\n{clean[:4000]}"

    result = []
    for i in range(len(matches)):
        day_name = matches[i].group(1).strip()
        start = matches[i].start()
        end = matches[i+1].start() if i+1 < len(matches) else len(raw_text)
        
        # Текст текущего дня
        day_chunk = raw_text[start + len(day_name): end]

        # Чистим от ссылок, кнопок и лишних слов
        day_chunk = re.sub(r'\[.*?\]|\(.*?\)|показать группы|Группы:|Поток|Зачет\s*с?\s*оценкой?|https?://\S+', '', day_chunk)
        day_chunk = re.sub(r'\s+', ' ', day_chunk).strip()

        result.append(f"📅 *{day_name}*")

        # 4. Ищем время занятий внутри дня
        time_pattern = re.compile(r'(\d{2}:\d{2}(?:\s*[-–]\s*\d{2}:\d{2})?)')
        times = list(time_pattern.finditer(day_chunk))

        if times:
            for j in range(len(times)):
                t_str = times[j].group(1).replace(" ", "")
                t_start = times[j].start()
                t_end = times[j+1].start() if j+1 < len(times) else len(day_chunk)
                
                lesson = day_chunk[t_start + len(times[j].group(1)): t_end].strip()
                if lesson:
                    if len(lesson) > 180: lesson = lesson[:177] + "..."
                    result.append(f"⏰ {t_str} | {lesson}")
        else:
            result.append(f"   {day_chunk}")
        result.append("")

    final_text = "\n".join(result).strip()
    return final_text[:4000] + ("\n... (продолжение обрезано)" if len(final_text) > 4000 else "")

if __name__ == "__main__":
    # Тест
    print(get_schedule("https://ruz.spbstu.ru/faculty/93/groups/41718"))