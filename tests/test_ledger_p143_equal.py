"""
TestLedgerP143Equal tests that two objects C++ calls equal are equal: two
texts, two lists, two sets, two maps, and nine classes more. Before
2026-12-17 'QString('a') == QString('a')' was False, without a word, and so
was one list against another (the ledger's P143).
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

from cutienator.cute import quint16
from cutienator.QtCore import QAnyStringView, QByteArray, QByteArrayView
from cutienator.QtCore import QChar, QCollator, QCoreApplication, QHash
from cutienator.QtCore import QLatin1String, QStringMatcher, Qt
from cutienator.QtCore import QList, QMultiHash, QMultiMap, QObject
from cutienator.QtCore import QPoint, QPointF, QSet, QString, QStringList
from cutienator.QtCore import QStringView, QUrl, QVariant, QVersionNumber
from cutienator.QtCore import QLatin1Char, QVariantMap
from cutienator.QtCore import QXmlStreamAttributes
from cutienator.QtDBus import QDBusObjectPath, QDBusSignature, QDBusVariant
from cutienator.QtGui import QPolygon, QPolygonF, QRgba64, QVulkanExtension
from cutienator.QtGui import QVulkanLayer

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class TestLedgerP143Equal(BaseTest):
  """Tests '==' and its like where they answered by identity."""

  #@ HELPERS

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = QCoreApplication.instance()
    if cls.app is None:
      cls.app = QCoreApplication(sys.argv[:1])

  def _equal(self, first: Any, second: Any) -> None:
    """Both signs, from both sides, say the two are equal."""
    shown = '%s, %s' % (type(first).__name__, type(second).__name__)
    self.assertIs(first == second, True, shown)
    self.assertIs(second == first, True, shown)
    self.assertIs(first != second, False, shown)
    self.assertIs(second != first, False, shown)

  def _other(self, first: Any, second: Any) -> None:
    """Both signs, from both sides, say the two are not equal."""
    shown = '%s, %s' % (type(first).__name__, type(second).__name__)
    self.assertIs(first == second, False, shown)
    self.assertIs(second == first, False, shown)
    self.assertIs(first != second, True, shown)
    self.assertIs(second != first, True, shown)

  #@ TESTS

  def test_texts_are_equal(self) -> None:
    """Every class of a text against every other, and a str."""
    text = 'bær'
    latin = QByteArray(text.encode('latin-1'))
    data = QByteArray(text.encode())
    texts = (QString(text), QStringView(text), QAnyStringView(text))
    others = (text, QLatin1String(latin), data, QByteArrayView(data),
              bytes(data))
    for first in texts:
      for second in (*texts, *others):
        self._equal(first, second)
        self._other(first, QString('bærx'))
      for wrong in ('x', QLatin1String(b'x'), b'x', QByteArray(b'x'),
                    QChar('x'), None, 5, 0.5, [], QPoint(), QObject()):
        self._other(first, wrong)
    for first in (QString('y'), QStringView('y'), QAnyStringView('y')):
      self._equal(first, QChar('y'))
      self._equal(first, 'y')

  def test_texts_are_sorted(self) -> None:
    """'<' and its like compare texts by their letters."""
    for first in (QString('a'), QStringView('a'), QAnyStringView('a')):
      for second in ('b', QString('b'), QStringView('b'),
                     QAnyStringView('b'), QLatin1String(b'b')):
        self.assertIs(first < second, True)
        self.assertIs(first <= second, True)
        self.assertIs(first > second, False)
        self.assertIs(first >= second, False)
        self.assertIs(second > first, True)
      self.assertIs(first <= 'a', True)
      self.assertIs(first >= 'a', True)
      for wrong in (5, None, [], QPoint()):
        with self.assertRaises(TypeError):
          first < wrong
    texts = [QString('c'), QString('a'), QString('b')]
    self.assertEqual([str(text) for text in sorted(texts)],
                     ['a', 'b', 'c'])

  def test_byte_array_and_text(self) -> None:
    """A QByteArray is compared with a str of any length."""
    array = QByteArray('bær'.encode())
    self._equal(array, 'bær')
    for wrong in ('b', '', 'bærx', '€'):
      self._other(array, wrong)
    self.assertIs(array < 'c', True)
    self.assertIs(array > 'a lot', True)
    self._equal(QByteArray('€'.encode()), '€')

  def test_other_bytes_and_text(self) -> None:
    """A QByteArrayView and a QLatin1Char against a str of any length."""
    view = QByteArrayView(QByteArray(b'abc'))
    self._equal(view, 'abc')
    self._other(view, 'a')
    letter = QLatin1Char(b'a')
    self._equal(letter, 'a')
    for wrong in ('b', '', 'ab', chr(0x20ac)):
      self._other(letter, wrong)

  def test_letter_is_no_array(self) -> None:
    """A QChar is one letter: a QString of it is one letter long, and a
    count above 1 is refused, where Qt would read on past it."""
    letter = QChar('a')
    self.assertEqual(str(QString(letter)), 'a')
    self.assertEqual(str(QString(letter, 1)), 'a')
    self.assertEqual(str(QString(letter, 0)), '')
    self.assertEqual(str(QString(3, letter)), 'aaa')
    self.assertEqual(QString('b').append(letter, 1), 'ba')
    self.assertEqual(QString('b').prepend(letter, 1), 'ab')
    self.assertEqual(QString('bc').insert(1, letter, 1), 'bac')
    self.assertEqual(QString('bc').replace(0, 1, letter, 1), 'ac')
    self.assertEqual(QString.fromRawData(letter, 1), 'a')
    self.assertEqual(QString().setUnicode(letter, 1), 'a')
    self.assertEqual(QStringMatcher(letter, 1).indexIn('bca'), 2)
    self.assertEqual(QStringMatcher('a').indexIn(letter, 1), 0)
    self.assertEqual(QCollator().compare(letter, 1, letter, 1), 0)
    text = QString('abcd')
    self.assertEqual(str(QString(text.constData(), 4)), 'abcd')
    same = Qt.CaseSensitivity.CaseSensitive
    for many in (2, 5, -1):
      for call in (
          lambda: QString(letter, many), lambda: QString(None, 5),
          lambda: QString('b').append(letter, many),
          lambda: QString('b').prepend(letter, many),
          lambda: QString('b').insert(0, letter, many),
          lambda: QString('b').replace(0, 1, letter, many),
          lambda: QString('b').replace(letter, many, letter, 1, same),
          lambda: QString.fromRawData(letter, many),
          lambda: QString().setRawData(letter, many),
          lambda: QString().setUnicode(letter, many),
          lambda: QStringMatcher(letter, many),
          lambda: QStringMatcher('a').indexIn(letter, many),
          lambda: QCollator().compare(letter, many, letter, 1)):
        with self.assertRaises(ValueError):
          call()

  def test_lists_are_equal(self) -> None:
    """A list equals another with equal elements, and one of Python."""
    for first, second, wrong in (
        (QList[int]([1, 2]), [1, 2], [2, 1]),
        (QStringList(['a', 'b']), ['a', 'b'], ['a']),
        (QList[QUrl]([QUrl('a')]), [QUrl('a')], [QUrl('b')]),
        (QList[quint16]([65535]), [65535], [-1])):
      kind = type(first)
      self._equal(first, second)
      self._equal(first, kind(second))
      self._equal(first, first)
      self._other(first, wrong)
      self._other(first, kind())
      self._other(first, (*second,))
      self._other(first, None)
      with self.assertRaises(TypeError):
        hash(first)
    self._equal(QList[int](), QList[int]())
    self.assertIs(QList[int]([1, 2]) < QList[int]([1, 3]), True)
    self.assertIs(QList[int]([1, 2]) > [1], True)
    self.assertIs([1] <= QList[int]([1]), True)
    self.assertIs(QStringList(['b']) >= ['a', 'c'], True)
    child = QObject()
    self._equal(QList[QObject]([child]), [child])
    self._other(QList[QObject]([child]), [QObject()])

  def test_sets_are_equal(self) -> None:
    """A set equals another with the same elements, in any order."""
    first = QSet[int]([3, 1, 2])
    self._equal(first, QSet[int]([1, 2, 3]))
    self._equal(first, {1, 2, 3})
    self._equal(first, frozenset((2, 3, 1)))
    self._equal(QSet[str](['a']), {'a'})
    for wrong in (QSet[int]([1, 2]), {1, 2, 4}, [1, 2, 3], None):
      self._other(first, wrong)

  def test_maps_are_equal(self) -> None:
    """A map equals another with equal values at the same keys."""
    first = QHash[int, QByteArray]({
        1: QByteArray(b'a'), 2: QByteArray(b'b')})
    second = QVariantMap({'a': QVariant(1), 'b': QVariant('x')})
    self._equal(first, QHash[int, QByteArray]({
        2: QByteArray(b'b'), 1: QByteArray(b'a')}))
    self._equal(first, {2: b'b', 1: b'a'})
    self._equal(second, {'b': 'x', 'a': 1})
    self._equal(second, QVariantMap(dict(second.items())))
    for wrong in ({1: b'a'}, {1: b'a', 2: b'x'}, {1: b'a', 3: b'b'},
                  QHash[int, QByteArray](), second, [1, 2], None):
      self._other(first, wrong)
    for kind, same in ((QMultiMap[QByteArray, QByteArray], False),
                       (QMultiHash[QByteArray, QByteArray], True)):
      first, second, third = kind(), kind(), kind()
      key, one, two = (QByteArray(text) for text in (b'k', b'a', b'b'))
      for value in (one, two):
        first.insert(key, value)
        third.insert(key, value)
      for value in (two, one):
        second.insert(key, value)
      self._equal(first, third)
      #  A QMultiMap minds the order of the values of one key, as in C++.
      self.assertIs(first == second, same)
      third.insert(key, one)
      self._other(first, third)

  def test_nine_classes_more(self) -> None:
    """Classes whose '==' is short in Qt's headers, or that of a list."""
    def layer(version: int) -> QVulkanLayer:
      """A layer of a version."""
      made = QVulkanLayer()
      made.name = QByteArray(b'one')
      made.version = version
      made.specVersion = QVersionNumber(1, 2)
      return made

    def extension(version: int) -> QVulkanExtension:
      """An extension of a version."""
      made = QVulkanExtension()
      made.name = QByteArray(b'one')
      made.version = version
      return made

    def attributes(value: str) -> QXmlStreamAttributes:
      """One attribute."""
      made = QXmlStreamAttributes()
      made.append('name', value)
      return made
    for make, one, another in (
        (QDBusObjectPath, '/a', '/b'), (QDBusSignature, 's', 'i'),
        (lambda n: QDBusVariant(QVariant(n)), 1, 2), (layer, 1, 2),
        (extension, 1, 2), (QRgba64.fromRgba64, 5, 6),
        (lambda n: QPolygon([QPoint(n, 1)]), 1, 2),
        (lambda n: QPolygonF([QPointF(n, 1)]), 1, 2),
        (attributes, 'a', 'b')):
      self._equal(make(one), make(one))
      self._other(make(one), make(another))
      self._other(make(one), None)
      with self.assertRaises(TypeError):
        hash(make(one))
    self.assertIs(QDBusObjectPath('/a') < QDBusObjectPath('/b'), True)
    self.assertIs(QDBusObjectPath('/a') > QDBusObjectPath('/b'), False)
    self.assertIs(QDBusSignature('i') < QDBusSignature('s'), True)
