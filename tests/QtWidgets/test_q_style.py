"""
TestQStyle asks each function of QStyle what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QPoint, QRect, QSize, Qt
from cutienator.QtGui import QBrush, QColor, QImage, QPalette, QPixmap
from cutienator.QtWidgets import QApplication, QCommonStyle, QStyle, QWidget

from tests.charon_test import CharonTest


class TestQStyle(CharonTest):
  """The functions of QStyle."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCommonStyle()
    self.other = QCommonStyle()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QStyle::tr(const char *s, const char *c, int n)
    self.assertAnswer(QStyle.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QStyle.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QStyle.tr('Hello World'), 'Hello World')
    self.assertAnswer(QStyle.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_visual_rect(self) -> None:
    """What 'visualRect' answers."""
    #  QRect QStyle::visualRect(Qt::LayoutDirection direction, const QRect
    #      &boundingRect, const QRect &logicalRect)
    self.assertAnswer(
        QStyle.visualRect(
            Qt.LayoutDirection.RightToLeft,
            QRect(2, 3, 40, 30),
            QRect(-5, 10, 25, 15)),
        QRect(24, 10, 25, 15))
    self.assertAnswer(
        QStyle.visualRect(
            Qt.LayoutDirection.LayoutDirectionAuto,
            QRect(-5, 10, 25, 15),
            QRect(20, 8, 12, 60)),
        QRect(-17, 8, 12, 60))

  def test_visual_pos(self) -> None:
    """What 'visualPos' answers."""
    #  QPoint QStyle::visualPos(Qt::LayoutDirection direction, const QRect
    #      &boundingRect, const QPoint &logicalPos)
    self.assertAnswer(
        QStyle.visualPos(
            Qt.LayoutDirection.RightToLeft,
            QRect(2, 3, 40, 30),
            QPoint(3, -4)),
        QPoint(38, -4))
    self.assertAnswer(
        QStyle.visualPos(
            Qt.LayoutDirection.LayoutDirectionAuto,
            QRect(-5, 10, 25, 15),
            QPoint(-7, 5)),
        QPoint(26, 5))

  def test_slider_position_from_value(self) -> None:
    """What 'sliderPositionFromValue' answers."""
    #  int QStyle::sliderPositionFromValue(int min, int max, int val, int
    #      space, bool upsideDown)
    self.assertAnswer(QStyle.sliderPositionFromValue(2, 3, 5, 7, True), 0)
    self.assertAnswer(QStyle.sliderPositionFromValue(3, 5, 7, 2, False), 2)
    self.assertAnswer(QStyle.sliderPositionFromValue(2, 3, 5, 7), 7)

  def test_slider_value_from_position(self) -> None:
    """What 'sliderValueFromPosition' answers."""
    #  int QStyle::sliderValueFromPosition(int min, int max, int pos, int
    #      space, bool upsideDown)
    self.assertAnswer(QStyle.sliderValueFromPosition(2, 3, 5, 7, True), 2)
    self.assertAnswer(QStyle.sliderValueFromPosition(3, 5, 7, 2, False), 5)
    self.assertAnswer(QStyle.sliderValueFromPosition(2, 3, 5, 7), 3)

  def test_visual_alignment(self) -> None:
    """What 'visualAlignment' answers."""
    #  Qt::Alignment QStyle::visualAlignment(Qt::LayoutDirection direction,
    #      Qt::Alignment alignment)
    self.assertAnswer(
        QStyle.visualAlignment(
            Qt.LayoutDirection.RightToLeft, Qt.Alignment.AlignLeft),
        Qt.Alignment.AlignRight | Qt.Alignment.AlignAbsolute)
    self.assertAnswer(
        QStyle.visualAlignment(
            Qt.LayoutDirection.LayoutDirectionAuto,
            Qt.Alignment.AlignCenter),
        Qt.Alignment.AlignCenter)

  def test_aligned_rect(self) -> None:
    """What 'alignedRect' answers."""
    #  QRect QStyle::alignedRect(Qt::LayoutDirection direction, Qt::Alignment
    #      alignment, const QSize &size, const QRect &rectangle)
    self.assertAnswer(
        QStyle.alignedRect(
            Qt.LayoutDirection.RightToLeft,
            Qt.Alignment.AlignLeft,
            QSize(30, 20),
            QRect(2, 3, 40, 30)),
        QRect(12, 3, 30, 20))
    self.assertAnswer(
        QStyle.alignedRect(
            Qt.LayoutDirection.LayoutDirectionAuto,
            Qt.Alignment.AlignCenter,
            QSize(7, 45),
            QRect(-5, 10, 25, 15)),
        QRect(4, -5, 7, 45))

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QStyle::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QStyle::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_item_pixmap_rect(self) -> None:
    """What 'itemPixmapRect' answers."""
    one, other = self.one, self.other
    #  QRect QStyle::itemPixmapRect(const QRect &r, int flags, const QPixmap
    #      &pixmap) const
    self.assertAnswer(
        one.itemPixmapRect(
            QRect(2, 3, 40, 30),
            2,
            QPixmap.fromImage(
                QImage.fromData(
                    QByteArray(
                        b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 2'
                        b'00 100 50 9 8 7 ')))),
        QRect(39, 3, 3, 2))
    self.assertAnswer(
        other.itemPixmapRect(
            QRect(-5, 10, 25, 15),
            3,
            QPixmap.fromImage(
                QImage.fromData(
                    QByteArray(
                        b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))),
        QRect(18, 10, 2, 2))

  def test_standard_palette(self) -> None:
    """What 'standardPalette' answers."""
    one, other = self.one, self.other
    #  QPalette QStyle::standardPalette() const
    given = one.standardPalette()
    self.assertIs(type(given), QPalette)
    self.assertAnswer(
        given.button(), QBrush(QColor(212, 208, 200, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.dark(), QBrush(QColor(106, 104, 100, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.mid(), QBrush(QColor(160, 160, 164, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.alternateBase(),
        QBrush(QColor(233, 231, 227, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.window(), QBrush(QColor(212, 208, 200, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.midlight(),
        QBrush(QColor(233, 231, 227, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.shadow(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.highlight(), QBrush(QColor(0, 0, 128, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.placeholderText(),
        QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        given.accent(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(given.resolveMask(), 3765006685730312191)
    given = other.standardPalette()
    self.assertIs(type(given), QPalette)
    self.assertAnswer(
        given.button(), QBrush(QColor(212, 208, 200, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.dark(), QBrush(QColor(106, 104, 100, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.mid(), QBrush(QColor(160, 160, 164, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.alternateBase(),
        QBrush(QColor(233, 231, 227, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.window(), QBrush(QColor(212, 208, 200, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.midlight(),
        QBrush(QColor(233, 231, 227, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.shadow(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.highlight(), QBrush(QColor(0, 0, 128, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        given.placeholderText(),
        QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        given.accent(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(given.resolveMask(), 3765006685730312191)

  def test_proxy(self) -> None:
    """What 'proxy' answers."""
    one, other = self.one, self.other
    #  const QStyle *QStyle::proxy() const
    self.assertIs(type(one.proxy()), QCommonStyle)
    self.assertIs(type(other.proxy()), QCommonStyle)

  def test_polish(self) -> None:
    """What 'polish' answers."""
    one, other = self.one, self.other
    #  void QStyle::polish(QWidget *widget)
    widget = QWidget()
    one.polish(widget)
    widget2 = QWidget()
    other.polish(widget2)

  def test_unpolish(self) -> None:
    """What 'unpolish' answers."""
    one, other = self.one, self.other
    #  void QStyle::unpolish(QWidget *widget)
    widget = QWidget()
    one.unpolish(widget)
    widget2 = QWidget()
    other.unpolish(widget2)
