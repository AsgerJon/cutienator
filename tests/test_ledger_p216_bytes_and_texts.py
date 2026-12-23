"""
The ledger's P216, the bytes and texts of QtCore: no QByteArray reads memory
of Python that is gone, 'self.tr' looks in the context of the class of the
program, and the forms C++ takes that were refused or did something else.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import base64
import copy
import gc
import sys
import unittest
from typing import TYPE_CHECKING
from unittest.mock import patch

from worktoy.dispatch import overload

from cutienator import QtCore
from cutienator.QtCore import QBuffer, QByteArray, QByteArrayList  # NOQA
from cutienator.QtCore import QByteArrayView, QCborArray, QCborMap  # NOQA
from cutienator.QtCore import QCborValue, QChar, QCoreApplication  # NOQA
from cutienator.QtCore import QDebug, QIODevice, QJsonArray  # NOQA
from cutienator.QtCore import QJsonDocument, QJsonObject  # NOQA
from cutienator.QtCore import QJsonValue, QLatin1Char, QList  # NOQA
from cutienator.QtCore import QLocale, QMargins, QMarginsF  # NOQA
from cutienator.QtCore import QMimeData, QNoDebug, QObject, QRect  # NOQA
from cutienator.QtCore import QRectF, QResource, QString, QTimer  # NOQA
from cutienator.QtCore import QTranslator, QUrl, QVariant  # NOQA

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List

#  How many bytes the tests of memory hand over: so many that the system
#  gives them out anew at once after they are let go of.
SIZE = 100000

#  A resource file of 'rcc' of Qt 6.12.0, not compressed: ':/p216/a.txt',
#  which holds the letter 'A' 40 times.
RESOURCE = base64.b64decode(''.join((
    'cXJlcwAAAAMAAABiAAAAGAAAAEQAAAAAAAAAKEFBQUFBQUFBQUFBQUFBQUFBQUFBQU',
    'FBQUFBQUFBQUFBQUFBQUFBQUEABAAHNUYAcAAyADEANgAFAGRb9ABhAC4AdAB4AHQA',
    'AAAAAAIAAAABAAAAAQAAAAAAAAAAAAAAAAACAAAAAQAAAAIAAAAAAAAAAAAAAA4AAA',
    'AAAAEAAAAAAAABop3mY6I=')))

#  A translation file into Danish, as 'lrelease' of Qt 6.12.0 makes it, with
#  the contexts 'lupdate' writes down for the classes of 'TestTr': in 'Base'
#  'Close' and 'All', in 'Menu' 'Open' (with the words 'a file' another one),
#  'All', '%n file(s)' and '%n page', in 'Inner' 'Inside', in 'QObject' 'Own'
#  and 'Open', and in 'QTimer' 'Tick'.
DANISH = base64.b64decode(''.join((
    'PLhkGMrvnJXNIRy/YKG93acAAAAFZGFfREtCAAAAWAAASCwAAAAAAABILAAAAQ0AAF',
    'beAAABtwAFZr4AAAExAAVmvgAAAYkABa+bAAAB3gBKNpUAAAA2BDOq5QAAAVQFBZ+l',
    'AAAAWgwHZ/UAAADKDQC/OQAAAIZpAAACAwMAAAAaAEEAbABsAGUAIABmAHIAYQAgAE',
    'IAYQBzAGUIAAAAAAYAAAADQWxsBwAAAARCYXNlAQMAAAAGAEwAdQBrCAAAAAAGAAAA',
    'BUNsb3NlBwAAAARCYXNlAQMAAAAMAEkAbgBkAGUAbgBpCAAAAAAGAAAABkluc2lkZQ',
    'cAAAAFSW5uZXIBAwAAAAwAJQBuACAAZgBpAGwDAAAAEAAlAG4AIABmAGkAbABlAHII',
    'AAAAAAYAAAAKJW4gZmlsZShzKQcAAAAETWVudQEDAAAADgAlAG4AIABwAGEAZwBlAw',
    'AAABAAJQBuACAAcABhAGcAZQBzCAAAAAAGAAAAByVuIHBhZ2UHAAAABE1lbnUBAwAA',
    'AAgAQQBsAGwAZQgAAAAABgAAAANBbGwHAAAABE1lbnUBAwAAAAYAxQBiAG4IAAAAAA',
    'YAAAAET3BlbgcAAAAETWVudQEDAAAAEgDFAGIAbgAgAGYAaQBsAGUAbggAAAAGYSBm',
    'aWxlBgAAAARPcGVuBwAAAARNZW51AQMAAAAOAFEAdABzACAAxQBiAG4IAAAAAAYAAA',
    'AET3BlbgcAAAAHUU9iamVjdAEDAAAACABFAGcAZQBuCAAAAAAGAAAAA093bgcAAAAH',
    'UU9iamVjdAEDAAAABgBUAGkAawgAAAAABgAAAARUaWNrBwAAAAZRVGltZXIBiAAAAA',
    'IBAQ==')))


def _bytesOfA() -> bytes:
  """Gives bytes nothing else holds."""
  return bytes([65]) * SIZE


def _churn() -> List:
  """Gives objects made where those just let go of were."""
  gc.collect()
  letters = [QChar('z') for _ in range(200)]
  for letter in letters:
    letter.unicode()
  return [letters, [bytes([66]) * SIZE for _ in range(30)],
          [bytes([66]) * len(RESOURCE) for _ in range(200)]]


class TestRawData(unittest.TestCase):
  """The bytes behind a QByteArray live as long as anything reads them."""

  def _raws(self) -> List[QByteArray]:
    """Gives a QByteArray by each function that reads bytes in place."""
    fromText, ofBytes = QByteArray(), QByteArray()
    fromText.setRawData('A' * SIZE, SIZE)
    ofBytes.setRawData(_bytesOfA(), SIZE)
    return [QByteArray.fromRawData(_bytesOfA()), fromText, ofBytes]

  def test_a_copy_outlives_the_first(self) -> None:
    """Each way a program has of copying one: the copy still reads the bytes
    it was made of after the first object and the bytes are gone."""

    def swapped(raw: QByteArray) -> QByteArray:
      """Another array that took over what it holds."""
      other = QByteArray()
      other.swap(raw)
      return other

    def mime(raw: QByteArray) -> QMimeData:
      """The data of a drag, which holds a copy."""
      data = QMimeData()
      data.setData('x/y', raw)
      return data

    def buffer(raw: QByteArray) -> QBuffer:
      """A device that holds a copy."""
      device = QBuffer()
      device.setData(raw)
      return device

    ways = {
        'copy': (QByteArray, bytes),
        'copy.copy': (copy.copy, bytes),
        'QVariant': (QVariant, lambda held: bytes(held.toByteArray())),
        'left': (lambda raw: raw.left(SIZE), bytes),
        'swap': (swapped, bytes),
        'mime': (mime, lambda held: bytes(held.data('x/y'))),
        'buffer': (buffer, lambda held: bytes(held.data())),
        'itself': (lambda raw: raw, bytes),
    }

    def made(turn: int, copied: Callable) -> Any:
      """What holds the bytes once the array it was made of is gone."""
      return copied(self._raws()[turn])

    for turn in range(3):
      for name, (copied, read) in ways.items():
        with self.subTest(turn=turn, way=name):
          held = made(turn, copied)
          others = _churn()
          self.assertTrue(read(held) == _bytesOfA())
          del others

  def test_a_list_of_them(self) -> None:
    """A list holds copies as well."""

    def made() -> QList:
      """The list, once each array it was made of is gone."""
      found = QList[QByteArray](self._raws())
      self.assertEqual(found.size(), 3)
      return found

    held = made()
    others = _churn()
    for one in held:
      self.assertTrue(bytes(one) == _bytesOfA())
    del others

  def test_what_raw_data_says_of_itself(self) -> None:
    """The array holds what C++'s holds: no bytes are not no array, and with
    a size of 0 Qt clears it."""
    empty = QByteArray.fromRawData(b'')
    self.assertEqual((empty.isEmpty(), empty.isNull()), (True, False))
    data = QByteArray(b'abc')
    data.setRawData(b'xyz', 0)
    self.assertEqual((data.isEmpty(), data.isNull()), (True, True))
    data.setRawData(b'x\x00z', 3)
    self.assertEqual(bytes(data), b'x\x00z')
    data.append(b'!')
    self.assertEqual(bytes(data), b'x\x00z!')

  def test_a_text_of_a_letter(self) -> None:
    """'QString.setRawData' reads a QChar in place, and so did a copy."""

    def made() -> QVariant:
      """A copy, once the text and the letter are gone."""
      letter, text = QChar('a'), QString()
      self.assertEqual(text.setRawData(letter, 1), 'a')
      return QVariant(text)

    held = made()
    others = _churn()
    self.assertEqual(held.toString(), 'a')
    del others
    #  Of no letters it is empty and not null, and reads none in place.
    letter, text = QChar('a'), QString('abc')
    self.assertEqual(text.setRawData(letter, 0), '')
    self.assertEqual((text.isEmpty(), text.isNull()), (True, False))
    self.assertEqual(text.constData().unicode(), 0)
    self.assertEqual(text.setRawData(None, 0), '')
    self.assertTrue(text.isNull())

  def test_a_text_of_its_own_letters(self) -> None:
    """The letters may be those of the text itself; a size below 0 ended
    the program."""
    text = QString('hello')
    self.assertEqual(text.setRawData(text.constData(), 4), 'hell')
    for wrong in (text.constData(), QChar('a'), None):
      with self.assertRaises(ValueError):
        text.setRawData(wrong, -1)
    self.assertEqual(str(text), 'hell')

  def test_an_error_in_the_middle(self) -> None:
    """A handler of a signal may raise between any two calls: the array then
    holds what it held before, and never the bytes in place."""

    class Late(Exception):
      """What such a handler raises."""

    def late(frame: Any, event: str, arg: Any) -> None:
      """Raises where Qt has handed out an array that reads in place."""
      if frame.f_code.co_name == 'detach':
        raise Late

    data = QByteArray(b'before')
    tracing = sys.gettrace()
    sys.settrace(late)
    try:
      with self.assertRaises(Late):
        data.setRawData(b'after', 5)
    finally:
      sys.settrace(tracing)
    self.assertEqual(bytes(data), b'before')
    self.assertGreater(data.capacity(), 0)

  def test_a_resource_of_python(self) -> None:
    """Qt gives the bytes of a resource where they are, and memory of Python
    goes as the resource is unregistered."""
    memory = bytes(bytearray(RESOURCE))
    self.assertTrue(QResource.registerResource(memory))
    data = QResource(':/p216/a.txt').uncompressedData()
    gc.collect()
    self.assertTrue(QResource.unregisterResource(memory))
    del memory
    others = _churn()
    self.assertEqual(bytes(data), b'A' * 40)
    del others


class TestTr(unittest.TestCase):
  """'tr' in a class of a program."""

  @classmethod
  def setUpClass(cls) -> None:
    """Installs the translations, for which Qt needs an application."""
    cls.app = QCoreApplication.instance() or QCoreApplication(['p216'])
    cls.translator = QTranslator()
    assert cls.translator.load(DANISH, len(DANISH))
    QCoreApplication.installTranslator(cls.translator)

    class Base(QObject):
      """What the menu is built on."""

      def close(self) -> str:
        """A text of this class."""
        return self.tr('Close')

      def all(self) -> str:
        """A text both classes have."""
        return self.tr('All')

    class Menu(Base):
      """The class of the program."""

      class Inner(QObject):
        """One written inside it."""

      def ofQt(self) -> str:
        """Asks Qt's."""
        return super(Base, self).tr('Open')

    cls.Base, cls.Menu = Base, Menu

  @classmethod
  def tearDownClass(cls) -> None:
    """Takes the translations out for the tests of other files."""
    QCoreApplication.removeTranslator(cls.translator)

  def test_the_context_of_the_class(self) -> None:
    """A text 'lupdate' wrote down under the class of the program is found,
    from the object and from the class."""
    menu = self.Menu()
    self.assertEqual(menu.tr('Open'), 'Åbn')
    self.assertEqual(self.Menu.tr('Open'), 'Åbn')
    self.assertEqual(menu.tr('Open', 'a file'), 'Åbn filen')
    self.assertEqual(self.Menu.Inner().tr('Inside'), 'Indeni')

  def test_the_contexts_it_is_built_on(self) -> None:
    """Then those of the classes it is built on, those of Qt last."""
    menu = self.Menu()
    self.assertEqual(menu.close(), 'Luk')
    self.assertEqual(menu.all(), 'Alle')
    self.assertEqual(self.Base().all(), 'Alle fra Base')
    self.assertEqual(menu.tr('Own'), 'Egen')

    class Clock(QTimer):
      """Built on a class of Qt with texts of its own."""

    self.assertEqual(Clock().tr('Tick'), 'Tik')
    self.assertEqual(Clock().tr('Own'), 'Egen')
    self.assertEqual(menu.tr('Tick'), 'Tick')

  def test_a_number(self) -> None:
    """The form of the word goes by the number, also where the first form is
    the text itself, and one with no translation has its number."""
    menu = self.Menu()
    for text, n, said in (('%n file(s)', 1, '1 fil'),
                          ('%n file(s)', 3, '3 filer'),
                          ('%n page', 3, '3 pages'),
                          ('%n page', 1, '1 page'),
                          ('%n of 100%', 5, '5 of 100%'),
                          ('%Ln', 7, '7'),
                          ('%n left', -1, '%n left')):
      with self.subTest(text=text, n=n):
        self.assertEqual(menu.tr(text, None, n), said)

    class Longer(self.Menu):
      """Has no text of its own."""

    #  For Qt a number from 2 ** 31 on is below 0, and so no number.
    self.assertEqual(Longer().tr('%n file(s)', None, 2 ** 31), '%n fil')

  def test_a_mixin(self) -> None:
    """A class of plain Python beside the class of Qt has a context too."""

    class Menu:
      """No class of Qt, by the name of the context."""

      def said(self) -> str:
        """A text of this class."""
        return self.tr('Open')

    class Window(Menu, QObject):
      """Has both."""

    self.assertEqual(Window().said(), 'Åbn')

  def test_the_tr_of_qt_stays(self) -> None:
    """That of a class of Qt asks in the context of the class alone."""
    self.assertEqual(QObject.tr('Open'), 'Qts Åbn')
    self.assertEqual(QObject.tr('Close'), 'Close')
    self.assertEqual(QObject().tr('Open'), 'Qts Åbn')
    self.assertEqual(QTimer.tr('Own'), 'Own')
    self.assertEqual(self.Menu().ofQt(), 'Qts Åbn')

  def test_a_tr_of_the_program_stays(self) -> None:
    """A 'tr' the program writes is its own, also for a class built on it."""

    class Own(self.Menu):
      """Writes one."""

      def tr(self, text: str) -> str:
        """Its own."""
        return 'own ' + text

    class Further(Own):
      """Inherits it."""

    class Mixin:
      """No class of Qt, with one."""

      def tr(self, text: str) -> str:
        """Its own."""
        return 'mixed ' + text

    class Mixed(Mixin, QObject):
      """Inherits it before that of Qt."""

    self.assertEqual(Own().tr('Open'), 'own Open')
    self.assertEqual(Further().tr('Open'), 'own Open')
    self.assertEqual(Mixed().tr('Open'), 'mixed Open')

  def test_a_tr_of_the_second_class(self) -> None:
    """Of two classes the first writes none: Python finds the one the second
    writes, before that of Qt."""

    class First(QObject):
      """Writes none."""

    class Plain(QObject):
      """Writes one."""

      def tr(self, text: str) -> str:
        """Its own."""
        return 'plain ' + text

    class Overloaded(QObject):
      """Writes one as worktoy does."""

      @overload(str)
      def tr(self, text: str) -> str:
        """Its own."""
        return 'over ' + text

    class Both(First, Plain):
      """Has the second one's."""

    class Over(First, Overloaded):
      """Has the second one's."""

    class Further(Both):
      """Inherits it."""

    self.assertEqual(Both().tr('Open'), 'plain Open')
    self.assertEqual(Further().tr('Open'), 'plain Open')
    self.assertEqual(Over().tr('Open'), 'over Open')
    self.assertEqual(First().tr('Open'), 'Qts Åbn')

  def test_a_form_added_to_the_tr_of_qt(self) -> None:
    """A class of the program may add a form with '@overload': those of Qt
    stay beside it, also where a class of the program lies between."""

    class Adding(self.Menu):
      """Has a form for a number."""

      @staticmethod
      @overload(int)
      def tr(number: int) -> str:
        """Its own."""
        return 'number %d' % number

    self.assertEqual(Adding().tr(5), 'number 5')
    self.assertEqual(Adding().tr('Open'), 'Qts Åbn')
    self.assertEqual(Adding.tr('Open'), 'Qts Åbn')

  def test_what_is_no_text(self) -> None:
    """No text gives an empty one, as in C++; anything else is refused."""
    menu = self.Menu()
    self.assertEqual(menu.tr(None), '')
    self.assertEqual(menu.tr(b'Open'), 'Åbn')
    self.assertEqual(menu.tr(b'%n left', None, 2), '2 left')
    for wrong in ((5,), ('Open', 5), ('Open', None, 1.5), ()):
      with self.subTest(wrong=wrong):
        with self.assertRaises(TypeError):
          menu.tr(*wrong)


