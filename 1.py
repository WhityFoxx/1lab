import math, cmath

class ExpComplex:
    def __init__(self, r=0, phi=0):
        if r < 0:
            raise ValueError("Модуль r должен быть неотрицательным")
        self.r = r
        self.phi = phi
    @classmethod
    def from_algebraic(cls, re, im):
        r = math.sqrt(re**2 + im**2)
        phi = math.atan2(im, re) if r > 0 else 0
        return cls(r, phi)
    def to_algebraic(self):
        re = self.r * math.cos(self.phi)
        im = self.r * math.sin(self.phi)
        return re, im
    def to_complex(self):
        return complex(self.r * math.cos(self.phi), self.r * math.sin(self.phi))




    def __add__(self, other):
        if isinstance(other, ExpComplex):
            a_re, a_im = self.to_algebraic()
            b_re, b_im = other.to_algebraic()
            return ExpComplex.from_algebraic(a_re + b_re, a_im + b_im)
        elif isinstance(other, (int, float)):
            return self + ExpComplex.from_algebraic(other, 0)
    def __radd__(self, other):
        return self + other
    def __sub__(self, other):
        if isinstance(other, ExpComplex):
            a_re, a_im = self.to_algebraic()
            b_re, b_im = other.to_algebraic()
            return ExpComplex.from_algebraic(a_re - b_re, a_im - b_im)
        elif isinstance(other, (int, float)):
            return self - ExpComplex.from_algebraic(other, 0)
    def __rsub__(self, other):
        return ExpComplex.from_algebraic(other, 0) - self
    def __mul__(self, other):
        if isinstance(other, ExpComplex):
            new_r = self.r * other.r
            new_phi = self.phi + other.phi
            return ExpComplex(new_r, new_phi)
        elif isinstance(other, (int, float)):
            return ExpComplex(self.r * other, self.phi)
    def __rmul__(self, other):
        return self * other
    def __truediv__(self, other):
        if isinstance(other, ExpComplex):
            if other.r == 0:
                raise ZeroDivisionError("Деление на ноль")
            new_r = self.r / other.r
            new_phi = self.phi - other.phi
            return ExpComplex(new_r, new_phi)
        elif isinstance(other, (int, float)):
            if other == 0:
                raise ZeroDivisionError("Деление на ноль")
            return ExpComplex(self.r / other, self.phi)
        else:
            raise TypeError(f"Неподдерживаемый тип: {type(other)}")
    
    def __rtruediv__(self, other):
        return ExpComplex.from_algebraic(other, 0) / self
    
    def __pow__(self, power):
        """Возведение в степень (целую)"""
        if isinstance(power, int):
            new_r = self.r ** power
            new_phi = self.phi * power
            return ExpComplex(new_r, new_phi)
        else:
            raise TypeError("Степень должна быть целым числом")
    

    def __neg__(self):
        return ExpComplex(self.r, self.phi + math.pi)
    
    def __pos__(self):
        return ExpComplex(self.r, self.phi)
    

    def __str__(self):
        if self.r == 0:
            return "0"
        return f"{round(self.r, 4)} * e^(i*{round(self.phi, 4)})"
    
    def __repr__(self):
        return f"ExpComplex(r={self.r}, phi={self.phi})"
    

    def __eq__(self, other):
        if isinstance(other, ExpComplex):
            return math.isclose(self.r, other.r) and math.isclose(self.phi, other.phi)
        return False




def y(z):
    z_complex = z.to_complex()
    z_pow_5 = z_complex ** 5
    z_half = z_complex / 2
    th_z_half = math.tanh(z_half.real) if z_half.imag == 0 else cmath.tanh(z_half)
    result = 1 - z_pow_5 - th_z_half
    return ExpComplex.from_algebraic(result.real, result.imag)



def main():
    

    r = float(input("Введите модуль r (>= 0): "))
    phi_deg = float(input("Введите аргумент в градусах: "))
    phi_rad = math.radians(phi_deg)
    
    z_input = ExpComplex(r, phi_rad)
    print(f"\nСоздано число: {z_input}")
    print(f"Алгебраическая форма: {z_input.to_algebraic()}")
    
    y_input = y(z_input)
    print(f"y(z) = {y_input}")
        



if __name__ == "__main__":
    main()