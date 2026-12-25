"""
TestQVBoxLayout asks each function of QVBoxLayout what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMargins, QRect, QSize
from cutienator.QtWidgets import QApplication, QVBoxLayout, QWidget

from tests.charon_test import CharonTest


class TestQVBoxLayout(CharonTest):
  """The functions of QVBoxLayout."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QVBoxLayout()
    self.other = QVBoxLayout()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QVBoxLayout::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QVBoxLayout.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QVBoxLayout.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QVBoxLayout.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QVBoxLayout.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QVBoxLayout::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_made(self) -> None:
    """What a new QVBoxLayout answers."""
    #  QVBoxLayout::QVBoxLayout()
    made = QVBoxLayout()
    #  QVBoxLayout::QVBoxLayout(QWidget *parent)
    parent3 = QWidget()
    made = QVBoxLayout(parent3)
    self.assertAnswer(made.spacing(), 6)
    self.assertAnswer(made.sizeHint(), QSize(22, 22))
    self.assertAnswer(made.minimumSize(), QSize(22, 22))
    self.assertAnswer(made.maximumSize(), QSize(524287, 22))
    self.assertAnswer(made.contentsMargins(), QMargins(11, 11, 11, 11))
    self.assertAnswer(made.contentsRect(), QRect(11, 11, -22, -22))
    self.assertAnswer(made.totalMinimumSize(), QSize(22, 22))
    self.assertAnswer(made.totalMaximumSize(), QSize(524287, 22))
    self.assertAnswer(made.totalSizeHint(), QSize(22, 22))
    parent4 = QWidget()
    made = QVBoxLayout(parent4)
    self.assertAnswer(made.spacing(), 6)
    self.assertAnswer(made.sizeHint(), QSize(22, 22))
    self.assertAnswer(made.minimumSize(), QSize(22, 22))
    self.assertAnswer(made.maximumSize(), QSize(524287, 22))
    self.assertAnswer(made.contentsMargins(), QMargins(11, 11, 11, 11))
    self.assertAnswer(made.contentsRect(), QRect(11, 11, -22, -22))
    self.assertAnswer(made.totalMinimumSize(), QSize(22, 22))
    self.assertAnswer(made.totalMaximumSize(), QSize(524287, 22))
    self.assertAnswer(made.totalSizeHint(), QSize(22, 22))