class TestOperators(unittest.TestCase):
  """What stands beside a rectangle, margins or a region."""

  def test_whole_rectangle_and_margins(self) -> None:
    """C++ makes a QRectF of a QRect beside a QMarginsF."""
    rect, margins = QRect(10, 10, 20, 20), QMarginsF(0.5, 1, 1.5, 2)
    wider = QRectF(9.5, 9, 22, 23)
    for found in (rect + margins, margins + rect):
      self.assertIsInstance(found, QRectF)
      self.assertEqual(found, wider)
    self.assertEqual(rect - margins, QRectF(10.5, 11, 18, 17))
    self.assertIsInstance(rect + QMargins(1, 1, 1, 1), QRect)
    for wrong in (lambda: margins - rect, lambda: rect + 1.5):
      with self.assertRaises(TypeError):
        wrong()

  def test_or_and_xor(self) -> None:
    """'|', '&' and '^' convert what stands on the right as '+' does."""
    small, big = QRect(0, 0, 4, 4), QRect(2, 2, 8, 8)
    self.assertEqual(QRectF(small) | big, QRectF(0, 0, 10, 10))
    self.assertEqual(QRectF(small) & big, QRectF(2, 2, 2, 2))
    rect = QRectF(small)
    rect |= big
    self.assertEqual(rect, QRectF(0, 0, 10, 10))
    rect &= small
    self.assertEqual(rect, QRectF(0, 0, 4, 4))
    for wrong in (lambda: small | QRectF(big), lambda: QRectF(small) | 3,
                  lambda: QRectF(small) & None):
      with self.assertRaises(TypeError):
        wrong()

  def test_a_region(self) -> None:
    """A region with a rectangle and with a polygon."""
    try:
      from cutienator.QtGui import QPolygon, QRegion
    except (ImportError, OSError) as error:
      self.skipTest('no QtGui here: %s' % error)
    small, big = QRect(0, 0, 4, 4), QRect(2, 2, 8, 8)
    region = QRegion(small)
    self.assertEqual(region | big, region.united(QRegion(big)))
    self.assertEqual(region ^ big, region.xored(QRegion(big)))
    polygon = QPolygon(big)
    self.assertEqual(region & polygon, region.intersected(QRegion(polygon)))
    region |= big
    self.assertEqual(region, QRegion(small).united(QRegion(big)))
    region ^= big
    self.assertEqual(region, QRegion(small).subtracted(QRegion(big)))

  def test_margins_divided_by_nothing(self) -> None:
    """A whole number of 0 is refused, and -1 where a side has no negative,
    which ended the program."""
    margins = QMargins(1, -2, 6, 8)
    with self.assertRaises(ZeroDivisionError):
      margins / 0
    with self.assertRaises(ZeroDivisionError):
      margins /= 0
    self.assertEqual(margins, QMargins(1, -2, 6, 8))
    self.assertEqual(margins / 2, QMargins(0, -1, 3, 4))
    self.assertEqual(margins / -1, QMargins(-1, 2, -6, -8))
    least = QMargins(1, 2, 3, -2 ** 31)
    #  A ritual takes the second for a C++ 'int' too, where it is -1.
    for divisor in (-1, 2 ** 32 - 1):
      with self.assertRaises(OverflowError):
        least / divisor
      with self.assertRaises(OverflowError):
        least /= divisor
    self.assertEqual((least / 2).bottom(), -2 ** 30)


