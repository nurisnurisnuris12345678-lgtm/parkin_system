import random
from datetime import datetime
from storage import load_data, save_data
from pricing import calculate_cost


def issue_ticket(car_number):
    '''Создает новый талон для машины'''
    data = load_data()
    ticket_id = str(random.randint(100000, 999999))
    entry_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    data[ticket_id] = {
        'car_number': car_number,
        'entry_time': entry_time,
    }

    save_data(data)
    return ticket_id, entry_time


def return_ticket(ticket_id):
    '''Обрабатывает возврат талона и считает оплату'''
    data = load_data()

    if ticket_id not in data:
        return None, "Талон не найден"

    ticket = data[ticket_id]
    exit_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    cost, hours = calculate_cost(ticket['entry_time'], exit_time)

    del data[ticket_id]
    save_data(data)

    return {
        'car_number': ticket['car_number'],
        # 'entry_time': ticket['exit_time'],
        'hours': hours,
        'cost': cost,
    }, None