"""
TestQProxyStyle asks each function of QProxyStyle what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QEvent, QPoint, QRect, QSize
from cutienator.QtCore import QSizeF, Qt
from cutienator.QtGui import QColor, QIcon, QImage, QPainter, QPalette
from cutienator.QtGui import QPixmap
from cutienator.QtWidgets import QApplication, QCommonStyle, QProxyStyle
from cutienator.QtWidgets import QSizePolicy, QStyle, QStyleOption
from cutienator.QtWidgets import QStyleOptionComplex, QWidget

from tests.charon_test import CharonTest


class TestQProxyStyle(CharonTest):
  """The functions of QProxyStyle."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QProxyStyle()
    self.other = QProxyStyle()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QProxyStyle::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QProxyStyle.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QProxyStyle.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QProxyStyle.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QProxyStyle.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QProxyStyle::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_size_from_contents(self) -> None:
    """What 'sizeFromContents' answers."""
    one, other = self.one, self.other
    #  QSize QProxyStyle::sizeFromContents(ContentsType type, const
    #      QStyleOption *option, const QSize &size, const QWidget *widget)
    #      const
    widget = QWidget()
    one.sizeFromContents(
        QStyle.ContentsType.CT_CheckBox,
        QStyleOption(),
        QSize(30, 20),
        widget)
    widget2 = QWidget()
    self.assertAnswer(
        other.sizeFromContents(
            QStyle.ContentsType.CT_CustomBase,
            QStyleOption(),
            QSize(7, 45),
            widget2),
        QSize(7, 45))

  def test_sub_element_rect(self) -> None:
    """What 'subElementRect' answers."""
    one, other = self.one, self.other
    #  QRect QProxyStyle::subElementRect(SubElement element, const
    #      QStyleOption *option, const QWidget *widget) const
    widget = QWidget()
    one.subElementRect(
        QStyle.SubElement.SE_PushButtonFocusRect, QStyleOption(), widget)
    widget2 = QWidget()
    self.assertAnswer(
        other.subElementRect(
            QStyle.SubElement.SE_CustomBase, QStyleOption(), widget2),
        QRect(0, 0, 0, 0))

  def test_sub_control_rect(self) -> None:
    """What 'subControlRect' answers."""
    one, other = self.one, self.other
    #  QRect QProxyStyle::subControlRect(ComplexControl cc, const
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

  def test_item_pixmap_rect(self) -> None:
    """What 'itemPixmapRect' answers."""
    one, other = self.one, self.other
    #  QRect QProxyStyle::itemPixmapRect(const QRect &r, int flags, const
    #      QPixmap &pixmap) const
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

  def test_hit_test_complex_control(self) -> None:
    """What 'hitTestComplexControl' answers."""
    one, other = self.one, self.other
    #  SubControl QProxyStyle::hitTestComplexControl(ComplexControl control,
    #      const QStyleOptionComplex *option, const QPoint &pos, const
    #      QWidget *widget) const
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
    self.assertAnswer(
        one.hitTestComplexControl(
            QStyle.ComplexControl.CC_ComboBox,
            QStyleOptionComplex(),
            QPoint(3, -4)),
        QStyle.SubControl.SC_None)

  def test_pixel_metric(self) -> None:
    """What 'pixelMetric' answers."""
    one, other = self.one, self.other
    #  int QProxyStyle::pixelMetric(PixelMetric metric, const QStyleOption
    #      *option, const QWidget *widget) const
    widget = QWidget()
    one.pixelMetric(
        QStyle.PixelMetric.PM_ButtonDefaultIndicator, QStyleOption(), widget)
    widget2 = QWidget()
    self.assertAnswer(
        other.pixelMetric(
            QStyle.PixelMetric.PM_CustomBase, QStyleOption(), widget2),
        0)

  def test_layout_spacing(self) -> None:
    """What 'layoutSpacing' answers."""
    one, other = self.one, self.other
    #  int QProxyStyle::layoutSpacing(QSizePolicy::ControlType control1,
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

  def test_standard_icon(self) -> None:
    """What 'standardIcon' answers."""
    one, other = self.one, self.other
    #  QIcon QProxyStyle::standardIcon(StandardPixmap standardIcon, const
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
    #  QPixmap QProxyStyle::standardPixmap(StandardPixmap standardPixmap,
    #      const QStyleOption *opt, const QWidget *widget) const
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
    #  QPixmap QProxyStyle::generatedIconPixmap(QIcon::Mode iconMode, const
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

  def test_standard_palette(self) -> None:
    """What 'standardPalette' answers."""
    one, other = self.one, self.other
    #  QPalette QProxyStyle::standardPalette() const
    given = one.standardPalette()
    self.assertIs(type(given), QPalette)
    given = other.standardPalette()
    self.assertIs(type(given), QPalette)

  def test_set_base_style(self) -> None:
    """What 'setBaseStyle' answers."""
    one, other = self.one, self.other
    #  void QProxyStyle::setBaseStyle(QStyle *style)
    style = QCommonStyle()
    one.setBaseStyle(style)
    self.assertEqual(len(one.children()), 1)
    style2 = QCommonStyle()
    other.setBaseStyle(style2)
    self.assertEqual(len(other.children()), 1)

  def test_made(self) -> None:
    """What a new QProxyStyle answers."""
    #  QProxyStyle::QProxyStyle(QStyle *style)
    style = QCommonStyle()
    made = QProxyStyle(style)
    self.assertEqual(len(made.children()), 1)
    style2 = QCommonStyle()
    made = QProxyStyle(style2)
    self.assertEqual(len(made.children()), 1)
    made = QProxyStyle()
    #  QProxyStyle::QProxyStyle(const QString &key)
    made = QProxyStyle('Hello World')
    made = QProxyStyle('abcdefgh')

  def test_draw_primitive(self) -> None:
    """What 'drawPrimitive' answers."""
    one, other = self.one, self.other
    #  void QProxyStyle::drawPrimitive(PrimitiveElement element, const
    #      QStyleOption *option, QPainter *painter, const QWidget *widget)
    #      const
    painter = QPainter(QPixmap(40, 30))
    widget = QWidget()
    one.drawPrimitive(
        QStyle.PrimitiveElement.PE_FrameDefaultButton,
        QStyleOption(),
        painter,
        widget)
    painter2 = QPainter(QPixmap(40, 30))
    widget2 = QWidget()
    other.drawPrimitive(
        QStyle.PrimitiveElement.PE_CustomBase,
        QStyleOption(),
        painter2,
        widget2)
    painter3 = QPainter(QPixmap(40, 30))
    one.drawPrimitive(
        QStyle.PrimitiveElement.PE_FrameDefaultButton,
        QStyleOption(),
        painter3)

  def test_draw_control(self) -> None:
    """What 'drawControl' answers."""
    one, other = self.one, self.other
    #  void QProxyStyle::drawControl(ControlElement element, const
    #      QStyleOption *option, QPainter *painter, const QWidget *widget)
    #      const
    painter = QPainter(QPixmap(40, 30))
    widget = QWidget()
    one.drawControl(
        QStyle.ControlElement.CE_PushButtonBevel,
        QStyleOption(),
        painter,
        widget)
    painter2 = QPainter(QPixmap(40, 30))
    widget2 = QWidget()
    other.drawControl(
        QStyle.ControlElement.CE_CustomBase,
        QStyleOption(),
        painter2,
        widget2)
    painter3 = QPainter(QPixmap(40, 30))
    one.drawControl(
        QStyle.ControlElement.CE_PushButtonBevel, QStyleOption(), painter3)

  def test_draw_complex_control(self) -> None:
    """What 'drawComplexControl' answers."""
    one, other = self.one, self.other
    #  void QProxyStyle::drawComplexControl(ComplexControl control, const
    #      QStyleOptionComplex *option, QPainter *painter, const QWidget
    #      *widget) const
    painter = QPainter(QPixmap(40, 30))
    widget = QWidget()
    one.drawComplexControl(
        QStyle.ComplexControl.CC_ComboBox,
        QStyleOptionComplex(),
        painter,
        widget)
    painter2 = QPainter(QPixmap(40, 30))
    widget2 = QWidget()
    other.drawComplexControl(
        QStyle.ComplexControl.CC_CustomBase,
        QStyleOptionComplex(),
        painter2,
        widget2)
    painter3 = QPainter(QPixmap(40, 30))
    one.drawComplexControl(
        QStyle.ComplexControl.CC_ComboBox, QStyleOptionComplex(), painter3)

  def test_draw_item_text(self) -> None:
    """What 'drawItemText' answers."""
    one, other = self.one, self.other
    #  void QProxyStyle::drawItemText(QPainter *painter, const QRect &rect,
    #      int flags, const QPalette &pal, bool enabled, const QString &text,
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
    #  void QProxyStyle::drawItemPixmap(QPainter *painter, const QRect &rect,
    #      int alignment, const QPixmap &pixmap) const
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

  def test_polish(self) -> None:
    """What 'polish' answers."""
    one, other = self.one, self.other
    #  void QProxyStyle::polish(QWidget *widget)
    widget = QWidget()
    one.polish(widget)
    self.assertEqual(len(one.children()), 1)
    widget2 = QWidget()
    other.polish(widget2)
    self.assertEqual(len(other.children()), 1)
    #  void QProxyStyle::polish(QPalette &pal)
    pal = QPalette(QColor(12, 34, 56))
    one.polish(pal)
    pal = QPalette(QColor(200, 100, 50))
    other.polish(pal)

  def test_unpolish(self) -> None:
    """What 'unpolish' answers."""
    one, other = self.one, self.other
    #  void QProxyStyle::unpolish(QWidget *widget)
    widget = QWidget()
    one.unpolish(widget)
    self.assertEqual(len(one.children()), 1)
    widget2 = QWidget()
    other.unpolish(widget2)
    self.assertEqual(len(other.children()), 1)

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QProxyStyle::event(QEvent *e)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), False)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), False)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), False)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), False)

class TestQProxyStyleOfQt(TestQProxyStyle):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
