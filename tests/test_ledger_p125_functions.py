"""
TestLedgerP125Functions tests the functions of Qt that belong to no class, as
'qVersion()', 'qInstallMessageHandler' and 'qmlRegisterType': written by
hand on 2026-12-16 (the ledger's P125), each in a file of its own and brought
in as a class is.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import json
import math
import os
import re
import subprocess
import sys
import tempfile
import threading
import zlib
from typing import TYPE_CHECKING
from unittest import SkipTest, mock

from worktoy.waitaminute import TypeException
from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

from cutienator import QtCore
from cutienator.occult import Rituals
from cutienator.QtCore import Qt

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List

PACKAGES = ('QtCore', 'QtGui', 'QtWidgets', 'QtQml', 'QtWebEngineCore')


class TestLedgerP125Functions(BaseTest):
  """Tests of Qt's functions that belong to no class."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    from cutienator.QtCore import QCoreApplication
    from cutienator.QtWidgets import QApplication
    cls.app = QCoreApplication.instance()
    if cls.app is None:
      cls.app = QApplication(sys.argv[:1])

  @staticmethod
  def _need(partName: str) -> None:
    """Skips the test where Qt lacks a package here."""
    if partName not in Rituals.getInstalledParts():
      raise SkipTest('%s is not installed here' % partName)

  def _run(self, text: str, *codes: int) -> str:
    """Runs a program of its own with no display and gives what it wrote to
    its output; it ends with 0, or with one of the numbers named."""
    environ = {key: value for key, value in os.environ.items()
               if key not in ('DISPLAY', 'WAYLAND_DISPLAY', 'XAUTHORITY')}
    environ.update(QT_QPA_PLATFORM='offscreen', QT_FORCE_STDERR_LOGGING='1')
    done = subprocess.run(
        [sys.executable, '-B', '-c', text], env=environ, timeout=120,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    self.assertIn(done.returncode, codes or (0,), done.stderr.decode())
    self.__dict__['said'] = done.stderr.decode('utf-8', 'replace')
    return done.stdout.decode()

  @staticmethod
  def _drawn(act: Callable) -> List[str]:
    """Gives the color a drawing leaves at the edge of a box and inside."""
    from cutienator.QtGui import QColor, QImage, QPainter
    image = QImage(40, 30, QImage.Format.Format_RGB32)
    image.fill(QColor('#123456'))
    painter = QPainter(image)
    act(painter)
    painter.end()
    return [image.pixelColor(x, y).name() for x, y in ((5, 12), (18, 14))]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE FILES  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_each_function_is_there(self) -> None:
    """Each is listed by its package, brought in from it, says what it does
    and is no class."""
    import importlib
    import cutienator
    here = os.path.dirname(cutienator.__file__)
    count = 0
    for partName in (*PACKAGES, 'QtCore.Qt'):
      package = importlib.import_module('cutienator.%s' % partName)
      folder = os.path.join(here, *partName.split('.'))
      for name, stem in package.__class_files__.items():
        with open(os.path.join(folder, '%s.py' % stem),
                  encoding='utf-8') as file:
          if not re.search(r'^class _Function\(', file.read(), re.M):
            continue
        with self.subTest(name=name):
          count += 1
          self.assertIn(name, package.__all__)
          function = getattr(package, name)
          self.assertTrue(callable(function))
          self.assertFalse(isinstance(function, type))
          self.assertEqual(function.__name__, name)
          #  The two for a class of Python do what a template of Qt does.
          self.assertRegex(
              function.__doc__, "(Calls|Does what) Qt's '")
    #  119 of 2026-12-16, and of the same day 28 for a
    #  QTextStream and 3 giving a QQmlInfo (P133); 'qReturnArg' (P120);
    #  'qmlRegisterAnonymousType' (P130); the five markers of a text to be
    #  translated later, 'QT_TR_NOOP' and its likes (P204);
    #  'qmlRegisterUncreatableMetaObject' (P210); the six other markers
    #  (P216); 'qRegisterResourceData', with whose file the other half,
    #  'qUnregisterResourceData', is written (P230).
    self.assertEqual(count, 119 + 28 + 3 + 1 + 1 + 5 + 1 + 6 + 1)

  def test_each_ritual_is_used(self) -> None:
    """The ritual files and their sigil files name the same rituals, and the
    files of the functions name each of them."""
    import cutienator
    here = os.path.dirname(cutienator.__file__)
    named = set()
    for partName in PACKAGES:
      for folder, _, names in os.walk(os.path.join(here, partName)):
        for name in names:
          if name.endswith('.py'):
            with open(os.path.join(folder, name), encoding='utf-8') as file:
              named |= {*re.findall(r"'(ritual_cute_\w+)'", file.read())}
    for partName in PACKAGES:
      with self.subTest(partName=partName):
        stem = os.path.join(
            here, 'occult', 'rituals', '%sRituals' % partName,
            'functions_of_no_class')
        with open('%s.json' % stem, encoding='utf-8') as file:
          sigils = {*json.load(file)['sigils']}
        with open('%s.cpp' % stem, encoding='utf-8') as file:
          written = {*re.findall(r'\b(ritual_cute_\w+)\(', file.read())}
        self.assertEqual(sigils, written)
        self.assertEqual(sigils - named, set())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CORE # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_what_qt_says_of_itself(self) -> None:
    """The version is the one the classes say."""
    self.assertEqual(
        QtCore.qVersion(), QtCore.QLibraryInfo.version().toString())
    self.assertIs(
        QtCore.qSharedBuild(), QtCore.QLibraryInfo.isSharedBuild())
    self.assertEqual(QtCore.qAppName(), self.app.applicationName())

  def test_the_environment(self) -> None:
    """Variables are read, set and taken away."""
    with mock.patch.dict(os.environ, {
        'CUTE_X': '12', 'CUTE_E': '', 'CUTE_L': str(1 << 40)}):
      read = QtCore.qEnvironmentVariable
      self.assertEqual(read('CUTE_X'), '12')
      self.assertEqual(read('CUTE_NO'), '')
      self.assertEqual(read('CUTE_NO', 'xæ'), 'xæ')
      for name, isSet, isEmpty in (
          ('CUTE_X', True, False), ('CUTE_E', True, True),
          ('CUTE_NO', False, True)):
        self.assertIs(QtCore.qEnvironmentVariableIsSet(name), isSet)
        self.assertIs(QtCore.qEnvironmentVariableIsEmpty(name), isEmpty)
      for name, number in (('CUTE_X', 12), ('CUTE_E', None),
                           ('CUTE_NO', None), ('CUTE_L', 1 << 40)):
        self.assertEqual(
            QtCore.qEnvironmentVariableIntegerValue(name), number)
      self.assertEqual(
          QtCore.qEnvironmentVariableIntValue('CUTE_X'), (12, True))
      self.assertEqual(
          QtCore.qEnvironmentVariableIntValue('CUTE_E'), (0, False))
      self.assertEqual(bytes(QtCore.qgetenv('CUTE_X')), b'12')
      self.assertTrue(QtCore.qgetenv('CUTE_NO').isNull())
      self.assertTrue(QtCore.qputenv('CUTE_P', b'new'))
      self.assertEqual(read('CUTE_P'), 'new')
      self.assertTrue(QtCore.qunsetenv('CUTE_P'))
      self.assertFalse(QtCore.qEnvironmentVariableIsSet('CUTE_P'))

  def test_bytes(self) -> None:
    """Packed as zlib packs, behind their number; bytes and a QByteArray are
    taken, a text is not."""
    data = b'abc' * 50
    for given in (data, QtCore.QByteArray(data)):
      packed = bytes(QtCore.qCompress(given))
      self.assertEqual(int.from_bytes(packed[:4], 'big'), 150)
      self.assertEqual(zlib.decompress(packed[4:]), data)
    self.assertGreater(len(bytes(QtCore.qCompress(data, 0))), 150)
    self.assertEqual(bytes(QtCore.qUncompress(packed)), data)
    self.assertEqual(bytes(QtCore.qUncompress(b'nothing here')), b'')
    self.assertEqual(QtCore.qChecksum(b'123456789'), 0x906e)
    self.assertEqual(QtCore.qChecksum(
        b'123456789', Qt.ChecksumType.ChecksumItuV41), 0xbf05)
    with self.assertRaises(DispatchException):
      QtCore.qCompress('text')

  def test_mathematics(self) -> None:
    """Qt and Python say the same."""
    for name, own, at in (
        ('qSin', math.sin, 0.5), ('qCos', math.cos, 0.5),
        ('qTan', math.tan, 0.5), ('qAsin', math.asin, 0.5),
        ('qAcos', math.acos, 0.5), ('qAtan', math.atan, 0.5),
        ('qSqrt', math.sqrt, 2.0), ('qLn', math.log, 2.0),
        ('qExp', math.exp, 2.0), ('qFabs', abs, -2.5),
        ('qDegreesToRadians', math.radians, 90.0),
        ('qRadiansToDegrees', math.degrees, 1.0)):
      with self.subTest(name=name):
        self.assertAlmostEqual(getattr(QtCore, name)(at), own(at))
    self.assertEqual(QtCore.qSqrt(4), 2.0)
    self.assertTrue(math.isnan(QtCore.qSqrt(-1.0)))
    self.assertAlmostEqual(QtCore.qAtan2(1.0, 2.0), math.atan2(1.0, 2.0))
    self.assertEqual(QtCore.qPow(2.0, 10.0), 1024.0)
    self.assertEqual(QtCore.qHypot(3.0, 4.0), 5.0)
    self.assertEqual(QtCore.qHypot(2.0, 3.0, 6.0), 7.0)
    self.assertAlmostEqual(QtCore.qFastSin(0.5), math.sin(0.5), 2)
    self.assertAlmostEqual(QtCore.qFastCos(0.5), math.cos(0.5), 2)
    for number, power in ((0, 1), (1, 2), (17, 32), (64, 128)):
      self.assertEqual(QtCore.qNextPowerOfTwo(number), power)
    with self.assertRaises(OverflowError):
      QtCore.qNextPowerOfTwo(-1)

  def test_whole_numbers(self) -> None:
    """A half goes away from 0, and what has no room is refused."""
    self.assertEqual([QtCore.qRound(one) for one in (
        2.5, 3.5, -2.5, 0.4, 2147483647.4)], [3, 4, -3, 0, 2147483647])
    self.assertEqual(QtCore.qRound64(2.0 ** 40 + 0.5), 2 ** 40 + 1)
    self.assertEqual((QtCore.qCeil(1.2), QtCore.qCeil(-1.2)), (2, -1))
    self.assertEqual((QtCore.qFloor(1.8), QtCore.qFloor(-1.2)), (1, -2))
    for name in ('qRound', 'qRound64', 'qCeil', 'qFloor'):
      for wrong in (1e19, math.inf, math.nan):
        with self.subTest(name=name, wrong=wrong):
          with self.assertRaises((OverflowError, ValueError)):
            getattr(QtCore, name)(wrong)

  def test_floats(self) -> None:
    """What is the same, what is endless and what is no number."""
    self.assertTrue(QtCore.qFuzzyCompare(0.1 + 0.2, 0.3))
    self.assertFalse(QtCore.qFuzzyCompare(1.0, 1.1))
    for name, yes, no in (
        ('qFuzzyIsNull', 1e-13, 0.1), ('qIsNull', -0.0, 1e-300),
        ('qIsFinite', 1.0, math.inf), ('qIsInf', -math.inf, 1.0),
        ('qIsNaN', math.nan, 1.0)):
      with self.subTest(name=name):
        self.assertIs(getattr(QtCore, name)(yes), True)
        self.assertIs(getattr(QtCore, name)(no), False)
    self.assertEqual(QtCore.qInf(), math.inf)
    self.assertTrue(math.isnan(QtCore.qQNaN()))
    self.assertTrue(math.isnan(QtCore.qSNaN()))
    self.assertNotEqual(QtCore.qFpClassify(1.0), QtCore.qFpClassify(0.0))
    self.assertEqual(QtCore.qFloatDistance(1.0, 1.0), 0)
    self.assertEqual(QtCore.qFloatDistance(1.0, 1.0 + 2.0 ** -52), 1)
    with self.assertRaises(ValueError):
      QtCore.qFloatDistance(1.0, math.inf)

  def test_the_rest_of_core(self) -> None:
    """The order of a QHash, translations, and the namespace 'Qt'."""
    QtCore.qSetGlobalQHashSeed(0)
    self.assertEqual(QtCore.qGlobalQHashSeed(), 0)
    QtCore.qSetGlobalQHashSeed(-1)
    with self.assertRaises(ValueError):
      QtCore.qSetGlobalQHashSeed(5)
    self.assertEqual(QtCore.qtTrId('no.such'), 'no.such')
    self.assertTrue(Qt.mightBeRichText('<b>x</b>'))
    self.assertFalse(Qt.mightBeRichText('a<b'))
    self.assertIn('&lt;b&gt;', Qt.convertFromPlainText('<b>'))
    self.assertIn('<br>', Qt.convertFromPlainText(
        'a\nb', Qt.WhiteSpaceMode.WhiteSpaceNormal))
    number = QtCore.QProperty(1) if hasattr(QtCore, 'QProperty') else None
    Qt.beginPropertyUpdateGroup()
    Qt.endPropertyUpdateGroup()
    del number

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  MESSAGES # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_messages_go_to_a_function(self) -> None:
    """Each level and each category, with the text as it is; the function
    that was there comes back."""
    heard = []  # type: List[Any]

    def note(level: Any, context: Any, text: str) -> None:
      """Notes a message."""
      heard.append((level.name, context.category, text))

    before = QtCore.qInstallMessageHandler(note)
    try:
      QtCore.qDebug('one %s æ')
      for name in ('qInfo', 'qWarning', 'qCritical'):
        getattr(QtCore, name)('two')
      category = QtCore.QLoggingCategory('own.words')
      for name in ('qCDebug', 'qCInfo', 'qCWarning', 'qCCritical'):
        getattr(QtCore, name)(category, 'in it')
      QtCore.qErrnoWarning(2, 'opening')
      QtCore.qErrnoWarning('opening')
    finally:
      self.assertIs(QtCore.qInstallMessageHandler(before), note)
    levels = ['QtDebugMsg', 'QtInfoMsg', 'QtWarningMsg', 'QtCriticalMsg']
    self.assertEqual(heard[0], ('QtDebugMsg', 'default', 'one %s æ'))
    self.assertEqual([one[0] for one in heard[:4]], levels)
    self.assertEqual(
        heard[4:8], [(one, 'own.words', 'in it') for one in levels])
    self.assertTrue(heard[8][2].startswith('opening ('))
    self.assertEqual(len(heard), 10)

  def test_a_message_handler_that_raises(self) -> None:
    """What it raises comes out where Python next is."""
    def fail(*words: Any) -> None:
      """Raises inside of Qt."""
      raise ValueError('from the handler')

    before = QtCore.qInstallMessageHandler(fail)
    try:
      with self.assertRaises(ValueError):
        QtCore.qWarning('x')
    finally:
      QtCore.qInstallMessageHandler(before)
    for wrong in (5, 'text'):
      with self.assertRaises(TypeException):
        QtCore.qInstallMessageHandler(wrong)
    for wrong in (5, None):
      with self.assertRaises(DispatchException):
        QtCore.qDebug(wrong)

  def test_messages_of_many_threads(self) -> None:
    """None is lost, though the function is put there anew meanwhile."""
    heard = []  # type: List[str]

    def note(level: Any, context: Any, text: str) -> None:
      """Notes a message."""
      heard.append(text)

    def work() -> None:
      """Writes messages on this thread."""
      for _ in range(50):
        QtCore.qWarning('here')

    before = QtCore.qInstallMessageHandler(note)
    try:
      these = [threading.Thread(target=work) for _ in range(6)]
      for one in these:
        one.start()
      for _ in range(50):
        QtCore.qInstallMessageHandler(note)
      for one in these:
        one.join()
    finally:
      QtCore.qInstallMessageHandler(before)
    self.assertEqual(heard.count('here'), 300)

  def test_the_form_of_a_message(self) -> None:
    """'qSetMessagePattern' sets it, for Qt and for 'qFormatLogMessage'."""
    text = self._run("""
from cutienator import QtCore as C
C.qSetMessagePattern('%{type}|%{category}|%{message}')
C.qWarning('shown')
print(C.qFormatLogMessage(C.QtMsgType.QtInfoMsg, C.QMessageLogContext(
    'a.py', 3, 'go', 'own'), 'words'))
""")
    self.assertEqual(text, 'info|own|words\n')
    self.assertIn('warning|default|shown', self.__dict__['said'])

  def test_what_is_left_at_the_end(self) -> None:
    """A function left installed is called no more once Python ends, and the
    routines added run, the last one first."""
    text = self._run("""
from cutienator import QtCore as C
C.qInstallMessageHandler(lambda *words: print('heard', words[2], flush=True))
app = C.QCoreApplication(['x'])
for word in ('first', 'second'):
  C.qAddPostRoutine(lambda word=word: print(word, flush=True))
gone = lambda: print('never')
C.qAddPostRoutine(gone)
C.qRemovePostRoutine(gone)
C.qRemovePostRoutine(gone)
C.qWarning('a message')
print('ends', flush=True)
""")
    self.assertEqual(
        text.split('\n'), ['heard a message', 'ends', 'second', 'first', ''])
    text = self._run("""
from cutienator import QtCore as C
app = C.QCoreApplication(['x'])
C.qAddPostRoutine(lambda: print('ran', flush=True))
app.deleteLater()
C.QCoreApplication.sendPostedEvents(None, C.QEvent.Type.DeferredDelete)
print('gone', flush=True)
""")
    self.assertEqual(text.split('\n'), ['ran', 'gone', ''])
    with self.assertRaises(TypeException):
      QtCore.qAddPostRoutine(5)

  def test_fatal(self) -> None:
    """'qFatal' ends the program, with its message."""
    if sys.platform == 'win32':
      self.skipTest('ends with a number of Windows')
    text = self._run("""
from cutienator import QtCore as C
C.qInstallMessageHandler(lambda *words: print('heard', words[2], flush=True))
C.qFatal('the end')
print('never')
""", -6, 134)
    self.assertEqual(text, 'heard the end\n')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GUI  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_colors(self) -> None:
    """Colors as numbers, and their parts."""
    from cutienator import QtGui
    self.assertEqual(QtGui.qRgb(1, 2, 3), 0xff010203)
    self.assertEqual(QtGui.qRgba(1, 2, 3, 4), 0x04010203)
    self.assertEqual([getattr(QtGui, name)(0x04010203) for name in (
        'qRed', 'qGreen', 'qBlue', 'qAlpha')], [1, 2, 3, 4])
    self.assertEqual(QtGui.qGray(255, 255, 255), 255)
    self.assertEqual(QtGui.qGray(0xff000000), 0)
    self.assertTrue(QtGui.qIsGray(0xff111111))
    self.assertFalse(QtGui.qIsGray(0xff111112))
    self.assertEqual(
        QtGui.qUnpremultiply(QtGui.qPremultiply(0x80ff0000)), 0x80ff0000)
    self.assertEqual(QtGui.qRgba64(1, 2, 3, 4).green(), 2)
    self.assertEqual(
        QtGui.qRgba64(4 << 48 | 3 << 32 | 2 << 16 | 1).alpha(), 4)
    with self.assertRaises(DispatchException):
      QtGui.qRgb(1, 2)

  def test_pixel_formats(self) -> None:
    """Each form of pixels has the bits it was made with."""
    from cutienator import QtGui
    from cutienator.QtGui import QPixelFormat
    made = QtGui.qPixelFormatRgba(
        8, 8, 8, 8, QPixelFormat.AlphaUsage.UsesAlpha,
        QPixelFormat.AlphaPosition.AtBeginning)
    self.assertEqual((made.bitsPerPixel(), made.alphaSize()), (32, 8))
    self.assertEqual(QtGui.qPixelFormatGrayscale(8).bitsPerPixel(), 8)
    self.assertEqual(QtGui.qPixelFormatAlpha(1).alphaSize(), 1)
    self.assertEqual(QtGui.qPixelFormatCmyk(8).bitsPerPixel(), 32)
    self.assertEqual(QtGui.qPixelFormatHsl(8).hueSize(), 8)
    self.assertEqual(QtGui.qPixelFormatHsv(8).brightnessSize(), 8)
    layout = QPixelFormat.YUVLayout.NV12
    self.assertEqual(QtGui.qPixelFormatYuv(layout).yuvLayout(), layout)

  def test_the_rest_of_gui(self) -> None:
    """Matrices and vectors compared, names for a screen reader, keys."""
    from cutienator import QtGui
    for name in ('QMatrix4x4', 'QQuaternion', 'QTransform', 'QVector2D',
                 'QVector3D', 'QVector4D'):
      with self.subTest(name=name):
        cls = getattr(QtGui, name)
        self.assertTrue(QtGui.qFuzzyCompare(cls(), cls()))
    self.assertFalse(QtGui.qFuzzyCompare(
        QtGui.QVector2D(1, 2), QtGui.QVector2D(1, 3)))
    with self.assertRaises(DispatchException):
      QtGui.qFuzzyCompare(QtGui.QVector2D(), QtGui.QQuaternion())
    role, event = QtGui.QAccessible.Role, QtGui.QAccessible.Event
    self.assertEqual(QtGui.qAccessibleRoleString(role.Button), 'Button')
    self.assertEqual(QtGui.qAccessibleEventString(event.Focus), 'Focus')
    self.assertNotEqual(
        QtGui.qAccessibleLocalizedActionDescription('Press'), '')
    for on in (False, True):
      QtGui.qt_set_sequence_auto_mnemonic(on)
      self.assertIs(
          QtGui.QKeySequence.mnemonic('&File').isEmpty(), not on)
    if sys.platform == 'darwin':
      QtGui.qt_set_sequence_auto_mnemonic(False)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WIDGETS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_drawing(self) -> None:
    """Both forms of each draw the same; a brush fills the inside."""
    from cutienator import QtWidgets
    from cutienator.QtCore import QMargins, QPoint, QRect
    from cutienator.QtGui import QBrush, QColor, QGuiApplication, QPixmap
    palette, blue = QGuiApplication.palette(), QColor('blue')
    box, red = QRect(5, 5, 30, 20), QBrush(QColor('red'))
    for name, args in (
        ('qDrawShadeRect', (palette, False, 1, 0)),
        ('qDrawShadePanel', (palette, False, 1)),
        ('qDrawWinButton', (palette, False)),
        ('qDrawWinPanel', (palette, False)), ('qDrawPlainRect', (blue, 1))):
      with self.subTest(name=name):
        act = getattr(QtWidgets, name)
        edge, inside = self._drawn(lambda p: act(p, box, *args[:1]))
        self.assertNotEqual(edge, '#123456')
        self.assertEqual(inside, '#123456')
        self.assertEqual([edge, inside], self._drawn(
            lambda p: act(p, 5, 5, 30, 20, *args, None)))
        self.assertEqual(self._drawn(
            lambda p: act(p, box, *args, red))[1], '#ff0000')
        with self.assertRaises(DispatchException):
          act(None, box, *args)
    self.assertEqual(self._drawn(lambda p: QtWidgets.qDrawPlainRoundedRect(
        p, 5, 5, 30, 20, 4.0, 4.0, blue))[0], '#0000ff')
    line = self._drawn(lambda p: QtWidgets.qDrawShadeLine(
        p, 5, 2, 5, 28, palette))
    self.assertNotEqual(line[0], '#123456')
    self.assertEqual(line, self._drawn(lambda p: QtWidgets.qDrawShadeLine(
        p, QPoint(5, 2), QPoint(5, 28), palette, True, 1, 0)))
    frame, sides = QPixmap(9, 9), QMargins(3, 3, 3, 3)
    frame.fill(QColor('green'))
    for rest in ((), (frame.rect(), sides),
                 (frame.rect(), sides,
                  QtWidgets.QTileRules(Qt.TileRule.RepeatTile))):
      self.assertEqual(self._drawn(lambda p: QtWidgets.qDrawBorderPixmap(
          p, box, sides, frame, *rest)), ['#008000'] * 2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QML  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_engine_of_an_object(self) -> None:
    """An object QML made knows its engine and its context."""
    self._need('QtQml')
    from cutienator import QtQml
    from cutienator.QtCore import QObject, QUrl
    engine = QtQml.QQmlEngine()
    part = QtQml.QQmlComponent(engine)
    part.setData(b'import QtQml\nQtObject { }', QUrl())
    made = part.create()
    self.assertIs(QtQml.qmlEngine(made), engine)
    self.assertIs(QtQml.qjsEngine(made), engine)
    self.assertIsInstance(QtQml.qmlContext(made), QtQml.QQmlContext)
    for name in ('qmlEngine', 'qmlContext', 'qjsEngine'):
      self.assertIsNone(getattr(QtQml, name)(QObject()))
      with self.assertRaises(DispatchException):
        getattr(QtQml, name)(None)
    made.deleteLater()

  def test_modules_of_qml(self) -> None:
    """A file of QML is a type of a module, once or for one object."""
    self._need('QtQml')
    from cutienator import QtQml
    from cutienator.QtCore import QUrl
    engine, errors = QtQml.QQmlEngine(), []

    def make(text: bytes) -> Any:
      """Makes what a text of QML says."""
      part = QtQml.QQmlComponent(engine)
      part.setData(text, QUrl())
      errors.append(part.errorString())
      return None if part.isError() else part.create()

    with tempfile.TemporaryDirectory() as folder:
      urls = []
      for name, first in (('Thing', ''), ('Only', 'pragma Singleton\n')):
        path = os.path.join(folder, '%s.qml' % name)
        with open(path, 'w') as file:
          file.write('%simport QtQml\nQtObject { property int there: 7 }'
                     % first)
        urls.append(QUrl.fromLocalFile(path))
      words = ('P125.Things', 1, 0)
      self.assertGreaterEqual(
          QtQml.qmlRegisterType(urls[0], *words, 'Thing'), 0)
      self.assertGreaterEqual(
          QtQml.qmlRegisterSingletonType(urls[1], *words, 'Only'), 0)
      QtQml.qmlRegisterTypeNotAvailable(*words, 'Gone', 'No such thing.')
      made = make(b'import P125.Things 1.0\nThing { }')
      self.assertEqual(made.property('there').value(), 7)
      made = make(b'import P125.Things 1.0\nThing { there: Only.there + 1 }')
      self.assertEqual(made.property('there').value(), 8)
      self.assertIsNone(make(b'import P125.Things 1.0\nGone { }'))
      self.assertIn('No such thing.', errors[-1])
      QtQml.qmlRegisterModule('P125.Empty', 1, 0)
      imported = ('P125.Empty', 1, 'P125.Things', 1, 0)
      QtQml.qmlRegisterModuleImport(*imported)
      made = make(b'import P125.Empty 1.0\nThing { }')
      self.assertEqual(made.property('there').value(), 7)
      QtQml.qmlUnregisterModuleImport(*imported)
      self.assertGreaterEqual(QtQml.qmlTypeId(*words, 'Thing'), 0)
      self.assertEqual(QtQml.qmlTypeId(*words, 'Other'), -1)
      for url, name in ((QUrl('a.qml'), 'Two'), (urls[0], 'small')):
        for act in (QtQml.qmlRegisterType, QtQml.qmlRegisterSingletonType):
          with self.assertRaises(ValueError):
            act(url, *words, name)
      self.assertTrue(QtQml.qmlProtectModule('P125.Things', 1))
      self.assertFalse(QtQml.qmlProtectModule('P125.Nothing', 1))

  def test_every_type_forgotten(self) -> None:
    """'qmlClearTypeRegistrations', in a program of its own."""
    self._need('QtQml')
    text = self._run("""
from cutienator import QtQml as Q
Q.qmlRegisterModule('P125.Some', 1, 0)
print(Q.qmlProtectModule('P125.Some', 1))
Q.qmlClearTypeRegistrations()
print(Q.qmlProtectModule('P125.Some', 1))
""")
    self.assertEqual(text, 'True\nFalse\n')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WEB ENGINE # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_web_engine(self) -> None:
    """The versions, and who owns an address."""
    self._need('QtWebEngineCore')
    from cutienator import QtWebEngineCore
    from cutienator.QtCore import QUrl
    for name in ('qWebEngineVersion', 'qWebEngineChromiumVersion',
                 'qWebEngineChromiumSecurityPatchVersion'):
      self.assertRegex(getattr(QtWebEngineCore, name)(), r'^\d+\.\d+')
    self.assertIn(
        'QtWebEngineProcess', QtWebEngineCore.qWebEngineProcessName())
    for address, wanted in (
        ('https://www.example.co.uk/page', 'example.co.uk'),
        ('file:///a', '')):
      self.assertEqual(QtWebEngineCore.qWebEngineGetDomainAndRegistry(
          QUrl(address)), wanted)
