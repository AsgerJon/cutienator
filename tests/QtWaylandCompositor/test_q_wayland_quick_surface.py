"""
TestQWaylandQuickSurface asks each function of QWaylandQuickSurface what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtWaylandCompositor import QWaylandQuickSurface

from tests.charon_test import CharonTest


class TestQWaylandQuickSurface(CharonTest):
  """The functions of QWaylandQuickSurface."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWaylandQuickSurface()
    self.other = QWaylandQuickSurface()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWaylandQuickSurface::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QWaylandQuickSurface.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QWaylandQuickSurface.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QWaylandQuickSurface.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWaylandQuickSurface.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QWaylandQuickSurface::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_use_texture_alpha(self) -> None:
    """What 'useTextureAlpha' answers."""
    one, other = self.one, self.other
    #  bool QWaylandQuickSurface::useTextureAlpha() const
    self.assertAnswer(one.useTextureAlpha(), True)
    self.assertAnswer(other.useTextureAlpha(), True)

  def test_set_use_texture_alpha(self) -> None:
    """What 'setUseTextureAlpha' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickSurface::setUseTextureAlpha(bool useTextureAlpha)
    one.setUseTextureAlpha(True)
    other.setUseTextureAlpha(False)
    self.assertAnswer(other.useTextureAlpha(), False)

  def test_made(self) -> None:
    """What a new QWaylandQuickSurface answers."""
    #  QWaylandQuickSurface::QWaylandQuickSurface()
    made = QWaylandQuickSurface()

  def test_use_texture_alpha_changed(self) -> None:
    """What 'useTextureAlphaChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickSurface::useTextureAlphaChanged()
    self.assertEmits(one.useTextureAlphaChanged, (), ())
    self.assertEmits(other.useTextureAlphaChanged, (), ())

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  QQmlListProperty<QObject> QWaylandQuickSurface::data()
    one.data()
    other.data()
