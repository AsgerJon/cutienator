"""
TestSmallThings tests small files of 'cutienator.cute' whose rarer lines no
other test reaches: 'CuteNumber', 'CuteUnion', 'CuteArray', 'ClassInfo',
'PlainValue', 'MakingGuard', 'EventClasses', 'LentMemory' and 'PutOnObject'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import pickle
import sys
import types
from typing import TYPE_CHECKING
from unittest import SkipTest
from unittest.mock import patch

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject
from worktoy.waitaminute import TypeException
from worktoy.work_test import BaseTest

from cutienator.QtCore import QEvent, QObject, QTimer
from cutienator.cute import ClassInfo, CuteNumber, quint16
from cutienator.cute._event_classes import EventClasses
from cutienator.cute._lent_memory import LentMemory
from cutienator.cute._making_guard import _MAKING, MakingGuard
from cutienator.cute._plain_value import PlainValue
from cutienator.occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class TestSmallThings(BaseTest):
  """Tests of the small files."""

  @staticmethod
  def _needs(partName: str) -> None:
    """Skips the test where a part of Qt is not installed."""
    if partName not in Rituals.getInstalledParts():
      raise SkipTest('%s is not installed here' % partName)

  #@ CuteNumber

  def test_number_of_no_size(self) -> None:
    """'readForm' reads a sized number, and none for 'CuteNumber' itself,
    which is no size, nor for what is no number."""

    def read(name: str, address: int) -> None:
      """Writes 7 where C++ would."""
      self.assertEqual(name, 'a ritual')
      ctypes.c_ushort.from_address(address).value = 7

    forms = {'ushort': 'a ritual'}
    given = CuteNumber.readForm(quint16, forms, 'int', read)
    self.assertEqual((given, type(given)), (7, quint16))
    for wrong in (CuteNumber, str, int):
      with self.subTest(wrong=wrong):
        self.assertIs(CuteNumber.readForm(
            wrong, forms, 'int', read), NotImplemented)

  #@ CuteUnion

  def test_union_nothing_is_known_of(self) -> None:
    """Where Qt handed a union over and which member it wrote is not known,
    none is read; the one written by the program is."""
    self._needs('QtQuick')
    from cutienator.QtQuick import QQuickItem
    data = QQuickItem.ItemChangeData(0.5)
    self.assertEqual(data.realValue, 0.5)
    with self.assertRaises(ValueError) as caught:
      _ = data.boolValue
    self.assertIn("holds 'realValue'", str(caught.exception))
    data._startCall(None)
    with self.assertRaises(ValueError) as caught:
      _ = data.realValue
    self.assertIn('holds no member that is known', str(caught.exception))
    data._endCall()

  #@ CuteArray

  def test_array_shown(self) -> None:
    """An array says how many elements it has."""
    self._needs('QtQuick')
    from cutienator.QtQuick import QSGGeometry
    geometry = QSGGeometry(QSGGeometry.defaultAttributes_Point2D(), 3)
    vertices = geometry.vertexDataAsPoint2D()
    self.assertEqual(repr(vertices), '<CuteArray of 3>')
    self.assertEqual(len(vertices), 3)

  #@ ClassInfo

  def test_class_info_refused(self) -> None:
    """One dict at most, and names and values that are text."""
    with self.assertRaises(TypeError) as caught:
      ClassInfo({'a': 'b'}, {'c': 'd'})
    self.assertIn('not 2 arguments', str(caught.exception))
    for wrong in ({5: 'b'}, {'a': 5}, ['a']):
      with self.subTest(wrong=wrong):
        with self.assertRaises(TypeException):
          ClassInfo(wrong)

  #@ PlainValue

  def test_number_of_an_array_that_is_none(self) -> None:
    """One element of an array that is no number, as a text of numpy, stays
    what it is; one that is a number is it."""

    class Element:
      """Stands for one element of an array."""
      shape = ()

      def __init__(self, held: Any) -> None:
        """Takes what it holds."""
        self.held = held

      def item(self) -> Any:
        """Gives it."""
        return self.held

    text = Element('a')
    self.assertIs(PlainValue.ofNumber(text), text)
    self.assertEqual(PlainValue.ofNumber(Element(2.5)), 2.5)

  #@ MakingGuard

  def test_collector_that_ends_alone(self) -> None:
    """The end of the collector with no begin before it, as in the program
    that imports cutienator while the collector runs, changes nothing."""
    from worktoy.mcls.space_hooks import _space_desc
    bound = _space_desc._THREAD.bound
    before = dict(bound)
    self.assertIsNone(getattr(_MAKING, 'noted', None))
    MakingGuard._around('stop', {})
    self.assertEqual(bound, before)
    mark = object()
    MakingGuard._around('start', {})
    bound[-1] = mark
    MakingGuard._around('stop', {})
    self.assertEqual(bound, before)

  #@ EventClasses

  def test_event_of_another_class(self) -> None:
    """The class of an event is found by its type where that is built on the
    class asked for, and where its part is installed; else the class asked
    for is given."""
    self._needs('QtGui')
    from cutienator.QtGui import QHideEvent, QMouseEvent
    hidden = QHideEvent()
    where = hidden._addressAs('QEvent')
    find = EventClasses.findRealClass
    self.assertIs(find(QEvent, where), QHideEvent)
    self.assertIs(find(QMouseEvent, where), QMouseEvent)
    with patch.object(Rituals, 'getComponents', return_value=('QtCore',)):
      self.assertIs(find(QEvent, where), QEvent)

  #@ LentMemory

  def test_view_another_reads(self) -> None:
    """Memory Qt is about to take away is not given up while another view
    reads it, also through one Python cannot release; then it is."""
    room = (ctypes.c_ubyte * 4)(1, 2, 3, 4)
    where = ctypes.addressof(room)
    view = LentMemory.lend(self, where, 4, True)
    self.assertEqual(bytes(view), b'\x01\x02\x03\x04')
    self.assertEqual(LentMemory.addressOf(view), where)
    reading = pickle.PickleBuffer(view)
    with self.assertRaises(BufferError) as caught:
      LentMemory.end(where)
    self.assertIn('still reads it', str(caught.exception))
    self.assertEqual(bytes(view), b'\x01\x02\x03\x04')
    reading.release()
    LentMemory.end(where)
    with self.assertRaises(ValueError):
      bytes(view)
    self.assertIsNone(LentMemory.addressOf(view))

  #@ PutOnObject

  def test_put_in_the_place_of_a_function(self) -> None:
    """Where a function of the program stands on an object of a class of Qt,
    a value is refused, and what takes the function off is named."""
    self._needs('QtWidgets')
    from cutienator.QtCore import QCoreApplication
    from cutienator.QtWidgets import QApplication, QLabel
    self.app = QCoreApplication.instance() or QApplication(sys.argv[:1])
    if not isinstance(self.app, QApplication):
      raise SkipTest('another test made another application')
    label = QLabel('a')
    with self.assertRaises(AttributeError) as caught:
      label.text = 'b'
    self.assertIn("'setText(...)' sets what it gives", str(
        caught.exception))
    label.text = lambda: 'mine'
    self.assertEqual(label.text(), 'mine')
    with self.assertRaises(AttributeError) as caught:
      label.text = 'b'
    self.assertIn(
        "'del' takes off what was put there", str(caught.exception))
    del label.text
    self.assertEqual(label.text(), 'a')

  def test_class_info_called_name(self) -> None:
    """A class statement gives a class info by any word but those worktoy
    and Python keep: 'name' and 'space' are none of them."""
    given = dict(name='a', bases='b', space='c', module='d', author='e')

    class Own(QObject, **given):
      """A class with these."""

    self.assertEqual(Own.getClassInfo(), given)
    meta = Own().metaObject()
    self.assertEqual({
        meta.classInfo(at).name(): meta.classInfo(at).value()
        for at in range(meta.classInfoCount())}, given)

  def test_class_info_that_cannot_be(self) -> None:
    """A class of the program that Qt has no list of is as it was where its
    class infos are refused."""
    from cutienator.QtCore import QPoint
    from cutienator.cute import Signal

    class Place(QPoint):
      """A value class of the program."""

    self.assertIsNone(Signal.__class_lists__.get(Place, None))
    with patch.object(
        Signal, 'settleClass', side_effect=ValueError('refused')):
      with self.assertRaises(ValueError):
        Place.setClassInfo({'a': 'b'})
    self.assertNotIn('__class_info__', vars(Place))
    self.assertNotIn(Place, Signal.__class_lists__)
    for wrong in ({5: 'b'}, {'a': 5}):
      with self.subTest(wrong=wrong):
        with self.assertRaises(TypeException):
          Place.setClassInfo(wrong)
    self.assertNotIn('__class_info__', vars(Place))

  def test_name_of_a_signal_from_beside(self) -> None:
    """A class that inherits a function at the name of a signal of Qt from a
    class before that of Qt has the function there, as Python finds it, with
    forms or without; the other way round it has the signal. Only a class
    writing one itself is refused (2026-12-25)."""

    class Beside(BaseObject):
      """A class of the program alone."""

      @overload(int)
      def timeout(self, number: int) -> int:
        """Has the name of a signal of QTimer."""
        return number

    class Plain(BaseObject):
      """Another, with no forms."""

      def timeout(self, number: int) -> int:
        """Has the name of a signal of QTimer."""
        return number

    for beside in (Beside, Plain):
      class Own(beside, QTimer):
        """A timer with that."""

      class Deeper(Own):
        """One built on it."""

      class Other(QTimer, beside):
        """A timer first."""

      for made in (Own(), Deeper()):
        with self.subTest(made=made):
          self.assertEqual(made.timeout(3), 3)
          self.assertIs(QTimer.isActive(made), False)
      other, heard = Other(), []
      other.timeout.connect(lambda: heard.append(1))
      other.timeout.emit()
      self.assertEqual(heard, [1])
    with self.assertRaises(TypeError) as caught:
      class Writing(QTimer):
        """Writes it itself."""

        @overload(int)
        def timeout(self, number: int) -> int:
          """Has the name of its signal."""
          return number
    self.assertIn("'timeout', the name of a signal", str(caught.exception))

  def test_class_made_with_no_module(self) -> None:
    """A class whose body names no module is checked against no table of a
    package."""
    made = types.new_class('QFoo', (QObject,), {}, lambda space: (
        space.__setitem__('__qt_class__', 'QFoo')))
    self.assertEqual(made.__name__, 'QFoo')
    self.assertTrue(issubclass(made, QObject))
