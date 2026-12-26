"""
TestQPlaceSupplier asks each function of QPlaceSupplier what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QUrl
from cutienator.QtGui import QGuiApplication
from cutienator.QtLocation import QPlaceIcon, QPlaceSupplier

from tests.charon_test import CharonTest


class TestQPlaceSupplier(CharonTest):
  """The functions of QPlaceSupplier."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPlaceSupplier()
    self.other = QPlaceSupplier()

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QPlaceSupplier::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_supplier_id(self) -> None:
    """What 'supplierId' answers."""
    one, other = self.one, self.other
    #  QString QPlaceSupplier::supplierId() const
    self.assertAnswer(one.supplierId(), '')
    self.assertAnswer(other.supplierId(), '')

  def test_url(self) -> None:
    """What 'url' answers."""
    one, other = self.one, self.other
    #  QUrl QPlaceSupplier::url() const
    self.assertAnswer(one.url(), QUrl())
    self.assertAnswer(other.url(), QUrl())

  def test_icon(self) -> None:
    """What 'icon' answers."""
    one, other = self.one, self.other
    #  QPlaceIcon QPlaceSupplier::icon() const
    given = one.icon()
    self.assertIs(type(given), QPlaceIcon)
    given = other.icon()
    self.assertIs(type(given), QPlaceIcon)

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QPlaceSupplier::isEmpty() const
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(other.isEmpty(), True)

  def test_set_name(self) -> None:
    """What 'setName' answers."""
    one, other = self.one, self.other
    #  void QPlaceSupplier::setName(const QString &data)
    one.setName('Hello World')
    self.assertAnswer(one.name(), 'Hello World')
    self.assertAnswer(one.isEmpty(), False)
    other.setName('abcdefgh')
    self.assertAnswer(other.name(), 'abcdefgh')
    self.assertAnswer(other.isEmpty(), False)

  def test_set_supplier_id(self) -> None:
    """What 'setSupplierId' answers."""
    one, other = self.one, self.other
    #  void QPlaceSupplier::setSupplierId(const QString &identifier)
    one.setSupplierId('Hello World')
    self.assertAnswer(one.supplierId(), 'Hello World')
    self.assertAnswer(one.isEmpty(), False)
    other.setSupplierId('abcdefgh')
    self.assertAnswer(other.supplierId(), 'abcdefgh')
    self.assertAnswer(other.isEmpty(), False)

  def test_set_url(self) -> None:
    """What 'setUrl' answers."""
    one, other = self.one, self.other
    #  void QPlaceSupplier::setUrl(const QUrl &data)
    one.setUrl(QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        one.url(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(one.isEmpty(), False)
    other.setUrl(QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(other.url(), QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(other.isEmpty(), False)

  def test_set_icon(self) -> None:
    """What 'setIcon' answers."""
    one, other = self.one, self.other
    #  void QPlaceSupplier::setIcon(const QPlaceIcon &icon)
    one.setIcon(QPlaceIcon())
    other.setIcon(QPlaceIcon())

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QPlaceSupplier &lhs, const QPlaceSupplier &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QPlaceSupplier(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QPlaceSupplier &lhs, const QPlaceSupplier &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QPlaceSupplier(), False)

  def test_made(self) -> None:
    """What a new QPlaceSupplier answers."""
    one, other = self.one, self.other
    #  QPlaceSupplier::QPlaceSupplier()
    made = QPlaceSupplier()
    #  QPlaceSupplier::QPlaceSupplier(const QPlaceSupplier &other)
    made = QPlaceSupplier(other)
    made = QPlaceSupplier(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QPlaceSupplier::swap(QPlaceSupplier &other)
    one.swap(other)
    other.swap(one)
