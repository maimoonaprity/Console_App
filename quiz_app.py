questions = [

    {"question" : "1. What is the color of the sky?",
     "options" : ["1. Blue" , "2. Green", "3. Red" , "4. Yellow"],
     "answer" : 1
     },

    {"question" : "2. What is the color of an apple?",
     "options" : ["1. Red" , "2. Blue", "3. Green" , "4. Pink"],
     "answer" : 1
     },

     {"question" : "3. what is the color of an orange?", 
     "options" : ["1. Blue" , "2. Orange ", "3. Red" , "4. Yellow"],
     "answer" : 2
     },

     {"question" : "4. what is the color of a banana?",
     "options" : ["1. Blue" , "2. Green", "3. Red" , "4. Yellow"],
     "answer" : 4
     },
     {"question" : "5. what is the color of a cherry?",
     "options" : ["1. Blue" , "2. Green", "3. Red" , "4.Yellow"],
     "answer" : 3
     },
     {"question" : "6. What is the color of grapes?",
     "options" : ["1. Purple" , "2. Brown", "3. Black" , "4. Grey"],
     "answer" : 1
     },

    {"question" : "7. What is the color of a watermelon inside?",
     "options" : ["1. Red" , "2. Blue", "3. Purple" , "4. White"],
     "answer" : 1
     },

    {"question" : "8. What is the color of a coconut shell?",
     "options" : ["1. Brown" , "2. Green", "3. Red" , "4. Pink"],
     "answer" : 1
     },

    {"question" : "9. What is the color of a strawberry?",
     "options" : ["1. Pink" , "2. Red", "3. Green" , "4. Purple"],
     "answer" : 2
     },

    {"question" : "10. What is the color of a mango when ripe?",
     "options" : ["1. Yellow" , "2. Blue", "3. Red" , "4. Black"],
     "answer" : 1
     },

]

print("Select an option")
print("1 : PlayQuiz")
print("2 : Quit")


counter = 0
n = int(input())

print("Select Number of the question:")
print("🔸 5")
print("🔸 10")
preference = int(input())

if n == 1:
    for i in range(preference):
        print(questions[i]["question"])
        for option in questions[i]["options"]:
            print(option)

        a = int(input())
        if a == questions[i]["answer"]:
            counter += 1
            print("Correct !✅")
        else:
            print("Wrong !❌️")    
       
else: 

    exit()    

print()
print(f"You Scored {counter}/{preference}✨")        


    