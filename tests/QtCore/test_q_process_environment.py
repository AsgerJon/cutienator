"""
TestQProcessEnvironment asks each function of QProcessEnvironment what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QProcessEnvironment, QStringList

from tests.charon_test import CharonTest


class TestQProcessEnvironment(CharonTest):
  """The functions of QProcessEnvironment."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QProcessEnvironment()
    self.other = QProcessEnvironment()

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QProcessEnvironment::isEmpty() const
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(other.isEmpty(), True)

  def test_inherits_from_parent(self) -> None:
    """What 'inheritsFromParent' answers."""
    one, other = self.one, self.other
    #  bool QProcessEnvironment::inheritsFromParent() const
    self.assertAnswer(one.inheritsFromParent(), False)
    self.assertAnswer(other.inheritsFromParent(), False)

  def test_contains(self) -> None:
    """What 'contains' answers."""
    one, other = self.one, self.other
    #  bool QProcessEnvironment::contains(const QString &name) const
    self.assertAnswer(one.contains('Hello World'), False)
    self.assertAnswer(other.contains('abcdefgh'), False)
    self.assertAnswer(one.contains('x=1; y=2'), False)
    self.assertAnswer(other.contains('Hello World'), False)

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QString QProcessEnvironment::value(const QString &name, const QString
    #      &defaultValue) const
    self.assertAnswer(one.value('Hello World', 'abcdefgh'), 'abcdefgh')
    self.assertAnswer(other.value('abcdefgh', 'x=1; y=2'), 'x=1; y=2')
    self.assertAnswer(one.value('Hello World'), '')

  def test_to_string_list(self) -> None:
    """What 'toStringList' answers."""
    one, other = self.one, self.other
    #  QStringList QProcessEnvironment::toStringList() const
    self.assertAnswer(one.toStringList(), QStringList([]))
    self.assertAnswer(other.toStringList(), QStringList([]))

  def test_keys(self) -> None:
    """What 'keys' answers."""
    one, other = self.one, self.other
    #  QStringList QProcessEnvironment::keys() const
    self.assertAnswer(one.keys(), QStringList([]))
    self.assertAnswer(other.keys(), QStringList([]))

  def test_made(self) -> None:
    """What a new QProcessEnvironment answers."""
    one, other = self.one, self.other
    #  QProcessEnvironment::QProcessEnvironment()
    made = QProcessEnvironment()
    #  QProcessEnvironment::QProcessEnvironment(Initialization a0)
    made = QProcessEnvironment(QProcessEnvironment.Initialization(3))
    made = QProcessEnvironment(QProcessEnvironment.Initialization(5))
    #  QProcessEnvironment::QProcessEnvironment(const QProcessEnvironment
    #      &other)
    made = QProcessEnvironment(other)
    made = QProcessEnvironment(one)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QProcessEnvironment::clear()
    one.clear()
    other.clear()

  def test_insert(self) -> None:
    """What 'insert' answers."""
    one, other = self.one, self.other
    #  void QProcessEnvironment::insert(const QString &name, const QString
    #      &value)
    one.insert('Hello World', 'abcdefgh')
    other.insert('abcdefgh', 'x=1; y=2')
    #  void QProcessEnvironment::insert(const QProcessEnvironment &e)
    one.insert(other)
    other.insert(one)

  def test_remove(self) -> None:
    """What 'remove' answers."""
    one, other = self.one, self.other
    #  void QProcessEnvironment::remove(const QString &name)
    one.remove('Hello World')
    other.remove('abcdefgh')
