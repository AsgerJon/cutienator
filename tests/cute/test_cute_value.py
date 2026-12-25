"""
TestCuteValue tests what a QVariant does with values Python alone has, and
with those Python has no class of. The everyday use is in
'test_ledger_p210_python_classes_in_qml' and its like.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING
from unittest import SkipTest
from unittest.mock import patch

from worktoy.work_test import BaseTest

from cutienator.QtCore import QMetaType, QObject, Qt, QVariant
from cutienator.cute import CuteValue
from cutienator.occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class TestCuteValue(BaseTest):
  """Tests of 'CuteValue'."""

  def test_value_python_has_no_class_of(self) -> None:
    """A 'QList<QDateTime>', which 'QList' is not made for, is handed over
    in its QVariant."""
    if 'QtQml' not in Rituals.getInstalledParts():
      raise SkipTest('QtQml is not installed here')
    from cutienator.QtCore import QCoreApplication
    from cutienator.QtQml import QQmlEngine
    self.app = QCoreApplication.instance() or QCoreApplication(['test'])
    self.engine = QQmlEngine()
    typeId = QMetaType.type('QList<QDateTime>')
    self.assertGreater(typeId, 0)
    box = QVariant(QMetaType(typeId))
    self.assertIs(CuteValue.opened(box), box)
    self.assertEqual(CuteValue.opened(QVariant(5)), 5)

  def test_objects_of_python_let_go(self) -> None:
    """What a QVariant could not be made of is not held, one that was made
    holds its object until the last copy goes, and a number of none is
    refused."""

    class Task:
      """A class of the program."""

    held, task = CuteValue.__python_objects__, Task()
    CuteValue.carryOf(task)
    before = dict(held)
    call = Rituals.callFrom

    def failing(partName: str, name: str, *args: Any) -> Any:
      """Has no memory for the box."""
      if name == 'ritual_cute_python_variant':
        raise MemoryError('none left')
      return call(partName, name, *args)

    with patch.object(Rituals, 'callFrom', failing):
      with self.assertRaises(MemoryError):
        CuteValue.carryOf(task)
    self.assertEqual(held, before)
    box = CuteValue.carryOf(task)
    self.assertIs(CuteValue.fromVariant(box), task)
    self.assertEqual(len(held), len(before) + 1)
    key = next(one for one in held if one not in before)
    with patch.dict(held, clear=True):
      with self.assertRaises(LookupError) as caught:
        CuteValue._pythonIn(box)
      self.assertIn('held no more', str(caught.exception))
      self.assertIs(CuteValue._equalPython(key, key), False)
    self.assertIs(CuteValue._equalPython(key, key), True)
    del box
    self.assertEqual(held, before)

  def test_comparing_that_is_broken_off(self) -> None:
    """Where the program breaks a comparison off, as by 'Ctrl+C', that is
    raised where it compared; an exception alone says that they differ."""

    class Breaking:
      """Compares by raising."""

      def __init__(self, raised: BaseException) -> None:
        """Takes what it raises."""
        self.raised = raised

      def __eq__(self, other: object) -> bool:
        """Raises it."""
        raise self.raised

      __hash__ = None

    one, two = [CuteValue.carryOf(Breaking(KeyboardInterrupt('stop')))
                for _ in range(2)]
    with self.assertRaises(KeyboardInterrupt):
      _ = one == two
    one, two = [CuteValue.carryOf(Breaking(ValueError('no')))
                for _ in range(2)]
    with self.assertWarns(RuntimeWarning):
      self.assertIs(one == two, False)

  def test_member_with_a_large_number(self) -> None:
    """In a list or a map a member is its number, also one no 'int' of C++
    holds."""
    mask = Qt.KeyboardModifier.KeyboardModifierMask
    self.assertEqual(mask.value, 0xfe000000)
    self.assertEqual(CuteValue._insideOf(mask).value(), 0xfe000000)
    self.assertEqual(QVariant([mask]).value(), [0xfe000000])
    self.assertEqual(QVariant([Qt.Key.Key_A]).value(), [65])

  def test_flags_by_their_name(self) -> None:
    """The class of flags is found by the name Qt has for a join of them."""
    find = CuteValue._memberClassOf
    with patch.dict(CuteValue.__member_classes__, clear=True):
      self.assertIs(
          find(-1, 'QFlags<Qt::AlignmentFlag>'), Qt.AlignmentFlag)
      self.assertIs(find(-1, 'known by its number'), Qt.AlignmentFlag)
      self.assertIsNone(find(-2, 'QNoSuch::Flag'))

  def test_what_qt_copies_none_of(self) -> None:
    """A value whose class C++ copies none of is in no QVariant; an event,
    which Qt copies by 'clone', is."""
    if 'QtGui' not in Rituals.getInstalledParts():
      raise SkipTest('QtGui is not installed here')
    from cutienator.QtCore import QEvent, QSemaphore
    held = CuteValue.toVariant(QEvent(QEvent.Type.User)).value()
    self.assertEqual(held.type(), QEvent.Type.User)
    for one in (QSemaphore(1), object()):
      with self.assertRaises(TypeError) as caught:
        CuteValue.toVariant(one)
      self.assertIn('Qt has no QVariant of', str(caught.exception))
    self.assertIsInstance(CuteValue.toVariant(QObject()), QVariant)
