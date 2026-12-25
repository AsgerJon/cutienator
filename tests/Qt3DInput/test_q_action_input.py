"""
TestQActionInput asks each function of QActionInput what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DInput import QActionInput
from cutienator.QtCore import QList
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQActionInput(CharonTest):
  """The functions of QActionInput."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QActionInput()
    self.other = QActionInput()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DInput::QActionInput::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QActionInput.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QActionInput.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QActionInput.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QActionInput.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DInput::QActionInput::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_source_device(self) -> None:
    """What 'sourceDevice' answers."""
    one, other = self.one, self.other
    #  QAbstractPhysicalDevice *Qt3DInput::QActionInput::sourceDevice() const
    self.assertIsNone(one.sourceDevice())
    self.assertIsNone(other.sourceDevice())

  def test_buttons(self) -> None:
    """What 'buttons' answers."""
    one, other = self.one, self.other
    #  QList<int> Qt3DInput::QActionInput::buttons() const
    self.assertAnswer(one.buttons(), QList[int]([]))
    self.assertAnswer(other.buttons(), QList[int]([]))
