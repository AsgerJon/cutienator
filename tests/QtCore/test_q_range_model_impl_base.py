"""
TestQRangeModelImplBase asks each function of QRangeModelImplBase what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QHash, QRangeModelImplBase

from tests.charon_test import CharonTest


class TestQRangeModelImplBase(CharonTest):
  """The functions of QRangeModelImplBase."""


  def test_role_names_for_simple_type(self) -> None:
    """What 'roleNamesForSimpleType' answers."""
    #  QHash<int, QByteArray> QRangeModelImplBase::roleNamesForSimpleType()
    self.assertAnswer(
        QRangeModelImplBase.roleNamesForSimpleType(),
        QHash[int, QByteArray](
            {
                0: QByteArray(b'display'),
                2: QByteArray(b'edit'),
                40: QByteArray(b'modelData')}))
