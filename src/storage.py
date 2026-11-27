import json
import os
from abc import ABC, abstractmethod

from src.aeroplanes import Aeroplane


class BaseStorage(ABC):

    @abstractmethod
    def add_aeroplane(self, aeroplane: Aeroplane) -> None:
        pass

    @abstractmethod
    def get_aeroplane(self, criteria: dict) -> list[dict]:
        pass

    @abstractmethod
    def delete_aeroplane(self, aeroplane: Aeroplane) -> None:
        pass


class JSONSaver(BaseStorage):
    def __init__(self, file_path: str = "data/aeroplanes.json") -> None:
        self.file_path = file_path
        dirname = os.path.dirname(self.file_path)
        if dirname:
            os.makedirs(dirname, exist_ok=True)

    def _read_file(self) -> list[dict]:
        try:
            with open(self.file_path, "r", encoding="utf-8") as json_file:
                return json.load(json_file)

        except FileNotFoundError:
            with open(self.file_path, "w", encoding="utf-8") as outfile:
                json.dump([], outfile)
                return []

    def _write_file(self, data: list[dict]) -> None:
        with open(self.file_path, "w", encoding="utf-8") as outfile:
            json.dump(data, outfile, indent=4, ensure_ascii=False)

    def add_aeroplane(self, aeroplane: Aeroplane) -> None:
        data = self._read_file()
        aeroplane_1 = aeroplane.to_dict()
        exists = any(item["bit_address"] == aeroplane_1["bit_address"] for item in data)
        if not exists:
            data.append(aeroplane_1)
            self._write_file(data)

    def get_aeroplane(self, criteria: dict) -> list[dict]:
        data = self._read_file()
        new_data = []
        if criteria == {}:
            return data
        else:
            for item in data:
                match = all(item.get(k) == v for k, v in criteria.items())
                if match:
                    new_data.append(item)
            return new_data

    def delete_aeroplane(self, aeroplane: Aeroplane) -> None:
        data = self._read_file()
        target_address = aeroplane.bit_address
        updated_data = [item for item in data if item["bit_address"] != target_address]
        self._write_file(updated_data)
