import subprocess
Question = ["1)What is the capital of india ?",
            "2)Who is CEO of GOOGLE ?",
            "3)Who is founder of Microsoft ?",
            "4)Who buit Python ?",
            "5)Number of balls in an over in cricket is",
            "6)Default browser of Apple Macbook is"]
options =  [" A)Delhi    B)Mumbai \n C)Kolkata  D)Patna",
            " A) Elon musk  B) Bill Gates  \n C)Sundar Pichai  D)Jeff Bezos",
            " A)Jeff Bezos  B)Steve Jobs \n C)Sachin Bansal  D)Bill Gates",
            " A)Harry  B)Guido Van Rossum  \n C)Elon Musk  D)Flinton",
            " A)4  B)8 \n C)6  D)7",
            " A)Chrome  B)Edge \n C)Firefox  D)Safari"]
correct_Answers = ["A","C","D","B","C","D"]
levels = [10000,20000,30000,40000,50000,60000]

amount = 0
for i in range(len(Question)):
  subprocess.run(["say","-r","200",f"Agla sawaal ₹{levels[i]} ke liye aapke screen pae"])      
  print(Question[i])
  subprocess.run(["say","-r","200","Aapke options hai "])
  print(options[i])
  
  subprocess.run(["say","Koi ek option lock kariye"])
  answer = input("\nEnter your option :").upper()
  
  if answer==correct_Answers[i]:
    subprocess.run(["say","-r","210","Congratulations! That's the correct answer!"])
    amount = levels[i]
    subprocess.run(["say",f"Aap {amount} jeet gaye."])
    print("You won",amount)
  
  else:
    subprocess.run(["say", "-r", "160", "Ohhh... I'm sorry. That is the wrong answer."])
    break
subprocess.run(["say",f"Game Over!, your total won amount is ₹{amount}"])
print(f"Total Amount won is ₹{amount}")