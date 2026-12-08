"""
TestFunctionTemplatesAnyValue tests the templates of Qt that take their
type from the argument, written by hand on 2026-12-06: Python takes it
from the value given, as 'QJSEngine::toScriptValue<int>(5)' is
'toScriptValue(5)'. They run against the real target files. Where a
check stands on a ritual the target files here do not have yet (one
written by hand on 2026-12-06, or MetaTypeExpert's), it is skipped,
saying so: the four horsemen build them.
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


class TestFunctionTemplatesAnyValue(BaseTest):
  """The type taken from the value given."""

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

  def test_debug_text_of_plain_values(self) -> None:
    """The types Qt's own instances of 'toString' and 'toBytes' are
    there for: a number, a truth value, text and bytes."""
    from cutienator.QtCore import QByteArray, QDebug
    self.assertEqual(QDebug.toString(5), '5')
    self.assertEqual(QDebug.toString(-2 ** 31), '-2147483648')
    self.assertEqual(QDebug.toString(1.5), '1.5')
    self.assertEqual(QDebug.toString(True), 'true')
    self.assertEqual(QDebug.toString(False), 'false')
    self.assertEqual(QDebug.toString('a"b'), '"a\\"b"')
    self.assertEqual(QDebug.toString(''), '""')
    self.assertEqual(QDebug.toString(b'xy'), '"xy"')
    written = QDebug.toBytes(7)
    self.assertIsInstance(written, QByteArray)
    self.assertEqual(bytes(written), b'7')
    self.assertEqual(bytes(QDebug.toBytes(0.25)), b'0.25')
    self.assertEqual(bytes(QDebug.toBytes(True)), b'true')
    self.assertEqual(bytes(QDebug.toBytes('æ')), '"æ"'.encode())
    self.assertEqual(bytes(QDebug.toBytes(b'xy')), b'"xy"')
    with self.assertRaises(TypeError):
      QDebug.toString(None)
    with self.assertRaises(TypeError):
      QDebug.toBytes(object())
    with self.assertRaises(OverflowError):
      QDebug.toString(2 ** 70)
    with self.assertRaises(OverflowError):
      QDebug.toBytes({'a': [2 ** 70]})

  def test_debug_text_by_the_type(self) -> None:
    """Any other type, by the operator its QMetaType has; a QObject
    by Qt's operator for it; a type with no operator refused."""
    from cutienator.cute import qint64, quint8
    from cutienator.QtCore import (QDate, QDebug, QObject, QPoint, QTimer,
                                   QUrl, QVariant)
    from cutienator.QtQml import QJSEngine
    url = self._orSkip(lambda: QDebug.toString(QUrl('http://a.b/c')))
    self.assertEqual(url, 'QUrl("http://a.b/c")')
    self.assertEqual(QDebug.toString(2 ** 40), '1099511627776')
    self.assertEqual(QDebug.toString(quint8(200)), '200')
    self.assertEqual(QDebug.toString(qint64(-2 ** 40)), '-1099511627776')
    self.assertEqual(QDebug.toString(QPoint(1, 2)), 'QPoint(1,2)')
    day = QDate(2024, 5, 6)
    self.assertEqual(QDebug.toString(day), 'QDate("2024-05-06")')
    self.assertEqual(QDebug.toString(QVariant(5)), 'QVariant(int, 5)')
    self.assertEqual(QDebug.toString(QVariant()), 'QVariant(Invalid)')
    self.assertEqual(QDebug.toString(['a', 'b']), 'QList("a", "b")')
    timer = QTimer()
    timer.setObjectName('tick')
    written = QDebug.toString(timer)
    self.assertTrue(written.startswith('QTimer(0x'))
    self.assertTrue(written.endswith(', name = "tick")'))
    self.assertTrue(QDebug.toString(QObject()).startswith('QObject(0x'))
    self.assertEqual(bytes(QDebug.toBytes(QUrl('a:b'))), b'QUrl("a:b")')
    self.assertTrue(bytes(QDebug.toBytes(timer)).startswith(b'QTimer(0x'))
    script = QJSEngine().evaluate('1')
    with self.assertRaises(TypeError):
      QDebug.toString(script)
    with self.assertRaises(TypeError):
      QDebug.toBytes(script)

  def test_role_data(self) -> None:
    """What a QModelRoleData holds, of the type of the value given."""
    from cutienator.cute import quint8
    from cutienator.QtCore import (QModelRoleData, QObject, QTimer, QUrl,
                                   QVariant)
    held = QModelRoleData(3)
    for value, name in ((5, 'int'), (2 ** 40, 'qlonglong'),
                        (1.5, 'double'), (False, 'bool'),
                        ('hej', 'QString'), (b'ab', 'QByteArray'),
                        (quint8(9), 'uchar'), ([1, 2], 'QVariantList')):
      held.setData(value)
      self.assertEqual(held.data().typeName(), name)
      self.assertEqual(held.data().value(), value)
    self.assertEqual(held.role(), 3)
    held.setData(QVariant('v'))
    self.assertEqual(held.data().typeName(), 'QString')
    held.setData(QUrl('http://a.b'))
    self.assertEqual(held.data().typeName(), 'QUrl')
    self.assertEqual(held.data().value(QUrl).toString(), 'http://a.b')
    timer = QTimer()
    held.setData(timer)
    self.assertIs(held.data().value(QObject), timer)
    held.clearData()
    self.assertFalse(held.data().isValid())
    held.setData(2.5)
    self.assertEqual(held.data().value(), 2.5)
    with self.assertRaises(TypeError):
      held.setData(None)
    with self.assertRaises(TypeError):
      held.setData(object())
    with self.assertRaises(OverflowError):
      held.setData(-2 ** 63 - 1)
    with self.assertRaises(OverflowError):
      held.setData([1, [2 ** 63]])
    self.assertEqual(held.data().value(), 2.5)
    boxed = QVariant('kept')
    held.setData(boxed)
    self.assertEqual(held.data().value(), 'kept')
    self.assertTrue(boxed.uglySide.isOwned())
    self.assertEqual(boxed.value(), 'kept')

  def test_capture_session_objects(self) -> None:
    """An object set by its class, as Qt's own setter of that class
    sets it; an object of another class and None refused."""
    from cutienator.QtCore import QTimer
    from cutienator.QtMultimedia import (QImageCapture, QMediaCaptureSession,
                                         QMediaRecorder)
    session = self._orSkip(QMediaCaptureSession)
    recorder, capture = QMediaRecorder(), QImageCapture()
    self._orSkip(lambda: session.setObject(recorder))
    self.assertIs(session.recorder(), recorder)
    self.assertIs(recorder.captureSession(), session)
    session.setObject(capture)
    self.assertIs(session.imageCapture(), capture)

    class Recorder(QMediaRecorder):
      """A recorder of Python, taken as a QMediaRecorder."""

    mine = Recorder()
    session.setObject(mine)
    self.assertIs(session.recorder(), mine)
    self.assertIsNone(recorder.captureSession())
    other = QMediaCaptureSession()
    other.setObject(mine)
    self.assertIs(other.recorder(), mine)
    self.assertIsNone(session.recorder())
    with self.assertRaises(TypeError):
      session.setObject(QTimer())
    with self.assertRaises(TypeError):
      session.setObject(None)
    self.assertIsNone(session.recorder())
