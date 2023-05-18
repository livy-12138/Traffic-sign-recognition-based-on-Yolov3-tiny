from PyQt5 import QtCore, QtGui, QtWidgets
import os
from PyQt5.QtWidgets import *
import shutil
from detect_and_classfy import classfy as detect_main

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        Dialog.setObjectName("Dialog")
        Dialog.resize(1149, 672)
        self.label = QtWidgets.QLabel(Dialog)
        self.label.setGeometry(QtCore.QRect(60, 160, 481, 391))
        self.label.setStyleSheet("background-color: rgb(222, 222, 222);")
        self.label.setText("")
        self.label.setObjectName("label")
        self.label_3 = QtWidgets.QLabel(Dialog)
        self.label_3.setGeometry(QtCore.QRect(420, 40, 351, 71))
        self.label_3.setStyleSheet("font: 26pt \"黑体\";")
        self.label_3.setObjectName("label_3")
        self.pushButton = QtWidgets.QPushButton(Dialog)
        self.pushButton.setGeometry(QtCore.QRect(230, 590, 91, 41))
        self.pushButton.setObjectName("pushButton")
        self.pushButton_2 = QtWidgets.QPushButton(Dialog)
        self.pushButton_2.setGeometry(QtCore.QRect(820, 590, 91, 41))
        self.pushButton_2.setObjectName("pushButton_2")
        self.label_2 = QtWidgets.QLabel(Dialog)
        self.label_2.setGeometry(QtCore.QRect(610, 160, 481, 391))
        self.label_2.setStyleSheet("background-color: rgb(222, 222, 222);")
        self.label_2.setText("")
        self.label_2.setObjectName("label_2")

        self.retranslateUi(Dialog)
        QtCore.QMetaObject.connectSlotsByName(Dialog)

        self.pushButton.clicked.connect(self.openimage)
        self.pushButton_2.clicked.connect(self.detect_pic)

    def openimage(self):   #打开图片函数  用于图片选择
        for path in os.listdir('./input'):
            os.remove('./input/{}'.format(path))
        self.imgName, imgType = QFileDialog.getOpenFileName(None, "打开图片", "E:\yolov3-master\data\VOCdevkit\images\\test", "*.jpg;*.png;;All Files(*)")#选择图片，返回文件路径及类别
        print(self.imgName)#打印图片路径
        jpg = QtGui.QPixmap(self.imgName).scaled(self.label.width(), self.label.height())#调整图片大小
        self.label.setPixmap(jpg)#图片在label框中显示
    def detect_pic(self):
        filepath = "E:\yolov3-master\output"
        print("delete begin")
        if not os.path.exists(filepath):
            os.mkdir(filepath)
        else:
            shutil.rmtree(filepath)
            os.mkdir(filepath)
        print("file deleted")
        # source_file:源路径, target_ir:目标路径
        shutil.copyfile(self.imgName, './input/input.jpg')
        #os.rename('detect_pic/{}'.format(self.imgName.split('/')[-1]), 'detect_pic/pre.jpg')
        print("detect began")
        detect_main()
        print("detect complete")
        jpg2 = QtGui.QPixmap('output/exp/input.jpg').scaled(self.label_2.width(), self.label_2.height())#调整图片大小
        self.label_2.setPixmap(jpg2)#图片在label框中显示



    def retranslateUi(self, Dialog):
        _translate = QtCore.QCoreApplication.translate
        Dialog.setWindowTitle(_translate("Dialog", "Dialog"))
        self.label_3.setText(_translate("Dialog", "交通标志检测系统"))
        self.pushButton.setText(_translate("Dialog", "选择图片"))
        self.pushButton_2.setText(_translate("Dialog", "开始检测"))

if __name__ == '__main__':
    import sys
    app = QApplication(sys.argv)
    MainWindow = QMainWindow()
    ui = Ui_Dialog()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())
