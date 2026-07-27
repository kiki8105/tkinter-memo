""" from tkinter import *  # tkinter 모듈 전체 가져오기
from tkinter.filedialog import *  # 파일 대화상자 함수 가져오기

def new_file():  # 새파일 함수 정의
    text_area.delete(1.0, END)  # 텍스트 전체 삭제

def save_file():  # 저장 함수 정의
    f = askaveasfile(mode = "w", defaultextension = ".txt", filetypes = [('Text files', '.txt')])  # 저장 대화상자 열기
    text_save = str(text_area.get(1.0, END))  # 텍스트 내용 가져오기
    f.write(text_save)  # 파일에 쓰기
    f.close()  # 파일 닫기

def maker():  # 만든이 함수 정의
    help_view = Toplevel(window) # 따로 메시지창 띄우기용
    help_view.geometry("300x50")  # 팝업 창 크기 설정
    help_view.title("만든이")  # 팝업 창 제목 설정
    lb = Label(help_view, text = "강윤호가 만든 메모장입니다.")  # 안내 라벨 생성
    lb.pack()  # 라벨 배치


window = Tk() #창 생성
window.title("Notepad")  # 창 제목 설정
window.geometry("400x400")  # 창 크기 설정
window.resizable(True,True)  # 가로/세로 크기 조절 허용

menu = Menu(window)  # 메뉴바 생성
menu_1 = Menu(menu, tearoff=0)  # "파일" 하위 메뉴 생성
menu_1.add_command(label="새파일")  # 새파일 항목 추가(동작 미연결)
menu_1.add_command(label="저장")  # 저장 항목 추가(동작 미연결)
menu_1.add_separator()  # 구분선 추가
menu_1.add_command(label="종료", command=window.destroy)  # 종료 항목 추가, 클릭 시 창 닫기
menu.add_cascade(label="파일", menu=menu_1)  # 메뉴바에 "파일" 메뉴 등록

menu_2 = Menu(menu, tearoff=0)  # "만든이" 하위 메뉴 생성
menu_2.add_command(label="만든이")  # 만든이 항목 추가(동작 미연결)
menu.add_cascade(label="만든이", menu=menu_2)  # 메뉴바에 "만든이" 메뉴 등록

text_area = Text(window)  # 여러 줄 텍스트 입력창 생성
window.grid_rowconfigure(0, weight=1)  # 0행이 창 높이에 맞춰 늘어나도록 설정
window.grid_columnconfigure(0, weight=1)  # 0열이 창 너비에 맞춰 늘어나도록 설정
text_area.grid(sticky = N + E + S + W)  # 텍스트창을 상하좌우로 꽉 채워 배치

window.config(menu=menu)  # 창에 메뉴바 적용
window.mainloop()  # 이벤트 루프 시작(창 유지) """


# =============================================================================
# [신규 코드 - PyQt5 버전]
# 위 tkinter 코드와 동일한 기능/동작/UI(메뉴 구성, 창 제목 "Notepad", 창 크기 400x400,
# 창 크기 조절 가능, 텍스트 영역이 창 전체를 채움, "파일" 메뉴에 새파일/저장/구분선/종료,
# "만든이" 메뉴에 만든이 안내창 표시)를 그대로 재현합니다.
# 각 줄마다 어떤 동작을 하는지, 그리고 각 함수가 어떤 역할을 하는지 상세히 주석으로 설명합니다.
# =============================================================================

# sys 모듈: PyQt 애플리케이션을 실행할 때 커맨드라인 인자(sys.argv)를 QApplication에
# 전달하고, 프로그램 종료 코드를 운영체제로 반환(sys.exit)하기 위해 필요합니다.
import sys

