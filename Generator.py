from  PyQt5.QtWidgets import QApplication, QMainWindow # Головні компоненти вікна
from ui import Ui_MainWindow # Наш готовий дизайн
import random # Для випадкового вибору

class Widget(QMainWindow):
    def __init__(self):
        super().__init__() # Запускаємо батьківький клас

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self) # Малюємо інтерфейс на вікні

        # Коли натиснуть кнопку - запускаємо функцію generate
        self.ui.btn_generate.clicked.connect(self.generate)

    def generate(self):

        sing ='' # Тут збиратимемо символи для паролю

        if self.ui.cb_alphabet.isChecked(): # Галочка літери?
            sing = 'abcdefghijklmnopqrstuxyw'

        if self.ui.cb_numbers.isChecked(): # Галочка цифри?

            sing +='0123456789'

        if len(sing) == 0: # Нічого не вибрано - повідомляємо і виходимо

            self.ui.result.setText("Ви не обрали опцію")
            return
        result =''
        numbers = random.randint(5,10) # Довжина паролю: від 5 до 10

        for i in range(numbers):
             result += random.choice(sing)# Додаємо видпадковий символ

        self.ui.result.setText(result) # Виводимо пароль на екран

app = QApplication([]) # Запускає програму
ex = Widget() # Створюємо вікно
ex.show() # Показуємо його 
app.exec() # Чекаємо на