name = input("Enter applicant name: ")
age = int(input("Enter age: "))
income = int(input("Enter monthly income: "))
credit_score = int(input("Enter credit score: "))

if age < 21 or income < 15000:
    status = "Rejected (Age or Income criteria not met)"
else:
    if credit_score >= 750:
        status = "Loan Approved"
    elif credit_score >= 650:
        status = "Loan Under Review"
    else:
        status = "Loan Rejected"

print("\nApplicant Name :", name)
print("Loan Status    :", status)