# PyQt5.QtWidgets: 창(윈도우), 메뉴, 텍스트 입력창 등 화면에 보이는 GUI 위젯들을 모아둔 모듈입니다.
# - QApplication: PyQt 프로그램 전체를 관리하는 애플리케이션 객체(이벤트 루프 등을 담당). tkinter의 Tk()와 유사한 최상위 개념입니다.
# - QMainWindow: 메뉴바, 상태바 등을 기본 제공하는 메인 윈도우 클래스입니다. tkinter의 Tk() 창 역할을 합니다.
# - QTextEdit: 여러 줄 텍스트를 입력/편집할 수 있는 위젯입니다. tkinter의 Text 위젯과 동일한 역할입니다.
# - QLabel: 텍스트를 표시하는 위젯입니다. tkinter의 Label과 동일한 역할입니다.
# - QDialog: 별도의 보조 창(팝업 창)을 만들 때 사용하는 클래스입니다. tkinter의 Toplevel과 동일한 역할입니다.
# - QVBoxLayout: 위젯들을 세로로 배치하는 레이아웃 매니저입니다. 팝업 창 내부에 Label을 배치하는 데 사용합니다.
# - QFileDialog: 파일 저장/열기 대화상자를 띄우는 클래스입니다.
#   tkinter의 tkinter.filedialog.asksaveasfile(원본 코드의 askaveasfile)과 동일한 역할을 합니다.
# - QAction: 메뉴 항목(메뉴에 들어가는 "새파일", "저장" 같은 클릭 가능한 항목)을 표현하는 클래스입니다.
#   tkinter의 menu.add_command(label=...)로 만들어지는 메뉴 항목과 동일한 역할을 합니다.
#   (PyQt5에서 QAction은 QtGui가 아닌 QtWidgets 모듈에 포함되어 있습니다. QtGui로 옮겨진 것은 PyQt6부터입니다.)
from PyQt5.QtWidgets import (
    QApplication,
    QMainWindow,
    QTextEdit,
    QLabel,
    QDialog,
    QVBoxLayout,
    QFileDialog,
    QAction,
)


def new_file():
    """
    [새파일 기능]
    tkinter 버전의 new_file() 함수와 동일한 기능을 수행합니다.
    텍스트 영역(text_area)에 입력된 모든 내용을 지워서 새 메모를 작성할 수 있는 빈 상태로 만듭니다.
    """
    # QTextEdit.clear(): 텍스트 편집창의 모든 텍스트를 삭제합니다.
    # tkinter의 text_area.delete(1.0, END)와 동일한 동작(전체 내용 삭제)입니다.
    text_area.clear()


def save_file():
    """
    [저장 기능]
    tkinter 버전의 save_file() 함수와 동일한 기능을 수행합니다.
    "다른 이름으로 저장" 대화상자를 띄우고, 사용자가 파일 경로를 선택하면
    현재 텍스트 영역의 내용을 해당 파일에 .txt 형식으로 저장합니다.
    """
    # QFileDialog.getSaveFileName(): 저장 대화상자를 띄우고 사용자가 선택한 (파일경로, 선택한 필터) 튜플을 반환합니다.
    # - 첫 번째 인자(window): 이 대화상자의 부모 창
    # - 두 번째 인자: 대화상자 제목
    # - 세 번째 인자: 기본 파일 이름/경로(빈 문자열이면 기본 위치)
    # - 네 번째 인자: 파일 형식 필터. tkinter의 filetypes=[('Text files', '.txt')]와 동일한 의미입니다.
    file_path, _ = QFileDialog.getSaveFileName(
        window, "저장", "", "Text files (*.txt)"
    )

    # 사용자가 대화상자에서 "취소"를 누르면 file_path가 빈 문자열("")이 되므로,
    # 이 경우에는 저장 동작 없이 함수를 종료합니다. (tkinter 원본에는 이 처리가 없어 취소 시
    # f가 None이 되어 f.write 호출에서 오류가 발생했을 수 있는 부분을, 동일 기능을 유지하면서
    # 최소한으로 보완한 부분입니다.)
    if not file_path:
        return

    # QTextEdit.toPlainText(): 텍스트 편집창의 전체 내용을 문자열로 가져옵니다.
    # tkinter의 text_area.get(1.0, END)와 동일한 동작입니다.
    text_save = text_area.toPlainText()

    # 파이썬 표준 방식으로 파일을 쓰기 모드("w")로 엽니다.
    # tkinter 원본의 f = askaveasfile(mode="w", ...) 및 f.write/f.close와 동일하게
    # 텍스트를 파일에 기록한 뒤 with 구문을 통해 자동으로 파일을 닫아줍니다.
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(text_save)


