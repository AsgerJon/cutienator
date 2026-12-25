"""
TestQPolygonOffset asks each function of QPolygonOffset what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QPolygonOffset
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQPolygonOffset(CharonTest):
  """The functions of QPolygonOffset."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPolygonOffset()
    self.other = QPolygonOffset()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QPolygonOffset::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QPolygonOffset.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QPolygonOffset.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QPolygonOffset.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPolygonOffset.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QPolygonOffset::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_scale_factor(self) -> None:
    """What 'scaleFactor' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QPolygonOffset::scaleFactor() const
    self.assertAnswer(one.scaleFactor(), 0.0)
    self.assertAnswer(other.scaleFactor(), 0.0)

  def test_depth_steps(self) -> None:
    """What 'depthSteps' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QPolygonOffset::depthSteps() const
    self.assertAnswer(one.depthSteps(), 0.0)
    self.assertAnswer(other.depthSteps(), 0.0)

  def test_set_scale_factor(self) -> None:
    """What 'setScaleFactor' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QPolygonOffset::setScaleFactor(float scaleFactor)
    one.setScaleFactor(1.5)
    self.assertAnswer(one.scaleFactor(), 1.5)
    other.setScaleFactor(0.25)
    self.assertAnswer(other.scaleFactor(), 0.25)

  def test_set_depth_steps(self) -> None:
    """What 'setDepthSteps' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QPolygonOffset::setDepthSteps(float depthSteps)
    one.setDepthSteps(1.5)
    self.assertAnswer(one.depthSteps(), 1.5)
    other.setDepthSteps(0.25)
    self.assertAnswer(other.depthSteps(), 0.25)

  def test_made(self) -> None:
    """What a new QPolygonOffset answers."""
    #  Qt3DRender::QPolygonOffset::QPolygonOffset(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QPolygonOffset(parent)
    parent2 = QNode()
    made = QPolygonOffset(parent2)
    made = QPolygonOffset()

  def test_scale_factor_changed(self) -> None:
    """What 'scaleFactorChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QPolygonOffset::scaleFactorChanged(float scaleFactor)
    self.assertEmits(one.scaleFactorChanged, (1.5,), (1.5,))
    self.assertEmits(other.scaleFactorChanged, (0.25,), (0.25,))

  def test_depth_steps_changed(self) -> None:
    """What 'depthStepsChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QPolygonOffset::depthStepsChanged(float depthSteps)
    self.assertEmits(one.depthStepsChanged, (1.5,), (1.5,))
    self.assertEmits(other.depthStepsChanged, (0.25,), (0.25,))
