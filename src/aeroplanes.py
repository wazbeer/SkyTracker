class Aeroplane:
    def __init__(
        self,
        bit_address: str,
        callsign: str,
        origin_country: str,
        on_ground: bool,
        geo_altitude: float,
        velocity: float,
    ):
        if isinstance(bit_address, str):
            self.__bit_address = bit_address.strip()
        else:
            self.__bit_address = "Unknown"

        if isinstance(callsign, str):
            self.__callsign = callsign.strip()
        else:
            self.__callsign = "Unknown"

        if isinstance(origin_country, str):
            self.__origin_country = origin_country.strip()
        else:
            self.__origin_country = "Unknown"

        if isinstance(on_ground, bool):
            self.__on_ground = on_ground
        else:
            self.__on_ground = False

        if isinstance(geo_altitude, (int, float)):
            self.__geo_altitude = geo_altitude
        else:
            self.__geo_altitude = 0.0

        if isinstance(velocity, (int, float)):
            self.__velocity = velocity
        else:
            self.__velocity = 0.0

    @property
    def bit_address(self) -> str:
        return self.__bit_address

    @property
    def callsign(self) -> str:
        return self.__callsign

    @property
    def origin_country(self) -> str:
        return self.__origin_country

    @property
    def on_ground(self) -> bool:
        return self.__on_ground

    @property
    def geo_altitude(self) -> float:
        return self.__geo_altitude

    @property
    def velocity(self) -> float:
        return self.__velocity

    def __gt__(self, other: object) -> bool:
        if not isinstance(other, Aeroplane):
            return NotImplemented
        if self.velocity == other.velocity:
            return self.geo_altitude > other.geo_altitude
        else:
            return self.velocity > other.velocity

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, Aeroplane):
            return NotImplemented
        if self.velocity == other.velocity:
            return self.geo_altitude < other.geo_altitude
        else:
            return self.velocity < other.velocity

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Aeroplane):
            return NotImplemented
        return (self.velocity, self.geo_altitude) == (
            other.velocity,
            other.geo_altitude,
        )

    def __repr__(self):
        return f"{self.callsign}, {self.origin_country}, {self.on_ground}, {self.velocity}, {self.geo_altitude}"

    @staticmethod
    def cast_to_object_list(data: list[list]) -> list["Aeroplane"]:
        object_list = []
        for item in data:
            new_aeroplane = Aeroplane(
                item[0], item[1], item[2], item[8], item[13], item[9]
            )
            object_list.append(new_aeroplane)
        return object_list

    def to_dict(self) -> dict:
        return {
            "bit_address": self.bit_address,
            "callsign": self.callsign,
            "origin_country": self.origin_country,
            "on_ground": self.on_ground,
            "geo_altitude": self.geo_altitude,
            "velocity": self.velocity,
        }
