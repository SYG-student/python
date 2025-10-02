from function import *
from jusoDB import *

while True:
    menuPrint('주소관리')
    menu = input('메뉴선택>')
    if menu =="0":
        print("프로그램을 종료합니다.")
        break

    #입력
    elif menu=="1":
        person =Person()

    #검색
    elif menu=="2":
        pass
    #목록
    elif menu=="3":
        rows=list()
        for row in rows:
            p=Person()
            p.seq=row[0]
            p.name=row[1]
            p.address=row[2]
            p.print()
    #삭제
    elif menu=="4":
        # seq= inputNum('삭제번호>')
        # if
        pass
    #수정
    elif menu=="5":
        pass
    else:
        print('0~5번 숫자를 입력하세요!')