"""
TestQBindable tests 'QBindable', the binding of one property of a
QObject: its value read and written, bindings to functions of Python
that Qt keeps current, the handlers of its changes, and the refusals.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import sys
from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


def _makeApp() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


class TestQBindable(BaseTest):
  """The binding of a property, from Python."""

  def test_value(self) -> None:
    """'value' and 'setValue' read and write the property, in the types
    its getter gives."""
    from cutienator.QtCore import QBindable, QTimer, Qt
    _makeApp()
    timer = QTimer()
    interval = timer.bindableInterval()
    self.assertIsInstance(interval, QBindable)
    self.assertTrue(interval.isValid())
    interval.setValue(40)
    self.assertEqual(timer.interval(), 40)
    self.assertEqual(interval.value(), 40)
    kind = timer.bindableTimerType()
    kind.setValue(Qt.TimerType.PreciseTimer)
    self.assertIs(timer.timerType(), Qt.TimerType.PreciseTimer)
    self.assertIs(kind.value(), Qt.TimerType.PreciseTimer)
    single = QBindable(timer, 'singleShot')
    single.setValue(True)
    self.assertIs(single.value(), True)
    self.assertTrue(timer.isSingleShot())

  def test_objects_and_values(self) -> None:
    """An object by its address, None for none, and a value class of
    Qt, as a list for a QStringList."""
    from cutienator.QtCore import QObject, QPropertyAnimation
    from cutienator.QtCore import QSortFilterProxyModel, QStringListModel
    _makeApp()
    proxy = QSortFilterProxyModel()
    model = QStringListModel()
    source = proxy.bindableSourceModel()
    self.assertIsNone(source.value())
    source.setValue(model)
    self.assertIs(proxy.sourceModel(), model)
    self.assertIs(source.value(), model)
    animation = QPropertyAnimation()
    target = QObject()
    animation.bindableTargetObject().setValue(target)
    self.assertIs(animation.targetObject(), target)
    animation.bindablePropertyName().setValue(b'objectName')
    self.assertEqual(bytes(animation.propertyName()), b'objectName')

  def test_binding(self) -> None:
    """A function of Python as the binding: Qt calls it again as a
    property it reads changes, and the setter ends it."""
    _makeApp()
    from cutienator.QtCore import QTimer, Qt
    fast, slow = QTimer(), QTimer()
    fast.setInterval(10)
    interval = slow.bindableInterval()
    before = interval.setBinding(lambda: fast.interval() * 10)
    self.assertTrue(before.isNull())
    self.assertTrue(interval.hasBinding())
    self.assertEqual(slow.interval(), 100)
    fast.setInterval(25)
    self.assertEqual(slow.interval(), 250)
    slow.bindableTimerType().setBinding(
        lambda: Qt.TimerType.PreciseTimer if fast.interval() < 20
        else Qt.TimerType.VeryCoarseTimer)
    self.assertIs(slow.timerType(), Qt.TimerType.VeryCoarseTimer)
    fast.setInterval(5)
    self.assertIs(slow.timerType(), Qt.TimerType.PreciseTimer)
    slow.setInterval(1)
    self.assertFalse(interval.hasBinding())
    fast.setInterval(30)
    self.assertEqual(slow.interval(), 1)

  def test_binding_taken(self) -> None:
    """A binding taken from one property is set again, and gives back
    the binding there was."""
    from cutienator.QtCore import QTimer
    _makeApp()
    fast, slow = QTimer(), QTimer()
    interval = slow.bindableInterval()
    interval.setBinding(lambda: fast.interval() + 1)
    taken = interval.takeBinding()
    self.assertFalse(interval.hasBinding())
    interval.setBinding(taken)
    fast.setInterval(7)
    self.assertEqual(slow.interval(), 8)

  def test_change_handlers(self) -> None:
    """'onValueChanged' calls as the property changes, 'subscribe' at
    once too, and neither once let go."""
    from cutienator.QtCore import QPropertyChangeHandler, QTimer
    _makeApp()
    timer = QTimer()
    interval = timer.bindableInterval()
    seen = []
    changed = interval.onValueChanged(lambda: seen.append(timer.interval()))
    self.assertIsInstance(changed, QPropertyChangeHandler)
    timer.setInterval(3)
    self.assertEqual(seen, [3])
    subscribed = interval.subscribe(lambda: seen.append('now'))
    self.assertEqual(seen, [3, 'now'])
    noted = interval.addNotifier(lambda: seen.append('noted'))
    timer.setInterval(4)
    self.assertEqual(sorted(map(str, seen)),
                     sorted(map(str, [3, 'now', 4, 'now', 'noted'])))
    del changed, subscribed, noted
    gc.collect()
    timer.setInterval(5)
    self.assertEqual(len(seen), 5)

  def test_raised_in_binding(self) -> None:
    """What the function of a binding raises is raised where Python
    was."""
    from cutienator.QtCore import QTimer
    _makeApp()

    def broken() -> int:
      raise KeyError('broken binding')

    timer = QTimer()
    with self.assertRaises(KeyError):
      timer.bindableInterval().setBinding(broken)

  def test_refusals(self) -> None:
    """A wrong value, a property that is not there, one that is not
    bindable, and one that cannot be written are refused."""
    from cutienator.QtCore import QBindable, QSortFilterProxyModel, QTimer
    _makeApp()
    timer = QTimer()
    with self.assertRaises(TypeException):
      timer.bindableInterval().setValue('ten')
    with self.assertRaises(TypeException):
      timer.bindableInterval().setValue(True)
    with self.assertRaises(TypeException):
      QSortFilterProxyModel().bindableFilterRegularExpression().setValue(3)
    with self.assertRaises(AttributeError):
      QBindable(timer, 'noSuchProperty')
    with self.assertRaises(ValueError):
      QBindable(timer, 'remainingTime')
    with self.assertRaises(RuntimeError):
      timer.bindableActive().setValue(True)
