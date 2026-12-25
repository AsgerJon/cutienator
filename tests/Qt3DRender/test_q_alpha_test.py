"""
TestQAlphaTest asks each function of QAlphaTest what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QAlphaTest
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQAlphaTest(CharonTest):
  """The functions of QAlphaTest."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAlphaTest()
    self.other = QAlphaTest()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QAlphaTest::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QAlphaTest.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QAlphaTest.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAlphaTest.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAlphaTest.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QAlphaTest::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_alpha_function(self) -> None:
    """What 'alphaFunction' answers."""
    one, other = self.one, self.other
    #  AlphaFunction Qt3DRender::QAlphaTest::alphaFunction() const
    self.assertAnswer(one.alphaFunction(), QAlphaTest.AlphaFunction.Never)
    self.assertAnswer(other.alphaFunction(), QAlphaTest.AlphaFunction.Never)

  def test_reference_value(self) -> None:
    """What 'referenceValue' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QAlphaTest::referenceValue() const
    self.assertAnswer(one.referenceValue(), 0.0)
    self.assertAnswer(other.referenceValue(), 0.0)

  def test_set_alpha_function(self) -> None:
    """What 'setAlphaFunction' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAlphaTest::setAlphaFunction(AlphaFunction
    #      alphaFunction)
    one.setAlphaFunction(QAlphaTest.AlphaFunction.Never)
    other.setAlphaFunction(QAlphaTest.AlphaFunction.NotEqual)
    self.assertAnswer(
        other.alphaFunction(), QAlphaTest.AlphaFunction.NotEqual)

  def test_set_reference_value(self) -> None:
    """What 'setReferenceValue' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAlphaTest::setReferenceValue(float referenceValue)
    one.setReferenceValue(1.5)
    self.assertAnswer(one.referenceValue(), 1.5)
    other.setReferenceValue(0.25)
    self.assertAnswer(other.referenceValue(), 0.25)

  def test_made(self) -> None:
    """What a new QAlphaTest answers."""
    #  Qt3DRender::QAlphaTest::QAlphaTest(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QAlphaTest(parent)
    parent2 = QNode()
    made = QAlphaTest(parent2)
    made = QAlphaTest()

  def test_alpha_function_changed(self) -> None:
    """What 'alphaFunctionChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAlphaTest::alphaFunctionChanged(AlphaFunction
    #      alphaFunction)
    self.assertEmits(
        one.alphaFunctionChanged,
        (QAlphaTest.AlphaFunction.Never,),
        (QAlphaTest.AlphaFunction.Never,))
    self.assertEmits(
        other.alphaFunctionChanged,
        (QAlphaTest.AlphaFunction.NotEqual,),
        (QAlphaTest.AlphaFunction.NotEqual,))

  def test_reference_value_changed(self) -> None:
    """What 'referenceValueChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAlphaTest::referenceValueChanged(float
    #      referenceValue)
    self.assertEmits(one.referenceValueChanged, (1.5,), (1.5,))
    self.assertEmits(other.referenceValueChanged, (0.25,), (0.25,))
