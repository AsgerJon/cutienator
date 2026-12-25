"""
TestQDepthTest asks each function of QDepthTest what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QDepthTest
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQDepthTest(CharonTest):
  """The functions of QDepthTest."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDepthTest()
    self.other = QDepthTest()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QDepthTest::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QDepthTest.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QDepthTest.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QDepthTest.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QDepthTest.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QDepthTest::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_depth_function(self) -> None:
    """What 'depthFunction' answers."""
    one, other = self.one, self.other
    #  DepthFunction Qt3DRender::QDepthTest::depthFunction() const
    self.assertAnswer(one.depthFunction(), QDepthTest.DepthFunction.Never)
    self.assertAnswer(other.depthFunction(), QDepthTest.DepthFunction.Never)

  def test_set_depth_function(self) -> None:
    """What 'setDepthFunction' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QDepthTest::setDepthFunction(DepthFunction
    #      depthFunction)
    one.setDepthFunction(QDepthTest.DepthFunction.Never)
    other.setDepthFunction(QDepthTest.DepthFunction.NotEqual)
    self.assertAnswer(
        other.depthFunction(), QDepthTest.DepthFunction.NotEqual)

  def test_made(self) -> None:
    """What a new QDepthTest answers."""
    #  Qt3DRender::QDepthTest::QDepthTest(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QDepthTest(parent)
    parent2 = QNode()
    made = QDepthTest(parent2)
    made = QDepthTest()

  def test_depth_function_changed(self) -> None:
    """What 'depthFunctionChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QDepthTest::depthFunctionChanged(DepthFunction
    #      depthFunction)
    self.assertEmits(
        one.depthFunctionChanged,
        (QDepthTest.DepthFunction.Never,),
        (QDepthTest.DepthFunction.Never,))
    self.assertEmits(
        other.depthFunctionChanged,
        (QDepthTest.DepthFunction.NotEqual,),
        (QDepthTest.DepthFunction.NotEqual,))
