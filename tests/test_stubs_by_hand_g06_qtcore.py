"""
TestStubsByHandG06QtCore tests the stubs of QtCore written by hand on
2026-12-06 in the group g06: 'QByteArray.fromStdString' and
'QByteArray.toStdString' (std::string is bytes), 'QDateTime.
fromStdTimePoint' (a time point is a datetime) and
'QOperatingSystemVersionBase.isAnyOfType' (a std::initializer_list is
any iterable). They run against the real target files. Where a check
stands on a ritual the target files here do not have yet (one written
by hand on 2026-12-06), it is skipped, saying so: the four horsemen
build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from datetime import datetime, timedelta, timezone
from typing import TYPE_CHECKING

from worktoy.waitaminute.dispatch import DispatchException
from worktoy.waitaminute import TypeException
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable


class TestStubsByHandG06QtCore(BaseTest):
  """The stubs of QtCore written by hand in the group g06."""

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  def test_from_std_string(self) -> None:
    """Bytes in, every one of them, zero bytes too."""
    from cutienator.QtCore import QByteArray
    made = self._orSkip(lambda: QByteArray.fromStdString(b'a\x00bc'))
    self.assertIsInstance(made, QByteArray)
    self.assertEqual(made.size(), 4)
    self.assertEqual(bytes(made), b'a\x00bc')
    empty = QByteArray.fromStdString(b'')
    self.assertEqual(empty.size(), 0)
    self.assertTrue(empty.isEmpty())
    every = bytes(range(256))
    self.assertEqual(bytes(QByteArray.fromStdString(every)), every)
    self.assertEqual(bytes(QByteArray.fromStdString('é')), b'\xc3\xa9')
    with self.assertRaises(DispatchException):
      QByteArray.fromStdString(7)
    with self.assertRaises(DispatchException):
      QByteArray.fromStdString(None)

  def test_to_std_string(self) -> None:
    """Bytes out, every one of them, zero bytes too."""
    from cutienator.QtCore import QByteArray
    array = QByteArray.fromHex(QByteArray(b'61006263'))
    given = self._orSkip(lambda: array.toStdString())
    self.assertIsInstance(given, bytes)
    self.assertEqual(given, b'a\x00bc')
    self.assertEqual(QByteArray().toStdString(), b'')
    self.assertEqual(QByteArray(3, 'x').toStdString(), b'xxx')
    every = bytes(range(256)) * 300
    made = QByteArray.fromStdString(every)
    self.assertEqual(made.toStdString(), every)

  def test_from_std_time_point(self) -> None:
    """A datetime with a time zone, a naive one, the edges."""
    from cutienator.QtCore import QDateTime
    utc = timezone.utc
    moment = datetime(2024, 5, 6, 7, 8, 9, 123000, tzinfo=utc)
    made = self._orSkip(lambda: QDateTime.fromStdTimePoint(moment))
    self.assertIsInstance(made, QDateTime)
    msecs = (moment - datetime(1970, 1, 1, tzinfo=utc)) // timedelta(
        milliseconds=1)
    self.assertEqual(made.toMSecsSinceEpoch(), msecs)
    self.assertEqual(made.toMSecsSinceEpoch(), 1714979289123)
    self.assertEqual(made.offsetFromUtc(), 0)
    epoch = QDateTime.fromStdTimePoint(datetime(1970, 1, 1, tzinfo=utc))
    self.assertEqual(epoch.toMSecsSinceEpoch(), 0)
    before = datetime(1969, 12, 31, 23, 59, 59, 999000, tzinfo=utc)
    self.assertEqual(
        QDateTime.fromStdTimePoint(before).toMSecsSinceEpoch(), -1)
    plus2 = timezone(timedelta(hours=2))
    shifted = datetime(2024, 5, 6, 9, 8, 9, 123000, tzinfo=plus2)
    self.assertEqual(
        QDateTime.fromStdTimePoint(shifted).toMSecsSinceEpoch(), msecs)
    naive = datetime(2024, 5, 6, 7, 8, 9, 123000)
    expected = int(round(naive.timestamp() * 1000))
    self.assertEqual(
        QDateTime.fromStdTimePoint(naive).toMSecsSinceEpoch(), expected)
    first = datetime(1, 1, 1, tzinfo=utc)
    last = datetime(9999, 12, 31, 23, 59, 59, 999000, tzinfo=utc)
    for each in (first, last):
      since = (each - datetime(1970, 1, 1, tzinfo=utc)) // timedelta(
          milliseconds=1)
      got = QDateTime.fromStdTimePoint(each).toMSecsSinceEpoch()
      self.assertEqual(got, since)

  def test_from_std_time_point_refused(self) -> None:
    """What C++ refuses is refused before C++."""
    from cutienator.QtCore import QDateTime
    utc = timezone.utc
    with self.assertRaises(ValueError):
      QDateTime.fromStdTimePoint(datetime(2024, 5, 6, 0, 0, 0, 1500,
                                          tzinfo=utc))
    odd = timezone(timedelta(microseconds=1))
    with self.assertRaises(ValueError):
      QDateTime.fromStdTimePoint(datetime(2024, 5, 6, tzinfo=odd))
    with self.assertRaises(TypeException):
      QDateTime.fromStdTimePoint(5)
    with self.assertRaises(TypeException):
      QDateTime.fromStdTimePoint(None)
    with self.assertRaises(TypeException):
      QDateTime.fromStdTimePoint(timedelta(1))

  def test_is_any_of_type(self) -> None:
    """Any iterable of OSType, static and on a version."""
    from cutienator.QtCore import QOperatingSystemVersionBase as Base
    OSType = Base.OSType
    found = self._orSkip(
        lambda: Base.isAnyOfType([OSType.MacOS, OSType.IOS], OSType.IOS))
    self.assertIs(found, True)
    self.assertIs(
        Base.isAnyOfType([OSType.MacOS, OSType.IOS], OSType.Windows),
        False)
    self.assertIs(Base.isAnyOfType([], OSType.Unknown), False)
    self.assertIs(Base.isAnyOfType((), OSType.Windows), False)
    self.assertIs(
        Base.isAnyOfType((t for t in [OSType.Android]), OSType.Android),
        True)
    self.assertIs(Base.isAnyOfType({OSType.TvOS}, OSType.TvOS), True)
    every = [*OSType]
    for each in every:
      self.assertIs(Base.isAnyOfType(every, each), True)
    self.assertIs(Base.isAnyOfType([OSType(42)], OSType(42)), True)
    self.assertIs(Base.isAnyOfType([OSType(42)], OSType(43)), False)
    many = [OSType.Windows] * 1000 + [OSType.HarmonyOS]
    self.assertIs(Base.isAnyOfType(many, OSType.HarmonyOS), True)
    current = Base.current()
    self.assertIs(current.isAnyOfType([current.type()]), True)
    self.assertIs(current.isAnyOfType([]), False)
    others = [t for t in every if t is not current.type()]
    self.assertIs(current.isAnyOfType(others), False)
    made = Base(OSType.WatchOS, 9)
    self.assertIs(made.isAnyOfType([OSType.IOS, OSType.WatchOS]), True)
    self.assertIs(made.isAnyOfType([OSType.IOS]), False)

  def test_is_any_of_type_refused(self) -> None:
    """What C++ refuses is refused before C++."""
    from cutienator.QtCore import QOperatingSystemVersionBase as Base
    OSType = Base.OSType
    with self.assertRaises(TypeException):
      Base.isAnyOfType(5, OSType.Windows)
    with self.assertRaises(TypeException):
      Base.isAnyOfType([1], OSType.Windows)
    with self.assertRaises(TypeException):
      Base.isAnyOfType([OSType.Windows, None], OSType.Windows)
    with self.assertRaises(TypeException):
      Base().isAnyOfType([OSType.Windows, 'Windows'])
    with self.assertRaises(OverflowError):
      Base.isAnyOfType([OSType(2 ** 40)], OSType.Windows)
    with self.assertRaises(OverflowError):
      Base.isAnyOfType([OSType.Windows], OSType(-2 ** 31 - 1))
    with self.assertRaises(DispatchException):
      Base.isAnyOfType([OSType.Windows])
