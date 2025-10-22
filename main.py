from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QGridLayout, QLabel, QPushButton, QLineEdit, QTextEdit
from PyQt5.QtGui import QPixmap
from PyQt5.QtCore import Qt
import sys
import os
import shutil

global window, window_width, window_height, window_title, central_widget, name_session
window_width, window_height, window_title = 800, 600, "NTTH"

class Main_Canvas(QWidget):
	global window
	def __init__(self):
		super().__init__()
		
		self.active_screen = "main_screen"
		
		self.main_screen()
		
	def main_screen(self):
		if self.active_screen == "main_screen":
			self.main_screen_layout = QGridLayout()
			self.main_screen_layout.setContentsMargins(0, 0, 0, 0)
			self.main_screen_layout.setSpacing(0)
			
			super().setLayout(self.main_screen_layout)
		
		elif self.active_screen == "info_screen":
			self.creators_label.deleteLater()
			self.back.deleteLater()
			
			self.active_screen = "main_screen"
		
		elif self.active_screen == "new_session_screen":
			self.new_session_name_label.deleteLater()
			self.new_session_parole_label.deleteLater()
			self.new_session_name_text.deleteLater()
			self.new_session_parole_text.deleteLater()
			self.start.deleteLater()
			self.back.deleteLater()
			
			self.active_screen = "main_screen"
		
		elif self.active_screen == "login_screen":
			self.login_name_label.deleteLater()
			self.login_parole_label.deleteLater()
			self.login_name_text.deleteLater()
			self.login_parole_text.deleteLater()
			self.start.deleteLater()
			self.back.deleteLater()
			
			self.active_screen = "main_screen"
		
		self.backgroung_label = QLabel()
		self.backgroung_label.setPixmap(QPixmap("background_main_screen.jpg"))
		
		self.new_session = QPushButton("Новый сеанс")
		self.new_session.clicked.connect(lambda: self.new_session_screen())
		
		self.login = QPushButton("Логин")
		self.login.clicked.connect(lambda: self.login_screen())
		
		self.information = QPushButton("Информация")
		self.information.clicked.connect(lambda: self.info_screen())
		
		self.exit = QPushButton("Выход")
		self.exit.clicked.connect(lambda: window.close())
		
		self.main_screen_layout.addWidget(self.backgroung_label, 0, 0, 100, 100)
		self.main_screen_layout.addWidget(self.new_session, 62, 44, 1, 14)
		self.main_screen_layout.addWidget(self.login, 68, 44, 1, 14)
		self.main_screen_layout.addWidget(self.information, 74, 44, 1, 14)
		self.main_screen_layout.addWidget(self.exit, 80, 44, 1, 14)
	
	def new_session_screen(self):
		self.active_screen = "new_session_screen"
		
		self.new_session.deleteLater()
		self.login.deleteLater()
		self.information.deleteLater()
		self.exit.deleteLater()
		
		self.new_session_name_label = QLabel("Имя пользователя:")
		self.new_session_name_label.setScaledContents(True)
		self.new_session_name_label.setAlignment(Qt.AlignCenter)
		self.new_session_name_label.setStyleSheet("color: white;")
		
		self.new_session_parole_label = QLabel("Пароль пользователя:")
		self.new_session_parole_label.setScaledContents(True)
		self.new_session_parole_label.setAlignment(Qt.AlignCenter)
		self.new_session_parole_label.setStyleSheet("color: white;")
		
		self.new_session_name_text = QLineEdit()
		
		self.new_session_parole_text = QLineEdit()
		
		self.start = QPushButton("Начать")
		self.start.clicked.connect(lambda: self.create_new_session())
		
		self.back = QPushButton("Назад")
		self.back.clicked.connect(lambda: self.main_screen())
		
		self.main_screen_layout.addWidget(self.new_session_name_label, 63, 40, 1, 22)
		self.main_screen_layout.addWidget(self.new_session_parole_label, 69, 40, 1, 22)
		self.main_screen_layout.addWidget(self.new_session_name_text, 65, 44, 1, 14)
		self.main_screen_layout.addWidget(self.new_session_parole_text, 71, 44, 1, 14)
		self.main_screen_layout.addWidget(self.start, 74, 44, 1, 14)
		self.main_screen_layout.addWidget(self.back, 76, 44, 1, 14)
	
	def login_screen(self):
		self.active_screen = "login_screen"
		
		self.new_session.deleteLater()
		self.login.deleteLater()
		self.information.deleteLater()
		self.exit.deleteLater()
		
		self.login_name_label = QLabel("Имя пользователя:")
		self.login_name_label.setScaledContents(True)
		self.login_name_label.setAlignment(Qt.AlignCenter)
		self.login_name_label.setStyleSheet("color: white;")
		
		self.login_parole_label = QLabel("Пароль пользователя:")
		self.login_parole_label.setScaledContents(True)
		self.login_parole_label.setAlignment(Qt.AlignCenter)
		self.login_parole_label.setStyleSheet("color: white;")
		
		self.login_name_text = QLineEdit()
		
		self.login_parole_text = QLineEdit()
		
		self.start = QPushButton("Начать")
		self.start.clicked.connect(lambda: self.load_session())
		
		self.back = QPushButton("Назад")
		self.back.clicked.connect(lambda: self.main_screen())
		
		self.main_screen_layout.addWidget(self.login_name_label, 63, 40, 1, 22)
		self.main_screen_layout.addWidget(self.login_parole_label, 69, 40, 1, 22)
		self.main_screen_layout.addWidget(self.login_name_text, 65, 44, 1, 14)
		self.main_screen_layout.addWidget(self.login_parole_text, 71, 44, 1, 14)
		self.main_screen_layout.addWidget(self.start, 74, 44, 1, 14)
		self.main_screen_layout.addWidget(self.back, 76, 44, 1, 14)
	
	def info_screen(self):
		self.active_screen = "info_screen"
		
		self.new_session.deleteLater()
		self.login.deleteLater()
		self.information.deleteLater()
		self.exit.deleteLater()
		
		self.creators_label = QLabel("Разработчики:\nРазуваева В.\nПокровский В.\nСимонов П.")
		self.creators_label.setScaledContents(True)
		self.creators_label.setAlignment(Qt.AlignCenter)
		self.creators_label.setStyleSheet("color: white;")
		
		self.back = QPushButton("Назад")
		self.back.clicked.connect(lambda: self.main_screen())
		
		self.main_screen_layout.addWidget(self.creators_label, 60, 44, 16, 14)
		self.main_screen_layout.addWidget(self.back, 79, 44, 1, 14)
	
	def create_new_session(self):
		global name_session
		for py in range (0, len(os.listdir()), 1):
			if os.listdir()[py] == self.new_session_name_text.text():
				self.new_session_name_label.setStyleSheet("color: red;")
				return
		
		os.mkdir(self.new_session_name_text.text())
		os.mkdir("%s/Tasks" % (self.new_session_name_text.text()))
		os.mkdir("%s/News" % (self.new_session_name_text.text()))
		
		shutil.copy(os.path.join("system", "system_information.txt"), os.path.join(self.new_session_name_text.text(), "system_information.txt"))
		
		for py in range(0, len(os.listdir("system/Tasks")), 1):
			shutil.copy(os.path.join("system/Tasks", os.listdir("system/Tasks")[py]), os.path.join("%s/Tasks" % (self.new_session_name_text.text()), os.listdir("system/Tasks")[py]))
		for py in range(0, len(os.listdir("system/News")), 1):
			shutil.copy(os.path.join("system/News", os.listdir("system/News")[py]), os.path.join("%s/News" % (self.new_session_name_text.text()), os.listdir("system/News")[py]))
		
		file = open("%s/system_information.txt" % (self.new_session_name_text.text()), "r")
		string = ""
		for line in file: string += line
		file.close()
		
		file = open("%s/system_information.txt" % (self.new_session_name_text.text()), "w")
		file.write("%s\n" % (self.new_session_parole_text.text()))
		file.write(string)
		file.close()
		
		name_session = self.new_session_name_text.text()
		start_game(self.new_session_name_text.text())
	
	def load_session(self):
		global name_session
		if self.login_name_text.text() == "system":
			self.login_name_label.setStyleSheet("color: red;")
			return
		
		flag = False
		for py in range(0, len(os.listdir()), 1):
			if os.listdir()[py] == self.login_name_text.text():
				flag = True
				
		self.login_name_label.setStyleSheet("color: white;")
		self.login_parole_label.setStyleSheet("color: white;")
		
		if flag:
			file = open("%s/system_information.txt" % (self.login_name_text.text()), "r")
			if self.login_parole_text.text() == file.readline()[:-1]:
				file.close()
				name_session = self.login_name_text.text()
				start_game(self.login_name_text.text())
			else:
				self.login_parole_label.setStyleSheet("color: red;")
				file.close()
				return
		else:
			self.login_name_label.setStyleSheet("color: red;")
			return

