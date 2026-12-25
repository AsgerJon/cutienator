"""
TestCuteSpace tests how a call finds its form where more than one argument
has to be made what the form asks for, and what is no class of bytes. The
everyday use is in 'test_cute_cute_space'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import array
from typing import TYPE_CHECKING
from unittest import SkipTest

from worktoy.dispatch import overload
from worktoy.work_test import BaseTest

from cutienator.QtCore import QAnyStringView, QByteArray, QChar
from cutienator.QtCore import QLatin1String, QObject, QString, QStringList
from cutienator.QtCore import QStringView, Qt, QUrl, QVariant
from cutienator.cute import CuteSpace, qint64, quint8
from cutienator.occult import Rituals

from .own_program import runProgram

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any

NAMED = """
from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from cutienator.QtCore import QObject


class QCborValue(QObject):
  @overload(THIS)
  def join(self, other):
    return 'joined'


class Taking(QObject):
  @overload(QCborValue)
  def take(self, given):
    return 'taken'


one = QCborValue()
print(one.join(QCborValue()))
print(Taking().take(one))
for call in (one.join, Taking().take):
  try:
    print(call(b'bytes'))
  except TypeError as typeError:
    print(type(typeError).__name__)
"""


class TestCuteSpace(BaseTest):
  """Tests of 'CuteSpace'."""

  @classmethod
  def setUpClass(cls) -> None:
    """A class with forms that take what C++ makes by itself."""
    if 'QtGui' not in Rituals.getInstalledParts():
      raise SkipTest('QtGui is not installed here')
    from cutienator.QtGui import QColor

    class Own(QObject):
      """An object with such forms."""

      @overload(list, QColor)
      def lay(self, given: list, color: Any) -> tuple:
        """Takes a list and a colour."""
        return given, color.name()

      @overload(QVariant, QColor)
      def dye(self, value: Any, color: Any) -> tuple:
        """Takes any value and a colour."""
        return value.value(), value.typeName(), color.name()

    cls.Own, cls.QColor = Own, QColor

  def test_list_and_a_value_together(self) -> None:
    """An array for a list and a name for a colour, in one call."""
    own = self.Own()
    given = array.array('i', [1, 2])
    self.assertEqual(own.lay(given, 'red'), ([1, 2], '#ff0000'))
    self.assertEqual(own.lay([1], 'red'), ([1], '#ff0000'))
    with self.assertRaises(TypeError):
      own.lay(given, 5.5)

  def test_what_c_makes_text_of(self) -> None:
    """A QString, a QChar and a QLatin1String go wherever text is taken,
    alone and beside what is converted, and in a list of text; a form for the
    very class goes first (2026-12-25)."""

    class Own(QObject):
      """An object with forms for text."""

      @overload(str)
      def take(self, text: str) -> tuple:
        """Takes text."""
        return 'text', text

      @overload(QChar)
      def take(self, letter: Any) -> tuple:
        """Takes a letter."""
        return 'letter', letter.unicode()

      @overload(str, self.QColor)
      def draw(self, text: str, color: Any) -> tuple:
        """Takes text and a colour."""
        return text, color.name()

    own, umlaut = Own(), '\u00e4'
    for given, wanted in (
        (QString('h' + umlaut), 'h' + umlaut), (QString(), ''),
        (QLatin1String('hay'), 'hay'), (QStringView('h\u20ac'), 'h\u20ac'),
        (QAnyStringView('b'), 'b')):
      with self.subTest(given=given):
        self.assertEqual(own.take(given), ('text', wanted))
        self.assertEqual(own.draw(given, 'red'), (wanted, '#ff0000'))
        self.assertEqual([*QStringList([given, 'b'])], [wanted, 'b'])
    self.assertEqual(own.take(QChar(umlaut)), ('letter', ord(umlaut)))
    self.assertEqual(own.draw(QChar(umlaut), 'red'), (umlaut, '#ff0000'))
    self.assertEqual(QUrl(QString('a.txt')), QUrl('a.txt'))
    self.assertEqual(QString('a').append(QString('b')), QString('ab'))
    for given in (QByteArray(b'\xff'), 5):
      with self.subTest(given=given):
        with self.assertRaises(TypeError):
          own.draw(given, 'red')

  def test_text_and_a_member_together(self) -> None:
    """A member beside a QString stays a member where one is taken, though
    another form takes a number there (2026-12-25, the ledger's P319)."""

    class Own(QObject):
      """An object with a form for a number and one for a member."""

      @overload(str, int)
      def find(self, text: str, start: int) -> tuple:
        """Takes a place."""
        return 'place', text, int(start)

      @overload(str, Qt.CaseSensitivity)
      def find(self, text: str, case: Any) -> tuple:
        """Takes a member."""
        return 'member', text, case

    own, case = Own(), Qt.CaseSensitivity.CaseSensitive
    for given in ('b', QString('b'), QStringView('b')):
      with self.subTest(given=given):
        self.assertEqual(own.find(given, case), ('member', 'b', case))
        self.assertEqual(own.find(given, 1), ('place', 'b', 1))
        #  Where no form takes the member it is its number.
        self.assertEqual(
            own.find(given, Qt.Orientation.Vertical), ('place', 'b', 2))
    text = QString('azzzb')
    self.assertEqual(text.lastIndexOf(QString('b'), case), 4)
    self.assertEqual(text.lastIndexOf(QString('b'), 1), -1)

  def test_number_and_a_value_together(self) -> None:
    """A whole number of any size and a bool go for a float where a name goes
    for a colour, as they do beside a colour (2026-12-25)."""

    class Two(QObject):
      """An object with such a form."""

      @overload(float, self.QColor)
      def draw(self, wide: float, color: Any) -> tuple:
        """Takes a number and a colour."""
        return wide, type(wide), color.name()

    two = Two()
    for given in (3, True, quint8(3), qint64(3)):
      for color in ('red', self.QColor('red')):
        with self.subTest(given=given, color=color):
          self.assertEqual(
              two.draw(given, color), (float(given), float, '#ff0000'))
    with self.assertRaises(TypeError):
      two.draw('3', 'red')

  def test_form_for_an_object_asked_of_the_class(self) -> None:
    """What only a form for an object takes, once it is converted, is refused
    where the class is asked."""

    class Marking(QObject):
      """A class with a form for each."""

      @overload(self.QColor)
      def mark(self, color: Any) -> str:
        """Takes a colour."""
        return color.name()

      @overload(int)
      @staticmethod
      def mark(number: int) -> int:
        """Takes a number."""
        return number

    self.assertEqual(Marking().mark('red'), '#ff0000')
    self.assertEqual(Marking.mark(3), 3)
    with self.assertRaises(TypeError):
      Marking.mark('red')

  def test_member_for_any_value(self) -> None:
    """A member for a QVariant, which holds its number as C++ has it, and a
    name for a colour, in one call."""
    own = self.Own()
    given, name, color = own.dye(Qt.Orientation.Vertical, 'blue')
    self.assertEqual((given, type(given), color), (2, int, '#0000ff'))
    self.assertIn(name, ('int', 'qlonglong'))

  def test_same_call(self) -> None:
    """Two calls are the same where each argument is the very same one, by
    place and by name."""
    one, two, same = object(), object(), CuteSpace._isSameCall
    self.assertIs(same((one,), {'a': two}, (one,), {'a': two}), True)
    self.assertIs(same((one,), {'a': two}, (two,), {'a': two}), False)
    self.assertIs(same((one,), {'a': two}, (one,), {'a': one}), False)
    self.assertIs(same((one,), {'a': two}, (one,), {'b': two}), False)

  def test_class_that_is_named_as_one_of_bytes(self) -> None:
    """A class of a program named 'QCborValue', which one may be as long as
    nobody waits for Qt's, takes no bytes in its place."""
    self.assertEqual(runProgram(NAMED).split('\n'), [
        'joined', 'taken', 'DispatchException', 'DispatchException', ''])
