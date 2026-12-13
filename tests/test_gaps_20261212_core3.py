"""
TestGaps20261212Core3 tests the public gaps of group "core3" written by
hand on 2026-12-12: the reverse iterators of QByteArray, QString and
QVersionNumber, and QVersionNumber's own const_iterator, the key-value
iterators and range of QCborMap, the walks of QDirListing, which Python
now removes, QSequentialConstIterator and
QtMetaContainerPrivate.SequentialConstIterator, QUuid's numbers of 128
bits, QStringDecoder's 'decoderForHtml' and 'finalize', QProcess's
'childProcessModifier', QMetaObject.SuperData's 'link',
QPropertyObserver's 'setSource' and the copies of a QString; and the
stubs that stay, which say why: 'data_ptr' of QByteArray, QString and
QUrlQuery. They run against the real target files. Where a check stands
on a ritual written by hand on 2026-12-12, which the target files here
do not have yet, it is skipped, saying so: Summon makes them again. The
ritual files of the group are read too: no sigil twice, no private header.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import ctypes
import gc
import json
import os
import sys
import tempfile
import uuid
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List

#  The functions of C handed to Qt as change handlers, kept for the whole
#  run: Qt holds their addresses as long as the observers live, which
#  Python never removes.
_KEPT_HANDLERS = []

#  What Rituals says, raising NotImplementedError, of a ritual that is not
#  built here ('Rituals._runIn'): its target file was built before its
#  ritual file last changed, its part is not installed here, its target
#  file was not built here, or Qt's own '#if' lines around it do not hold
#  here. Only these skip a check.
_NOT_BUILT = (
    'is not offered by',
    'which is not installed here',
    'was not built here',
    "between Qt's own '#if' lines",
)


def _app() -> Any:
  """Gives the application of the tests, made once: a QApplication where
  none is made yet, as the tests of widgets run after these in the same
  process want one."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    from cutienator.QtWidgets import QApplication
    found = QApplication(sys.argv[:1])
  return found


