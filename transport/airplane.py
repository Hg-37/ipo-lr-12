class Airplane(Vehicle):
    def __init__(self, capacity, max_altitude):
        super().__init__(capacity)
        if not isinstance(max_altitude, (int, float)) or max_altitude <= 0:
            raise ValueError("Максимальная высота полета должна быть > 0")

        self.max_altitude = float(max_altitude)
        
    def __str__(self):
        return f"Самолет (макс. высота: {self.max_altitude}м), " + super().__str__()