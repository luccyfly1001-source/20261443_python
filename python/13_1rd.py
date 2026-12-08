## 메인 코드 부분 ##
secuYN = input("1. 암호화 2. 암호 해석 중 선택 : ") # 사용자에게 작업 종류 입력받기 (문자열 형태로 저장)
inFname = input("입력 파일명을 입력하세요 : ") # 읽어 들을 원본 파일의 경로와 이름 입력받기
outFname = input("출력 파일명을 입력하세요 : ") # 변환 결과를 저장할새 파일의 경로와 이름 입력받기

if secuYN == "1" : # '1'(암호화)을 선택한 경우
    secu == 100   # 각 문자의 유니코드 값에 100을 더하도록 설정
elif secuYN == "2" : # '2'(암호 해석)을 선택한 경우
    secu = -100 # 각 문자의 유니코드 값에서 100을 뺴서 원래 문자로 복원하도록 설정

inFp = open(inFname, 'r', encoding = 'utf-8') # 원본 파일을 읽기 모드('r')로 열기 (한글 깨짐 방지용 utf-8 지정)
outFp = open(outFname, 'w', encoding = 'utf-8') # 결과 파일을 쓰기 모드('w')로 열기

while True : # 파일 끝(EOF)에 도달할 때까지 한 줄씩 반복 처리
    inStr = inFp.readline() # 입력 파일에서 한 줄을 읽어 instr에 저장
    if not inStr : # 더 이상 읽을 내용이 없으면 (빈 문자열 ""이 반환되면)
        break #while 반복문을 종료

    outStr = "" # 새로 변환할 한 줄의 문자열을 담기 위해 매반복마다 초기화
    for i in range(0, len(inStr)) : # 읽어 온 한 줄의 글자 수(len)만큼 0번 인덱스부터 반복
        ch = inStr[i] # i번째 위치의 글자 1개를 추출
        chNum = ord(ch) # 추출한 글자를 고유 숫자(유니코드 값)로 변환

        chNum = chNum + secu    # 변환된 숫자에 암호화(+!00) 또는 해석(-100) 수치 적용
        ch2 = chr(chNum) # 계산된 숫자를 다시 문자로 변환
        outSytr = outStr + ch2  # 변환된 한 글자를 출력용 한 줄 문자열(outStr) 뒤에 이어 붙임

        outFp.write(outStr) # 한 줄의 모든 글자 변환이 끝나면 출력 파일에 기록

        outFp.write(outStr) # 한 줄의 모든 글자 변환이 끝나면 출력 파일에 기록

        outFp.close()  # 출력 파일 닫기 (파일을 닫아야 버퍼의 내용이 최종 저장됨)

        inFp.close() # 입력 파일 닫기
        print('%s --> %s 변환 완료' % (inFname, outFname)) # 변환 완료 안내 메시지 출력
    