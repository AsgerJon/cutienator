"""
TestQDateEdit asks each function of QDateEdit what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QDate, QDateTime, QRect, QSize, QTime
from cutienator.QtCore import QTimeZone, Qt
from cutienator.QtWidgets import QAbstractSpinBox, QApplication, QDateEdit
from cutienator.QtWidgets import QWidget

from tests.charon_test import CharonTest


class TestQDateEdit(CharonTest):
  """The functions of QDateEdit."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDateEdit()
    self.other = QDateEdit()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QDateEdit::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QDateEdit.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QDateEdit.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QDateEdit.tr('Hello World'), 'Hello World')
    self.assertAnswer(QDateEdit.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QDateEdit::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_made(self) -> None:
    """What a new QDateEdit answers."""
    #  QDateEdit::QDateEdit(QWidget *parent)
    parent = QWidget()
    made = QDateEdit(parent)
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    parent2 = QWidget()
    made = QDateEdit(parent2)
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    made = QDateEdit()
    #  QDateEdit::QDateEdit(QDate date, QWidget *parent)
    parent3 = QWidget()
    made = QDateEdit(QDate(2024, 2, 29), parent3)
    self.assertAnswer(
        made.dateTime(),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(made.date(), QDate(2024, 2, 29))
    self.assertAnswer(
        made.stepEnabled(), QAbstractSpinBox.StepEnabled.StepDownEnabled)
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    parent4 = QWidget()
    made = QDateEdit(QDate(1999, 12, 31), parent4)
    self.assertAnswer(
        made.dateTime(),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(made.date(), QDate(1999, 12, 31))
    self.assertAnswer(
        made.stepEnabled(), QAbstractSpinBox.StepEnabled.StepDownEnabled)
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    made = QDateEdit(QDate(2024, 2, 29))
    self.assertAnswer(
        made.dateTime(),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(0, 0, 0, 0),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(made.date(), QDate(2024, 2, 29))
    self.assertAnswer(
        made.stepEnabled(), QAbstractSpinBox.StepEnabled.StepDownEnabled)

  def test_user_date_changed(self) -> None:
    """What 'userDateChanged' answers."""
    one, other = self.one, self.other
    #  void QDateEdit::userDateChanged(QDate date)
    self.assertEmits(
        one.userDateChanged, (QDate(2024, 2, 29),), (QDate(2024, 2, 29),))
    self.assertEmits(
        other.userDateChanged,
        (QDate(1999, 12, 31),),
        (QDate(1999, 12, 31),))
