#숫자가 입력될 때 까지 계속 입력하는 함수

# def inputNum(title):
#     while True:              #'while True'는 계속 입력이라는 뜻
#         num=input(f"{title}>")
#         if num.isnumeric():
#             return int(num)
#         elif num=="":
#             return num
#         else:  #문자이면 숫자로 입력 출력
#             print("숫자로 입력하세요!")


# num= inputNum("숫자입력")     #'input'은 문자 입력때 쓰임
# # num= int(num) int는 문자를 정수로 변환해줌
# print(num, type(num))

#--------------------------------------------------------------

#검색함수 (list와 code를 입력 받아서 list에서 code를 검색)
def search(list, code):
    for index, item in enumerate(list):
        if item['code']==code:
            return index
        
# 키 이름에는 code를 넣어야 code검색이 된다.
sale =[
    {'code':1, 'name':'냉장고', 'price':250, 'qnt':5},
    {'code':2, 'name':'세탁기', 'price':150, 'qnt':3},
]

index = search(sale,2)
if index==None:
    print("해당 데이터가 없습니다.")
else:
    print(sale[index])