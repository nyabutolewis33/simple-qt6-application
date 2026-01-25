import sys
# Fixed capitalization: PyQt6 and QtWidgets
from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QMessageBox
from PyQt6.QtCore import Qt       

# Fixed capitalization: QWidget
class Loginpage(QWidget):       
    def __init__(self):       
        super().__init__()       
        self.initUI()       
        
    def initUI(self):       
        self.setWindowTitle('Login Page')       
        
        self.layout = QVBoxLayout()       
        
        self.label_username = QLabel('Username:')       
        self.layout.addWidget(self.label_username)       
        
        self.input_username = QLineEdit()       
        self.layout.addWidget(self.input_username)       
        
        self.label_password = QLabel('Password:')       
        self.layout.addWidget(self.label_password)       
        
        self.input_password = QLineEdit()       
        self.input_password.setEchoMode(QLineEdit.EchoMode.Password)       
        self.layout.addWidget(self.input_password)       
        
        self.button_login = QPushButton('Login')       
        self.button_login.clicked.connect(self.handle_login)       
        self.layout.addWidget(self.button_login)       
        
        self.setLayout(self.layout)       
        # self.show() is usually called outside the class, 
        # but keeping it here works fine.
        
    def handle_login(self):       
        username = self.input_username.text()       
        password = self.input_password.text()       
        
        if username == 'admin' and password == 'password':       
            QMessageBox.information(self, 'Success', 'Login successful!')       
        else:       
            QMessageBox.warning(self, 'Error', 'Invalid username or password.')

if __name__ == '__main__':       
    app = QApplication(sys.argv)       
    login_page = Loginpage()
    login_page.show() # Standard practice to show it here
    sys.exit(app.exec())