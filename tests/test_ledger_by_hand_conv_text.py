"""
TestLedgerByHandConvText tests the conversion operators to text and to
views of QtCore and QtCore5Compat written by hand on 2026-12-07, group
"conv-text" of the ledger: 'bytes(x)' of QByteArray and QByteArrayView,
'str(x)' of QString and QStringView, 'int(x)' of QLatin1Char, and the views
QStringView and QAnyStringView make of a QtPrivate::QXmlString or a
QStringRef, and QByteArrayView of a QUuid::Id128Bytes. They run against the
real target files. Where a check stands on a ritual written by hand on
2026-12-07, which the target files here do not have yet, it is skipped,
saying so: the four horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import operator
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


class TestLedgerByHandConvText(BaseTest):
  """The conversion operators of group conv-text, written by hand."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application of the run."""
    cls.app = _app()

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  def _stringRef(self, text: str, *more: int) -> Any:
    """Gives a QString of 'text' and a QStringRef of it, the position and
    size in 'more', or skips where QtCore5Compat cannot be loaded here."""
    from cutienator.QtCore import QString
    try:
      from cutienator.QtCore5Compat import QStringRef
      string = QString(text)
      ref = QStringRef(string, *more)
      ref.size()
    except OSError as missing:
      self.skipTest('the target file of QtCore5Compat does not load here: '
                    '%s' % str(missing)[:120])
    return string, ref

  #  QLatin1Char: operator char16_t

  def test_latin1_char_int(self) -> None:
    """int() gives the number of the letter, as Qt's 'unicode'."""
    from cutienator.QtCore import QLatin1Char
    letter = QLatin1Char('a')
    self.assertEqual(int(letter), 97)
    self.assertEqual(int(letter), letter.unicode())
    self.assertEqual(int(QLatin1Char('\xe9')), 0xe9)
    self.assertEqual(int(QLatin1Char('\x00')), 0)
    self.assertEqual(int(QLatin1Char('\xff')), 255)

  def test_latin1_char_index(self) -> None:
    """The letter is taken where Python takes a whole number alone."""
    from cutienator.QtCore import QLatin1Char
    self.assertEqual(operator.index(QLatin1Char('A')), 65)
    self.assertEqual(hex(QLatin1Char('a')), '0x61')
    self.assertEqual(len(range(QLatin1Char('\x03'))), 3)
    self.assertEqual([10, 20, 30][QLatin1Char('\x01')], 20)

  #  QByteArray: operator const char *, operator std::string_view

  def test_byte_array_bytes(self) -> None:
    """bytes() gives every byte, zero bytes too."""
    from cutienator.QtCore import QByteArray
    self.assertEqual(bytes(QByteArray(b'ab\x00cd')), b'ab\x00cd')
    self.assertEqual(bytes(QByteArray(b'\x00')), b'\x00')
    self.assertEqual(bytes(QByteArray()), b'')
    self.assertEqual(bytes(QByteArray(b'')), b'')
    every = bytes(range(256)) * 64
    self.assertEqual(bytes(QByteArray(every)), every)

  def test_byte_array_bytes_shares(self) -> None:
    """bytes() reads the bytes as they are: an array sharing its bytes
    with another goes on sharing them, as through Qt's operator."""
    from cutienator.QtCore import QByteArray
    first = QByteArray(b'shared bytes')
    second = QByteArray(first)
    self.assertTrue(first.isSharedWith(second))
    self.assertEqual(bytes(first), b'shared bytes')
    self.assertTrue(first.isSharedWith(second))

  #  QByteArrayView: operator std::string_view

  def test_byte_array_view_bytes(self) -> None:
    """bytes() gives a copy of every byte the view reads."""
    from cutienator.QtCore import QByteArrayView
    view = QByteArrayView.fromArray(b'x\x00yz')
    self.assertEqual(self._orSkip(lambda: bytes(view)), b'x\x00yz')
    self.assertEqual(bytes(QByteArrayView()), b'')
    self.assertEqual(bytes(QByteArrayView.fromArray(b'')), b'')
    self.assertEqual(bytes(view.sliced(1, 2)), b'\x00y')

  def test_byte_array_view_bytes_sees_change(self) -> None:
    """The view reads a bytearray where it is: bytes() sees a change."""
    from cutienator.QtCore import QByteArrayView
    memory = bytearray(b'abc')
    view = QByteArrayView.fromArray(memory)
    self.assertEqual(self._orSkip(lambda: bytes(view)), b'abc')
    memory[1] = ord('X')
    self.assertEqual(bytes(view), b'aXc')

  #  QUuid::Id128Bytes: explicit operator QByteArrayView

  def test_id128_bytes_view(self) -> None:
    """QByteArrayView(id128) views the 16 bytes."""
    from cutienator.QtCore import QByteArrayView, QUuid
    uuid = QUuid('{67c8770b-44f1-410a-ab9a-f9b5446f13ee}')
    id128 = uuid.toBytes()
    view = QByteArrayView(id128)
    self.assertEqual(self._orSkip(view.size), 16)
    self.assertEqual(bytes(view), bytes(uuid.toRfc4122()))
    self.assertEqual(bytes(view)[:2], b'\x67\xc8')
    self.assertEqual(QUuid.fromRfc4122(view), uuid)

  def test_id128_bytes_view_keeps(self) -> None:
    """The view keeps the Id128Bytes it reads."""
    import gc
    from cutienator.QtCore import QByteArrayView, QUuid
    uuid = QUuid('{00112233-4455-6677-8899-aabbccddeeff}')
    view = QByteArrayView(uuid.toBytes())
    gc.collect()
    self.assertEqual(
        self._orSkip(lambda: bytes(view)),
        bytes.fromhex('00112233445566778899aabbccddeeff'))

  def test_id128_bytes_not_implicit(self) -> None:
    """Qt's operator is 'explicit': a function taking a QByteArrayView
    takes no Id128Bytes, and nothing reaches C++."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QUuid
    id128 = QUuid('{67c8770b-44f1-410a-ab9a-f9b5446f13ee}').toBytes()
    with self.assertRaises(DispatchException):
      QUuid.fromRfc4122(id128)

  #  QString: operator std::u16string_view

  def test_string_str(self) -> None:
    """str() gives the text, every letter."""
    from cutienator.QtCore import QString
    self.assertEqual(self._orSkip(lambda: str(QString('abc'))), 'abc')
    self.assertEqual(str(QString('h\xe9llo 世界')),
                     'h\xe9llo 世界')
    self.assertEqual(str(QString('\U0001f600!')), '\U0001f600!')
    self.assertEqual(str(QString('a\x00b')), 'a\x00b')
    self.assertEqual(str(QString()), '')
    self.assertEqual(str(QString('')), '')

  def test_string_str_in_text(self) -> None:
    """'%s' and f-strings give the text, through '__str__'; repr stays
    that of the cute object."""
    from cutienator.QtCore import QString
    text = QString('ab')
    self.assertEqual(self._orSkip(lambda: '<%s>' % text), '<ab>')
    self.assertEqual(f'{text}|{QString()}', 'ab|')
    self.assertNotEqual(repr(text), 'ab')

  #  QStringView: operator std::u16string_view

  def test_string_view_str(self) -> None:
    """str() gives the text the view reads."""
    from cutienator.QtCore import QStringView
    view = QStringView.fromArray('h\xe9llo')
    self.assertEqual(self._orSkip(lambda: str(view)), 'h\xe9llo')
    self.assertEqual(str(QStringView()), '')
    self.assertEqual(str(QStringView.fromArray('\U0001f600')), '\U0001f600')

  #  QtPrivate::QXmlString: operator QStringView

  def test_xml_string_view(self) -> None:
    """QStringView(x) views the letters of a QXmlString."""
    from cutienator.QtCore import QStringView, QtPrivate
    text = QtPrivate.QXmlString('xml text')
    view = QStringView(text)
    self.assertEqual(self._orSkip(view.size), 8)
    self.assertEqual(str(view), 'xml text')
    self.assertEqual(view.toString(), 'xml text')
    self.assertEqual(QStringView(QtPrivate.QXmlString()).size(), 0)

  def test_xml_string_view_keeps(self) -> None:
    """The view keeps the QXmlString it reads."""
    import gc
    from cutienator.QtCore import QStringView, QtPrivate
    view = QStringView(QtPrivate.QXmlString('kept'))
    gc.collect()
    self.assertEqual(self._orSkip(view.toString), 'kept')

  def test_xml_string_implicit(self) -> None:
    """Where a QStringView is taken, a QXmlString makes one, as in C++."""
    from cutienator.cute._cute_space import CuteSpace
    from cutienator.QtCore import QStringView, QtPrivate
    text = QtPrivate.QXmlString('implicit')
    made, isNew = CuteSpace._fitImplicit(QStringView, text)
    self.assertIsInstance(made, QStringView)
    self.assertTrue(isNew)
    self.assertEqual(self._orSkip(made.toString), 'implicit')

  def test_xml_string_where_str_is_taken(self) -> None:
    """Where Qt takes a QStringView a cute function takes a str and
    refuses a QXmlString; 'str(QStringView(x))' is the text to give."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QString, QStringView, QtPrivate
    text = QtPrivate.QXmlString('xml')
    with self.assertRaises(DispatchException):
      QString('xml text').startsWith(text)
    given = self._orSkip(lambda: str(QStringView(text)))
    self.assertTrue(QString('xml text').startsWith(given))

  #  QStringRef: operator QStringView, operator QAnyStringView

  def test_string_ref_string_view(self) -> None:
    """QStringView(ref) views the letters the QStringRef reads."""
    from cutienator.QtCore import QStringView
    string, ref = self._stringRef('abcdef', 1, 3)
    view = QStringView(ref)
    self.assertEqual(self._orSkip(view.toString), 'bcd')
    self.assertEqual(view.size(), 3)
    self.assertEqual(str(view), 'bcd')
    _, whole = self._stringRef('whole')
    self.assertEqual(QStringView(whole).toString(), 'whole')

  def test_string_ref_string_view_null(self) -> None:
    """A null QStringRef gives the null view, as Qt's operator."""
    from cutienator.QtCore import QStringView
    from cutienator.QtCore5Compat import QStringRef
    self._stringRef('')
    view = QStringView(QStringRef())
    self.assertTrue(self._orSkip(view.isNull))
    self.assertEqual(view.size(), 0)

  def test_string_ref_implicit(self) -> None:
    """Where a QStringView or a QAnyStringView is taken, a QStringRef makes
    one, as in C++."""
    from cutienator.cute._cute_space import CuteSpace
    from cutienator.QtCore import QAnyStringView, QStringView
    string, ref = self._stringRef('implicit', 2, 4)
    made, isNew = CuteSpace._fitImplicit(QStringView, ref)
    self.assertIsInstance(made, QStringView)
    self.assertTrue(isNew)
    self.assertEqual(self._orSkip(made.toString), 'plic')
    made, isNew = CuteSpace._fitImplicit(QAnyStringView, ref)
    self.assertIsInstance(made, QAnyStringView)
    self.assertEqual(made.toString(), 'plic')

  def test_string_ref_any_string_view(self) -> None:
    """QAnyStringView(ref) views the letters, as UTF-16."""
    from cutienator.QtCore import QAnyStringView
    string, ref = self._stringRef('h\xe9llo world', 0, 5)
    view = QAnyStringView(ref)
    self.assertEqual(self._orSkip(view.toString), 'h\xe9llo')
    self.assertEqual(view.size(), 5)
    self.assertTrue(view.isUtf16())
    self.assertEqual(view.visit(lambda letters: letters), 'h\xe9llo')
    self.assertTrue(QAnyStringView(type(ref)()).isNull())

  def test_string_ref_any_string_view_of_taker(self) -> None:
    """A function written by hand taking a QAnyStringView takes a
    QStringRef: QAnyStringView's own way of taking values."""
    from cutienator.QtCore import QAnyStringView
    string, ref = self._stringRef('one two', 4, 3)
    made = QAnyStringView._createViewOf('test', ref)
    self.assertIsInstance(made, QAnyStringView)
    self.assertEqual(self._orSkip(made.toString), 'two')
    with self.assertRaises(TypeError):
      QAnyStringView._createViewOf('test', 5)

  def test_string_ref_arg(self) -> None:
    """'arg' of QAnyStringView and of QStringView takes a QStringRef, as
    C++ makes a QAnyStringView of it unasked."""
    from cutienator.QtCore import QAnyStringView, QStringView
    string, ref = self._stringRef('one two', 4, 3)
    self.assertEqual(self._orSkip(lambda: QAnyStringView('%1').arg(ref)),
                     'two')
    self.assertEqual(QStringView('%1').arg(ref), 'two')
