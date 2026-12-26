"""
TestQAbstractFileIconProvider asks each function of QAbstractFileIconProvider
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QFileInfo
from cutienator.QtGui import QAbstractFileIconProvider, QGuiApplication

from tests.charon_test import CharonTest


class TestQAbstractFileIconProvider(CharonTest):
  """The functions of QAbstractFileIconProvider."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAbstractFileIconProvider()
    self.other = QAbstractFileIconProvider()

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  QString QAbstractFileIconProvider::type(const QFileInfo &a0) const
    self.assertAnswer(one.type(QFileInfo('a/b.txt')), 'Unknown')
    self.assertAnswer(other.type(QFileInfo('c.tar.gz')), 'Unknown')

  def test_options(self) -> None:
    """What 'options' answers."""
    one, other = self.one, self.other
    #  Options QAbstractFileIconProvider::options() const
    self.assertAnswer(one.options(), QAbstractFileIconProvider.Options(0))
    self.assertAnswer(other.options(), QAbstractFileIconProvider.Options(0))

  def test_set_options(self) -> None:
    """What 'setOptions' answers."""
    one, other = self.one, self.other
    #  void QAbstractFileIconProvider::setOptions(Options a0)
    one.setOptions(
        QAbstractFileIconProvider.Options.DontUseCustomDirectoryIcons)
    self.assertAnswer(
        one.options(),
        QAbstractFileIconProvider.Options.DontUseCustomDirectoryIcons)
    other.setOptions(
        QAbstractFileIconProvider.Options.DontUseCustomDirectoryIcons)
    self.assertAnswer(
        other.options(),
        QAbstractFileIconProvider.Options.DontUseCustomDirectoryIcons)

  def test_made(self) -> None:
    """What a new QAbstractFileIconProvider answers."""
    #  QAbstractFileIconProvider::QAbstractFileIconProvider()
    made = QAbstractFileIconProvider()

class TestQAbstractFileIconProviderOfQt(TestQAbstractFileIconProvider):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
