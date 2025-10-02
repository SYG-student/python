#문자열 함수
str = 'python is amazing'
print(1, str.lower())                  #소문자
print(2, str.upper())                  #대문자
print(3, str.capitalize())             #첫글자만 대문자
print(4, str[0].islower())             #첫글자가 소문자인가? 질문
print(5, len(str))
print(str.replace('python', '파이썬'))  #바꾸다.

index = str.index('a')                 # 'a'부터 시작하고 싶다.
print(index)
print(str[index:])
print(str[index:].upper())             # 'a'부터 시작이지만 대문자로 바꾸고 싶다.

print(6, str.find('ab'))               # 'index'는 그 값이 없으면 오류나고 'find'는 없으면 -1로 뜬다.
print(7, str.count('i'))               # 'count' 해당문자가 몇개인지 찾아준다.