"""
TestLedgerByHandQtWidgets1 tests the items of the ledger of QtWidgets
written by hand on 2026-12-07 (group qtwidgets-1): where Qt declares
'int role' or 'int alignment', the functions of QComboBox, QCompleter,
QGroupBox, QListWidgetItem, QSplashScreen and QTableWidgetItem take a
member of 'Qt.ItemDataRole' or a value of 'Qt.AlignmentFlag' as
written, and still take a whole number. A call taken as written never
reaches the door of 'CuteSpace', which swaps members for their numbers;
the tests make the door fail loudly to show it. They run against the
real target files.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
import unittest
from typing import TYPE_CHECKING
from unittest import mock

from worktoy.work_test import BaseTest
from worktoy.waitaminute.dispatch import DispatchException

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable


def _app() -> Any:
  """Gives the QApplication of the tests, made once: widgets want one."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    from cutienator.QtWidgets import QApplication
    found = QApplication(sys.argv[:1])
  return found


class _DoorReached(Exception):
  """The door of 'CuteSpace' was reached, where the call should have been
  taken as written."""


class TestLedgerByHandQtWidgets1(BaseTest):
  """The items of the ledger of QtWidgets of group qtwidgets-1."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a widget wants."""
    cls.app = _app()
    from cutienator.QtWidgets import QApplication
    if not isinstance(cls.app, QApplication):
      raise unittest.SkipTest(
          'these tests need a QApplication, and another '
          'application was made before them in this run')

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  def _asWritten(self, call: Callable) -> Any:
    """Gives what 'call' gives, failing where the call reaches the door
    that swaps members of enums for their numbers."""
    from cutienator.cute import _cute_space

    def refuse(*args: Any, **kwargs: Any) -> Any:
      raise _DoorReached('the call went through the door')

    with mock.patch.object(_cute_space, 'DoorNumber', refuse):
      return self._orSkip(call)

  #  QComboBox

  def _combo(self) -> Any:
    """A combo box of two items, with data in the user role and the role
    of the tool tip."""
    from cutienator.QtCore import QVariant
    from cutienator.QtWidgets import QComboBox
    combo = QComboBox()
    combo.addItem('one', QVariant(9))
    combo.addItem('two', QVariant(11))
    combo.setItemData(0, QVariant('first tip'), 3)
    combo.setItemData(1, QVariant('second tip'), 3)
    return combo

  def test_combo_item_data(self) -> None:
    """'itemData' takes a role Qt names, and a number."""
    from cutienator.QtCore import Qt
    combo = self._combo()
    tip = self._asWritten(lambda: combo.itemData(1, Qt.ToolTipRole))
    self.assertEqual(tip.toString(), 'second tip')
    user = self._asWritten(
        lambda: combo.itemData(0, Qt.ItemDataRole.UserRole))
    self.assertEqual(user.toInt(), (9, True))
    shown = self._asWritten(lambda: combo.itemData(1, Qt.DisplayRole))
    self.assertEqual(shown.toString(), 'two')
    self.assertEqual(combo.itemData(1, 3).toString(), 'second tip')
    self.assertEqual(combo.itemData(1).toInt(), (11, True))
    self.assertFalse(combo.itemData(0, Qt.UserRole + 1).isValid())
    with self.assertRaises(DispatchException):
      combo.itemData(0, 'NoSuchRole')

  def test_combo_current_data(self) -> None:
    """'currentData' takes a role Qt names, and a number."""
    from cutienator.QtCore import Qt
    combo = self._combo()
    combo.setCurrentIndex(1)
    tip = self._asWritten(lambda: combo.currentData(Qt.ToolTipRole))
    self.assertEqual(tip.toString(), 'second tip')
    user = self._asWritten(lambda: combo.currentData(Qt.UserRole))
    self.assertEqual(user.toInt(), (11, True))
    self.assertEqual(combo.currentData().toInt(), (11, True))
    self.assertEqual(combo.currentData(0).toString(), 'two')

  def test_combo_find_data(self) -> None:
    """'findData' takes a role Qt names, with and without the flags of
    the match: a call the door could not take before."""
    from cutienator.QtCore import Qt, QVariant
    combo = self._combo()
    tip = QVariant('second tip')
    self.assertEqual(
        self._asWritten(lambda: combo.findData(tip, Qt.ToolTipRole)), 1)
    exact = Qt.MatchFlags.MatchExactly
    self.assertEqual(self._asWritten(
        lambda: combo.findData(tip, Qt.ToolTipRole, exact)), 1)
    self.assertEqual(self._asWritten(
        lambda: combo.findData(QVariant('SECOND TIP'), Qt.ToolTipRole,
                               Qt.MatchFlags.MatchFixedString)), 1)
    self.assertEqual(self._asWritten(
        lambda: combo.findData(QVariant('none'), Qt.ToolTipRole)), -1)
    self.assertEqual(combo.findData(QVariant(9)), 0)
    self.assertEqual(combo.findData(QVariant('two'), 0), 1)

  #  QCompleter

  def test_completer_completion_role(self) -> None:
    """'setCompletionRole' takes a role Qt names, and a number."""
    from cutienator.QtCore import Qt
    from cutienator.QtWidgets import QCompleter
    completer = QCompleter()
    self.assertEqual(completer.completionRole(), 2)
    self._asWritten(lambda: completer.setCompletionRole(Qt.ToolTipRole))
    self.assertEqual(completer.completionRole(), 3)
    completer.setCompletionRole(Qt.UserRole + 7)
    self.assertEqual(completer.completionRole(), 263)
    with self.assertRaises(DispatchException):
      completer.setCompletionRole(3.5j)

  #  QGroupBox

  def test_group_box_alignment(self) -> None:
    """'setAlignment' takes the flags of the alignment, joined or not,
    and a number."""
    from cutienator.QtCore import Qt
    from cutienator.QtWidgets import QGroupBox
    box = QGroupBox('title')
    self._asWritten(lambda: box.setAlignment(Qt.AlignHCenter))
    self.assertEqual(box.alignment(), Qt.AlignHCenter)
    both = Qt.AlignRight | Qt.AlignTop
    self._asWritten(lambda: box.setAlignment(both))
    self.assertEqual(box.alignment(), both)
    self.assertEqual(box.alignment().value, 0x22)
    box.setAlignment(1)
    self.assertEqual(box.alignment(), Qt.AlignLeft)
    with self.assertRaises(DispatchException):
      box.setAlignment('AlignNowhere')

  #  QSplashScreen

  def test_splash_screen_show_message(self) -> None:
    """'showMessage' takes the flags of the alignment, with and without
    a color: a call the door could not take before with a color."""
    from cutienator.QtCore import Qt
    from cutienator.QtGui import QColor
    from cutienator.QtWidgets import QSplashScreen
    splash = QSplashScreen()
    where = Qt.AlignRight | Qt.AlignBottom
    self._asWritten(lambda: splash.showMessage('loading', where))
    self.assertEqual(splash.message(), 'loading')
    red = QColor(Qt.GlobalColor.red)
    self._asWritten(
        lambda: splash.showMessage('almost', Qt.AlignHCenter, red))
    self.assertEqual(splash.message(), 'almost')
    splash.showMessage('by number', 0x84)
    self.assertEqual(splash.message(), 'by number')
    splash.showMessage('left')
    self.assertEqual(splash.message(), 'left')
    with self.assertRaises(DispatchException):
      splash.showMessage('x', 'AlignNowhere')

  #  QListWidgetItem and QTableWidgetItem

  def _itemRoles(self, item: Any) -> None:
    """'data' and 'setData' of an item take a role Qt names, and a
    number; 'setTextAlignment' takes flags and a join."""
    from cutienator.QtCore import Qt, QVariant
    self._asWritten(
        lambda: item.setData(Qt.ToolTipRole, QVariant('a tip')))
    self.assertEqual(item.toolTip(), 'a tip')
    tip = self._asWritten(lambda: item.data(Qt.ToolTipRole))
    self.assertEqual(tip.toString(), 'a tip')
    self._asWritten(
        lambda: item.setData(Qt.ItemDataRole.UserRole, QVariant(42)))
    self.assertEqual(item.data(256).toInt(), (42, True))
    item.setData(Qt.UserRole + 1, QVariant(43))
    user = self._asWritten(lambda: item.data(Qt.UserRole))
    self.assertEqual(user.toInt(), (42, True))
    self.assertEqual(item.data(Qt.UserRole + 1).toInt(), (43, True))
    self.assertEqual(
        self._asWritten(lambda: item.data(Qt.DisplayRole)).toString(),
        'text')
    with self.assertRaises(DispatchException):
      item.data('NoSuchRole')
    both = Qt.AlignRight | Qt.AlignTop
    self._asWritten(lambda: item.setTextAlignment(both))
    self.assertEqual(item.textAlignment(), 0x22)
    item.setTextAlignment(Qt.AlignLeft | Qt.TextWordWrap)
    self.assertEqual(item.textAlignment(), 0x1001)
    item.setTextAlignment(4)
    self.assertEqual(item.textAlignment(), 4)

  def _itemRange(self, item: Any) -> None:
    """A role or an alignment out of the range of Qt's 'int' is refused
    with OverflowError, never cut to another number."""
    from cutienator.QtCore import Qt, QVariant
    for number in (2 ** 31, -2 ** 31 - 1, 2 ** 32 + 3):
      with self.assertRaises(OverflowError):
        item.data(number)
      with self.assertRaises(OverflowError):
        item.setData(number, QVariant('cut'))
      with self.assertRaises(OverflowError):
        item.setTextAlignment(number)
    with self.assertRaises(OverflowError):
      item.data(Qt.ItemDataRole(2 ** 32 + 3))
    with self.assertRaises(OverflowError):
      item.setData(Qt.ItemDataRole(2 ** 32 + 3), QVariant('cut'))
    self.assertEqual(item.toolTip(), '')
    self.assertFalse(item.data(-2 ** 31).isValid())
    item.setData(2 ** 31 - 1, QVariant(5))
    self.assertEqual(item.data(2 ** 31 - 1).toInt(), (5, True))

  def test_list_widget_item_range(self) -> None:
    """The range of the role and the alignment of a QListWidgetItem."""
    from cutienator.QtWidgets import QListWidgetItem
    self._itemRange(QListWidgetItem('text'))

  def test_table_widget_item_range(self) -> None:
    """The range of the role and the alignment of a QTableWidgetItem."""
    from cutienator.QtWidgets import QTableWidgetItem
    self._itemRange(QTableWidgetItem('text'))

  #  The range of Qt's 'int', and a role or an alignment given by keyword

  def test_combo_range_and_keywords(self) -> None:
    """A role or an index out of the range of Qt's 'int' is refused with
    OverflowError; a role given by keyword goes where it goes given by
    position."""
    from cutienator.QtCore import Qt, QVariant
    combo = self._combo()
    combo.setCurrentIndex(1)
    tip = QVariant('second tip')
    for number in (2 ** 31, -2 ** 31 - 1, 2 ** 32 + 3):
      with self.assertRaises(OverflowError):
        combo.itemData(1, number)
      with self.assertRaises(OverflowError):
        combo.itemData(number, 3)
      with self.assertRaises(OverflowError):
        combo.currentData(number)
      with self.assertRaises(OverflowError):
        combo.findData(tip, number)
    with self.assertRaises(OverflowError):
      combo.itemData(1, Qt.ItemDataRole(2 ** 32 + 3))
    self.assertFalse(combo.itemData(1, -2 ** 31).isValid())
    self.assertEqual(
        combo.itemData(1, role=Qt.ToolTipRole).toString(), 'second tip')
    self.assertEqual(
        combo.currentData(role=Qt.ToolTipRole).toString(), 'second tip')
    self.assertEqual(combo.findData(
        QVariant('SECOND TIP'), role=Qt.ToolTipRole,
        flags=Qt.MatchFlags.MatchFixedString), 1)
    self.assertEqual(combo.findData(
        QVariant('SECOND TIP'), 3, flags=Qt.MatchFlags.MatchFixedString), 1)
    for wrong in (None, 2.5, 'NoSuchRole'):
      with self.assertRaises(DispatchException):
        combo.itemData(1, role=wrong)
      with self.assertRaises(DispatchException):
        combo.currentData(role=wrong)
      with self.assertRaises(DispatchException):
        combo.findData(tip, role=wrong)
    with self.assertRaises(DispatchException):
      combo.findData(tip, 3, flags='NoSuchFlag')

  def test_completer_and_group_box_range(self) -> None:
    """'setCompletionRole' and 'setAlignment' refuse a number out of the
    range of Qt's 'int' with OverflowError, and keep what was set."""
    from cutienator.QtCore import Qt
    from cutienator.QtWidgets import QCompleter, QGroupBox
    completer = QCompleter()
    box = QGroupBox('title')
    box.setAlignment(Qt.AlignRight)
    for number in (2 ** 31, -2 ** 31 - 1, 2 ** 32 + 3):
      with self.assertRaises(OverflowError):
        completer.setCompletionRole(number)
      with self.assertRaises(OverflowError):
        box.setAlignment(number)
    with self.assertRaises(OverflowError):
      completer.setCompletionRole(Qt.ItemDataRole(2 ** 32 + 3))
    self.assertEqual(completer.completionRole(), 2)
    self.assertEqual(box.alignment(), Qt.AlignRight)
    completer.setCompletionRole(-2 ** 31)
    self.assertEqual(completer.completionRole(), -2 ** 31)

  def test_splash_screen_range_and_keywords(self) -> None:
    """'showMessage' refuses an alignment out of the range of Qt's 'int'
    with OverflowError, and takes flags given by keyword."""
    from cutienator.QtCore import Qt
    from cutienator.QtGui import QColor
    from cutienator.QtWidgets import QSplashScreen
    splash = QSplashScreen()
    splash.showMessage('kept')
    for number in (2 ** 31, -2 ** 31 - 1, 2 ** 32 + 3):
      with self.assertRaises(OverflowError):
        splash.showMessage('cut', number)
    self.assertEqual(splash.message(), 'kept')
    splash.showMessage('by keyword', alignment=Qt.AlignTop)
    self.assertEqual(splash.message(), 'by keyword')
    red = QColor(Qt.GlobalColor.red)
    splash.showMessage('with color', alignment=Qt.AlignTop, color=red)
    self.assertEqual(splash.message(), 'with color')
    with self.assertRaises(DispatchException):
      splash.showMessage('x', alignment='AlignNowhere')

  def test_list_widget_item_roles(self) -> None:
    """The roles and the alignment of a QListWidgetItem."""
    from cutienator.QtWidgets import QListWidgetItem
    self._itemRoles(QListWidgetItem('text'))

  def test_table_widget_item_roles(self) -> None:
    """The roles and the alignment of a QTableWidgetItem."""
    from cutienator.QtWidgets import QTableWidgetItem
    self._itemRoles(QTableWidgetItem('text'))
