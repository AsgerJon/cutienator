"""
TestQInputAspect asks each function of QInputAspect what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DInput import QInputAspect
from cutienator.QtCore import QObject
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQInputAspect(CharonTest):
  """The functions of QInputAspect."""

  __needed_application__ = QGuiApplication


  def test_made(self) -> None:
    """What a new QInputAspect answers."""
    #  Qt3DInput::QInputAspect::QInputAspect(QObject *parent)
    parent = QObject()
    QInputAspect(parent)
    parent2 = QObject()
    QInputAspect(parent2)
