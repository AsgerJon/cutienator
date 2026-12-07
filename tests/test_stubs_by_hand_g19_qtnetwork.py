"""
TestStubsByHandG19QtNetwork tests the functions of QtNetwork written by
hand on 2026-12-06 in place of their stubs: QHostAddress.parseSubnet,
QHttpHeaderRangeSet.ranges and setRanges, and QHttpHeaders.intValues,
dateTimeValues, fromListOfPairs and toListOfPairs. They run against the
real target files. Where a check stands on a ritual the target files here
do not have yet (one written by hand on 2026-12-06), it is skipped, saying
so: the four horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable


def _app() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


class TestStubsByHandG19QtNetwork(BaseTest):
  """The functions of QtNetwork written by hand in place of stubs."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which some of Qt's classes want."""
    cls.app = _app()

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  def _rangeHeaders(self) -> Any:
    """Gives headers with a 'Range' header of three ranges, the last one
    with no end, and the one before with no start."""
    from cutienator.QtNetwork import QHttpHeaders
    headers = QHttpHeaders()
    headers.append(
        QHttpHeaders.WellKnownHeader.Range, 'bytes=0-99,-50,200-')
    return headers

  #  QHostAddress.parseSubnet

  def test_parse_subnet(self) -> None:
    """An address of version 4 and 6, with a length and with a mask."""
    from cutienator.QtNetwork import QHostAddress
    address, netmask = self._orSkip(
        lambda: QHostAddress.parseSubnet('10.0.0.0/8'))
    self.assertIsInstance(address, QHostAddress)
    self.assertEqual(address.toString(), '10.0.0.0')
    self.assertEqual(netmask, 8)
    address, netmask = QHostAddress.parseSubnet(
        '192.168.1.0/255.255.255.0')
    self.assertEqual(address.toString(), '192.168.1.0')
    self.assertEqual(netmask, 24)
    address, netmask = QHostAddress.parseSubnet('2001:db8::/32')
    self.assertEqual(address.toString(), '2001:db8::')
    self.assertEqual(netmask, 32)
    found = QHostAddress.parseSubnet('10.1.2.3/8')
    self.assertIsInstance(found, tuple)
    self.assertEqual(len(found), 2)
    self.assertTrue(QHostAddress('10.200.0.1').isInSubnet(*found))

  def test_parse_subnet_refused(self) -> None:
    """Text Qt cannot read gives what Qt gives; no text is refused."""
    from cutienator.QtNetwork import QHostAddress
    with self.assertRaises(TypeError):
      QHostAddress.parseSubnet(8)
    with self.assertRaises(TypeError):
      QHostAddress.parseSubnet(None)
    address, netmask = self._orSkip(
        lambda: QHostAddress.parseSubnet('not a subnet'))
    self.assertTrue(address.isNull())
    self.assertEqual(netmask, -1)
    address, netmask = QHostAddress.parseSubnet('')
    self.assertTrue(address.isNull())
    self.assertEqual(netmask, -1)

  #  QHttpHeaderRangeSet.ranges and setRanges

  def test_ranges(self) -> None:
    """The ranges of a set, copies in a list of Python."""
    from cutienator.QtNetwork import QHttpHeaderRangeSpec
    ranges = self._rangeHeaders().rangeValues()
    self.assertIsNotNone(ranges)
    found = self._orSkip(lambda: ranges.ranges())
    self.assertIsInstance(found, list)
    self.assertEqual(len(found), 3)
    for one in found:
      self.assertIsInstance(one, QHttpHeaderRangeSpec)
    self.assertEqual((found[0].start, found[0].end), (0, 99))
    self.assertEqual((found[1].start, found[1].end), (None, 50))
    self.assertEqual((found[2].start, found[2].end), (200, None))

  def test_ranges_empty(self) -> None:
    """A set of no ranges gives an empty list."""
    from cutienator.QtNetwork import QHttpHeaderRangeSet
    found = self._orSkip(lambda: QHttpHeaderRangeSet().ranges())
    self.assertEqual(found, [])

  def test_set_ranges(self) -> None:
    """Ranges from a list, a tuple and a generator; Qt keeps copies."""
    from cutienator.QtNetwork import QHttpHeaderRangeSet
    ranges = self._rangeHeaders().rangeValues()
    found = self._orSkip(lambda: ranges.ranges())
    other = QHttpHeaderRangeSet()
    other.setRanges(found)
    self.assertTrue(other == ranges)
    other.setRanges(tuple(found[:1]))
    self.assertEqual(len(other.ranges()), 1)
    self.assertEqual(other.ranges()[0].end, 99)
    other.setRanges(one for one in reversed(found))
    self.assertEqual(
        [one.start for one in other.ranges()], [200, None, 0])
    other.setRanges(other.ranges())
    self.assertEqual(len(other.ranges()), 3)
    other.setRanges([])
    self.assertEqual(other.ranges(), [])
    self.assertEqual(len(ranges.ranges()), 3)

  def test_set_ranges_refused(self) -> None:
    """No iterable, or an element that is no range, is refused."""
    from worktoy.waitaminute import TypeException
    from cutienator.QtNetwork import (QHttpHeaderRangeSet,
                                      QHttpHeaderRangeSpec)
    ranges = self._rangeHeaders().rangeValues()
    with self.assertRaises(TypeException):
      ranges.setRanges(5)
    with self.assertRaises(TypeException):
      ranges.setRanges([QHttpHeaderRangeSpec(), 'bytes=0-1'])
    with self.assertRaises(TypeException):
      ranges.setRanges([None])
    with self.assertRaises(TypeException):
      ranges.setRanges([QHttpHeaderRangeSet()])
    found = self._orSkip(lambda: ranges.ranges())
    self.assertEqual(len(found), 3)

  #  QHttpHeaders.intValues and dateTimeValues

  def test_int_values(self) -> None:
    """The values that are whole numbers, in a QList['qint64']."""
    from cutienator.QtCore import QList
    from cutienator.QtNetwork import QHttpHeaders
    headers = QHttpHeaders()
    headers.append('X-Count', '5')
    headers.append('X-Count', 'many')
    headers.append('x-count', '9223372036854775807')
    headers.append(QHttpHeaders.WellKnownHeader.ContentLength, '-12')
    found = self._orSkip(lambda: headers.intValues('x-count'))
    self.assertIsInstance(found, QList['qint64'])
    self.assertEqual(list(found), [5, 2 ** 63 - 1])
    #  Qt compares the name as given with the names it keeps, in lower
    #  case, where 'intValue' takes it in any case.
    self.assertIsNone(headers.intValues('X-Count'))
    self.assertEqual(headers.intValue('X-Count'), 5)
    found = headers.intValues(QHttpHeaders.WellKnownHeader.ContentLength)
    self.assertEqual(list(found), [-12])
    self.assertIsNone(headers.intValues('X-Missing'))
    headers.append('X-Text', 'none')
    self.assertIsNone(headers.intValues('x-text'))
    self.assertIsNone(
        headers.intValues(QHttpHeaders.WellKnownHeader.Age))
    with self.assertRaises(TypeError):
      headers.intValues(None)
    with self.assertRaises(TypeError):
      headers.intValues(['x-count'])

  def test_date_time_values(self) -> None:
    """The values that are dates, in a list of Python of QDateTime."""
    from cutienator.QtCore import QDateTime
    from cutienator.QtNetwork import QHttpHeaders
    headers = QHttpHeaders()
    date = QHttpHeaders.WellKnownHeader.Date
    headers.append(date, 'Sun, 06 Nov 1994 08:49:37 GMT')
    headers.append(date, 'not a date')
    headers.append(date, 'Mon, 07 Nov 1994 08:49:37 GMT')
    found = self._orSkip(lambda: headers.dateTimeValues(date))
    self.assertIsInstance(found, list)
    self.assertEqual(len(found), 2)
    for one in found:
      self.assertIsInstance(one, QDateTime)
    self.assertEqual(
        [one.toSecsSinceEpoch() for one in found],
        [784111777, 784111777 + 86400])
    found = headers.dateTimeValues('date')
    self.assertEqual(len(found), 2)
    self.assertIsNone(headers.dateTimeValues('Date'))
    self.assertIsNone(headers.dateTimeValues('X-Missing'))
    headers.append('X-When', 'soon')
    self.assertIsNone(headers.dateTimeValues('x-when'))
    with self.assertRaises(TypeError):
      headers.dateTimeValues(None)

  def test_values_of_headers_never_filled(self) -> None:
    """Headers that never held a header give None, where Qt 6.12.0 would
    read inner data they do not have and crash the process."""
    from cutienator.QtNetwork import QHttpHeaders
    known = QHttpHeaders.WellKnownHeader
    self.assertIsNone(QHttpHeaders().intValues('x-count'))
    self.assertIsNone(QHttpHeaders().intValues(known.ContentLength))
    self.assertIsNone(QHttpHeaders().dateTimeValues('date'))
    self.assertIsNone(QHttpHeaders().dateTimeValues(known.Date))
    with self.assertRaises(TypeError):
      QHttpHeaders().intValues(None)
    with self.assertRaises(TypeError):
      QHttpHeaders().dateTimeValues(None)

  #  QHttpHeaders.fromListOfPairs and toListOfPairs

  def test_to_list_of_pairs(self) -> None:
    """Each pair a tuple of two QByteArray, the names in lower case."""
    from cutienator.QtCore import QByteArray
    from cutienator.QtNetwork import QHttpHeaders
    headers = QHttpHeaders()
    headers.append('Accept', '*/*')
    headers.append(QHttpHeaders.WellKnownHeader.ContentLength, '12')
    headers.append('X-Empty', '')
    found = self._orSkip(lambda: headers.toListOfPairs())
    self.assertIsInstance(found, list)
    for name, value in found:
      self.assertIsInstance(name, QByteArray)
      self.assertIsInstance(value, QByteArray)
    self.assertEqual(
        [(bytes(name), bytes(value)) for name, value in found],
        [(b'accept', b'*/*'), (b'content-length', b'12'),
         (b'x-empty', b'')])
    self.assertEqual(QHttpHeaders().toListOfPairs(), [])

  def test_from_list_of_pairs(self) -> None:
    """Pairs of QByteArray, bytes or bytearray, from any iterable."""
    from cutienator.QtCore import QByteArray
    from cutienator.QtNetwork import QHttpHeaders
    pairs = [
        (b'Accept', b'*/*'),
        [QByteArray(b'X-Count'), bytearray(b'5')],
        (QByteArray(b'X-Count'), QByteArray(b'7')),
    ]
    headers = self._orSkip(lambda: QHttpHeaders.fromListOfPairs(pairs))
    self.assertIsInstance(headers, QHttpHeaders)
    self.assertEqual(headers.size(), 3)
    self.assertEqual(list(headers.intValues('x-count')), [5, 7])
    self.assertEqual(
        [(bytes(name), bytes(value))
         for name, value in headers.toListOfPairs()],
        [(b'accept', b'*/*'), (b'x-count', b'5'), (b'x-count', b'7')])
    again = QHttpHeaders.fromListOfPairs(
        pair for pair in headers.toListOfPairs())
    self.assertEqual(again.size(), 3)
    self.assertTrue(QHttpHeaders.fromListOfPairs([]).isEmpty())
    self.assertTrue(QHttpHeaders.fromListOfPairs(()).isEmpty())

  def test_from_list_of_pairs_refused(self) -> None:
    """No iterable, no pair, or no byte array is refused in Python."""
    from cutienator.QtNetwork import QHttpHeaders
    for headers in (
        5, None, [b'ab'], ['ab'], [(b'a',)], [(b'a', b'b', b'c')],
        [('a', 'b')], [(b'a', 5)], [(None, b'b')], [{b'a', b'b'}]):
      with self.assertRaises(TypeError):
        QHttpHeaders.fromListOfPairs(headers)
