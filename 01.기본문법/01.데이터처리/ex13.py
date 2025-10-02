#딕션너리 타입
students={1:'홍길동', 2:'심청이', 3:'강감찬'}
print(students, type(students))
print(students.get(2))                        #심청이만 가져오기
print(students[2])                            #대괄호 사용으로 심청이 가져오기

students[2] = '박명수'                           # 2번인 심청이를 박명수로 바꾸기
print(students, type(students))

students[4] = '박명수'                           #추가
print(students, type(students))

print(4 in students)

keys= students.keys()                           #keys 값만 불러오기
print(keys)

keys= students.keys()                           #keys의 타입
print(keys, type(keys))

values = students.values()                      #values의 타입
print(values, type(values))

print('박명수' in values)                        #values에서 박명수 찾기