class TestGaps20261212Core3(BaseTest):
  """The public gaps of group core3, written by hand."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants."""
    cls.app = _app()

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual that is not built here: a NotImplementedError of 'Rituals'
    saying the target file was built before the ritual file changed,
    that the part of the ritual is not installed here, that its target
    file was not built here, or that the ritual stands between Qt's own
    '#if' lines, which this machine does not meet. A ritual Summon left
    out of a target file it built, as where clang++ refused it, fails
    the test. Any other NotImplementedError, as a stub's, or a ritual no
    sigil file lists, as a misspelled one, is raised."""
    try:
      return call()
    except NotImplementedError as missing:
      said = str(missing)
      if 'ritual_' in said and 'was left out of' in said:
        self.fail('Summon left the ritual out: %s' % said)
      if 'ritual_' not in said or not any(
          one in said for one in _NOT_BUILT):
        raise
      self.skipTest('needs the target files Summon builds of the ritual '
                    'files of 2026-12-12: %s' % said[:160])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Reverse iterators  # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_byte_array_reverse_iterator_given(self) -> None:
    """rbegin, crbegin, rend and crend give the cute iterator, which holds
    the array."""
    from cutienator.QtCore import QByteArray
    array = QByteArray(b'abc')
    for name in ('rbegin', 'crbegin', 'rend', 'crend'):
      iterator = getattr(array, name)()
      self.assertIsInstance(iterator, QByteArray.const_reverse_iterator)
      self.assertIs(iterator.__stands_on__[0], array)

  def test_byte_array_reverse_iterator_walk(self) -> None:
    """The bytes from the last to the first, by C++'s operators."""
    from cutienator.QtCore import QByteArray
    array = QByteArray(b'abc')
    self.assertEqual(self._orSkip(lambda: list(array.rbegin())),
                     ['c', 'b', 'a'])
    self.assertEqual(list(array.crend()), [])
    self.assertEqual(list(QByteArray().crbegin()), [])
    it = array.crbegin()
    self.assertEqual(it[0], 'c')
    self.assertEqual(it[2], 'a')
    self.assertEqual(array.crend() - it, 3)
    self.assertEqual(it - array.crend(), -3)
    later = it + 1
    self.assertEqual(later[0], 'b')
    self.assertEqual((1 + it)[0], 'b')
    self.assertEqual((later - 1)[0], 'c')
    self.assertIs(later.__stands_on__[0], array)
    it += 2
    self.assertEqual(it[0], 'a')
    it -= 1
    self.assertEqual(it[0], 'b')
    self.assertTrue(it == later)
    self.assertFalse(it != later)
    self.assertTrue(it != array.crend())
    self.assertTrue(it < array.crend())
    self.assertTrue(it <= later)
    self.assertTrue(array.crend() > it)
    self.assertTrue(array.crend() >= array.rend())
    self.assertEqual(list(later), ['b', 'a'])
    self.assertEqual(later[0], 'b')

  def test_string_reverse_iterator(self) -> None:
    """The letters of a QString from the last to the first, each a
    QChar."""
    from cutienator.QtCore import QChar, QString
    text = QString('xyz')
    it = text.rbegin()
    self.assertIsInstance(it, QString.const_reverse_iterator)
    self.assertIs(it.__stands_on__[0], text)
    letters = self._orSkip(lambda: list(it))
    self.assertTrue(all(isinstance(one, QChar) for one in letters))
    self.assertEqual([one.unicode() for one in letters],
                     [ord('z'), ord('y'), ord('x')])
    self.assertEqual(text.crend() - text.crbegin(), 3)
    self.assertEqual((it + 2)[0].unicode(), ord('x'))
    self.assertTrue(it + 3 == text.rend())
    self.assertEqual(list(text.crend()), [])

  def test_string_copies(self) -> None:
    """copy.copy and copy.deepcopy give a QString of its own holding the
    same units of UTF-16, half of a pair of surrogates included; a null
    QString gives a null one."""
    from cutienator.QtCore import QString
    text = QString('ab\ud800c')
    for copier in (copy.copy, copy.deepcopy):
      made = copier(text)
      self.assertIsInstance(made, QString)
      self.assertEqual(str(made), 'ab\ud800c')
      self.assertNotEqual(made.uglySide.getAddress(),
                          text.uglySide.getAddress())
      made.append('Z')
      self.assertEqual(str(made), 'ab\ud800cZ')
      self.assertEqual(str(text), 'ab\ud800c')
    self.assertTrue(copy.copy(QString()).isNull())
    empty = copy.deepcopy(QString(''))
    self.assertFalse(empty.isNull())
    self.assertTrue(empty.isEmpty())

  def test_version_number_reverse_iterator(self) -> None:
    """The segments of a QVersionNumber from the last to the first."""
    from cutienator.QtCore import QVersionNumber
    version = QVersionNumber(1, 2, 3)
    it = version.crbegin()
    self.assertIsInstance(it, QVersionNumber.const_reverse_iterator)
    self.assertEqual(self._orSkip(lambda: list(it)), [3, 2, 1])
    self.assertEqual(version.rend() - version.rbegin(), 3)
    self.assertEqual(it[1], 2)
    it += 1
    self.assertEqual(it[0], 2)
    self.assertTrue(it != version.crbegin())
    self.assertEqual(list(version.rend()), [])

  def test_version_number_iterator_given(self) -> None:
    """begin, end and the like give the cute QVersionNumber.const_iterator,
    Qt's public name of its class 'It', which holds the QVersionNumber;
    none raises MissingVariable as before."""
    from cutienator.QtCore import QVersionNumber
    version = QVersionNumber(1, 2, 3)
    for name in ('begin', 'cbegin', 'constBegin', 'end', 'cend',
                 'constEnd'):
      it = getattr(version, name)()
      self.assertIsInstance(it, QVersionNumber.const_iterator)
      self.assertIs(it.__stands_on__[0], version)
    self.assertFalse(hasattr(QVersionNumber, 'It'))

  def test_version_number_iterator_walk(self) -> None:
    """The segments of a QVersionNumber from the first to the last, by
    Qt's public operators of its const_iterator."""
    from cutienator.QtCore import QVersionNumber
    version = QVersionNumber(4, 5, 6)
    it = version.begin()
    self.assertEqual(self._orSkip(lambda: list(it)), [4, 5, 6])
    self.assertEqual(version.end() - version.begin(), 3)
    self.assertEqual(version.cbegin() - version.cend(), -3)
    self.assertEqual(it[0], 4)
    self.assertEqual(it[2], 6)
    later = it + 1
    self.assertEqual(later[0], 5)
    self.assertEqual((1 + it)[0], 5)
    self.assertEqual((later - 1)[0], 4)
    self.assertIs(later.__stands_on__[0], version)
    it += 2
    self.assertEqual(it[0], 6)
    it -= 1
    self.assertTrue(it == later)
    self.assertFalse(it != later)
    self.assertTrue(it < version.end())
    self.assertTrue(version.constEnd() > it)
    self.assertTrue(it <= later)
    self.assertTrue(version.cend() >= version.end())
    self.assertEqual(list(later), [5, 6])
    self.assertEqual(list(version.end()), [])
    self.assertEqual(list(QVersionNumber().begin()), [])

  def test_data_ptr_stays_a_stub(self) -> None:
    """data_ptr of QByteArray, QString and QUrlQuery says why there is no
    cute function and what would cover it."""
    from cutienator.QtCore import QByteArray, QString, QUrlQuery
    for cute, said in ((QByteArray, 'QArrayDataPointer<char>'),
                       (QString, 'QArrayDataPointer<char16_t>'),
                       (QUrlQuery, 'QUrlQueryPrivate')):
      with self.assertRaises(NotImplementedError) as caught:
        cute.data_ptr()
      self.assertIn(said, str(caught.exception))
    private = "QUrlQueryPrivate is Qt's private class"
    for cute, said in ((QByteArray, 'class file of its own'),
                       (QString, 'class file of its own'),
                       (QUrlQuery, private)):
      self.assertIn(said, ' '.join(cute.data_ptr.__doc__.split()))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QCborMap   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _map() -> Any:
    """Gives a QCborMap of 1: 'one' and 2: 'two'."""
    from cutienator.QtCore import QCborMap, QCborValue
    mapped = QCborMap()
    mapped.insert(QCborValue(1), QCborValue('one'))
    mapped.insert(QCborValue(2), QCborValue('two'))
    return mapped

  def test_cbor_map_key_value_iterators_given(self) -> None:
    """keyValueBegin and the like give the cute key-value iterators,
    which hold the map."""
    from cutienator.QtCore import QCborMap
    mapped = self._map()
    for name in ('keyValueBegin', 'keyValueEnd'):
      it = getattr(mapped, name)()
      self.assertIsInstance(it, QCborMap.key_value_iterator)
      self.assertIs(it.__stands_on__[0], mapped)
    for name in ('constKeyValueBegin', 'constKeyValueEnd'):
      it = getattr(mapped, name)()
      self.assertIsInstance(it, QCborMap.const_key_value_iterator)
      self.assertIs(it.__stands_on__[0], mapped)

  def test_cbor_map_key_value_walk(self) -> None:
    """The pairs of key and value, read as Qt's '*it' reads them."""
    from cutienator.QtCore import QCborMap
    mapped = self._map()
    pairs = self._orSkip(lambda: [
        (key.toInteger(), value.toString())
        for key, value in mapped.keyValueBegin()])
    self.assertEqual(pairs, [(1, 'one'), (2, 'two')])
    self.assertEqual(
        [(key.toInteger(), value.toString())
         for key, value in mapped.constKeyValueBegin()],
        [(1, 'one'), (2, 'two')])
    pairs = mapped.asKeyValueRange()
    self.assertIsInstance(pairs, list)
    for _ in range(2):
      self.assertEqual(
          [(key.toInteger(), value.toString()) for key, value in pairs],
          [(1, 'one'), (2, 'two')])
    self.assertEqual(list(mapped.keyValueEnd()), [])
    self.assertEqual(list(QCborMap().keyValueBegin()), [])
    begin = mapped.keyValueBegin()
    self.assertIsInstance(begin.base(), QCborMap.Iterator)
    self.assertEqual(begin.base().key().toInteger(), 1)
    self.assertTrue(begin == mapped.keyValueBegin())
    self.assertTrue(begin != mapped.keyValueEnd())
    constBegin = mapped.constKeyValueBegin()
    self.assertIsInstance(constBegin.base(), QCborMap.ConstIterator)
    self.assertTrue(constBegin != mapped.constKeyValueEnd())

  def test_cbor_map_pairs_hold_the_map(self) -> None:
    """Each pair a walk gives holds the map, so a map made for the walk
    alone lives as long as a pair of it: C++ removed it at once before,
    and reading a pair ended the program."""
    pairs = self._orSkip(lambda: self._map().asKeyValueRange())
    gc.collect()
    read = []
    for key, value in pairs:
      gc.collect()
      read.append((key.toInteger(), value.toString()))
    self.assertEqual(read, [(1, 'one'), (2, 'two')])
    for name in ('keyValueBegin', 'constKeyValueBegin'):
      read = []
      for key, value in getattr(self._map(), name)():
        gc.collect()
        self.assertIs(key.__stands_on__[0], value.__stands_on__[0])
        read.append((key.toInteger(), value.toString()))
      self.assertEqual(read, [(1, 'one'), (2, 'two')])

  def test_cbor_map_iterators_hold_the_map(self) -> None:
    """Each iterator a QCborMap gives holds it, and so does what it
    reads, a step of it and a copy of it: 'made().begin().value()' stood
    in memory C++ had freed."""
    from cutienator.QtCore import QCborMap, QCborValue
    mapped = self._map()
    given = [getattr(mapped, name)() for name in (
        'begin', 'end', 'cbegin', 'cend', 'constBegin', 'constEnd')]
    given.extend((mapped.find(1), mapped.constFind(1)))
    given.append(mapped.insert(QCborValue(3), QCborValue('three')))
    given.append(mapped.erase(mapped.find(3)))
    for iterator in given:
      self.assertIs(iterator.__stands_on__[0], mapped)
    for name in ('begin', 'constBegin'):
      begin = getattr(mapped, name)()
      for held in (begin.keyRef(), begin.value(), begin + 1, begin - 0,
                   copy.copy(begin)):
        self.assertIs(held.__stands_on__[0], mapped)
      value = getattr(self._map(), name)().value()
      gc.collect()
      self.assertEqual(value.toString(), 'one')
      value = (getattr(self._map(), name)() + 1).value()
      gc.collect()
      self.assertEqual(value.toString(), 'two')
    #  One Python made alone holds no map.
    self.assertIsNone(QCborMap.Iterator().__stands_on__)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QDirListing   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _folder(self, names: List[str]) -> str:
    """Gives a new folder holding a file of each name, removed after the
    test."""
    folder = tempfile.mkdtemp()
    for name in names:
      with open(os.path.join(folder, name), 'w') as file:
        file.write(name)

    def removeAll() -> None:
      """Removes the files and the folder."""
      for name in names:
        os.remove(os.path.join(folder, name))
      os.rmdir(folder)

    self.addCleanup(removeAll)
    return folder

  def test_dir_listing_walk(self) -> None:
    """'for entry in listing' and the iterator's walk read each entry by
    Qt's '->' and step by Qt's '++'."""
    from cutienator.QtCore import QDirListing
    folder = self._folder(['a.txt', 'b.txt', 'c.py'])
    names = sorted(entry.fileName() for entry in QDirListing(folder))
    self.assertEqual(names, ['a.txt', 'b.txt', 'c.py'])
    for entry in QDirListing(folder):
      self.assertIsInstance(entry, QDirListing.DirEntry)
      self.assertTrue(entry.isFile())
    it = QDirListing(folder).begin()
    first = None
    for entry in it:
      first = entry.fileName()
      break
    rest = [entry.fileName() for entry in it]
    self.assertEqual(rest[0], first)
    self.assertEqual(sorted(rest), names)
    self.assertEqual(list(it), [])
    self.assertEqual(list(QDirListing.const_iterator()), [])
    filtered = [entry.fileName()
                for entry in QDirListing(folder, ['*.py'])]
    self.assertEqual(filtered, ['c.py'])

  def test_dir_listing_removed(self) -> None:
    """Python owns the C++ QDirListing it made, and removes it after every
    iterator and entry of it: a walk left with 'break' closes the
    directory once nothing holds an entry of it any more."""
    from cutienator.QtCore import QDirListing
    folder = self._folder(['a.txt', 'b.txt'])
    listing = QDirListing(folder)
    self.assertTrue(listing.uglySide.isOwned())
    it = listing.begin()
    self.assertIs(it.__stands_on__[0], listing)
    for name in ('cbegin', 'constBegin'):
      self.assertIs(getattr(listing, name)().__stands_on__[0], listing)
    entries = list(QDirListing(folder))
    self.assertTrue(all(isinstance(one.__stands_on__[0], QDirListing)
                        for one in entries))
    copied = copy.copy(entries[0])
    self.assertIs(copied.__stands_on__[0], entries[0].__stands_on__[0])
    gc.collect()
    self.assertIn(entries[0].fileName(), ('a.txt', 'b.txt'))
    left, right = QDirListing(folder), QDirListing(folder)
    left.swap(right)
    self.assertFalse(left.uglySide.isOwned())
    self.assertFalse(right.uglySide.isOwned())
    self.assertFalse(hasattr(QDirListing.const_iterator, 'atEnd'))
    self.assertFalse(hasattr(QDirListing.DirEntry, 'dirListPtr'))
    if not sys.platform.startswith('linux'):
      self.skipTest('counts the open files in /proc/self/fd, Linux only')

    def opened() -> int:
      """The count of files this process has open."""
      return len(os.listdir('/proc/self/fd'))

    gc.collect()
    before = opened()
    held = []
    for _ in range(20):
      for entry in QDirListing(folder):
        held.append(entry)
        break
    gc.collect()
    self.assertGreaterEqual(opened() - before, 20)
    held.clear()
    entry = None
    gc.collect()
    self.assertEqual(opened() - before, 0)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Sequential const iterators   # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _list() -> Any:
    """Gives a QList of int holding 3, 4, 5."""
    from cutienator.QtCore import QList
    numbers = QList[int]()
    for number in (3, 4, 5):
      numbers.append(number)
    return numbers

  def test_sequential_const_iterator_walk(self) -> None:
    """A QSequentialConstIterator gives each element to the end of its
    iterable, each a QVariant, and stays where it stands."""
    from cutienator.QtCore import (QMetaSequence, QMetaType, QList,
                                   QSequentialConstIterator,
                                   QSequentialIterable, QVariant)
    numbers = self._list()
    iterable = QSequentialIterable(
        QMetaSequence.fromContainer(QList[int]),
        QMetaType.fromType(QList[int]), numbers.uglySide.getAddress())
    it = iterable.begin()
    values = self._orSkip(lambda: list(it))
    self.assertTrue(all(isinstance(one, QVariant) for one in values))
    self.assertEqual([one.value() for one in values], [3, 4, 5])
    self.assertEqual([one.value() for one in it], [3, 4, 5])
    self.assertEqual(list(iterable.end()), [])
    copied = QSequentialConstIterator(it)
    self.assertEqual([one.value() for one in copied], [3, 4, 5])

  def test_meta_sequential_const_iterator_walk(self) -> None:
    """A QtMetaContainerPrivate.SequentialConstIterator gives each element
    to the end of its sequence, each a QVariant."""
    from cutienator.QtCore import (QMetaSequence, QMetaType, QList,
                                   QtMetaContainerPrivate)
    numbers = self._list()
    sequence = QtMetaContainerPrivate.Sequence(
        QMetaSequence.fromContainer(QList[int]),
        QMetaType.fromType(QList[int]), numbers.uglySide.getAddress())
    it = sequence.begin()
    values = self._orSkip(lambda: [one.value() for one in it])
    self.assertEqual(values, [3, 4, 5])
    self.assertEqual(list(sequence.constEnd()), [])
    self.assertEqual(it[1].value(), 4)

  def test_meta_sequential_const_iterator_copied_at_once(self) -> None:
    """QtMetaContainerPrivate.SequentialConstIterator(other) makes its C++
    copy at the call, as QSequentialConstIterator(it) does, not at the
    first use."""
    from cutienator.QtCore import (QMetaSequence, QMetaType, QList,
                                   QtMetaContainerPrivate)
    numbers = self._list()
    sequence = QtMetaContainerPrivate.Sequence(
        QMetaSequence.fromContainer(QList[int]),
        QMetaType.fromType(QList[int]), numbers.uglySide.getAddress())
    it = sequence.begin()
    copied = QtMetaContainerPrivate.SequentialConstIterator(it)
    self.assertIsNotNone(copied.__ugly_side__)
    self.assertNotEqual(copied.uglySide.getAddress(),
                        it.uglySide.getAddress())
    self.assertEqual(copied[0].value(), 3)
    self.assertEqual(copied.__stands_on__, it.__stands_on__)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QUuid  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_uuid_uint128(self) -> None:
    """A QUuid to and from its number of 128 bits, both byte orders."""
    from cutienator.QtCore import QSysInfo, QUuid
    text = '{00010203-0405-0607-0809-0a0b0c0d0e0f}'
    made = QUuid(text)
    big = self._orSkip(made.toUInt128)
    self.assertEqual(big.to_bytes(16, sys.byteorder),
                     bytes(made.toRfc4122()))
    little = made.toUInt128(QSysInfo.Endian.LittleEndian)
    if sys.byteorder == 'little':
      self.assertEqual(little, uuid.UUID(text).int)
    self.assertTrue(QUuid.fromUInt128(big) == made)
    self.assertTrue(
        QUuid.fromUInt128(little, QSysInfo.Endian.LittleEndian) == made)
    self.assertEqual(QUuid.fromUInt128(0).toUInt128(), 0)
    self.assertTrue(QUuid.fromUInt128(0) == QUuid())
    top = (1 << 128) - 1
    self.assertEqual(QUuid.fromUInt128(top).toUInt128(), top)
    for wrong in (-1, 1 << 128):
      with self.assertRaises(OverflowError):
        QUuid.fromUInt128(wrong)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QStringDecoder   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_decoder_for_html(self) -> None:
    """The decoder of the charset HTML says, from bytes, a QByteArray and
    a QByteArrayView; UTF-8 where it says none."""
    from cutienator.QtCore import (QByteArray, QByteArrayView,
                                   QStringDecoder)
    html = b'<html><head><meta charset="iso-8859-1"></head></html>'
    decoder = QStringDecoder.decoderForHtml(html)
    self.assertIsInstance(decoder, QStringDecoder)
    self.assertTrue(decoder.isValid())
    self.assertEqual(decoder.name(), 'ISO-8859-1')
    self.assertEqual(decoder.decode(b'caf\xe9'), 'caf\xe9')
    plain = QStringDecoder.decoderForHtml(QByteArray(b'<p>plain</p>'))
    self.assertEqual(plain.name(), 'UTF-8')
    marked = QStringDecoder.decoderForHtml(
        QByteArrayView.fromArray(b'\xff\xfeh\x00'))
    self.assertEqual(marked.name(), 'UTF-16LE')

  def test_decoder_for_html_refuses_text(self) -> None:
    """A str is text already: decoderForHtml refuses it, as decode does,
    where worktoy would hand it on as its bytes in UTF-8."""
    from worktoy.waitaminute import TypeException
    from cutienator.QtCore import QStringDecoder
    with self.assertRaises(TypeException):
      QStringDecoder.decoderForHtml('<meta charset="latin1">')

  def test_decoder_finalize(self) -> None:
    """finalize tells what was left, as Qt's FinalizeResult's three
    members, and writes replacements where asked."""
    from cutienator.QtCore import QChar, QString, QStringConverter
    from cutienator.QtCore import QStringDecoder
    error = QStringConverter.FinalizeResultError
    fresh = QStringDecoder(QStringConverter.Encoding.Utf8)
    self.assertEqual(self._orSkip(fresh.finalize),
                     (None, 0, error.NoError))
    cut = QStringDecoder(QStringConverter.Encoding.Utf8)
    self.assertEqual(cut.decode(b'x\xe2\x82'), 'x')
    after, invalid, said = cut.finalize()
    self.assertIsNone(after)
    self.assertGreater(invalid, 0)
    self.assertIs(said, error.InvalidCharacters)
    self.assertEqual(cut.finalize(), (None, 0, error.NoError))
    written = QStringDecoder(QStringConverter.Encoding.Utf8)
    written.decode(b'y\xe2\x82')
    text = QString('....')
    begin = text.data()
    after, invalid, said = written.finalize(begin, 0)
    self.assertIs(said, error.NotEnoughSpace)
    self.assertEqual(after.uglySide.getAddress(),
                     begin.uglySide.getAddress())
    after, invalid, said = written.finalize(begin, 4)
    self.assertIsInstance(after, QChar)
    self.assertIs(said, error.InvalidCharacters)
    count = (after.uglySide.getAddress()
             - begin.uglySide.getAddress()) // 2
    self.assertGreater(count, 0)
    self.assertEqual([text.at(i).unicode() for i in range(count)],
                     [0xFFFD] * count)
    with self.assertRaises(ValueError):
      written.finalize(None, -1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QProcess   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_child_process_modifier(self) -> None:
    """The function setChildProcessModifier set comes back itself; None
    where none is set."""
    from cutienator.QtCore import QProcess
    if not sys.platform.startswith(('linux', 'darwin')):
      self.skipTest('Qt has a child process modifier on Unix only')
    process = QProcess()
    self.assertIsNone(self._orSkip(process.childProcessModifier))

    def modifier() -> None:
      """Changes nothing."""

    process.setChildProcessModifier(modifier)
    self.assertIs(process.childProcessModifier(), modifier)
    process.setChildProcessModifier(None)
    self.assertIsNone(process.childProcessModifier())

  def test_setup_child_process_is_refused(self) -> None:
    """A class writing Qt's private trap 'setupChildProcess' is refused,
    as Qt never calls it."""
    from cutienator.QtCore import QProcess

    class Old(QProcess):
      """Writes what Qt 5 called in the child."""

      def setupChildProcess(self) -> None:
        """Never called by Qt 6."""

    with self.assertRaises(NotImplementedError) as caught:
      Old().uglySide
    self.assertIn('setupChildProcess', str(caught.exception))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QMetaObject.SuperData   # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_super_data_link(self) -> None:
    """link(cls) stands for the meta-object of the class, as Qt's
    link<cls::staticMetaObject>()."""
    from cutienator.QtCore import QMetaObject, QObject, Qt, QTimer
    linked = QMetaObject.SuperData.link(QTimer)
    self.assertIsInstance(linked, QMetaObject.SuperData)
    self.assertEqual(linked.direct.className(), 'QTimer')
    meta = QMetaObject.staticMetaObject(QObject)
    self.assertIs(QMetaObject.SuperData.link(meta).direct, meta)
    self.assertEqual(QMetaObject.SuperData.link(Qt).direct.className(),
                     'Qt')
    self.assertTrue(QMetaObject.staticMetaObject(QTimer).inherits(
        QMetaObject.SuperData.link(QObject)))
    with self.assertRaises(TypeError):
      QMetaObject.SuperData.link(int)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QPropertyObserver  # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_property_observer_set_source(self) -> None:
    """An observer with a change handler hears of each change of the
    property a QBindable stands for."""
    from cutienator.QtCore import QPropertyObserver, QTimer
    from cutienator.QtCore import QUntypedBindable
    timer = QTimer()
    heard = []
    shape = ctypes.CFUNCTYPE(None, ctypes.c_void_p, ctypes.c_void_p)
    handler = shape(lambda observer, data: heard.append(data))
    _KEPT_HANDLERS.append(handler)
    observer = QPropertyObserver(ctypes.cast(handler, ctypes.c_void_p).value)
    with self.assertRaises(ValueError):
      observer.setSource(QUntypedBindable())
    observer.setSource(timer.bindableInterval())
    timer.setInterval(55)
    timer.setInterval(56)
    self.assertEqual(len(heard), 2)
    timer.setInterval(56)
    self.assertEqual(len(heard), 2)

  def test_property_observer_without_handler_refused(self) -> None:
    """An observer made with no change handler is refused before Qt
    watches anything with it: the next change would end the program."""
    from cutienator.QtCore import QPropertyObserver, QTimer
    timer = QTimer()
    for observer in (QPropertyObserver(), QPropertyObserver(None),
                     QPropertyObserver(0)):
      with self.assertRaises(ValueError) as caught:
        observer.setSource(timer.bindableInterval())
      self.assertIn('no change handler', str(caught.exception))
    timer.setInterval(57)
    self.assertEqual(timer.interval(), 57)

  def test_bindable_observe_without_handler_refused(self) -> None:
    """'QBindable.observe' refuses no observer, and one made with no
    change handler, before Qt watches anything with it."""
    from cutienator.QtCore import QPropertyObserver, QTimer
    timer = QTimer()
    bindable = timer.bindableInterval()
    for observer in (QPropertyObserver(), QPropertyObserver(None),
                     QPropertyObserver(0)):
      with self.assertRaises(ValueError) as caught:
        bindable.observe(observer)
      self.assertIn('no change handler', str(caught.exception))
    with self.assertRaises(ValueError) as caught:
      bindable.observe(None)
    self.assertIn('No observer', str(caught.exception))
    timer.setInterval(58)
    self.assertEqual(timer.interval(), 58)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The ritual files of the group  # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  _STEMS = ('q_byte_array', 'q_cbor_map', 'q_string', 'q_string_decoder',
            'q_version_number', 'q_dir_listing', 'q_process', 'q_uuid',
            'q_sequential_const_iterator',
            'qt_meta_container_private__sequential_const_iterator',
            'q_meta_object', 'q_property_observer', 'q_url_query')

  @staticmethod
  def _ritualFolder() -> str:
    """The folder of the ritual files of QtCore."""
    import cutienator
    return os.path.join(os.path.dirname(cutienator.__file__), 'occult',
                        'rituals', 'QtCoreRituals')

  def test_no_sigil_twice(self) -> None:
    """No sigil file of the group names a ritual twice, which 'json.load'
    would pass over in silence."""
    for stem in self._STEMS:
      twice = []

      def pairs(found: List[Any]) -> dict:
        """Notes each name a JSON object holds more than once."""
        names = [name for name, _ in found]
        twice.extend(one for one in set(names) if names.count(one) > 1)
        return dict(found)

      path = os.path.join(self._ritualFolder(), '%s.json' % stem)
      with open(path) as file:
        json.load(file, object_pairs_hook=pairs)
      self.assertEqual(twice, [], stem)

  def test_no_private_header(self) -> None:
    """No ritual file of the group pulls in a private header file of Qt:
    Qt's public API alone (his ruling of 2026-12-08)."""
    for stem in self._STEMS:
      path = os.path.join(self._ritualFolder(), '%s.cpp' % stem)
      with open(path) as file:
        lines = [line for line in file if line.startswith('#include')]
      self.assertEqual(
          [line for line in lines if '/private/' in line], [], stem)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  What skips a check   # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_or_skip_tells_not_built_from_left_out(self) -> None:
    """A ritual not built here skips a check, one Summon left out fails
    it, and any other NotImplementedError is raised, as one of a ritual
    no sigil file lists: each in the words Rituals raises it with
    ('Rituals._runIn', 'Rituals.getPartOf')."""
    from unittest import SkipTest

    def raiser(said: str) -> Callable:
      """Gives a call raising NotImplementedError in these words."""

      def call() -> None:
        """Raises NotImplementedError in the words given."""
        raise NotImplementedError(said)

      return call

    target = "'/q/libcutienator_QtCore.so'"
    notBuilt = (
        "The ritual 'ritual_a' is not offered by %s, which was built "
        "before its ritual file '/q/a.cpp' last changed. Rituals.summon() "
        "builds it again." % target,
        "The ritual 'ritual_a' calls a function the Qt of this machine "
        "does not have: its ritual file is of QtCore, which is not "
        "installed here.",
        "The ritual 'ritual_a' cannot be called on this machine: the "
        "target file of QtCore, %s, was not built here: it has not been "
        "summoned here; Rituals.summon() builds it." % target,
        "The ritual 'ritual_a' calls a function the Qt of this machine "
        "does not have: its ritual file has it between Qt's own '#if' "
        "lines, which do not hold here, so %s does not offer it." % target,
    )
    for said in notBuilt:
      with self.assertRaises(SkipTest):
        self._orSkip(raiser(said))
    leftOut = (
        "'QUuid.toUInt128' cannot be called on this machine: its ritual "
        "'ritual_a' was left out of %s, because the compiler refused it. "
        "Every other ritual of its ritual file is there." % target)
    with self.assertRaises(self.failureException):
      self._orSkip(raiser(leftOut))
    others = (
        "The ritual 'ritual_a' cannot be called: no sigil file in "
        "'/q/rituals' lists it, so cutienator ships no ritual of that "
        "name.",
        "'QByteArray.data_ptr' has no cute function. It stays a stub, as "
        "the ledger's ruling (b) has it.",
        "is not offered by, which is not installed here",
    )
    for said in others:
      with self.assertRaises(NotImplementedError):
        self._orSkip(raiser(said))
    self.assertEqual(self._orSkip(lambda: 7), 7)
