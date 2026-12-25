"""
TestQCameraSelector asks each function of QCameraSelector what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DRender import QCameraSelector
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQCameraSelector(CharonTest):
  """The functions of QCameraSelector."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCameraSelector()
    self.other = QCameraSelector()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QCameraSelector::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QCameraSelector.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QCameraSelector.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QCameraSelector.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QCameraSelector.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QCameraSelector::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_camera(self) -> None:
    """What 'camera' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QEntity *Qt3DRender::QCameraSelector::camera() const
    self.assertIsNone(one.camera())
    self.assertIsNone(other.camera())
