from abc import ABC, abstractmethod

class Subject:
    def __init__(self):
        self._observers = []

    def attach(self, observer):
        self._observers.append(observer)

    def detach(self, observer):
        self._observers.remove(observer)

    def notify(self):
        for observer in self._observers:
            observer.update()

class Observer:
    def update(self):
        pass

# Concrete Subject
class WeatherStation(Subject):
    def __init__(self):
        super().__init__()
        self._temperature = None

    def set_temperature(self, value):
        self._temperature = value
        self.notify()

    def get_temperature(self):
        return self._temperature


class StockMarket(Subject):
    def __init__(self):
        super().__init__()
        self._price = None

    def set_price(self, value):
        self._price = value
        self.notify()

    def get_price(self):
        return self._price
    

class Observer(ABC):
    
    @abstractmethod
    def update(self):
        pass

class Dashboard(Observer):
    def __init__(self, weather_station, stock_market):
        self.weather_station = weather_station
        self.stock_market = stock_market

        self.weather_station.attach(self)
        self.stock_market.attach(self)

    def update(self):
        temp = self.weather_station.get_temperature()
        price = self.stock_market.get_price()

        print(f"[Dashboard] Temp: {temp}°C | Stock: ${price}")

if __name__ == "__main__":
    weather = WeatherStation()
    market = StockMarket()

    dashboard = Dashboard(weather, market)

    weather.set_temperature(25)
    market.set_price(120)
    weather.set_temperature(30)
    market.set_price(95)
