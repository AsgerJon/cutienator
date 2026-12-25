"""
TestQWaylandSurfaceGrabber asks each function of QWaylandSurfaceGrabber what
Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QObject
from cutienator.QtGui import QGuiApplication, QImage
from cutienator.QtWaylandCompositor import QWaylandSurface
from cutienator.QtWaylandCompositor import QWaylandSurfaceGrabber

from tests.charon_test import CharonTest


class TestQWaylandSurfaceGrabber(CharonTest):
  """The functions of QWaylandSurfaceGrabber."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWaylandSurfaceGrabber(QWaylandSurface())
    self.other = QWaylandSurfaceGrabber(QWaylandSurface())

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWaylandSurfaceGrabber::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QWaylandSurfaceGrabber.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QWaylandSurfaceGrabber.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QWaylandSurfaceGrabber.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWaylandSurfaceGrabber.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QWaylandSurfaceGrabber::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_surface(self) -> None:
    """What 'surface' answers."""
    one, other = self.one, self.other
    #  QWaylandSurface *QWaylandSurfaceGrabber::surface() const
    self.assertIs(type(one.surface()), QWaylandSurface)
    self.assertIs(type(other.surface()), QWaylandSurface)

  def test_made(self) -> None:
    """What a new QWaylandSurfaceGrabber answers."""
    #  QWaylandSurfaceGrabber::QWaylandSurfaceGrabber(QWaylandSurface
    #      *surface, QObject *parent)
    surface3 = QWaylandSurface()
    parent = QObject()
    made = QWaylandSurfaceGrabber(surface3, parent)
    surface4 = QWaylandSurface()
    parent2 = QObject()
    made = QWaylandSurfaceGrabber(surface4, parent2)
    surface5 = QWaylandSurface()
    made = QWaylandSurfaceGrabber(surface5)

  def test_grab(self) -> None:
    """What 'grab' answers."""
    one, other = self.one, self.other
    #  void QWaylandSurfaceGrabber::grab()
    one.grab()
    other.grab()

  def test_success(self) -> None:
    """What 'success' answers."""
    one, other = self.one, self.other
    #  void QWaylandSurfaceGrabber::success(const QImage &image)
    self.assertEmits(
        one.success,
        (
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 1'
                    b'00 50 9 8 7 ')),),
        (
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 1'
                    b'00 50 9 8 7 ')),))
    self.assertEmits(
        other.success,
        (
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')),),
        (
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')),))

  def test_failed(self) -> None:
    """What 'failed' answers."""
    one, other = self.one, self.other
    #  void QWaylandSurfaceGrabber::failed(Error error)
    self.assertEmits(
        one.failed,
        (QWaylandSurfaceGrabber.Error.NoBufferAttached,),
        (QWaylandSurfaceGrabber.Error.NoBufferAttached,))
    self.assertEmits(
        other.failed,
        (QWaylandSurfaceGrabber.Error.RendererNotReady,),
        (QWaylandSurfaceGrabber.Error.RendererNotReady,))
