"""
TestQOpcUaContentFilterElementResult asks each function of
QOpcUaContentFilterElementResult what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList
from cutienator.QtOpcUa import QOpcUa, QOpcUaContentFilterElementResult

from tests.charon_test import CharonTest


class TestQOpcUaContentFilterElementResult(CharonTest):
  """The functions of QOpcUaContentFilterElementResult."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaContentFilterElementResult()
    self.other = QOpcUaContentFilterElementResult()

  def test_status_code(self) -> None:
    """What 'statusCode' answers."""
    one, other = self.one, self.other
    #  QOpcUa::UaStatusCode QOpcUaContentFilterElementResult::statusCode()
    #      const
    self.assertAnswer(one.statusCode(), QOpcUa.UaStatusCode.Good)
    self.assertAnswer(other.statusCode(), QOpcUa.UaStatusCode.Good)

  def test_set_status_code(self) -> None:
    """What 'setStatusCode' answers."""
    one, other = self.one, self.other
    #  void
    #      QOpcUaContentFilterElementResult::setStatusCode(QOpcUa::UaStatusCo
    #      de statusCode)
    one.setStatusCode(QOpcUa.UaStatusCode.Uncertain)
    self.assertAnswer(one.statusCode(), QOpcUa.UaStatusCode.Uncertain)
    other.setStatusCode(QOpcUa.UaStatusCode.BadDataSetIdInvalid)
    self.assertAnswer(
        other.statusCode(), QOpcUa.UaStatusCode.BadDataSetIdInvalid)

  def test_made(self) -> None:
    """What a new QOpcUaContentFilterElementResult answers."""
    one, other = self.one, self.other
    #  QOpcUaContentFilterElementResult::QOpcUaContentFilterElementResult()
    made = QOpcUaContentFilterElementResult()
    #  QOpcUaContentFilterElementResult::QOpcUaContentFilterElementResult(con
    #      st QOpcUaContentFilterElementResult &a0)
    made = QOpcUaContentFilterElementResult(other)
    made = QOpcUaContentFilterElementResult(one)

  def test_operand_status_codes(self) -> None:
    """What 'operandStatusCodes' answers."""
    one, other = self.one, self.other
    #  QList<QOpcUa::UaStatusCode>
    #      QOpcUaContentFilterElementResult::operandStatusCodes() const
    self.assertAnswer(
        one.operandStatusCodes(), QList[QOpcUa.UaStatusCode]([]))
    self.assertAnswer(
        other.operandStatusCodes(), QList[QOpcUa.UaStatusCode]([]))

  def test_operand_status_codes_ref(self) -> None:
    """What 'operandStatusCodesRef' answers."""
    one, other = self.one, self.other
    #  QList<QOpcUa::UaStatusCode>
    #      &QOpcUaContentFilterElementResult::operandStatusCodesRef()
    self.assertAnswer(
        one.operandStatusCodesRef(), QList[QOpcUa.UaStatusCode]([]))
    self.assertAnswer(
        other.operandStatusCodesRef(), QList[QOpcUa.UaStatusCode]([]))
