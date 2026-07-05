#Triangle Class (OOP) v2
class Triangle: 
    def __init__ (self, a, b, c):
        self.a = a
        self.b = b
        self.c = c
    
    def perimeter(self):
        return self.a + self.b + self.c

    def triangle_type(self):
        if self.a == self.b == self.c:
            return "Equilateral"
        elif self.a == self.b or self.a == self.c or self.b == self.c:
            return "Isosceles"
        else:
            return "Scalene"
            
def main():
    sides = get_input()
    
    if sides is None:
        return 
    
    a, b, c = sides
    
    if not validate_triangle(a, b, c):
        print("Input does not generate a valid triangle.")
        return
    
    triangle = Triangle(a, b, c)
    
    print(f"Perimeter: {triangle.perimeter()}")
    print(f"\nType: {triangle.triangle_type()}")
    
def get_input():
    print("Please type the size of each side of a triangle")
    try: 
        a = float(input("Side A: "))
        b = float(input("Side B: "))
        c = float(input("Side C: "))
        return a, b, c

    except ValueError:
        print("Please enter numeric values.")
        return None

def validate_triangle(a, b, c):
    if a <= 0 or b <= 0 or c <= 0:
        return False
        
    return (
        a + b > c and
        a + c > b and
        b + c > a
        )
    
main()