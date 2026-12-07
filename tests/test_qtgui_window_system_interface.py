"""
TestQtGuiWindowSystemInterface tests what was written by hand in
QWindowSystemInterface: the functions of Qt's templates whose one
parameter, the delivery, has a default, each calling the ritual of the
instance with QWindowSystemInterface::DefaultDelivery. The rituals are
not called: 'Rituals.callFrom' is replaced, and what it is handed is
checked.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from unittest import mock

from worktoy.work_test import BaseTest

from cutienator.cute import CuteMixin
from cutienator.occult import Rituals

PREFIX = 'ritual_ZN22QWindowSystemInterface'


class TestQtGuiWindowSystemInterface(BaseTest):
  """The ritual each is handed to, and the defaults Qt has."""

  def _call(self, function: str, *args: object) -> tuple:
    """Calls a function of the class with 'Rituals.callFrom' replaced;
    gives what came back and what 'callFrom' was handed for the class.
    A cute object of an earlier test that Python removes meanwhile may
    ask Qt whether its QObject is gone, through 'callFrom' too: such a
    call is not the class's, and is left out."""
    from cutienator.QtGui import QWindowSystemInterface
    with mock.patch.object(Rituals, 'callFrom', return_value=True) as call:
      with mock.patch.object(CuteMixin, '_valueOf', return_value=64):
        back = getattr(QWindowSystemInterface, function)(*args)
    own = [one[0] for one in call.call_args_list
           if one[0][1].startswith(PREFIX)]
    self.assertEqual(len(own), 1, call.call_args_list)
    return back, own[0]

  def test_close_event(self) -> None:
    """The DefaultDelivery instance, the window by its address."""
    back, args = self._call('handleCloseEvent', None)
    self.assertIs(back, True)
    self.assertEqual(args, (
        'QtGui', PREFIX + '16handleCloseEventINS_15DefaultDeliveryEEEbP7Q'
        'Window', CuteMixin._addressOf(None)))

  def test_key_event_defaults(self) -> None:
    """Left out, text, autorep and count are Qt's defaults."""
    from cutienator.QtCore import QEvent, Qt
    key = QEvent.Type.KeyPress
    mods = Qt.KeyboardModifiers.NoModifier
    _, args = self._call('handleKeyEvent', None, key, 65, mods)
    self.assertEqual(args[2:], (
        CuteMixin._addressOf(None), key.value, 65, mods.value, '', False,
        1))
    _, args = self._call('handleKeyEvent', None, 5, key, 65, mods, 'a')
    self.assertEqual(args[2:], (
        CuteMixin._addressOf(None), 5, key.value, 65, mods.value, 'a',
        False, 1))

  def test_no_arguments_and_state(self) -> None:
    """A function taking nothing gives nothing; an enum goes as its
    number, a left out bool as Qt's default."""
    from cutienator.QtCore import Qt
    back, args = self._call('handleThemeChange')
    self.assertIsNone(back)
    self.assertEqual(args, (
        'QtGui', PREFIX + '17handleThemeChangeINS_15DefaultDeliveryEEEvv'))
    state = Qt.ApplicationState.ApplicationActive
    _, args = self._call('handleApplicationStateChanged', state)
    self.assertEqual(args[2:], (state.value, False))

  def test_touch_event(self) -> None:
    """The list of touch points goes by its address, as a value."""
    from cutienator.QtCore import Qt
    mods = Qt.KeyboardModifiers.NoModifier
    _, args = self._call('handleTouchEvent', None, None, [], mods)
    self.assertEqual(args[1], (
        PREFIX + '16handleTouchEventINS_15DefaultDeliveryEEEbP7QWindowPK1'
        '5QPointingDeviceRK5QListINS_10TouchPointEE6QFlagsIN2Qt16Keyboar'
        'dModifierEE'))
    self.assertEqual(args[2:], (
        CuteMixin._addressOf(None), CuteMixin._addressOf(None), 64,
        mods.value))
