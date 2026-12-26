"""
TestQGraphicsVideoItem asks each function of QGraphicsVideoItem what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QPointF, QRectF, QSizeF, QTimerEvent, QVariant
from cutienator.QtCore import Qt
from cutienator.QtGui import QPainter, QPixmap
from cutienator.QtMultimedia import QVideoSink
from cutienator.QtMultimediaWidgets import QGraphicsVideoItem
from cutienator.QtWidgets import QApplication, QGraphicsItem
from cutienator.QtWidgets import QGraphicsRectItem, QStyleOptionGraphicsItem
from cutienator.QtWidgets import QWidget

from tests.charon_test import CharonTest


class TestQGraphicsVideoItem(CharonTest):
  """The functions of QGraphicsVideoItem."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphicsVideoItem()
    self.other = QGraphicsVideoItem()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QGraphicsVideoItem::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QGraphicsVideoItem.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QGraphicsVideoItem.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QGraphicsVideoItem.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QGraphicsVideoItem.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QGraphicsVideoItem::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_video_sink(self) -> None:
    """What 'videoSink' answers."""
    one, other = self.one, self.other
    #  QVideoSink *QGraphicsVideoItem::videoSink() const
    self.assertIs(type(one.videoSink()), QVideoSink)
    self.assertIs(type(other.videoSink()), QVideoSink)

  def test_aspect_ratio_mode(self) -> None:
    """What 'aspectRatioMode' answers."""
    one, other = self.one, self.other
    #  Qt::AspectRatioMode QGraphicsVideoItem::aspectRatioMode() const
    self.assertAnswer(
        one.aspectRatioMode(), Qt.AspectRatioMode.KeepAspectRatio)
    self.assertAnswer(
        other.aspectRatioMode(), Qt.AspectRatioMode.KeepAspectRatio)

  def test_offset(self) -> None:
    """What 'offset' answers."""
    one, other = self.one, self.other
    #  QPointF QGraphicsVideoItem::offset() const
    self.assertAnswer(one.offset(), QPointF(0.0, 0.0))
    self.assertAnswer(other.offset(), QPointF(0.0, 0.0))

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other = self.one, self.other
    #  QSizeF QGraphicsVideoItem::size() const
    self.assertAnswer(one.size(), QSizeF(320.0, 240.0))
    self.assertAnswer(other.size(), QSizeF(320.0, 240.0))

  def test_native_size(self) -> None:
    """What 'nativeSize' answers."""
    one, other = self.one, self.other
    #  QSizeF QGraphicsVideoItem::nativeSize() const
    self.assertAnswer(one.nativeSize(), QSizeF(-1.0, -1.0))
    self.assertAnswer(other.nativeSize(), QSizeF(-1.0, -1.0))

  def test_bounding_rect(self) -> None:
    """What 'boundingRect' answers."""
    one, other = self.one, self.other
    #  QRectF QGraphicsVideoItem::boundingRect() const
    self.assertAnswer(one.boundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.boundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  int QGraphicsVideoItem::type() const
    self.assertAnswer(one.type(), 14)
    self.assertAnswer(other.type(), 14)

  def test_set_aspect_ratio_mode(self) -> None:
    """What 'setAspectRatioMode' answers."""
    one, other = self.one, self.other
    #  void QGraphicsVideoItem::setAspectRatioMode(Qt::AspectRatioMode mode)
    one.setAspectRatioMode(Qt.AspectRatioMode.KeepAspectRatio)
    other.setAspectRatioMode(Qt.AspectRatioMode.KeepAspectRatioByExpanding)
    self.assertAnswer(
        other.aspectRatioMode(),
        Qt.AspectRatioMode.KeepAspectRatioByExpanding)
    self.assertAnswer(other.boundingRect(), QRectF(0.0, 0.0, 320.0, 240.0))
    self.assertAnswer(
        other.sceneBoundingRect(), QRectF(0.0, 0.0, 320.0, 240.0))

  def test_set_offset(self) -> None:
    """What 'setOffset' answers."""
    one, other = self.one, self.other
    #  void QGraphicsVideoItem::setOffset(const QPointF &offset)
    one.setOffset(QPointF(1.5, -2.0))
    self.assertAnswer(one.offset(), QPointF(1.5, -2.0))
    self.assertAnswer(one.boundingRect(), QRectF(1.5, -2.0, 320.0, 240.0))
    self.assertAnswer(
        one.sceneBoundingRect(), QRectF(1.5, -2.0, 320.0, 240.0))
    other.setOffset(QPointF(-0.75, 3.25))
    self.assertAnswer(other.offset(), QPointF(-0.75, 3.25))
    self.assertAnswer(
        other.boundingRect(), QRectF(-0.75, 3.25, 320.0, 240.0))
    self.assertAnswer(
        other.sceneBoundingRect(), QRectF(-0.75, 3.25, 320.0, 240.0))

  def test_set_size(self) -> None:
    """What 'setSize' answers."""
    one, other = self.one, self.other
    #  void QGraphicsVideoItem::setSize(const QSizeF &size)
    one.setSize(QSizeF(2.5, 4.0))
    self.assertAnswer(one.size(), QSizeF(2.5, 4.0))
    self.assertAnswer(one.boundingRect(), QRectF(0.0, 0.0, 2.5, 4.0))
    self.assertAnswer(one.sceneBoundingRect(), QRectF(0.0, 0.0, 2.5, 4.0))
    other.setSize(QSizeF(6.25, 1.5))
    self.assertAnswer(other.size(), QSizeF(6.25, 1.5))
    self.assertAnswer(other.boundingRect(), QRectF(0.0, 0.0, 6.25, 1.5))
    self.assertAnswer(other.sceneBoundingRect(), QRectF(0.0, 0.0, 6.25, 1.5))

  def test_made(self) -> None:
    """What a new QGraphicsVideoItem answers."""
    #  QGraphicsVideoItem::QGraphicsVideoItem(QGraphicsItem *parent)
    parent = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    made = QGraphicsVideoItem(parent)
    parent2 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    made = QGraphicsVideoItem(parent2)
    made = QGraphicsVideoItem()

  def test_paint(self) -> None:
    """What 'paint' answers."""
    one, other = self.one, self.other
    #  void QGraphicsVideoItem::paint(QPainter *painter, const
    #      QStyleOptionGraphicsItem *option, QWidget *widget)
    painter = QPainter(QPixmap(40, 30))
    widget = QWidget()
    one.paint(painter, QStyleOptionGraphicsItem(), widget)
    painter2 = QPainter(QPixmap(40, 30))
    widget2 = QWidget()
    other.paint(painter2, QStyleOptionGraphicsItem(), widget2)
    painter3 = QPainter(QPixmap(40, 30))
    one.paint(painter3, QStyleOptionGraphicsItem())

  def test_native_size_changed(self) -> None:
    """What 'nativeSizeChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphicsVideoItem::nativeSizeChanged(const QSizeF &size)
    self.assertEmits(
        one.nativeSizeChanged, (QSizeF(2.5, 4.0),), (QSizeF(2.5, 4.0),))
    self.assertEmits(
        other.nativeSizeChanged, (QSizeF(6.25, 1.5),), (QSizeF(6.25, 1.5),))

  def test_timer_event(self) -> None:
    """What 'timerEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsVideoItem::timerEvent(QTimerEvent *event)
    event = QTimerEvent(3)
    one.timerEvent(event)
    event = QTimerEvent(5)
    other.timerEvent(event)

  def test_item_change(self) -> None:
    """What 'itemChange' answers."""
    one, other = self.one, self.other
    #  QVariant QGraphicsVideoItem::itemChange(GraphicsItemChange change,
    #      const QVariant &value)
    self.assertAnswer(
        one.itemChange(
            QGraphicsItem.GraphicsItemChange.ItemVisibleChange, QVariant(5)),
        QVariant(5))
    self.assertAnswer(
        other.itemChange(
            QGraphicsItem.GraphicsItemChange
            .ItemTransformOriginPointHasChanged,
            QVariant('12')),
        QVariant('12'))

class TestQGraphicsVideoItemOfQt(TestQGraphicsVideoItem):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
