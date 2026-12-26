"""
TestQDBusArgument asks each function of QDBusArgument what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QStringList, QVariant
from cutienator.QtDBus import QDBusArgument, QDBusObjectPath, QDBusSignature
from cutienator.QtDBus import QDBusUnixFileDescriptor, QDBusVariant

from tests.charon_test import CharonTest


class TestQDBusArgument(CharonTest):
  """The functions of QDBusArgument."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDBusArgument()
    self.other = QDBusArgument()

  def test_current_signature(self) -> None:
    """What 'currentSignature' answers."""
    one, other = self.one, self.other
    #  QString QDBusArgument::currentSignature() const
    self.assertAnswer(one.currentSignature(), '')
    self.assertAnswer(other.currentSignature(), '')

  def test_current_type(self) -> None:
    """What 'currentType' answers."""
    one, other = self.one, self.other
    #  ElementType QDBusArgument::currentType() const
    self.assertAnswer(
        one.currentType(), QDBusArgument.ElementType.UnknownType)
    self.assertAnswer(
        other.currentType(), QDBusArgument.ElementType.UnknownType)

  def test_at_end(self) -> None:
    """What 'atEnd' answers."""
    one, other = self.one, self.other
    #  bool QDBusArgument::atEnd() const
    self.assertAnswer(one.atEnd(), True)
    self.assertAnswer(other.atEnd(), True)

  def test_as_variant(self) -> None:
    """What 'asVariant' answers."""
    one, other = self.one, self.other
    #  QVariant QDBusArgument::asVariant() const
    self.assertAnswer(one.asVariant(), QVariant())
    self.assertAnswer(other.asVariant(), QVariant())

  def test_lshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDBusArgument &QDBusArgument::operator<<(qlonglong arg)
    one << 2
    self.assertAnswer(one.currentSignature(), 'x')
    other << 3
    self.assertAnswer(other.currentSignature(), 'x')
    #  QDBusArgument &QDBusArgument::operator<<(bool arg)
    one << True
    self.assertAnswer(one.currentSignature(), 'xb')
    other << False
    self.assertAnswer(other.currentSignature(), 'xb')
    #  QDBusArgument &QDBusArgument::operator<<(double arg)
    one << 1.5
    self.assertAnswer(one.currentSignature(), 'xbd')
    other << 0.25
    self.assertAnswer(other.currentSignature(), 'xbd')
    #  QDBusArgument &QDBusArgument::operator<<(const QString &arg)
    one << 'Hello World'
    self.assertAnswer(one.currentSignature(), 'xbds')
    other << 'abcdefgh'
    self.assertAnswer(other.currentSignature(), 'xbds')
    #  QDBusArgument &QDBusArgument::operator<<(const QDBusVariant &arg)
    one << QDBusVariant(QVariant(5))
    self.assertAnswer(one.currentSignature(), 'xbdsv')
    other << QDBusVariant()
    #  QDBusArgument &QDBusArgument::operator<<(const QDBusObjectPath &arg)
    one << QDBusObjectPath('Hello World')
    other << QDBusObjectPath()
    #  QDBusArgument &QDBusArgument::operator<<(const QDBusSignature &arg)
    one << QDBusSignature('Hello World')
    other << QDBusSignature()
    #  QDBusArgument &QDBusArgument::operator<<(const QDBusUnixFileDescriptor
    #      &arg)
    one << QDBusUnixFileDescriptor(2)
    other << QDBusUnixFileDescriptor()
    #  QDBusArgument &QDBusArgument::operator<<(const QStringList &arg)
    one << QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op'])
    other << QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e'])
    #  QDBusArgument &QDBusArgument::operator<<(const QByteArray &arg)
    one << QByteArray(b'Hello World')
    other << QByteArray(b'abcdefgh')

  def test_made(self) -> None:
    """What a new QDBusArgument answers."""
    one, other = self.one, self.other
    #  QDBusArgument::QDBusArgument()
    made = QDBusArgument()
    #  QDBusArgument::QDBusArgument(const QDBusArgument &other)
    made = QDBusArgument(other)
    made = QDBusArgument(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QDBusArgument::swap(QDBusArgument &other)
    one.swap(other)
    other.swap(one)

  def test_begin_structure(self) -> None:
    """What 'beginStructure' answers."""
    one, other = self.one, self.other
    #  void QDBusArgument::beginStructure()
    one.beginStructure()
    other.beginStructure()

  def test_end_structure(self) -> None:
    """What 'endStructure' answers."""
    one, other = self.one, self.other
    #  void QDBusArgument::endStructure()
    one.endStructure()
    other.endStructure()

  def test_begin_array(self) -> None:
    """What 'beginArray' answers."""
    one, other = self.one, self.other
    #  void QDBusArgument::beginArray(int elementMetaTypeId)
    one.beginArray(2)
    other.beginArray(3)
    #  void QDBusArgument::beginArray() const
    one.beginArray()
    other.beginArray()

  def test_end_array(self) -> None:
    """What 'endArray' answers."""
    one, other = self.one, self.other
    #  void QDBusArgument::endArray()
    one.endArray()
    other.endArray()

  def test_begin_map(self) -> None:
    """What 'beginMap' answers."""
    one, other = self.one, self.other
    #  void QDBusArgument::beginMap(int keyMetaTypeId, int valueMetaTypeId)
    one.beginMap(2, 3)
    other.beginMap(3, 5)
    #  void QDBusArgument::beginMap() const
    one.beginMap()
    other.beginMap()

  def test_end_map(self) -> None:
    """What 'endMap' answers."""
    one, other = self.one, self.other
    #  void QDBusArgument::endMap()
    one.endMap()
    other.endMap()

  def test_begin_map_entry(self) -> None:
    """What 'beginMapEntry' answers."""
    one, other = self.one, self.other
    #  void QDBusArgument::beginMapEntry()
    one.beginMapEntry()
    other.beginMapEntry()

  def test_end_map_entry(self) -> None:
    """What 'endMapEntry' answers."""
    one, other = self.one, self.other
    #  void QDBusArgument::endMapEntry()
    one.endMapEntry()
    other.endMapEntry()

  def test_append_variant(self) -> None:
    """What 'appendVariant' answers."""
    one, other = self.one, self.other
    #  void QDBusArgument::appendVariant(const QVariant &v)
    one.appendVariant(QVariant(5))
    self.assertAnswer(one.currentSignature(), 'i')
    other.appendVariant(QVariant('12'))
    self.assertAnswer(other.currentSignature(), 's')
