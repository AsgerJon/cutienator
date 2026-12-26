"""
TestQTranslator asks each function of QTranslator what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QTranslator

from tests.charon_test import CharonTest


class TestQTranslator(CharonTest):
  """The functions of QTranslator."""


  def test_made(self) -> None:
    """What a new QTranslator answers."""
    #  QTranslator::QTranslator(QObject *parent)
    parent = QObject()
    QTranslator(parent)
    parent2 = QObject()
    QTranslator(parent2)
