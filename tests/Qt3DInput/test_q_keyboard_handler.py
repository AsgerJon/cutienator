"""
TestQKeyboardHandler asks each function of QKeyboardHandler what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DInput import QKeyEvent, QKeyboardDevice, QKeyboardHandler
from cutienator.QtCore import QEvent, Qt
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

  def test_set_source_device(self) -> None:
    """What 'setSourceDevice' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::setSourceDevice(Qt3DInput::QKeyboard
    #      Device *keyboardDevice)
    keyboardDevice = QKeyboardDevice()
    one.setSourceDevice(keyboardDevice)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    keyboardDevice2 = QKeyboardDevice()
    other.setSourceDevice(keyboardDevice2)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_set_focus(self) -> None:
    """What 'setFocus' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::setFocus(bool focus)
    one.setFocus(True)
    self.assertAnswer(one.focus(), True)
    other.setFocus(False)

  def test_made(self) -> None:
    """What a new QKeyboardHandler answers."""
    #  Qt3DInput::QKeyboardHandler::QKeyboardHandler(QNode *parent)
    parent = QNode()
    made = QKeyboardHandler(parent)
    parent2 = QNode()
    made = QKeyboardHandler(parent2)
    made = QKeyboardHandler()

  def test_source_device_changed(self) -> None:
    """What 'sourceDeviceChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::sourceDeviceChanged(QKeyboardDevice
    #      *keyboardDevice)
    keyboardDevice = QKeyboardDevice()
    self.assertEmits(
        one.sourceDeviceChanged, (keyboardDevice,), (keyboardDevice,))
    keyboardDevice2 = QKeyboardDevice()
    self.assertEmits(
        other.sourceDeviceChanged, (keyboardDevice2,), (keyboardDevice2,))

  def test_focus_changed(self) -> None:
    """What 'focusChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::focusChanged(bool focus)
    self.assertEmits(one.focusChanged, (True,), (True,))
    self.assertEmits(other.focusChanged, (False,), (False,))

  def test_digit0_pressed(self) -> None:
    """What 'digit0Pressed' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::digit0Pressed(Qt3DInput::QKeyEvent
    #      *event)
    event = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    self.assertEmits(one.digit0Pressed, (event,), (event,))
    event2 = QKeyEvent(
        QEvent.Type.MaxUser, 3, Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertEmits(other.digit0Pressed, (event2,), (event2,))

  def test_digit1_pressed(self) -> None:
    """What 'digit1Pressed' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::digit1Pressed(Qt3DInput::QKeyEvent
    #      *event)
    event = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    self.assertEmits(one.digit1Pressed, (event,), (event,))
    event2 = QKeyEvent(
        QEvent.Type.MaxUser, 3, Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertEmits(other.digit1Pressed, (event2,), (event2,))

  def test_digit2_pressed(self) -> None:
    """What 'digit2Pressed' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::digit2Pressed(Qt3DInput::QKeyEvent
    #      *event)
    event = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    self.assertEmits(one.digit2Pressed, (event,), (event,))
    event2 = QKeyEvent(
        QEvent.Type.MaxUser, 3, Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertEmits(other.digit2Pressed, (event2,), (event2,))

  def test_digit3_pressed(self) -> None:
    """What 'digit3Pressed' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::digit3Pressed(Qt3DInput::QKeyEvent
    #      *event)
    event = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    self.assertEmits(one.digit3Pressed, (event,), (event,))
    event2 = QKeyEvent(
        QEvent.Type.MaxUser, 3, Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertEmits(other.digit3Pressed, (event2,), (event2,))

  def test_digit4_pressed(self) -> None:
    """What 'digit4Pressed' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::digit4Pressed(Qt3DInput::QKeyEvent
    #      *event)
    event = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    self.assertEmits(one.digit4Pressed, (event,), (event,))
    event2 = QKeyEvent(
        QEvent.Type.MaxUser, 3, Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertEmits(other.digit4Pressed, (event2,), (event2,))

  def test_digit5_pressed(self) -> None:
    """What 'digit5Pressed' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::digit5Pressed(Qt3DInput::QKeyEvent
    #      *event)
    event = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    self.assertEmits(one.digit5Pressed, (event,), (event,))
    event2 = QKeyEvent(
        QEvent.Type.MaxUser, 3, Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertEmits(other.digit5Pressed, (event2,), (event2,))

  def test_digit6_pressed(self) -> None:
    """What 'digit6Pressed' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::digit6Pressed(Qt3DInput::QKeyEvent
    #      *event)
    event = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    self.assertEmits(one.digit6Pressed, (event,), (event,))
    event2 = QKeyEvent(
        QEvent.Type.MaxUser, 3, Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertEmits(other.digit6Pressed, (event2,), (event2,))

  def test_digit7_pressed(self) -> None:
    """What 'digit7Pressed' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::digit7Pressed(Qt3DInput::QKeyEvent
    #      *event)
    event = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    self.assertEmits(one.digit7Pressed, (event,), (event,))
    event2 = QKeyEvent(
        QEvent.Type.MaxUser, 3, Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertEmits(other.digit7Pressed, (event2,), (event2,))

  def test_digit8_pressed(self) -> None:
    """What 'digit8Pressed' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::digit8Pressed(Qt3DInput::QKeyEvent
    #      *event)
    event = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    self.assertEmits(one.digit8Pressed, (event,), (event,))
    event2 = QKeyEvent(
        QEvent.Type.MaxUser, 3, Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertEmits(other.digit8Pressed, (event2,), (event2,))

  def test_digit9_pressed(self) -> None:
    """What 'digit9Pressed' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::digit9Pressed(Qt3DInput::QKeyEvent
    #      *event)
    event = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    self.assertEmits(one.digit9Pressed, (event,), (event,))
    event2 = QKeyEvent(
        QEvent.Type.MaxUser, 3, Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertEmits(other.digit9Pressed, (event2,), (event2,))

  def test_left_pressed(self) -> None:
    """What 'leftPressed' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::leftPressed(Qt3DInput::QKeyEvent
    #      *event)
    event = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    self.assertEmits(one.leftPressed, (event,), (event,))
    event2 = QKeyEvent(
        QEvent.Type.MaxUser, 3, Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertEmits(other.leftPressed, (event2,), (event2,))

  def test_right_pressed(self) -> None:
    """What 'rightPressed' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::rightPressed(Qt3DInput::QKeyEvent
    #      *event)
    event = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    self.assertEmits(one.rightPressed, (event,), (event,))
    event2 = QKeyEvent(
        QEvent.Type.MaxUser, 3, Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertEmits(other.rightPressed, (event2,), (event2,))

  def test_up_pressed(self) -> None:
    """What 'upPressed' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::upPressed(Qt3DInput::QKeyEvent
    #      *event)
    event = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    self.assertEmits(one.upPressed, (event,), (event,))
    event2 = QKeyEvent(
        QEvent.Type.MaxUser, 3, Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertEmits(other.upPressed, (event2,), (event2,))

  def test_down_pressed(self) -> None:
    """What 'downPressed' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::downPressed(Qt3DInput::QKeyEvent
    #      *event)
    event = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    self.assertEmits(one.downPressed, (event,), (event,))
    event2 = QKeyEvent(
        QEvent.Type.MaxUser, 3, Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertEmits(other.downPressed, (event2,), (event2,))

  def test_tab_pressed(self) -> None:
    """What 'tabPressed' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::tabPressed(Qt3DInput::QKeyEvent
    #      *event)
    event = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    self.assertEmits(one.tabPressed, (event,), (event,))
    event2 = QKeyEvent(
        QEvent.Type.MaxUser, 3, Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertEmits(other.tabPressed, (event2,), (event2,))

  def test_backtab_pressed(self) -> None:
    """What 'backtabPressed' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::backtabPressed(Qt3DInput::QKeyEvent
    #      *event)
    event = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    self.assertEmits(one.backtabPressed, (event,), (event,))
    event2 = QKeyEvent(
        QEvent.Type.MaxUser, 3, Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertEmits(other.backtabPressed, (event2,), (event2,))

  def test_asterisk_pressed(self) -> None:
    """What 'asteriskPressed' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::asteriskPressed(Qt3DInput::QKeyEvent
    #      *event)
    event = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    self.assertEmits(one.asteriskPressed, (event,), (event,))
    event2 = QKeyEvent(
        QEvent.Type.MaxUser, 3, Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertEmits(other.asteriskPressed, (event2,), (event2,))

  def test_number_sign_pressed(self) -> None:
    """What 'numberSignPressed' answers."""
    one, other = self.one, self.other
    #  void
    #      Qt3DInput::QKeyboardHandler::numberSignPressed(Qt3DInput::QKeyEven
    #      t *event)
    event = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    self.assertEmits(one.numberSignPressed, (event,), (event,))
    event2 = QKeyEvent(
        QEvent.Type.MaxUser, 3, Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertEmits(other.numberSignPressed, (event2,), (event2,))

  def test_escape_pressed(self) -> None:
    """What 'escapePressed' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::escapePressed(Qt3DInput::QKeyEvent
    #      *event)
    event = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    self.assertEmits(one.escapePressed, (event,), (event,))
    event2 = QKeyEvent(
        QEvent.Type.MaxUser, 3, Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertEmits(other.escapePressed, (event2,), (event2,))

  def test_return_pressed(self) -> None:
    """What 'returnPressed' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::returnPressed(Qt3DInput::QKeyEvent
    #      *event)
    event = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    self.assertEmits(one.returnPressed, (event,), (event,))
    event2 = QKeyEvent(
        QEvent.Type.MaxUser, 3, Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertEmits(other.returnPressed, (event2,), (event2,))

  def test_enter_pressed(self) -> None:
    """What 'enterPressed' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::enterPressed(Qt3DInput::QKeyEvent
    #      *event)
    event = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    self.assertEmits(one.enterPressed, (event,), (event,))
    event2 = QKeyEvent(
        QEvent.Type.MaxUser, 3, Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertEmits(other.enterPressed, (event2,), (event2,))

  def test_delete_pressed(self) -> None:
    """What 'deletePressed' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::deletePressed(Qt3DInput::QKeyEvent
    #      *event)
    event = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    self.assertEmits(one.deletePressed, (event,), (event,))
    event2 = QKeyEvent(
        QEvent.Type.MaxUser, 3, Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertEmits(other.deletePressed, (event2,), (event2,))

  def test_space_pressed(self) -> None:
    """What 'spacePressed' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::spacePressed(Qt3DInput::QKeyEvent
    #      *event)
    event = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    self.assertEmits(one.spacePressed, (event,), (event,))
    event2 = QKeyEvent(
        QEvent.Type.MaxUser, 3, Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertEmits(other.spacePressed, (event2,), (event2,))

  def test_back_pressed(self) -> None:
    """What 'backPressed' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::backPressed(Qt3DInput::QKeyEvent
    #      *event)
    event = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    self.assertEmits(one.backPressed, (event,), (event,))
    event2 = QKeyEvent(
        QEvent.Type.MaxUser, 3, Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertEmits(other.backPressed, (event2,), (event2,))

  def test_cancel_pressed(self) -> None:
    """What 'cancelPressed' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::cancelPressed(Qt3DInput::QKeyEvent
    #      *event)
    event = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    self.assertEmits(one.cancelPressed, (event,), (event,))
    event2 = QKeyEvent(
        QEvent.Type.MaxUser, 3, Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertEmits(other.cancelPressed, (event2,), (event2,))

  def test_select_pressed(self) -> None:
    """What 'selectPressed' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::selectPressed(Qt3DInput::QKeyEvent
    #      *event)
    event = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    self.assertEmits(one.selectPressed, (event,), (event,))
    event2 = QKeyEvent(
        QEvent.Type.MaxUser, 3, Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertEmits(other.selectPressed, (event2,), (event2,))

  def test_yes_pressed(self) -> None:
    """What 'yesPressed' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::yesPressed(Qt3DInput::QKeyEvent
    #      *event)
    event = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    self.assertEmits(one.yesPressed, (event,), (event,))
    event2 = QKeyEvent(
        QEvent.Type.MaxUser, 3, Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertEmits(other.yesPressed, (event2,), (event2,))

  def test_no_pressed(self) -> None:
    """What 'noPressed' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::noPressed(Qt3DInput::QKeyEvent
    #      *event)
    event = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    self.assertEmits(one.noPressed, (event,), (event,))
    event2 = QKeyEvent(
        QEvent.Type.MaxUser, 3, Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertEmits(other.noPressed, (event2,), (event2,))

  def test_context1_pressed(self) -> None:
    """What 'context1Pressed' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::context1Pressed(Qt3DInput::QKeyEvent
    #      *event)
    event = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    self.assertEmits(one.context1Pressed, (event,), (event,))
    event2 = QKeyEvent(
        QEvent.Type.MaxUser, 3, Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertEmits(other.context1Pressed, (event2,), (event2,))

  def test_context2_pressed(self) -> None:
    """What 'context2Pressed' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::context2Pressed(Qt3DInput::QKeyEvent
    #      *event)
    event = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    self.assertEmits(one.context2Pressed, (event,), (event,))
    event2 = QKeyEvent(
        QEvent.Type.MaxUser, 3, Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertEmits(other.context2Pressed, (event2,), (event2,))

  def test_context3_pressed(self) -> None:
    """What 'context3Pressed' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::context3Pressed(Qt3DInput::QKeyEvent
    #      *event)
    event = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    self.assertEmits(one.context3Pressed, (event,), (event,))
    event2 = QKeyEvent(
        QEvent.Type.MaxUser, 3, Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertEmits(other.context3Pressed, (event2,), (event2,))

  def test_context4_pressed(self) -> None:
    """What 'context4Pressed' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::context4Pressed(Qt3DInput::QKeyEvent
    #      *event)
    event = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    self.assertEmits(one.context4Pressed, (event,), (event,))
    event2 = QKeyEvent(
        QEvent.Type.MaxUser, 3, Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertEmits(other.context4Pressed, (event2,), (event2,))

  def test_call_pressed(self) -> None:
    """What 'callPressed' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::callPressed(Qt3DInput::QKeyEvent
    #      *event)
    event = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    self.assertEmits(one.callPressed, (event,), (event,))
    event2 = QKeyEvent(
        QEvent.Type.MaxUser, 3, Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertEmits(other.callPressed, (event2,), (event2,))

  def test_hangup_pressed(self) -> None:
    """What 'hangupPressed' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::hangupPressed(Qt3DInput::QKeyEvent
    #      *event)
    event = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    self.assertEmits(one.hangupPressed, (event,), (event,))
    event2 = QKeyEvent(
        QEvent.Type.MaxUser, 3, Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertEmits(other.hangupPressed, (event2,), (event2,))

  def test_flip_pressed(self) -> None:
    """What 'flipPressed' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::flipPressed(Qt3DInput::QKeyEvent
    #      *event)
    event = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    self.assertEmits(one.flipPressed, (event,), (event,))
    event2 = QKeyEvent(
        QEvent.Type.MaxUser, 3, Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertEmits(other.flipPressed, (event2,), (event2,))

  def test_menu_pressed(self) -> None:
    """What 'menuPressed' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::menuPressed(Qt3DInput::QKeyEvent
    #      *event)
    event = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    self.assertEmits(one.menuPressed, (event,), (event,))
    event2 = QKeyEvent(
        QEvent.Type.MaxUser, 3, Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertEmits(other.menuPressed, (event2,), (event2,))

  def test_volume_up_pressed(self) -> None:
    """What 'volumeUpPressed' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::volumeUpPressed(Qt3DInput::QKeyEvent
    #      *event)
    event = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    self.assertEmits(one.volumeUpPressed, (event,), (event,))
    event2 = QKeyEvent(
        QEvent.Type.MaxUser, 3, Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertEmits(other.volumeUpPressed, (event2,), (event2,))

  def test_volume_down_pressed(self) -> None:
    """What 'volumeDownPressed' answers."""
    one, other = self.one, self.other
    #  void
    #      Qt3DInput::QKeyboardHandler::volumeDownPressed(Qt3DInput::QKeyEven
    #      t *event)
    event = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    self.assertEmits(one.volumeDownPressed, (event,), (event,))
    event2 = QKeyEvent(
        QEvent.Type.MaxUser, 3, Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertEmits(other.volumeDownPressed, (event2,), (event2,))

  def test_pressed(self) -> None:
    """What 'pressed' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::pressed(Qt3DInput::QKeyEvent *event)
    event = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    self.assertEmits(one.pressed, (event,), (event,))
    event2 = QKeyEvent(
        QEvent.Type.MaxUser, 3, Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertEmits(other.pressed, (event2,), (event2,))

  def test_released(self) -> None:
    """What 'released' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QKeyboardHandler::released(Qt3DInput::QKeyEvent
    #      *event)
    event = QKeyEvent(
        QEvent.Type.Timer, 2, Qt.KeyboardModifiers.ShiftModifier)
    self.assertEmits(one.released, (event,), (event,))
    event2 = QKeyEvent(
        QEvent.Type.MaxUser, 3, Qt.KeyboardModifiers.KeyboardModifierMask)
    self.assertEmits(other.released, (event2,), (event2,))