def maker():
    """
    [만든이 기능]
    tkinter 버전의 maker() 함수와 동일한 기능을 수행합니다.
    "만든이" 메뉴를 클릭했을 때, 프로그램 제작자 정보를 보여주는 작은 별도 창(팝업)을 띄웁니다.
    """
    # QDialog(window): 부모 창(window)에 종속된 새 보조 창을 생성합니다.
    # tkinter의 help_view = Toplevel(window)와 동일한 역할입니다.
    help_view = QDialog(window)

    # setWindowTitle(): 보조 창의 제목 표시줄 문구를 설정합니다.
    # tkinter의 help_view.title("만든이")와 동일합니다.
    help_view.setWindowTitle("만든이")

    # setFixedSize(): 보조 창의 가로/세로 크기를 고정합니다.
    # tkinter의 help_view.geometry("300x50")과 동일하게 가로 300, 세로 50 크기로 지정합니다.
    help_view.setFixedSize(300, 50)

    # QLabel(text, parent): 안내 문구를 표시할 라벨 위젯을 생성합니다.
    # tkinter의 lb = Label(help_view, text="강윤호가 만든 메모장입니다.")와 동일합니다.
    lb = QLabel("강윤호가 만든 메모장입니다.", help_view)

    # QVBoxLayout(): 보조 창 내부에 위젯을 세로 방향으로 배치하는 레이아웃을 생성합니다.
    # tkinter의 lb.pack()이 위젯을 자동으로 배치해주는 것과 같은 역할을, PyQt에서는
    # 레이아웃 매니저(QVBoxLayout)에 위젯을 addWidget으로 추가하는 방식으로 수행합니다.
    layout = QVBoxLayout()
    layout.addWidget(lb)  # 라벨을 레이아웃에 추가하여 화면에 보이도록 합니다.
    help_view.setLayout(layout)  # 완성된 레이아웃을 보조 창에 적용합니다.

    # exec_(): 보조 창을 모달(부모 창을 조작하지 못하게 막는) 형태로 화면에 띄웁니다.
    # tkinter는 Toplevel 생성만으로 창이 바로 뜨지만, PyQt의 QDialog는 exec_()를 호출해야
    # 실제로 화면에 표시되고 이벤트를 처리합니다.
    help_view.exec_()


# QApplication(sys.argv): PyQt 프로그램을 실행하기 위한 애플리케이션 객체를 생성합니다.
# 모든 PyQt GUI 프로그램은 위젯을 만들기 전에 반드시 QApplication을 하나 생성해야 합니다.
# tkinter의 window = Tk()가 "창 생성"과 "애플리케이션 시작"을 동시에 담당했다면,
# PyQt에서는 QApplication(애플리케이션 관리)과 QMainWindow(창 생성)로 역할이 분리되어 있습니다.
app = QApplication(sys.argv)

# QMainWindow(): 메뉴바를 기본 지원하는 메인 윈도우(창)를 생성합니다.
# tkinter의 window = Tk() # 창 생성 과 동일한 역할입니다.
window = QMainWindow()

# setWindowTitle(): 창 제목 표시줄 문구를 설정합니다.
# tkinter의 window.title("Notepad")와 동일합니다.
window.setWindowTitle("Notepad")

# resize(): 창의 초기 가로/세로 크기를 지정합니다.
# tkinter의 window.geometry("400x400")과 동일하게 가로 400, 세로 400으로 설정합니다.
window.resize(400, 400)

# QMainWindow는 기본적으로 사용자가 마우스로 드래그하여 창 크기를 자유롭게 조절할 수 있으므로,
# tkinter의 window.resizable(True, True)(가로/세로 모두 크기 조절 가능)와 동일한 동작을 별도 설정 없이 만족합니다.

# menuBar(): 창에 기본으로 포함된 메뉴바 객체를 가져옵니다.
# tkinter의 menu = Menu(window)와 동일하게, 이후 여기에 하위 메뉴들을 추가합니다.
menu = window.menuBar()

# addMenu("파일"): 메뉴바에 "파일"이라는 이름의 상위(드롭다운) 메뉴를 추가하고, 그 메뉴 객체를 반환받습니다.
# tkinter의 menu_1 = Menu(menu, tearoff=0) 후 menu.add_cascade(label="파일", menu=menu_1)와 동일한 결과를 한 줄로 수행합니다.
menu_1 = menu.addMenu("파일")

