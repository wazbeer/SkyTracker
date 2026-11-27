from src.aeroplanes import Aeroplane
from src.api import AeroplanesAPI
from src.services import (filter_aeroplanes, get_aeroplanes_by_altitude,
                          get_top_aeroplanes, print_aeroplanes,
                          sort_aeroplanes)
from src.storage import JSONSaver


def user_interaction() -> None:
    api = AeroplanesAPI()
    storage = JSONSaver()

    country = input("Введите страну по английски с заглавной буквы: ")

    raw_data = api.get_aeroplanes(country)
    aeroplanes = Aeroplane.cast_to_object_list(raw_data)

    for plane in aeroplanes:
        storage.add_aeroplane(plane)

    top_n = int(input("Введите число самолётов для вывода "))
    aeroplanes_by_reg = input(
        "Введите страны для фильтрации по английски с заглавной буквы через пробел "
    ).split()
    altitude_range = str(input("Введите диапазон высот через '-' "))
    aeroplanes = filter_aeroplanes(aeroplanes, aeroplanes_by_reg)
    aeroplanes = get_aeroplanes_by_altitude(aeroplanes, altitude_range)
    aeroplanes = sort_aeroplanes(aeroplanes)
    aeroplanes = get_top_aeroplanes(aeroplanes, top_n)
    print_aeroplanes(aeroplanes)


if __name__ == "__main__":
    user_interaction()
