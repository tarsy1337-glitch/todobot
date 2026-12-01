
def help_text():
    return """
Доступные команды
/help - справка по командам
/add <текст> - добавть в список
/done - отметить готовым
/list - показать все
"""

def success_add():
    return "Успешно добавлено в список"

def list_txt(items):
    return f"Список:\n" + "\n".join(
            f"[{item['id']}] {item['text']} {'✅' if item['is_done'] else '❌'}"
            for item in items
        )

def success_done():
    return "Успешно отмечено готовым!"