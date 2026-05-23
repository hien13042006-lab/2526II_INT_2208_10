def triangle(a, b, c):
    if a<1 or b<1 or c<1 or a>100 or b>100 or c>100:
        return "Invalid Input"
    if a+b<=c or a+c<=b or b+c<=a:
        return "Not a triangle"
    if (a==b) and (b==c):
        return "Equilateral triangle"
    if  (a==b) or (a==c) or (b==c):
        return "Isosceles triangle"
    return "Scalene triangle"
    