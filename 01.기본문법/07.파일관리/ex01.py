file_name =  'data/juso.txt'

# 'a' 는 누적시키는거 'w'는 계속 새로 덮어 씌우는것.
# encoding='utf-8' 이거는 한글 텍스트가 안깨지게 하는거.
with open(file_name, 'a', encoding='utf-8') as file:  
    name='홍길동'
    phone='010-1010-1010'
    address='서울 강서구 화곡동'
    file.write(f"{name}, {phone}, {address}\n")

    name='심청이'
    phone='010-1010-1010'
    address='경기 광명시 광명동'
    file.write(f"{name}, {phone}, {address}\n")