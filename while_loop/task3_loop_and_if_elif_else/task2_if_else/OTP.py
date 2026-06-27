correct_otp = 5678
otp = int(input("Enter OTP: "))

if otp == correct_otp:
    print("Verified")
else:
    print("Invalid OTP")