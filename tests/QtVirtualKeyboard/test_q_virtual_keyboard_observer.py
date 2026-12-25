"""
TestQVirtualKeyboardObserver asks each function of QVirtualKeyboardObserver
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QVariant
from cutienator.QtGui import QGuiApplication
from cutienator.QtVirtualKeyboard import QVirtualKeyboardObserver

from tests.charon_test import CharonTest


class TestQVirtualKeyboardObserver(CharonTest):
  """The functions of QVirtualKeyboardObserver."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QVirtualKeyboardObserver()
    self.other = QVirtualKeyboardObserver()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QVirtualKeyboardObserver::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QVirtualKeyboardObserver.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QVirtualKeyboardObserver.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QVirtualKeyboardObserver.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QVirtualKeyboardObserver.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QVirtualKeyboardObserver::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_made(self) -> None:
    """What a new QVirtualKeyboardObserver answers."""
    #  QVirtualKeyboardObserver::QVirtualKeyboardObserver(QObject *parent)
    parent = QObject()
    made = QVirtualKeyboardObserver(parent)
    parent2 = QObject()
    made = QVirtualKeyboardObserver(parent2)
    made = QVirtualKeyboardObserver()

  def test_layout(self) -> None:
    """What 'layout' answers."""
    one, other = self.one, self.other
    #  QVariant QVirtualKeyboardObserver::layout()
    self.assertAnswer(one.layout(), QVariant())
    self.assertAnswer(other.layout(), QVariant())

  def test_layout_changed(self) -> None:
    """What 'layoutChanged' answers."""
    one, other = self.one, self.other
    #  void QVirtualKeyboardObserver::layoutChanged()
    self.assertEmits(one.layoutChanged, (), ())
    self.assertEmits(other.layoutChanged, (), ())
