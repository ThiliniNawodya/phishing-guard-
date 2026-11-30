width = 50

print("=" * width)

print("PHISHGUARD".center(width))
print("Phishing Email Detector".center(width))
print("Email Security Analysis Tool".center(width))
print("=" * width)

print("Welcome to PhishGuard!".center(width))
print("Stay safe from phishing Attacks".center(width))

email_text = input("Enter the e mail massage:").lower()
print("\nScanning email...")

suspicious_words = [
    "urgent",
    "verify",
    "password",
    "account suspended",
    "click here",
    "free gift",
    "won a price ",
    "OTP",
    "Verification code",
    "enter your OTP",
    "share your OTP",
    "Confirm your code",
    "authentication code",
    "send us your code",
    "click the link",
    "login now",
    "secure your account",
    "update your details",
    "confirm your identity",
    "http://",
    "https://",
    "www."

]
found_words = []
for word in suspicious_words:
    if word in email_text:
        found_words.append(word)
print("\n suspicious_words found: ",found_words)

#width risk scoring
keyword_widths = {
    "OTP":4,
    "verification code":4,
    "share your OTP":5,
    "password":4,
    "account suspended":3,
    "urgent":2,
    "link":5,
    "free gift":2,
    "price":2,
    "click here":1,
    "http://":1,
    "https://":1,
    "www.":1,
    "login now":1,

}
risk_score = 0
for word in found_words:
     risk_score +=keyword_widths.get(word,1)

print("\n=================== SCAN REPORT ======================")
print("Detected words:",found_words)
print("risk_score:",risk_score)

if risk_score >= 10:
    print("Risk Level: HIGH RISK")
    print("Warning:This Email is Hihgly Suspicious!")
elif risk_score >= 5:
    print("Risk Level: MEDIUM RISK")
    print("Warning:Be Careful with this Email!")
else:
    print("Risk Level: LOW RISK")
    print("No major Suspicious keyword found.")
