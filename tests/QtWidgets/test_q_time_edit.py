"""
TestQTimeEdit asks each function of QTimeEdit what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QDate, QDateTime, QRect, QSize, QTime
from cutienator.QtCore import QTimeZone, Qt
from cutienator.QtWidgets import QAbstractSpinBox, QApplication, QTimeEdit
from cutienator.QtWidgets import QWidget

from tests.charon_test import CharonTest


class TestQTimeEdit(CharonTest):
  """The functions of QTimeEdit."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTimeEdit()
    self.other = QTimeEdit()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QTimeEdit::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QTimeEdit.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QTimeEdit.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QTimeEdit.tr('Hello World'), 'Hello World')
    self.assertAnswer(QTimeEdit.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QTimeEdit::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_made(self) -> None:
    """What a new QTimeEdit answers."""
    #  QTimeEdit::QTimeEdit(QWidget *parent)
    parent = QWidget()
    made = QTimeEdit(parent)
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
    made = QTimeEdit(parent2)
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
    made = QTimeEdit()
    #  QTimeEdit::QTimeEdit(QTime time, QWidget *parent)
    parent3 = QWidget()
    made = QTimeEdit(QTime(13, 45, 30, 250), parent3)
    self.assertAnswer(
        made.dateTime(),
        QDateTime(
            QDate(2000, 1, 1),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(made.time(), QTime(13, 45, 30, 250))
    self.assertAnswer(
        made.stepEnabled(),
        QAbstractSpinBox.StepEnabled.StepUpEnabled |
        QAbstractSpinBox.StepEnabled.StepDownEnabled)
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
    made = QTimeEdit(QTime(6, 5, 4, 3), parent4)
    self.assertAnswer(
        made.dateTime(),
        QDateTime(
            QDate(2000, 1, 1),
            QTime(6, 5, 4, 3),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(made.time(), QTime(6, 5, 4, 3))
    self.assertAnswer(
        made.stepEnabled(),
        QAbstractSpinBox.StepEnabled.StepUpEnabled |
        QAbstractSpinBox.StepEnabled.StepDownEnabled)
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
    made = QTimeEdit(QTime(13, 45, 30, 250))
    self.assertAnswer(
        made.dateTime(),
        QDateTime(
            QDate(2000, 1, 1),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(made.time(), QTime(13, 45, 30, 250))
    self.assertAnswer(
        made.stepEnabled(),
        QAbstractSpinBox.StepEnabled.StepUpEnabled |
        QAbstractSpinBox.StepEnabled.StepDownEnabled)

  def test_user_time_changed(self) -> None:
    """What 'userTimeChanged' answers."""
    one, other = self.one, self.other
    #  void QTimeEdit::userTimeChanged(QTime time)
    self.assertEmits(
        one.userTimeChanged,
        (QTime(13, 45, 30, 250),),
        (QTime(13, 45, 30, 250),))
    self.assertEmits(
        other.userTimeChanged, (QTime(6, 5, 4, 3),), (QTime(6, 5, 4, 3),))
