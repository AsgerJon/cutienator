"""
TestQGraphicsTransform asks each function of QGraphicsTransform what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QMatrix4x4
from cutienator.QtWidgets import QApplication, QGraphicsScale
from cutienator.QtWidgets import QGraphicsTransform

from tests.charon_test import CharonTest


class TestQGraphicsTransform(CharonTest):
  """The functions of QGraphicsTransform."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphicsScale()
    self.other = QGraphicsScale()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QGraphicsTransform::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QGraphicsTransform.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QGraphicsTransform.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QGraphicsTransform.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QGraphicsTransform.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QGraphicsTransform::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_apply_to(self) -> None:
    """What 'applyTo' answers."""
    one, other = self.one, self.other
    #  void QGraphicsTransform::applyTo(QMatrix4x4 *matrix) const
    matrix = QMatrix4x4(
        1.0,
        0.5,
        0.0,
        2.0,
        0.0,
        2.0,
        0.25,
        1.0,
        0.0,
        0.0,
        1.5,
        3.0,
        0.0,
        0.0,
        0.0,
        1.0)
    one.applyTo(matrix)
    self.assertAnswer(
        matrix,
        QMatrix4x4(
            1.0,
            0.5,
            0.0,
            2.0,
            0.0,
            2.0,
            0.25,
            1.0,
            0.0,
            0.0,
            1.5,
            3.0,
            0.0,
            0.0,
            0.0,
            1.0))
    matrix = QMatrix4x4(
        0.5,
        0.0,
        1.0,
        0.0,
        0.0,
        1.0,
        0.0,
        -2.0,
        -1.0,
        0.0,
        0.5,
        4.0,
        0.0,
        0.0,
        0.0,
        1.0)
    other.applyTo(matrix)
    self.assertAnswer(
        matrix,
        QMatrix4x4(
            0.5,
            0.0,
            1.0,
            0.0,
            0.0,
            1.0,
            0.0,
            -2.0,
            -1.0,
            0.0,
            0.5,
            4.0,
            0.0,
            0.0,
            0.0,
            1.0))

  def test_update(self) -> None:
    """What 'update' answers."""
    one, other = self.one, self.other
    #  void QGraphicsTransform::update()
    one.update()
    other.update()

class TestQGraphicsTransformOfQt(TestQGraphicsTransform):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
