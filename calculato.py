def add(x,y):
    return x+y
def sub(x,y):
    return x-y
def mul(x,y):
    return x*y
def div(x,y):
    if y ==0:
       raise ValueError
    else:
     return x/y
while True :
 try:
  x1=float(input('enter the first number'))
  x2=float(input('enter the second number :'))
  operator=input('choose the operator +,-,*,/ :')
  if operator =='+':
    result= add(x1,x2)
  elif operator =='-':
    result= sub(x1,x2)
  elif operator =='*':
    result= mul(x1,x2)
  elif operator =='/':
    result= div(x1,x2)
  else :
     print('invalid operation try again')
  print(f'{result}')
  exit_choice=input('do you want to exit? (yes/no):').strip().lower()
  if exit_choice=='yes':
     print('Goodbye')
     break
 except ValueError:
    print('invalid input please try numbers only')




      


