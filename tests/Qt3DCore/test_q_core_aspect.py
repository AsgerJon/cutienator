"""
TestQCoreAspect asks each function of QCoreAspect what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QCoreAspect
from cutienator.QtCore import QObject
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQCoreAspect(CharonTest):
  """The functions of QCoreAspect."""

  __needed_application__ = QGuiApplication


  def test_made(self) -> None:
    """What a new QCoreAspect answers."""
    #  Qt3DCore::QCoreAspect::QCoreAspect(QObject *parent)
    parent = QObject()
    QCoreAspect(parent)
    parent2 = QObject()
    QCoreAspect(parent2)
