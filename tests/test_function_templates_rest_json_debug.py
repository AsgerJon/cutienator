"""
TestFunctionTemplatesRestJsonDebug tests templates of Qt written by hand
on 2026-12-06 in QDebug and QCborStreamReader: QDebug's 'operator<<' of
a std::tuple, which is a tuple (since 2026-12-08, Qt's public API
alone); and QCborStreamReader's '_toFloatingPoint', whose type is the
argument. (The tests of QJsonObject's private '...Impl' templates went
with them on 2026-12-08.) They run against the real target files. What
Python refuses before C++ is checked everywhere. Where a check stands on
a ritual written by hand on 2026-12-06 that the target files here do not
have yet, it is skipped, saying so: the four horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import math
import struct
import sys
from typing import TYPE_CHECKING

from worktoy.waitaminute.dispatch import DispatchException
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


class TestFunctionTemplatesRestJsonDebug(BaseTest):
  """The templates of QDebug and QCborStreamReader."""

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

  @staticmethod
  def _written(call: Callable) -> str:
    """Gives the text a QDebug wrote while 'call' had it. Qt hands the
    text over as the QDebug goes, so it is let go before the text is
    read. A class brought in on the way holds the frames of the call,
    and the QDebug with them, until Python's collector has run, so it
    is run."""
    from cutienator.QtCore import QByteArray, QDebug
    buffer = QByteArray()
    debug = QDebug(buffer)
    try:
      call(debug)
    finally:
      del debug
    gc.collect()
    return bytes(buffer).decode()

  @staticmethod
  def _reader(lead: int, packed: bytes) -> Any:
    """Gives a QCborStreamReader at one element: the byte CBOR begins it
    with, and the bytes after it."""
    from cutienator.QtCore import QCborStreamReader
    return QCborStreamReader(bytes([lead]) + packed)

  def test_tuple(self) -> None:
    """A tuple written as C++ writes a std::tuple, each element of its
    own type."""
    from cutienator.cute import qint64, quint8
    from cutienator.QtCore import QPoint, QTimer, QUrl, QVariant

    def write(t: tuple) -> str:
      """Gives what one tuple writes."""
      return self._written(lambda debug: debug << t)

    self.assertEqual(
        self._orSkip(lambda: write((1, 'a'))), 'std::tuple(1, "a") ')
    self.assertEqual(write(()), 'std::tuple() ')
    self.assertEqual(write((1.5,)), 'std::tuple(1.5) ')
    self.assertEqual(write((True, b'x')), 'std::tuple(true, "x") ')
    self.assertEqual(
        write((quint8(200), qint64(-2 ** 40), 2 ** 40)),
        'std::tuple(200, -1099511627776, 1099511627776) ')
    self.assertEqual(
        write((QUrl('a:b'), QPoint(1, 2), QVariant('v'))),
        'std::tuple(QUrl("a:b"), QPoint(1,2), QVariant(QString, "v")) ')
    self.assertEqual(
        write((['a'], [1.5], {'k': 'v'}, (2.5, 'b'), '\u00e6')),
        'std::tuple(QList("a"), QList(QVariant(double, 1.5)), '
        'QMap(("k", QVariant(QString, "v"))), '
        'QList(QVariant(double, 2.5), QVariant(QString, "b")), '
        '"\u00e6") ')
    timer = QTimer()
    timer.setObjectName('tick')
    withTimer = write((timer, 1))
    self.assertTrue(withTimer.startswith('std::tuple(QTimer(0x'))
    self.assertTrue(withTimer.endswith(', name = "tick"), 1) '))
    long = write(tuple(range(300)))
    self.assertEqual(
        long, 'std::tuple(%s) ' % ', '.join(str(i) for i in range(300)))

  def test_tuple_gives_the_debug(self) -> None:
    """The QDebug comes back, set as it was, and stays Python's own."""
    from cutienator.QtCore import QByteArray, QDebug
    buffer = QByteArray()
    debug = QDebug(buffer)
    got = self._orSkip(lambda: debug << (1, 2))
    self.assertIs(got, debug)
    got << 7
    debug.nospace()
    self.assertIs(debug << ('a', 2.5), debug)
    debug << () << 8 << 9
    self.assertTrue(debug.uglySide.isOwned())
    del got, debug
    gc.collect()
    self.assertEqual(
        bytes(buffer),
        b'std::tuple(1, 2) 7 std::tuple("a", 2.5)std::tuple()89')

  def test_tuple_refused(self) -> None:
    """An element Qt cannot write is refused before C++, and nothing is
    written."""
    from cutienator.QtCore import QByteArray, QDebug, Qt
    buffer = QByteArray()
    debug = QDebug(buffer)
    for t in ((1, None), (object(),), (1, Qt.AlignmentFlag.AlignLeft)):
      with self.assertRaises(TypeError):
        debug << t
    for t in ((2 ** 70,), (1, [2 ** 70]), ({'k': 2 ** 64},)):
      with self.assertRaises(OverflowError):
        debug << t
    self.assertTrue(debug.uglySide.isOwned())
    del debug
    gc.collect()
    self.assertEqual(bytes(buffer), b'')

  def test_to_floating_point(self) -> None:
    """The number of an element of each floating-point type of CBOR, by
    the type asked for."""
    from cutienator.QtCore import qfloat16
    double, single, half = 0xfb, 0xfa, 0xf9
    for value in (1.5, -0.1, 0.0, 5e-324, 1.7976931348623157e308,
                  math.inf, -math.inf):
      reader = self._reader(double, struct.pack('>d', value))
      self.assertTrue(reader.isDouble())
      self.assertEqual(reader._toFloatingPoint(float), value)
      self.assertEqual(reader._toFloatingPoint(float), reader.toDouble())
    negativeZero = self._reader(double, struct.pack('>d', -0.0))
    self.assertEqual(
        math.copysign(1.0, negativeZero._toFloatingPoint(float)), -1.0)
    notNumber = self._reader(double, struct.pack('>d', math.nan))
    self.assertTrue(math.isnan(notNumber._toFloatingPoint(float)))
    for value in (0.1, -2.5, 3.4028234663852886e38, 1e-45, math.inf):
      packed = struct.pack('>f', value)
      reader = self._reader(single, packed)
      self.assertTrue(reader.isFloat())
      asFloat = reader._toFloatingPoint('float')
      self.assertIsInstance(asFloat, float)
      self.assertEqual(asFloat, struct.unpack('>f', packed)[0])
      self.assertEqual(asFloat, reader.toFloat())
    for value in (-2.5, 0.5, 65504.0, 5.960464477539063e-08, math.inf):
      reader = self._reader(half, struct.pack('>e', value))
      self.assertTrue(reader.isFloat16())
      asHalf = reader._toFloatingPoint(qfloat16)
      self.assertIsInstance(asHalf, qfloat16)
      self.assertTrue(asHalf == value)
      self.assertTrue(asHalf == reader.toFloat16())
    notHalf = self._reader(half, struct.pack('>e', math.nan))
    self.assertTrue(notHalf._toFloatingPoint(qfloat16).isNaN())

  def test_to_floating_point_refused(self) -> None:
    """A type the template has no form of in Python, bool among them, is
    refused before C++."""
    from cutienator.cute import CuteNumber
    from cutienator.QtCore import QPoint
    reader = self._reader(0xfb, struct.pack('>d', 1.5))
    for cls in (bool, complex, str, CuteNumber, object, None, 'qreal',
                'double', 'long double', 'qfloat16', 'int', '', 8, 1.5,
                type(reader), QPoint):
      with self.assertRaises(TypeError):
        reader._toFloatingPoint(cls)
    with self.assertRaises(TypeError):
      reader._toFloatingPoint()
    self.assertEqual(reader._toFloatingPoint(float), 1.5)
