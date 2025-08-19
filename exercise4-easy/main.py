lt = sorted([50,13,15,27,92,50,35,7])
num = int(input("enter a number to check it if exist "))

print(lt)
def check(lt , num):
   if num in lt:
      print(True)
      print("The number you chose exist")
   else:
      print(False)
      print("The number you chose doesn't exist")

check(lt , num)