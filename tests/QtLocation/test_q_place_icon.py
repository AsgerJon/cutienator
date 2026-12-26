"""
TestQPlaceIcon asks each function of QPlaceIcon what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMap, QSize, QUrl, QVariant
from cutienator.QtGui import QGuiApplication
from cutienator.QtLocation import QPlaceIcon

from tests.charon_test import CharonTest


class TestQPlaceIcon(CharonTest):
  """The functions of QPlaceIcon."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPlaceIcon()
    self.other = QPlaceIcon()

  def test_url(self) -> None:
    """What 'url' answers."""
    one, other = self.one, self.other
    #  QUrl QPlaceIcon::url(const QSize &size) const
    self.assertAnswer(one.url(QSize(30, 20)), QUrl())
    self.assertAnswer(other.url(QSize(7, 45)), QUrl())
    self.assertAnswer(one.url(), QUrl())

  def test_manager(self) -> None:
    """What 'manager' answers."""
    one, other = self.one, self.other
    #  QPlaceManager *QPlaceIcon::manager() const
    self.assertIsNone(one.manager())
    self.assertIsNone(other.manager())

  def test_parameters(self) -> None:
    """What 'parameters' answers."""
    one, other = self.one, self.other
    #  QVariantMap QPlaceIcon::parameters() const
    self.assertAnswer(one.parameters(), QMap[str, QVariant]({}))
    self.assertAnswer(other.parameters(), QMap[str, QVariant]({}))

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QPlaceIcon::isEmpty() const
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(other.isEmpty(), True)

  def test_set_parameters(self) -> None:
    """What 'setParameters' answers."""
    one, other = self.one, self.other
    #  void QPlaceIcon::setParameters(const QVariantMap &parameters)
    one.setParameters(
        QMap[str, QVariant](
            {'Hello World': QVariant(5), 'abcdefgh': QVariant('12')}))
    self.assertAnswer(
        one.parameters(),
        QMap[str, QVariant](
            {'Hello World': QVariant(5), 'abcdefgh': QVariant('12')}))
    self.assertAnswer(one.isEmpty(), False)
    other.setParameters(
        QMap[str, QVariant](
            {'Hello World': QVariant('12'), 'abcdefgh': QVariant(2.5)}))
    self.assertAnswer(
        other.parameters(),
        QMap[str, QVariant](
            {'Hello World': QVariant('12'), 'abcdefgh': QVariant(2.5)}))
    self.assertAnswer(other.isEmpty(), False)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QPlaceIcon &lhs, const QPlaceIcon &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QPlaceIcon(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QPlaceIcon &lhs, const QPlaceIcon &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QPlaceIcon(), False)

  def test_made(self) -> None:
    """What a new QPlaceIcon answers."""
    one, other = self.one, self.other
    #  QPlaceIcon::QPlaceIcon()
    made = QPlaceIcon()
    #  QPlaceIcon::QPlaceIcon(const QPlaceIcon &other)
    made = QPlaceIcon(other)
    made = QPlaceIcon(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QPlaceIcon::swap(QPlaceIcon &other)
    one.swap(other)
    other.swap(one)
