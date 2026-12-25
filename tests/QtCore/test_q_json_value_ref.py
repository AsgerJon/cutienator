"""
TestQJsonValueRef asks each function of QJsonValueRef what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QJsonDocument, QJsonValueRef

from tests.charon_test import CharonTest


class TestQJsonValueRef(CharonTest):
  """The functions of QJsonValueRef."""


  def test_made(self) -> None:
    """What a new QJsonValueRef answers."""
    #  QJsonValueRef::QJsonValueRef(QJsonArray *array, qsizetype idx)
    array = QJsonDocument.fromJson(b'[1, "b", true, 4, 5, 6, 7, 8]').array()
    QJsonValueRef(array, 2)
    self.assertAnswer(
        array, QJsonDocument.fromJson(b'[1,"b",true,4,5,6,7,8]').array())
    array = QJsonDocument.fromJson(b'[8, 7, 6, 5, "d", 3, 2, 1]').array()
    QJsonValueRef(array, 3)
    self.assertAnswer(
        array, QJsonDocument.fromJson(b'[8,7,6,5,"d",3,2,1]').array())
