# My first Quiz App on Python

def quiz_app():
    point = 0
    while True:
        print("Quiz App 1.0")
        print("1. Who is the Father of Computer ?")
        print("(A) Donald Trump")
        print("(B) Blaise Pascal")
        print("(C) Charlse Barbage")
        print("(D) Charlse Darwin")

        user_answer = input("Enter your Answer (A/B/C/D) or 'e' to End: ")

        if user_answer.upper() == 'E':
            print(f"Your Earned Point is {point}. Goodbye")
            break
        elif user_answer.upper() == 'C':
            point += 10
            print(f"Congratulations you are Correct !. Your Earned point is: {point}")
            
            break
        else:
            print("Incorrect Answer. Try Again to Win a Point.")
quiz_app()