import random 
secret_code = random.randint(1,10)
guess = 0
attempts = 0
while guess != secret_code:
        guess = int(input('enter the guess number:'))
        attempts += 1     
        if guess < secret_code:
                print('ur low in guessing ')
        elif guess > secret_code:
            print('ur high in guessing')
        else:
            print(f'congratulations you won in {attempts},attempts ')  
print('ur done in required attempts')                
