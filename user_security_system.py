#CYBERGUARD Personal Account Security Monitoring System

# Feature 1: Welcome Screen

print("========================================")
print("     CYBERGUARD v1.0")
print("  PERSONAL SECURITY MONITORING SYSTEM")
print("========================================")
print()

print("Welcome, Security Analyst!")
print()

print("Your mission is to monitor account information and identify potential threats")
print()

print("Starting security assessment...")

# Feature 2: User information collection

username = input("Enter username: ")
email_address = input("Enter email_address: ")
password = input("Enter password: ")
age = int(input("Enter your age: "))
ip_address = input("Enter your ip_address: ")
failed_login_attempts = int(input("Enter number of failed login attempts: "))

account_status = input("Is the account Active or Inactive?")

if account_status == "active":
   print("account status is active")
    
else:  
   print("account status is inactive")
    

# Feature 3: Security threat detection

THREAT_LEVEL = "HIGH"
RECOMMENDATION = "Investigate the login activity and secure the account immediately."


if failed_login_attempts == 0:
    print("No failed login attempts detected.")
    
elif failed_login_attempts <= 1:
    print("Low security alert.")    
    THREAT_LEVEL = "LOW"
    
elif failed_login_attempts >= 1 and failed_login_attempts < 4:
    print("low security alert")
    THREAT_LEVEL = "MEDIUM"
    print("recommendation:Monitor login activity and consider resetting the password.")
        
    
elif failed_login_attempts >= 5: 
    print("Critical warning: Possible brute-force attack")
    THREAT_LEVEL = "HIGH"
    print("recommendation:Investigate the login activity and secure the account immediately.")
    
 
if account_status.lower() != "active":
    print("Account access is currently disabled")
    THREAT_LEVEL = "HIGH"
    
elif account_status.lower() == "active" and failed_login_attempts < 5:
    print("No critical login threat detected")
        
        
# Feature 4: Password strength checker

password_strengthlength = len(password)

password_length = int(input("Count password length: "))

if password_length <= 8:
    print("password strength: weak password")
    
elif password_length >= 12:
    print("password strength: strong password")

else:
    print("password strength: Moderate password")
        
  
   
#Feature 5: Security analyst report

print("----------------------------------------")
print(      "CYBERGUARD SECURITY REPORT"        )
print("----------------------------------------")

print(           "USER INFORMATION"             )
print("----------------------------------------")
input("user_name: " + username)
input("Enter email_address: " + email_address)
input("Enter your age: " + str(age))
input("Enter your ip_address: " + ip_address)
input("Is the account Active or Inactive?" + account_status)

print(           "SECURITY ANALYSIS"             )
print("----------------------------------------")
print("password strength: " + str("password strength"))
print("Enter number of failed login attempts: " + str("failed login attempts"))

print(           "THREAT DETECTION"             )
print("----------------------------------------")
print("threat_level: " + THREAT_LEVEL)

()
print(        "FINAL SECURITY STATUS"           )
print("----------------------------------------")
print("threat_level: " + THREAT_LEVEL)
print("RECOMMENDATION: " + RECOMMENDATION)

()
print("----------------------------------------")
print("        END OF SECURITY REPORT          ")
print("----------------------------------------")
