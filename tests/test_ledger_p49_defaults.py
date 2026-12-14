"""
TestLedgerP49Defaults tests the ledger's P49, written by hand on
2026-12-14: arguments Qt lets a program leave out and the cute function
did not ('number', 'setNum', 'leftJustified', 'rightJustified', 'toHex',
'toPercentEncoding', 'percentDecoded' and 'fromPercentEncoding' of
QByteArray, 'number' and 'setNum' of QString), text of more than one
letter added to a QByteArray, QLatin1String reading and taking its
letters as Latin-1, the bytes of a QPicture, a QWindow given a parent
keeping its cute side, and, on his yes of the same day, the bytes
'data' and the seven like it of QByteArray give.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import sys
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


def _app() -> Any:
  """Gives the application of the tests, made once: a QGuiApplication,
  or the one there is."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    from cutienator.QtGui import QGuiApplication
    found = QGuiApplication(sys.argv[:1])
  return found


class TestLedgerP49Defaults(BaseTest):
  """What Qt lets a program leave out, and bytes read as what they are."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QWindow wants."""
    cls.app = _app()

  def _needGui(self) -> None:
    """Skips a test of QtGui where another test of the process made an
    application that is no QGuiApplication."""
    from cutienator.QtGui import QGuiApplication
    if not isinstance(self.app, QGuiApplication):
      self.skipTest('needs a QGuiApplication, and another application '
                    'was made in this process before')

  def test_numbers_of_a_byte_array(self) -> None:
    """'number' and 'setNum' of a float take the format 'g' and the
    precision 6 where they are left out, as Qt; given, they are used."""
    from cutienator.QtCore import QByteArray
    self.assertEqual(bytes(QByteArray.number(2.5)), b'2.5')
    self.assertEqual(bytes(QByteArray.number(1 / 3)), b'0.333333')
    self.assertEqual(bytes(QByteArray.number(2.5, 'f')), b'2.500000')
    self.assertEqual(bytes(QByteArray.number(2.5, 'f', 2)), b'2.50')
    self.assertEqual(bytes(QByteArray.number(7)), b'7')
    self.assertEqual(bytes(QByteArray.number(255, 16)), b'ff')
    held = QByteArray()
    held.setNum(0.125)
    self.assertEqual(bytes(held), b'0.125')
    held.setNum(0.25, 'e', 1)
    self.assertEqual(bytes(held), b'2.5e-01')
    held.setNum(12)
    self.assertEqual(bytes(held), b'12')
    with self.assertRaises(ValueError):
      QByteArray.number(2.5, 'fg')

  def test_filling_and_hex_of_a_byte_array(self) -> None:
    """'leftJustified' and 'rightJustified' fill with a space, and
    'toHex' puts nothing between the bytes, where the letter is left
    out, as Qt."""
    from cutienator.QtCore import QByteArray
    held = QByteArray(b'x')
    self.assertEqual(bytes(held.leftJustified(4)), b'x   ')
    self.assertEqual(bytes(held.rightJustified(4)), b'   x')
    self.assertEqual(bytes(held.leftJustified(3, '.')), b'x..')
    self.assertEqual(
        bytes(QByteArray(b'abcd').rightJustified(2, '.', True)), b'ab')
    self.assertEqual(bytes(QByteArray(b'ab').toHex()), b'6162')
    self.assertEqual(bytes(QByteArray(b'ab').toHex(':')), b'61:62')

  def test_percent_encoding_of_a_byte_array(self) -> None:
    """'toPercentEncoding', 'percentDecoded' and 'fromPercentEncoding'
    take '%' and two empty arrays where they are left out, as Qt."""
    from cutienator.QtCore import QByteArray
    held = QByteArray(b'a b/c')
    self.assertEqual(bytes(held.toPercentEncoding()), b'a%20b%2Fc')
    self.assertEqual(
        bytes(held.toPercentEncoding(QByteArray(b'/'))), b'a%20b/c')
    self.assertEqual(bytes(held.toPercentEncoding(
        QByteArray(b'/'), QByteArray(b'a'))), b'%61%20b/c')
    self.assertEqual(bytes(held.toPercentEncoding(
        QByteArray(), QByteArray(), '#')), b'a#20b#2Fc')
    coded = QByteArray(b'a%20b')
    self.assertEqual(bytes(coded.percentDecoded()), b'a b')
    self.assertEqual(bytes(QByteArray(b'a#20b').percentDecoded('#')), b'a b')
    self.assertEqual(bytes(QByteArray.fromPercentEncoding(coded)), b'a b')
    self.assertEqual(bytes(QByteArray.fromPercentEncoding(
        QByteArray(b'a#20b'), '#')), b'a b')

  def test_text_added_to_a_byte_array(self) -> None:
    """Text of more than one letter is added as its bytes, by 'append',
    'prepend', '+=', 'push_back' and 'push_front'; one letter as before,
    as the one byte C has for it."""
    from cutienator.QtCore import QByteArray
    held = QByteArray(b'x')
    held.append('ab')
    held.prepend('cd')
    held += 'ef'
    held.push_back('gh')
    held.push_front('ij')
    self.assertEqual(bytes(held), b'ijcdxabefgh')
    held = QByteArray(b'x')
    held.append('a')
    held.prepend('b')
    held += 'c'
    held.push_back('d')
    held.push_front('e')
    self.assertEqual(bytes(held), b'ebxacd')
    held = QByteArray()
    held.append('\xe9')
    self.assertEqual(bytes(held), b'\xe9')
    held.append(b'yz')
    held.append(None)
    self.assertEqual(bytes(held), b'\xe9yz')

  def test_numbers_of_a_string(self) -> None:
    """'number' and 'setNum' of QString take the format 'g' where it is
    left out, as Qt."""
    from cutienator.QtCore import QString
    self.assertEqual(QString.number(2.5), '2.5')
    self.assertEqual(QString.number(2.5, 'f', 2), '2.50')
    self.assertEqual(QString.number(7), '7')
    self.assertEqual(QString().setNum(0.125), '0.125')
    self.assertEqual(QString().setNum(0.25, 'e', 1), '2.5e-01')
    self.assertEqual(QString().setNum(3), '3')

  def test_latin1_string_reads_its_letters(self) -> None:
    """A QLatin1String takes its text as Latin-1, one byte a letter, and
    gives the letters of the view back, of a part too; where it ends is
    the empty text."""
    from cutienator.QtCore import QLatin1String
    view = QLatin1String('h\xe9llo')
    self.assertEqual(view.size(), 5)
    self.assertEqual(view.toString(), 'h\xe9llo')
    for read in (view.latin1, view.data, view.constData, view.constBegin):
      self.assertEqual(read(), 'h\xe9llo')
    self.assertEqual(view.constEnd(), '')
    part = QLatin1String('hello', 3)
    self.assertEqual(part.toString(), 'hel')
    self.assertEqual(part.latin1(), 'hel')
    self.assertIsNone(QLatin1String(None).latin1())
    self.assertIsNone(QLatin1String().data())
    views = [QLatin1String('t\xe9xt %d' % index) for index in range(40)]
    gc.collect()
    self.assertEqual([each.latin1() for each in views],
                     ['t\xe9xt %d' % index for index in range(40)])

  def test_latin1_string_refuses(self) -> None:
    """A letter Latin-1 has not, a count the text has not, and the form
    taking where a text begins and ends are refused, each saying why."""
    from cutienator.QtCore import QLatin1String
    with self.assertRaises(ValueError) as caught:
      QLatin1String('a€b')
    self.assertIn('Latin-1', str(caught.exception))
    for count in (4, -1):
      with self.assertRaises(ValueError) as caught:
        QLatin1String('abc', count)
      self.assertIn("'sz'", str(caught.exception))
    with self.assertRaises(NotImplementedError) as caught:
      QLatin1String('abc', 'c')
    self.assertIn('QLatin1String(text, size)', str(caught.exception))

  def test_the_bytes_of_a_picture(self) -> None:
    """'QPicture.data' gives the bytes of the picture, as many as
    'size()' says, zero bytes among them."""
    self._needGui()
    from cutienator.QtGui import QPainter, QPicture
    picture = QPicture()
    self.assertEqual(picture.data(), b'')
    painter = QPainter(picture)
    painter.drawLine(0, 0, 9, 9)
    painter.end()
    data = picture.data()
    self.assertIsInstance(data, bytes)
    self.assertEqual(len(data), picture.size())
    self.assertGreater(len(data), 0)
    self.assertIn(b'\x00', data)

  def test_the_bytes_of_a_byte_array(self) -> None:
    """'data', 'constData', 'begin', 'cbegin' and 'constBegin' of a
    QByteArray give every byte it holds as 'bytes': one after a zero
    byte too, and bytes that are no text; an empty array gives b''."""
    from cutienator.QtCore import QByteArray
    held = b'a\x00b\xff\xfe'
    array = QByteArray(held)
    names = ('data', 'constData', 'begin', 'cbegin', 'constBegin')
    for name in names:
      given = getattr(array, name)()
      self.assertIsInstance(given, bytes, name)
      self.assertEqual(given, held, name)
      self.assertEqual(given, bytes(array), name)
      self.assertEqual(getattr(QByteArray(), name)(), b'', name)
      self.assertEqual(getattr(QByteArray(b''), name)(), b'', name)
    text = QByteArray(b'plain text')
    self.assertEqual(text.data().decode(), 'plain text')
    self.assertEqual(text.toBase64().data(), b'cGxhaW4gdGV4dA==')
    part = QByteArray(b'0123456789').mid(2, 3)
    self.assertEqual(part.data(), b'234')
    #  The bytes are a copy: the array may change or go after.
    kept = array.data()
    array.clear()
    del array
    gc.collect()
    self.assertEqual(kept, held)

  def test_where_a_byte_array_ends(self) -> None:
    """'end', 'cend' and 'constEnd' of a QByteArray give no bytes:
    Qt gives where the array ends, and what lies there is not the
    array's."""
    from cutienator.QtCore import QByteArray
    for array in (QByteArray(b'a\x00b\xff'), QByteArray(b'text'),
                  QByteArray()):
      for name in ('end', 'cend', 'constEnd'):
        self.assertEqual(getattr(array, name)(), b'', name)

  def test_a_window_given_a_parent_is_kept(self) -> None:
    """A QWindow given a parent keeps its cute side, as a QObject given
    one; without a parent nothing is kept."""
    self._needGui()
    from cutienator.QtGui import QWindow
    top, child, alone = QWindow(), QWindow(), QWindow()
    alone.setParent(None)
    self.assertIs(alone.uglySide.isKept(), False)
    child.setParent(top)
    self.assertIs(child.uglySide.isKept(), True)
    self.assertIs(child.parent(), top)
    child.setParent(None)
    child.deleteLater()


if __name__ == '__main__':
  from unittest import main
  main()
