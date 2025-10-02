#문자열 함수
jumin = '990120-2155011'    #위치는 인덱스를 사용하는데 맨 앞을 '0'부터 세기 시작   ex: 990120-2
                                                                             #   01234567
#남자인가?
gender = jumin[7]
result = gender=='1' or gender=='3'
print (f'{jumin[7]} 결과는{result}')


# 'yy'년도, 'mm'달, 'dd'월
yy=jumin[0:2]               #인덱스가 '0'부터 인덱스 '2'전까지 (0을 지워도 무관하다고 함.)
print(yy)
mm=jumin[2:4]               #인덱스 '2'부터 인덱스 '4'전까지
print(mm)
dd=jumin[4:6]               #인덱스 '4'부터 인덱스 '6'전까지
print(dd)
print(f'{yy}년{mm}월{dd}일')

print(jumin[-7:])           #마지막부터 가지고 오고 싶다면 -7로 해서 주민 뒷자리 숫자 불러오기