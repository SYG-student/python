#할리스 서울 매장정보

import json
import os
import requests

#할리스매장 정보(매장이름, 주소, 전화번호)
def getAddress():
     with open('data/hollys.json', 'r', encoding='utf-8') as file:
          address= json.load(file)
          list=[]
          for add in address:
               data={'name':add['name'], 'address':add['address'], 'phone':add['phone']}
               list.append(data)
          return list
#주소를 입력받아서 위도(Y) 경도(X) 값을 구하는 함수
def getXY(query):
     url = f"https://dapi.kakao.com/v2/local/search/address.json?query={query}"
     headers = {'Authorization': 'KakaoAK 25819209bb0cd31fc88054c29b72a3a9'}
     res = requests.request(method='get', url=url, headers=headers)
     data = res.json()
     documents = data['documents']
     x = documents[0]['x']
     y = documents[0]['y']
     return x, y

if __name__=='__main__':
     list=getAddress()
     list_json=[]
     for add in list:
          name = add['name']
          phone = add['phone']
          address = add['address']
          address = address.split(' ')[:4]
          address = ' '.join(address)
          xy = getXY(address)
          x = xy[0]
          y = xy[1]
          #print(address, x, y, name, phone)
          data = {'name':name,'phone':phone,'address':address,'x':x,'y':y}
          list_json.append(data)

     with open('data/hollys_location.json', 'w', encoding='utf-8') as file:
          json.dump(list_json, file, indent='\t', ensure_ascii=False)