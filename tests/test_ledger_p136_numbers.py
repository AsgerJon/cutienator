"""
TestLedgerP136Numbers tests that a number reaches Qt as it is: where Qt has a
form of a function for each size of a number, as 'QString::number(int)' and
'QString::number(qlonglong)', the form is the one holding the number. Before
2026-12-16 it was the first one Qt declares: 'QDebug << 40000' wrote -25536,
'QVariant(4294967295)' held -1 and 'QTextStream << 5' wrote a letter (the
ledger's P136). With it QChar of a letter and 'QString.arg' of a number with
a fraction and of a text (P137).
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import TYPE_CHECKING

from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

from cutienator.cute import CuteNumber, qint16, qint32, qint64, quint8
from cutienator.cute import quint16, quint32, quint64
from cutienator.QtCore import QByteArray, QChar, QDataStream, QDebug
from cutienator.QtCore import QIODevice, QString, Qt, QTextStream, QVariant

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any

#  Whole numbers C++ keeps in one to eight bytes, and the first on either
#  side that it keeps in none.
WHOLE = (
    0, 5, -3, 200, 1000, 40000, 65535, 100000, -2 ** 31, 2 ** 31,
    2 ** 32 - 1, 2 ** 40, 2 ** 63 - 1, -2 ** 63)
LARGE = (2 ** 63, 2 ** 64 - 1)
BEYOND = (2 ** 64, -2 ** 63 - 1)
WRITE = QIODevice.OpenModeFlag.WriteOnly


class TestLedgerP136Numbers(BaseTest):
  """Tests that a number reaches Qt as it is."""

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
  def _text(*values: Any) -> str:
    """What a QTextStream writes of the values."""
    data = QByteArray()
    stream = QTextStream(data, WRITE)
    for value in values:
      stream << value
    stream.flush()
    return bytes(data.data()).decode()

  @staticmethod
  def _debug(*values: Any) -> str:
    """What a QDebug writes of the values."""
    out = QString()
    stream = QDebug(out)
    for value in values:
      stream << value
    return str(out).rstrip(' ')

  @staticmethod
  def _data(value: Any, precision: Any = None) -> str:
    """The bytes a QDataStream writes of a value, in base 16."""
    data = QByteArray()
    stream = QDataStream(data, WRITE)
    if precision is not None:
      stream.setFloatingPointPrecision(precision)
    stream << value
    return bytes(data.data()).hex()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  TESTS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_text_of_whole_numbers(self) -> None:
    """Every function writing a number as text writes it in figures."""
    from cutienator.QtCore import QLocale
    plain = QLocale.c()
    plain.setNumberOptions(QLocale.NumberOption.OmitGroupSeparator)
    writers = {
        'QTextStream': self._text, 'QDebug': self._debug,
        'QString.number': QString.number,
        'QString.setNum': lambda n: QString().setNum(n),
        'QByteArray.number': lambda n: bytes(
            QByteArray.number(n).data()).decode(),
        'QByteArray.setNum': lambda n: bytes(
            QByteArray().setNum(n).data()).decode(),
        'QLocale.toString': plain.toString,
        'QLocale.toCurrencyString': lambda n: plain.toCurrencyString(
            n, ' '),
    }
    for name, write in writers.items():
      for number in WHOLE + LARGE:
        with self.subTest(name=name, number=number):
          self.assertEqual(write(number).strip(), '%d' % number)
      for number in BEYOND:
        with self.subTest(name=name, number=number):
          with self.assertRaises(OverflowError):
            write(number)
    self.assertEqual(plain.toString(2 ** 64 - 1, 22, ord('x')),
                     'xx%d' % (2 ** 64 - 1))

  def test_text_in_another_base(self) -> None:
    """The figures are those the narrower forms of Qt write."""
    self.assertEqual(QString.number(2 ** 64 - 1, 16), 'f' * 16)
    self.assertEqual(QString.number(-255, 16), '-ff')
    self.assertEqual(QString().setNum(40000, 2), '{:b}'.format(40000))
    for data in (QByteArray.number(2 ** 40, 16),
                 QByteArray().setNum(2 ** 40, 16)):
      self.assertEqual(bytes(data.data()), b'1' + b'0' * 10)

  def test_text_of_numbers_with_a_fraction(self) -> None:
    """A float is a 'double': no digit is lost."""
    for number in (0.1, 1 / 3, 1e300, 16777217.0, -2.5):
      stream = QString()
      write = QTextStream(stream)
      write.setRealNumberPrecision(17)
      write << number
      write.flush()
      self.assertEqual(float(str(stream)), number)
      self.assertEqual(
          float(QString().setNum(number, 'g', 17)), number)
      self.assertEqual(float(bytes(QByteArray().setNum(
          number, 'g', 17).data())), number)
    self.assertEqual(self._debug(1e300), '1e+300')

  def test_a_bool_and_a_letter(self) -> None:
    """A bool is 1 in a text, as in C++, and a letter is a QChar or text."""
    self.assertEqual(self._text(True, False, QChar('a'), 'b', 97), '10ab97')
    self.assertEqual(self._debug(True, 1), 'true 1')

  def test_variants(self) -> None:
    """A QVariant holds the number handed over, as the type holding it."""
    for number, name in (
        (5, 'int'), (-2 ** 31, 'int'), (2 ** 31, 'qlonglong'),
        (2 ** 32 - 1, 'qlonglong'), (2 ** 40, 'qlonglong'),
        (2 ** 64 - 1, 'qulonglong'), (quint8(5), 'int'),
        (quint32(5), 'uint'), (qint64(5), 'qlonglong'),
        (quint64(5), 'qulonglong'), (True, 'bool')):
      with self.subTest(number=number):
        held = QVariant(number)
        self.assertEqual((held.typeName(), held.value()), (name, number))
    with self.assertRaises(OverflowError):
      QVariant(2 ** 64)

  def test_json_and_cbor(self) -> None:
    """JSON and CBOR hold 64 bits with a sign."""
    from cutienator.QtCore import QCborStreamWriter, QCborValue, QJsonValue
    for number in WHOLE:
      with self.subTest(number=number):
        self.assertEqual(QCborValue(number).toInteger(), number)
        self.assertEqual(QJsonValue(number).toInteger(), number)
    for cls in (QCborValue, QJsonValue):
      with self.assertRaises(OverflowError):
        cls(2 ** 63)
    for value, wanted in (
        (-3, '22'), (5, '05'), (1000, '1903e8'),
        (-2 ** 63, '3b7fffffffffffffff'), (2 ** 64 - 1, '1b' + 'f' * 16),
        (0.1, 'fb3fb999999999999a'), (True, 'f5')):
      data = QByteArray()
      QCborStreamWriter(data).append(value)
      self.assertEqual(bytes(data.data()).hex(), wanted)

  def test_data_streams(self) -> None:
    """A QDataStream writes an int in four bytes, as C++ does, and a sized
    number in as many as it says."""
    for value, wanted in (
        (5, '00000005'), (-3, 'fffffffd'), (True, '01'), (False, '00'),
        (quint8(200), 'c8'), (qint16(-2), 'fffe'), (quint16(5), '0005'),
        (qint32(5), '00000005'), (quint32(2 ** 32 - 1), 'ffffffff'),
        (qint64(-1), 'f' * 16), (quint64(5), '0' * 15 + '5'),
        (0.1, '3fb999999999999a')):
      with self.subTest(value=value):
        self.assertEqual(self._data(value), wanted)
    single = QDataStream.FloatingPointPrecision.SinglePrecision
    self.assertEqual(self._data(0.1, single), '3dcccccd')
    with self.assertRaisesRegex(OverflowError, r"'quint32\(4294967295\)'"):
      self._data(2 ** 32 - 1)
    with self.assertRaisesRegex(OverflowError, r"'qint64\(1099511627776\)'"):
      self._data(2 ** 40)

  def test_d_bus(self) -> None:
    """A QDBusArgument takes an int as everywhere on D-Bus, 'int64', and a
    sized number as what it is."""
    from cutienator.occult import Rituals
    if 'QtDBus' not in Rituals.getInstalledParts():
      self.skipTest('QtDBus is not installed here')
    from cutienator.QtDBus import QDBusArgument
    for value, wanted in (
        (5, 'x'), (-3, 'x'), (2 ** 40, 'x'), (quint8(5), 'y'),
        (qint16(5), 'n'), (quint16(5), 'q'), (qint32(5), 'i'),
        (quint32(5), 'u'), (qint64(5), 'x'), (quint64(5), 't'),
        (True, 'b'), (0.5, 'd')):
      with self.subTest(value=value):
        argument = QDBusArgument()
        argument << value
        self.assertEqual(argument.currentSignature(), wanted)
    with self.assertRaisesRegex(OverflowError, 'quint64'):
      QDBusArgument() << 2 ** 63

  def test_java_script(self) -> None:
    """JavaScript keeps every number as a 'double'."""
    from cutienator.occult import Rituals
    if 'QtQml' not in Rituals.getInstalledParts():
      self.skipTest('QtQml is not installed here')
    from cutienator.QtQml import QJSValue
    for number in (5, -3, 2 ** 32 - 1, 2 ** 40, -2 ** 53, 2 ** 63):
      self.assertEqual(QJSValue(number).toNumber(), number)
    for number in (2 ** 53 + 1, 2 ** 64 - 1):
      with self.assertRaisesRegex(OverflowError, 'float'):
        QJSValue(number)

  def test_xml(self) -> None:
    """An attribute of XML is the text of the number."""
    from cutienator.occult import Rituals
    if 'QtXml' not in Rituals.getInstalledParts():
      self.skipTest('QtXml is not installed here')
    from cutienator.QtXml import QDomDocument
    page = QDomDocument()
    for number in WHOLE + LARGE + (1e300, 16777217.0, 0.1, 2.5):
      with self.subTest(number=number):
        one = page.createElement('a')
        one.setAttribute('b', number)
        one.setAttributeNS('n', 'b', number)
        self.assertEqual(type(number)(one.attribute('b')), number)
        self.assertEqual(type(number)(one.attributeNS('n', 'b')), number)

  def test_random_numbers(self) -> None:
    """'bounded' takes numbers below 0 and beyond 32 bits."""
    from cutienator.QtCore import QRandomGenerator
    made = QRandomGenerator(7)
    for lowest, highest in (
        (-5, 5), (5, 10), (0, 2 ** 32 - 1), (-2 ** 40, 2 ** 40),
        (2 ** 63, 2 ** 64 - 1)):
      for _ in range(20):
        self.assertIn(
            made.bounded(lowest, highest), range(lowest, highest))
    self.assertIn(made.bounded(2 ** 40), range(2 ** 40))
    for numbers in ((-1,), (2 ** 64,), (-1, 2 ** 64 - 1)):
      with self.assertRaises(OverflowError):
        made.bounded(*numbers)
    #  A number 32 bits hold goes where it went: the same numbers come.
    first, second = QRandomGenerator(3), QRandomGenerator(3)
    self.assertEqual([first.bounded(0, 10) for _ in range(5)],
                     [second.bounded(10) for _ in range(5)])

  def test_points_and_halves(self) -> None:
    """A QPoint times a float, and a qfloat16 beside a whole number."""
    from cutienator.QtCore import QPoint, qfloat16
    point = QPoint(10 ** 9 + 1, 7)
    self.assertEqual((point * 1.0).x(), 10 ** 9 + 1)
    self.assertEqual((1.0 * point).x(), 10 ** 9 + 1)
    point *= 1.0
    self.assertEqual(point.x(), 10 ** 9 + 1)
    five = qfloat16(5.0)
    for number in (5, 200, 1000, 2 ** 40, -2 ** 70):
      self.assertEqual(
          [five == number, five != number, five < number, five <= number,
           five > number, five >= number],
          [5 == number, 5 != number, 5 < number, 5 <= number, 5 > number,
           5 >= number])
      self.assertEqual(
          [five + number, five - number, five * number, five / number,
           number + five, number - five, number * five, number / five],
          [5.0 + number, 5.0 - number, 5.0 * number, 5.0 / number,
           number + 5.0, number - 5.0, number * 5.0, number / 5.0])

  def test_choosing_a_form(self) -> None:
    """The rule by itself: a sized number by its size, any other by a sign
    first."""
    forms = {'ushort': 'T', 'int': 'I', 'uint': 'U', 'qulonglong': 'Y'}
    for number, wanted in (
        (5, 'I'), (-5, 'I'), (2 ** 31, 'U'), (2 ** 40, 'Y'),
        (quint16(5), 'T'), (quint32(5), 'U'), (quint8(5), 'I'),
        (qint64(5), 'I'), (qint64(2 ** 40), 'Y'), (True, 'I')):
      with self.subTest(number=number):
        self.assertEqual(CuteNumber.chooseForm(number, forms), wanted)
    self.assertEqual(CuteNumber.chooseForm(5, forms, plain='uint'), 'U')
    with self.assertRaisesRegex(OverflowError, r'from -2147483648 to 1844'):
      CuteNumber.chooseForm(-2 ** 40, forms)
    with self.assertRaisesRegex(OverflowError, 'quint64'):
      CuteNumber.chooseForm(2 ** 40, forms, plain='int')
    with self.assertRaisesRegex(OverflowError, 'Qt takes a whole number'):
      CuteNumber.chooseForm(2 ** 70, forms, plain='int')

  def test_a_letter(self) -> None:
    """A QChar is made of a letter, its number, a special character or a
    QLatin1Char, and a letter is taken where Qt takes a QChar."""
    from cutienator.QtCore import QLatin1Char
    special = QChar.SpecialCharacter
    for given, wanted in (
        ('a', 0x61), (chr(0x20ac), 0x20ac), (0x61, 0x61), (0xffff, 0xffff),
        (special.Nbsp, 0xa0), (QLatin1Char(b'x'), 0x78),
        (special.LastValidCodePoint, 0xffff)):
      with self.subTest(given=given):
        self.assertEqual(QChar(given).unicode(), wanted)
    for given in ('', 'ab', chr(0x1f600)):
      with self.assertRaises(ValueError):
        QChar(given)
    for given in (-1, 0x10000):
      with self.assertRaises(OverflowError):
        QChar(given)
    self.assertTrue(QChar('a') == 'a' and QChar('a') != 'b')
    self.assertFalse(QChar('a') == 'ab')
    self.assertEqual(QString('a').rightJustified(4, '.'), '...a')
    with self.assertRaises(DispatchException):
      QString('a').rightJustified(4, '..')
    stream = QString()
    write = QTextStream(stream)
    write.setPadChar('0')
    write.setFieldWidth(5)
    write << 42
    write.flush()
    self.assertEqual(str(stream), '00042')

  def test_arg(self) -> None:
    """'QString.arg' puts a number with a fraction and texts into a text."""
    text = QString('<%1>')
    for given, wanted in (
        ((2.5,), '2.5'), ((2.5, 6), '   2.5'), ((2.5, -6), '2.5   '),
        ((2.5, 0, 'f', 2), '2.50'), ((2.5, 6, 'f', 2, '0'), '002.50'),
        ((1 / 3, 0, 'g', 17), '0.33333333333333331'), ((2.0,), '2'),
        (('x',), 'x'), (('x', 3), '  x'), (('x', -3, '.'), 'x..'),
        ((255, 4, 16, '0'), '00ff')):
      with self.subTest(given=given):
        self.assertEqual(text.arg(*given), '<%s>' % wanted)
    self.assertEqual(QString('%1 %2 %1').arg('a', 'b'), 'a b a')
    #  Several texts go in at once: a marker inside of one stays.
    self.assertEqual(QString('%1 %2').arg('%2', 'b'), '%2 b')
    for letter in ('x', '', 'ff'):
      with self.assertRaises(ValueError):
        text.arg(2.5, 0, letter)
    for given in ((2.0, 5, 10), (2.0, 5, 10, QChar('x')), (3 + 0j,)):
      with self.assertRaises(TypeError):
        text.arg(*given)
    with self.assertRaises(DispatchException):
      text.arg(None)

  def test_values_in_a_debug(self) -> None:
    """A QDebug takes a value of a class of Qt, a list and a dict."""
    from cutienator.QtCore import QObject, QPoint, QSize
    self.assertEqual(self._debug(QPoint(1, 2), 5), 'QPoint(1,2) 5')
    self.assertEqual(self._debug(QSize(1, 2), 'a'), 'QSize(1, 2) "a"')
    self.assertEqual(self._debug([1]), 'QList(QVariant(qlonglong, 1))')
    self.assertEqual(
        self._debug({'a': 1}), 'QMap(("a", QVariant(qlonglong, 1)))')
    self.assertRegex(self._debug(QObject()), r'^QObject\(0x[0-9a-f]+\)$')
    for value in (Qt.AlignLeft, object()):
      with self.assertRaises(TypeError):
        self._debug(value)
