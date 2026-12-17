def is_eligible_to_vote(age):
    if age >= 18:
        return True
    else:
        return False

age = int(input("Enter your age: "))

if is_eligible_to_vote(age):
    print("Eligible for voting")
else:
    print("Not eligible for voting")

    