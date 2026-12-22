"""
TestNothingThere tests what Qt would read through nothing: a QMetaObject
that holds no class, and the end of a property update group that never began
(the ledger's P192).
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import os
import sys
import threading
from typing import TYPE_CHECKING

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import QCoreApplication, QMetaObject, QObject
from cutienator.QtCore import QScopedPropertyUpdateGroup, Qt, QTimer
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover
  from typing import Any, Callable, List


class TestNothingThere(BaseTest):
  """What is refused where Qt looks at nothing itself."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application."""
    cls.app = QCoreApplication.instance() or QCoreApplication(sys.argv[:1])

  def _doubled(self) -> tuple:
    """Gives a timer, one whose interval is twice that, and the list a
    number goes into each time that is calculated."""
    first, second, asked = QTimer(), QTimer(), []  # type: Any, Any, List

    def twice() -> int:
      """Calculates it."""
      asked.append(1)
      return first.bindableInterval().value() * 2

    second.bindableInterval().setBinding(twice)
    second.bindableInterval().value()
    asked.clear()
    return first, second, asked

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QMetaObject   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_meta_object_of_no_class(self) -> None:
    """Each function of one made by 'QMetaObject()' says so, and so does
    handing it to Qt; ending the program was what it did."""
    empty = QMetaObject()
    real = QMetaObject.staticMetaObject(QObject)
    roads = {
        'className': (), 'superClass': (), 'metaType': (),
        'methodCount': (), 'propertyCount': (), 'enumeratorCount': (),
        'classInfoCount': (), 'constructorCount': (), 'userProperty': (),
        'newInstance': (), 'method': (0,), 'property': (0,),
        'enumerator': (0,), 'classInfo': (0,), 'constructor': (0,),
        'indexOfMethod': ('a()',), 'indexOfSignal': ('a()',),
        'indexOfSlot': ('a()',), 'indexOfProperty': ('a',),
        'indexOfEnumerator': ('a',), 'indexOfClassInfo': ('a',),
        'indexOfConstructor': ('a()',), 'tr': ('a', None),
        'inherits': (real,), 'cast': (QObject(),)}
    for name, args in roads.items():
      with self.subTest(function=name):
        with self.assertRaises(ValueError) as caught:
          getattr(empty, name)(*args)
        self.assertIn('holds no class', str(caught.exception))
        getattr(real, name)(*args)
    for road in (lambda: real.inherits(empty), lambda: QMetaObject(empty),
                 lambda: copy.copy(empty)):
      with self.assertRaises(ValueError):
        road()

  def test_a_real_one(self) -> None:
    """One of a class, and its copies, answer as before."""
    real = QTimer().metaObject()
    for one in (real, QMetaObject(real), copy.copy(real),
                copy.deepcopy(real)):
      self.assertEqual(one.className(), 'QTimer')
      self.assertEqual(one.superClass().className(), 'QObject')
      self.assertGreater(one.methodCount(), 5)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Property update groups  # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_an_end_with_no_begin(self) -> None:
    """Refused before the first group, after the last, and in another
    thread than the one a group began in."""
    first, second, asked = self._doubled()
    with self.assertRaises(RuntimeError):
      Qt.endPropertyUpdateGroup()
    Qt.beginPropertyUpdateGroup()
    Qt.beginPropertyUpdateGroup()
    raised = []

    def elsewhere() -> None:
      """Ends one that is none of its own, and one that is."""
      try:
        Qt.endPropertyUpdateGroup()
      except RuntimeError as error:
        raised.append(str(error))
      Qt.beginPropertyUpdateGroup()
      Qt.endPropertyUpdateGroup()

    thread = threading.Thread(target=elsewhere)
    thread.start()
    thread.join()
    self.assertEqual(len(raised), 1)
    self.assertIn('in the same thread', raised[0])
    for interval in (3, 4):
      first.setInterval(interval)
    Qt.endPropertyUpdateGroup()
    self.assertEqual(asked, [])
    Qt.endPropertyUpdateGroup()
    self.assertEqual((asked, second.interval()), ([1], 8))
    with self.assertRaises(RuntimeError):
      Qt.endPropertyUpdateGroup()

  def test_a_scoped_group(self) -> None:
    """It holds back from the line it is made on, until its block ends or
    the object goes; 'endPropertyUpdateGroup' does not end it."""

    def block(first: Any) -> None:
      """The way of Python."""
      with QScopedPropertyUpdateGroup() as group:
        self.assertIsInstance(group, QScopedPropertyUpdateGroup)
        for interval in (3, 4, 5):
          first.setInterval(interval)
        self.assertEqual(asked, [])

    def name(first: Any) -> None:
      """The way of C++."""
      group = QScopedPropertyUpdateGroup()
      for interval in (3, 4, 5):
        first.setInterval(interval)
      with self.assertRaises(RuntimeError):
        Qt.endPropertyUpdateGroup()
      self.assertEqual(asked, [])
      del group

    ways = (block, name)  # type: List[Callable]
    for way in ways:
      with self.subTest(way=way.__doc__):
        timer, second, asked = self._doubled()
        way(timer)
        self.assertEqual((asked, second.interval()), ([1], 10))

  def test_the_end_of_a_block(self) -> None:
    """An exception goes on and the group ends; the object is used once."""
    timer, second, asked = self._doubled()
    group = QScopedPropertyUpdateGroup()
    with self.assertRaises(KeyError):
      with group:
        timer.setInterval(6)
        raise KeyError('of the block')
    self.assertEqual((asked, second.interval()), ([1], 12))
    with self.assertRaises(RuntimeError):
      with group:
        self.fail('its block ended before')  # pragma: no cover

  def test_a_group_of_another_thread(self) -> None:
    """Its block is not ended elsewhere; let go of there, the program is
    told and goes on."""
    box, raised, told = [], [], []

    def begin() -> None:
      """Begins two groups in a thread of its own."""
      box.extend((QScopedPropertyUpdateGroup(),
                  QScopedPropertyUpdateGroup()))

    thread = threading.Thread(target=begin)
    thread.start()
    thread.join()
    with self.assertRaises(RuntimeError) as caught:
      with box[0]:
        raised.append('in the block')
    self.assertIn('in the thread it began in', str(caught.exception))
    self.assertEqual(raised, ['in the block'])
    before, sys.unraisablehook = sys.unraisablehook, told.append
    hook, sys.excepthook = sys.excepthook, lambda *args: told.append(args)
    try:
      box.clear()
      del caught
    finally:
      sys.unraisablehook, sys.excepthook = before, hook
    self.assertEqual(len(told), 2)
