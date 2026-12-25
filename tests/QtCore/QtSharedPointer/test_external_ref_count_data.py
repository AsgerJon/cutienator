"""
TestExternalRefCountData asks each function of ExternalRefCountData what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, Qt
from cutienator.QtCore.QtSharedPointer import ExternalRefCountData

from tests.charon_test import CharonTest


class TestExternalRefCountData(CharonTest):
  """The functions of ExternalRefCountData."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = ExternalRefCountData(Qt.Initialization(3))
    self.other = ExternalRefCountData(Qt.Initialization(5))

  def test_get_and_ref(self) -> None:
    """What 'getAndRef' answers."""
    #  ExternalRefCountData
    #      *QtSharedPointer::ExternalRefCountData::getAndRef(const QObject
    #      *a0)
    a0 = QObject()
    self.assertIsNotNone(ExternalRefCountData.getAndRef(a0))
    a02 = QObject()
    self.assertIsNotNone(ExternalRefCountData.getAndRef(a02))
