/*테이블 생성*/
create table juso(seq integer primary key autoincrement, name char(20), address char(200));

/*테이블 삭제*/
drop table juso;

/*데이터(행)입력*/
insert into juso(name, address)values('홍길동', '인천 서구 경서동');
insert into juso(name, address)values('심청이', '경기도 광명시');

/*데이터 확인*/
select * from juso;

/*데이터(행)삭제*/
delete from juso where seq=2;

/*데이터수정*/
update juso set name='김길동', address= '서울 강남구 압구정동' where seq=1;


/*앞에만 % 붙이면 그 단어로 시작하는거, 뒤에 %를 붙이면 그 단어로 끝나는 것. %단어% 앞뒤로 붙이면 상관없이 검색*/
select * from juso where name like '%동%' order by name desc;
select * from juso order by address desc;

/*주소 오류났는지 확인*/