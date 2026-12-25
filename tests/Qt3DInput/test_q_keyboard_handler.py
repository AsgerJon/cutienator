"""
TestQKeyboardHandler asks each function of QKeyboardHandler what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DInput import QKeyboardHandler
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQKeyboardHandler(CharonTest):
  """The functions of QKeyboardHandler."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QKeyboardHandler()
    self.other = QKeyboardHandler()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DInput::QKeyboardHandler::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QKeyboardHandler.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QKeyboardHandler.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QKeyboardHandler.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QKeyboardHandler.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DInput::QKeyboardHandler::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_source_device(self) -> None:
    """What 'sourceDevice' answers."""
    one, other = self.one, self.other
    #  Qt3DInput::QKeyboardDevice
    #      *Qt3DInput::QKeyboardHandler::sourceDevice() const
    self.assertIsNone(one.sourceDevice())
    self.assertIsNone(other.sourceDevice())

  def test_focus(self) -> None:
    """What 'focus' answers."""
    one, other = self.one, self.other
    #  bool Qt3DInput::QKeyboardHandler::focus() const
    self.assertAnswer(one.focus(), False)
    self.assertAnswer(other.focus(), False)

  def test_set_focus(self) -> None:
    """What 'setFocus' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::setFocus(bool focus)
    one.setFocus(True)
    self.assertAnswer(one.focus(), True)
    other.setFocus(False)

  def test_focus_changed(self) -> None:
    """What 'focusChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::focusChanged(bool focus)
    self.assertEmits(one.focusChanged, (True,), (True,))
    self.assertEmits(other.focusChanged, (False,), (False,))