class TestChar(unittest.TestCase):
  """One 'char' of C++ in the functions beside those of QByteArray."""

  def test_a_letter_of_latin_1(self) -> None:
    """A number, a letter and one byte make the same one."""
    for given in (200, chr(200), b'\xc8', bytearray(b'\xc8')):
      with self.subTest(given=given):
        self.assertEqual(QLatin1Char(given).unicode(), 200)
        self.assertEqual(QChar.fromLatin1(given).unicode(), 200)
    self.assertEqual(QLatin1Char(0).unicode(), 0)
    for call in (QLatin1Char, QChar.fromLatin1):
      for wrong in (256, -1, chr(0x20AC), 'ab', ''):
        with self.subTest(call=call, wrong=wrong):
          with self.assertRaises(ValueError):
            call(wrong)
      for wrong in (True, None, 2.5, b'ab'):
        with self.subTest(call=call, wrong=wrong):
          with self.assertRaises(TypeError):
            call(wrong)

  def test_the_letter_of_a_format(self) -> None:
    """The letter a number is written by, where a precision follows; without
    one, a number is the base or the width it was before."""
    c, text = QLocale.c(), QString()
    for given in ('f', ord('f'), b'f'):
      with self.subTest(given=given):
        self.assertEqual(QString.number(2.5, given, 2), '2.50')
        self.assertEqual(text.setNum(2.5, given, 2), '2.50')
        self.assertEqual(c.toString(2.5, given, 2), '2.50')
        self.assertEqual(QString('%1').arg(2.5, 6, given, 2), '  2.50')
        self.assertEqual(
            QString('%1').arg(2.5, 6, given, 2, QChar('.')), '..2.50')
    self.assertEqual(QString.number(255, 16), 'ff')
    self.assertEqual(c.toString(5, 3, 0x2E), '..5')
    for call in (QString.number, text.setNum, c.toString):
      with self.assertRaises(ValueError):
        call(2.5, 300, 2)
      with self.assertRaises(TypeError):
        call(2.5, True, 2)
      with self.assertRaises(TypeError):
        call(2.5, 102)
    for wrong in (300, ord('q'), 'ff'):
      with self.assertRaises(ValueError):
        QString('%1').arg(2.5, 0, wrong, 2)
    with self.assertRaises(TypeError):
      QString('%1').arg(2.5, 0, 16)

  def test_a_quote_of_a_debug(self) -> None:
    """'maybeQuote' takes a 'char' as well."""
    buffer = QBuffer()
    buffer.open(QIODevice.OpenModeFlag.WriteOnly)
    debug = QDebug(buffer)
    debug.nospace()
    debug.maybeQuote(ord('!'))
    debug.maybeQuote(b'?')
    debug.maybeQuote()
    del debug
    gc.collect()
    self.assertEqual(bytes(buffer.data()), b'!?"')
    self.assertIsNotNone(QNoDebug().maybeQuote(33))
    with self.assertRaises(ValueError):
      QNoDebug().maybeQuote(256)

  def test_a_byte_added(self) -> None:
    """'array + 65' and 'array += 65' add the byte, as C++ does."""
    data = QByteArray(b'ab')
    self.assertEqual(bytes(data + 65), b'abA')
    self.assertEqual(bytes(data + 0), b'ab\x00')
    data += 200
    data += chr(200)
    data += b'\xc8'
    self.assertEqual(bytes(data), b'ab\xc8\xc8\xc8')
    for wrong in (256, -1):
      with self.assertRaises(ValueError):
        data + wrong
      with self.assertRaises(ValueError):
        data += wrong
    for wrong in (True, 1.5, None):
      with self.assertRaises(TypeError):
        data + wrong
    #  'sum' begins with 0, which would be a byte of the array.
    with self.assertRaises(TypeError):
      sum([data, data])
    self.assertEqual(bytes(data), b'ab\xc8\xc8\xc8')

  def test_a_letter_put_in(self) -> None:
    """'insert' puts in the one byte of a letter, as 'append' does, and a
    longer text in UTF-8."""
    for given in (200, chr(200), b'\xc8'):
      with self.subTest(given=given):
        data = QByteArray(b'ab')
        data.insert(1, given)
        self.assertEqual(bytes(data), b'a\xc8b')
    data = QByteArray(b'ab')
    data.insert(1, chr(200) * 2)
    self.assertEqual(bytes(data), b'a' + b'\xc3\x88' * 2 + b'b')
    for wrong in (256, chr(0x20AC)):
      with self.assertRaises(ValueError):
        data.insert(1, wrong)

  def test_letters_erased(self) -> None:
    """'QString.erase' takes places, and refuses a letter, whose address
    lies in no text."""
    text = QString('abcdef')
    self.assertEqual(text.erase(1), 1)
    self.assertEqual(str(text), 'acdef')
    self.assertEqual(text.erase(1, 3), 1)
    self.assertEqual(str(text), 'aef')
    self.assertEqual(text.erase(2, 2), 2)
    self.assertEqual(text.erase(2), 2)
    self.assertEqual(str(text), 'ae')
    for wrong in ((2,), (-1,), (1, 0), (0, 3)):
      with self.subTest(wrong=wrong):
        with self.assertRaises(IndexError):
          text.erase(*wrong)
    for wrong in ((QChar('a'),), (None,), (QChar('a'), QChar('e'))):
      with self.subTest(wrong=wrong):
        with self.assertRaises(TypeError):
          text.erase(*wrong)
    self.assertEqual(str(text), 'ae')


