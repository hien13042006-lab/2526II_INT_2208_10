def process_loan(age, income, credit_score, employment): 
    if age<18 or age>65:
        return "Invalid Input"
    if income<5 or income >500:
        return "Invalid Input"
    if credit_score<300 or credit_score>850:
        return "Invalid Input"
    if employment not in ["C","F"]:
        return "Invalid Input"

    if 300<=credit_score <=500 :
        risk = "High"
    elif 501<=credit_score <=700:
        risk = "Medium"
    else:
        risk = "Low"

    if risk == "High":
        return "REJECT"

    if income < 15:
        if employment == "F" or risk == "Medium":
            return "REJECT"    
        if employment == "C" and risk == "Low":
            return "MANUAL REVIEW"
    else:
        if (risk == "Medium" or risk == "Low") and employment == "C":
            return "APPROVE"
        if (risk == "Medium" or risk == "Low") and employment == "F":\
            return "MANUAL REVIEW"
