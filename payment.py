payments = []

def register_payment(student, amount):
    payment = {
        "student": student,
        "amount": amount,
        "paid": True
    }
    payments.append(payment)
    return payment

print(register_payment("Ali", 500000))