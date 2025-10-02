num1 = input('숫자1>')
num2 = input('숫자2>')

#입력 받은 num1 변수값을 정수로 변환
num1 = int(num1)
num2 = int(num2)
add = num1 + num2

#산술연산자
print(f'{num1}+{num2}={add}')           # '+' 더하기
print(f'{num1}-{num2}={num1-num2}')     # '-' 빼기
print(f'{num1}*{num2}={num1*num2}')     # '*' 곱하기
print(f'{num1}/{num2}={num1/num2:.2f}') # '/' 나누기 (':.숫자f'는 어디까지만 숫자 표시 )
print(f'{num1}%{num2}={num1%num2}')     # '%'는 나머지를 구해주는 연산자
print(f'{num1}//{num2}={num1//num2}')   # '//' 연산자는 몫을 뜻함.