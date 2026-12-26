"""
TestQTouchEventSequence asks each function of QTouchEventSequence what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QPointingDevice, QWindow
from cutienator.QtGui.QTest import QTouchEventSequence

from tests.charon_test import CharonTest


class TestQTouchEventSequence(CharonTest):
  """The functions of QTouchEventSequence."""

  __needed_application__ = QGuiApplication


  def test_made(self) -> None:
    """What a new QTouchEventSequence answers."""
    #  QTest::QTouchEventSequence::QTouchEventSequence(QWindow *window,
    #      QPointingDevice *aDevice, bool autoCommit)
    window3 = QWindow()
    aDevice3 = QPointingDevice()
    QTouchEventSequence(window3, aDevice3, True)
    window4 = QWindow()
    aDevice4 = QPointingDevice()
    QTouchEventSequence(window4, aDevice4, False)
