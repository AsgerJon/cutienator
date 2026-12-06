"""
TestFunctionTemplatesRestTextViews tests the templates of Qt's views of
text, written by hand on 2026-12-06 in QAnyStringView, QStringView,
QLatin1String and QLatin1StringMatcher: 'arg' with any number of
arguments, 'fromArray' with the length of what is given, 'tokenize' with
a list for Qt's range, 'visit' with a callable, and Qt's inner steps
'fromCharInternal', 'lengthHelperPointer',
'isAsciiOnlyCharsAtCompileTime' and 'indexIn_helper'. They run against
the real target files. Where a check stands on a ritual the target files
here do not have yet (the one written by hand on 2026-12-06 for 'arg'),
it is skipped, saying so: the four horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import array
import ctypes
import gc
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List


class TestFunctionTemplatesRestTextViews(BaseTest):
  """The templates of Qt's views of text."""

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  @staticmethod
  def _churn() -> List[Any]:
    """Makes and holds many other views, and has Python collect what it
    let go of: memory a view no longer held would be written over."""
    from cutienator.QtCore import QAnyStringView
    others = [QAnyStringView.fromArray('x' * 48) for _ in range(64)]
    others.extend(QAnyStringView.fromArray(b'y' * 48) for _ in range(64))
    gc.collect()
    return others

  def test_any_view_of_an_array(self) -> None:
    """The letters of a str make a view of UTF-16, bytes one of UTF-8,
    and the size is the length of what is given."""
    from cutienator.QtCore import QAnyStringView
    text = 'hællo \U0001F600'
    wide = QAnyStringView.fromArray(text)
    self.assertIsInstance(wide, QAnyStringView)
    self.assertTrue(wide.isUtf16())
    #  The last letter takes two letters of two bytes.
    self.assertEqual(wide.size(), 8)
    self.assertEqual(wide.toString(), text)
    narrow = QAnyStringView.fromArray('hællo'.encode())
    self.assertTrue(narrow.isUtf8())
    self.assertEqual(narrow.size(), 6)
    self.assertEqual(narrow.toString(), 'hællo')
    #  No letter ends the count, and nothing is counted in.
    inner = QAnyStringView.fromArray('a\x00b')
    self.assertEqual(inner.size(), 3)
    self.assertEqual(inner.toString(), 'a\x00b')
    for empty in ('', b'', bytearray(), [], ()):
      view = QAnyStringView.fromArray(empty)
      self.assertEqual(view.size(), 0)
      self.assertEqual(view.toString(), '')
    self.assertTrue(QAnyStringView.fromArray('').isUtf16())
    self.assertTrue(QAnyStringView.fromArray(b'').isUtf8())

  def test_a_view_keeps_its_letters(self) -> None:
    """A view made of a value nothing else holds reads it still, after
    much else was made and let go."""
    from cutienator.QtCore import QAnyStringView, QChar, QStringView
    views = [
        QAnyStringView.fromArray('wide ' + 'w' * 40),
        QAnyStringView.fromArray(b'narrow ' + b'n' * 40),
        QAnyStringView.fromArray(bytearray(b'row ' + b'r' * 40)),
        QAnyStringView.fromArray([QChar(0x41 + i, 0) for i in range(26)]),
        QStringView.fromArray('view ' + 'v' * 40),
        QAnyStringView.fromCharInternal(QChar(0x51, 0)),
    ]
    held = self._churn()
    expected = [
        'wide ' + 'w' * 40, 'narrow ' + 'n' * 40, 'row ' + 'r' * 40,
        'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'view ' + 'v' * 40, 'Q',
    ]
    self.assertEqual([view.toString() for view in views], expected)
    self.assertEqual(len(held), 128)

  def test_rows_read_where_they_are(self) -> None:
    """A row of letters with the buffer protocol is the array itself: a
    change of it shows in the view, and Python lets no one change its
    size meanwhile."""
    from cutienator.QtCore import QAnyStringView, QStringView
    octets = bytearray(b'abc')
    view = QAnyStringView.fromArray(octets)
    self.assertTrue(view.isUtf8())
    octets[0] = ord('X')
    self.assertEqual(view.toString(), 'Xbc')
    with self.assertRaises(BufferError):
      octets.extend(b'more')
    del view
    gc.collect()
    octets.extend(b'more')
    self.assertEqual(bytes(octets), b'Xbcmore')
    shorts = array.array('H', [72, 105])
    wide = QAnyStringView.fromArray(shorts)
    self.assertTrue(wide.isUtf16())
    self.assertEqual(wide.size(), 2)
    shorts[0] = 74
    self.assertEqual(wide.toString(), 'Ji')
    self.assertEqual(QStringView.fromArray(shorts).toString(), 'Ji')
    made = (ctypes.c_ushort * 3)(79, 75, 33)
    self.assertEqual(QAnyStringView.fromArray(made).toString(), 'OK!')
    self.assertEqual(QStringView.fromArray(made).size(), 3)
    chars = (ctypes.c_char * 2)(b'o', b'k')
    narrow = QAnyStringView.fromArray(chars)
    self.assertTrue(narrow.isUtf8())
    self.assertEqual(narrow.toString(), 'ok')
    self.assertEqual(
        QAnyStringView.fromArray(array.array('B', [111, 107])).toString(),
        'ok')
    #  Memory that cannot be written: bytes where they are, a copy else.
    self.assertEqual(
        QAnyStringView.fromArray(memoryview(b'abcd')).toString(), 'abcd')
    cast = memoryview(b'a\x00b\x00').cast('H')
    self.assertEqual(len(QAnyStringView.fromArray(cast).toString()), 2)

  def test_arrays_refused(self) -> None:
    """What holds no letters Qt's templates take never reaches C++."""
    from cutienator.QtCore import QAnyStringView, QChar, QStringView
    refused = (
        5, None, 1.5, [1, 2], [QChar(0x41, 0), 'b'], object(),
        array.array('I', [1]), array.array('h', [1]),
        array.array('d', [1.0]), (ctypes.c_ushort * 2 * 2)(),
    )
    for value in refused:
      with self.assertRaises(TypeError):
        QAnyStringView.fromArray(value)
      with self.assertRaises(TypeError):
        QStringView.fromArray(value)
    #  Letters of two bytes at an odd address.
    odd = memoryview(bytearray(b'xabcd'))[1:].cast('H')
    with self.assertRaises(ValueError):
      QAnyStringView.fromArray(odd)
    with self.assertRaises(ValueError):
      QStringView.fromArray(odd)
    #  Memory that is not one piece.
    with self.assertRaises(ValueError):
      QAnyStringView.fromArray(memoryview(b'abcdef')[::2])
    with self.assertRaises(TypeError):
      QAnyStringView.fromArray()
    with self.assertRaises(TypeError):
      QAnyStringView.fromArray('a', 'b')

  def test_string_view_of_an_array(self) -> None:
    """Qt's QStringView takes letters of two bytes, and refuses those of
    one byte, as Qt's template does."""
    from cutienator.QtCore import QChar, QStringView
    text = 'hællo \U0001F600'
    view = QStringView.fromArray(text)
    self.assertIsInstance(view, QStringView)
    self.assertEqual(view.size(), 8)
    self.assertEqual(view.toString(), text)
    self.assertFalse(view.isNull())
    self.assertEqual(QStringView.fromArray('a\x00b').size(), 3)
    self.assertEqual(QStringView.fromArray('').size(), 0)
    letters = [QChar(0x48, 0), QChar(0xa9, 0x03)]
    self.assertEqual(QStringView.fromArray(letters).toString(), 'HΩ')
    self.assertEqual(
        QStringView.fromArray(tuple(letters)).toString(), 'HΩ')
    for narrow in (b'abc', bytearray(b'abc'), array.array('B', [97]),
                   (ctypes.c_char * 2)(b'a', b'b')):
      with self.assertRaises(TypeError):
        QStringView.fromArray(narrow)

  def test_one_letter(self) -> None:
    """A letter of two bytes makes a view of UTF-16, one of one byte a
    view of Latin-1; the type is that of the letter."""
    from cutienator.cute import qint16, quint8, quint16, quint32
    from cutienator.QtCore import QAnyStringView, QChar, QLatin1Char
    letter = QChar(0xa9, 0x03)
    wide = QAnyStringView.fromCharInternal(letter)
    self.assertTrue(wide.isUtf16())
    self.assertEqual(wide.size(), 1)
    self.assertEqual(wide.toString(), 'Ω')
    #  The view reads the QChar itself.
    self.assertEqual(wide.data(), letter.uglySide.getAddress())
    sized = QAnyStringView.fromCharInternal(quint16(0x3a9))
    self.assertTrue(sized.isUtf16())
    self.assertEqual(sized.toString(), 'Ω')
    narrow = QAnyStringView.fromCharInternal(quint8(0xe6))
    self.assertTrue(narrow.isLatin1())
    self.assertEqual(narrow.size(), 1)
    self.assertEqual(narrow.charSize(), 1)
    self.assertEqual(narrow.toString(), 'æ')
    latin = QAnyStringView.fromCharInternal(QLatin1Char('æ'))
    self.assertTrue(latin.isLatin1())
    self.assertEqual(latin.toString(), 'æ')
    for refused in ('a', b'a', 65, True, None, qint16(65), quint32(65)):
      with self.assertRaises(TypeError):
        QAnyStringView.fromCharInternal(refused)

  def test_length_to_the_first_zero(self) -> None:
    """Letters are counted to the first of the number 0, each of the
    size the type of the text says."""
    from cutienator.QtCore import QAnyStringView
    count = QAnyStringView.lengthHelperPointer
    self.assertEqual(count('abc'), 3)
    self.assertEqual(count('ab\x00cd'), 2)
    self.assertEqual(count(''), 0)
    #  A letter outside the plane is two letters of two bytes.
    self.assertEqual(count('a\U0001F600'), 3)
    self.assertEqual(count(b'abcd'), 4)
    self.assertEqual(count(b'ab\x00cd'), 2)
    self.assertEqual(count(b''), 0)
    self.assertEqual(count(bytearray(b'abcde')), 5)
    #  UTF-8 is counted in bytes.
    self.assertEqual(count('hæ'.encode()), 3)
    self.assertEqual(count('x' * 5000), 5000)
    for refused in (5, None, 1.5, ['a'], object()):
      with self.assertRaises(TypeError):
        count(refused)

  def test_ascii_only_at_compile_time(self) -> None:
    """Qt answers only while C++ compiles: a call made while a program
    runs gets False, whatever the letters."""
    from cutienator.QtCore import QAnyStringView
    ask = QAnyStringView.isAsciiOnlyCharsAtCompileTime
    self.assertIs(ask(b'abc', 3), False)
    self.assertIs(ask(bytearray(b'abc'), 3), False)
    self.assertIs(ask('abc', 3), False)
    self.assertIs(ask(b'\xe6', 1), False)
    self.assertIs(ask(b'', 0), False)
    for refused in (5, None, ['a'], object()):
      with self.assertRaises(TypeError):
        ask(refused, 1)
    with self.assertRaises(OverflowError):
      ask('abc', 2 ** 63)
    with self.assertRaises(OverflowError):
      ask('abc', -2 ** 63 - 1)
    with self.assertRaises(TypeError):
      ask('abc')
    with self.assertRaises(TypeError):
      ask('abc', 1.5)
    #  'encodeType' gives no 'Tag.Latin1' for the same reason.
    tags = QAnyStringView.Tag
    encoded = QAnyStringView.encodeType(b'abc', 3)
    self.assertEqual(encoded & tags.Unused.value, tags.Utf8.value)

  def test_visit_by_the_tag(self) -> None:
    """The function is called once, with the view its tag says."""
    from cutienator.cute import quint8
    from cutienator.QtCore import QAnyStringView, QByteArray, QLatin1String
    seen = []

    def visitor(that: Any) -> str:
      """Notes what it was handed, and gives the name of its class."""
      seen.append(that)
      return type(that).__name__

    wide = QAnyStringView.fromArray('hællo')
    self.assertEqual(wide.visit(visitor), 'str')
    self.assertEqual(seen.pop(), 'hællo')
    narrow = QAnyStringView.fromArray('hællo'.encode())
    self.assertEqual(narrow.visit(visitor), 'bytes')
    self.assertEqual(seen.pop(), 'hællo'.encode())
    octets = QByteArray(b'l\xe6tin')
    source = QLatin1String(octets)
    latin = QAnyStringView(source)
    self.assertTrue(latin.isLatin1())
    self.assertEqual(latin.visit(visitor), 'QLatin1String')
    handed = seen.pop()
    self.assertIsInstance(handed, QLatin1String)
    self.assertEqual(handed.size(), 5)
    self.assertEqual(handed.toString(), 'lætin')
    self.assertEqual(seen, [])
    #  A view of nothing is one of UTF-8, as Qt has it.
    self.assertEqual(QAnyStringView().visit(visitor), 'bytes')
    self.assertEqual(seen.pop(), b'')
    #  What the function gives is given, whatever it is.
    self.assertEqual(wide.visit(len), 5)
    self.assertIsNone(wide.visit(lambda that: None))
    #  A QLatin1String handed out keeps the view, and so its letter.
    kept = QAnyStringView.fromCharInternal(quint8(0xe6)).visit(
        lambda that: that)
    held = self._churn()
    self.assertEqual(kept.toString(), 'æ')
    self.assertEqual(len(held), 128)

  def test_visit_raises_and_refuses(self) -> None:
    """What the function raises is raised by 'visit'; what cannot be
    called is refused."""
    from cutienator.QtCore import QAnyStringView
    from worktoy.waitaminute import TypeException
    view = QAnyStringView.fromArray('abc')

    def raising(that: Any) -> None:
      """Raises, naming what it was handed."""
      raise KeyError(that)

    with self.assertRaises(KeyError) as caught:
      view.visit(raising)
    self.assertEqual(caught.exception.args, ('abc',))
    for refused in (5, None, 'text'):
      with self.assertRaises(TypeException):
        view.visit(refused)
    with self.assertRaises(TypeError):
      view.visit()

  def test_arg_of_each_view(self) -> None:
    """The three views fill their markers by one function of Qt: the
    lowest number takes the first argument, wherever it stands."""
    from cutienator.QtCore import (QAnyStringView, QByteArray,
                                   QLatin1String, QStringView)
    wide = QAnyStringView.fromArray('%1 and %2, %1 again; %3 stays')
    filled = self._orSkip(lambda: wide.arg('a', 'b'))
    self.assertEqual(filled, 'a and b, a again; %3 stays')
    self.assertEqual(wide.arg(), '%1 and %2, %1 again; %3 stays')
    self.assertEqual(wide.arg('x'), 'x and %2, x again; %3 stays')
    self.assertEqual(wide.arg('1', '2', '3'), '1 and 2, 1 again; 3 stays')
    narrow = QAnyStringView.fromArray('hæ %2 %1'.encode())
    self.assertEqual(narrow.arg('one', 'two'), 'hæ two one')
    view = QStringView.fromArray('%3 %1 %2 %1 %% %x %99')
    self.assertEqual(view.arg('A', 'B', 'C', 'D'), 'C A B A %% %x D')
    octets = QByteArray(b'l\xe6tin %1-%2')
    latin = QLatin1String(octets)
    self.assertEqual(latin.arg('a', 'b'), 'lætin a-b')
    self.assertEqual(QAnyStringView(latin).arg('a', 'b'), 'lætin a-b')
    self.assertEqual(QLatin1String('%1/%2').arg('x', 'y'), 'x/y')
    #  The views are read, not changed.
    self.assertEqual(view.toString(), '%3 %1 %2 %1 %% %x %99')
    self.assertEqual(wide.toString(), '%1 and %2, %1 again; %3 stays')
    #  Many arguments, more than Qt's template keeps room for at first.
    marks = ' '.join('%%%d' % number for number in range(1, 41))
    texts = [str(number) for number in range(40)]
    self.assertEqual(
        QStringView.fromArray(marks).arg(*texts), ' '.join(texts))
    #  A view of nothing has no marker.
    self.assertEqual(QStringView().arg(), '')
    self.assertEqual(QAnyStringView().arg(), '')
    long = QStringView.fromArray('%1%1').arg('y' * 50000)
    self.assertEqual(long, 'y' * 100000)

  def test_arg_takes_each_form(self) -> None:
    """Each argument by the rule of its own type: what C++ makes a
    QAnyStringView of unasked."""
    from cutienator.cute import qint16, quint8, quint16
    from cutienator.QtCore import (QAnyStringView, QByteArray,
                                   QByteArrayView, QChar, QLatin1Char,
                                   QLatin1String, QString, QStringView)
    view = QStringView.fromArray('[%1]')
    self._orSkip(lambda: view.arg('probe'))
    octets = QByteArray(b'l\xe6t')
    latin = QLatin1String(octets)
    forms = (
        ('sæ\U0001F600', '[sæ\U0001F600]'),
        ('', '[]'),
        ('hæ'.encode(), '[hæ]'),
        (bytearray(b'row'), '[row]'),
        (b'a\x00b', '[a\x00b]'),
        #  Bytes are read as UTF-8, and these are none.
        (b'\xe6', '[�]'),
        (QByteArray(b'qba'), '[qba]'),
        (latin, '[læt]'),
        (QStringView.fromArray('qsv'), '[qsv]'),
        (QAnyStringView.fromArray('wide'), '[wide]'),
        (QAnyStringView.fromArray(b'narrow'), '[narrow]'),
        (QAnyStringView(latin), '[læt]'),
        (QString('qstr'), '[qstr]'),
        (QByteArrayView(), '[]'),
        (QChar(0xa9, 0x03), '[Ω]'),
        (QLatin1Char('æ'), '[æ]'),
        (QChar.SpecialCharacter.Nbsp, '[ ]'),
        (quint16(0x3a9), '[Ω]'),
        (qint16(65), '[A]'),
        (qint16(-1), '[￿]'),
        (quint8(0xe6), '[æ]'),
        #  C++'s 'nullptr', the view of nothing.
        (None, '[]'),
    )
    for given, expected in forms:
      self.assertEqual(view.arg(given), expected)
    #  One object given twice is read twice.
    twice = QAnyStringView.fromArray('same')
    self.assertEqual(
        QStringView.fromArray('%1-%2').arg(twice, twice), 'same-same')
    mixed = QLatin1String('%1 %2 %3').arg('a', b'b', QChar(0x63, 0))
    self.assertEqual(mixed, 'a b c')

  def test_arg_refuses_numbers(self) -> None:
    """C++ makes no QAnyStringView of a number, nor of anything that is
    no text and no letter: refused before C++."""
    from cutienator.cute import qint64, quint32
    from cutienator.QtCore import (QAnyStringView, QLatin1String,
                                   QStringView, Qt)
    views = (
        QAnyStringView.fromArray('%1 %2'),
        QStringView.fromArray('%1 %2'),
        QLatin1String('%1 %2'),
    )
    refused = (
        5, 1.5, True, [1], ('a',), object(), quint32(5), qint64(5),
        Qt.CaseSensitivity.CaseSensitive,
    )
    for view in views:
      for value in refused:
        with self.assertRaises(TypeError):
          view.arg(value)
        with self.assertRaises(TypeError):
          view.arg('text', value)
      self.assertEqual(view.toString(), '%1 %2')

  def test_tokens_of_a_string_view(self) -> None:
    """The parts as a list, the separator by its type, the two flags in
    either order."""
    from cutienator.QtCore import (QChar, QLatin1Char, QLatin1String,
                                   QString, QStringView, Qt)
    skip = Qt.SplitBehavior.SkipEmptyParts
    keep = Qt.SplitBehavior.KeepEmptyParts
    loose = Qt.CaseSensitivity.CaseInsensitive
    strict = Qt.CaseSensitivity.CaseSensitive
    view = QStringView.fromArray('a,b,,c')
    parts = view.tokenize(',')
    self.assertIsInstance(parts, list)
    self.assertEqual(parts, ['a', 'b', '', 'c'])
    self.assertEqual(view.tokenize(',', keep), ['a', 'b', '', 'c'])
    self.assertEqual(view.tokenize(',', skip), ['a', 'b', 'c'])
    comma = QChar(0x2c, 0)
    self.assertEqual(view.tokenize(comma), ['a', 'b', '', 'c'])
    self.assertEqual(view.tokenize(comma, skip), ['a', 'b', 'c'])
    self.assertEqual(view.tokenize(QLatin1Char(','), skip), ['a', 'b', 'c'])
    self.assertEqual(
        view.tokenize(QLatin1String(','), skip), ['a', 'b', 'c'])
    self.assertEqual(view.tokenize(QString(',')), ['a', 'b', '', 'c'])
    self.assertEqual(
        view.tokenize(QStringView.fromArray(',,')), ['a,b', 'c'])
    self.assertEqual(
        QStringView.fromArray('a--b--c--').tokenize('--'),
        ['a', 'b', 'c', ''])
    cased = QStringView.fromArray('oneXtwoxthree')
    self.assertEqual(cased.tokenize('x'), ['oneXtwo', 'three'])
    self.assertEqual(cased.tokenize('x', strict), ['oneXtwo', 'three'])
    for flags in ((loose,), (loose, skip), (skip, loose), (keep, loose),
                  (loose, keep)):
      self.assertEqual(cased.tokenize('X', *flags), ['one', 'two', 'three'])
      self.assertEqual(
          cased.tokenize(QChar(0x58, 0), *flags), ['one', 'two', 'three'])
      self.assertEqual(
          cased.tokenize(QLatin1String('X'), *flags),
          ['one', 'two', 'three'])
    #  An empty separator stands between any two letters.
    letters = QStringView.fromArray('abc')
    self.assertEqual(letters.tokenize(''), ['', 'a', 'b', 'c', ''])
    self.assertEqual(letters.tokenize('', skip), ['a', 'b', 'c'])
    #  The size of a separator is in letters of two bytes.
    face = '\U0001F600'
    faces = QStringView.fromArray('a%sb%sc' % (face, face))
    self.assertEqual(faces.tokenize(face), ['a', 'b', 'c'])
    #  A text without letters, and a view of nothing.
    for empty in (QStringView.fromArray(''), QStringView()):
      self.assertEqual(empty.tokenize(','), [''])
      self.assertEqual(empty.tokenize(',', skip), [])

  def test_tokens_as_split_gives_them(self) -> None:
    """The parts are those Qt's own 'split' gives, for every text,
    separator and pair of flags tried."""
    from cutienator.QtCore import QChar, QStringView, Qt
    behaviors = (
        Qt.SplitBehavior.KeepEmptyParts, Qt.SplitBehavior.SkipEmptyParts)
    cases = (
        Qt.CaseSensitivity.CaseSensitive, Qt.CaseSensitivity.CaseInsensitive)
    texts = ('a,b,,c', ',a,,B,', '', ',', ',,', 'abc', 'A,b,a,B', 'aXbxc')
    needles = (',', 'a', 'b,', '', ',,', 'x', QChar(0x2c, 0),
               QChar(0x61, 0))
    for text in texts:
      view = QStringView.fromArray(text)
      for needle in needles:
        for sb in behaviors:
          for cs in cases:
            expected = [
                part.toString() for part in view.split(needle, sb, cs)]
            self.assertEqual(view.tokenize(needle, sb, cs), expected)
            self.assertEqual(view.tokenize(needle, cs, sb), expected)

  def test_tokens_of_latin1(self) -> None:
    """The parts of a QLatin1String are QLatin1String objects, which
    keep the text they read."""
    from cutienator.QtCore import (QChar, QLatin1Char, QLatin1String,
                                   QString, QStringView, Qt)
    skip = Qt.SplitBehavior.SkipEmptyParts
    loose = Qt.CaseSensitivity.CaseInsensitive

    def texts(parts: List[Any]) -> List[str]:
      """Gives the text of each part."""
      return [part.toString() for part in parts]

    view = QLatin1String('a,b,,c')
    parts = view.tokenize(',')
    self.assertIsInstance(parts, list)
    for part in parts:
      self.assertIsInstance(part, QLatin1String)
    self.assertEqual(texts(parts), ['a', 'b', '', 'c'])
    self.assertEqual(texts(view.tokenize(',', skip)), ['a', 'b', 'c'])
    comma = QChar(0x2c, 0)
    self.assertEqual(texts(view.tokenize(comma)), ['a', 'b', '', 'c'])
    self.assertEqual(
        texts(view.tokenize(comma, skip, loose)), ['a', 'b', 'c'])
    self.assertEqual(
        texts(view.tokenize(QLatin1Char(','), skip)), ['a', 'b', 'c'])
    self.assertEqual(
        texts(view.tokenize(QLatin1String(','), skip)), ['a', 'b', 'c'])
    self.assertEqual(
        texts(view.tokenize(QString(','))), ['a', 'b', '', 'c'])
    self.assertEqual(
        texts(view.tokenize(QStringView.fromArray(',,'))), ['a,b', 'c'])
    cased = QLatin1String('oneXtwoxthree')
    self.assertEqual(texts(cased.tokenize('x')), ['oneXtwo', 'three'])
    for flags in ((loose,), (loose, skip), (skip, loose)):
      self.assertEqual(
          texts(cased.tokenize('X', *flags)), ['one', 'two', 'three'])
      self.assertEqual(
          texts(cased.tokenize(QLatin1String('x'), *flags)),
          ['one', 'two', 'three'])
    letters = QLatin1String('abc')
    self.assertEqual(texts(letters.tokenize('')), ['', 'a', 'b', 'c', ''])
    self.assertEqual(
        texts(letters.tokenize(QLatin1String(''), skip)), ['a', 'b', 'c'])
    for empty in (QLatin1String(''), QLatin1String()):
      self.assertEqual(texts(empty.tokenize(',')), [''])
      self.assertEqual(texts(empty.tokenize(',', skip)), [])
    #  The parts outlive the name of the text they are parts of.
    kept = QLatin1String('alpha;beta;gamma').tokenize(';')
    held = self._churn()
    self.assertEqual(texts(kept), ['alpha', 'beta', 'gamma'])
    self.assertEqual(len(held), 128)

  def test_tokens_refused(self) -> None:
    """A separator Qt's template has no view for, and flags it does not
    take, never reach C++."""
    from cutienator.cute import quint16
    from cutienator.QtCore import (QByteArray, QLatin1String, QStringView,
                                   Qt)
    skip = Qt.SplitBehavior.SkipEmptyParts
    loose = Qt.CaseSensitivity.CaseInsensitive
    views = (QStringView.fromArray('a,b'), QLatin1String('a,b'))
    refused = (b',', bytearray(b','), QByteArray(b','), 5, None, 1.5,
               quint16(44), [','], object())
    for view in views:
      for needle in refused:
        with self.assertRaises(TypeError):
          view.tokenize(needle)
        with self.assertRaises(TypeError):
          view.tokenize(needle, skip, loose)
      with self.assertRaises(TypeError):
        view.tokenize()
      with self.assertRaises(TypeError):
        view.tokenize(',', skip, skip)
      with self.assertRaises(TypeError):
        view.tokenize(',', loose, loose)
      with self.assertRaises(TypeError):
        view.tokenize(',', skip, loose, skip)

  def test_matcher_inner_step(self) -> None:
    """Qt's 'indexIn' is its inner step and nothing more: the same
    answers, for the two views Qt's template takes and no other text."""
    from cutienator.QtCore import (QByteArray, QLatin1String,
                                   QLatin1StringMatcher, QStringView, Qt)
    pattern = QLatin1String('lo')
    matcher = QLatin1StringMatcher(pattern)
    text = 'hello, hello'
    latin = QLatin1String(text)
    view = QStringView.fromArray(text)
    for start, found in ((0, 3), (3, 3), (4, 10), (-3, 10), (11, -1),
                         (12, -1), (99, -1)):
      self.assertEqual(matcher.indexIn_helper(latin, start), found)
      self.assertEqual(matcher.indexIn(latin, start), found)
      self.assertEqual(matcher.indexIn_helper(text, start), found)
      self.assertEqual(matcher.indexIn(text, start), found)
      self.assertEqual(matcher.indexIn_helper(view, start), found)
    self.assertEqual(matcher.indexIn_helper('abc', 0), -1)
    upper = QLatin1String('LO')
    loose = QLatin1StringMatcher(upper, Qt.CaseSensitivity.CaseInsensitive)
    self.assertEqual(loose.indexIn_helper(text, 0), 3)
    self.assertEqual(loose.indexIn_helper(latin, 5), 10)
    self.assertEqual(loose.indexIn_helper(view, 5), 10)
    for refused in (b'hello', bytearray(b'hello'), QByteArray(b'hello'),
                    5, None, ['hello'], object()):
      with self.assertRaises(TypeError):
        matcher.indexIn_helper(refused, 0)
    #  Qt's template has no number for 'from' where it is left out.
    with self.assertRaises(TypeError):
      matcher.indexIn_helper(text)
    with self.assertRaises(TypeError):
      matcher.indexIn_helper(text, 1.5)
    #  A place below 0 counts from the end, down to the first letter: Qt
    #  checks nothing, and would search the memory before the text.
    for haystack in (text, latin, view):
      self.assertEqual(matcher.indexIn_helper(haystack, -12), 3)
      for before in (-13, -200, -2 ** 70):
        with self.assertRaises(ValueError):
          matcher.indexIn_helper(haystack, before)
      for wide in (2 ** 63, 2 ** 70):
        with self.assertRaises(OverflowError):
          matcher.indexIn_helper(haystack, wide)
      self.assertEqual(matcher.indexIn_helper(haystack, 2 ** 63 - 1), -1)
    #  The size is in letters of two bytes.
    self.assertEqual(matcher.indexIn_helper('\U0001F600lo', -4), 2)
    with self.assertRaises(ValueError):
      matcher.indexIn_helper('\U0001F600lo', -5)
