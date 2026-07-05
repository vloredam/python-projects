#Triangle Class (OOP) v1
class Triangle: 
    def __init__ (self, a, b, c):
        self.a = a
        self.b = b
        self.c = c
    
    def is_valid(self):
        return (
            self.a + self.b > self.c and
            self.a + self.c > self.b and
            self.b + self.c > self.a
            )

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
    print("Please type the size of each side of a triangle")
    side_a = int(input("Side A: "))
    side_b = int(input("Side B: "))
    side_c = int(input("Side C: "))
    
    triangle = Triangle(side_a, side_b, side_c)
    
    if not triangle.is_valid():
        print("Input does not generate a valid triangle. Try again!")
    else:
        print(f"Perimeter: {triangle.perimeter()}")
        print(f"\nType: {triangle.triangle_type()}")
        
main()