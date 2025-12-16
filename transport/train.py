from transport.vehicle import Vehicle

class Train(Vehicle):
    def __init__(self, capacity, number_of_cars):
        super().__init__(capacity)
        if not isinstance(number_of_cars, int) or number_of_cars <= 0:
            raise ValueError("Количество вагонов должно быть целым числом > 0")

        self.number_of_cars = number_of_cars
        
    def __str__(self):
        return f"Поезд (вагонов: {self.number_of_cars}), " + super().__str__()