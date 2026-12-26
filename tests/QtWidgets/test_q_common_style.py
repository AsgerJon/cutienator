"""
TestQCommonStyle asks each function of QCommonStyle what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QPoint, QRect, QSize, QSizeF, Qt
from cutienator.QtGui import QColor, QIcon, QImage, QPainter, QPalette
from cutienator.QtGui import QPixmap
from cutienator.QtWidgets import QApplication, QCommonStyle, QSizePolicy
from cutienator.QtWidgets import QStyle, QStyleOption, QStyleOptionComplex
from cutienator.QtWidgets import QWidget

from tests.charon_test import CharonTest


class TestQCommonStyle(CharonTest):
  """The functions of QCommonStyle."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCommonStyle()
    self.other = QCommonStyle()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QCommonStyle::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QCommonStyle.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QCommonStyle.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QCommonStyle.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QCommonStyle.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QCommonStyle::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_sub_element_rect(self) -> None:
    """What 'subElementRect' answers."""
    one, other = self.one, self.other
    #  QRect QCommonStyle::subElementRect(SubElement r, const QStyleOption
    #      *opt, const QWidget *widget) const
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
    self.assertAnswer(
        one.subElementRect(
            QStyle.SubElement.SE_PushButtonFocusRect, QStyleOption()),
        QRect(0, 0, 0, 0))

  def test_hit_test_complex_control(self) -> None:
    """What 'hitTestComplexControl' answers."""
    one, other = self.one, self.other
    #  SubControl QCommonStyle::hitTestComplexControl(ComplexControl cc,
    #      const QStyleOptionComplex *opt, const QPoint &pt, const QWidget
    #      *w) const
    w = QWidget()
    self.assertAnswer(
        one.hitTestComplexControl(
            QStyle.ComplexControl.CC_ComboBox,
            QStyleOptionComplex(),
            QPoint(3, -4),
            w),
        QStyle.SubControl.SC_None)
    w2 = QWidget()
    self.assertAnswer(
        other.hitTestComplexControl(
            QStyle.ComplexControl.CC_CustomBase,
            QStyleOptionComplex(),
            QPoint(-7, 5),
            w2),
        QStyle.SubControl.SC_None)
    self.assertAnswer(
        one.hitTestComplexControl(
            QStyle.ComplexControl.CC_ComboBox,
            QStyleOptionComplex(),
            QPoint(3, -4)),
        QStyle.SubControl.SC_None)

  def test_sub_control_rect(self) -> None:
    """What 'subControlRect' answers."""
    one, other = self.one, self.other
    #  QRect QCommonStyle::subControlRect(ComplexControl cc, const
    #      QStyleOptionComplex *opt, SubControl sc, const QWidget *w) const
    w = QWidget()
    self.assertAnswer(
        one.subControlRect(
            QStyle.ComplexControl.CC_ComboBox,
            QStyleOptionComplex(),
            QStyle.SubControl.SC_ScrollBarAddLine,
            w),
        QRect(0, 0, 0, 0))
    w2 = QWidget()
    self.assertAnswer(
        other.subControlRect(
            QStyle.ComplexControl.CC_CustomBase,
            QStyleOptionComplex(),
            QStyle.SubControl.SC_All,
            w2),
        QRect(0, 0, 0, 0))
    self.assertAnswer(
        one.subControlRect(
            QStyle.ComplexControl.CC_ComboBox,
            QStyleOptionComplex(),
            QStyle.SubControl.SC_ScrollBarAddLine),
        QRect(0, 0, 0, 0))

  def test_size_from_contents(self) -> None:
    """What 'sizeFromContents' answers."""
    one, other = self.one, self.other
    #  QSize QCommonStyle::sizeFromContents(ContentsType ct, const
    #      QStyleOption *opt, const QSize &contentsSize, const QWidget
    #      *widget) const
    widget = QWidget()
    self.assertAnswer(
        one.sizeFromContents(
            QStyle.ContentsType.CT_CheckBox,
            QStyleOption(),
            QSize(30, 20),
            widget),
        QSize(30, 20))
    widget2 = QWidget()
    self.assertAnswer(
        other.sizeFromContents(
            QStyle.ContentsType.CT_CustomBase,
            QStyleOption(),
            QSize(7, 45),
            widget2),
        QSize(7, 45))
    self.assertAnswer(
        one.sizeFromContents(
            QStyle.ContentsType.CT_CheckBox, QStyleOption(), QSize(30, 20)),
        QSize(30, 20))

  def test_pixel_metric(self) -> None:
    """What 'pixelMetric' answers."""
    one, other = self.one, self.other
    #  int QCommonStyle::pixelMetric(PixelMetric m, const QStyleOption *opt,
    #      const QWidget *widget) const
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
    self.assertAnswer(
        one.pixelMetric(QStyle.PixelMetric.PM_ButtonDefaultIndicator), 0)
    self.assertAnswer(
        one.pixelMetric(
            QStyle.PixelMetric.PM_ButtonDefaultIndicator, QStyleOption()),
        0)

  def test_standard_icon(self) -> None:
    """What 'standardIcon' answers."""
    one, other = self.one, self.other
    #  QIcon QCommonStyle::standardIcon(StandardPixmap standardIcon, const
    #      QStyleOption *opt, const QWidget *widget) const
    widget = QWidget()
    given = one.standardIcon(
        QStyle.StandardPixmap.SP_TitleBarMinButton, QStyleOption(), widget)
    self.assertIs(type(given), QIcon)
    self.assertAnswer(given.isNull(), False)
    widget2 = QWidget()
    given = other.standardIcon(
        QStyle.StandardPixmap.SP_CustomBase, QStyleOption(), widget2)
    self.assertIs(type(given), QIcon)
    given = one.standardIcon(QStyle.StandardPixmap.SP_TitleBarMinButton)
    self.assertIs(type(given), QIcon)
    self.assertAnswer(given.isNull(), False)
    given = one.standardIcon(
        QStyle.StandardPixmap.SP_TitleBarMinButton, QStyleOption())
    self.assertIs(type(given), QIcon)
    self.assertAnswer(given.isNull(), False)

  def test_standard_pixmap(self) -> None:
    """What 'standardPixmap' answers."""
    one, other = self.one, self.other
    #  QPixmap QCommonStyle::standardPixmap(StandardPixmap sp, const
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
    given = one.standardPixmap(QStyle.StandardPixmap.SP_TitleBarMinButton)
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
    given = one.standardPixmap(
        QStyle.StandardPixmap.SP_TitleBarMinButton, QStyleOption())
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

  def test_generated_icon_pixmap(self) -> None:
    """What 'generatedIconPixmap' answers."""
    one, other = self.one, self.other
    #  QPixmap QCommonStyle::generatedIconPixmap(QIcon::Mode iconMode, const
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
    #  int QCommonStyle::layoutSpacing(QSizePolicy::ControlType control1,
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
    self.assertAnswer(
        one.layoutSpacing(
            QSizePolicy.ControlType.DefaultType,
            QSizePolicy.ControlType.ToolButton,
            Qt.Orientation.Horizontal),
        -1)
    self.assertAnswer(
        one.layoutSpacing(
            QSizePolicy.ControlType.DefaultType,
            QSizePolicy.ControlType.ToolButton,
            Qt.Orientation.Horizontal,
            QStyleOption()),
        -1)

  def test_made(self) -> None:
    """What a new QCommonStyle answers."""
    #  QCommonStyle::QCommonStyle()
    made = QCommonStyle()

  def test_draw_primitive(self) -> None:
    """What 'drawPrimitive' answers."""
    one, other = self.one, self.other
    #  void QCommonStyle::drawPrimitive(PrimitiveElement pe, const
    #      QStyleOption *opt, QPainter *p, const QWidget *w) const
    p = QPainter(QPixmap(40, 30))
    w = QWidget()
    one.drawPrimitive(
        QStyle.PrimitiveElement.PE_FrameDefaultButton, QStyleOption(), p, w)
    p2 = QPainter(QPixmap(40, 30))
    w2 = QWidget()
    other.drawPrimitive(
        QStyle.PrimitiveElement.PE_CustomBase, QStyleOption(), p2, w2)
    p3 = QPainter(QPixmap(40, 30))
    one.drawPrimitive(
        QStyle.PrimitiveElement.PE_FrameDefaultButton, QStyleOption(), p3)

  def test_draw_control(self) -> None:
    """What 'drawControl' answers."""
    one, other = self.one, self.other
    #  void QCommonStyle::drawControl(ControlElement element, const
    #      QStyleOption *opt, QPainter *p, const QWidget *w) const
    p = QPainter(QPixmap(40, 30))
    w = QWidget()
    one.drawControl(
        QStyle.ControlElement.CE_PushButtonBevel, QStyleOption(), p, w)
    p2 = QPainter(QPixmap(40, 30))
    w2 = QWidget()
    other.drawControl(
        QStyle.ControlElement.CE_CustomBase, QStyleOption(), p2, w2)
    p3 = QPainter(QPixmap(40, 30))
    one.drawControl(
        QStyle.ControlElement.CE_PushButtonBevel, QStyleOption(), p3)

  def test_draw_complex_control(self) -> None:
    """What 'drawComplexControl' answers."""
    one, other = self.one, self.other
    #  void QCommonStyle::drawComplexControl(ComplexControl cc, const
    #      QStyleOptionComplex *opt, QPainter *p, const QWidget *w) const
    p = QPainter(QPixmap(40, 30))
    w = QWidget()
    one.drawComplexControl(
        QStyle.ComplexControl.CC_ComboBox, QStyleOptionComplex(), p, w)
    p2 = QPainter(QPixmap(40, 30))
    w2 = QWidget()
    other.drawComplexControl(
        QStyle.ComplexControl.CC_CustomBase, QStyleOptionComplex(), p2, w2)
    p3 = QPainter(QPixmap(40, 30))
    one.drawComplexControl(
        QStyle.ComplexControl.CC_ComboBox, QStyleOptionComplex(), p3)

  def test_polish(self) -> None:
    """What 'polish' answers."""
    one, other = self.one, self.other
    #  void QCommonStyle::polish(QPalette &a0)
    a0 = QPalette(QColor(12, 34, 56))
    one.polish(a0)
    a0 = QPalette(QColor(200, 100, 50))
    other.polish(a0)
    #  void QCommonStyle::polish(QWidget *widget)
    widget = QWidget()
    one.polish(widget)
    widget2 = QWidget()
    other.polish(widget2)

  def test_unpolish(self) -> None:
    """What 'unpolish' answers."""
    one, other = self.one, self.other
    #  void QCommonStyle::unpolish(QWidget *widget)
    widget = QWidget()
    one.unpolish(widget)
    widget2 = QWidget()
    other.unpolish(widget2)

class TestQCommonStyleOfQt(TestQCommonStyle):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
