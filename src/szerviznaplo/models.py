class Bejegyzes:
    """	A szervizbe bevitt autok adatait tartalmazza.
            •	rendszam: str
            •	datum: str
            •	km: int
            •	munka: str
            •	ar: int"""

    def __init__(self, rendszam: str, datum: str, km: int, munka: str, ar: int):

        if km < 0 or ar < 0:
            raise ValueError('❌ A km es/vagy az ar nem lehet negativ!')
        self.rendszam = rendszam
        self.datum = datum
        self.km = km
        self.munka = munka
        self.ar = ar

    def __str__(self):
        return f"{self.rendszam}|{self.datum}|{self.km} km|{self.munka}|{self.ar} eur"

    def to_dict(self) -> dict:
        return {
            'rendszam': self.rendszam,
            'datum': self.datum,
            'km': self.km,
            'munka': self.munka,
            'ar': self.ar
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Bejegyzes":
        return cls(
            data["rendszam"],
            data["datum"],
            data["km"],
            data["munka"],
            data["ar"],
        )


