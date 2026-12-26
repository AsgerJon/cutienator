"""
TestCodecsAndViews turns bytes into text and back, all at once and piece by
piece, with a codec of a program too, and looks at a part of a text. By hand:
Charon has no codec to hand over, and which there are the machine says.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any, List
from unittest import SkipTest

from worktoy.work_test import BaseTest

from cutienator.QtCore import QByteArray, QChar, QString
from cutienator.QtCore import QStringConverterBase
from cutienator.occult import Rituals

if 'QtCore5Compat' not in Rituals.getInstalledParts():
  raise SkipTest('QtCore5Compat is not installed here')

from cutienator.QtCore5Compat import QLinkedListData, QRegExp, QStringRef
from cutienator.QtCore5Compat import QTextCodec, QTextDecoder, QTextEncoder

FLAG = QStringConverterBase.Flag
MARK = b'\xef\xbb\xbf'


class Shifted(QTextCodec):
  """A codec of a program: each letter is the one before it."""

  def __init__(self) -> None:
    """Qt keeps a list of all there are, and finds it there."""
    super().__init__()
    self.states = []  # type: List[Any]

  def name(self) -> QByteArray:
    """What it is found by."""
    return QByteArray(b'x-shifted')

  def aliases(self) -> List[QByteArray]:
    """What else it is found by."""
    return [QByteArray(b'x-moved')]

  def mibEnum(self) -> int:
    """A number nobody has."""
    return 7007

  def convertToUnicode(self, data: bytes, state: Any) -> str:
    """One up."""
    self.states.append(state)
    return ''.join(chr(each + 1) for each in bytes(data))

  def convertFromUnicode(self, data: Any, length: int,
                         state: Any) -> QByteArray:
    """One down, of the first letter alone."""
    self.states.append(state)
    self.length = length
    return QByteArray(bytes((data.unicode() - 1,)))


class TestCodecsAndViews(BaseTest):
  """QTextCodec, QTextDecoder, QTextEncoder, QStringRef and QRegExp."""

  @classmethod
  def setUpClass(cls) -> None:
    """Qt keeps a codec for as long as the program runs."""
    super().setUpClass()
    cls.shifted = Shifted()

  def codec(self, name: str) -> QTextCodec:
    """Gives a codec every machine has."""
    out = QTextCodec.codecForName(name)
    self.assertIsNotNone(out, name)
    return out

  def test_which_there_are(self) -> None:
    """The names and the numbers of all."""
    names = [bytes(each) for each in QTextCodec.availableCodecs()]
    self.assertIn(b'UTF-8', names)
    self.assertIn(106, [*QTextCodec.availableMibs()])
    self.assertEqual(self.codec('UTF-8').mibEnum(), 106)
    #  Nobody has used the codec of the program yet: the constructor puts
    #  it into the list of all there are.
    self.assertIn(b'x-shifted', names)
    self.assertIn(b'x-moved', names)
    self.assertIs(QTextCodec.codecForName('x-moved'), self.shifted)
    self.assertIs(QTextCodec.codecForMib(7007), self.shifted)

  def test_which_it_is(self) -> None:
    """A page, or a text, says by its first bytes how it is written."""
    latin, other = self.codec('ISO-8859-1'), self.codec('UTF-16')
    page = QByteArray(b'<html><head><meta charset="iso-8859-1"></head>')
    found = QTextCodec.codecForHtml(page, other)
    self.assertEqual(found.name(), latin.name())
    found = QTextCodec.codecForHtml(QByteArray(b'<html>'), other)
    self.assertEqual(found.name(), other.name())
    for data, name in ((MARK + b'hay', b'UTF-8'),
                       (b'\xfe\xff\x00h', b'UTF-16BE'),
                       (b'\xff\xfeh\x00', b'UTF-16LE'),
                       (b'hay', b'ISO-8859-1')):
      with self.subTest(data=data):
        found = QTextCodec.codecForUtfText(QByteArray(data), latin)
        self.assertEqual(bytes(found.name()), name)

  def test_of_the_machine(self) -> None:
    """The codec of the machine, for as long as a program says so."""
    before = QTextCodec.codecForLocale().name()
    self.addCleanup(QTextCodec.setCodecForLocale, None)
    for name in ('ISO-8859-1', 'UTF-16'):
      QTextCodec.setCodecForLocale(self.codec(name))
      self.assertEqual(bytes(QTextCodec.codecForLocale().name()),
                       name.encode())
    QTextCodec.setCodecForLocale(None)
    self.assertEqual(QTextCodec.codecForLocale().name(), before)

  def test_all_at_once(self) -> None:
    """Bytes to text and back."""
    letter = '\u00e6'
    for name, data in (('UTF-8', b'\xc3\xa6'), ('ISO-8859-1', b'\xe6')):
      with self.subTest(name=name):
        one = self.codec(name)
        self.assertEqual(one.toUnicode(data, None), letter)
        self.assertEqual(one.convertToUnicode(data, None), letter)
        self.assertEqual(bytes(one.fromUnicode(QChar(letter), 1)), data)
        self.assertEqual(
            bytes(one.fromUnicode(QChar(letter), 1, None)), data)
        self.assertEqual(
            bytes(one.convertFromUnicode(QChar(letter), 1, None)), data)

  def test_of_a_program(self) -> None:
    """Qt asks a codec of a program, and hands it the state it is in."""
    one = self.shifted
    del one.states[:]
    self.assertEqual(one.toUnicode(QByteArray(b'g`x')), 'hay')
    self.assertEqual(bytes(one.fromUnicode('h')), b'g')
    self.assertEqual((len(one.states), one.length), (2, 1))
    #  Asked with no state it hands on that there is none.
    self.assertEqual(one.toUnicode(b'g', None), 'h')
    self.assertIsNone(one.states.pop())
    decoder = QTextDecoder(one)
    self.assertEqual(decoder.toUnicode(b'g'), 'h')
    self.assertEqual(decoder.toUnicode(b'`'), 'a')
    self.assertIsNotNone(one.states[2])
    self.assertEqual(one.states[2], one.states[3])
    self.assertEqual(bytes(QTextEncoder(one).fromUnicode('h')), b'g')

  def test_read_piece_by_piece(self) -> None:
    """A letter that comes in two pieces is one all the same."""
    one = QTextDecoder(self.codec('UTF-8'))
    self.assertFalse(one.needsMoreData())
    self.assertEqual(one.toUnicode(b'a\xc3'), 'a')
    self.assertTrue(one.needsMoreData())
    self.assertFalse(one.hasFailure())
    self.assertEqual(one.toUnicode(QByteArray(b'\xa6b')), '\u00e6b')
    self.assertFalse(one.needsMoreData())
    #  Into a text that is there Qt writes on with UTF-8, and anew with
    #  the others.
    text = QString('more ')
    one.toUnicode(text, b'hay\xc3')
    one.toUnicode(text, b'\xa6')
    self.assertEqual(str(text), 'more hay\u00e6')
    QTextDecoder(self.codec('ISO-8859-1')).toUnicode(text, b'\xe6')
    self.assertEqual(str(text), '\u00e6')
    self.assertFalse(one.hasFailure())
    self.assertEqual(one.toUnicode(b'\xffa'), '\ufffda')
    self.assertTrue(one.hasFailure())

  def test_read_with_flags(self) -> None:
    """The mark before a text is left out, or kept."""
    codec = self.codec('UTF-8')
    self.assertEqual(QTextDecoder(codec).toUnicode(MARK + b'a'), 'a')
    one = QTextDecoder(codec, FLAG.ConvertInitialBom)
    self.assertEqual(one.toUnicode(MARK + b'a'), '\ufeffa')
    one = QTextDecoder(codec, FLAG.ConvertInvalidToNull)
    self.assertEqual(one.toUnicode(b'\xffa'), '\0a')

  def test_written_piece_by_piece(self) -> None:
    """With a mark before it, or none, and what there is no letter for."""
    utf8, latin = self.codec('UTF-8'), self.codec('ISO-8859-1')
    #  With no flags Qt writes the mark too.
    self.assertEqual(
        bytes(QTextEncoder(utf8).fromUnicode('a')), MARK + b'a')
    one = QTextEncoder(utf8, FLAG.Default)
    self.assertEqual(bytes(one.fromUnicode('a')), b'a')
    one = QTextEncoder(utf8, FLAG.WriteBom)
    self.assertEqual(bytes(one.fromUnicode('a')), MARK + b'a')
    self.assertEqual(bytes(one.fromUnicode(QChar('\u00e6'), 1)),
                     b'\xc3\xa6')
    one = QTextEncoder(latin)
    self.assertEqual(bytes(one.fromUnicode(QChar('\u00e6'), 1)), b'\xe6')
    self.assertFalse(one.hasFailure())
    self.assertEqual(bytes(one.fromUnicode('\u20ac')), b'?')
    self.assertTrue(one.hasFailure())

  def test_part_of_a_text(self) -> None:
    """A view of some letters, made shorter from its end."""
    text = QString('needle in the hay')
    one = QStringRef(text, 3, 6)
    self.assertEqual(one.toString(), 'dle in')
    self.assertEqual(one.chopped(3).toString(), 'dle')
    self.assertEqual(one.toString(), 'dle in')
    self.assertEqual((one.front(), one.back()), (QChar('d'), QChar('n')))
    self.assertEqual((one.at(1), one[2]), (QChar('l'), QChar('e')))
    one.chop(1)
    self.assertEqual(one.toString(), 'dle i')
    one.truncate(3)
    self.assertEqual((one.toString(), one.position()), ('dle', 3))
    other = QString('hay ')
    joined = one.appendTo(other)
    self.assertEqual(str(other), 'hay dle')
    self.assertEqual((joined.toString(), joined.position()), ('dle', 4))
    self.assertTrue(QChar('c') < one)
    self.assertFalse(QChar('e') < one)
    self.assertTrue(QChar('e') > one)
    self.assertFalse(QChar('c') > one)

  def test_taken_out(self) -> None:
    """Each place a pattern fits goes, and nothing else."""
    self.assertEqual(QRegExp('an').removeIn('banana'), 'ba')
    self.assertEqual(QRegExp('[ab]').removeIn('banana'), 'nn')
    self.assertEqual(QRegExp('x').removeIn('banana'), 'banana')
    self.assertIsInstance(QLinkedListData(), QLinkedListData)
