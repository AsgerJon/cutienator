"""
TestStubsByHandG07QtCore tests the functions of QString and
QUnhandledException written by hand on 2026-12-06 in place of their
stubs: 'QString.asprintf', the functions of QString taking or giving a
text of C++'s standard library, and 'QUnhandledException.exception'.
They run against the real target files. Where a check stands on a ritual
the target files here do not have yet (one written by hand on
2026-12-06), it is skipped, saying so: the four horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable


class TestStubsByHandG07QtCore(BaseTest):
  """The functions written by hand in place of the stubs of group 07."""

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  def _printf(self, format: Any, *args: Any) -> Any:
    """Gives what 'QString.asprintf' gives, or skips."""
    from cutienator.QtCore import QString
    return self._orSkip(lambda: QString.asprintf(format, *args))

  #  QString.asprintf

  def test_asprintf_numbers(self) -> None:
    """Whole numbers of each length, with a width, flags and a '*'."""
    self.assertEqual(self._printf(b'%d', 42), '42')
    self.assertEqual(self._printf(b'[%5d|%-5d]', 42, -7), '[   42|-7   ]')
    self.assertEqual(self._printf(b'%05d', 42), '00042')
    self.assertEqual(self._printf(b'%+d', 3), '+3')
    self.assertEqual(self._printf(b'%x %X %o', 255, 255, 8), 'ff FF 10')
    self.assertEqual(self._printf(b'%#x', 255), '0xff')
    self.assertEqual(self._printf(b'%u', 2 ** 32 - 1), '4294967295')
    self.assertEqual(self._printf(b'%lld', -2 ** 63), str(-2 ** 63))
    self.assertEqual(self._printf(b'%llu', 2 ** 64 - 1), str(2 ** 64 - 1))
    self.assertEqual(self._printf(b'%zd', 2 ** 40), str(2 ** 40))
    self.assertEqual(self._printf(b'%hhd', 300), '300')
    self.assertEqual(self._printf(b'%*d', 5, 42), '   42')
    self.assertEqual(self._printf(b'%*d', -5, 42), '42')
    self.assertEqual(self._printf(b'%.*d', 4, 7), '0007')
    self.assertEqual(self._printf(b'%*.*d', 6, 4, 7), '  0007')
    #  Qt reads no value for these, and writes 0.
    self.assertEqual(self._printf(b'%Ld|%ju', ), '0|0')

  def test_asprintf_fractions(self) -> None:
    """Numbers with a fraction, an int for one, and 'L'."""
    self.assertEqual(self._printf(b'%.2f', 3.14159), '3.14')
    self.assertEqual(self._printf(b'%f', 2), '2.000000')
    self.assertEqual(self._printf(b'%08.3f', -1.5), '-001.500')
    self.assertEqual(self._printf(b'%e', 1234.5), '1.234500e+03')
    self.assertEqual(self._printf(b'%g', 0.0001), '0.0001')
    self.assertEqual(self._printf(b'%.1Lf', 2.3), '2.3')
    self.assertEqual(self._printf(b'%.*f', 1, 1.23), '1.2')

  def test_asprintf_text(self) -> None:
    """Text as C has it, in UTF-8 and UTF-16, letters and addresses."""
    self.assertEqual(self._printf(b'%s!', b'h\xc3\xa9'), 'h\xe9!')
    self.assertEqual(self._printf(b'%s', 'w\xf6rld'), 'w\xf6rld')
    self.assertEqual(self._printf(b'%.2s', b'abc'), 'ab')
    self.assertEqual(self._printf(b'[%s]', None), '[]')
    self.assertEqual(self._printf(b'%s', b'ab\0cd'), 'ab')
    self.assertEqual(self._printf(b'%5s|', b'ab'), '   ab|')
    self.assertEqual(
        self._printf(b'%ls', '\U0001f600 a'), '\U0001f600 a')
    self.assertEqual(self._printf(b'%.3ls', 'abcdef'), 'abc')
    self.assertEqual(self._printf(b'[%.0ls]', None), '[]')
    self.assertEqual(self._printf(b'%c%c', 'A', 66), 'AB')
    self.assertEqual(self._printf(b'%lc', '\u20ac'), '\u20ac')
    self.assertEqual(self._printf(b'%p', 255), '0xff')
    self.assertEqual(self._printf('%s \u20ac', b'x'), 'x \u20ac')

  def test_asprintf_as_text(self) -> None:
    """What Qt writes as text: '%%', a '%' at the end, an escape it does
    not know or the format ends in, and too many digits."""
    self.assertEqual(self._printf(b'100%%'), '100%')
    self.assertEqual(self._printf(b'100%'), '100%')
    self.assertEqual(self._printf(b'%q%d', 1), '%q1')
    self.assertEqual(self._printf(b'a%5'), 'a%5')
    self.assertEqual(self._printf(b'a%*', 3), 'a%*')
    self.assertEqual(self._printf(b'%5%d', 1), '%51')
    many = b'%' + b'9' * 25 + b'd'
    self.assertEqual(self._printf(many), many.decode())
    self.assertEqual(self._printf(b'abc\0%d'), 'abc')
    self.assertEqual(
        self._printf(b'\xc3\xa9%d\xe2\x82\xac', 1), '\xe91\u20ac')
    self.assertEqual(self._printf(b''), '')
    self.assertEqual(self._printf(None), '')

  def test_asprintf_written(self) -> None:
    """'%n' takes no value, and its numbers come after the text."""
    self.assertEqual(self._printf(b'ab%ncd', ), ('abcd', 2))
    self.assertEqual(
        self._printf(b'%s%n%d%n', b'xyz', 7), ('xyz7', 3, 4))
    self.assertEqual(self._printf(b'\xe2\x82\xac%n'), ('\u20ac', 1))
    self.assertEqual(self._printf(b'\xf0\x9f\x98\x80%n'), ('\U0001f600', 2))
    self.assertEqual(self._printf(b'a%5nb'), ('a     b', 1))
    self.assertEqual(self._printf(b'%s%hhn', b'x' * 300), ('x' * 300, 44))
    self.assertEqual(self._printf(b'%s%lln', b'x' * 300), ('x' * 300, 300))

  def test_asprintf_refused(self) -> None:
    """What Qt's 'asprintf' cannot read is refused before Qt is called."""
    from cutienator.QtCore import QString
    with self.assertRaises(TypeError):
      QString.asprintf(b'%d')
    with self.assertRaises(TypeError):
      QString.asprintf(b'%d', 1, 2)
    with self.assertRaises(TypeError):
      QString.asprintf(b'%d', 'x')
    with self.assertRaises(TypeError):
      QString.asprintf(b'%f', 'x')
    with self.assertRaises(TypeError):
      QString.asprintf(b'%s', 3)
    with self.assertRaises(TypeError):
      QString.asprintf(b'%ls', b'x')
    with self.assertRaises(TypeError):
      QString.asprintf(b'%*d', 1.5, 3)
    with self.assertRaises(TypeError):
      QString.asprintf(3)
    with self.assertRaises(OverflowError):
      QString.asprintf(b'%d', 2 ** 31)
    with self.assertRaises(OverflowError):
      QString.asprintf(b'%u', -1)
    with self.assertRaises(OverflowError):
      QString.asprintf(b'%llu', 2 ** 64)
    with self.assertRaises(OverflowError):
      QString.asprintf(b'%*d', 2 ** 31, 1)
    with self.assertRaises(OverflowError):
      QString.asprintf(b'%c', 256)
    with self.assertRaises(OverflowError):
      QString.asprintf(b'%p', -1)
    with self.assertRaises(ValueError):
      QString.asprintf(b'%c', 'ab')
    with self.assertRaises(ValueError):
      QString.asprintf(b'%c', '\u20ac')
    with self.assertRaises(ValueError):
      QString.asprintf(b'%ls', None)

  #  The texts of C++'s standard library

  def test_std_string(self) -> None:
    """A std::string is bytes, which Qt reads and writes as UTF-8."""
    from cutienator.QtCore import QString
    text = self._orSkip(lambda: QString.fromStdString(b'h\xc3\xa9\0x'))
    self.assertEqual(text, 'h\xe9\0x')
    self.assertEqual(QString.fromStdString(b''), '')
    self.assertEqual(QString.fromStdString(b'a\xffb'), 'a\ufffdb')
    self.assertEqual(QString.fromStdString(bytearray(b'q')), 'q')
    self.assertEqual(QString.fromStdString(b'\xef\xbb\xbfab'), 'ab')
    data = self._orSkip(lambda: QString('h\xe9\0x').toStdString())
    self.assertIsInstance(data, bytes)
    self.assertEqual(data, b'h\xc3\xa9\x00x')
    self.assertEqual(QString('').toStdString(), b'')
    with self.assertRaises(TypeError):
      QString.fromStdString(3)

  def test_std_u16string(self) -> None:
    """A std::u16string is a str, half of a pair of surrogates too."""
    from cutienator.QtCore import QString
    for letters in ('', 'abc', 'a\0b', '\U0001f600\u20ac', '\ud800x'):
      made = self._orSkip(lambda: QString.fromStdU16String(letters))
      self.assertEqual(made, letters)
      back = self._orSkip(lambda: QString(letters).toStdU16String())
      self.assertEqual(back, letters)
    self.assertEqual(QString.fromStdU16String('\ufeffab'), 'ab')
    with self.assertRaises(TypeError):
      QString.fromStdU16String(3)

  def test_std_u32string(self) -> None:
    """A std::u32string is a str, a unit for each letter."""
    from cutienator.QtCore import QString
    for letters in ('', 'abc', 'a\0b', '\U0001f600\u20ac'):
      made = self._orSkip(lambda: QString.fromStdU32String(letters))
      self.assertEqual(made, letters)
      back = self._orSkip(lambda: QString(letters).toStdU32String())
      self.assertEqual(back, letters)
    back = self._orSkip(lambda: QString('\ud800x').toStdU32String())
    self.assertEqual(back, '\ufffdx')
    with self.assertRaises(TypeError):
      QString.fromStdU32String(3)

  def test_std_wstring(self) -> None:
    """A std::wstring is a str, in units of C++'s 'wchar_t'."""
    from cutienator.QtCore import QString
    for letters in ('', 'abc', 'a\0b', '\U0001f600\u20ac'):
      made = self._orSkip(lambda: QString.fromStdWString(letters))
      self.assertEqual(made, letters)
      back = self._orSkip(lambda: QString(letters).toStdWString())
      self.assertEqual(back, letters)
    with self.assertRaises(TypeError):
      QString.fromStdWString(3)

  #  QUnhandledException.exception

  def test_unhandled_exception_none(self) -> None:
    """A QUnhandledException carrying no exception gives None. Python
    has no way to make a std::exception_ptr: the test hands Qt's
    constructor one of zero bytes, which is the empty one C++ has on
    Linux, macOS and Windows."""
    import ctypes
    from cutienator.occult import Rituals
    from cutienator.QtCore import QUnhandledException
    empty = (ctypes.c_char * 16)()
    address = self._orSkip(lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN19QUnhandledExceptionC1ENSt15__exception_ptr13'
        'exception_ptrE',
        ctypes.addressof(empty)))
    carrier = QUnhandledException._cuteOwning(address)
    self.assertIsNone(self._orSkip(carrier.exception))
    self.assertIsNone(self._orSkip(QUnhandledException(carrier).exception))

  def test_unhandled_exception_std(self) -> None:
    """A QUnhandledException carrying an exception of a class built on
    std::exception gives a RuntimeError holding the words of its
    'what()'. The test has Qt's ExceptionStore make the
    std::exception_ptr, of a QException, which Qt builds on
    std::exception; its words are those the C++ library of the system
    gives for a std::exception."""
    from cutienator.occult import Rituals
    from cutienator.QtCore import QUnhandledException
    store = Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate14ExceptionStoreC1Ev')
    thrown = Rituals.callFrom('QtCore', 'ritual_ZN10QExceptionC1Ev')
    try:
      Rituals.callFrom(
          'QtCore',
          'ritual_ZN9QtPrivate14ExceptionStore12setExceptionERK10'
          'QException', store, thrown)
      held = Rituals.callFrom(
          'QtCore', 'ritual_ZNK9QtPrivate14ExceptionStore9exceptionEv',
          store)
      try:
        address = Rituals.callFrom(
            'QtCore',
            'ritual_ZN19QUnhandledExceptionC1ENSt15__exception_ptr13'
            'exception_ptrE', held)
      finally:
        Rituals.callFrom(
            'QtCore',
            'ritual_drop_QtPrivate_ExceptionStore__std_exception_ptr',
            held)
    finally:
      Rituals.callFrom('QtCore', 'ritual_ZN10QExceptionD1Ev', thrown)
      Rituals.callFrom(
          'QtCore', 'ritual_ZN9QtPrivate14ExceptionStoreD1Ev', store)
    carrier = QUnhandledException._cuteOwning(address)
    found = self._orSkip(carrier.exception)
    self.assertIsInstance(found, RuntimeError)
    self.assertTrue(str(found))
    again = self._orSkip(QUnhandledException(carrier).exception)
    self.assertIsInstance(again, RuntimeError)
    self.assertEqual(str(again), str(found))
