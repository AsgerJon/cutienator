"""
TestQAbstractAspect asks each function of QAbstractAspect what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QAbstractAspect
from cutienator.QtCore import QObject
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQAbstractAspect(CharonTest):
  """The functions of QAbstractAspect."""

  __needed_application__ = QGuiApplication


  def test_made(self) -> None:
    """What a new QAbstractAspect answers."""
    #  Qt3DCore::QAbstractAspect::QAbstractAspect(QObject *parent)
    parent = QObject()
    QAbstractAspect(parent)
    parent2 = QObject()
    QAbstractAspect(parent2)
