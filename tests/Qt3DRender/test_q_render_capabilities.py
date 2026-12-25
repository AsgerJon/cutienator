"""
TestQRenderCapabilities asks each function of QRenderCapabilities what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DRender import QRenderCapabilities
from cutienator.QtCore import QObject
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQRenderCapabilities(CharonTest):
  """The functions of QRenderCapabilities."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRenderCapabilities()
    self.other = QRenderCapabilities()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QRenderCapabilities::tr(const char *s, const char
    #      *c, int n)
    self.assertAnswer(
        QRenderCapabilities.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QRenderCapabilities.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QRenderCapabilities.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QRenderCapabilities.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QRenderCapabilities::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_api(self) -> None:
    """What 'api' answers."""
    one, other = self.one, self.other
    #  API Qt3DRender::QRenderCapabilities::api() const
    self.assertAnswer(one.api(), QRenderCapabilities.API.OpenGL)
    self.assertAnswer(other.api(), QRenderCapabilities.API.OpenGL)

  def test_made(self) -> None:
    """What a new QRenderCapabilities answers."""
    #  Qt3DRender::QRenderCapabilities::QRenderCapabilities(QObject *parent)
    parent = QObject()
    made = QRenderCapabilities(parent)
    parent2 = QObject()
    made = QRenderCapabilities(parent2)
    made = QRenderCapabilities()
