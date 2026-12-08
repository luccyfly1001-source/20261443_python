# Python 3.10 이상 / VS Code에서 실행 / tkinter는 파이썬에 기본 포함 (pip 설치 불필요)  # 실행 환경 안내 [전역]
import tkinter as tk  # tkinter 모듈 불러오기 [전역]
from tkinter import messagebox  # messagebox 모듈 불러오기 [전역]

MAX_TASKS = 10  # 최대 할 일 개수 설정 [전역]
MAX_LENGTH = 20  # 할 일 최대 글자 수 설정 [전역]
tasks = []  # 할 일 리스트 생성 [전역]
done = []  # 완료 여부 리스트 생성 [전역]

def clean_text(text):  # 앞뒤 공백 제거 함수 정의 [전역]
    return text.strip()  # [clean_text] 양쪽 공백 제거 후 반환

def add_task():  # 할 일 추가 함수 정의 [전역]
    text = clean_text(entry.get())  # [add_task] 입력값 가져와 공백 제거
    if text == "":  # [add_task] 빈 입력 확인
        messagebox.showwarning("경고", "할 일을 입력하세요.")  # [add_task] 경고창 표시
        return  # [add_task] 함수 종료
    if len(text) > MAX_LENGTH:  # [add_task] 최대 글자 수 초과 확인
        messagebox.showinfo("알림", f"할 일은 {MAX_LENGTH}자 이내로 입력하세요.")  # [add_task] 알림창 표시
        return  # [add_task] 함수 종료
    if len(tasks) >= MAX_TASKS:  # [add_task] 최대 개수 도달 확인
        messagebox.showinfo("알림", f"할 일은 최대 {MAX_TASKS}개까지 가능합니다.")  # [add_task] 알림창 표시
        return  # [add_task] 함수 종료
    if text in tasks:  # [add_task] 중복 항목 확인
        messagebox.showinfo("알림", "이미 같은 할 일이 있습니다.")  # [add_task] 알림창 표시
        return  # [add_task] 함수 종료
    tasks.append(text)  # [add_task] 할 일 추가
    done.append(False)  # [add_task] 미완료 상태 추가
    entry.delete(0, tk.END)  # [add_task] 입력창 비우기
    refresh_list()  # [add_task] 목록 갱신

def toggle_done():  # 완료 상태 반전 함수 정의 [전역]
    selected = listbox.curselection()  # [toggle_done] 선택 항목 인덱스 가져오기
    if not selected:  # [toggle_done] 미선택 확인
        messagebox.showwarning("경고", "완료할 항목을 선택하세요.")  # [toggle_done] 경고창 표시
        return  # [toggle_done] 함수 종료
    index = selected[0]  # [toggle_done] 선택 위치 저장
    done[index] = not done[index]  # [toggle_done] 완료 상태 반전
    refresh_list()  # [toggle_done] 목록 갱신

def delete_task():  # 항목 삭제 함수 정의 [전역]
    selected = listbox.curselection()  # [delete_task] 선택 항목 인덱스 가져오기
    if not selected:  # [delete_task] 미선택 확인
        messagebox.showwarning("경고", "삭제할 항목을 선택하세요.")  # [delete_task] 경고창 표시
        return  # [delete_task] 함수 종료
    index = selected[0]  # [delete_task] 선택 위치 저장
    del tasks[index]  # [delete_task] 할 일 삭제
    del done[index]  # [delete_task] 완료 상태 삭제
    refresh_list()  # [delete_task] 목록 갱신

def clear_done():  # 완료 항목 일괄 삭제 함수 정의 [전역]
    i = len(tasks) - 1  # [clear_done] 마지막 인덱스 초기화
    while i >= 0:  # [clear_done] 역순 반복 시작
        if done[i]:  # [clear_done] 완료 여부 확인
            del tasks[i]  # [clear_done] 완료된 할 일 삭제
            del done[i]  # [clear_done] 완료된 상태 삭제
        i -= 1  # [clear_done] 인덱스 1 감소
    refresh_list()  # [clear_done] 목록 갱신

def count_done():  # 완료 개수 반환 함수 정의 [전역]
    return done.count(True)  # [count_done] True 개수 반환

def count_pending():  # 미완료 개수 반환 함수 정의 [전역]
    return len(tasks) - count_done()  # [count_pending] 미완료 개수 계산 후 반환

def refresh_list():  # 목록 및 상태 갱신 함수 정의 [전역]
    listbox.delete(0, tk.END)  # [refresh_list] 리스트박스 초기화
    done_count = count_done()  # [refresh_list] 완료 개수 저장
    for i, task in enumerate(tasks):  # [refresh_list] 할 일 순회
        mark = "[V]" if done[i] else "[ ]"  # [refresh_list] 완료 표시 기호 결정
        listbox.insert(tk.END, f"{mark} {task}")  # [refresh_list] 리스트박스에 항목 추가
    rate = done_count / len(tasks) * 100 if tasks else 0  # [refresh_list] 달성률 계산
    status.config(text=f"전체 {len(tasks)}개 / 완료 {done_count}개 / 미완료 {count_pending()}개 / 달성률 {rate:.0f}%")  # [refresh_list] 상태 텍스트 갱신

root = tk.Tk()  # 메인 창 생성 [전역]
root.title("할 일 관리 프로그램")  # 창 제목 설정 [전역]
root.geometry("380x440")  # 창 크기 설정 [전역]

title_label = tk.Label(root, text="할 일 목록", font=("맑은 고딕", 14, "bold"))  # 제목 라벨 생성 [전역]
title_label.pack(pady=8)  # 제목 라벨 배치 [전역]

entry = tk.Entry(root, width=30, font=("맑은 고딕", 11))  # 입력창 생성 [전역]
entry.pack(pady=4)  # 입력창 배치 [전역]
entry.bind("<Return>", lambda event: add_task())  # 엔터키 이벤트 연결 [전역]

button_frame = tk.Frame(root)  # 버튼 프레임 생성 [전역]
button_frame.pack(pady=4)  # 버튼 프레임 배치 [전역]

tk.Button(button_frame, text="추가", width=8, command=add_task).grid(row=0, column=0, padx=3)  # 추가 버튼 배치 [전역]
tk.Button(button_frame, text="완료 표시", width=8, command=toggle_done).grid(row=0, column=1, padx=3)  # 완료 표시 버튼 배치 [전역]
tk.Button(button_frame, text="삭제", width=8, command=delete_task).grid(row=0, column=2, padx=3)  # 삭제 버튼 배치 [전역]
tk.Button(button_frame, text="완료 항목 지우기", width=18, command=clear_done).grid(row=1, column=0, columnspan=3, pady=4)  # 완료 항목 지우기 버튼 배치 [전역]

listbox = tk.Listbox(root, width=40, height=12, font=("맑은 고딕", 11))  # 리스트박스 생성 [전역]
listbox.pack(pady=6)  # 리스트박스 배치 [전역]

status = tk.Label(root, text="", font=("맑은 고딕", 10))  # 상태 라벨 생성 [전역]
status.pack(pady=4)  # 상태 라벨 배치 [전역]

refresh_list()  # 초기 목록 갱신 [전역]
root.mainloop()  # GUI 이벤트 루프 실행 [전역]
