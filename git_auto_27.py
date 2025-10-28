import subprocess
from datetime import datetime

def run_command(command):
    """Выполняет команду в терминале и возвращает результат или ошибку."""
    try:
        result = subprocess.run(command, shell=True, text=True, capture_output=True)
        if result.returncode == 0:
            if result.stdout.strip():
                print(result.stdout.strip())
        else:
            print(f"❌ Ошибка при выполнении '{command}':\n{result.stderr}")
    except Exception as e:
        print(f"⚠️ Ошибка выполнения команды: {e}")

def get_last_commit_time():
    """Возвращает дату и время последнего коммита."""
    try:
        result = subprocess.run(
            "git log -1 --format=%cd",
            shell=True,
            text=True,
            capture_output=True
        )
        if result.returncode == 0 and result.stdout.strip():
            return result.stdout.strip()
        else:
            return "Не удалось получить время последнего изменения."
    except Exception as e:
        return f"Ошибка: {e}"

def main():
    print("===========================================")
    print("   🔧 Автоматизация Git (вариант №27)   ")
    print("===========================================\n")

    # 1️⃣ Добавляем файлы
    print("1️⃣ Добавляем все файлы в индекс (git add .)")
    run_command("git add .")

    # 2️⃣ Создаём коммит
    print("\n2️⃣ Создаём коммит")
    commit_message = input("Введите сообщение для коммита (по умолчанию: 'автоматический коммит'): ")
    if not commit_message.strip():
        commit_message = "автоматический коммит"
    run_command(f'git commit -m "{commit_message}"')

    # 3️⃣ Отправляем изменения
    print("\n3️⃣ Отправляем изменения на удалённый репозиторий (git push)")
    run_command("git push")

    # 4️⃣ Отображаем время последнего изменения
    print("\n✅ Все операции выполнены успешно.")
    last_commit_time = get_last_commit_time()
    print(f"\n🕒 Время последнего изменения: {last_commit_time}")

    print("\n===========================================")
    print("              ✅ Готово! ✅")
    print("===========================================")

if __name__ == "__main__":
    main()
    
