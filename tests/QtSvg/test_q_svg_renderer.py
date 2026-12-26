"""
TestQSvgRenderer asks each function of QSvgRenderer what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QObject, QRect, QRectF, QSize, Qt
from cutienator.QtGui import QGuiApplication, QPainter, QPixmap, QTransform
from cutienator.QtSvg import QSvgRenderer

from tests.charon_test import CharonTest


class TestQSvgRenderer(CharonTest):
  """The functions of QSvgRenderer."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSvgRenderer()
    self.other = QSvgRenderer()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QSvgRenderer::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QSvgRenderer.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QSvgRenderer.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QSvgRenderer.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QSvgRenderer.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QSvgRenderer::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QSvgRenderer::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_default_size(self) -> None:
    """What 'defaultSize' answers."""
    one, other = self.one, self.other
    #  QSize QSvgRenderer::defaultSize() const
    self.assertAnswer(one.defaultSize(), QSize(-1, -1))
    self.assertAnswer(other.defaultSize(), QSize(-1, -1))

  def test_view_box(self) -> None:
    """What 'viewBox' answers."""
    one, other = self.one, self.other
    #  QRect QSvgRenderer::viewBox() const
    self.assertAnswer(one.viewBox(), QRect(0, 0, 0, 0))
    self.assertAnswer(other.viewBox(), QRect(0, 0, 0, 0))

  def test_view_box_f(self) -> None:
    """What 'viewBoxF' answers."""
    one, other = self.one, self.other
    #  QRectF QSvgRenderer::viewBoxF() const
    self.assertAnswer(one.viewBoxF(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.viewBoxF(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_aspect_ratio_mode(self) -> None:
    """What 'aspectRatioMode' answers."""
    one, other = self.one, self.other
    #  Qt::AspectRatioMode QSvgRenderer::aspectRatioMode() const
    self.assertAnswer(
        one.aspectRatioMode(), Qt.AspectRatioMode.IgnoreAspectRatio)
    self.assertAnswer(
        other.aspectRatioMode(), Qt.AspectRatioMode.IgnoreAspectRatio)

  def test_animated(self) -> None:
    """What 'animated' answers."""
    one, other = self.one, self.other
    #  bool QSvgRenderer::animated() const
    self.assertAnswer(one.animated(), False)
    self.assertAnswer(other.animated(), False)

  def test_frames_per_second(self) -> None:
    """What 'framesPerSecond' answers."""
    one, other = self.one, self.other
    #  int QSvgRenderer::framesPerSecond() const
    self.assertAnswer(one.framesPerSecond(), 30)
    self.assertAnswer(other.framesPerSecond(), 30)

  def test_is_animation_enabled(self) -> None:
    """What 'isAnimationEnabled' answers."""
    one, other = self.one, self.other
    #  bool QSvgRenderer::isAnimationEnabled() const
    self.assertAnswer(one.isAnimationEnabled(), True)
    self.assertAnswer(other.isAnimationEnabled(), True)

  def test_bounds_on_element(self) -> None:
    """What 'boundsOnElement' answers."""
    one, other = self.one, self.other
    #  QRectF QSvgRenderer::boundsOnElement(const QString &id) const
    self.assertAnswer(
        one.boundsOnElement('Hello World'), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(
        other.boundsOnElement('abcdefgh'), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_element_exists(self) -> None:
    """What 'elementExists' answers."""
    one, other = self.one, self.other
    #  bool QSvgRenderer::elementExists(const QString &id) const
    self.assertAnswer(one.elementExists('Hello World'), False)
    self.assertAnswer(other.elementExists('abcdefgh'), False)
    self.assertAnswer(one.elementExists('x=1; y=2'), False)
    self.assertAnswer(other.elementExists('Hello World'), False)

  def test_transform_for_element(self) -> None:
    """What 'transformForElement' answers."""
    one, other = self.one, self.other
    #  QTransform QSvgRenderer::transformForElement(const QString &id) const
    self.assertAnswer(
        one.transformForElement('Hello World'),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0))
    self.assertAnswer(
        other.transformForElement('abcdefgh'),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0))

  def test_set_view_box(self) -> None:
    """What 'setViewBox' answers."""
    one, other = self.one, self.other
    #  void QSvgRenderer::setViewBox(const QRect &viewbox)
    one.setViewBox(QRect(2, 3, 40, 30))
    other.setViewBox(QRect(-5, 10, 25, 15))
    #  void QSvgRenderer::setViewBox(const QRectF &viewbox)
    one.setViewBox(QRectF(1.5, 2.0, 40.0, 30.5))
    other.setViewBox(QRectF(-5.25, 10.0, 25.0, 15.0))

  def test_set_aspect_ratio_mode(self) -> None:
    """What 'setAspectRatioMode' answers."""
    one, other = self.one, self.other
    #  void QSvgRenderer::setAspectRatioMode(Qt::AspectRatioMode mode)
    one.setAspectRatioMode(Qt.AspectRatioMode.KeepAspectRatio)
    other.setAspectRatioMode(Qt.AspectRatioMode.KeepAspectRatioByExpanding)

  def test_set_frames_per_second(self) -> None:
    """What 'setFramesPerSecond' answers."""
    one, other = self.one, self.other
    #  void QSvgRenderer::setFramesPerSecond(int num)
    one.setFramesPerSecond(2)
    self.assertAnswer(one.framesPerSecond(), 2)
    other.setFramesPerSecond(3)
    self.assertAnswer(other.framesPerSecond(), 3)

  def test_set_animation_enabled(self) -> None:
    """What 'setAnimationEnabled' answers."""
    one, other = self.one, self.other
    #  void QSvgRenderer::setAnimationEnabled(bool enable)
    one.setAnimationEnabled(True)
    other.setAnimationEnabled(False)
    self.assertAnswer(other.isAnimationEnabled(), False)

  def test_made(self) -> None:
    """What a new QSvgRenderer answers."""
    #  QSvgRenderer::QSvgRenderer(QObject *parent)
    parent = QObject()
    made = QSvgRenderer(parent)
    parent2 = QObject()
    made = QSvgRenderer(parent2)
    made = QSvgRenderer()
    #  QSvgRenderer::QSvgRenderer(const QString &filename, QObject *parent)
    parent3 = QObject()
    made = QSvgRenderer('Hello World', parent3)
    parent4 = QObject()
    made = QSvgRenderer('abcdefgh', parent4)
    made = QSvgRenderer('Hello World')
    #  QSvgRenderer::QSvgRenderer(const QByteArray &contents, QObject
    #      *parent)
    parent5 = QObject()
    made = QSvgRenderer(QByteArray(b'Hello World'), parent5)
    parent6 = QObject()
    made = QSvgRenderer(QByteArray(b'abcdefgh'), parent6)
    made = QSvgRenderer(QByteArray(b'Hello World'))

  def test_render(self) -> None:
    """What 'render' answers."""
    one, other = self.one, self.other
    #  void QSvgRenderer::render(QPainter *p)
    p = QPainter(QPixmap(40, 30))
    one.render(p)
    p2 = QPainter(QPixmap(40, 30))
    other.render(p2)
    #  void QSvgRenderer::render(QPainter *p, const QRectF &bounds)
    p3 = QPainter(QPixmap(40, 30))
    one.render(p3, QRectF(1.5, 2.0, 40.0, 30.5))
    p4 = QPainter(QPixmap(40, 30))
    other.render(p4, QRectF(-5.25, 10.0, 25.0, 15.0))
    #  void QSvgRenderer::render(QPainter *p, const QString &elementId, const
    #      QRectF &bounds)
    p5 = QPainter(QPixmap(40, 30))
    one.render(p5, 'Hello World', QRectF(1.5, 2.0, 40.0, 30.5))
    p6 = QPainter(QPixmap(40, 30))
    other.render(p6, 'abcdefgh', QRectF(-5.25, 10.0, 25.0, 15.0))
    p7 = QPainter(QPixmap(40, 30))
    one.render(p7, 'Hello World')

  def test_repaint_needed(self) -> None:
    """What 'repaintNeeded' answers."""
    one, other = self.one, self.other
    #  void QSvgRenderer::repaintNeeded()
    self.assertEmits(one.repaintNeeded, (), ())
    self.assertEmits(other.repaintNeeded, (), ())
