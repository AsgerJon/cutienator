"""
TestQRenderAspect asks each function of QRenderAspect what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DRender import QRenderAspect
from cutienator.QtCore import QObject
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQRenderAspect(CharonTest):
  """The functions of QRenderAspect."""

  __needed_application__ = QGuiApplication


  def test_made(self) -> None:
    """What a new QRenderAspect answers."""
    #  Qt3DRender::QRenderAspect::QRenderAspect(QObject *parent)
    parent = QObject()
    QRenderAspect(parent)
    parent2 = QObject()
    QRenderAspect(parent2)
    #  Qt3DRender::QRenderAspect::QRenderAspect(SubmissionType
    #      submissionType, QObject *parent)
    parent3 = QObject()
    QRenderAspect(QRenderAspect.SubmissionType.Manual, parent3)
    parent4 = QObject()
    QRenderAspect(QRenderAspect.SubmissionType.Manual, parent4)
