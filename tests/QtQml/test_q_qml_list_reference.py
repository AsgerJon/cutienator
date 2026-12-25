"""
TestQQmlListReference asks each function of QQmlListReference what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCoreApplication, QObject, QVariant
from cutienator.QtQml import QQmlEngine, QQmlListReference

from tests.charon_test import CharonTest


class TestQQmlListReference(CharonTest):
  """The functions of QQmlListReference."""

  __needed_application__ = QCoreApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QQmlListReference(QObject(), 'Hello World', QQmlEngine())
    self.other = QQmlListReference()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QQmlListReference::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_object(self) -> None:
    """What 'object' answers."""
    one, other = self.one, self.other
    #  QObject *QQmlListReference::object() const
    self.assertIsNone(one.object())
    self.assertIsNone(other.object())

  def test_list_element_type(self) -> None:
    """What 'listElementType' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QQmlListReference::listElementType() const
    self.assertIsNone(one.listElementType())
    self.assertIsNone(other.listElementType())

  def test_can_append(self) -> None:
    """What 'canAppend' answers."""
    one, other = self.one, self.other
    #  bool QQmlListReference::canAppend() const
    self.assertAnswer(one.canAppend(), False)
    self.assertAnswer(other.canAppend(), False)

  def test_can_at(self) -> None:
    """What 'canAt' answers."""
    one, other = self.one, self.other
    #  bool QQmlListReference::canAt() const
    self.assertAnswer(one.canAt(), False)
    self.assertAnswer(other.canAt(), False)

  def test_can_clear(self) -> None:
    """What 'canClear' answers."""
    one, other = self.one, self.other
    #  bool QQmlListReference::canClear() const
    self.assertAnswer(one.canClear(), False)
    self.assertAnswer(other.canClear(), False)

  def test_can_count(self) -> None:
    """What 'canCount' answers."""
    one, other = self.one, self.other
    #  bool QQmlListReference::canCount() const
    self.assertAnswer(one.canCount(), False)
    self.assertAnswer(other.canCount(), False)

  def test_can_replace(self) -> None:
    """What 'canReplace' answers."""
    one, other = self.one, self.other
    #  bool QQmlListReference::canReplace() const
    self.assertAnswer(one.canReplace(), False)
    self.assertAnswer(other.canReplace(), False)

  def test_can_remove_last(self) -> None:
    """What 'canRemoveLast' answers."""
    one, other = self.one, self.other
    #  bool QQmlListReference::canRemoveLast() const
    self.assertAnswer(one.canRemoveLast(), False)
    self.assertAnswer(other.canRemoveLast(), False)

  def test_is_manipulable(self) -> None:
    """What 'isManipulable' answers."""
    one, other = self.one, self.other
    #  bool QQmlListReference::isManipulable() const
    self.assertAnswer(one.isManipulable(), False)
    self.assertAnswer(other.isManipulable(), False)

  def test_is_readable(self) -> None:
    """What 'isReadable' answers."""
    one, other = self.one, self.other
    #  bool QQmlListReference::isReadable() const
    self.assertAnswer(one.isReadable(), False)
    self.assertAnswer(other.isReadable(), False)

  def test_append(self) -> None:
    """What 'append' answers."""
    one, other = self.one, self.other
    #  bool QQmlListReference::append(QObject *a0) const
    a0 = QObject()
    self.assertAnswer(one.append(a0), False)
    a02 = QObject()
    self.assertAnswer(other.append(a02), False)
    a03 = QObject()
    self.assertAnswer(one.append(a03), False)
    a04 = QObject()
    self.assertAnswer(other.append(a04), False)

  def test_at(self) -> None:
    """What 'at' answers."""
    one, other = self.one, self.other
    #  QObject *QQmlListReference::at(qsizetype a0) const
    self.assertIsNone(one.at(2))
    self.assertIsNone(other.at(3))

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  bool QQmlListReference::clear() const
    self.assertAnswer(one.clear(), False)
    self.assertAnswer(other.clear(), False)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  qsizetype QQmlListReference::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other = self.one, self.other
    #  qsizetype QQmlListReference::size() const
    self.assertAnswer(one.size(), 0)
    self.assertAnswer(other.size(), 0)

  def test_replace(self) -> None:
    """What 'replace' answers."""
    one, other = self.one, self.other
    #  bool QQmlListReference::replace(qsizetype a0, QObject *a1) const
    a1 = QObject()
    self.assertAnswer(one.replace(2, a1), False)
    a12 = QObject()
    self.assertAnswer(other.replace(3, a12), False)
    a13 = QObject()
    self.assertAnswer(one.replace(5, a13), False)
    a14 = QObject()
    self.assertAnswer(other.replace(7, a14), False)

  def test_remove_last(self) -> None:
    """What 'removeLast' answers."""
    one, other = self.one, self.other
    #  bool QQmlListReference::removeLast() const
    self.assertAnswer(one.removeLast(), False)
    self.assertAnswer(other.removeLast(), False)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QQmlListReference::operator==(const QQmlListReference &other)
    #      const
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QQmlListReference(QObject(), 'Hello World', QQmlEngine()),
        True)

  def test_made(self) -> None:
    """What a new QQmlListReference answers."""
    one, other = self.one, self.other
    #  QQmlListReference::QQmlListReference()
    made = QQmlListReference()
    #  QQmlListReference::QQmlListReference(const QVariant &variant,
    #      QQmlEngine *engine)
    engine5 = QQmlEngine()
    made = QQmlListReference(QVariant(5), engine5)
    engine6 = QQmlEngine()
    made = QQmlListReference(QVariant('12'), engine6)
    #  QQmlListReference::QQmlListReference(QObject *o, const char *property,
    #      QQmlEngine *engine)
    o5 = QObject()
    engine7 = QQmlEngine()
    made = QQmlListReference(o5, 'Hello World', engine7)
    o6 = QObject()
    engine8 = QQmlEngine()
    made = QQmlListReference(o6, 'abcdefgh', engine8)
    #  QQmlListReference::QQmlListReference(const QVariant &variant)
    made = QQmlListReference(QVariant(5))
    made = QQmlListReference(QVariant('12'))
    #  QQmlListReference::QQmlListReference(QObject *o, const char *property)
    o7 = QObject()
    made = QQmlListReference(o7, 'Hello World')
    o8 = QObject()
    made = QQmlListReference(o8, 'abcdefgh')
    #  QQmlListReference::QQmlListReference(const QQmlListReference &a0)
    made = QQmlListReference(other)
    made = QQmlListReference(one)
