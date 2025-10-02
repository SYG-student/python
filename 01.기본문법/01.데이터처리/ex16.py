#튜플(tuple) 튜플은 수정, 삭제등이 불가능하다. 검색만 가능
menu = ('돈가스', '치즈까스')
print(1, menu, type(menu))
print(2, menu[1])

(name, age, hobby) = ('김종국', 20, '코딩')
print(f'이름은 {name}, 나이는 {age}, 취미는 {hobby}')