"""
TestQGraphicsEffect asks each function of QGraphicsEffect what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QPoint, QRectF, Qt
from cutienator.QtGui import QPainter, QPixmap
from cutienator.QtWidgets import QApplication, QGraphicsBlurEffect
from cutienator.QtWidgets import QGraphicsEffect

from tests.charon_test import CharonTest


class TestQGraphicsEffect(CharonTest):
  """The functions of QGraphicsEffect."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphicsBlurEffect()
    self.other = QGraphicsBlurEffect()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QGraphicsEffect::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QGraphicsEffect.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QGraphicsEffect.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QGraphicsEffect.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QGraphicsEffect.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QGraphicsEffect::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_bounding_rect_for(self) -> None:
    """What 'boundingRectFor' answers."""
    one, other = self.one, self.other
    #  QRectF QGraphicsEffect::boundingRectFor(const QRectF &sourceRect)
    #      const
    self.assertAnswer(
        one.boundingRectFor(QRectF(1.5, 2.0, 40.0, 30.5)),
        QRectF(-12.0, -11.5, 67.0, 57.5))
    self.assertAnswer(
        other.boundingRectFor(QRectF(-5.25, 10.0, 25.0, 15.0)),
        QRectF(-18.75, -3.5, 52.0, 42.0))

  def test_bounding_rect(self) -> None:
    """What 'boundingRect' answers."""
    one, other = self.one, self.other
    #  QRectF QGraphicsEffect::boundingRect() const
    self.assertAnswer(one.boundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.boundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_is_enabled(self) -> None:
    """What 'isEnabled' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsEffect::isEnabled() const
    self.assertAnswer(one.isEnabled(), True)
    self.assertAnswer(other.isEnabled(), True)

  def test_source(self) -> None:
    """What 'source' answers."""
    one, other = self.one, self.other
    #  QGraphicsEffectSource *QGraphicsEffect::source() const
    self.assertIsNone(one.source())
    self.assertIsNone(other.source())

  def test_source_is_pixmap(self) -> None:
    """What 'sourceIsPixmap' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsEffect::sourceIsPixmap() const
    self.assertAnswer(one.sourceIsPixmap(), False)
    self.assertAnswer(other.sourceIsPixmap(), False)

  def test_source_bounding_rect(self) -> None:
    """What 'sourceBoundingRect' answers."""
    one, other = self.one, self.other
    #  QRectF QGraphicsEffect::sourceBoundingRect(Qt::CoordinateSystem
    #      system) const
    self.assertAnswer(
        one.sourceBoundingRect(Qt.CoordinateSystem.LogicalCoordinates),
        QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(
        other.sourceBoundingRect(Qt.CoordinateSystem.LogicalCoordinates),
        QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(one.sourceBoundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_source_pixmap(self) -> None:
    """What 'sourcePixmap' answers."""
    one, other = self.one, self.other
    #  QPixmap QGraphicsEffect::sourcePixmap(Qt::CoordinateSystem system,
    #      QPoint *offset, PixmapPadMode mode) const
    offset = QPoint(3, -4)
    given = one.sourcePixmap(
        Qt.CoordinateSystem.LogicalCoordinates,
        offset,
        QGraphicsEffect.PixmapPadMode.PadToTransparentBorder)
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(offset, QPoint(3, -4))
    offset = QPoint(-7, 5)
    given = other.sourcePixmap(
        Qt.CoordinateSystem.LogicalCoordinates,
        offset,
        QGraphicsEffect.PixmapPadMode.PadToEffectiveBoundingRect)
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(offset, QPoint(-7, 5))
    given = one.sourcePixmap()
    self.assertIs(type(given), QPixmap)
    given = one.sourcePixmap(Qt.CoordinateSystem.LogicalCoordinates)
    self.assertIs(type(given), QPixmap)
    offset = QPoint(3, -4)
    given = one.sourcePixmap(Qt.CoordinateSystem.LogicalCoordinates, offset)
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(offset, QPoint(3, -4))

  def test_set_enabled(self) -> None:
    """What 'setEnabled' answers."""
    one, other = self.one, self.other
    #  void QGraphicsEffect::setEnabled(bool enable)
    one.setEnabled(True)
    other.setEnabled(False)
    self.assertAnswer(other.isEnabled(), False)

  def test_update(self) -> None:
    """What 'update' answers."""
    one, other = self.one, self.other
    #  void QGraphicsEffect::update()
    one.update()
    other.update()

  def test_enabled_changed(self) -> None:
    """What 'enabledChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphicsEffect::enabledChanged(bool enabled)
    self.assertEmits(one.enabledChanged, (True,), (True,))
    self.assertEmits(other.enabledChanged, (False,), (False,))

  def test_draw(self) -> None:
    """What 'draw' answers."""
    one, other = self.one, self.other
    #  void QGraphicsEffect::draw(QPainter *painter)
    painter = QPainter(QPixmap(40, 30))
    one.draw(painter)
    painter2 = QPainter(QPixmap(40, 30))
    other.draw(painter2)

  def test_source_changed(self) -> None:
    """What 'sourceChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphicsEffect::sourceChanged(ChangeFlags flags)
    one.sourceChanged(QGraphicsEffect.ChangeFlags.SourceAttached)
    other.sourceChanged(QGraphicsEffect.ChangeFlags.SourceInvalidated)

  def test_update_bounding_rect(self) -> None:
    """What 'updateBoundingRect' answers."""
    one, other = self.one, self.other
    #  void QGraphicsEffect::updateBoundingRect()
    one.updateBoundingRect()
    other.updateBoundingRect()

  def test_draw_source(self) -> None:
    """What 'drawSource' answers."""
    one, other = self.one, self.other
    #  void QGraphicsEffect::drawSource(QPainter *painter)
    painter = QPainter(QPixmap(40, 30))
    one.drawSource(painter)
    painter2 = QPainter(QPixmap(40, 30))
    other.drawSource(painter2)

class TestQGraphicsEffectOfQt(TestQGraphicsEffect):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