class TestNone(unittest.TestCase):
  """What None stands for."""

  def test_null_of_cbor_and_json(self) -> None:
    """None is null, by itself and where a function takes a value, as it is
    in a list and in a dict."""
    for one, many in ((QJsonValue, QJsonArray), (QCborValue, QCborArray)):
      with self.subTest(one=one.__name__):
        self.assertTrue(one(None).isNull())
        array = many([None])
        array.append(None)
        self.assertEqual(array.size(), 2)
        self.assertTrue(array[0].isNull() and array[1].isNull())
        self.assertTrue(array.contains(None))
        self.assertTrue(one('').isString())
    held = QJsonObject()
    held.insert('a', None)
    self.assertEqual(bytes(QJsonDocument(held).toJson(
        QJsonDocument.JsonFormat.Compact)), b'{"a":null}')
    pairs = QCborMap()
    pairs.insert('a', None)
    self.assertTrue(pairs.value('a').isNull())

  def test_no_device_to_read(self) -> None:
    """'QDomDocument.setContent(None)', which ended the program, is refused
    in each form; a device is read."""
    try:
      from cutienator.QtXml import QDomDocument
      document = QDomDocument()
      document.isNull()
    except (ImportError, OSError) as error:
      self.skipTest('no QtXml here: %s' % error)
    options = QDomDocument.ParseOption.Default
    for wrong in ((None,), (None, options), (None, None), (None, True),
                  (None, QString()), (None, False, None),
                  (None, True, QString())):
      with self.subTest(wrong=wrong):
        with self.assertRaises(TypeError):
          document.setContent(*wrong)
    buffer = QBuffer()
    buffer.setData(b'<a/>')
    self.assertTrue(buffer.open(QIODevice.OpenModeFlag.ReadOnly))
    self.assertTrue(document.setContent(buffer))
    self.assertEqual(document.documentElement().tagName(), 'a')


