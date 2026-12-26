"""
TestSaidInLines reads what a program and its values say: the lines of QDebug
and what QMessageLogger makes of them, texts and numbers of a QTextStream,
and values written into a QDataStream, byte for byte as C++ writes them. By
hand: Charon has no stream to hand over.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import os
from typing import Any, List, Tuple

from cutienator.QtCore import QBitArray, QBuffer, QByteArray, QByteArrayView
from cutienator.QtCore import QChar, QDataStream, QDate, QDateTime, QDebug
from cutienator.QtCore import QDebugStateSaver, QEasingCurve, QIODevice
from cutienator.QtCore import QJsonArray, QJsonObject, QJsonValue
from cutienator.QtCore import QLatin1String, QLoggingCategory
from cutienator.QtCore import QMessageLogger, QPersistentModelIndex, QString
from cutienator.QtCore import QTextStream, QTime, QTimeZone, QtMsgType
from cutienator.QtCore import qInstallMessageHandler, qfloat16
from cutienator.occult import Rituals

from tests.cute.own_program import runProgram
from tests.in_folder import InFolder

#  A program that says its last words by 'fatal', and ends of them.
LAST = """
from cutienator.QtCore import QLoggingCategory, QMessageLogger, QtMsgType
one = QMessageLogger('here.cpp', 7, 'there')
line = %s
line << 'over now'
del line
print('never said')
"""


class TestSaidInLines(InFolder):
  """QDebug, QMessageLogger, QTextStream and the operators '<<'."""

  @staticmethod
  def said(write: Any) -> str:
    """Gives what is written into a QDebug, as it stands there."""
    data = QBuffer()
    data.open(QIODevice.OpenModeFlag.WriteOnly)
    line = QDebug(data)
    write(line)
    del line
    return bytes(data.data()).decode()

  @staticmethod
  def written(value: Any) -> str:
    """Gives what a value writes into a QDataStream of Qt 6.0, as the
    numbers of its bytes."""
    data = QByteArray()
    out = QDataStream(data, QIODevice.OpenModeFlag.WriteOnly)
    out.setVersion(QDataStream.Version.Qt_6_0)
    out << value
    return bytes(data).hex()

  @staticmethod
  def heard(call: Any) -> List[Tuple[Any, ...]]:
    """Gives the messages Qt hands out while something is called."""
    out = []
    before = qInstallMessageHandler(lambda kind, where, text: out.append(
        (kind, where.file, where.line, where.function, where.category,
         text)))
    try:
      call()
    finally:
      qInstallMessageHandler(before)
    return out

  def test_each_kind_of_text(self) -> None:
    """Letters and bytes, with quotes and without."""
    for value, quoted, plain in (
        (QChar('x'), "'x' ", 'x '),
        (QLatin1String(b'ab'), '"ab" ', 'ab '),
        (QByteArray(b'a\n'), '"a\\n" ', 'a\n '),
        (QByteArrayView(b'ab'), '"ab" ', 'ab '),
        (qfloat16(1.5), '1.5 ', '1.5 '),
        #  C++'s 'nullptr' for a text: one with nothing in it.
        (None, ' ', ' ')):
      with self.subTest(value=type(value).__name__):
        self.assertEqual(self.said(lambda out: out << value), quoted)
        self.assertEqual(
            self.said(lambda out: out.noquote() << value), plain)

  def test_spaces_and_quotes(self) -> None:
    """What stands between two values, and around a text."""

    def write(out: QDebug) -> None:
      """Sets each, and asks for it."""
      out.setAutoInsertSpaces(False)
      self.assertFalse(out.autoInsertSpaces())
      out << 1 << 2
      out.maybeSpace() << 3
      out.space() << 4
      self.assertTrue(out.autoInsertSpaces())
      out.maybeSpace() << 5
      out.setQuoteStrings(False)
      self.assertFalse(out.quoteStrings())
      out << 'a'
      out.quote() << 'b'
      self.assertTrue(out.quoteStrings())
      out.nospace().noquote() << 'c' << 'd'
      out.resetFormat()
      self.assertTrue(out.autoInsertSpaces())
      self.assertTrue(out.quoteStrings())
      out << 'e'

    self.assertEqual(self.said(write), '123 4  5 a "b" cd"e" ')

  def test_how_much(self) -> None:
    """The number of a line that says how much a value is to say."""

    def write(out: QDebug) -> None:
      """Sets it in both ways."""
      self.assertEqual(out.verbosity(), 2)
      out.setVerbosity(5)
      self.assertEqual(out.verbosity(), 5)
      out.verbosity(0) << 1
      self.assertEqual(out.verbosity(), 0)

    self.assertEqual(self.said(write), '1 ')

  def test_state_kept(self) -> None:
    """What was set after a QDebugStateSaver goes with it."""

    def write(out: QDebug) -> None:
      """Sets two things, and lets the saver go."""
      keeper = QDebugStateSaver(out)
      out.nospace().noquote() << 'a' << 'b'
      self.assertFalse(out.autoInsertSpaces())
      del keeper
      self.assertTrue(out.autoInsertSpaces())
      out << 'c' << 'd'

    self.assertEqual(self.said(write), 'ab "c" "d" ')

  def test_handed_out(self) -> None:
    """A line of each kind comes to who listens."""
    for kind in (QtMsgType.QtDebugMsg, QtMsgType.QtWarningMsg,
                 QtMsgType.QtCriticalMsg, QtMsgType.QtInfoMsg):
      with self.subTest(kind=kind.name):
        self.assertEqual(
            [(each[0], each[-1]) for each in self.heard(
                lambda: QDebug(kind) << 'word' << 3)],
            [(kind, '"word" 3')])

  def test_logger(self) -> None:
    """From which place in which file, and of which category."""
    of = QLoggingCategory('a.b')
    call = ctypes.CFUNCTYPE(ctypes.c_void_p)(
        lambda: of.uglySide.getAddress())
    asked = ctypes.cast(call, ctypes.c_void_p).value
    plain = QMessageLogger('here.cpp', 7, 'there')
    named = QMessageLogger('here.cpp', 8, 'there', 'c.d')
    of.setEnabled(QtMsgType.QtDebugMsg, True)
    for name, kind in (
        ('debug', QtMsgType.QtDebugMsg), ('info', QtMsgType.QtInfoMsg),
        ('warning', QtMsgType.QtWarningMsg),
        ('critical', QtMsgType.QtCriticalMsg)):
      with self.subTest(name=name):

        def speak() -> None:
          """One line in each way."""
          getattr(plain, name)() << 1
          getattr(named, name)() << 2
          getattr(plain, name)(of) << 3
          getattr(plain, name)(asked) << 4

        self.assertEqual(self.heard(speak), [
            (kind, 'here.cpp', 7, 'there', 'default', '1'),
            (kind, 'here.cpp', 8, 'there', 'c.d', '2'),
            (kind, 'here.cpp', 7, 'there', 'a.b', '3'),
            (kind, 'here.cpp', 7, 'there', 'a.b', '4')])

  def test_last_words(self) -> None:
    """A program that says something by 'fatal' ends of it."""
    category = "QLoggingCategory('a.b')"
    for call in ('one.fatal()', 'one.fatal(%s)' % category):
      with self.subTest(call=call):
        with self.assertRaises(AssertionError) as caught:
          runProgram(LAST % call)
        self.assertIn('over now', str(caught.exception))
        self.assertNotIn('never said', str(caught.exception))

  def test_rules_of_categories(self) -> None:
    """Which of them may speak at all."""
    of = QLoggingCategory('a.b')
    debug, warning = QtMsgType.QtDebugMsg, QtMsgType.QtWarningMsg
    self.assertTrue(of.isEnabled(warning))
    of.setEnabled(warning, False)
    self.assertFalse(of.isEnabled(warning))
    self.assertFalse(of.isWarningEnabled())
    self.addCleanup(QLoggingCategory.setFilterRules, '')
    QLoggingCategory.setFilterRules('a.*=true\na.b.warning=false')
    self.assertTrue(of.isEnabled(debug))
    self.assertFalse(of.isEnabled(warning))
    QLoggingCategory.setFilterRules('a.*=false')
    self.assertFalse(of.isEnabled(debug))

  def test_values_say(self) -> None:
    """The words C++ has for some of Qt's values."""
    zone = QTimeZone(QByteArray(b'Europe/Copenhagen'))
    held = QJsonObject()
    held.insert('k', QJsonValue(1))
    several = QJsonArray()
    several.append(QJsonValue(1))
    several.append(QJsonValue('b'))
    for value, words in (
        (QDateTime(QDate(2026, 7, 1), QTime(1, 2), QTimeZone.UTC),
         'QDateTime(2026-07-01 01:02:00.000 UTC Qt::UTC)'),
        (zone, 'QTimeZone("Europe/Copenhagen")'),
        (QJsonValue(1.5), 'QJsonValue(double, 1.5)'),
        (QJsonValue('a'), 'QJsonValue(string, "a")'),
        (several, 'QJsonArray([1,"b"])'),
        (held, 'QJsonObject({"k":1})'),
        (QPersistentModelIndex(), 'QModelIndex(-1,-1,0x0,QObject(0x0))')):
      with self.subTest(words=words):
        self.assertEqual(self.said(lambda out: out << value).strip(), words)
    self.assertIn('QEasingCurve::Linear', self.said(
        lambda out: out << QEasingCurve(QEasingCurve.Type.Linear)))

  def test_values_written(self) -> None:
    """The bytes C++ writes for them."""
    bits = QBitArray(5)
    bits.setBit(1)
    name = 'Europe/Copenhagen'.encode('utf-16-be')
    for value, there in (
        (QDateTime(QDate(2026, 7, 1), QTime(0, 0), QTimeZone.UTC),
         '0000000000258e270000000001'),
        (QTimeZone(QByteArray(b'Europe/Copenhagen')),
         '00000022' + name.hex()),
        (QDate(2026, 1, 2), '0000000000258d73'),
        (QTime(1, 2, 3), '0038cef8'), (bits, '000000000000000502'),
        (QEasingCurve(QEasingCurve.Type.InQuad), '01000000000000000000'),
        (QJsonValue(1.5), '023ff8000000000000'),
        (qfloat16(1.5), '3e00')):
      with self.subTest(value=type(value).__name__):
        self.assertEqual(self.written(value), there)

  def test_text_stream(self) -> None:
    """Letters, numbers and nothing, into a text and out of it."""
    data = QByteArray()
    out = QTextStream(data, QIODevice.OpenModeFlag.WriteOnly)
    out << None << qfloat16(2.5) << ' xyz\nsecond line\nthird'
    out.flush()
    self.assertEqual(bytes(data), b'2.5 xyz\nsecond line\nthird')
    back = QTextStream(data, QIODevice.OpenModeFlag.ReadOnly)
    number, letter = qfloat16(0.0), QChar()
    back >> number >> letter
    self.assertEqual((float(number), letter), (2.5, QChar(' ')))
    back >> letter
    self.assertEqual(letter, QChar('x'))
    line = QString()
    self.assertTrue(back.readLineInto(line))
    self.assertEqual(str(line), 'yz')
    self.assertTrue(back.readLineInto(line, 6))
    self.assertEqual(str(line), 'second')
    back.readAll()
    self.assertFalse(back.readLineInto(line))

  def test_node_in_a_text(self) -> None:
    """A piece of XML writes itself with what is below it, and one of
    another class has no such function."""
    if 'QtXml' not in Rituals.getInstalledParts():
      self.skipTest('QtXml is not installed')
    from cutienator.QtXml import QDomDocument
    one, data = QDomDocument(), QByteArray()
    self.assertTrue(one.setContent('<a><b k="1">x</b></a>'))
    out = QTextStream(data, QIODevice.OpenModeFlag.WriteOnly)
    self.assertIs(out << one.documentElement(), out)
    out << 'end'
    out.flush()
    self.assertEqual(bytes(data), b' <a>\n  <b k="1">x</b>\n </a>\nend')
    with self.assertRaises(TypeError):
      out << QTimeZone()

  def test_text_of_a_file(self) -> None:
    """Through an open file of C."""
    if os.name == 'nt':
      self.skipTest('the C library of Python is not that of Qt there')
    c = ctypes.CDLL(None)
    c.fopen.restype = ctypes.c_void_p
    c.fclose.argtypes = [ctypes.c_void_p]
    file = c.fopen(b'there.txt', b'w')
    out = QTextStream(file, QIODevice.OpenModeFlag.WriteOnly)
    out << 'written ' << 5
    out.flush()
    del out
    self.assertEqual(c.fclose(file), 0)
    self.assertEqual(self.read('there.txt'), b'written 5')
