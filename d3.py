a=str(input('Enter your password:\n'))
l=False
u=False
d=False
s=False
for i in a:
    if i.islower():
        l=True
    elif i.isupper():
        u=True
    elif i.isdigit():
        d=True
    else:
        s=True
pc=int(l)+int(u)+int(d)+int(s)
if pc==1 or len(a)<=7:
   print("Weak password T-T. Add more characters with a mix of uppercase, lowercase, numbers, and special characters.")
elif pc<=3 and len(a)>=8:
   print("Medium password ^\^. Add some characters to it or increase the length to make it stronger !")
elif pc>3 and len(a)>=8:
   print("Strong password ^-^! Password is hard to crack lol !")    
 
