import json
import os
import sys
from datetime import datetime

# Настройка кодировки для Windows
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stdin = io.TextIOWrapper(sys.stdin.buffer, encoding='utf-8')

# Файл для сохранения истории
HISTORY_FILE = "calculator_history.json"

# Курсы валют (можно обновлять)
EXCHANGE_RATES = {
    "USD": 1.0,      # Доллар США
    "EUR": 0.92,     # Евро
    "RUB": 92.50,    # Российский рубль
    "GBP": 0.79,     # Британский фунт
    "JPY": 151.20,   # Японская иена
    "CNY": 7.24,     # Китайский юань
    "KZT": 460.50,   # Казахстанский тенге
    "UAH": 41.20,    # Украинская гривна
}

# ============== ФУНКЦИИ КАЛЬКУЛЯТОРА ==============
def calculator_operation():
    """Основная функция калькулятора"""
    print("\n" + "="*50)
    print("         КАЛЬКУЛЯТОР")
    print("="*50)
    print("1. Сложение (+)")
    print("2. Вычитание (-)")
    print("3. Умножение (*)")
    print("4. Деление (/)")
    print("5. Возведение в степень (^)")
    print("6. Остаток от деления (%)")
    print("7. Квадратный корень (√)")
    print("8. Проценты (%)")
    print("0. Назад в главное меню")
    print("="*50)
    
    while True:
        try:
            choice = input("\nВыберите операцию (0-8): ")
            
            if choice == '0':
                return
            
            if choice in ['1', '2', '3', '4', '5', '6']:
                num1 = get_number("Введите первое число: ")
                num2 = get_number("Введите второе число: ")
                
                if choice == '1':
                    result = num1 + num2
                    operator = '+'
                    expression = f"{num1} {operator} {num2} = {result}"
                elif choice == '2':
                    result = num1 - num2
                    operator = '-'
                    expression = f"{num1} {operator} {num2} = {result}"
                elif choice == '3':
                    result = num1 * num2
                    operator = '*'
                    expression = f"{num1} {operator} {num2} = {result}"
                elif choice == '4':
                    if num2 == 0:
                        print("\n[ОШИБКА] Деление на ноль невозможно!")
                        continue
                    result = num1 / num2
                    operator = '/'
                    expression = f"{num1} {operator} {num2} = {result}"
                elif choice == '5':
                    result = num1 ** num2
                    operator = '^'
                    expression = f"{num1} {operator} {num2} = {result}"
                elif choice == '6':
                    if num2 == 0:
                        print("\n[ОШИБКА] Остаток от деления на ноль невозможен!")
                        continue
                    result = num1 % num2
                    operator = '%'
                    expression = f"{num1} {operator} {num2} = {result}"
                
                print(f"\n[РЕЗУЛЬТАТ] {expression}")
                save_to_history(expression)
                
            elif choice == '7':
                num = get_number("Введите число: ")
                if num < 0:
                    print("\n[ОШИБКА] Нельзя извлечь корень из отрицательного числа!")
                    continue
                result = num ** 0.5
                expression = f"√{num} = {result}"
                print(f"\n[РЕЗУЛЬТАТ] {expression}")
                save_to_history(expression)
                
            elif choice == '8':
                num = get_number("Введите число: ")
                percent = get_number("Введите процент: ")
                result = num * (percent / 100)
                expression = f"{percent}% от {num} = {result}"
                print(f"\n[РЕЗУЛЬТАТ] {expression}")
                save_to_history(expression)
                
            else:
                print("\n[ОШИБКА] Неверный выбор!")
                
        except Exception as e:
            print(f"\n[ОШИБКА] {e}")

# ============== ФУНКЦИИ ПЕРЕВОДА ВАЛЮТ ==============
def show_currencies():
    """Показать доступные валюты"""
    print("\nДоступные валюты:")
    print("-" * 40)
    for i, currency in enumerate(EXCHANGE_RATES.keys(), 1):
        print(f"{i}. {currency}")
    print("-" * 40)

def currency_converter():
    """Функция конвертера валют"""
    print("\n" + "="*50)
    print("      КОНВЕРТЕР ВАЛЮТ")
    print("="*50)
    
    show_currencies()
    
    # Выбор исходной валюты
    while True:
        from_currency = input("\nИз какой валюты конвертировать (например USD, EUR): ").upper()
        if from_currency in EXCHANGE_RATES:
            break
        print(f"[ОШИБКА] Валюта {from_currency} не найдена!")
        show_currencies()
    
    # Выбор целевой валюты
    while True:
        to_currency = input(f"В какую валюту конвертировать (из {from_currency}): ").upper()
        if to_currency in EXCHANGE_RATES:
            break
        print(f"[ОШИБКА] Валюта {to_currency} не найдена!")
        show_currencies()
    
    # Ввод суммы
    amount = get_number(f"\nВведите сумму в {from_currency}: ")
    
    # Конвертация
    usd_amount = amount / EXCHANGE_RATES[from_currency]
    result = usd_amount * EXCHANGE_RATES[to_currency]
    
    expression = f"{amount} {from_currency} = {result:.2f} {to_currency}"
    print(f"\n[РЕЗУЛЬТАТ] {expression}")
    
    # Добавляем в историю с меткой валюты
    save_to_history(f"[ВАЛЮТА] {expression}")
    
    # Показываем курс
    print(f"\n[КУРС] 1 {from_currency} = {EXCHANGE_RATES[to_currency]/EXCHANGE_RATES[from_currency]:.4f} {to_currency}")

