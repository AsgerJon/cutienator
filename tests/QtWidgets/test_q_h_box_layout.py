"""
TestQHBoxLayout asks each function of QHBoxLayout what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMargins, QRect, QSize
from cutienator.QtWidgets import QApplication, QHBoxLayout, QWidget

from tests.charon_test import CharonTest


class TestQHBoxLayout(CharonTest):
  """The functions of QHBoxLayout."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QHBoxLayout()
    self.other = QHBoxLayout()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QHBoxLayout::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QHBoxLayout.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QHBoxLayout.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QHBoxLayout.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QHBoxLayout.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QHBoxLayout::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_made(self) -> None:
    """What a new QHBoxLayout answers."""
    #  QHBoxLayout::QHBoxLayout()
    made = QHBoxLayout()
    #  QHBoxLayout::QHBoxLayout(QWidget *parent)
    parent3 = QWidget()
    made = QHBoxLayout(parent3)
    self.assertAnswer(made.spacing(), 6)
    self.assertAnswer(made.sizeHint(), QSize(22, 22))
    self.assertAnswer(made.minimumSize(), QSize(22, 22))
    self.assertAnswer(made.maximumSize(), QSize(22, 524287))
    self.assertAnswer(made.contentsMargins(), QMargins(11, 11, 11, 11))
    self.assertAnswer(made.contentsRect(), QRect(11, 11, -22, -22))
    self.assertAnswer(made.totalMinimumSize(), QSize(22, 22))
    self.assertAnswer(made.totalMaximumSize(), QSize(22, 524287))
    self.assertAnswer(made.totalSizeHint(), QSize(22, 22))
    parent4 = QWidget()
    made = QHBoxLayout(parent4)
    self.assertAnswer(made.spacing(), 6)
    self.assertAnswer(made.sizeHint(), QSize(22, 22))
    self.assertAnswer(made.minimumSize(), QSize(22, 22))
    self.assertAnswer(made.maximumSize(), QSize(22, 524287))
    self.assertAnswer(made.contentsMargins(), QMargins(11, 11, 11, 11))
    self.assertAnswer(made.contentsRect(), QRect(11, 11, -22, -22))
    self.assertAnswer(made.totalMinimumSize(), QSize(22, 22))
    self.assertAnswer(made.totalMaximumSize(), QSize(22, 524287))
    self.assertAnswer(made.totalSizeHint(), QSize(22, 22))
