"""
TestQTouch3DInputHandler asks each function of QTouch3DInputHandler what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtDataVisualization import QTouch3DInputHandler
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQTouch3DInputHandler(CharonTest):
  """The functions of QTouch3DInputHandler."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTouch3DInputHandler()
    self.other = QTouch3DInputHandler()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QTouch3DInputHandler::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QTouch3DInputHandler.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QTouch3DInputHandler.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QTouch3DInputHandler.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QTouch3DInputHandler.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QTouch3DInputHandler::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_made(self) -> None:
    """What a new QTouch3DInputHandler answers."""
    #  QTouch3DInputHandler::QTouch3DInputHandler(QObject *parent)
    parent = QObject()
    made = QTouch3DInputHandler(parent)
    parent2 = QObject()
    made = QTouch3DInputHandler(parent2)
    made = QTouch3DInputHandler()

class TestQTouch3DInputHandlerOfQt(TestQTouch3DInputHandler):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
