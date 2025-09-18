import tensorflow as tf
import numpy as np
from PIL import Image
from PyQt6 import QtWidgets, uic
from PyQt6.QtWidgets import QApplication, QMainWindow, QFileDialog, QMessageBox
from PyQt6.QtGui import QFont, QPixmap
import sys
import os

def center_widget(widget):
    """Căn giữa widget trên màn hình."""
    screen = QtWidgets.QApplication.primaryScreen().availableGeometry()
    x = (screen.width() - widget.width()) // 2
    y = (screen.height() - widget.height()) // 2
    widget.move(x, y)

# Lớp Welcome (giữ nguyên)
class Welcome(QMainWindow):
    def __init__(self):
        super(Welcome, self).__init__()
        ui_path = os.path.join(os.path.dirname(__file__), "trangchu.ui")
        uic.loadUi(ui_path, self)
        self.adjustSize()
        font = QFont()
        font.setFamily("Times New Roman")
        font.setPointSize(12)
        font.setBold(True)
        self.btntruycap.setFont(font)
        self.btntruycap.setStyleSheet("""
            QPushButton {
                background-color: #36f6ff;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: gray; 
            }
        """)
        self.btntruycap.clicked.connect(self.go_to_xyly)

    def go_to_xyly(self):
        widget.setCurrentWidget(xy_ly_form)
        widget.resize(1110, 620)
        center_widget(widget)

# Lớp xyly (đã chỉnh sửa)
class xyly(QMainWindow):
    def __init__(self):
        super(xyly, self).__init__()
        ui_path = os.path.join(os.path.dirname(__file__), "xuly.ui")
        uic.loadUi(ui_path, self)
        self.adjustSize()
        
        # Tải mô hình và danh sách lớp
        self.model = tf.keras.models.load_model("models/animal_classifier.h5")
        self.train_dir = "data/processed/animals10_split/train"
        self.classes = sorted(os.listdir(self.train_dir))
        self.current_image_path = None

        # Cấu hình font
        font = QFont()
        font.setFamily("Times New Roman")
        font.setPointSize(12)
        font.setBold(True)
        font1 = QFont()
        font1.setFamily("Times New Roman")
        font1.setPointSize(10)
        font1.setBold(True)
        font2 = QFont()
        font2.setFamily("Times New Roman")
        font2.setPointSize(11)
        font2.setBold(True)
        font3 = QFont()
        font3.setFamily("Times New Roman")
        font3.setPointSize(14)
        font3.setBold(True)
        self.txtnhandien.setFont(font)
        self.btnttcanhan.setFont(font2)
        self.bieudo.setFont(font3)
        self.output_2.setFont(font3)
        self.input_2.setFont(font3)
        self.btntailen.setFont(font2)
        self.btnnhandang.setFont(font2)
        self.btnxoa.setFont(font2)
        self.btncapnhat.setFont(font2)
        self.output.setFont(font3)  # Đặt font cho nhãn output

        # Style cho các nút
        self.btnttcanhan.setStyleSheet("""
            QPushButton {
                background-color: #B3E5FC;
                border-radius: 8%;
                border: 1px solid black;
            }
            QPushButton:hover {
                background-color: "#d3d3d3"; 
            }
        """)
        self.btncapnhat.setStyleSheet("""
            QPushButton {
                background-color: #B3E5FC;
                border-radius: 8%;
                border: 1px solid black;
            }
            QPushButton:hover {
                background-color: "#d3d3d3"; 
            }
        """)
        self.btnxoa.setStyleSheet("""
            QPushButton {
                background-color: #B3E5FC;
                border-radius: 8%;
                border: 1px solid black;
            }
            QPushButton:hover {
                background-color: "#d3d3d3"; 
            }
        """)
        self.btnnhandang.setStyleSheet("""
            QPushButton {
                background-color: #B3E5FC;
                border-radius:12%;
                border: 1px solid black;
            }
            QPushButton:hover {
                background-color: "#d3d3d3"; 
            }
        """)
        self.btntailen.setStyleSheet("""
            QPushButton {
                background-color: #B3E5FC;
                border-radius: 12%;
                border: 1px solid black;
            }
            QPushButton:hover {
                background-color: "#d3d3d3"; 
            }
        """)

        # Kết nối các nút
        self.btnttcanhan.clicked.connect(self.tt_canhan)
        self.btntailen.clicked.connect(self.upload_image)
        self.btncapnhat.clicked.connect(self.update_image)
        self.btnxoa.clicked.connect(self.delete_image)
        self.btnnhandang.clicked.connect(self.recognize_image)

    def upload_image(self):
        file_dialog = QFileDialog()
        file_path, _ = file_dialog.getOpenFileName(
            self, "Chọn ảnh", "", "Image Files (*.png *.jpg *.jpeg *.bmp)"
        )

        if file_path:
            self.current_image_path = file_path
            pixmap = QPixmap(file_path)
            pixmap = pixmap.scaled(self.input.size())
            self.input.setPixmap(pixmap)
            self.input.setScaledContents(True)
            self.output.setText("")  # Xóa kết quả cũ khi tải ảnh mới

    def update_image(self):
        file_dialog = QFileDialog()
        file_path, _ = file_dialog.getOpenFileName(
            self, "Chọn ảnh mới", "", "Image Files (*.png *.jpg *.jpeg *.bmp)"
        )

        if file_path:
            self.current_image_path = file_path
            pixmap = QPixmap(file_path)
            pixmap = pixmap.scaled(self.input.size())
            self.input.setPixmap(pixmap)
            self.input.setScaledContents(True)
            self.output.setText("")  # Xóa kết quả cũ khi cập nhật ảnh

    def delete_image(self):
        reply = QMessageBox.question(
            self,
            "Xác nhận xóa",
            "Bạn có chắc chắn muốn xóa ảnh này không?",
            QMessageBox.StandardButton.Ok | QMessageBox.StandardButton.Cancel
        )

        if reply == QMessageBox.StandardButton.Ok:
            self.input.clear()
            self.current_image_path = None
            self.output.setText("")  # Xóa kết quả khi xóa ảnh

    def recognize_image(self):
        if not self.current_image_path:
            QMessageBox.warning(self, "Lỗi", "Vui lòng tải lên một ảnh trước khi nhận diện!")
            return

        try:
            img = Image.open(self.current_image_path)
            img = img.resize((128, 128))
            img_array = np.array(img) / 255.0
            img_array = np.expand_dims(img_array, axis=0)

            predictions = self.model.predict(img_array)
            predicted_class = np.argmax(predictions[0])
            predicted_label = self.classes[predicted_class]

            self.output.setText(f"Kết quả nhận diện: {predicted_label}")  # Hiển thị trong nhãn output
        except Exception as e:
            QMessageBox.critical(self, "Lỗi", f"Không thể nhận diện ảnh: {str(e)}")

    def tt_canhan(self):
        widget.setCurrentWidget(tt_canhan_from)
        widget.resize(798, 604)
        center_widget(widget)

