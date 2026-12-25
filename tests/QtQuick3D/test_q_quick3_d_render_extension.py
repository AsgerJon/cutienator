"""
TestQQuick3DRenderExtension asks each function of QQuick3DRenderExtension
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtQuick3D import QQuick3DObject, QQuick3DRenderExtension

from tests.charon_test import CharonTest


class TestQQuick3DRenderExtension(CharonTest):
  """The functions of QQuick3DRenderExtension."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QQuick3DRenderExtension()
    self.other = QQuick3DRenderExtension()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QQuick3DRenderExtension::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QQuick3DRenderExtension.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QQuick3DRenderExtension.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QQuick3DRenderExtension.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QQuick3DRenderExtension.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QQuick3DRenderExtension::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_made(self) -> None:
    """What a new QQuick3DRenderExtension answers."""
    #  QQuick3DRenderExtension::QQuick3DRenderExtension(QQuick3DObject
    #      *parent)
    parent = QQuick3DObject()
    made = QQuick3DRenderExtension(parent)
    parent2 = QQuick3DObject()
    made = QQuick3DRenderExtension(parent2)
    made = QQuick3DRenderExtension()
