from ticket_manager import issue_ticket, return_ticket

def main_menu():
    while True:
        print("\n=== 🅿️  Система парковки ===")
        print("1. 🚗 Получить талон")
        print("2. 🧾 Сдать талон и оплатить")
        print("3. ❌ Выйти")
        choice = input("Выберите действие (1-3): ")

        if choice == "1":
            handle_issue_ticket()
        elif choice == "2":
            handle_return_ticket()
        elif choice == "3":
            print("До свидания!")
            break
        else:
            print("❗️ Неверный выбор. Попробуйте снова.")

def handle_issue_ticket():
    car_number = input("Введите номер машины: ").strip().upper()
    if not car_number:
        print("❌ Номер машины не может быть пустым.")
        return

    ticket_id, entry_time = issue_ticket(car_number)
    print("\n✅ Талон успешно выдан!")
    print(f"Номер талона: {ticket_id}")
    print(f"Время въезда: {entry_time}")

def handle_return_ticket():
    ticket_id = input("Введите номер талона: ").strip()
    if not ticket_id:
        print("❌ Номер талона не может быть пустым.")
        return

    result, error = return_ticket(ticket_id)
    if error:
        print(error)
    else:
        print("\n✅ Оплата завершена!")
        print(f"Машина: {result['car_number']}")
        print(f"Время на парковке: {result['hours']} ч.")
        print(f"К оплате: {result['cost']} сом")

if __name__ == "__main__":
    main_menu()