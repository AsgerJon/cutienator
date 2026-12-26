"""
TestSmallParts asks the small classes of QtCore that others hand out or
take: a day in another calendar, the bytes of a number for good, a seed, a
curve, the clocks and what they say now. The answers are those of C++. By
hand: Charon has no words for such a value, or its answer changes.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import time
from array import array

from worktoy.work_test import BaseTest

from cutienator.QtCore import QAnimationDriver, QByteArray, QCalendar
from cutienator.QtCore import QCborArray, QCborStreamReader
from cutienator.QtCore import QCborStreamWriter, QCborValue
from cutienator.QtCore import QCborValueConstRef, QCborValueRef
from cutienator.QtCore import QCoreApplication, QDate, QDateTime
from cutienator.QtCore import QDirListing, QEasingCurve, QElapsedTimer
from cutienator.QtCore import QEvent, QHashSeed, QMetaMethod, QMetaObject
from cutienator.QtCore import QPointF, QRandomGenerator
from cutienator.QtCore import QRandomGenerator64, QSysInfo, QTime, QTimer
from cutienator.QtCore import QTimeZone, QUuid, Qt


class TestSmallParts(BaseTest):
  """The values that stand in others, and those of the moment."""

  @classmethod
  def setUpClass(cls) -> None:
    """Animations want an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def test_calendars(self) -> None:
    """The first of January 2026 as Julius Caesar counted, and back."""
    old = QCalendar(QCalendar.System.Julian)
    parts = old.partsFromDate(QDate(2026, 1, 1))
    self.assertEqual((parts.year, parts.month, parts.day), (2025, 12, 19))
    self.assertTrue(parts.isValid())
    self.assertEqual(old.dateFromParts(parts), QDate(2026, 1, 1))
    kind = QCalendar.YearMonthDay
    self.assertFalse(kind().isValid())
    one = kind(1926, 12, 26)
    same = kind(one)
    one.year = 1900
    self.assertEqual((same.year, same.month, same.day), (1926, 12, 26))
    #  The century in which that day is a Saturday.
    self.assertEqual(
        QCalendar().matchCenturyToWeekday(same, 6), QDate(2026, 12, 26))

  def test_calendar_of_no_system(self) -> None:
    """A number no calendar has makes none."""
    nothing = QCalendar.SystemId()
    self.assertFalse(nothing.isValid())
    self.assertEqual(
        nothing.index(), 2 ** (8 * ctypes.sizeof(ctypes.c_size_t)) - 1)
    self.assertFalse(QCalendar.SystemId(nothing).isValid())
    self.assertFalse(QCalendar(nothing).isValid())
    self.assertTrue(QCalendar().isValid())

  def test_bytes_read_back(self) -> None:
    """What base 64 gave, and whether it was that."""
    good = QByteArray.fromBase64Encoding(QByteArray(b'YWI='))
    bad = QByteArray.fromBase64Encoding(
        QByteArray(b'Y!'),
        QByteArray.Base64Option.AbortOnBase64DecodingErrors)
    self.assertTrue(good)
    self.assertFalse(bad)
    self.assertFalse(good == bad)
    self.assertTrue(good != bad)
    same = type(good)(good)
    self.assertTrue(good == same)
    good.swap(bad)
    self.assertFalse(good)
    self.assertEqual(bad.decoded, QByteArray(b'ab'))
    self.assertFalse(good == same)

  def test_number_for_good(self) -> None:
    """A QUuid of 16 bytes, from either end, and one of this moment."""
    held = QUuid('{00010203-0405-0607-0809-0a0b0c0d0e0f}')
    parts = held.toBytes()
    self.assertEqual(QUuid(parts), held)
    self.assertEqual(QUuid(QUuid.Id128Bytes(parts)), held)
    self.assertEqual(
        QUuid(parts, QSysInfo.Endian.LittleEndian),
        QUuid('{0f0e0d0c-0b0a-0908-0706-050403020100}'))
    self.assertNotEqual(QUuid(QUuid.Id128Bytes()), held)
    before = int(time.time() * 1000)
    one, other = QUuid.createUuidV7(), QUuid.createUuidV7()
    self.assertEqual(one.version().value, 7)
    self.assertNotEqual(one, other)
    #  Its first 48 bits are the milliseconds since 1970.
    stamp = int.from_bytes(bytes(one.toRfc4122())[:6], 'big')
    self.assertLess(abs(stamp - before), 60000)

  def test_seeds(self) -> None:
    """The one of all hashes, and numbers that follow from others."""
    self.assertEqual(int(QHashSeed(5)), 5)
    self.addCleanup(QHashSeed.resetRandomGlobalSeed)
    QHashSeed.setDeterministicGlobalSeed()
    self.assertEqual(int(QHashSeed.globalSeed()), 0)
    QHashSeed.resetRandomGlobalSeed()
    self.assertNotEqual(int(QHashSeed.globalSeed()), 0)
    held = array('I', [1, 2, 3])
    one = QRandomGenerator(held, 3)
    self.assertEqual(
        [one.generate(), one.generate()], [1710881851, 703781052])
    place = held.buffer_info()[0]
    self.assertEqual(
        QRandomGenerator(place, place + 8).generate(), 3232623227)
    self.assertEqual(
        QRandomGenerator64(place, place + 12).generate(),
        3022716603595357243)
    with self.assertRaises(ValueError):
      QRandomGenerator(place, place + 7)

  def test_curves(self) -> None:
    """One of two points, as the web writes it, and one of the program."""
    one = QEasingCurve.fromCubicBezier(QPointF(0.25, 0.1), QPointF(0.25, 1))
    self.assertEqual(one.type(), QEasingCurve.Type.BezierSpline)
    self.assertEqual(
        [round(one.valueForProgress(x), 5) for x in (0, 0.5, 1)],
        [0, 0.80241, 1])
    self.assertEqual(
        [*one.toCubicSpline()],
        [QPointF(0.25, 0.1), QPointF(0.25, 1), QPointF(1, 1)])
    double = ctypes.CFUNCTYPE(ctypes.c_double, ctypes.c_double)
    square = double(lambda x: x * x)
    place = ctypes.cast(square, ctypes.c_void_p).value
    one = QEasingCurve()
    self.assertIsNone(one.customType())
    one.setCustomType(place)
    self.assertEqual(one.type(), QEasingCurve.Type.Custom)
    self.assertEqual(one.customType(), place)
    self.assertEqual(one.valueForProgress(0.5), 0.25)

  def test_marked_events(self) -> None:
    """The marks that say which class an event is of."""
    kind = QEvent.Type
    for tag, pointer in ((QEvent.InputEventTag, False),
                         (QEvent.PointerEventTag, True)):
      with self.subTest(tag=tag.__name__):
        one = QEvent(kind.MouseMove, tag(tag()))
        self.assertTrue(one.isInputEvent())
        self.assertEqual(one.isPointerEvent(), pointer)
        self.assertFalse(one.isSinglePointEvent())
    single = QEvent.SinglePointEventTag
    self.assertIsNot(single(single()), None)
    first, second = QEvent.registerEventType(), QEvent.registerEventType()
    self.assertNotEqual(first, second)
    for each in (first, second):
      self.assertGreaterEqual(each, kind.User.value)
      self.assertLessEqual(each, kind.MaxUser.value)
    self.assertEqual(QEvent.registerEventType(-7) > 0, True)

  def test_time_now(self) -> None:
    """The day, the time and the zone, by Python's clock."""
    for _ in range(3):
      begin = time.time()
      seconds = QDateTime.currentSecsSinceEpoch()
      thousandths = QDateTime.currentMSecsSinceEpoch()
      stamp = QDateTime.currentDateTime(QTimeZone(QByteArray(b'Asia/Tokyo')))
      day, hour = QDate.currentDate(), QTime.currentTime()
      whole = QDateTime.currentDateTime()
      end = time.time()
      if whole.date() == day:
        break
    self.assertTrue(int(begin) <= seconds <= int(end) + 1)
    self.assertTrue(begin * 1000 - 2 <= thousandths <= end * 1000 + 2)
    self.assertEqual(stamp.timeZone().id(), QByteArray(b'Asia/Tokyo'))
    self.assertEqual(stamp.offsetFromUtc(), 9 * 3600)
    self.assertTrue(int(begin) <= stamp.toSecsSinceEpoch() <= int(end) + 1)
    self.assertEqual(day, whole.date())
    self.assertLess(abs(hour.msecsTo(whole.time())), 60000)
    zone = QTimeZone.systemTimeZoneId()
    self.assertTrue(QTimeZone.isTimeZoneIdAvailable(zone), zone)

  def test_zones(self) -> None:
    """Summer and winter in Copenhagen, and when they change."""
    one = QTimeZone(QByteArray(b'Europe/Copenhagen'))
    noon = QDateTime(QDate(2026, 7, 1), QTime(12, 0), QTimeZone.UTC)

    def says(data: QTimeZone.OffsetData) -> tuple:
      """What stands in it, the time as text."""
      return (data.atUtc.toString(Qt.DateFormat.ISODate), data.offsetFromUtc,
              data.standardTimeOffset, data.daylightTimeOffset)

    summer = one.offsetData(noon)
    self.assertEqual(
        says(summer), ('2026-07-01T12:00:00Z', 7200, 3600, 3600))
    self.assertEqual(says(type(summer)(summer)), says(summer))
    self.assertEqual(
        says(one.nextTransition(noon)),
        ('2026-10-25T01:00:00Z', 3600, 3600, 0))
    self.assertEqual(
        says(one.previousTransition(noon)),
        ('2026-03-29T01:00:00Z', 7200, 3600, 3600))

  def test_stopwatch(self) -> None:
    """It runs, and begins anew."""
    one = QElapsedTimer()
    self.assertFalse(one.isValid())
    one.start()
    time.sleep(0.02)
    first = one.nsecsElapsed()
    self.assertGreaterEqual(first, 19000000)
    self.assertGreaterEqual(one.durationElapsed(), first)
    self.assertGreaterEqual(one.restart(), 19)
    self.assertLess(one.nsecsElapsed(), one.msecsSinceReference() * 10 ** 6)

  def test_driver(self) -> None:
    """The one that moves all animations of the program, and its clock."""
    one = QAnimationDriver()
    self.assertEqual(one.elapsed(), 0)
    one.install()
    self.assertFalse(one.isRunning())
    told = []
    one.started.connect(lambda: told.append('started'))
    one.stopped.connect(lambda: told.append('stopped'))
    one.start()
    self.assertTrue(one.isRunning())
    time.sleep(0.01)
    self.assertGreater(one.elapsed(), 8)
    one.stop()
    self.assertEqual((one.elapsed(), told), (0, ['started', 'stopped']))
    one.uninstall()

  def test_cbor_in_place(self) -> None:
    """A value of a list written into a stream from where it stands."""
    held = QCborArray([QCborValue(1), QCborValue(2.5), QCborValue('x')])
    data = QByteArray()
    writer = QCborStreamWriter(data)
    first = held.begin()[1]
    self.assertIs(type(first), QCborValueRef)
    QCborValueRef(first).toCbor(writer)
    last = held.constBegin()[2]
    self.assertIs(type(last), QCborValueConstRef)
    last.toCbor(writer)
    self.assertEqual(bytes(data).hex(), 'fb40040000000000006178')
    self.assertEqual(
        QCborValue.fromCbor(QCborStreamReader(data)), QCborValue(2.5))
    self.assertEqual(
        QCborValue.fromCbor(b'\x82\x01\x02'),
        QCborValue(QCborArray([QCborValue(1), QCborValue(2)])))
    less = Qt.strong_ordering.less
    small, large = held.constBegin()[0], held.constBegin()[1]
    self.assertEqual(
        QCborValueConstRef.compareThreeWay_helper(small, large), less)
    self.assertEqual(QCborValueConstRef.compareThreeWay_helper(
        small, QCborValue('a')), less)
    self.assertEqual(large.concrete(), QCborValue(2.5))

  def test_ends_and_ties(self) -> None:
    """The end of a listing equals every other, and a connection may trade
    places with none."""
    end = QDirListing.sentinel()
    self.assertTrue(end == QDirListing.sentinel(end))
    self.assertFalse(end != QDirListing('.').end())
    one, heard = QTimer(), []
    made = one.timeout.connect(lambda: heard.append(1))
    self.assertTrue(made)
    none = QMetaObject.Connection()
    self.assertFalse(none)
    none.swap(made)
    self.assertTrue(QMetaObject.Connection(none))
    self.assertFalse(made)

  def test_data_of_a_method(self) -> None:
    """The numbers moc wrote for a method."""
    meta = QMetaObject.staticMetaObject(QTimer)
    one = meta.method(meta.indexOfMethod('start(int)'))
    data = QMetaMethod.Data(one.data)
    self.assertEqual(data.argc(), 1)
    self.assertTrue(data == one.data)
    other = meta.method(meta.indexOfMethod('stop()')).data
    self.assertEqual(other.argc(), 0)
    self.assertFalse(data == other)
    self.assertNotEqual(data.name(), other.name())
    self.assertNotEqual(data.parameters(), other.parameters())
    self.assertEqual(data.tag(), other.tag())
    self.assertEqual(data.flags(), other.flags())
    self.assertNotEqual(data.metaTypeOffset(), other.metaTypeOffset())
