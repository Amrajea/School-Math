def calc():
    Num1 = float(input('Enter your first number: '))
    Num2 = float(input('Enter your second number: '))
    X =   float(input('Enter The X value: '))
    result = Num1 * (X + Num2)
    print(f'\n Calculating... {X, Num2}')
    print(result)
    
calc()
