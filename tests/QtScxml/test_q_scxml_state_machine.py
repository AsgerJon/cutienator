"""
TestQScxmlStateMachine asks each function of QScxmlStateMachine what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBuffer
from cutienator.QtScxml import QScxmlStateMachine

from tests.charon_test import CharonTest


class TestQScxmlStateMachine(CharonTest):
  """The functions of QScxmlStateMachine."""


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QScxmlStateMachine::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QScxmlStateMachine.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QScxmlStateMachine.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QScxmlStateMachine.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QScxmlStateMachine.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_from_file(self) -> None:
    """What 'fromFile' answers."""
    #  QScxmlStateMachine *QScxmlStateMachine::fromFile(const QString
    #      &fileName)
    self.assertIs(
        type(QScxmlStateMachine.fromFile('Hello World')), QScxmlStateMachine)
    self.assertIs(
        type(QScxmlStateMachine.fromFile('abcdefgh')), QScxmlStateMachine)

  def test_from_data(self) -> None:
    """What 'fromData' answers."""
    #  QScxmlStateMachine *QScxmlStateMachine::fromData(QIODevice *data,
    #      const QString &fileName)
    data = QBuffer()
    self.assertIs(
        type(QScxmlStateMachine.fromData(data, 'Hello World')),
        QScxmlStateMachine)
    data2 = QBuffer()
    self.assertIs(
        type(QScxmlStateMachine.fromData(data2, 'abcdefgh')),
        QScxmlStateMachine)
    data3 = QBuffer()
    self.assertIs(
        type(QScxmlStateMachine.fromData(data3)), QScxmlStateMachine)
