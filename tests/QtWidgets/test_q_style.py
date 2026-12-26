"""
TestQStyle asks each function of QStyle what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QPoint, QRect, QSize, QSizeF, Qt
from cutienator.QtGui import QBrush, QColor, QIcon, QImage, QPainter
from cutienator.QtGui import QPalette, QPixmap
from cutienator.QtWidgets import QApplication, QCommonStyle, QSizePolicy
from cutienator.QtWidgets import QStyle, QStyleOption, QStyleOptionComplex
from cutienator.QtWidgets import QWidget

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

  def test_sub_element_rect(self) -> None:
    """What 'subElementRect' answers."""
    one, other = self.one, self.other
    #  QRect QStyle::subElementRect(SubElement subElement, const QStyleOption
    #      *option, const QWidget *widget) const
    widget = QWidget()
    self.assertAnswer(
        one.subElementRect(
            QStyle.SubElement.SE_PushButtonFocusRect,
            QStyleOption(),
            widget),
        QRect(0, 0, 0, 0))
    widget2 = QWidget()
    self.assertAnswer(
        other.subElementRect(
            QStyle.SubElement.SE_CustomBase, QStyleOption(), widget2),
        QRect(0, 0, 0, 0))

  def test_hit_test_complex_control(self) -> None:
    """What 'hitTestComplexControl' answers."""
    one, other = self.one, self.other
    #  SubControl QStyle::hitTestComplexControl(ComplexControl cc, const
    #      QStyleOptionComplex *opt, const QPoint &pt, const QWidget *widget)
    #      const
    widget = QWidget()
    self.assertAnswer(
        one.hitTestComplexControl(
            QStyle.ComplexControl.CC_ComboBox,
            QStyleOptionComplex(),
            QPoint(3, -4),
            widget),
        QStyle.SubControl.SC_None)
    widget2 = QWidget()
    self.assertAnswer(
        other.hitTestComplexControl(
            QStyle.ComplexControl.CC_CustomBase,
            QStyleOptionComplex(),
            QPoint(-7, 5),
            widget2),
        QStyle.SubControl.SC_None)

  def test_sub_control_rect(self) -> None:
    """What 'subControlRect' answers."""
    one, other = self.one, self.other
    #  QRect QStyle::subControlRect(ComplexControl cc, const
    #      QStyleOptionComplex *opt, SubControl sc, const QWidget *widget)
    #      const
    widget = QWidget()
    self.assertAnswer(
        one.subControlRect(
            QStyle.ComplexControl.CC_ComboBox,
            QStyleOptionComplex(),
            QStyle.SubControl.SC_ScrollBarAddLine,
            widget),
        QRect(0, 0, 0, 0))
    widget2 = QWidget()
    self.assertAnswer(
        other.subControlRect(
            QStyle.ComplexControl.CC_CustomBase,
            QStyleOptionComplex(),
            QStyle.SubControl.SC_All,
            widget2),
        QRect(0, 0, 0, 0))

  def test_pixel_metric(self) -> None:
    """What 'pixelMetric' answers."""
    one, other = self.one, self.other
    #  int QStyle::pixelMetric(PixelMetric metric, const QStyleOption
    #      *option, const QWidget *widget) const
    widget = QWidget()
    self.assertAnswer(
        one.pixelMetric(
            QStyle.PixelMetric.PM_ButtonDefaultIndicator,
            QStyleOption(),
            widget),
        0)
    widget2 = QWidget()
    self.assertAnswer(
        other.pixelMetric(
            QStyle.PixelMetric.PM_CustomBase, QStyleOption(), widget2),
        0)

  def test_size_from_contents(self) -> None:
    """What 'sizeFromContents' answers."""
    one, other = self.one, self.other
    #  QSize QStyle::sizeFromContents(ContentsType ct, const QStyleOption
    #      *opt, const QSize &contentsSize, const QWidget *w) const
    w = QWidget()
    self.assertAnswer(
        one.sizeFromContents(
            QStyle.ContentsType.CT_CheckBox,
            QStyleOption(),
            QSize(30, 20),
            w),
        QSize(30, 20))
    w2 = QWidget()
    self.assertAnswer(
        other.sizeFromContents(
            QStyle.ContentsType.CT_CustomBase,
            QStyleOption(),
            QSize(7, 45),
            w2),
        QSize(7, 45))

  def test_standard_pixmap(self) -> None:
    """What 'standardPixmap' answers."""
    one, other = self.one, self.other
    #  QPixmap QStyle::standardPixmap(StandardPixmap standardPixmap, const
    #      QStyleOption *opt, const QWidget *widget) const
    widget = QWidget()
    given = one.standardPixmap(
        QStyle.StandardPixmap.SP_TitleBarMinButton, QStyleOption(), widget)
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.depth(), 32)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(16.0, 16.0))
    self.assertAnswer(given.hasAlpha(), True)
    self.assertAnswer(given.hasAlphaChannel(), True)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    widget2 = QWidget()
    given = other.standardPixmap(
        QStyle.StandardPixmap.SP_CustomBase, QStyleOption(), widget2)
    self.assertIs(type(given), QPixmap)

  def test_standard_icon(self) -> None:
    """What 'standardIcon' answers."""
    one, other = self.one, self.other
    #  QIcon QStyle::standardIcon(StandardPixmap standardIcon, const
    #      QStyleOption *option, const QWidget *widget) const
    widget = QWidget()
    given = one.standardIcon(
        QStyle.StandardPixmap.SP_TitleBarMinButton, QStyleOption(), widget)
    self.assertIs(type(given), QIcon)
    self.assertAnswer(given.isNull(), False)
    widget2 = QWidget()
    given = other.standardIcon(
        QStyle.StandardPixmap.SP_CustomBase, QStyleOption(), widget2)
    self.assertIs(type(given), QIcon)

  def test_generated_icon_pixmap(self) -> None:
    """What 'generatedIconPixmap' answers."""
    one, other = self.one, self.other
    #  QPixmap QStyle::generatedIconPixmap(QIcon::Mode iconMode, const
    #      QPixmap &pixmap, const QStyleOption *opt) const
    given = one.generatedIconPixmap(
        QIcon.Mode.Disabled,
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))),
        QStyleOption())
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.width(), 3)
    self.assertAnswer(given.height(), 2)
    self.assertAnswer(given.size(), QSize(3, 2))
    self.assertAnswer(given.rect(), QRect(0, 0, 3, 2))
    self.assertAnswer(given.depth(), 32)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(3.0, 2.0))
    self.assertAnswer(
        given.toImage(),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 149 149 149 173 173 173 119 119 119 112 112 '
                b'112 173 173 173 98 98 98 ')))
    self.assertAnswer(given.isDetached(), True)
    self.assertAnswer(given.widthMM(), 1)
    self.assertAnswer(given.heightMM(), 1)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    self.assertAnswer(given.devicePixelRatioF(), 1.0)
    given = other.generatedIconPixmap(
        QIcon.Mode.Selected,
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 '))),
        QStyleOption())
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.width(), 2)
    self.assertAnswer(given.height(), 2)
    self.assertAnswer(given.size(), QSize(2, 2))
    self.assertAnswer(given.rect(), QRect(0, 0, 2, 2))
    self.assertAnswer(given.depth(), 32)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(2.0, 2.0))
    self.assertAnswer(
        given.toImage(),
        QImage.fromData(
            QByteArray(
                b'P3 2 2 255 15 43 61 42 77 101 192 220 237 14 42 59 ')))
    self.assertAnswer(given.isDetached(), True)
    self.assertAnswer(given.widthMM(), 1)
    self.assertAnswer(given.heightMM(), 1)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    self.assertAnswer(given.devicePixelRatioF(), 1.0)

  def test_layout_spacing(self) -> None:
    """What 'layoutSpacing' answers."""
    one, other = self.one, self.other
    #  int QStyle::layoutSpacing(QSizePolicy::ControlType control1,
    #      QSizePolicy::ControlType control2, Qt::Orientation orientation,
    #      const QStyleOption *option, const QWidget *widget) const
    widget = QWidget()
    self.assertAnswer(
        one.layoutSpacing(
            QSizePolicy.ControlType.DefaultType,
            QSizePolicy.ControlType.ToolButton,
            Qt.Orientation.Horizontal,
            QStyleOption(),
            widget),
        -1)
    widget2 = QWidget()
    self.assertAnswer(
        other.layoutSpacing(
            QSizePolicy.ControlType.ToolButton,
            QSizePolicy.ControlType.Line,
            Qt.Orientation.Vertical,
            QStyleOption(),
            widget2),
        -1)

  def test_combined_layout_spacing(self) -> None:
    """What 'combinedLayoutSpacing' answers."""
    one, other = self.one, self.other
    #  int QStyle::combinedLayoutSpacing(QSizePolicy::ControlTypes controls1,
    #      QSizePolicy::ControlTypes controls2, Qt::Orientation orientation,
    #      QStyleOption *option, QWidget *widget) const
    option = QStyleOption()
    widget = QWidget()
    self.assertAnswer(
        one.combinedLayoutSpacing(
            QSizePolicy.ControlTypes.DefaultType,
            QSizePolicy.ControlTypes.ToolButton,
            Qt.Orientation.Horizontal,
            option,
            widget),
        -1)
    option = QStyleOption()
    widget2 = QWidget()
    self.assertAnswer(
        other.combinedLayoutSpacing(
            QSizePolicy.ControlTypes.ToolButton,
            QSizePolicy.ControlTypes.Line,
            Qt.Orientation.Vertical,
            option,
            widget2),
        -1)
    self.assertAnswer(
        one.combinedLayoutSpacing(
            QSizePolicy.ControlTypes.DefaultType,
            QSizePolicy.ControlTypes.ToolButton,
            Qt.Orientation.Horizontal),
        -1)
    option = QStyleOption()
    self.assertAnswer(
        one.combinedLayoutSpacing(
            QSizePolicy.ControlTypes.DefaultType,
            QSizePolicy.ControlTypes.ToolButton,
            Qt.Orientation.Horizontal,
            option),
        -1)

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
    #  void QStyle::polish(QPalette &palette)
    palette = QPalette(QColor(12, 34, 56))
    one.polish(palette)
    palette = QPalette(QColor(200, 100, 50))
    other.polish(palette)

  def test_unpolish(self) -> None:
    """What 'unpolish' answers."""
    one, other = self.one, self.other
    #  void QStyle::unpolish(QWidget *widget)
    widget = QWidget()
    one.unpolish(widget)
    widget2 = QWidget()
    other.unpolish(widget2)

  def test_draw_item_text(self) -> None:
    """What 'drawItemText' answers."""
    one, other = self.one, self.other
    #  void QStyle::drawItemText(QPainter *painter, const QRect &rect, int
    #      flags, const QPalette &pal, bool enabled, const QString &text,
    #      QPalette::ColorRole textRole) const
    painter = QPainter(QPixmap(40, 30))
    one.drawItemText(
        painter,
        QRect(2, 3, 40, 30),
        2,
        QPalette(QColor(12, 34, 56)),
        True,
        'Hello World',
        QPalette.ColorRole.Button)
    painter2 = QPainter(QPixmap(40, 30))
    other.drawItemText(
        painter2,
        QRect(-5, 10, 25, 15),
        3,
        QPalette(QColor(200, 100, 50)),
        False,
        'abcdefgh',
        QPalette.ColorRole.Accent)
    painter3 = QPainter(QPixmap(40, 30))
    one.drawItemText(
        painter3,
        QRect(2, 3, 40, 30),
        2,
        QPalette(QColor(12, 34, 56)),
        True,
        'Hello World')

  def test_draw_item_pixmap(self) -> None:
    """What 'drawItemPixmap' answers."""
    one, other = self.one, self.other
    #  void QStyle::drawItemPixmap(QPainter *painter, const QRect &rect, int
    #      alignment, const QPixmap &pixmap) const
    painter = QPainter(QPixmap(40, 30))
    one.drawItemPixmap(
        painter,
        QRect(2, 3, 40, 30),
        2,
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))))
    painter2 = QPainter(QPixmap(40, 30))
    other.drawItemPixmap(
        painter2,
        QRect(-5, 10, 25, 15),
        3,
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 '))))

  def test_draw_primitive(self) -> None:
    """What 'drawPrimitive' answers."""
    one, other = self.one, self.other
    #  void QStyle::drawPrimitive(PrimitiveElement pe, const QStyleOption
    #      *opt, QPainter *p, const QWidget *w) const
    p = QPainter(QPixmap(40, 30))
    w = QWidget()
    one.drawPrimitive(
        QStyle.PrimitiveElement.PE_FrameDefaultButton, QStyleOption(), p, w)
    p2 = QPainter(QPixmap(40, 30))
    w2 = QWidget()
    other.drawPrimitive(
        QStyle.PrimitiveElement.PE_CustomBase, QStyleOption(), p2, w2)

  def test_draw_control(self) -> None:
    """What 'drawControl' answers."""
    one, other = self.one, self.other
    #  void QStyle::drawControl(ControlElement element, const QStyleOption
    #      *opt, QPainter *p, const QWidget *w) const
    p = QPainter(QPixmap(40, 30))
    w = QWidget()
    one.drawControl(
        QStyle.ControlElement.CE_PushButtonBevel, QStyleOption(), p, w)
    p2 = QPainter(QPixmap(40, 30))
    w2 = QWidget()
    other.drawControl(
        QStyle.ControlElement.CE_CustomBase, QStyleOption(), p2, w2)

  def test_draw_complex_control(self) -> None:
    """What 'drawComplexControl' answers."""
    one, other = self.one, self.other
    #  void QStyle::drawComplexControl(ComplexControl cc, const
    #      QStyleOptionComplex *opt, QPainter *p, const QWidget *widget)
    #      const
    p = QPainter(QPixmap(40, 30))
    widget = QWidget()
    one.drawComplexControl(
        QStyle.ComplexControl.CC_ComboBox, QStyleOptionComplex(), p, widget)
    p2 = QPainter(QPixmap(40, 30))
    widget2 = QWidget()
    other.drawComplexControl(
        QStyle.ComplexControl.CC_CustomBase,
        QStyleOptionComplex(),
        p2,
        widget2)

class TestQStyleOfQt(TestQStyle):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
