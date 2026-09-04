#quize game 
 
questions =("what is your name ?","whats your age ?", "what is your roll no?")
options=(("a:mahesh","b:john","c:charan","d:alice"),("a:20","b:21","c:22","d:23"),("a:111","b:123","c:143","d:118"))
answers =("a","b","c")
guesses=[] 
score=0 
question_num=0
for question in questions:
    print("---------------------------")
    print(question)
    for option in options[question_num]:
           print(option)
           
           
    guess=input("enter your answer(a,b,c,d):")
    guesses.append(guess)
    if answers[question_num]==guess:
                score+=1
                print("correct answer")
    else :
                print("not valid the answer")
                print(f"correct answer is :{answers[question_num]}")
                
    question_num+=1
    
print("answer :",end=" ")
for answer in answers:
    print(answer,end=" ")
print()
print("guesses :",end=" ")
for guess in guesses :
    print(guess,end=" ")
print()

print(f"your score is :{score}")