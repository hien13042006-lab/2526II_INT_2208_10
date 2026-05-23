import pytest
from logic import process_loan
test_data= [
    ("TC01",17,20.0,600,"C","Invalid Input"),
    ("TC02",66,20.0,600,"F","Invalid Input"),
    ("TC03",30,4.9,600,"C","Invalid Input"),
    ("TC04",40,500.1,600,"C","Invalid Input"),
    ("TC05",40,20.0,299,"C","Invalid Input"),
    ("TC06",40,20.0,851,"C","Invalid Input"),
    ("TC07",40,20.0,600,"X","Invalid Input"),
    ("TC08",18,20.0,300,"C","REJECT"),
    ("TC09",30,20.0,500,"C","REJECT"),
    ("TC10",65,14.9,501,"C","REJECT"),
    ("TC11",40,15.0,501,"C","APPROVE"),
    ("TC12",40,500.0,700,"F","MANUAL REVIEW"),
    ("TC13",40,10.0,701,"C","MANUAL REVIEW"),
    ("TC14",30,5.0,850,"F","REJECT"),
    ("TC15",30,20.0,750,"C","APPROVE"),
    ("TC16",30,20.0,800,"F","MANUAL REVIEW"),
]
@pytest.mark.parametrize("test_id,age,income,credit_score,employment,expected", test_data)
def test_process_loan(test_id, age, income, credit_score, employment, expected):
    result = process_loan(age, income, credit_score, employment)
    assert result == expected, f"{test_id} failed: expected {expected}, got {result}"