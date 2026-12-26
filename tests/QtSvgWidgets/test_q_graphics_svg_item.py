"""
TestQGraphicsSvgItem asks each function of QGraphicsSvgItem what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QRectF, QSize
from cutienator.QtGui import QPainter, QPixmap
from cutienator.QtSvg import QSvgRenderer
from cutienator.QtSvgWidgets import QGraphicsSvgItem
from cutienator.QtWidgets import QApplication, QGraphicsItem
from cutienator.QtWidgets import QGraphicsRectItem, QStyleOptionGraphicsItem
from cutienator.QtWidgets import QWidget

from tests.charon_test import CharonTest


class TestQGraphicsSvgItem(CharonTest):
  """The functions of QGraphicsSvgItem."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphicsSvgItem()
    self.other = QGraphicsSvgItem()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QGraphicsSvgItem::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QGraphicsSvgItem.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QGraphicsSvgItem.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QGraphicsSvgItem.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QGraphicsSvgItem.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QGraphicsSvgItem::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_renderer(self) -> None:
    """What 'renderer' answers."""
    one, other = self.one, self.other
    #  QSvgRenderer *QGraphicsSvgItem::renderer() const
    self.assertIs(type(one.renderer()), QSvgRenderer)
    self.assertIs(type(other.renderer()), QSvgRenderer)

  def test_element_id(self) -> None:
    """What 'elementId' answers."""
    one, other = self.one, self.other
    #  QString QGraphicsSvgItem::elementId() const
    self.assertAnswer(one.elementId(), '')
    self.assertAnswer(other.elementId(), '')

  def test_is_caching_enabled(self) -> None:
    """What 'isCachingEnabled' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsSvgItem::isCachingEnabled() const
    self.assertAnswer(one.isCachingEnabled(), True)
    self.assertAnswer(other.isCachingEnabled(), True)

  def test_maximum_cache_size(self) -> None:
    """What 'maximumCacheSize' answers."""
    one, other = self.one, self.other
    #  QSize QGraphicsSvgItem::maximumCacheSize() const
    self.assertAnswer(one.maximumCacheSize(), QSize(1024, 768))
    self.assertAnswer(other.maximumCacheSize(), QSize(1024, 768))

  def test_bounding_rect(self) -> None:
    """What 'boundingRect' answers."""
    one, other = self.one, self.other
    #  QRectF QGraphicsSvgItem::boundingRect() const
    self.assertAnswer(one.boundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.boundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  int QGraphicsSvgItem::type() const
    self.assertAnswer(one.type(), 13)
    self.assertAnswer(other.type(), 13)

  def test_set_shared_renderer(self) -> None:
    """What 'setSharedRenderer' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSvgItem::setSharedRenderer(QSvgRenderer *renderer)
    renderer = QSvgRenderer()
    one.setSharedRenderer(renderer)
    self.assertAnswer(one.boundingRect(), QRectF(0.0, 0.0, -1.0, -1.0))
    self.assertEqual(len(one.children()), 0)
    self.assertAnswer(one.sceneBoundingRect(), QRectF(0.0, 0.0, -1.0, -1.0))
    renderer2 = QSvgRenderer()
    other.setSharedRenderer(renderer2)
    self.assertAnswer(other.boundingRect(), QRectF(0.0, 0.0, -1.0, -1.0))
    self.assertEqual(len(other.children()), 0)
    self.assertAnswer(
        other.sceneBoundingRect(), QRectF(0.0, 0.0, -1.0, -1.0))

  def test_set_element_id(self) -> None:
    """What 'setElementId' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSvgItem::setElementId(const QString &id)
    one.setElementId('Hello World')
    self.assertAnswer(one.elementId(), 'Hello World')
    other.setElementId('abcdefgh')
    self.assertAnswer(other.elementId(), 'abcdefgh')

  def test_set_caching_enabled(self) -> None:
    """What 'setCachingEnabled' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSvgItem::setCachingEnabled(bool a0)
    one.setCachingEnabled(True)
    other.setCachingEnabled(False)
    self.assertAnswer(other.isCachingEnabled(), False)
    self.assertAnswer(other.cacheMode(), QGraphicsItem.CacheMode.NoCache)

  def test_set_maximum_cache_size(self) -> None:
    """What 'setMaximumCacheSize' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSvgItem::setMaximumCacheSize(const QSize &size)
    one.setMaximumCacheSize(QSize(30, 20))
    self.assertAnswer(one.maximumCacheSize(), QSize(30, 20))
    other.setMaximumCacheSize(QSize(7, 45))
    self.assertAnswer(other.maximumCacheSize(), QSize(7, 45))

  def test_made(self) -> None:
    """What a new QGraphicsSvgItem answers."""
    #  QGraphicsSvgItem::QGraphicsSvgItem(QGraphicsItem *parentItem)
    parentItem = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    made = QGraphicsSvgItem(parentItem)
    parentItem2 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    made = QGraphicsSvgItem(parentItem2)
    made = QGraphicsSvgItem()
    #  QGraphicsSvgItem::QGraphicsSvgItem(const QString &fileName,
    #      QGraphicsItem *parentItem)
    parentItem3 = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    made = QGraphicsSvgItem('Hello World', parentItem3)
    self.assertAnswer(made.boundingRect(), QRectF(0.0, 0.0, -1.0, -1.0))
    self.assertAnswer(made.sceneBoundingRect(), QRectF(0.0, 0.0, -1.0, -1.0))
    parentItem4 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    made = QGraphicsSvgItem('abcdefgh', parentItem4)
    self.assertAnswer(made.boundingRect(), QRectF(0.0, 0.0, -1.0, -1.0))
    self.assertAnswer(made.sceneBoundingRect(), QRectF(0.0, 0.0, -1.0, -1.0))
    made = QGraphicsSvgItem('Hello World')
    self.assertAnswer(made.boundingRect(), QRectF(0.0, 0.0, -1.0, -1.0))
    self.assertAnswer(made.sceneBoundingRect(), QRectF(0.0, 0.0, -1.0, -1.0))

  def test_paint(self) -> None:
    """What 'paint' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSvgItem::paint(QPainter *painter, const
    #      QStyleOptionGraphicsItem *option, QWidget *widget)
    painter = QPainter(QPixmap(40, 30))
    widget = QWidget()
    one.paint(painter, QStyleOptionGraphicsItem(), widget)
    painter2 = QPainter(QPixmap(40, 30))
    widget2 = QWidget()
    other.paint(painter2, QStyleOptionGraphicsItem(), widget2)
    painter3 = QPainter(QPixmap(40, 30))
    one.paint(painter3, QStyleOptionGraphicsItem())

class TestQGraphicsSvgItemOfQt(TestQGraphicsSvgItem):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
