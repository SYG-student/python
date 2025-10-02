#list 타입
names = ['홍길동', '심청이', '강감찬']
print(names, type(names))

names.append('박명수')                  #맨 뒤에 이름을 추가
print(names, type(names))

names.pop()                            #맨 뒤에서부터 빼내기
print(names, type(names))

names.insert(1, '박명수')               #01234 중에 1번 자리에 명수쓰 추가
names.append('박명수')                  #맨 뒤에 이름을 추가
print(names)

print(names.count('박명수'))            #박명수가 몇명인지.
print(names[0])                        #01234 중에 0번 자리만 출력
print(names[-1])                       #박명수만 출력

print(names, names[-2:])               #강감찬과 박명수만 출력
print(names, names[1:3])               #박명수와 심청이 출력