"""
TestQStencilOperationArguments asks each function of
QStencilOperationArguments what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DRender import QStencilOperation
from cutienator.Qt3DRender import QStencilOperationArguments
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQStencilOperationArguments(CharonTest):
  """The functions of QStencilOperationArguments."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    oneHolder = self.oneHolder = QStencilOperation()
    otherHolder = self.otherHolder = QStencilOperation()
    self.one = oneHolder.front()
    self.other = otherHolder.front()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QStencilOperationArguments::tr(const char *s,
    #      const char *c, int n)
    self.assertAnswer(
        QStencilOperationArguments.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QStencilOperationArguments.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QStencilOperationArguments.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QStencilOperationArguments.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject
    #      *Qt3DRender::QStencilOperationArguments::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_face_mode(self) -> None:
    """What 'faceMode' answers."""
    one, other = self.one, self.other
    #  FaceMode Qt3DRender::QStencilOperationArguments::faceMode() const
    self.assertAnswer(
        one.faceMode(), QStencilOperationArguments.FaceMode.Front)
    self.assertAnswer(
        other.faceMode(), QStencilOperationArguments.FaceMode.Front)

  def test_stencil_test_failure_operation(self) -> None:
    """What 'stencilTestFailureOperation' answers."""
    one, other = self.one, self.other
    #  Operation
    #      Qt3DRender::QStencilOperationArguments::stencilTestFailureOperatio
    #      n() const
    self.assertAnswer(
        one.stencilTestFailureOperation(),
        QStencilOperationArguments.Operation.Keep)
    self.assertAnswer(
        other.stencilTestFailureOperation(),
        QStencilOperationArguments.Operation.Keep)

  def test_depth_test_failure_operation(self) -> None:
    """What 'depthTestFailureOperation' answers."""
    one, other = self.one, self.other
    #  Operation
    #      Qt3DRender::QStencilOperationArguments::depthTestFailureOperation(
    #      ) const
    self.assertAnswer(
        one.depthTestFailureOperation(),
        QStencilOperationArguments.Operation.Keep)
    self.assertAnswer(
        other.depthTestFailureOperation(),
        QStencilOperationArguments.Operation.Keep)

  def test_all_tests_pass_operation(self) -> None:
    """What 'allTestsPassOperation' answers."""
    one, other = self.one, self.other
    #  Operation
    #      Qt3DRender::QStencilOperationArguments::allTestsPassOperation()
    #      const
    self.assertAnswer(
        one.allTestsPassOperation(),
        QStencilOperationArguments.Operation.Keep)
    self.assertAnswer(
        other.allTestsPassOperation(),
        QStencilOperationArguments.Operation.Keep)

  def test_set_stencil_test_failure_operation(self) -> None:
    """What 'setStencilTestFailureOperation' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QStencilOperationArguments::setStencilTestFailureOper
    #      ation(Operation operation)
    one.setStencilTestFailureOperation(
        QStencilOperationArguments.Operation.Keep)
    other.setStencilTestFailureOperation(
        QStencilOperationArguments.Operation.Invert)
    self.assertAnswer(
        other.stencilTestFailureOperation(),
        QStencilOperationArguments.Operation.Invert)

  def test_set_depth_test_failure_operation(self) -> None:
    """What 'setDepthTestFailureOperation' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QStencilOperationArguments::setDepthTestFailureOperat
    #      ion(Operation operation)
    one.setDepthTestFailureOperation(
        QStencilOperationArguments.Operation.Keep)
    other.setDepthTestFailureOperation(
        QStencilOperationArguments.Operation.Invert)
    self.assertAnswer(
        other.depthTestFailureOperation(),
        QStencilOperationArguments.Operation.Invert)

  def test_set_all_tests_pass_operation(self) -> None:
    """What 'setAllTestsPassOperation' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QStencilOperationArguments::setAllTestsPassOperation(
    #      Operation operation)
    one.setAllTestsPassOperation(QStencilOperationArguments.Operation.Keep)
    other.setAllTestsPassOperation(
        QStencilOperationArguments.Operation.Invert)
    self.assertAnswer(
        other.allTestsPassOperation(),
        QStencilOperationArguments.Operation.Invert)

  def test_stencil_test_failure_operation_changed(self) -> None:
    """What 'stencilTestFailureOperationChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QStencilOperationArguments::stencilTestFailureOperati
    #      onChanged(Operation stencilFail)
    self.assertEmits(
        one.stencilTestFailureOperationChanged,
        (QStencilOperationArguments.Operation.Keep,),
        (QStencilOperationArguments.Operation.Keep,))
    self.assertEmits(
        other.stencilTestFailureOperationChanged,
        (QStencilOperationArguments.Operation.Invert,),
        (QStencilOperationArguments.Operation.Invert,))

  def test_depth_test_failure_operation_changed(self) -> None:
    """What 'depthTestFailureOperationChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QStencilOperationArguments::depthTestFailureOperation
    #      Changed(Operation depthFail)
    self.assertEmits(
        one.depthTestFailureOperationChanged,
        (QStencilOperationArguments.Operation.Keep,),
        (QStencilOperationArguments.Operation.Keep,))
    self.assertEmits(
        other.depthTestFailureOperationChanged,
        (QStencilOperationArguments.Operation.Invert,),
        (QStencilOperationArguments.Operation.Invert,))

  def test_all_tests_pass_operation_changed(self) -> None:
    """What 'allTestsPassOperationChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QStencilOperationArguments::allTestsPassOperationChan
    #      ged(Operation stencilDepthPass)
    self.assertEmits(
        one.allTestsPassOperationChanged,
        (QStencilOperationArguments.Operation.Keep,),
        (QStencilOperationArguments.Operation.Keep,))
    self.assertEmits(
        other.allTestsPassOperationChanged,
        (QStencilOperationArguments.Operation.Invert,),
        (QStencilOperationArguments.Operation.Invert,))

  def test_face_mode_changed(self) -> None:
    """What 'faceModeChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QStencilOperationArguments::faceModeChanged(FaceMode
    #      faceMode)
    self.assertEmits(
        one.faceModeChanged,
        (QStencilOperationArguments.FaceMode.Front,),
        (QStencilOperationArguments.FaceMode.Front,))
    self.assertEmits(
        other.faceModeChanged,
        (QStencilOperationArguments.FaceMode.FrontAndBack,),
        (QStencilOperationArguments.FaceMode.FrontAndBack,))
