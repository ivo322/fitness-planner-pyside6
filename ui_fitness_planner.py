# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'fitness_planner.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QCheckBox, QFrame,
    QGroupBox, QHBoxLayout, QHeaderView, QLabel,
    QLineEdit, QMainWindow, QProgressBar, QPushButton,
    QSizePolicy, QSpacerItem, QSpinBox, QTableWidget,
    QTableWidgetItem, QVBoxLayout, QWidget)

class Ui_FitnessPlannerWindow(object):
    def setupUi(self, FitnessPlannerWindow):
        if not FitnessPlannerWindow.objectName():
            FitnessPlannerWindow.setObjectName(u"FitnessPlannerWindow")
        FitnessPlannerWindow.resize(800, 860)
        FitnessPlannerWindow.setMinimumSize(QSize(800, 600))
        FitnessPlannerWindow.setStyleSheet(u"QMainWindow { background-color: #eef4f3; }")
        self.centralwidget = QWidget(FitnessPlannerWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.mainLayout = QVBoxLayout(self.centralwidget)
        self.mainLayout.setSpacing(14)
        self.mainLayout.setObjectName(u"mainLayout")
        self.mainLayout.setContentsMargins(22, 20, 22, 18)
        self.headerFrame = QFrame(self.centralwidget)
        self.headerFrame.setObjectName(u"headerFrame")
        self.headerFrame.setStyleSheet(u"QFrame#headerFrame { background-color: #294b50; border-radius: 14px; }")
        self.headerLayout = QVBoxLayout(self.headerFrame)
        self.headerLayout.setObjectName(u"headerLayout")
        self.headerLayout.setContentsMargins(20, 15, 20, 15)
        self.titleLabel = QLabel(self.headerFrame)
        self.titleLabel.setObjectName(u"titleLabel")
        self.titleLabel.setStyleSheet(u"QLabel { color: #f2fbf9; font-size: 25px; font-weight: 700; background: transparent; }")

        self.headerLayout.addWidget(self.titleLabel)


        self.mainLayout.addWidget(self.headerFrame)

        self.addGroup = QGroupBox(self.centralwidget)
        self.addGroup.setObjectName(u"addGroup")
        self.addGroup.setStyleSheet(u"QGroupBox { background-color: #ffffff; border: 1px solid #d3e2e0; border-radius: 12px; margin-top: 14px; }\n"
"QGroupBox::title { subcontrol-origin: margin; left: 16px; padding: 0 6px; color: #294b50; background-color: #eef4f3; border-radius: 6px; }")
        self.addLayout = QVBoxLayout(self.addGroup)
        self.addLayout.setSpacing(10)
        self.addLayout.setObjectName(u"addLayout")
        self.addLayout.setContentsMargins(14, 28, 14, 14)
        self.addTopRow = QHBoxLayout()
        self.addTopRow.setObjectName(u"addTopRow")
        self.dateLabel = QLabel(self.addGroup)
        self.dateLabel.setObjectName(u"dateLabel")

        self.addTopRow.addWidget(self.dateLabel)

        self.dayField = QLineEdit(self.addGroup)
        self.dayField.setObjectName(u"dayField")
        self.dayField.setStyleSheet(u"QLineEdit { background-color: #ffffff; color: #1f3a3e; border: 1px solid #bcd0cd; border-radius: 8px; padding: 6px 10px; selection-background-color: #2f8f83; }\n"
"QLineEdit:focus { border: 1px solid #2f8f83; }")

        self.addTopRow.addWidget(self.dayField)

        self.exerciseLabel = QLabel(self.addGroup)
        self.exerciseLabel.setObjectName(u"exerciseLabel")

        self.addTopRow.addWidget(self.exerciseLabel)

        self.exerciseField = QLineEdit(self.addGroup)
        self.exerciseField.setObjectName(u"exerciseField")
        self.exerciseField.setStyleSheet(u"QLineEdit { background-color: #ffffff; color: #1f3a3e; border: 1px solid #bcd0cd; border-radius: 8px; padding: 6px 10px; selection-background-color: #2f8f83; }\n"
"QLineEdit:focus { border: 1px solid #2f8f83; }")

        self.addTopRow.addWidget(self.exerciseField)


        self.addLayout.addLayout(self.addTopRow)

        self.addBottomRow = QHBoxLayout()
        self.addBottomRow.setObjectName(u"addBottomRow")
        self.durationLabel = QLabel(self.addGroup)
        self.durationLabel.setObjectName(u"durationLabel")

        self.addBottomRow.addWidget(self.durationLabel)

        self.durationField = QSpinBox(self.addGroup)
        self.durationField.setObjectName(u"durationField")
        self.durationField.setStyleSheet(u"QSpinBox { background-color: #ffffff; color: #1f3a3e; padding: 4px 6px; min-height: 22px; }")
        self.durationField.setMinimum(1)
        self.durationField.setMaximum(600)

        self.addBottomRow.addWidget(self.durationField)

        self.repsLabel = QLabel(self.addGroup)
        self.repsLabel.setObjectName(u"repsLabel")

        self.addBottomRow.addWidget(self.repsLabel)

        self.repsField = QSpinBox(self.addGroup)
        self.repsField.setObjectName(u"repsField")
        self.repsField.setStyleSheet(u"QSpinBox { background-color: #ffffff; color: #1f3a3e; padding: 4px 6px; min-height: 22px; }")
        self.repsField.setMinimum(0)
        self.repsField.setMaximum(1000)

        self.addBottomRow.addWidget(self.repsField)

        self.doneCheckbox = QCheckBox(self.addGroup)
        self.doneCheckbox.setObjectName(u"doneCheckbox")
        self.doneCheckbox.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.doneCheckbox.setStyleSheet(u"QCheckBox { color: #1f3a3e; spacing: 8px; }")

        self.addBottomRow.addWidget(self.doneCheckbox)

        self.addButton = QPushButton(self.addGroup)
        self.addButton.setObjectName(u"addButton")
        self.addButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.addButton.setStyleSheet(u"QPushButton { background-color: #2f8f83; color: #ffffff; border: 1px solid #2f8f83; border-radius: 8px; padding: 7px 16px; font-weight: 600; }\n"
"QPushButton:hover { background-color: #277b71; }\n"
"QPushButton:pressed { background-color: #1f665e; }\n"
"QPushButton:disabled { color: #9db0ad; background-color: #eef4f3; border: 1px solid #d3e2e0; }")

        self.addBottomRow.addWidget(self.addButton)

        self.clearButton = QPushButton(self.addGroup)
        self.clearButton.setObjectName(u"clearButton")
        self.clearButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.clearButton.setStyleSheet(u"QPushButton { background-color: #e3eeec; color: #294b50; border: 1px solid #c5d8d5; border-radius: 8px; padding: 7px 16px; font-weight: 600; }\n"
"QPushButton:hover { background-color: #d4e6e3; }\n"
"QPushButton:pressed { background-color: #c3dad6; }\n"
"QPushButton:disabled { color: #9db0ad; background-color: #eef4f3; border: 1px solid #d3e2e0; }")

        self.addBottomRow.addWidget(self.clearButton)

        self.addSpacer = QSpacerItem(30, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.addBottomRow.addItem(self.addSpacer)


        self.addLayout.addLayout(self.addBottomRow)

        self.limitsLabel = QLabel(self.addGroup)
        self.limitsLabel.setObjectName(u"limitsLabel")
        self.limitsLabel.setStyleSheet(u"QLabel { color: #71858a; font-size: 11px; }")

        self.addLayout.addWidget(self.limitsLabel)


        self.mainLayout.addWidget(self.addGroup)

        self.workoutsGroup = QGroupBox(self.centralwidget)
        self.workoutsGroup.setObjectName(u"workoutsGroup")
        self.workoutsGroup.setStyleSheet(u"QGroupBox { background-color: #ffffff; border: 1px solid #d3e2e0; border-radius: 12px; margin-top: 14px; }\n"
"QGroupBox::title { subcontrol-origin: margin; left: 16px; padding: 0 6px; color: #294b50; background-color: #eef4f3; border-radius: 6px; }")
        self.workoutsLayout = QVBoxLayout(self.workoutsGroup)
        self.workoutsLayout.setSpacing(10)
        self.workoutsLayout.setObjectName(u"workoutsLayout")
        self.workoutsLayout.setContentsMargins(14, 28, 14, 14)
        self.searchRow = QHBoxLayout()
        self.searchRow.setObjectName(u"searchRow")
        self.searchField = QLineEdit(self.workoutsGroup)
        self.searchField.setObjectName(u"searchField")
        self.searchField.setStyleSheet(u"QLineEdit { background-color: #ffffff; color: #1f3a3e; border: 1px solid #bcd0cd; border-radius: 8px; padding: 6px 10px; selection-background-color: #2f8f83; }\n"
"QLineEdit:focus { border: 1px solid #2f8f83; }")

        self.searchRow.addWidget(self.searchField)

        self.searchButton = QPushButton(self.workoutsGroup)
        self.searchButton.setObjectName(u"searchButton")
        self.searchButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.searchButton.setStyleSheet(u"QPushButton { background-color: #e3eeec; color: #294b50; border: 1px solid #c5d8d5; border-radius: 8px; padding: 7px 16px; font-weight: 600; }\n"
"QPushButton:hover { background-color: #d4e6e3; }\n"
"QPushButton:pressed { background-color: #c3dad6; }\n"
"QPushButton:disabled { color: #9db0ad; background-color: #eef4f3; border: 1px solid #d3e2e0; }")

        self.searchRow.addWidget(self.searchButton)

        self.showAllButton = QPushButton(self.workoutsGroup)
        self.showAllButton.setObjectName(u"showAllButton")
        self.showAllButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.showAllButton.setStyleSheet(u"QPushButton { background-color: #e3eeec; color: #294b50; border: 1px solid #c5d8d5; border-radius: 8px; padding: 7px 16px; font-weight: 600; }\n"
"QPushButton:hover { background-color: #d4e6e3; }\n"
"QPushButton:pressed { background-color: #c3dad6; }\n"
"QPushButton:disabled { color: #9db0ad; background-color: #eef4f3; border: 1px solid #d3e2e0; }")

        self.searchRow.addWidget(self.showAllButton)

        self.searchSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.searchRow.addItem(self.searchSpacer)

        self.tableInfo = QLabel(self.workoutsGroup)
        self.tableInfo.setObjectName(u"tableInfo")

        self.searchRow.addWidget(self.tableInfo)


        self.workoutsLayout.addLayout(self.searchRow)

        self.workoutsTable = QTableWidget(self.workoutsGroup)
        if (self.workoutsTable.columnCount() < 5):
            self.workoutsTable.setColumnCount(5)
        __qtablewidgetitem = QTableWidgetItem()
        self.workoutsTable.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.workoutsTable.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.workoutsTable.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.workoutsTable.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.workoutsTable.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        self.workoutsTable.setObjectName(u"workoutsTable")
        self.workoutsTable.setMinimumSize(QSize(0, 140))
        self.workoutsTable.setStyleSheet(u"QTableWidget { background-color: #ffffff;color: #1f3a3e; gridline-color: #e1ecea; border: 1px solid #d3e2e0; border-radius: 8px; selection-background-color: #cfe9e5; selection-color: #123a36; }\n"
"QTableWidget::item { padding: 4px 8px; }\n"
"QHeaderView::section { background-color: #294b50; color: #f2fbf9; border: none; padding: 8px; font-weight: 600; }")
        self.workoutsTable.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.workoutsTable.setAlternatingRowColors(True)
        self.workoutsTable.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.workoutsTable.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.workoutsTable.setRowCount(0)
        self.workoutsTable.setColumnCount(5)
        self.workoutsTable.horizontalHeader().setDefaultSectionSize(150)
        self.workoutsTable.horizontalHeader().setStretchLastSection(True)
        self.workoutsTable.verticalHeader().setVisible(False)
        self.workoutsTable.verticalHeader().setStretchLastSection(False)

        self.workoutsLayout.addWidget(self.workoutsTable)


        self.mainLayout.addWidget(self.workoutsGroup)

        self.tableActionsRow = QHBoxLayout()
        self.tableActionsRow.setObjectName(u"tableActionsRow")
        self.tableHint = QLabel(self.centralwidget)
        self.tableHint.setObjectName(u"tableHint")
        self.tableHint.setStyleSheet(u"QLabel { color: #71858a; font-size: 11px; }")

        self.tableActionsRow.addWidget(self.tableHint)

        self.tableActionSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.tableActionsRow.addItem(self.tableActionSpacer)

        self.toggleButton = QPushButton(self.centralwidget)
        self.toggleButton.setObjectName(u"toggleButton")
        self.toggleButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.toggleButton.setStyleSheet(u"QPushButton { background-color: #e3eeec; color: #294b50; border: 1px solid #c5d8d5; border-radius: 8px; padding: 7px 16px; font-weight: 600; }\n"
"QPushButton:hover { background-color: #d4e6e3; }\n"
"QPushButton:pressed { background-color: #c3dad6; }\n"
"QPushButton:disabled { color: #9db0ad; background-color: #eef4f3; border: 1px solid #d3e2e0; }")

        self.tableActionsRow.addWidget(self.toggleButton)

        self.deleteButton = QPushButton(self.centralwidget)
        self.deleteButton.setObjectName(u"deleteButton")
        self.deleteButton.setEnabled(True)
        self.deleteButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.deleteButton.setStyleSheet(u"QPushButton { background-color: #fdecec; color: #b3261e; border: 1px solid #f0c4c1; border-radius: 8px; padding: 7px 16px; font-weight: 600; }\n"
"QPushButton:hover { background-color: #f9d9d7; }\n"
"QPushButton:pressed { background-color: #f3c4c1; }\n"
"QPushButton:disabled { color: #9db0ad; background-color: #eef4f3; border: 1px solid #d3e2e0; }")

        self.tableActionsRow.addWidget(self.deleteButton)


        self.mainLayout.addLayout(self.tableActionsRow)

        self.statisticsGroup = QGroupBox(self.centralwidget)
        self.statisticsGroup.setObjectName(u"statisticsGroup")
        self.statisticsGroup.setStyleSheet(u"QGroupBox { background-color: #ffffff; border: 1px solid #d3e2e0; border-radius: 12px; margin-top: 14px; }\n"
"QGroupBox::title { subcontrol-origin: margin; left: 16px; padding: 0 6px; color: #294b50; background-color: #eef4f3; border-radius: 6px; }")
        self.statisticsLayout = QVBoxLayout(self.statisticsGroup)
        self.statisticsLayout.setSpacing(10)
        self.statisticsLayout.setObjectName(u"statisticsLayout")
        self.statisticsLayout.setContentsMargins(14, 28, 14, 14)
        self.weekSelectRow = QHBoxLayout()
        self.weekSelectRow.setObjectName(u"weekSelectRow")
        self.weekDateLabel = QLabel(self.statisticsGroup)
        self.weekDateLabel.setObjectName(u"weekDateLabel")

        self.weekSelectRow.addWidget(self.weekDateLabel)

        self.weekField = QLineEdit(self.statisticsGroup)
        self.weekField.setObjectName(u"weekField")
        self.weekField.setStyleSheet(u"QLineEdit { background-color: #ffffff; color: #1f3a3e; border: 1px solid #bcd0cd; border-radius: 8px; padding: 6px 10px; selection-background-color: #2f8f83; }\n"
"QLineEdit:focus { border: 1px solid #2f8f83; }")

        self.weekSelectRow.addWidget(self.weekField)

        self.summaryButton = QPushButton(self.statisticsGroup)
        self.summaryButton.setObjectName(u"summaryButton")
        self.summaryButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.summaryButton.setStyleSheet(u"QPushButton { background-color: #e3eeec; color: #294b50; border: 1px solid #c5d8d5; border-radius: 8px; padding: 7px 16px; font-weight: 600; }\n"
"QPushButton:hover { background-color: #d4e6e3; }\n"
"QPushButton:pressed { background-color: #c3dad6; }\n"
"QPushButton:disabled { color: #9db0ad; background-color: #eef4f3; border: 1px solid #d3e2e0; }")

        self.weekSelectRow.addWidget(self.summaryButton)

        self.planButton = QPushButton(self.statisticsGroup)
        self.planButton.setObjectName(u"planButton")
        self.planButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.planButton.setStyleSheet(u"QPushButton { background-color: #2f8f83; color: #ffffff; border: 1px solid #2f8f83; border-radius: 8px; padding: 7px 16px; font-weight: 600; }\n"
"QPushButton:hover { background-color: #277b71; }\n"
"QPushButton:pressed { background-color: #1f665e; }\n"
"QPushButton:disabled { color: #9db0ad; background-color: #eef4f3; border: 1px solid #d3e2e0; }")

        self.weekSelectRow.addWidget(self.planButton)

        self.weekSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.weekSelectRow.addItem(self.weekSpacer)


        self.statisticsLayout.addLayout(self.weekSelectRow)

        self.summaryText = QLabel(self.statisticsGroup)
        self.summaryText.setObjectName(u"summaryText")
        self.summaryText.setMinimumSize(QSize(0, 60))
        self.summaryText.setStyleSheet(u"QLabel { color: #1f3a3e; background-color: #f5faf9; border: 1px solid #d3e2e0; border-radius: 8px; padding: 8px 12px; }")
        self.summaryText.setWordWrap(True)

        self.statisticsLayout.addWidget(self.summaryText)

        self.progressRow = QHBoxLayout()
        self.progressRow.setObjectName(u"progressRow")
        self.progressBar = QProgressBar(self.statisticsGroup)
        self.progressBar.setObjectName(u"progressBar")
        self.progressBar.setVisible(False)
        self.progressBar.setStyleSheet(u"QProgressBar { background-color: #dcebe8; border: none; border-radius: 8px; min-height: 18px; text-align: center; color: #123a36; font-weight: 600; }\n"
"QProgressBar::chunk { background-color: #2f8f83; border-radius: 8px; }")
        self.progressBar.setMinimum(0)
        self.progressBar.setMaximum(100)
        self.progressBar.setValue(0)
        self.progressBar.setTextVisible(True)

        self.progressRow.addWidget(self.progressBar)

        self.progressText = QLabel(self.statisticsGroup)
        self.progressText.setObjectName(u"progressText")
        self.progressText.setVisible(False)

        self.progressRow.addWidget(self.progressText)


        self.statisticsLayout.addLayout(self.progressRow)


        self.mainLayout.addWidget(self.statisticsGroup)

        self.statusText = QLabel(self.centralwidget)
        self.statusText.setObjectName(u"statusText")
        self.statusText.setStyleSheet(u"QLabel { color: #49666a; padding: 4px 2px; }")

        self.mainLayout.addWidget(self.statusText)

        self.mainLayout.setStretch(2, 1)
        FitnessPlannerWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(FitnessPlannerWindow)

        QMetaObject.connectSlotsByName(FitnessPlannerWindow)
    # setupUi

    def retranslateUi(self, FitnessPlannerWindow):
        FitnessPlannerWindow.setWindowTitle(QCoreApplication.translate("FitnessPlannerWindow", u"\u0424\u0456\u0442\u043d\u0435\u0441-\u043f\u043b\u0430\u043d\u0443\u0432\u0430\u043b\u044c\u043d\u0438\u043a", None))
        self.titleLabel.setText(QCoreApplication.translate("FitnessPlannerWindow", u"\u0424\u0456\u0442\u043d\u0435\u0441-\u043f\u043b\u0430\u043d\u0443\u0432\u0430\u043b\u044c\u043d\u0438\u043a", None))
        self.addGroup.setTitle(QCoreApplication.translate("FitnessPlannerWindow", u"\u0414\u041e\u0414\u0410\u0422\u0418 \u0422\u0420\u0415\u041d\u0423\u0412\u0410\u041d\u041d\u042f", None))
        self.dateLabel.setText(QCoreApplication.translate("FitnessPlannerWindow", u"\u0414\u0430\u0442\u0430", None))
        self.dayField.setPlaceholderText(QCoreApplication.translate("FitnessPlannerWindow", u"\u0414\u0414.\u041c\u041c.\u0420\u0420\u0420\u0420", None))
        self.exerciseLabel.setText(QCoreApplication.translate("FitnessPlannerWindow", u"\u0412\u043f\u0440\u0430\u0432\u0430", None))
        self.exerciseField.setPlaceholderText(QCoreApplication.translate("FitnessPlannerWindow", u"\u041d\u0430\u043f\u0440\u0438\u043a\u043b\u0430\u0434, \u043f\u0440\u0438\u0441\u0456\u0434\u0430\u043d\u043d\u044f", None))
        self.durationLabel.setText(QCoreApplication.translate("FitnessPlannerWindow", u"\u0422\u0440\u0438\u0432\u0430\u043b\u0456\u0441\u0442\u044c", None))
        self.durationField.setSuffix(QCoreApplication.translate("FitnessPlannerWindow", u" \u0445\u0432", None))
        self.repsLabel.setText(QCoreApplication.translate("FitnessPlannerWindow", u"\u041f\u043e\u0432\u0442\u043e\u0440\u0435\u043d\u043d\u044f", None))
        self.doneCheckbox.setText(QCoreApplication.translate("FitnessPlannerWindow", u"\u0412\u0436\u0435 \u0432\u0438\u043a\u043e\u043d\u0430\u043d\u043e", None))
        self.addButton.setText(QCoreApplication.translate("FitnessPlannerWindow", u"\uff0b \u0414\u043e\u0434\u0430\u0442\u0438", None))
        self.clearButton.setText(QCoreApplication.translate("FitnessPlannerWindow", u"\u041e\u0447\u0438\u0441\u0442\u0438\u0442\u0438", None))
        self.limitsLabel.setText(QCoreApplication.translate("FitnessPlannerWindow", u"\u0422\u0440\u0438\u0432\u0430\u043b\u0456\u0441\u0442\u044c: 1\u2013600 \u0445\u0432. \u041f\u043e\u0432\u0442\u043e\u0440\u0435\u043d\u043d\u044f: 0\u20131000 (0 \u2014 \u0434\u043b\u044f \u0432\u043f\u0440\u0430\u0432 \u0431\u0435\u0437 \u043f\u043e\u0432\u0442\u043e\u0440\u0435\u043d\u044c, \u043d\u0430\u043f\u0440\u0438\u043a\u043b\u0430\u0434 \u0431\u0456\u0433).", None))
        self.workoutsGroup.setTitle(QCoreApplication.translate("FitnessPlannerWindow", u"\u041c\u041e\u0407 \u0422\u0420\u0415\u041d\u0423\u0412\u0410\u041d\u041d\u042f", None))
        self.searchField.setPlaceholderText(QCoreApplication.translate("FitnessPlannerWindow", u"\u041f\u043e\u0448\u0443\u043a \u0437\u0430 \u0434\u0430\u0442\u043e\u044e \u0430\u0431\u043e \u043d\u0430\u0437\u0432\u043e\u044e \u0432\u043f\u0440\u0430\u0432\u0438", None))
        self.searchButton.setText(QCoreApplication.translate("FitnessPlannerWindow", u"\u0417\u043d\u0430\u0439\u0442\u0438", None))
        self.showAllButton.setText(QCoreApplication.translate("FitnessPlannerWindow", u"\u0423\u0441\u0456 \u0437\u0430\u043f\u0438\u0441\u0438", None))
        self.tableInfo.setText(QCoreApplication.translate("FitnessPlannerWindow", u"\u0417\u0430\u043f\u0438\u0441\u0456\u0432: 0", None))
        ___qtablewidgetitem = self.workoutsTable.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("FitnessPlannerWindow", u"\u0414\u0430\u0442\u0430", None))
        ___qtablewidgetitem1 = self.workoutsTable.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("FitnessPlannerWindow", u"\u0412\u043f\u0440\u0430\u0432\u0430", None))
        ___qtablewidgetitem2 = self.workoutsTable.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("FitnessPlannerWindow", u"\u0425\u0432\u0438\u043b\u0438\u043d\u0438", None))
        ___qtablewidgetitem3 = self.workoutsTable.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("FitnessPlannerWindow", u"\u041f\u043e\u0432\u0442\u043e\u0440\u0438", None))
        ___qtablewidgetitem4 = self.workoutsTable.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("FitnessPlannerWindow", u"\u0421\u0442\u0430\u0442\u0443\u0441", None))
        self.tableHint.setText(QCoreApplication.translate("FitnessPlannerWindow", u"\u0412\u0438\u0431\u0435\u0440\u0456\u0442\u044c \u0440\u044f\u0434\u043e\u043a, \u0449\u043e\u0431 \u0437\u043c\u0456\u043d\u0438\u0442\u0438 \u0439\u043e\u0433\u043e \u0441\u0442\u0430\u0442\u0443\u0441 \u0430\u0431\u043e \u0432\u0438\u0434\u0430\u043b\u0438\u0442\u0438.", None))
        self.toggleButton.setText(QCoreApplication.translate("FitnessPlannerWindow", u"\u0417\u043c\u0456\u043d\u0438\u0442\u0438 \u0441\u0442\u0430\u0442\u0443\u0441", None))
        self.deleteButton.setText(QCoreApplication.translate("FitnessPlannerWindow", u"\u0412\u0438\u0434\u0430\u043b\u0438\u0442\u0438", None))
        self.statisticsGroup.setTitle(QCoreApplication.translate("FitnessPlannerWindow", u"\u0421\u0422\u0410\u0422\u0418\u0421\u0422\u0418\u041a\u0410 \u0417\u0410 \u0422\u0418\u0416\u0414\u0415\u041d\u042c", None))
        self.weekDateLabel.setText(QCoreApplication.translate("FitnessPlannerWindow", u"\u0414\u0430\u0442\u0430 \u0432 \u043f\u043e\u0442\u0440\u0456\u0431\u043d\u043e\u043c\u0443 \u0442\u0438\u0436\u043d\u0456", None))
        self.weekField.setPlaceholderText(QCoreApplication.translate("FitnessPlannerWindow", u"\u0414\u0414.\u041c\u041c.\u0420\u0420\u0420\u0420", None))
        self.summaryButton.setText(QCoreApplication.translate("FitnessPlannerWindow", u"\u041f\u0456\u0434\u0441\u0443\u043c\u043e\u043a \u0442\u0438\u0436\u043d\u044f", None))
        self.planButton.setText(QCoreApplication.translate("FitnessPlannerWindow", u"\u041f\u043b\u0430\u043d \u0456 \u0444\u0430\u043a\u0442", None))
        self.summaryText.setText(QCoreApplication.translate("FitnessPlannerWindow", u"\u041e\u0431\u0435\u0440\u0456\u0442\u044c \u0434\u0430\u0442\u0443 \u0442\u0438\u0436\u043d\u044f \u0442\u0430 \u043d\u0430\u0442\u0438\u0441\u043d\u0456\u0442\u044c \u043e\u0434\u043d\u0443 \u0437 \u043a\u043d\u043e\u043f\u043e\u043a \u0432\u0438\u0449\u0435.", None))
        self.progressText.setText("")
        self.statusText.setText(QCoreApplication.translate("FitnessPlannerWindow", u"\u0413\u043e\u0442\u043e\u0432\u043e \u0434\u043e \u0440\u043e\u0431\u043e\u0442\u0438.", None))
    # retranslateUi