# Lớp ttcanhan (giữ nguyên)
class ttcanhan(QMainWindow):
    def __init__(self):
        super(ttcanhan, self).__init__()
        ui_path = os.path.join(os.path.dirname(__file__), "ttcanhan.ui")
        uic.loadUi(ui_path, self)
        self.adjustSize()
        font = QFont()
        font.setFamily("Times New Roman")
        font.setPointSize(12)
        font.setBold(True)
        font2 = QFont()
        font2.setFamily("Times New Roman")
        font2.setPointSize(11)
        font2.setBold(True)
        self.txtthongtincanhan.setFont(font)
        self.btntrolai.setFont(font2)
        self.label_4.setFont(font2)
        self.label_5.setFont(font2)
        self.label_6.setFont(font2)
        self.label_7.setFont(font2)
        self.label_9.setFont(font2)
        self.label_8.setFont(font2)
        self.btntrolai.setStyleSheet("""
            QPushButton {
                background-color: #B3E5FC;
                border-radius: 10%;
                border: 1px solid black;
            }
            QPushButton:hover {
                background-color: "#d3d3d3"; 
            }
        """)
        self.btntrolai.clicked.connect(self.go_to_xyly)

    def go_to_xyly(self):
        widget.setCurrentWidget(xy_ly_form)
        widget.resize(1110, 620)
        center_widget(widget)

# Xử lý ứng dụng
app = QApplication(sys.argv)
widget = QtWidgets.QStackedWidget()

Welcome_form = Welcome()
xy_ly_form = xyly()
tt_canhan_from = ttcanhan()

widget.addWidget(Welcome_form)
widget.addWidget(xy_ly_form)
widget.addWidget(tt_canhan_from)
widget.setCurrentWidget(Welcome_form)

widget.adjustSize()
widget.resize(780, 580)
center_widget(widget)

widget.show()
sys.exit(app.exec())
