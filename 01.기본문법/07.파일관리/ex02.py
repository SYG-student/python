file_name = "data/juso.txt"


# 'r' 는 읽어오겠다. 라는 뜻.
with open (file_name, 'r', encoding='utf-8') as file:
    lines = file.readlines()  #readlines 는 전체 읽기, readline는 하나만 읽기
    #print(lines, type(lines), len(lines))
    for line in lines:
        #print(line, end='')
        items = line.split(",")
        print(f"이름:{items[0]}, 전화:{items[1]}, 주소:{items[2]}", end="")