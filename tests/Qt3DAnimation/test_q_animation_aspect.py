"""
TestQAnimationAspect asks each function of QAnimationAspect what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DAnimation import QAnimationAspect
from cutienator.QtCore import QObject
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQAnimationAspect(CharonTest):
  """The functions of QAnimationAspect."""

  __needed_application__ = QGuiApplication


  def test_made(self) -> None:
    """What a new QAnimationAspect answers."""
    #  Qt3DAnimation::QAnimationAspect::QAnimationAspect(QObject *parent)
    parent = QObject()
    QAnimationAspect(parent)
    parent2 = QObject()
    QAnimationAspect(parent2)
