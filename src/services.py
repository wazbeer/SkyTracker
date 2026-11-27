from src.aeroplanes import Aeroplane


def filter_aeroplanes(
    aeroplanes: list[Aeroplane], countries: list[str]
) -> list[Aeroplane]:
    filtered_aeroplanes = []
    normalized_countries = [c.lower() for c in countries]
    if not countries:
        return aeroplanes
    else:
        for aeroplane in aeroplanes:
            if aeroplane.origin_country.lower() in normalized_countries:
                filtered_aeroplanes.append(aeroplane)
        return filtered_aeroplanes


def get_aeroplanes_by_altitude(
    aeroplanes: list[Aeroplane], altitude_range: str
) -> list[Aeroplane]:
    try:
        filtered_aeroplanes = []
        range_parts = altitude_range.split("-")
        min_altitude = float(range_parts[0])
        max_altitude = float(range_parts[1])
        for aeroplane in aeroplanes:
            if min_altitude <= aeroplane.geo_altitude <= max_altitude:
                filtered_aeroplanes.append(aeroplane)
        return filtered_aeroplanes
    except (ValueError, IndexError):
        return aeroplanes


def sort_aeroplanes(aeroplanes: list[Aeroplane]) -> list[Aeroplane]:
    return sorted(aeroplanes, reverse=True)


def get_top_aeroplanes(aeroplanes: list[Aeroplane], top_n: int) -> list[Aeroplane]:
    if top_n <= 0:
        return []
    else:
        return aeroplanes[:top_n]


def print_aeroplanes(aeroplanes: list[Aeroplane]) -> None:
    if not aeroplanes:
        print("Список пуст")
    else:
        for num, aeroplane in enumerate(aeroplanes, 1):
            print(
                f"{num}. Позывной - {aeroplane.callsign}. Страна регистрации - {aeroplane.origin_country}. "
                f"Скорость - {aeroplane.velocity}м/с. Высота полёта - {aeroplane.geo_altitude}"
            )
