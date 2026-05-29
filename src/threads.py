from abc import ABC


class Thread:
    def __init__(self, name, frequency, stability):
        self.name = name
        self.frequency = frequency
        self.stability = stability

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        self.__name = value

    @property
    def frequency(self):
        return self.__frequency

    @frequency.setter
    def frequency(self, value):
        if not 0.1 <= value <= 999.9:
            raise ValueError("Frequency out of range")
        self.__frequency = value

    @property
    def stability(self):
        return self.__stability

    @stability.setter
    def stability(self, value):
        if not 0 <= value <= 1:
            raise ValueError("Stability out of range")
        self.__stability = value

    def resonate(self, other):
        return (
            self.frequency * self.stability +
            other.frequency * other.stability
        )

    def __add__(self, other):
        return Thread(
            f"{self.name}+{other.name}",
            (self.frequency + other.frequency) / 2,
            (self.stability + other.stability) / 2
        )

    def __repr__(self):
        return f"Thread({self.name})"

    def __str__(self):
        return f"{self.name}"


class EnergyThread(Thread):
    def __init__(self, name, frequency, stability, energy_type):
        super().__init__(name, frequency, stability)
        self.energy_type = energy_type

    def resonate(self, other):
        return super().resonate(other) * 1.2


class FormThread(Thread):
    def __init__(self, name, frequency, stability, shape):
        super().__init__(name, frequency, stability)
        self.shape = shape

    def resonate(self, other):
        return super().resonate(other) * 1.1


class TimeThread(Thread):
    def __init__(self, name, frequency, stability, era):
        super().__init__(name, frequency, stability)
        self.era = era

    def resonate(self, other):
        return super().resonate(other) * 1.3