"""
TestQStencilTestArguments asks each function of QStencilTestArguments what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DRender import QStencilTest, QStencilTestArguments
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQStencilTestArguments(CharonTest):
  """The functions of QStencilTestArguments."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    oneHolder = self.oneHolder = QStencilTest()
    otherHolder = self.otherHolder = QStencilTest()
    self.one = oneHolder.front()
    self.other = otherHolder.front()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QStencilTestArguments::tr(const char *s, const
    #      char *c, int n)
    self.assertAnswer(
        QStencilTestArguments.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QStencilTestArguments.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QStencilTestArguments.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QStencilTestArguments.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QStencilTestArguments::metaObject()
    #      const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_comparison_mask(self) -> None:
    """What 'comparisonMask' answers."""
    one, other = self.one, self.other
    #  uint Qt3DRender::QStencilTestArguments::comparisonMask() const
    self.assertAnswer(one.comparisonMask(), 0)
    self.assertAnswer(other.comparisonMask(), 0)

  def test_reference_value(self) -> None:
    """What 'referenceValue' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QStencilTestArguments::referenceValue() const
    self.assertAnswer(one.referenceValue(), 0)
    self.assertAnswer(other.referenceValue(), 0)

  def test_stencil_function(self) -> None:
    """What 'stencilFunction' answers."""
    one, other = self.one, self.other
    #  StencilFunction Qt3DRender::QStencilTestArguments::stencilFunction()
    #      const
    self.assertAnswer(
        one.stencilFunction(), QStencilTestArguments.StencilFunction.Never)
    self.assertAnswer(
        other.stencilFunction(), QStencilTestArguments.StencilFunction.Never)

  def test_face_mode(self) -> None:
    """What 'faceMode' answers."""
    one, other = self.one, self.other
    #  StencilFaceMode Qt3DRender::QStencilTestArguments::faceMode() const
    self.assertAnswer(
        one.faceMode(), QStencilTestArguments.StencilFaceMode.Front)
    self.assertAnswer(
        other.faceMode(), QStencilTestArguments.StencilFaceMode.Front)

  def test_set_comparison_mask(self) -> None:
    """What 'setComparisonMask' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QStencilTestArguments::setComparisonMask(uint
    #      comparisonMask)
    one.setComparisonMask(2)
    self.assertAnswer(one.comparisonMask(), 2)
    other.setComparisonMask(3)
    self.assertAnswer(other.comparisonMask(), 3)

  def test_set_reference_value(self) -> None:
    """What 'setReferenceValue' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QStencilTestArguments::setReferenceValue(int
    #      referenceValue)
    one.setReferenceValue(2)
    self.assertAnswer(one.referenceValue(), 2)
    other.setReferenceValue(3)
    self.assertAnswer(other.referenceValue(), 3)

  def test_set_stencil_function(self) -> None:
    """What 'setStencilFunction' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QStencilTestArguments::setStencilFunction(
    #      StencilFunction stencilFunction)
    one.setStencilFunction(QStencilTestArguments.StencilFunction.Never)
    other.setStencilFunction(QStencilTestArguments.StencilFunction.NotEqual)
    self.assertAnswer(
        other.stencilFunction(),
        QStencilTestArguments.StencilFunction.NotEqual)

  def test_comparison_mask_changed(self) -> None:
    """What 'comparisonMaskChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QStencilTestArguments::comparisonMaskChanged(uint
    #      comparisonMask)
    self.assertEmits(one.comparisonMaskChanged, (2,), (2,))
    self.assertEmits(other.comparisonMaskChanged, (3,), (3,))

  def test_stencil_function_changed(self) -> None:
    """What 'stencilFunctionChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QStencilTestArguments::stencilFunctionChanged(
    #      StencilFunction stencilFunction)
    self.assertEmits(
        one.stencilFunctionChanged,
        (QStencilTestArguments.StencilFunction.Never,),
        (QStencilTestArguments.StencilFunction.Never,))
    self.assertEmits(
        other.stencilFunctionChanged,
        (QStencilTestArguments.StencilFunction.NotEqual,),
        (QStencilTestArguments.StencilFunction.NotEqual,))

  def test_reference_value_changed(self) -> None:
    """What 'referenceValueChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QStencilTestArguments::referenceValueChanged(int
    #      referenceValue)
    self.assertEmits(one.referenceValueChanged, (2,), (2,))
    self.assertEmits(other.referenceValueChanged, (3,), (3,))

  def test_face_mode_changed(self) -> None:
    """What 'faceModeChanged' answers."""
    one, other = self.one, self.other
    #  void
    #      Qt3DRender::QStencilTestArguments::faceModeChanged(StencilFaceMode
    #      faceMode)
    self.assertEmits(
        one.faceModeChanged,
        (QStencilTestArguments.StencilFaceMode.Front,),
        (QStencilTestArguments.StencilFaceMode.Front,))
    self.assertEmits(
        other.faceModeChanged,
        (QStencilTestArguments.StencilFaceMode.FrontAndBack,),
        (QStencilTestArguments.StencilFaceMode.FrontAndBack,))