# QAction("새파일", window): "새파일"이라는 이름의 클릭 가능한 메뉴 항목을 생성합니다.
# tkinter의 menu_1.add_command(label="새파일")과 동일합니다. (원본 코드는 command를 지정하지 않아
# 클릭해도 아무 동작이 없었으므로, 기능/동작을 그대로 유지하기 위해 여기서도 클릭 이벤트를 연결하지 않습니다.)
action_new = QAction("새파일", window)
menu_1.addAction(action_new)  # 생성한 메뉴 항목을 "파일" 메뉴에 추가합니다.

# "저장" 메뉴 항목 생성. tkinter의 menu_1.add_command(label="저장")과 동일하게,
# 원본 코드처럼 command 연결 없이 항목만 추가합니다(원본 기능 그대로 유지).
action_save = QAction("저장", window)
menu_1.addAction(action_save)

# addSeparator(): 메뉴 항목 사이에 구분선을 추가합니다.
# tkinter의 menu_1.add_separator()와 동일합니다.
menu_1.addSeparator()

# "종료" 메뉴 항목 생성 및 클릭 시 동작 연결.
# tkinter의 menu_1.add_command(label="종료", command=window.destroy)와 동일하게,
# 이 항목만은 원본에서도 실제로 창을 닫는 동작(window.destroy)이 연결되어 있었으므로
# PyQt에서도 동일하게 window.close(창 닫기)를 연결합니다.
action_exit = QAction("종료", window)
action_exit.triggered.connect(window.close)  # 메뉴 클릭 시 window.close() 함수가 호출되어 창이 닫힙니다.
menu_1.addAction(action_exit)

# addMenu("만든이"): 메뉴바에 "만든이"라는 이름의 상위 메뉴를 추가합니다.
# tkinter의 menu_2 = Menu(menu, tearoff=0) 후 menu.add_cascade(label="만든이", menu=menu_2)와 동일합니다.
menu_2 = menu.addMenu("만든이")

# "만든이" 하위 메뉴 항목 생성.
# tkinter의 menu_2.add_command(label="만든이")와 동일하게, 원본 코드에서도 이 항목에는 command가
# 연결되어 있지 않았습니다(즉, 원본에서는 이 메뉴를 눌러도 실제로 maker() 함수가 호출되지 않았습니다).
# 원본과 동일한 동작을 유지하기 위해 여기서도 클릭 이벤트를 연결하지 않습니다.
action_maker = QAction("만든이", window)
menu_2.addAction(action_maker)

# QTextEdit(window): 여러 줄 텍스트를 입력할 수 있는 텍스트 편집 위젯을 생성합니다.
# tkinter의 text_area = Text(window)와 동일합니다.
text_area = QTextEdit(window)

# setCentralWidget(): QMainWindow의 중앙 영역에 위젯을 배치하여 창 전체(메뉴바를 제외한 나머지 영역)를 채우도록 합니다.
# tkinter에서 window.grid_rowconfigure(0, weight=1), window.grid_columnconfigure(0, weight=1),
# text_area.grid(sticky=N+E+S+W)를 통해 text_area가 창 크기에 맞춰 늘어나도록 한 것과 동일한 효과를 냅니다.
# QMainWindow의 central widget은 기본적으로 창 크기 변화에 맞춰 자동으로 크기가 조절됩니다.
window.setCentralWidget(text_area)

# show(): 지금까지 구성한 창(메뉴, 텍스트 영역 포함)을 실제로 화면에 표시합니다.
# tkinter에서는 window.mainloop() 호출 시점에 창이 화면에 보이지만,
# PyQt에서는 show()로 창을 표시한 뒤, 아래의 app.exec_()로 이벤트 루프를 시작해야 합니다.
window.show()

# sys.exit(app.exec_()): 이벤트 루프를 시작하여 사용자의 클릭, 키 입력 등 이벤트를 계속 처리합니다.
# 창이 닫히면 exec_()가 종료 코드를 반환하고, sys.exit()로 프로그램을 종료합니다.
# tkinter의 window.mainloop()와 동일한 역할(프로그램이 종료될 때까지 계속 대기하며 이벤트 처리)을 합니다.
sys.exit(app.exec_())