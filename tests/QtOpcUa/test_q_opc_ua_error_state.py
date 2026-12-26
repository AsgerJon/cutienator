"""
TestQOpcUaErrorState asks each function of QOpcUaErrorState what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtOpcUa import QOpcUa, QOpcUaErrorState

from tests.charon_test import CharonTest


class TestQOpcUaErrorState(CharonTest):
  """The functions of QOpcUaErrorState."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaErrorState()
    self.other = QOpcUaErrorState()

  def test_connection_step(self) -> None:
    """What 'connectionStep' answers."""
    one, other = self.one, self.other
    #  ConnectionStep QOpcUaErrorState::connectionStep() const
    self.assertAnswer(
        one.connectionStep(),
        QOpcUaErrorState.ConnectionStep.CertificateValidation)
    self.assertAnswer(
        other.connectionStep(),
        QOpcUaErrorState.ConnectionStep.CertificateValidation)

  def test_error_code(self) -> None:
    """What 'errorCode' answers."""
    one, other = self.one, self.other
    #  QOpcUa::UaStatusCode QOpcUaErrorState::errorCode() const
    self.assertAnswer(one.errorCode(), QOpcUa.UaStatusCode.Good)
    self.assertAnswer(other.errorCode(), QOpcUa.UaStatusCode.Good)

  def test_is_client_side_error(self) -> None:
    """What 'isClientSideError' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaErrorState::isClientSideError() const
    self.assertAnswer(one.isClientSideError(), False)
    self.assertAnswer(other.isClientSideError(), False)

  def test_ignore_error(self) -> None:
    """What 'ignoreError' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaErrorState::ignoreError() const
    self.assertAnswer(one.ignoreError(), False)
    self.assertAnswer(other.ignoreError(), False)

  def test_set_connection_step(self) -> None:
    """What 'setConnectionStep' answers."""
    one, other = self.one, self.other
    #  void QOpcUaErrorState::setConnectionStep(ConnectionStep step)
    one.setConnectionStep(
        QOpcUaErrorState.ConnectionStep.CertificateValidation)
    other.setConnectionStep(QOpcUaErrorState.ConnectionStep.ActivateSession)
    self.assertAnswer(
        other.connectionStep(),
        QOpcUaErrorState.ConnectionStep.ActivateSession)

  def test_set_error_code(self) -> None:
    """What 'setErrorCode' answers."""
    one, other = self.one, self.other
    #  void QOpcUaErrorState::setErrorCode(QOpcUa::UaStatusCode error)
    one.setErrorCode(QOpcUa.UaStatusCode.Uncertain)
    self.assertAnswer(one.errorCode(), QOpcUa.UaStatusCode.Uncertain)
    other.setErrorCode(QOpcUa.UaStatusCode.BadDataSetIdInvalid)
    self.assertAnswer(
        other.errorCode(), QOpcUa.UaStatusCode.BadDataSetIdInvalid)

  def test_set_client_side_error(self) -> None:
    """What 'setClientSideError' answers."""
    one, other = self.one, self.other
    #  void QOpcUaErrorState::setClientSideError(bool clientSideError)
    one.setClientSideError(True)
    self.assertAnswer(one.isClientSideError(), True)
    other.setClientSideError(False)

  def test_set_ignore_error(self) -> None:
    """What 'setIgnoreError' answers."""
    one, other = self.one, self.other
    #  void QOpcUaErrorState::setIgnoreError(bool ignore)
    one.setIgnoreError(True)
    self.assertAnswer(one.ignoreError(), True)
    other.setIgnoreError(False)
    one.setIgnoreError()

  def test_made(self) -> None:
    """What a new QOpcUaErrorState answers."""
    one, other = self.one, self.other
    #  QOpcUaErrorState::QOpcUaErrorState()
    made = QOpcUaErrorState()
    #  QOpcUaErrorState::QOpcUaErrorState(const QOpcUaErrorState &other)
    made = QOpcUaErrorState(other)
    made = QOpcUaErrorState(one)
