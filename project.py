from cryptography.fernet import Fernet
import random
key = Fernet.generate_key()
cipher_suite = Fernet(key)
def encrypt_card(card_number):
    return cipher_suite.encrypt(card_number.encode())
def decrypt_card(encrypted_card):
    return cipher_suite.decrypt(encrypted_card).decode()
def antivirus_scan(file_path):
    print(f'Simulated scan for {file_path}')
    return "No threats found"
def risk_analysis(amount, region):
    risk_score = 0.5
    if amount > 5000:
        risk_score += 0.3
    if region in ["High Risk Country"]:
        risk_score += 0.4
    return min(risk_score, 1.0)
def generate_otp():
    return str(random.randint(100000, 999999))
def mfa_login(user_password, stored_password, otp_sent, otp_entered):
    if user_password == stored_password and otp_sent == otp_entered:
        return True
    return False
def verify_3ds(risk_score):
    if risk_score > 0.8:
        otp = input("3D Secure 2.0 Challenge: Enter OTP sent to your phone: ")
        return otp == "123456" 
    else:
        print("3D Secure: No extra challenge needed.")
        return True
    
def process_payment():
    # Step 1: Card entry & encryption
    card_number = input("Enter your card number: ")
    encrypted = encrypt_card(card_number)
    print(f"Encrypted Card: {encrypted}")

    # Step 2: Simulate file AV scan
    print(antivirus_scan("current_device"))

    # Step 3: Risk analysis
    amount = float(input("Enter transaction amount: "))
    region = input("Enter your region: ")
    score = risk_analysis(amount, region)
    print(f"Transaction risk score: {score}")

    # Step 4: 3D Secure 2.0 Challenge
    if not verify_3ds(score):
        print("3D Secure authentication failed.")
        return

    # Step 5: Multi-factor authentication
    stored_password = "secure_pass"
    user_password = input("Enter your account password: ")
    otp = generate_otp()
    print(f"(For demo) OTP sent: {otp}")
    otp_entered = input("Enter the OTP: ")
    if mfa_login(user_password, stored_password, otp, otp_entered):
        print("Payment processed successfully and securely!")
        print(f"Decrypted Card (for reference): {decrypt_card(encrypted)}")
    else:
        print("Multi-factor authentication failed.")

if __name__ == "__main__":
    process_payment()
