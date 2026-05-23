import pytest
from logic import triangle
test_data=[
    ("TC01",0,50,50,"Invalid Input"),
    ("TC02",101,50,50,"Invalid Input"),
    ("TC03",50,0,50,"Invalid Input"),
    ("TC04",50,101,50,"Invalid Input"),
    ("TC05",50,50,0,"Invalid Input"),
    ("TC06",50,50,101,"Invalid Input"),
    ("TC07",10,20,50,"Not a triangle"),
    ("TC08",1,2,3,"Not a triangle"),
    ("TC09",50,50,50,"Equilateral triangle"),
    ("TC10",100,100,100,"Equilateral triangle"),
    ("TC11",50,50,40,"Isosceles triangle"),
    ("TC12",40,50,50,"Isosceles triangle"),
    ("TC13",50,40,50,"Isosceles triangle"),
    ("TC14",3,4,5,"Scalene triangle"),
    ("TC15",98,99,100,"Scalene triangle")
]
@pytest.mark.parametrize("tc,a,b,c,expected",test_data)
def test_triangle(tc,a,b,c,expected):
    assert triangle(a,b,c)==expected, f"{tc} failed: expected {expected}, got {triangle(a,b,c)}"