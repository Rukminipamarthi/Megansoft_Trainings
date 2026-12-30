def generate_otp():
    import random

    while True:
        otp = random.randint(100000, 999999)
        yield otp


otp_generator = generate_otp()

print("OTP:", next(otp_generator))
print("OTP:", next(otp_generator))
print("OTP:", next(otp_generator))