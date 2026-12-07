"""
TestLedgerByHandQtcore1 tests the functions of QtCore written by hand on
2026-12-07 in the place of their stubs, group qtcore-1 of the ledger:
QMetaType.registerNormalizedTypedef, QTimeZone.transitions with its list
'QList[QTimeZone.OffsetData]', QVariantAnimation.keyValues and
setKeyValues, QtPrivate.QPropertyBindingData.notifyObserver_helper,
QLocale.weekdays with its list 'QList[Qt.DayOfWeek]', and
QOperatingSystemVersionBase.current_impl. They run against the real target
files. Where a check stands on a ritual written by hand on 2026-12-07,
which the target files here do not have yet, it is skipped, saying so: the
four horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable

#  2024-01-01 and 2025-01-01, at midnight in UTC, and the two changes of
#  Copenhagen's time between them: 2024-03-31 and 2024-10-27, at 01:00 UTC.
NEW_YEAR_2024 = 1704067200
NEW_YEAR_2025 = 1735689600
SUMMER_2024 = 1711846800
WINTER_2024 = 1729990800


def _app() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


class TestLedgerByHandQtcore1(BaseTest):
  """The missing items of group qtcore-1, written by hand."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants."""
    cls.app = _app()

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  #  QMetaType

  def test_register_normalized_typedef(self) -> None:
    """A second name of a type is known to Qt; the first type stays."""
    from cutienator.QtCore import QByteArray, QMetaType
    name = 'CuteLedgerQtcore1Number'
    self.assertEqual(QMetaType.type(name), 0)
    whole = QMetaType(QMetaType.Type.Int)
    QMetaType.registerNormalizedTypedef(QByteArray(name.encode()), whole)
    self.assertEqual(QMetaType.type(name), whole.id())
    #  Qt keeps the first type given a name.
    QMetaType.registerNormalizedTypedef(
        QByteArray(name.encode()), QMetaType(QMetaType.Type.Double))
    self.assertEqual(QMetaType.type(name), whole.id())
    #  A type that is not valid is not given the name.
    QMetaType.registerNormalizedTypedef(
        QByteArray(b'CuteLedgerQtcore1Nothing'), QMetaType())
    self.assertEqual(QMetaType.type('CuteLedgerQtcore1Nothing'), 0)

  def test_register_normalized_typedef_refused(self) -> None:
    """Bytes, or no QMetaType, are refused before C++."""
    from cutienator.QtCore import QByteArray, QMetaType
    with self.assertRaises(TypeException):
      QMetaType.registerNormalizedTypedef(
          b'CuteLedgerQtcore1Bytes', QMetaType(QMetaType.Type.Int))
    with self.assertRaises(Exception):
      QMetaType.registerNormalizedTypedef(QByteArray(b'x'), 2)
    self.assertEqual(QMetaType.type('CuteLedgerQtcore1Bytes'), 0)

  #  QTimeZone

  def test_transitions(self) -> None:
    """Copenhagen changes its time twice in 2024, UTC never."""
    from cutienator.QtCore import QByteArray, QDateTime, QList, QTimeZone
    utc = QTimeZone.utc()
    zone = QTimeZone(QByteArray(b'Europe/Copenhagen'))
    if not zone.isValid() or not zone.hasTransitions():
      self.skipTest('no time zone data for Europe/Copenhagen here')
    begin = QDateTime.fromSecsSinceEpoch(NEW_YEAR_2024, utc)
    end = QDateTime.fromSecsSinceEpoch(NEW_YEAR_2025, utc)
    found = zone.transitions(begin, end)
    self.assertIsInstance(found, QList[QTimeZone.OffsetData])
    #  The list's rituals are of 2026-12-07 too: the first read is checked.
    self.assertEqual(self._orSkip(lambda: len(found)), 2)
    summer, winter = found[0], found[1]
    self.assertIsInstance(summer, QTimeZone.OffsetData)
    self.assertEqual(summer.atUtc.toSecsSinceEpoch(), SUMMER_2024)
    self.assertEqual(summer.offsetFromUtc, 7200)
    self.assertEqual(summer.daylightTimeOffset, 3600)
    self.assertEqual(winter.atUtc.toSecsSinceEpoch(), WINTER_2024)
    self.assertEqual(winter.offsetFromUtc, 3600)
    self.assertEqual(winter.daylightTimeOffset, 0)
    self.assertEqual(len(utc.transitions(begin, end)), 0)

  def test_offset_data_list_made_in_python(self) -> None:
    """A list of OffsetData is made of Python's list and read back."""
    from cutienator.QtCore import QList, QTimeZone
    first = QTimeZone.OffsetData()
    first.offsetFromUtc = 3600
    second = QTimeZone.OffsetData()
    second.offsetFromUtc = -18000
    made = QList[QTimeZone.OffsetData]([first, second])
    #  The C++ list is made at the first use.
    self.assertEqual(self._orSkip(lambda: len(made)), 2)
    self.assertEqual([one.offsetFromUtc for one in made], [3600, -18000])

  def test_transitions_refused(self) -> None:
    """Anything but two QDateTime is refused before C++."""
    from cutienator.QtCore import QTimeZone
    with self.assertRaises(Exception):
      QTimeZone.utc().transitions(1, 2)

  #  QVariantAnimation

  def test_key_values(self) -> None:
    """Pairs set are read back in the order of their steps."""
    from cutienator.QtCore import QVariant, QVariantAnimation
    animation = QVariantAnimation()
    self.assertEqual(self._orSkip(animation.keyValues), [])
    animation.setKeyValueAt(0.0, 0)
    animation.setKeyValueAt(1.0, 10)
    pairs = animation.keyValues()
    self.assertEqual([step for step, _ in pairs], [0.0, 1.0])
    self.assertEqual([value.value() for _, value in pairs], [0, 10])
    self.assertTrue(all(isinstance(value, QVariant) for _, value in pairs))
    self._orSkip(lambda: animation.setKeyValues(
        [(1.0, 10), (0.0, 'x'), [0.5, QVariant(5)], (1, 20)]))
    pairs = animation.keyValues()
    self.assertEqual([step for step, _ in pairs], [0.0, 0.5, 1.0, 1.0])
    self.assertEqual([value.value() for _, value in pairs],
                     ['x', 5, 10, 20])
    self.assertEqual(animation.keyValueAt(0.5).value(), 5)
    animation.setKeyValues(())
    self.assertEqual(animation.keyValues(), [])

  def test_set_key_values_refused(self) -> None:
    """What is no list of pairs of a step and a value is refused, and the
    key values stay as they were."""
    from cutienator.QtCore import QVariantAnimation
    animation = QVariantAnimation()
    animation.setKeyValueAt(0.25, 7)
    for bad in (5, [1], [(0.5,)], ['ab'], [(0.5, 1, 2)]):
      with self.assertRaises(TypeError):
        animation.setKeyValues(bad)
    for bad in ([('a', 1)], [(None, 1)], [(0.5, object())], [(True, 1)]):
      with self.assertRaises(TypeException):
        animation.setKeyValues(bad)
    #  Qt says the steps are from 0 to 1, and sorts the pairs by them.
    for bad in ([(-0.5, 1)], [(1.5, 1)], [(2, 1)], [(float('nan'), 1)]):
      with self.assertRaises(ValueError):
        animation.setKeyValues(bad)
    with self.assertRaises(OverflowError):
      animation.setKeyValues([(10 ** 400, 1)])
    pairs = self._orSkip(animation.keyValues)
    self.assertEqual([(step, value.value()) for step, value in pairs],
                     [(0.25, 7)])

  #  QtPrivate.QPropertyBindingData

  def test_notify_observer_helper(self) -> None:
    """With no observer Qt evaluates nothing and keeps what was given."""
    from cutienator.QtCore import QPropertyBindingPrivatePtr
    from cutienator.QtCore import QPropertyObserverPointer, QtPrivate
    data = QtPrivate.QPropertyBindingData()
    observer = QPropertyObserverPointer()
    Result = QtPrivate.QPropertyBindingData.NotificationResult
    result, left = self._orSkip(
        lambda: data.notifyObserver_helper(None, None, observer, []))
    self.assertIs(result, Result.Evaluated)
    self.assertEqual(left, [])
    given = (QPropertyBindingPrivatePtr(), QPropertyBindingPrivatePtr())
    result, left = data.notifyObserver_helper(None, None, observer, given)
    self.assertIs(result, Result.Evaluated)
    self.assertEqual(len(left), 2)
    for one in left:
      self.assertIsInstance(one, QPropertyBindingPrivatePtr)
      self.assertFalse(one)

  def test_notify_observer_helper_refused(self) -> None:
    """What is no iterable of QPropertyBindingPrivatePtr is refused."""
    from cutienator.QtCore import QPropertyObserverPointer, QtPrivate
    data = QtPrivate.QPropertyBindingData()
    observer = QPropertyObserverPointer()
    for bad in (5, [3], [None]):
      with self.assertRaises(TypeException):
        data.notifyObserver_helper(None, None, observer, bad)

  #  QLocale

  def test_weekdays(self) -> None:
    """The work days of a locale, as a cute list of Qt.DayOfWeek."""
    from cutienator.QtCore import QList, QLocale, Qt
    days = QLocale('en_US').weekdays()
    self.assertIsInstance(days, QList[Qt.DayOfWeek])
    self.assertEqual(self._orSkip(lambda: list(days)), [
        Qt.DayOfWeek.Monday, Qt.DayOfWeek.Tuesday, Qt.DayOfWeek.Wednesday,
        Qt.DayOfWeek.Thursday, Qt.DayOfWeek.Friday])
    self.assertIn(Qt.DayOfWeek.Sunday, list(QLocale('ar_SA').weekdays()))

  def test_day_of_week_list_made_in_python(self) -> None:
    """A list of Qt.DayOfWeek is made of Python's list and read back,
    once the file of QLocale, which completes the list, is brought in."""
    from cutienator.QtCore import QList, QLocale, Qt
    self.assertTrue(callable(QLocale.weekdays))
    given = [Qt.DayOfWeek.Sunday, Qt.DayOfWeek.Saturday]
    made = QList[Qt.DayOfWeek](given)
    #  The C++ list is made at the first use.
    self.assertEqual(self._orSkip(lambda: len(made)), 2)
    self.assertEqual(list(made), given)

  #  QOperatingSystemVersionBase

  def test_current_impl(self) -> None:
    """Qt's own code asked afresh gives what 'current' kept."""
    from cutienator.QtCore import QOperatingSystemVersionBase
    kept = QOperatingSystemVersionBase.current()
    asked = self._orSkip(QOperatingSystemVersionBase.current_impl)
    self.assertIsInstance(asked, QOperatingSystemVersionBase)
    self.assertIsNot(asked, kept)
    self.assertEqual(asked.type(), kept.type())
    self.assertEqual(asked.type(), QOperatingSystemVersionBase.currentType())
    self.assertEqual(
        (asked.majorVersion(), asked.minorVersion(), asked.microVersion()),
        (kept.majorVersion(), kept.minorVersion(), kept.microVersion()))
    if sys.platform.startswith('linux'):
      self.assertEqual(asked.segmentCount(), 0)
