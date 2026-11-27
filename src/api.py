from abc import ABC, abstractmethod

import requests


class BaseAPI(ABC):
    @abstractmethod
    def get_country_coordinates(
        self, country: str
    ) -> tuple[float, float, float, float]:
        pass


class AeroplanesAPI(BaseAPI):
    def get_country_coordinates(
        self, country: str
    ) -> tuple[float, float, float, float]:
        url = "https://nominatim.openstreetmap.org/search"
        params: dict[str, str | int] = {
            "country": country,
            "format": "jsonv2",
            "limit": 1,
        }
        headers = {"User-Agent": "CourseWorkSingularity"}

        response = requests.get(url, params=params, headers=headers, timeout=10)

        response.raise_for_status()

        data = response.json()

        if not data:
            raise ValueError(f"Страна '{country}' не найдена.")

        bbox = data[0]["boundingbox"]
        return (float(bbox[0]), float(bbox[1]), float(bbox[2]), float(bbox[3]))

    def get_aeroplanes(self, country: str) -> list[list]:
        bbox = self.get_country_coordinates(country)

        url = "https://opensky-network.org/api/states/all"
        params = {
            "lamin": bbox[0],
            "lamax": bbox[1],
            "lomin": bbox[2],
            "lomax": bbox[3],
        }

        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()

        data = response.json()
        return data.get("states") or []
