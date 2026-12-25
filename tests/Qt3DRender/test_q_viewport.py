"""
TestQViewport asks each function of QViewport what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QViewport
from cutienator.QtCore import QRectF
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQViewport(CharonTest):
  """The functions of QViewport."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QViewport()
    self.other = QViewport()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QViewport::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QViewport.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QViewport.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QViewport.tr('Hello World'), 'Hello World')
    self.assertAnswer(QViewport.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QViewport::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_normalized_rect(self) -> None:
    """What 'normalizedRect' answers."""
    one, other = self.one, self.other
    #  QRectF Qt3DRender::QViewport::normalizedRect() const
    self.assertAnswer(one.normalizedRect(), QRectF(0.0, 0.0, 1.0, 1.0))
    self.assertAnswer(other.normalizedRect(), QRectF(0.0, 0.0, 1.0, 1.0))

  def test_gamma(self) -> None:
    """What 'gamma' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QViewport::gamma() const
    self.assertAnswer(one.gamma(), 2.200000047683716)
    self.assertAnswer(other.gamma(), 2.200000047683716)

  def test_set_normalized_rect(self) -> None:
    """What 'setNormalizedRect' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QViewport::setNormalizedRect(const QRectF
    #      &normalizedRect)
    one.setNormalizedRect(QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.normalizedRect(), QRectF(1.5, 2.0, 40.0, 30.5))
    other.setNormalizedRect(QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(
        other.normalizedRect(), QRectF(-5.25, 10.0, 25.0, 15.0))

  def test_set_gamma(self) -> None:
    """What 'setGamma' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QViewport::setGamma(float gamma)
    one.setGamma(1.5)
    self.assertAnswer(one.gamma(), 1.5)
    other.setGamma(0.25)
    self.assertAnswer(other.gamma(), 0.25)

  def test_made(self) -> None:
    """What a new QViewport answers."""
    #  Qt3DRender::QViewport::QViewport(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QViewport(parent)
    parent2 = QNode()
    made = QViewport(parent2)
    made = QViewport()

  def test_normalized_rect_changed(self) -> None:
    """What 'normalizedRectChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QViewport::normalizedRectChanged(const QRectF
    #      &normalizedRect)
    self.assertEmits(
        one.normalizedRectChanged,
        (QRectF(1.5, 2.0, 40.0, 30.5),),
        (QRectF(1.5, 2.0, 40.0, 30.5),))
    self.assertEmits(
        other.normalizedRectChanged,
        (QRectF(-5.25, 10.0, 25.0, 15.0),),
        (QRectF(-5.25, 10.0, 25.0, 15.0),))

  def test_gamma_changed(self) -> None:
    """What 'gammaChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QViewport::gammaChanged(float gamma)
    self.assertEmits(one.gammaChanged, (1.5,), (1.5,))
    self.assertEmits(other.gammaChanged, (0.25,), (0.25,))
