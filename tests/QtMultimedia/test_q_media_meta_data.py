"""
TestQMediaMetaData asks each function of QMediaMetaData what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QMetaType, QVariant
from cutienator.QtGui import QGuiApplication
from cutienator.QtMultimedia import QMediaMetaData

from tests.charon_test import CharonTest


class TestQMediaMetaData(CharonTest):
  """The functions of QMediaMetaData."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMediaMetaData()
    self.other = QMediaMetaData()

  def test_meta_data_key_to_string(self) -> None:
    """What 'metaDataKeyToString' answers."""
    #  QString QMediaMetaData::metaDataKeyToString(Key k)
    self.assertAnswer(
        QMediaMetaData.metaDataKeyToString(QMediaMetaData.Key.Author),
        'Author')
    self.assertAnswer(
        QMediaMetaData.metaDataKeyToString(QMediaMetaData.Key.HasHdrContent),
        'Has HDR content')

  def test_key_type(self) -> None:
    """What 'keyType' answers."""
    #  QMetaType QMediaMetaData::keyType(Key key)
    self.assertAnswer(
        QMediaMetaData.keyType(QMediaMetaData.Key.Author),
        QMetaType.fromName(b'QStringList'))
    self.assertAnswer(
        QMediaMetaData.keyType(QMediaMetaData.Key.HasHdrContent),
        QMetaType.fromName(b'bool'))

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QVariant QMediaMetaData::value(Key k) const
    self.assertAnswer(one.value(QMediaMetaData.Key.Author), QVariant())
    self.assertAnswer(
        other.value(QMediaMetaData.Key.HasHdrContent), QVariant())

  def test_keys(self) -> None:
    """What 'keys' answers."""
    one, other = self.one, self.other
    #  QList<Key> QMediaMetaData::keys() const
    self.assertAnswer(one.keys(), QList[QMediaMetaData.Key]([]))
    self.assertAnswer(other.keys(), QList[QMediaMetaData.Key]([]))

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QMediaMetaData::isEmpty() const
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(other.isEmpty(), True)

  def test_string_value(self) -> None:
    """What 'stringValue' answers."""
    one, other = self.one, self.other
    #  QString QMediaMetaData::stringValue(Key k) const
    self.assertAnswer(one.stringValue(QMediaMetaData.Key.Author), '')
    self.assertAnswer(
        other.stringValue(QMediaMetaData.Key.HasHdrContent), '')

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDebug operator<<(QDebug a0, const QMediaMetaData &a1)
    self.assertAnswer(self.debugged(one), 'QMediaMetaData{} ')
    self.assertAnswer(self.debugged(other), 'QMediaMetaData{} ')

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QMediaMetaData &a, const QMediaMetaData &b)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QMediaMetaData(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QMediaMetaData &a, const QMediaMetaData &b)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QMediaMetaData(), False)

  def test_made(self) -> None:
    """What a new QMediaMetaData answers."""
    one, other = self.one, self.other
    #  QMediaMetaData::QMediaMetaData()
    made = QMediaMetaData()
    #  QMediaMetaData::QMediaMetaData(const QMediaMetaData &other)
    made = QMediaMetaData(other)
    made = QMediaMetaData(one)

  def test_insert(self) -> None:
    """What 'insert' answers."""
    one, other = self.one, self.other
    #  void QMediaMetaData::insert(Key k, const QVariant &value)
    one.insert(QMediaMetaData.Key.Author, QVariant(5))
    self.assertAnswer(one.isEmpty(), False)
    other.insert(QMediaMetaData.Key.HasHdrContent, QVariant('12'))
    self.assertAnswer(other.isEmpty(), False)

  def test_remove(self) -> None:
    """What 'remove' answers."""
    one, other = self.one, self.other
    #  void QMediaMetaData::remove(Key k)
    one.remove(QMediaMetaData.Key.Author)
    other.remove(QMediaMetaData.Key.HasHdrContent)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QMediaMetaData::clear()
    one.clear()
    other.clear()
