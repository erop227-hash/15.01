from tkinter import *
from PIL import Image, ImageTk

def show_image(filename, title):
    new_window = Toplevel(root)
    new_window.title(title)
    img = Image.open(filename).resize((800, 600))
    photo = ImageTk.PhotoImage(img)
    label = Label(new_window, image=photo)
    label.image = photo
    label.pack()

def show_text(text, title):
    new_window = Toplevel(root)
    new_window.title(title)
    label = Label(new_window, text=text, wraplength=600, justify=LEFT, font=('Arial', 10))
    label.pack(padx=30, pady=30)

def jpegcam(): show_image('cam.jpg', "Камера - Изображение")
def jpegmk(): show_image('mk.jpg', "Микроконтроллер - Изображение")
def jpegdat(): show_image('dat.jpg', "Датчик движения - Изображение")
def jpegter(): show_image('ter.jpg', "Термостат - Изображение")
def xarcam(): show_text("Камера\n\nРазрешение: 4K Ultra HD\nСенсор: CMOS 1/2.8\"\nУгол обзора: 120°\nНочное видение: 30м\nЗапись: MicroSD до 256GB\nПодключение: Wi-Fi, Ethernet", "Камера - Характеристики")
def xarmk(): show_text("Микроконтроллер\n\nПроцессор: ARM Cortex-M4\nТактовая частота: 180 МГц\nПамять: 1MB Flash, 256KB RAM\nИнтерфейсы: USB, UART, SPI, I2C\nНапряжение: 3.3В\nРабочая температура: -40°C до +85°C", "Микроконтроллер - Характеристики")
def xardat(): show_text("Датчик движения\n\nТип: PIR-сенсор\nДальность: 10 метров\nУгол обнаружения: 110°\nЗадержка: 5-200 секунд\nНапряжение: 5-12В DC\nПотребление: <1мА в режиме ожидания", "Датчик движения - Характеристики")
def xarter(): show_text("Термостат\n\nДиапазон температур: 5°C - 35°C\nТочность: ±0.5°C\nДисплей: LCD с подсветкой\nУправление: сенсорное\nПрограммирование: 7 дней/24 часа\nЭнергопотребление: 2Вт", "Термостат - Характеристики")

def funcam1(): show_text("ФУНКЦИИ ОБЫЧНОЙ КАМЕРЫ\n\n• Видеонаблюдение в реальном времени\n• Запись по движению\n• Обнаружение лиц\n• Отправка уведомлений\n• Хранение в облаке\n• Удаленный доступ через смартфон\n• Автоматическое включение ИК-подсветки", "Обычная камера - Функции")
def funcam2(): show_text("ФУНКЦИИ ИК-КАМЕРЫ\n\n• Тепловизионная съемка\n• Измерение температуры объектов\n• Обнаружение перегрева оборудования\n• Работа в полной темноте\n• Мониторинг энергоэффективности\n• Обнаружение утечек тепла\n• Контроль технологических процессов", "Инфракрасная камера - Функции")
def funmk1(): show_text("ФУНКЦИИ ARDUINO\n\n• Управление реле и двигателями\n• Сбор данных с датчиков\n• Создание прототипов IoT\n• Работа с дисплеями\n• Управление светодиодами\n• Взаимодействие по Bluetooth\n• Автоматизация умного дома", "Arduino - Функции")
def funmk2(): show_text("ФУНКЦИИ ESP\n\n• Подключение к Wi-Fi сетям\n• Управление через веб-интерфейс\n• Работа с облачными сервисами\n• Создание точек доступа\n• OTA-обновления прошивки\n• Работа в режиме глубокого сна\n• Взаимодействие с MQTT", "ESP - Функции")
def fundat1(): show_text("ФУНКЦИИ ИК-ДАТЧИКА\n\n• Обнаружение движения людей\n• Автоматическое включение света\n• Охранная сигнализация\n• Энергосбережение\n• Контроль присутствия\n• Интеграция с умным домом\n• Настройка чувствительности", "Инфракрасный датчик - Функции")
def fundat2(): show_text("ФУНКЦИИ УЛЬТРАЗВУКОВОГО ДАТЧИКА\n\n• Измерение расстояния\n• Обнаружение препятствий\n• Навигация роботов\n• Контроль уровня жидкости\n• Парковочные системы\n• Бесконтактные выключатели\n• Системы подсчета объектов", "Ультразвуковой датчик - Функции")
def funter1(): show_text("ФУНКЦИИ ЭЛЕКТРОННОГО ТЕРМОСТАТА\n\n• Программирование расписания\n• Удаленное управление\n• Анализ энергопотребления\n• Геозона\n• Голосовое управление\n• Адаптивное обучение\n• Отчеты и статистика", "Электронный термостат - Функции")
def funter2(): show_text("ФУНКЦИИ МЕХАНИЧЕСКОГО ТЕРМОСТАТА\n\n• Простая ручная настройка\n• Надежность и долговечность\n• Работа без электричества\n• Биметаллический регулятор\n• Механическая память\n• Защита от замерзания\n• Экономия энергии", "Механический термостат - Функции")

root = Tk()
root.title("Система управления устройствами")
root.geometry("600x400")

mainmenu = Menu(root)
root.config(menu=mainmenu)

filemenu = Menu(mainmenu, tearoff=0)
filemenu.add_command(label="Сохранить...")
filemenu.add_command(label="Выход", command=root.quit)

jpegmenu = Menu(mainmenu, tearoff=0)
jpegmenu.add_command(label="Камера", command=jpegcam)
jpegmenu.add_command(label="Микроконтроллер", command=jpegmk)
jpegmenu.add_command(label="Датчик движения", command=jpegdat)
jpegmenu.add_command(label="Термостат", command=jpegter)

xarmenu = Menu(mainmenu, tearoff=0)
xarmenu.add_command(label="Камера", command=xarcam)
xarmenu.add_command(label="Микроконтроллер", command=xarmk)
xarmenu.add_command(label="Датчик движения", command=xardat)
xarmenu.add_command(label="Термостат", command=xarter)

funmenu = Menu(mainmenu, tearoff=0)
funmenu2 = Menu(funmenu, tearoff=0)
funmenu2.add_command(label="Обычная камера", command=funcam1)
funmenu2.add_command(label="Инфракрасная камера", command=funcam2)
funmenu.add_cascade(label="Камера", menu=funmenu2)
funmenu3 = Menu(funmenu, tearoff=0)
funmenu3.add_command(label="Arduino", command=funmk1)
funmenu3.add_command(label="ESP", command=funmk2)
funmenu.add_cascade(label="Микроконтроллер", menu=funmenu3)
funmenu4 = Menu(funmenu, tearoff=0)
funmenu4.add_command(label="Инфракрасный", command=fundat1)
funmenu4.add_command(label="Ультразвуковой", command=fundat2)
funmenu.add_cascade(label="Датчик движения", menu=funmenu4)
funmenu5 = Menu(funmenu, tearoff=0)
funmenu5.add_command(label="Электронный", command=funter1)
funmenu5.add_command(label="Механический", command=funter2)
funmenu.add_cascade(label="Термостат", menu=funmenu5)

mainmenu.add_cascade(label="Файл", menu=filemenu)
mainmenu.add_cascade(label="Изображение", menu=jpegmenu)
mainmenu.add_cascade(label="Характеристики", menu=xarmenu)
mainmenu.add_cascade(label="Функции", menu=funmenu)

Label(root, text="", font=('Arial', 16, 'bold')).pack(pady=20)
Label(root, text="", font=('Arial', 11)).pack(pady=20)
Label(root, text="", font=('Arial', 10)).pack()

root.mainloop()