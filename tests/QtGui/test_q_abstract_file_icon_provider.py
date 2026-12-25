"""
TestQAbstractFileIconProvider asks each function of QAbstractFileIconProvider
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QAbstractFileIconProvider, QGuiApplication

from tests.charon_test import CharonTest


class TestQAbstractFileIconProvider(CharonTest):
  """The functions of QAbstractFileIconProvider."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAbstractFileIconProvider()
    self.other = QAbstractFileIconProvider()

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
