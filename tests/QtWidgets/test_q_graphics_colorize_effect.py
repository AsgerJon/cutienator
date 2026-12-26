"""
TestQGraphicsColorizeEffect asks each function of QGraphicsColorizeEffect
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QColor, QPainter, QPixmap
from cutienator.QtWidgets import QApplication, QGraphicsColorizeEffect

from tests.charon_test import CharonTest


class TestQGraphicsColorizeEffect(CharonTest):
  """The functions of QGraphicsColorizeEffect."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphicsColorizeEffect()
    self.other = QGraphicsColorizeEffect()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QGraphicsColorizeEffect::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QGraphicsColorizeEffect.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QGraphicsColorizeEffect.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QGraphicsColorizeEffect.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QGraphicsColorizeEffect.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QGraphicsColorizeEffect::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_color(self) -> None:
    """What 'color' answers."""
    one, other = self.one, self.other
    #  QColor QGraphicsColorizeEffect::color() const
    self.assertAnswer(one.color(), QColor(0, 0, 192, 255))
    self.assertAnswer(other.color(), QColor(0, 0, 192, 255))

  def test_strength(self) -> None:
    """What 'strength' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsColorizeEffect::strength() const
    self.assertAnswer(one.strength(), 1.0)
    self.assertAnswer(other.strength(), 1.0)

  def test_set_color(self) -> None:
    """What 'setColor' answers."""
    one, other = self.one, self.other
    #  void QGraphicsColorizeEffect::setColor(const QColor &c)
    one.setColor(QColor(12, 34, 56))
    self.assertAnswer(one.color(), QColor(12, 34, 56, 255))
    other.setColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.color(), QColor(200, 100, 50, 128))

  def test_set_strength(self) -> None:
    """What 'setStrength' answers."""
    one, other = self.one, self.other
    #  void QGraphicsColorizeEffect::setStrength(qreal strength)
    one.setStrength(1.5)
    other.setStrength(0.25)
    self.assertAnswer(other.strength(), 0.25)

  def test_made(self) -> None:
    """What a new QGraphicsColorizeEffect answers."""
    #  QGraphicsColorizeEffect::QGraphicsColorizeEffect(QObject *parent)
    parent = QObject()
    made = QGraphicsColorizeEffect(parent)
    parent2 = QObject()
    made = QGraphicsColorizeEffect(parent2)
    made = QGraphicsColorizeEffect()

  def test_color_changed(self) -> None:
    """What 'colorChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphicsColorizeEffect::colorChanged(const QColor &color)
    self.assertEmits(
        one.colorChanged, (QColor(12, 34, 56),), (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.colorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_strength_changed(self) -> None:
    """What 'strengthChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphicsColorizeEffect::strengthChanged(qreal strength)
    self.assertEmits(one.strengthChanged, (1.5,), (1.5,))
    self.assertEmits(other.strengthChanged, (0.25,), (0.25,))

  def test_draw(self) -> None:
    """What 'draw' answers."""
    one, other = self.one, self.other
    #  void QGraphicsColorizeEffect::draw(QPainter *painter)
    painter = QPainter(QPixmap(40, 30))
    one.draw(painter)
    painter2 = QPainter(QPixmap(40, 30))
    other.draw(painter2)

class TestQGraphicsColorizeEffectOfQt(TestQGraphicsColorizeEffect):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
