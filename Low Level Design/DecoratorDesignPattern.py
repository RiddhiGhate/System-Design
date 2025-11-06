from abc import ABC, abstractmethod

# ----------------------------
# 1. Base Component
# ----------------------------
class Coffee(ABC):
    """Defines the interface for Coffee objects."""
    
    @abstractmethod
    def cost(self):
        pass

    @abstractmethod
    def description(self):
        pass


# ----------------------------
# 2. Concrete Component
# ----------------------------
class BasicCoffee(Coffee):
    """A simple, undecorated coffee."""
    
    def cost(self):
        return 5

    def description(self):
        return "Basic coffee"


# ----------------------------
# 3. Base Decorator
# ----------------------------
class CoffeeDecorator(Coffee):
    """Abstract decorator that wraps a Coffee object."""
    
    def __init__(self, coffee: Coffee):
        # 👇 "has-a" relationship — composition
        self._coffee = coffee

    def cost(self):
        # delegate to the wrapped coffee
        return self._coffee.cost()

    def description(self):
        # delegate to the wrapped coffee
        return self._coffee.description()


# ----------------------------
# 4. Concrete Decorators
# ----------------------------
class MilkDecorator(CoffeeDecorator):
    """Adds milk to the coffee."""
    
    def cost(self):
        return self._coffee.cost() + 2

    def description(self):
        return self._coffee.description() + ", milk"


class SugarDecorator(CoffeeDecorator):
    """Adds sugar to the coffee."""
    
    def cost(self):
        return self._coffee.cost() + 1

    def description(self):
        return self._coffee.description() + ", sugar"


class CaramelDecorator(CoffeeDecorator):
    """Adds caramel to the coffee."""
    
    def cost(self):
        return self._coffee.cost() + 3

    def description(self):
        return self._coffee.description() + ", caramel"


# ----------------------------
# 5. Client code
# ----------------------------
if __name__ == "__main__":
    # Start with a basic coffee
    coffee = BasicCoffee()
    print(coffee.description(), "→ $", coffee.cost())

    # Add milk
    coffee = MilkDecorator(coffee)
    print(coffee.description(), "→ $", coffee.cost())

    # Add sugar
    coffee = SugarDecorator(coffee)
    print(coffee.description(), "→ $", coffee.cost())

    # Add caramel
    coffee = CaramelDecorator(coffee)
    print(coffee.description(), "→ $", coffee.cost())

    # ✅ Output:
    # Basic coffee → $ 5
    # Basic coffee, milk → $ 7
    # Basic coffee, milk, sugar → $ 8
    # Basic coffee, milk, sugar, caramel → $ 11
