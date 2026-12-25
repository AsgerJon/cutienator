"""
TestQCommonStyle asks each function of QCommonStyle what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtWidgets import QApplication, QCommonStyle, QWidget

from tests.charon_test import CharonTest


class TestQCommonStyle(CharonTest):
  """The functions of QCommonStyle."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCommonStyle()
    self.other = QCommonStyle()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QCommonStyle::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QCommonStyle.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QCommonStyle.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QCommonStyle.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QCommonStyle.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QCommonStyle::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_made(self) -> None:
    """What a new QCommonStyle answers."""
    #  QCommonStyle::QCommonStyle()
    made = QCommonStyle()

  def test_polish(self) -> None:
    """What 'polish' answers."""
    one, other = self.one, self.other
    #  void QCommonStyle::polish(QWidget *widget)
    widget = QWidget()
    one.polish(widget)
    widget2 = QWidget()
    other.polish(widget2)

  def test_unpolish(self) -> None:
    """What 'unpolish' answers."""
    one, other = self.one, self.other
    #  void QCommonStyle::unpolish(QWidget *widget)
    widget = QWidget()
    one.unpolish(widget)
    widget2 = QWidget()
    other.unpolish(widget2)