class TestNames(unittest.TestCase):
  """Names of Qt that were missing."""

  def test_the_other_markers(self) -> None:
    """Each gives back the text it is handed, those with a comment both."""
    for name in ('QT_TR_N_NOOP', 'QT_TRID_NOOP', 'QT_TRID_N_NOOP'):
      with self.subTest(name=name):
        marker = getattr(QtCore, name)
        self.assertEqual(marker('%n file(s)'), '%n file(s)')
        for wrong in ((), (5,), ('Menu', 'Open')):
          with self.assertRaises(TypeError):
            marker(*wrong)
    self.assertEqual(QtCore.QT_TRANSLATE_N_NOOP('Menu', 'Open'), 'Open')
    for name in ('QT_TRANSLATE_NOOP3_UTF8', 'QT_TRANSLATE_N_NOOP3'):
      with self.subTest(name=name):
        self.assertEqual(getattr(QtCore, name)(
            'Menu', '%n file(s)', 'a file'), ('%n file(s)', 'a file'))
    self.assertEqual(QCoreApplication.translate(
        'Menu', *QtCore.QT_TRANSLATE_N_NOOP3('Menu', '%n of it', 'x'), 3),
        '3 of it')

  def test_byte_arrays_joined(self) -> None:
    """'QByteArrayList.join' with nothing, a 'char', bytes and a view."""
    held = QByteArrayList([b'ab', b'', b'c\x00d'])
    for given, sep in (((), b''), ((b', ',), b', '), ((0,), b'\x00'),
                       ((chr(200),), b'\xc8'), (('\xc8\xc8',), 4 * b'%c' % (
                           0xC3, 0x88, 0xC3, 0x88)),
                       (('',), b''), ((QByteArray(b'--'),), b'--'),
                       ((QByteArrayView(b'-+-'),), b'-+-')):
      with self.subTest(given=given):
        found = held.join(*given)
        self.assertIsInstance(found, QByteArray)
        self.assertEqual(bytes(found), sep.join((b'ab', b'', b'c\x00d')))
    self.assertTrue(QByteArrayList().join(b',').isEmpty())
    self.assertEqual(
        bytes(QByteArray(b'a,b').split(',').join(b';')), b'a;b')
    for wrong in (300, chr(0x20AC)):
      with self.assertRaises(ValueError):
        held.join(wrong)
    for wrong in (None, True, 1.5, [b'a']):
      with self.assertRaises(TypeError):
        held.join(wrong)
    self.assertFalse(hasattr(QList[QUrl], 'join'))

  def test_a_join_there_is_no_room_for(self) -> None:
    """The system is asked for the room of the whole before Qt joins, which
    ends the program where there is none."""
    held = QByteArrayList([b'ab', b'cd', b'e'])
    with patch.object(
        QByteArrayList, '_roomFor', side_effect=MemoryError) as room:
      with self.assertRaises(MemoryError):
        held.join(b', ')
    room.assert_called_once_with(9, 1, 'QByteArrayList::join')


if __name__ == '__main__':
  unittest.main()
