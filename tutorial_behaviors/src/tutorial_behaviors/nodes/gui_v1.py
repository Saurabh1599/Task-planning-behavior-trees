# -*- coding: utf-8 -*-

# Form implementation generated from reading ui file 'gui_v1.ui'
#
# Created by: PyQt5 UI code generator 5.14.1
#
# WARNING! All changes made in this file will be lost!


from PyQt5 import QtCore, QtGui, QtWidgets
import websocket
import json
import subprocess
import os   

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(802, 494)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.robot1_comboBox = QtWidgets.QComboBox(self.centralwidget)
        self.robot1_comboBox.setGeometry(QtCore.QRect(80, 50, 251, 31))
        self.robot1_comboBox.setEditable(True)
        self.robot1_comboBox.setObjectName("robot1_comboBox")
        self.robot1_comboBox.addItem("")
        self.robot1_comboBox.addItem("")
        self.robot1_comboBox.addItem("")
        self.robot2_comboBox = QtWidgets.QComboBox(self.centralwidget)
        self.robot2_comboBox.setGeometry(QtCore.QRect(460, 50, 251, 31))
        self.robot2_comboBox.setEditable(True)
        self.robot2_comboBox.setObjectName("robot2_comboBox")
        self.robot2_comboBox.addItem("")
        self.robot2_comboBox.addItem("")
        self.robot2_comboBox.addItem("")
        self.listWidget = QtWidgets.QListWidget(self.centralwidget)
        self.listWidget.setGeometry(QtCore.QRect(80, 190, 256, 121))
        self.listWidget.setObjectName("listWidget")
        self.listWidget_2 = QtWidgets.QListWidget(self.centralwidget)
        self.listWidget_2.setGeometry(QtCore.QRect(460, 190, 256, 121))
        self.listWidget_2.setObjectName("listWidget_2")
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(130, 160, 161, 17))
        self.label.setObjectName("label")
        self.label_2 = QtWidgets.QLabel(self.centralwidget)
        self.label_2.setGeometry(QtCore.QRect(510, 160, 161, 17))
        self.label_2.setObjectName("label_2")
        self.label_3 = QtWidgets.QLabel(self.centralwidget)
        self.label_3.setGeometry(QtCore.QRect(130, 20, 151, 17))
        self.label_3.setObjectName("label_3")
        self.label_4 = QtWidgets.QLabel(self.centralwidget)
        self.label_4.setGeometry(QtCore.QRect(500, 20, 151, 17))
        self.label_4.setObjectName("label_4")
        self.startMission_pushButton = QtWidgets.QPushButton(self.centralwidget)
        self.startMission_pushButton.setGeometry(QtCore.QRect(80, 360, 151, 31))
        self.startMission_pushButton.setObjectName("startMission_pushButton")
        self.submit1_pushButton = QtWidgets.QPushButton(self.centralwidget)
        self.submit1_pushButton.setGeometry(QtCore.QRect(80, 100, 89, 25))
        self.submit1_pushButton.setObjectName("submit1_pushButton")
        self.submit2_pushButton_2 = QtWidgets.QPushButton(self.centralwidget)
        self.submit2_pushButton_2.setGeometry(QtCore.QRect(460, 100, 89, 25))
        self.submit2_pushButton_2.setObjectName("submit2_pushButton_2")
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 802, 22))
        self.menubar.setObjectName("menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.ws = websocket.WebSocket()
        self.ws.connect("ws://localhost:9090")

        self.submit1_pushButton.clicked.connect(self.submit1_clicked)
        self.submit2_pushButton_2.clicked.connect(self.submit2_clicked)
        self.startMission_pushButton.clicked.connect(self.start_mission_clicked)

        self.start_mission_process()

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Task assignment "))
        self.robot1_comboBox.setItemText(0, _translate("MainWindow", "Navigation"))
        self.robot1_comboBox.setItemText(1, _translate("MainWindow", "Visual inspection"))
        self.robot1_comboBox.setItemText(2, _translate("MainWindow", "Sensor data acquisition"))
        self.robot2_comboBox.setItemText(0, _translate("MainWindow", "Navigation"))
        self.robot2_comboBox.setItemText(1, _translate("MainWindow", "Visual inspection"))
        self.robot2_comboBox.setItemText(2, _translate("MainWindow", "Sensor data acquisition"))
        self.label.setText(_translate("MainWindow", "Robot 1 tasks list"))
        self.label_2.setText(_translate("MainWindow", "Robot 2 tasks list"))
        self.label_3.setText(_translate("MainWindow", "Select tasks: Robot 1"))
        self.label_4.setText(_translate("MainWindow", "Select tasks: Robot 2"))
        self.startMission_pushButton.setText(_translate("MainWindow", "Start Mission"))
        self.submit1_pushButton.setText(_translate("MainWindow", "Add task"))
        self.submit2_pushButton_2.setText(_translate("MainWindow", "Add task"))

    def submit1_clicked(self):
        selected_task = self.robot1_comboBox.currentText()
        self.listWidget.addItem(selected_task)

    def submit2_clicked(self):
        selected_task = self.robot2_comboBox.currentText()
        self.listWidget_2.addItem(selected_task)       

    def start_mission_clicked(self):
        robot1_tasks = []

        for i in range(self.listWidget.count()):
            robot1_tasks.append(self.listWidget.item(i).text())

        robot2_tasks = []

        for i in range(self.listWidget_2.count()):
            robot2_tasks.append(self.listWidget_2.item(i).text())

        mission_data = {
            "robot1": robot1_tasks,
            "robot2": robot2_tasks
        }

        self.send_to_ros(mission_data)

    def send_to_ros(self, mission_data):
        
        advertise_message = {
            "op": "advertise",
            "topic": "/mission_data",
            "type": "std_msgs/String"
        }

        self.ws.send(json.dumps(advertise_message))

        message = {
            "op": "publish",
            "topic": "/mission_data",
            "msg": {"data": json.dumps(mission_data)}
        }
        self.ws.send(json.dumps(message))

    def start_mission_process(self):
        mission_path = os.path.join(os.path.dirname(__file__), "mission.py")
        self.mission_process = subprocess.Popen(["python3", mission_path])

    def closeEvent(self, event):
        self.mission_process.terminate()
        event.accept()




if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())