class Game_Canvas(QWidget):
	global window
	def __init__(self, login_name):
		super().__init__()
		
		self.login_name, self.text_label = login_name, ""
		
		self.game_screen_layout = QGridLayout()
		self.game_screen_layout.setContentsMargins(0, 0, 0, 0)
		self.game_screen_layout.setSpacing(0)
		
		super().setLayout(self.game_screen_layout)
		
		self.backgroung_label = QLabel()
		self.backgroung_label.setPixmap(QPixmap("background_game_screen.jpg"))
		
		self.news_but = QPushButton("Новости")
		self.news_but.clicked.connect(lambda: self.news_screen(0))
		
		self.work_but = QPushButton("Работа")
		self.work_but.clicked.connect(lambda: self.work_screen(0))
		
		self.exit_session = QPushButton("Выйти из сессии")
		self.exit_session.clicked.connect(lambda: start_main())
		
		self.game_screen_layout.addWidget(self.backgroung_label, 0, 0, 600, 800)
		self.game_screen_layout.addWidget(self.news_but, 30, 30, 25, 75)
		self.game_screen_layout.addWidget(self.work_but, 30, 120, 25, 75)
		self.game_screen_layout.addWidget(self.exit_session, 30, 645, 25, 125)
		
		self.check_progress()
		
		self.active_screen, self.active_page, self.next_but, self.back_but, self.array_button = "news_screen", 0, "", "", []
		
		self.news_screen(0)
	
	def news_screen(self, flag):
		if self.active_screen == "news_screen":
			if len(self.array_button) > 0:
				for py in range(0, len(self.array_button), 1): self.array_button[py].deleteLater()
			self.array_button = []
		elif self.active_screen == "work_screen":
			for py in range(0, len(self.array_button), 1): self.array_button[py].deleteLater()
			self.array_button = []
			
		if self.next_but != "":
			self.next_but.deleteLater()
			self.next_but = ""
		if self.back_but != "":
			self.back_but.deleteLater()
			self.back_but = ""
		
		self.active_screen, self.active_page = "news_screen", self.active_page + flag
		
		if len(self.news_progress) > 17:
			if self.active_page == 0:
				self.next_but = QPushButton("Вперёд")
				self.next_but.clicked.connect(lambda: self.news_screen(1))
				self.game_screen_layout.addWidget(self.next_but, 545, 30, 25, 165)
			elif self.active_page * 17 + 16 >= len(self.news_progress):
				self.back_but = QPushButton("Назад")
				self.back_but.clicked.connect(lambda: self.news_screen(-1))
				self.game_screen_layout.addWidget(self.back_but, 545, 30, 25, 165)
			else:
				self.next_but = QPushButton("Вперёд")
				self.next_but.clicked.connect(lambda: self.news_screen(1))
				self.game_screen_layout.addWidget(self.next_but, 545, 120, 25, 75)
				
				self.back_but = QPushButton("Назад")
				self.back_but.clicked.connect(lambda: self.news_screen(-1))
				self.game_screen_layout.addWidget(self.back_but, 545, 30, 25, 75)
			
			for py in range(0, 16, 1):
				if self.active_page*16+py == len(self.news_progress): break
				self.array_button.append(Button(0, self.news_progress[self.active_page*16+py]))
				self.game_screen_layout.addWidget(self.array_button[-1], 65+30*py, 30, 25, 165)
		else:
			for py in range(0, len(self.news_progress), 1):
				self.array_button.append(Button(0, self.news_progress[py]))
				self.game_screen_layout.addWidget(self.array_button[-1], 65+30*py, 30, 25, 165)
		
	def work_screen(self, flag):
		for py in range(0, len(self.array_button), 1): self.array_button[py].deleteLater()
		self.array_button = []
		
		if self.next_but != "":
			self.next_but.deleteLater()
			self.next_but = ""
		if self.back_but != "":
			self.back_but.deleteLater()
			self.back_but = ""
		
		self.active_screen = "work_screen"
		
		if len(self.work_progress) > 17:
			if self.active_page == 0:
				self.next_but = QPushButton("Вперёд")
				self.next_but.clicked.connect(lambda: self.news_screen(1))
				self.game_screen_layout.addWidget(self.next_but, 545, 30, 25, 165)
			elif self.active_page * 17 + 16 >= len(self.work_progress):
				self.back_but = QPushButton("Назад")
				self.back_but.clicked.connect(lambda: self.news_screen(-1))
				self.game_screen_layout.addWidget(self.back_but, 545, 30, 25, 165)
			else:
				self.next_but = QPushButton("Вперёд")
				self.next_but.clicked.connect(lambda: self.news_screen(1))
				self.game_screen_layout.addWidget(self.next_but, 545, 120, 25, 75)
				
				self.back_but = QPushButton("Назад")
				self.back_but.clicked.connect(lambda: self.news_screen(-1))
				self.game_screen_layout.addWidget(self.back_but, 545, 30, 25, 75)
			
			for py in range(0, 16, 1):
				if self.active_page*16+py == len(self.work_progress): break
				self.array_button.append(Button(0, self.work_progress[self.active_page*16+py]))
				self.game_screen_layout.addWidget(self.array_button[-1], 65+30*py, 30, 25, 165)
		else:
			for py in range(0, len(self.work_progress), 1):
				self.array_button.append(Button(1, self.work_progress[py]))
				self.game_screen_layout.addWidget(self.array_button[-1], 65+30*py, 30, 25, 165)
	
	def check_progress(self):
		self.news_progress, self.work_progress = [], []
		
		file = open("%s/system_information.txt" % (self.login_name), "r")
		
		file.readline()
		
		for line in file:
			if (line.split()[2] == "finished") or (line.split()[2] == "started"):
				self.news_progress.append(line.split()[1].replace("_", " "))
				self.work_progress.append(line.split()[0].replace("_", " "))
			else:
				break
		file.close()
	
	def paint(self, flag, name_but): # <---------------------------------------------------------- Отрисовка при нажатии на кнопку
		if flag:
			file = open("%s/Tasks/%s.txt" % (self.login_name, name_but.replace(" ", "_")))
			string = ""
			for line in file: string += line
			file.close()
		else:
			file = open("%s/News/%s.txt" % (self.login_name, name_but.replace(" ", "_")))
			string = ""
			for line in file: string += line
			file.close()
		if self.text_label != "": self.text_label.deleteLater()
		self.text_label = ""
		
		self.text_label = QLabel(string)
		self.text_label.setStyleSheet("color: white;")
		self.text_label.setWordWrap(True)
		self.game_screen_layout.addWidget(self.text_label, 70, 210, 500, 550)

class Button(QPushButton):
	global central_widget
	def __init__(self, flag, text_but):
		super().__init__()
		
		self.text_but = text_but
		
		super().setText(self.text_but)
		super().clicked.connect(lambda: central_widget.paint(flag, self.text_but))

def start_game(login_name):
	global window, central_widget
	central_widget = Game_Canvas(login_name)
	window.setCentralWidget(central_widget)
	
def start_main():
	global window, central_widget
	central_widget = Main_Canvas()
	window.setCentralWidget(central_widget)
	
if __name__ == "__main__":
	app = QApplication([])
	
	window = QMainWindow()
	
	window.setGeometry(0, 0, window_width, window_height)
	window.setFixedSize(window_width, window_height)
	window.setWindowTitle(window_title)
	
	central_widget = Main_Canvas()
	window.setCentralWidget(central_widget)
	
	window.show()
	
	sys.exit(app.exec_())
