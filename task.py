###4
user = input("Enter your username: ")
password = input("Enter your password: ")

if user == "admin" and password == "ad123":
    print("Access Granted: Faculty Dashboard.")
elif user == "student" and password == "st2026":
    print("Access Granted: Notes and Practice Questions.")
else:
    print("Invalid Credentials. Please try again.")


###5
total_purchase_amt = float(input("Enter the total purshased amount: "))

if total_purchase_amt > 5000:
    membership = input("Do you have a membership (yes/no)? : ").lower()
    if membership == "yes":
        present = input("Is your membership card present (yes/no)? : ").lower()
        if present == "yes":
            discount = 0.30
            total_discount = (total_purchase_amt*discount)
            final_price = (total_purchase_amt-total_discount)       
            
            print(f"The total amounted saved : Rs. {total_discount}")
            print(f"The total final price: Rs {final_price}") 
        else:
            final_price = total_purchase_amt
            print(f"The total final price: Rs {final_price}")
            print("Discount = 0")
    else:
        final_price = total_purchase_amt
        print(f"The total final price: Rs {final_price}")
        print("Discount = 0")
else:
    final_price = total_purchase_amt
    print(f"The total final price: Rs {final_price}")
    print("Discount = 0")  


###6
print("Welcome to the Magic Forest")

direction = input("STAGE 1. GO NORTH OR SOUTH? : ").upper()
if direction == "NORTH":
    choice = input("STAGE 2. CROSS THE RIVER OR FOLLOW THE PATH? : ").upper()
    if choice ==  "CROSS THE RIVER":
        character = input("STAGE 3. CHOOSE: FAIRY, OGRE, OR ELF? : ").upper()
        if character == "ELF":
            print("YOU WIN!!!!!!")
        elif character == "FAIRY" or character == "OGRE":
            print("GAME OVER")
        else:
         print("Invalid choice")
    elif choice == "FOLLOW THE PATH":
        print("CROSS THE RIVER END")
    else:
        print("Invalid choice")
elif direction == "SOUTH":
    print("GAME OVER")
else:
    print("Invalid direction")


###10
weight = float(input("Weight (kg) : "))
height = float(input("Height (m) : "))

bmi = weight / (height*height)

if bmi < 18.5:
    category = "Underweight"
elif 18.5 <= bmi < 25:
    category = "Normal weight"
elif 25 <= bmi < 30:
    category = "Overweight"
else:
    category = "Obese"
    

print(f"BMI: {bmi:.1f} {category}")


###16
units = int(input("Enter the used units: "))

if units < 100:
    cost = 5*units
elif 100 <= units <=300:
    cost = ((100*5) + (units - 100)*8)
else:
    cost = ((100*5) + (200*8) + (units - 300)*10)

print(f"Electricity bill: Rs.{cost:.2f}")


###18
num = int(input("Enter a number: "))

if num > 0:
    if num % 2 == 0:
        print("The number is positive and even.")
    else:
        print("The number is positive and odd.")
else:
    print("The number is not positive.")


###19
amt = float(input("The total purchase is: "))
is_member = input("Are you a member (True/False)? : ")

is_member = is_member == "True"

if amt > 1000 and is_member:
    dis = amt*0.2
    total_amt = amt - dis

elif amt > 1000 and not is_member:
    dis = amt*0.1
    total_amt = amt -dis

else:
    total_amt = amt

print(f"Final amount: Rs. {total_amt:.2f}")


###20
earth_weight = float(input("Enter your Earth's weight: "))
planet = int(input("Enter your planet number (1-7) : "))

if planet == 1:
    destination_weight = earth_weight*0.38
    print(f"Weight on Mercury = {destination_weight}")

elif planet == 2:
    destination_weight = earth_weight*0.91
    print(f"Weight on Venus = {destination_weight}")

elif planet == 3:
    destination_weight = earth_weight*0.38
    print(f"Weight on Mars = {destination_weight}")

elif planet == 4:
    destination_weight = earth_weight*2.53
    print(f"Weight on Jupiter = {destination_weight}")

elif planet == 5:
    destination_weight = earth_weight*1.07
    print(f"Weight on Saturn = {destination_weight}")

elif planet == 6:
    destination_weight = earth_weight*0.89
    print(f"Weight on Uranus = {destination_weight}")

elif planet == 7:
    destination_weight = earth_weight*1.14
    print(f"Weight on Neptune = {destination_weight}")

else:
    print("Invalid planet number")


###21
sub1 = int(input("Enter your marks for sub1: "))
sub2 = int(input("Enter your marks for sub2: "))
sub3 = int(input("Enter your marks for sub3: "))
sub4 = int(input("Enter your marks for sub4: "))

total = sub1 + sub2 + sub3 + sub4
percentage = (total/400)*100

if percentage > 70:
    grade = "Distinction"
elif percentage > 60:
    grade = "First"
elif percentage > 40:
    grade = "Pass"
else:
    grade = "Fail"

print(f"Total marks: {total}")
print(f"Total percentage: {percentage:.2f}%")
print(f"Grade: {grade}")


###22
is_valid = True
balance = 5000
correct_pin = 123

if is_valid:
    pin = int(input("Enter your PIN: "))

    if pin == correct_pin:
        print("\n--- ATM MENU ---")
        print("1. Withdraw")
        print("2. Check Balance")
        print("3. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            amount = float(input("Enter amount to withdraw: "))
            if amount <= balance:
                balance -= amount
                print(f"Please collect your cash.")
                print(f"Remaining balance: Rs {balance:.2f}")
            else:
                print("Insufficient balance.")

        elif choice == 2:
            print(f"Current balance: Rs {balance:.2f}")

        elif choice == 3:
            print("Thank you for visiting.")

        else:
            print("Invalid option selected.")

    else:
        print("Wrong PIN entered.")
else:
    print("Card is not valid.")
    

###23
floor = int(input("Enter target floor (0-10): "))
weight = float(input("Enter total weight (kg): "))
door_status = input("Is the door closed? (True/False): ")

door_closed = door_status == "True"

if floor < 0 or floor > 10:
    print("INVALID FLOOR")

elif weight > 500:
    print("OVERWEIGHT: LIFT CANNOT MOVE")

elif not door_closed:
    print("WARNING: CLOSE THE DOOR")

else:
    print("ACTIVATE ELEVATOR MOTION")