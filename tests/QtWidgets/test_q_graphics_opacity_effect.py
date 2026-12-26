"""
TestQGraphicsOpacityEffect asks each function of QGraphicsOpacityEffect what
Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, Qt
from cutienator.QtGui import QBrush, QColor, QPainter, QPixmap
from cutienator.QtWidgets import QApplication, QGraphicsOpacityEffect

from tests.charon_test import CharonTest


class TestQGraphicsOpacityEffect(CharonTest):
  """The functions of QGraphicsOpacityEffect."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphicsOpacityEffect()
    self.other = QGraphicsOpacityEffect()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QGraphicsOpacityEffect::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QGraphicsOpacityEffect.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QGraphicsOpacityEffect.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QGraphicsOpacityEffect.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QGraphicsOpacityEffect.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QGraphicsOpacityEffect::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_opacity(self) -> None:
    """What 'opacity' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsOpacityEffect::opacity() const
    self.assertAnswer(one.opacity(), 0.7)
    self.assertAnswer(other.opacity(), 0.7)

  def test_opacity_mask(self) -> None:
    """What 'opacityMask' answers."""
    one, other = self.one, self.other
    #  QBrush QGraphicsOpacityEffect::opacityMask() const
    self.assertAnswer(
        one.opacityMask(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        other.opacityMask(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))

  def test_set_opacity(self) -> None:
    """What 'setOpacity' answers."""
    one, other = self.one, self.other
    #  void QGraphicsOpacityEffect::setOpacity(qreal opacity)
    one.setOpacity(1.5)
    self.assertAnswer(one.opacity(), 1.0)
    other.setOpacity(0.25)
    self.assertAnswer(other.opacity(), 0.25)

  def test_set_opacity_mask(self) -> None:
    """What 'setOpacityMask' answers."""
    one, other = self.one, self.other
    #  void QGraphicsOpacityEffect::setOpacityMask(const QBrush &mask)
    one.setOpacityMask(QBrush(QColor(12, 34, 56)))
    self.assertAnswer(
        one.opacityMask(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    other.setOpacityMask(
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    self.assertAnswer(
        other.opacityMask(),
        QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))

  def test_made(self) -> None:
    """What a new QGraphicsOpacityEffect answers."""
    #  QGraphicsOpacityEffect::QGraphicsOpacityEffect(QObject *parent)
    parent = QObject()
    made = QGraphicsOpacityEffect(parent)
    parent2 = QObject()
    made = QGraphicsOpacityEffect(parent2)
    made = QGraphicsOpacityEffect()

  def test_opacity_changed(self) -> None:
    """What 'opacityChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphicsOpacityEffect::opacityChanged(qreal opacity)
    self.assertEmits(one.opacityChanged, (1.5,), (1.5,))
    self.assertEmits(other.opacityChanged, (0.25,), (0.25,))

  def test_opacity_mask_changed(self) -> None:
    """What 'opacityMaskChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphicsOpacityEffect::opacityMaskChanged(const QBrush &mask)
    self.assertEmits(
        one.opacityMaskChanged,
        (QBrush(QColor(12, 34, 56)),),
        (QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),))
    self.assertEmits(
        other.opacityMaskChanged,
        (QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern),),
        (QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)),))

  def test_draw(self) -> None:
    """What 'draw' answers."""
    one, other = self.one, self.other
    #  void QGraphicsOpacityEffect::draw(QPainter *painter)
    painter = QPainter(QPixmap(40, 30))
    one.draw(painter)
    painter2 = QPainter(QPixmap(40, 30))
    other.draw(painter2)

class TestQGraphicsOpacityEffectOfQt(TestQGraphicsOpacityEffect):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
