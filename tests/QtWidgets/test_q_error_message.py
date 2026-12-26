"""
TestQErrorMessage asks each function of QErrorMessage what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QRect, QSize
from cutienator.QtWidgets import QApplication, QErrorMessage, QWidget

from tests.charon_test import CharonTest


class TestQErrorMessage(CharonTest):
  """The functions of QErrorMessage."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QErrorMessage()
    self.other = QErrorMessage()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QErrorMessage::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QErrorMessage.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QErrorMessage.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QErrorMessage.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QErrorMessage.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_qt_handler(self) -> None:
    """What 'qtHandler' answers."""
    #  QErrorMessage *QErrorMessage::qtHandler()
    self.assertIs(type(QErrorMessage.qtHandler()), QErrorMessage)

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QErrorMessage::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_made(self) -> None:
    """What a new QErrorMessage answers."""
    #  QErrorMessage::QErrorMessage(QWidget *parent)
    parent = QWidget()
    made = QErrorMessage(parent)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    parent2 = QWidget()
    made = QErrorMessage(parent2)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    made = QErrorMessage()

  def test_show_message(self) -> None:
    """What 'showMessage' answers."""
    one, other = self.one, self.other
    #  void QErrorMessage::showMessage(const QString &message)
    one.showMessage('Hello World')
    self.assertAnswer(one.isVisible(), True)
    self.assertAnswer(one.isHidden(), False)
    other.showMessage('abcdefgh')
    self.assertAnswer(other.isVisible(), True)
    self.assertAnswer(other.isHidden(), False)
    #  void QErrorMessage::showMessage(const QString &message, const QString
    #      &type)
    one.showMessage('Hello World', 'abcdefgh')
    other.showMessage('abcdefgh', 'x=1; y=2')

  def test_done(self) -> None:
    """What 'done' answers."""
    one, other = self.one, self.other
    #  void QErrorMessage::done(int a0)
    one.done(2)
    self.assertAnswer(one.result(), 2)
    other.done(3)
    self.assertAnswer(other.result(), 3)

  def test_change_event(self) -> None:
    """What 'changeEvent' answers."""
    one, other = self.one, self.other
    #  void QErrorMessage::changeEvent(QEvent *e)
    e = QEvent(QEvent.Type.EnabledChange)
    one.changeEvent(e)
    e = QEvent(QEvent.Type.Leave)
    other.changeEvent(e)

class TestQErrorMessageOfQt(TestQErrorMessage):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