def update_exchange_rate():
    """Обновить курс валюты"""
    print("\n" + "="*50)
    print("      ОБНОВЛЕНИЕ КУРСОВ")
    print("="*50)
    
    show_currencies()
    
    currency = input("\nВведите код валюты для обновления (например USD): ").upper()
    
    if currency not in EXCHANGE_RATES:
        print(f"[ОШИБКА] Валюта {currency} не найдена!")
        return
    
    try:
        new_rate = float(input(f"Введите новый курс для {currency} (относительно USD): "))
        old_rate = EXCHANGE_RATES[currency]
        EXCHANGE_RATES[currency] = new_rate
        print(f"\n[УСПЕХ] Курс {currency} обновлен: {old_rate} -> {new_rate}")
        save_to_history(f"[КУРС] {currency}: {old_rate} -> {new_rate}")
    except ValueError:
        print("[ОШИБКА] Введите корректное число!")

# ============== ФУНКЦИИ ИСТОРИИ ==============
def save_to_history(expression):
    """Сохранить операцию в историю"""
    history_entry = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "operation": expression
    }
    
    history = load_history()
    history.append(history_entry)
    
    try:
        with open(HISTORY_FILE, 'w', encoding='utf-8') as f:
            json.dump(history, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"[ПРЕДУПРЕЖДЕНИЕ] Ошибка сохранения истории: {e}")

def load_history():
    """Загрузить историю из файла"""
    if not os.path.exists(HISTORY_FILE):
        return []
    
    try:
        with open(HISTORY_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return []

def show_history():
    """Показать историю операций"""
    history = load_history()
    
    if not history:
        print("\n[ИСТОРИЯ] История пуста.")
        return
    
    print("\n" + "="*50)
    print("          ИСТОРИЯ ОПЕРАЦИЙ")
    print("="*50)
    
    for i, entry in enumerate(reversed(history), 1):
        print(f"{i}. [{entry['timestamp']}] {entry['operation']}")
    
    print("="*50)
    print(f"Всего операций: {len(history)}")

def clear_history():
    """Очистить историю"""
    confirm = input("\n[ПОДТВЕРЖДЕНИЕ] Вы уверены, что хотите очистить историю? (yes/no): ")
    
    if confirm.lower() in ['yes', 'y', 'да', 'д']:
        try:
            if os.path.exists(HISTORY_FILE):
                os.remove(HISTORY_FILE)
            print("\n[УСПЕХ] История успешно очищена!")
        except Exception as e:
            print(f"\n[ОШИБКА] Ошибка при очистке истории: {e}")
    else:
        print("\n[ОТМЕНА] Очистка отменена.")

def export_history():
    """Экспортировать историю в текстовый файл"""
    history = load_history()
    
    if not history:
        print("\n[ИСТОРИЯ] Нет истории для экспорта.")
        return
    
    filename = f"history_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("ИСТОРИЯ КАЛЬКУЛЯТОРА\n")
            f.write("="*50 + "\n")
            for entry in history:
                f.write(f"[{entry['timestamp']}] {entry['operation']}\n")
            f.write("="*50 + "\n")
            f.write(f"Всего операций: {len(history)}")
        
        print(f"\n[УСПЕХ] История экспортирована в файл: {filename}")
    except Exception as e:
        print(f"\n[ОШИБКА] Ошибка при экспорте: {e}")

# ============== ВСПОМОГАТЕЛЬНЫЕ ФУНКЦИИ ==============
def get_number(prompt):
    """Безопасный ввод числа"""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("[ОШИБКА] Введите число!")

def show_main_menu():
    """Показать главное меню"""
    print("\n" + "="*50)
    print("      ГЛАВНОЕ МЕНЮ")
    print("="*50)
    print("1. [КАЛЬКУЛЯТОР]")
    print("2. [КОНВЕРТЕР ВАЛЮТ]")
    print("3. [ИСТОРИЯ ОПЕРАЦИЙ]")
    print("4. [ОЧИСТИТЬ ИСТОРИЮ]")
    print("5. [ЭКСПОРТ ИСТОРИИ]")
    print("6. [ОБНОВИТЬ КУРСЫ]")
    print("0. [ВЫХОД]")
    print("="*0)

# ============== ОСНОВНАЯ ФУНКЦИЯ ==============
def main():
    """Главная функция программы"""
    print("\n" + "="*50)
    print("     КОНСОЛЬНЫЙ КАЛЬКУЛЯТОР v2.0")
    print("     Работает в командной строке")
    print("="*50)
    
    while True:
        show_main_menu()
        
        choice = input("\nВыберите действие (0-6): ")
        
        if choice == '0':
            print("\n[ВЫХОД] До свидания!")
            break
        
        elif choice == '1':
            calculator_operation()
        
        elif choice == '2':
            currency_converter()
        
        elif choice == '3':
            show_history()
        
        elif choice == '4':
            clear_history()
        
        elif choice == '5':
            export_history()
        
        elif choice == '6':
            update_exchange_rate()
        
        else:
            print("\n[ОШИБКА] Неверный выбор!")
        
        if choice != '0':
            input("\nНажмите Enter для продолжения...")

# ============== ЗАПУСК ПРОГРАММЫ ==============
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n[ВЫХОД] Программа прервана пользователем")
        sys.exit(0)