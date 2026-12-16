"""
TestLedgerP133Namespaces tests the functions of Qt's namespaces, as 'Qt.endl'
and 'QPasswordDigestor.deriveKeyPbkdf2', which 'from cutienator.QtCore import
Qt' did not have before 2026-12-16 (the ledger's P133), and what a stream
takes since then: 'stream << Qt.hex << 255 << Qt.endl'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import hashlib
import io
import os
import subprocess
import sys
import tempfile
from contextlib import redirect_stdout
from typing import TYPE_CHECKING
from unittest import SkipTest

from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

from cutienator import QtCore
from cutienator.occult import Rituals
from cutienator.QtCore import QByteArray, QDebug, QIODevice, QString, Qt
from cutienator.QtCore import QTextStream, qSetFieldWidth, qSetPadChar
from cutienator.QtCore import qSetRealNumberPrecision

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any

#  What a program puts into a stream, and what stands in the text then.
WRITTEN = (
    ((Qt.bin, 5), '101'), ((Qt.oct, 8), '10'),
    ((Qt.hex, 255, Qt.dec, 255), 'ff255'), ((Qt.hex, -255), '-ff'),
    ((Qt.hex, Qt.showbase, 255, Qt.noshowbase, 255), '0xffff'),
    ((Qt.hex, Qt.showbase, Qt.uppercasebase, Qt.uppercasedigits, 255),
     '0XFF'),
    ((Qt.hex, Qt.showbase, Qt.uppercasebase, Qt.uppercasedigits,
      Qt.lowercasebase, 255, Qt.lowercasedigits, 255), '0xFF0xff'),
    ((Qt.forcesign, 5, Qt.noforcesign, 5), '+55'),
    ((Qt.forcepoint, 5.0, Qt.noforcepoint, 5.0), '5.000005'),
    ((Qt.fixed, 0.5), '0.500000'), ((Qt.scientific, 0.5), '5.000000e-01'),
    ((qSetFieldWidth(4), qSetPadChar('.'), Qt.left, 1, Qt.right, 2,
      Qt.center, 3), '1......2.3..'),
    ((Qt.hex, 255, Qt.reset, 255), 'ff255'),
    ((qSetRealNumberPrecision(12), 1 / 3), '0.333333333333'),
    (('a', Qt.endl, 'b', Qt.flush), 'a\nb'),
)


class TestLedgerP133Namespaces(BaseTest):
  """Tests of the functions of Qt's namespaces."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    from cutienator.QtCore import QCoreApplication
    cls.app = QCoreApplication.instance()
    if cls.app is None:
      cls.app = QCoreApplication(sys.argv[:1])

  @staticmethod
  def _need(partName: str) -> None:
    """Skips the test where Qt lacks a package here."""
    if partName not in Rituals.getInstalledParts():
      raise SkipTest('%s is not installed here' % partName)

  @staticmethod
  def _stream(*values: Any) -> bytes:
    """What a QTextStream writes of the values."""
    data = QByteArray()
    stream = QTextStream(data, QIODevice.OpenModeFlag.WriteOnly)
    for value in values:
      stream = stream << value
    stream.flush()
    return bytes(data.data())

  @staticmethod
  def _debug(*values: Any) -> str:
    """What a QDebug writes of the values, with no blanks between them."""
    out = QString()
    stream = QDebug(out).nospace()
    for value in values:
      stream = stream << value
    return str(out)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  TESTS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_written(self) -> None:
    """Each function put into a stream, in a QTextStream and a QDebug."""
    for values, wanted in WRITTEN:
      with self.subTest(wanted=wanted):
        self.assertEqual(self._stream(*values).decode(), wanted)
        self.assertEqual(
            self._debug(*values).replace('"', ''), wanted)
    self.assertEqual(self._stream(Qt.bom, 'a'), b'\xef\xbb\xbfa')

  def test_called(self) -> None:
    """Each takes the stream and gives the same one back."""
    text = QString()
    stream = QTextStream(text)
    self.assertIs(Qt.hex(stream), stream)
    self.assertEqual(stream.integerBase(), 16)
    self.assertIs(stream << Qt.endl, stream)
    self.assertEqual(Qt.endl.__name__, 'endl')
    self.assertIn('endl', dir(Qt))
    for given in ((None,), (), (5,)):
      with self.assertRaises(DispatchException):
        Qt.endl(*given)

  def test_endl_writes_at_once(self) -> None:
    """What was written stands in the file after 'endl'."""
    from cutienator.QtCore import QFile
    with tempfile.TemporaryDirectory() as folder:
      path = os.path.join(folder, 'lines.txt')
      file = QFile(path)
      self.assertTrue(file.open(QIODevice.OpenModeFlag.WriteOnly))
      stream = QTextStream(file)
      stream << 'one'
      self.assertEqual(os.path.getsize(path), 0)
      stream << Qt.endl
      with open(path, 'rb') as now:
        self.assertEqual(now.read(), b'one\n')
      file.close()

  def test_read(self) -> None:
    """'ws' reads over blanks."""
    stream = QTextStream(QString(' \n\t one two'))
    self.assertIs(stream >> Qt.ws, stream)
    self.assertEqual(stream.readAll(), 'one two')

  def test_functions_of_a_program(self) -> None:
    """A QTextStream takes a program's own function too, a QDebug does not:
    the stream is inside of it."""
    def mark(stream: QTextStream) -> QTextStream:
      """Writes a mark."""
      return stream << '*'

    self.assertEqual(self._stream('a', mark, 'b'), b'a*b')
    with redirect_stdout(io.StringIO()):
      for wrong in (print, lambda stream: 5):
        with self.assertRaisesRegex(TypeError, 'gives it back'):
          self._stream(wrong)
        with self.assertRaisesRegex(TypeError, 'gives it back'):
          QTextStream(QString('a')) >> wrong
    with self.assertRaisesRegex(TypeError, "'Qt.hex'"):
      self._debug(mark)

  def test_what_a_stream_takes(self) -> None:
    """Text in every form, and members by their number, as in C++."""
    from cutienator.QtCore import QChar, QLatin1Char, QPoint, QStringView
    self.assertEqual(self._stream(
        QString('a'), QStringView('b'), QLatin1Char(b'c'), QChar('d'), b'e'),
        b'abcde')
    self.assertEqual(self._stream(
        Qt.AlignLeft, ' ', Qt.AlignLeft | Qt.AlignTop, ' ',
        Qt.AlignLeft | Qt.TextFlag.TextWordWrap), b'1 33 4097')
    with self.assertRaisesRegex(TypeError, 'scoped'):
      self._stream(Qt.ColorScheme.Dark)
    with self.assertRaisesRegex(TypeError, "a 'QPoint' to a QTextStream"):
      self._stream(QPoint(1, 2))

  def test_passwords(self) -> None:
    """The keys are those Python's hashlib makes."""
    self._need('QtNetwork')
    from cutienator.QtCore import QCryptographicHash
    from cutienator.QtNetwork import QPasswordDigestor
    hashes = QCryptographicHash.Algorithm
    for name, algorithm in (('sha1', hashes.Sha1), ('sha256', hashes.Sha256),
                            ('sha512', hashes.Sha512)):
      for length in (8, 64, 100):
        key = QPasswordDigestor.deriveKeyPbkdf2(
            algorithm, b'secret', b'saltsalt', 50, length)
        self.assertEqual(bytes(key.data()), hashlib.pbkdf2_hmac(
            name, b'secret', b'saltsalt', 50, length))
    for name, algorithm in (('sha1', hashes.Sha1), ('md5', hashes.Md5)):
      wanted = hashlib.new(name, b'secretsaltsalt').digest()
      for _ in range(49):
        wanted = hashlib.new(name, wanted).digest()
      key = QPasswordDigestor.deriveKeyPbkdf1(
          algorithm, b'secret', b'saltsalt', 50, 16)
      self.assertEqual(bytes(key.data()), wanted[:16])
    for wrong in ((hashes.Sha256, b'a', b'saltsalt', 1, 8),
                  (hashes.Sha1, b'a', b'salt', 1, 8),
                  (hashes.Sha1, b'a', b'saltsalt', 1, 21),
                  (hashes.Sha1, b'a', b'saltsalt', 0, 8)):
      self.assertTrue(QPasswordDigestor.deriveKeyPbkdf1(*wrong).isEmpty())
    with self.assertRaises(DispatchException):
      QPasswordDigestor.deriveKeyPbkdf2(
          hashes.Sha1, 'secret', b'saltsalt', 1, 8)

  def test_binary_json(self) -> None:
    """A document goes into Qt's binary JSON and comes back."""
    self._need('QtCore5Compat')
    from cutienator.QtCore import QJsonDocument
    from cutienator.QtCore5Compat import QBinaryJson
    compact = QJsonDocument.JsonFormat.Compact
    text = b'{"a":[1,2.5,null,"text"]}'
    document = QJsonDocument.fromJson(text)
    data = QBinaryJson.toBinaryData(document)
    raw = bytes(data.data())
    self.assertEqual(raw[:4], b'qbjs')
    for back in (
        QBinaryJson.fromBinaryData(data), QBinaryJson.fromRawData(raw),
        QBinaryJson.fromBinaryData(data, QBinaryJson.BypassValidation),
        QBinaryJson.fromRawData(raw + b'more', len(raw))):
      self.assertEqual(bytes(back.toJson(compact).data()), text)
    self.assertEqual(QBinaryJson.toRawData(document), raw)
    self.assertEqual(QBinaryJson.toRawData(QJsonDocument()), b'')
    self.assertTrue(QBinaryJson.fromBinaryData(b'rubbish' * 20).isNull())
    self.assertTrue(QBinaryJson.fromRawData(b'').isNull())
    with self.assertRaises(ValueError):
      QBinaryJson.fromRawData(raw, len(raw) + 1)

  def test_codec(self) -> None:
    """The codec an HTML page names."""
    self._need('QtCore5Compat')
    for page, name in (
        (b'<meta charset="utf-8">', b'UTF-8'), (b'', b'ISO-8859-1'),
        (b'<meta content="text/html; charset=windows-1252">',
         b'windows-1252')):
      self.assertEqual(bytes(Qt.codecForHtml(page).name().data()), name)

  def test_volume(self) -> None:
    """One loudness on every scale, under both names of the namespace. In a
    program of its own, with no display: QtMultimedia looks for one."""
    self._need('QtMultimedia')
    environ = {key: value for key, value in os.environ.items()
               if key not in ('DISPLAY', 'WAYLAND_DISPLAY', 'XAUTHORITY')}
    done = subprocess.run([sys.executable, '-B', '-c', '\n'.join((
        'from cutienator.QtMultimedia import QAudio, QtAudio',
        'S = QAudio.VolumeScale',
        'for scale in S:',
        '  there = QAudio.convertVolume(0.5, S.LinearVolumeScale, scale)',
        '  back = QtAudio.convertVolume(there, scale, QtAudio.'
        'LinearVolumeScale)',
        '  print(round(there, 3), round(back, 3))',
        'print(QtAudio.VolumeScale is S, dir(QtAudio) == dir(QAudio))'))],
        env=environ, timeout=120, stdout=subprocess.PIPE,
        stderr=subprocess.PIPE)
    self.assertEqual(done.returncode, 0, done.stderr.decode())
    self.assertEqual(done.stdout.decode().split('\n')[:5], [
        '0.5 0.5', '0.794 0.5', '0.9 0.5', '-6.021 0.5', 'True True'])

  def test_messages_of_qml(self) -> None:
    """'qmlInfo' and its likes say where the object stands, and the message
    goes out at the end of the line."""
    self._need('QtQml')
    from cutienator.QtCore import QObject, QPoint, QUrl
    from cutienator.QtCore import qInstallMessageHandler
    from cutienator.QtQml import QQmlComponent, QQmlEngine, QQmlInfo
    from cutienator.QtQml import qmlDebug, qmlInfo, qmlWarning
    said = []
    engine = QQmlEngine()
    page = QQmlComponent(engine)
    page.setData(b'import QtQml\n\nQtObject {}', QUrl('file:///page.qml'))
    made = page.create()
    wrong = QQmlComponent(engine)
    wrong.setData(b'import QtQml\nQtObject { no: 5 }', QUrl('file:///a.qml'))
    qInstallMessageHandler(
        lambda kind, context, text: said.append((kind, text)))
    try:
      qmlInfo(made) << 40000 << ' ' << Qt.hex << 255 << ' ' << QPoint(1, 2)
      self.assertEqual(said.pop(), (
          QtCore.QtInfoMsg,
          'file:///page.qml:3:1: QML QtObject: 40000 ff QPoint(1,2)'))
      qmlWarning(None) << 'text'
      self.assertEqual(
          said.pop(), (QtCore.QtWarningMsg, '<Unknown File>: text'))
      #  One kept in a name waits, and holds the object.
      kept = qmlDebug(QObject())
      self.assertIsInstance(kept, QQmlInfo)
      kept << 'kept'
      self.assertEqual(said, [])
      del kept
      self.assertEqual(said.pop()[0], QtCore.QtDebugMsg)
      for errors in (wrong.errors(), wrong.errors()[0]):
        qmlInfo(made, errors) << 'text'
        self.assertEqual(len(said), 2)
        self.assertIn('file:///a.qml:2:12', said.pop()[1])
        self.assertIn('QtObject: text', said.pop()[1])
      for given in ((), (5,), (made, 'text')):
        with self.assertRaises(DispatchException):
          qmlInfo(*given)
    finally:
      qInstallMessageHandler(None)

  def test_names_of_addresses(self) -> None:
    """How the web pages of a program find the address of a name."""
    self._need('QtWebEngineCore')
    from cutienator.QtWebEngineCore import QWebEngineGlobalSettings
    space = QWebEngineGlobalSettings
    mode = space.DnsMode()
    self.assertTrue(space.setDnsMode(mode))
    mode.secureMode = space.SecureDnsMode.SecureOnly
    self.assertFalse(space.setDnsMode(mode))
    mode.serverTemplates = ['https://dns.example/dns-query']
    self.assertTrue(space.setDnsMode(mode))
    self.assertTrue(space.setDnsMode(space.DnsMode()))
    with self.assertRaises(DispatchException):
      space.setDnsMode(None)

  def test_the_two_with_nothing_to_show(self) -> None:
    """'initialize' of QtWebView does nothing here, and 'resetOpenGLState'
    does nothing with no OpenGL context."""
    if 'QtWebView' in Rituals.getInstalledParts():
      from cutienator.QtWebView import initialize
      self.assertIsNone(initialize())
    if 'QtQuick' in Rituals.getInstalledParts():
      from cutienator.QtQuick import QQuickOpenGLUtils
      self.assertIsNone(QQuickOpenGLUtils.resetOpenGLState())
