class Temperature:
    def __init__(self, celsius):
        self._celsius = celsius

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("Температура не может быть ниже абсолютного нуля")
        self._celsius = value

    @property
    def fahrenheit(self):
        return self._celsius * 9 / 5 + 32


if __name__ == "__main__":
    temp = Temperature(25)
    print(temp.celsius, temp.fahrenheit)
    temp.celsius = 100
    print(temp.celsius, temp.fahrenheit)
