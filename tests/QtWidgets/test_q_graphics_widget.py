"""
TestQGraphicsWidget asks each function of QGraphicsWidget what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QList, QMarginsF, QPointF, QRectF
from cutienator.QtCore import QSizeF, QVariant, Qt
from cutienator.QtGui import QAction, QCloseEvent, QColor, QFocusEvent, QFont
from cutienator.QtGui import QHideEvent, QKeySequence, QPainter, QPainterPath
from cutienator.QtGui import QPalette, QPixmap, QShowEvent, QTransform
from cutienator.QtWidgets import QApplication, QCommonStyle, QGraphicsItem
from cutienator.QtWidgets import QGraphicsLinearLayout, QGraphicsRectItem
from cutienator.QtWidgets import QGraphicsSceneHoverEvent
from cutienator.QtWidgets import QGraphicsSceneMoveEvent
from cutienator.QtWidgets import QGraphicsSceneResizeEvent, QGraphicsWidget
from cutienator.QtWidgets import QStyleOption, QStyleOptionGraphicsItem
from cutienator.QtWidgets import QWidget

from tests.charon_test import CharonTest


class TestQGraphicsWidget(CharonTest):
  """The functions of QGraphicsWidget."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphicsWidget()
    self.other = QGraphicsWidget()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QGraphicsWidget::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QGraphicsWidget.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QGraphicsWidget.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QGraphicsWidget.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QGraphicsWidget.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QGraphicsWidget::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_layout(self) -> None:
    """What 'layout' answers."""
    one, other = self.one, self.other
    #  QGraphicsLayout *QGraphicsWidget::layout() const
    self.assertIsNone(one.layout())
    self.assertIsNone(other.layout())

  def test_layout_direction(self) -> None:
    """What 'layoutDirection' answers."""
    one, other = self.one, self.other
    #  Qt::LayoutDirection QGraphicsWidget::layoutDirection() const
    self.assertAnswer(one.layoutDirection(), Qt.LayoutDirection.LeftToRight)
    self.assertAnswer(
        other.layoutDirection(), Qt.LayoutDirection.LeftToRight)

  def test_palette(self) -> None:
    """What 'palette' answers."""
    one, other = self.one, self.other
    #  QPalette QGraphicsWidget::palette() const
    given = one.palette()
    self.assertIs(type(given), QPalette)
    given = other.palette()
    self.assertIs(type(given), QPalette)

  def test_auto_fill_background(self) -> None:
    """What 'autoFillBackground' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsWidget::autoFillBackground() const
    self.assertAnswer(one.autoFillBackground(), False)
    self.assertAnswer(other.autoFillBackground(), False)

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other = self.one, self.other
    #  QSizeF QGraphicsWidget::size() const
    self.assertAnswer(one.size(), QSizeF(0.0, 0.0))
    self.assertAnswer(other.size(), QSizeF(0.0, 0.0))

  def test_rect(self) -> None:
    """What 'rect' answers."""
    one, other = self.one, self.other
    #  QRectF QGraphicsWidget::rect() const
    self.assertAnswer(one.rect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.rect(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_window_frame_geometry(self) -> None:
    """What 'windowFrameGeometry' answers."""
    one, other = self.one, self.other
    #  QRectF QGraphicsWidget::windowFrameGeometry() const
    self.assertAnswer(one.windowFrameGeometry(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(
        other.windowFrameGeometry(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_window_frame_rect(self) -> None:
    """What 'windowFrameRect' answers."""
    one, other = self.one, self.other
    #  QRectF QGraphicsWidget::windowFrameRect() const
    self.assertAnswer(one.windowFrameRect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.windowFrameRect(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_window_flags(self) -> None:
    """What 'windowFlags' answers."""
    one, other = self.one, self.other
    #  Qt::WindowFlags QGraphicsWidget::windowFlags() const
    self.assertAnswer(one.windowFlags(), Qt.WindowFlags.Widget)
    self.assertAnswer(other.windowFlags(), Qt.WindowFlags.Widget)

  def test_window_type(self) -> None:
    """What 'windowType' answers."""
    one, other = self.one, self.other
    #  Qt::WindowType QGraphicsWidget::windowType() const
    self.assertAnswer(one.windowType(), Qt.WindowType.Widget)
    self.assertAnswer(other.windowType(), Qt.WindowType.Widget)

  def test_is_active_window(self) -> None:
    """What 'isActiveWindow' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsWidget::isActiveWindow() const
    self.assertAnswer(one.isActiveWindow(), False)
    self.assertAnswer(other.isActiveWindow(), False)

  def test_window_title(self) -> None:
    """What 'windowTitle' answers."""
    one, other = self.one, self.other
    #  QString QGraphicsWidget::windowTitle() const
    self.assertAnswer(one.windowTitle(), '')
    self.assertAnswer(other.windowTitle(), '')

  def test_focus_policy(self) -> None:
    """What 'focusPolicy' answers."""
    one, other = self.one, self.other
    #  Qt::FocusPolicy QGraphicsWidget::focusPolicy() const
    self.assertAnswer(one.focusPolicy(), Qt.FocusPolicy.NoFocus)
    self.assertAnswer(other.focusPolicy(), Qt.FocusPolicy.NoFocus)

  def test_focus_widget(self) -> None:
    """What 'focusWidget' answers."""
    one, other = self.one, self.other
    #  QGraphicsWidget *QGraphicsWidget::focusWidget() const
    self.assertIsNone(one.focusWidget())
    self.assertIsNone(other.focusWidget())

  def test_actions(self) -> None:
    """What 'actions' answers."""
    one, other = self.one, self.other
    #  QList<QAction *> QGraphicsWidget::actions() const
    self.assertEqual(len(one.actions()), 0)
    self.assertEqual(len(other.actions()), 0)

  def test_test_attribute(self) -> None:
    """What 'testAttribute' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsWidget::testAttribute(Qt::WidgetAttribute attribute)
    #      const
    self.assertAnswer(
        one.testAttribute(Qt.WidgetAttribute.WA_UnderMouse), False)
    self.assertAnswer(
        other.testAttribute(Qt.WidgetAttribute.WA_AttributeCount), False)
    self.assertAnswer(
        one.testAttribute(Qt.WidgetAttribute.WA_QuitOnClose), False)
    self.assertAnswer(
        other.testAttribute(Qt.WidgetAttribute.WA_RightToLeft), False)

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  int QGraphicsWidget::type() const
    self.assertAnswer(one.type(), 11)
    self.assertAnswer(other.type(), 11)

  def test_bounding_rect(self) -> None:
    """What 'boundingRect' answers."""
    one, other = self.one, self.other
    #  QRectF QGraphicsWidget::boundingRect() const
    self.assertAnswer(one.boundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.boundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_shape(self) -> None:
    """What 'shape' answers."""
    one, other = self.one, self.other
    #  QPainterPath QGraphicsWidget::shape() const
    given = one.shape()
    self.assertIs(type(given), QPainterPath)
    given = other.shape()
    self.assertIs(type(given), QPainterPath)

  def test_size_hint(self) -> None:
    """What 'sizeHint' answers."""
    one, other = self.one, self.other
    #  QSizeF QGraphicsWidget::sizeHint(Qt::SizeHint which, const QSizeF
    #      &constraint) const
    self.assertAnswer(
        one.sizeHint(Qt.SizeHint.PreferredSize, QSizeF(2.5, 4.0)),
        QSizeF(50.0, 50.0))
    self.assertAnswer(
        other.sizeHint(Qt.SizeHint.MinimumDescent, QSizeF(6.25, 1.5)),
        QSizeF(-1.0, -1.0))
    self.assertAnswer(
        one.sizeHint(Qt.SizeHint.PreferredSize), QSizeF(50.0, 50.0))

  def test_window_frame_section_at(self) -> None:
    """What 'windowFrameSectionAt' answers."""
    one, other = self.one, self.other
    #  Qt::WindowFrameSection QGraphicsWidget::windowFrameSectionAt(const
    #      QPointF &pos) const
    self.assertAnswer(
        one.windowFrameSectionAt(QPointF(1.5, -2.0)),
        Qt.WindowFrameSection.NoSection)
    self.assertAnswer(
        other.windowFrameSectionAt(QPointF(-0.75, 3.25)),
        Qt.WindowFrameSection.NoSection)

  def test_set_layout(self) -> None:
    """What 'setLayout' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::setLayout(QGraphicsLayout *layout)
    layout = QGraphicsLinearLayout()
    one.setLayout(layout)
    self.assertAnswer(one.minimumSize(), QSizeF(18.0, 18.0))
    self.assertAnswer(one.minimumWidth(), 18.0)
    self.assertAnswer(one.minimumHeight(), 18.0)
    self.assertAnswer(one.preferredSize(), QSizeF(18.0, 18.0))
    self.assertAnswer(one.preferredWidth(), 18.0)
    self.assertAnswer(one.preferredHeight(), 18.0)
    layout2 = QGraphicsLinearLayout()
    other.setLayout(layout2)
    self.assertAnswer(other.minimumSize(), QSizeF(18.0, 18.0))
    self.assertAnswer(other.minimumWidth(), 18.0)
    self.assertAnswer(other.minimumHeight(), 18.0)
    self.assertAnswer(other.preferredSize(), QSizeF(18.0, 18.0))
    self.assertAnswer(other.preferredWidth(), 18.0)
    self.assertAnswer(other.preferredHeight(), 18.0)

  def test_set_layout_direction(self) -> None:
    """What 'setLayoutDirection' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::setLayoutDirection(Qt::LayoutDirection
    #      direction)
    one.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
    self.assertAnswer(one.layoutDirection(), Qt.LayoutDirection.RightToLeft)
    other.setLayoutDirection(Qt.LayoutDirection.LayoutDirectionAuto)

  def test_set_style(self) -> None:
    """What 'setStyle' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::setStyle(QStyle *style)
    style = QCommonStyle()
    one.setStyle(style)
    style2 = QCommonStyle()
    other.setStyle(style2)

  def test_set_font(self) -> None:
    """What 'setFont' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::setFont(const QFont &font)
    one.setFont(QFont('Hello World', 12))
    self.assertAnswer(one.font(), QFont('Hello World', 12, 400, False))
    other.setFont(QFont('abcdefgh', 9, 75))
    self.assertAnswer(other.font(), QFont('abcdefgh', 9, 75, False))

  def test_set_palette(self) -> None:
    """What 'setPalette' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::setPalette(const QPalette &palette)
    one.setPalette(QPalette(QColor(12, 34, 56)))
    other.setPalette(QPalette(QColor(200, 100, 50)))

  def test_set_auto_fill_background(self) -> None:
    """What 'setAutoFillBackground' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::setAutoFillBackground(bool enabled)
    one.setAutoFillBackground(True)
    self.assertAnswer(one.autoFillBackground(), True)
    other.setAutoFillBackground(False)

  def test_set_geometry(self) -> None:
    """What 'setGeometry' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::setGeometry(const QRectF &rect)
    one.setGeometry(QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.size(), QSizeF(40.0, 30.5))
    self.assertAnswer(one.rect(), QRectF(0.0, 0.0, 40.0, 30.5))
    self.assertAnswer(
        one.windowFrameGeometry(), QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.windowFrameRect(), QRectF(0.0, 0.0, 40.0, 30.5))
    self.assertAnswer(one.boundingRect(), QRectF(0.0, 0.0, 40.0, 30.5))
    self.assertAnswer(one.pos(), QPointF(1.5, 2.0))
    self.assertAnswer(one.x(), 1.5)
    self.assertAnswer(one.y(), 2.0)
    self.assertAnswer(one.scenePos(), QPointF(1.5, 2.0))
    self.assertAnswer(
        one.sceneTransform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 1.5, 2.0, 1.0))
    self.assertAnswer(one.sceneBoundingRect(), QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.geometry(), QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.contentsRect(), QRectF(0.0, 0.0, 40.0, 30.5))
    other.setGeometry(QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(other.size(), QSizeF(25.0, 15.0))
    self.assertAnswer(other.rect(), QRectF(0.0, 0.0, 25.0, 15.0))
    self.assertAnswer(
        other.windowFrameGeometry(), QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(other.windowFrameRect(), QRectF(0.0, 0.0, 25.0, 15.0))
    self.assertAnswer(other.boundingRect(), QRectF(0.0, 0.0, 25.0, 15.0))
    self.assertAnswer(other.pos(), QPointF(-5.25, 10.0))
    self.assertAnswer(other.x(), -5.25)
    self.assertAnswer(other.y(), 10.0)
    self.assertAnswer(other.scenePos(), QPointF(-5.25, 10.0))
    self.assertAnswer(
        other.sceneTransform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, -5.25, 10.0, 1.0))
    self.assertAnswer(
        other.sceneBoundingRect(), QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(other.geometry(), QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(other.contentsRect(), QRectF(0.0, 0.0, 25.0, 15.0))
    #  void QGraphicsWidget::setGeometry(qreal x, qreal y, qreal w, qreal h)
    one.setGeometry(1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(one.size(), QSizeF(3.0, 0.0))
    self.assertAnswer(one.rect(), QRectF(0.0, 0.0, 3.0, 0.0))
    self.assertAnswer(one.windowFrameGeometry(), QRectF(1.5, 0.25, 3.0, 0.0))
    self.assertAnswer(one.windowFrameRect(), QRectF(0.0, 0.0, 3.0, 0.0))
    self.assertAnswer(one.boundingRect(), QRectF(0.0, 0.0, 3.0, 0.0))
    self.assertAnswer(one.pos(), QPointF(1.5, 0.25))
    self.assertAnswer(one.y(), 0.25)
    self.assertAnswer(one.scenePos(), QPointF(1.5, 0.25))
    self.assertAnswer(
        one.sceneTransform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 1.5, 0.25, 1.0))
    self.assertAnswer(one.sceneBoundingRect(), QRectF(1.5, 0.25, 3.0, 0.0))
    self.assertAnswer(one.geometry(), QRectF(1.5, 0.25, 3.0, 0.0))
    self.assertAnswer(one.contentsRect(), QRectF(0.0, 0.0, 3.0, 0.0))
    other.setGeometry(0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(other.size(), QSizeF(0.0, 1.5))
    self.assertAnswer(other.rect(), QRectF(0.0, 0.0, 0.0, 1.5))
    self.assertAnswer(
        other.windowFrameGeometry(), QRectF(0.25, 3.0, 0.0, 1.5))
    self.assertAnswer(other.windowFrameRect(), QRectF(0.0, 0.0, 0.0, 1.5))
    self.assertAnswer(other.boundingRect(), QRectF(0.0, 0.0, 0.0, 1.5))
    self.assertAnswer(other.pos(), QPointF(0.25, 3.0))
    self.assertAnswer(other.x(), 0.25)
    self.assertAnswer(other.y(), 3.0)
    self.assertAnswer(other.scenePos(), QPointF(0.25, 3.0))
    self.assertAnswer(
        other.sceneTransform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.25, 3.0, 1.0))
    self.assertAnswer(other.sceneBoundingRect(), QRectF(0.25, 3.0, 0.0, 1.5))
    self.assertAnswer(other.geometry(), QRectF(0.25, 3.0, 0.0, 1.5))
    self.assertAnswer(other.contentsRect(), QRectF(0.0, 0.0, 0.0, 1.5))

  def test_set_contents_margins(self) -> None:
    """What 'setContentsMargins' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::setContentsMargins(qreal left, qreal top, qreal
    #      right, qreal bottom)
    one.setContentsMargins(1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(one.contentsRect(), QRectF(1.5, 0.25, -4.5, 2.25))
    other.setContentsMargins(0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(other.contentsRect(), QRectF(0.25, 3.0, 2.25, -4.5))
    #  void QGraphicsWidget::setContentsMargins(QMarginsF margins)
    one.setContentsMargins(QMarginsF(1.5, 2.0, 3.25, 4.0))
    self.assertAnswer(one.contentsRect(), QRectF(1.5, 2.0, -4.75, -6.0))
    other.setContentsMargins(QMarginsF(9.0, 7.5, 5.0, 6.25))
    self.assertAnswer(other.contentsRect(), QRectF(9.0, 7.5, -14.0, -13.75))

  def test_set_window_frame_margins(self) -> None:
    """What 'setWindowFrameMargins' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::setWindowFrameMargins(qreal left, qreal top,
    #      qreal right, qreal bottom)
    one.setWindowFrameMargins(1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(
        one.windowFrameGeometry(), QRectF(-1.5, -0.25, 4.5, -2.25))
    self.assertAnswer(one.windowFrameRect(), QRectF(-1.5, -0.25, 4.5, -2.25))
    self.assertAnswer(one.boundingRect(), QRectF(-1.5, -0.25, 4.5, -2.25))
    self.assertAnswer(
        one.sceneBoundingRect(), QRectF(-1.5, -0.25, 4.5, -2.25))
    other.setWindowFrameMargins(0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(
        other.windowFrameGeometry(), QRectF(-0.25, -3.0, -2.25, 4.5))
    self.assertAnswer(
        other.windowFrameRect(), QRectF(-0.25, -3.0, -2.25, 4.5))
    self.assertAnswer(other.boundingRect(), QRectF(-0.25, -3.0, -2.25, 4.5))
    self.assertAnswer(
        other.sceneBoundingRect(), QRectF(-0.25, -3.0, -2.25, 4.5))
    #  void QGraphicsWidget::setWindowFrameMargins(QMarginsF margins)
    one.setWindowFrameMargins(QMarginsF(1.5, 2.0, 3.25, 4.0))
    self.assertAnswer(
        one.windowFrameGeometry(), QRectF(-1.5, -2.0, 4.75, 6.0))
    self.assertAnswer(one.windowFrameRect(), QRectF(-1.5, -2.0, 4.75, 6.0))
    self.assertAnswer(one.boundingRect(), QRectF(-1.5, -2.0, 4.75, 6.0))
    self.assertAnswer(one.sceneBoundingRect(), QRectF(-1.5, -2.0, 4.75, 6.0))
    other.setWindowFrameMargins(QMarginsF(9.0, 7.5, 5.0, 6.25))
    self.assertAnswer(
        other.windowFrameGeometry(), QRectF(-9.0, -7.5, 14.0, 13.75))
    self.assertAnswer(
        other.windowFrameRect(), QRectF(-9.0, -7.5, 14.0, 13.75))
    self.assertAnswer(other.boundingRect(), QRectF(-9.0, -7.5, 14.0, 13.75))
    self.assertAnswer(
        other.sceneBoundingRect(), QRectF(-9.0, -7.5, 14.0, 13.75))

  def test_set_window_flags(self) -> None:
    """What 'setWindowFlags' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::setWindowFlags(Qt::WindowFlags wFlags)
    one.setWindowFlags(Qt.WindowFlags.Window)
    self.assertAnswer(
        one.windowFlags(),
        Qt.WindowFlags.Window |
        Qt.WindowFlags.WindowTitleHint |
        Qt.WindowFlags.WindowSystemMenuHint |
        Qt.WindowFlags.WindowMinimizeButtonHint |
        Qt.WindowFlags.WindowMaximizeButtonHint)
    self.assertAnswer(one.windowType(), Qt.WindowType.Window)
    self.assertAnswer(one.isWindow(), True)
    self.assertAnswer(one.isPanel(), True)
    self.assertAnswer(
        one.flags(),
        QGraphicsItem.GraphicsItemFlags.ItemUsesExtendedStyleOption |
        QGraphicsItem.GraphicsItemFlags.ItemSendsGeometryChanges |
        QGraphicsItem.GraphicsItemFlags.ItemIsPanel)
    other.setWindowFlags(Qt.WindowFlags.WindowFullscreenButtonHint)
    self.assertAnswer(
        other.windowFlags(), Qt.WindowFlags.WindowFullscreenButtonHint)

  def test_set_window_title(self) -> None:
    """What 'setWindowTitle' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::setWindowTitle(const QString &title)
    one.setWindowTitle('Hello World')
    self.assertAnswer(one.windowTitle(), 'Hello World')
    other.setWindowTitle('abcdefgh')
    self.assertAnswer(other.windowTitle(), 'abcdefgh')

  def test_set_focus_policy(self) -> None:
    """What 'setFocusPolicy' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::setFocusPolicy(Qt::FocusPolicy policy)
    one.setFocusPolicy(Qt.FocusPolicy.TabFocus)
    self.assertAnswer(one.focusPolicy(), Qt.FocusPolicy.TabFocus)
    self.assertAnswer(
        one.flags(),
        QGraphicsItem.GraphicsItemFlags.ItemIsFocusable |
        QGraphicsItem.GraphicsItemFlags.ItemUsesExtendedStyleOption |
        QGraphicsItem.GraphicsItemFlags.ItemSendsGeometryChanges)
    other.setFocusPolicy(Qt.FocusPolicy.WheelFocus)
    self.assertAnswer(other.focusPolicy(), Qt.FocusPolicy.WheelFocus)
    self.assertAnswer(
        other.flags(),
        QGraphicsItem.GraphicsItemFlags.ItemIsFocusable |
        QGraphicsItem.GraphicsItemFlags.ItemUsesExtendedStyleOption |
        QGraphicsItem.GraphicsItemFlags.ItemSendsGeometryChanges)

  def test_set_shortcut_enabled(self) -> None:
    """What 'setShortcutEnabled' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::setShortcutEnabled(int id, bool enabled)
    one.setShortcutEnabled(2, True)
    other.setShortcutEnabled(3, False)
    one.setShortcutEnabled(2)

  def test_set_shortcut_auto_repeat(self) -> None:
    """What 'setShortcutAutoRepeat' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::setShortcutAutoRepeat(int id, bool enabled)
    one.setShortcutAutoRepeat(2, True)
    other.setShortcutAutoRepeat(3, False)
    one.setShortcutAutoRepeat(2)

  def test_set_attribute(self) -> None:
    """What 'setAttribute' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::setAttribute(Qt::WidgetAttribute attribute, bool
    #      on)
    one.setAttribute(Qt.WidgetAttribute.WA_UnderMouse, True)
    other.setAttribute(Qt.WidgetAttribute.WA_AttributeCount, False)
    one.setAttribute(Qt.WidgetAttribute.WA_UnderMouse)

  def test_made(self) -> None:
    """What a new QGraphicsWidget answers."""
    #  QGraphicsWidget::QGraphicsWidget(QGraphicsItem *parent,
    #      Qt::WindowFlags wFlags)
    parent = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    made = QGraphicsWidget(parent, Qt.WindowFlags.Window)
    self.assertAnswer(
        made.windowFlags(),
        Qt.WindowFlags.Window |
        Qt.WindowFlags.WindowTitleHint |
        Qt.WindowFlags.WindowSystemMenuHint |
        Qt.WindowFlags.WindowMinimizeButtonHint |
        Qt.WindowFlags.WindowMaximizeButtonHint)
    self.assertAnswer(made.windowType(), Qt.WindowType.Window)
    self.assertAnswer(made.isWindow(), True)
    self.assertAnswer(made.isPanel(), True)
    self.assertAnswer(
        made.flags(),
        QGraphicsItem.GraphicsItemFlags.ItemUsesExtendedStyleOption |
        QGraphicsItem.GraphicsItemFlags.ItemSendsGeometryChanges |
        QGraphicsItem.GraphicsItemFlags.ItemIsPanel)
    parent2 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    made = QGraphicsWidget(
        parent2, Qt.WindowFlags.WindowFullscreenButtonHint)
    self.assertAnswer(
        made.windowFlags(), Qt.WindowFlags.WindowFullscreenButtonHint)
    made = QGraphicsWidget()
    parent3 = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    made = QGraphicsWidget(parent3)

  def test_adjust_size(self) -> None:
    """What 'adjustSize' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::adjustSize()
    one.adjustSize()
    self.assertAnswer(one.size(), QSizeF(50.0, 50.0))
    self.assertAnswer(one.rect(), QRectF(0.0, 0.0, 50.0, 50.0))
    self.assertAnswer(
        one.windowFrameGeometry(), QRectF(0.0, 0.0, 50.0, 50.0))
    self.assertAnswer(one.windowFrameRect(), QRectF(0.0, 0.0, 50.0, 50.0))
    self.assertAnswer(one.boundingRect(), QRectF(0.0, 0.0, 50.0, 50.0))
    self.assertAnswer(one.sceneBoundingRect(), QRectF(0.0, 0.0, 50.0, 50.0))
    self.assertAnswer(one.geometry(), QRectF(0.0, 0.0, 50.0, 50.0))
    self.assertAnswer(one.contentsRect(), QRectF(0.0, 0.0, 50.0, 50.0))
    other.adjustSize()
    self.assertAnswer(other.size(), QSizeF(50.0, 50.0))
    self.assertAnswer(other.rect(), QRectF(0.0, 0.0, 50.0, 50.0))
    self.assertAnswer(
        other.windowFrameGeometry(), QRectF(0.0, 0.0, 50.0, 50.0))
    self.assertAnswer(other.windowFrameRect(), QRectF(0.0, 0.0, 50.0, 50.0))
    self.assertAnswer(other.boundingRect(), QRectF(0.0, 0.0, 50.0, 50.0))
    self.assertAnswer(
        other.sceneBoundingRect(), QRectF(0.0, 0.0, 50.0, 50.0))
    self.assertAnswer(other.geometry(), QRectF(0.0, 0.0, 50.0, 50.0))
    self.assertAnswer(other.contentsRect(), QRectF(0.0, 0.0, 50.0, 50.0))

  def test_unset_layout_direction(self) -> None:
    """What 'unsetLayoutDirection' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::unsetLayoutDirection()
    one.unsetLayoutDirection()
    other.unsetLayoutDirection()

  def test_resize(self) -> None:
    """What 'resize' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::resize(const QSizeF &size)
    one.resize(QSizeF(2.5, 4.0))
    self.assertAnswer(one.size(), QSizeF(2.5, 4.0))
    self.assertAnswer(one.rect(), QRectF(0.0, 0.0, 2.5, 4.0))
    self.assertAnswer(one.windowFrameGeometry(), QRectF(0.0, 0.0, 2.5, 4.0))
    self.assertAnswer(one.windowFrameRect(), QRectF(0.0, 0.0, 2.5, 4.0))
    self.assertAnswer(one.boundingRect(), QRectF(0.0, 0.0, 2.5, 4.0))
    self.assertAnswer(one.sceneBoundingRect(), QRectF(0.0, 0.0, 2.5, 4.0))
    self.assertAnswer(one.geometry(), QRectF(0.0, 0.0, 2.5, 4.0))
    self.assertAnswer(one.contentsRect(), QRectF(0.0, 0.0, 2.5, 4.0))
    other.resize(QSizeF(6.25, 1.5))
    self.assertAnswer(other.size(), QSizeF(6.25, 1.5))
    self.assertAnswer(other.rect(), QRectF(0.0, 0.0, 6.25, 1.5))
    self.assertAnswer(
        other.windowFrameGeometry(), QRectF(0.0, 0.0, 6.25, 1.5))
    self.assertAnswer(other.windowFrameRect(), QRectF(0.0, 0.0, 6.25, 1.5))
    self.assertAnswer(other.boundingRect(), QRectF(0.0, 0.0, 6.25, 1.5))
    self.assertAnswer(other.sceneBoundingRect(), QRectF(0.0, 0.0, 6.25, 1.5))
    self.assertAnswer(other.geometry(), QRectF(0.0, 0.0, 6.25, 1.5))
    self.assertAnswer(other.contentsRect(), QRectF(0.0, 0.0, 6.25, 1.5))
    #  void QGraphicsWidget::resize(qreal w, qreal h)
    one.resize(1.5, 0.25)
    self.assertAnswer(one.size(), QSizeF(1.5, 0.25))
    self.assertAnswer(one.rect(), QRectF(0.0, 0.0, 1.5, 0.25))
    self.assertAnswer(one.windowFrameGeometry(), QRectF(0.0, 0.0, 1.5, 0.25))
    self.assertAnswer(one.windowFrameRect(), QRectF(0.0, 0.0, 1.5, 0.25))
    self.assertAnswer(one.boundingRect(), QRectF(0.0, 0.0, 1.5, 0.25))
    self.assertAnswer(one.sceneBoundingRect(), QRectF(0.0, 0.0, 1.5, 0.25))
    self.assertAnswer(one.geometry(), QRectF(0.0, 0.0, 1.5, 0.25))
    self.assertAnswer(one.contentsRect(), QRectF(0.0, 0.0, 1.5, 0.25))
    other.resize(0.25, 3.0)
    self.assertAnswer(other.size(), QSizeF(0.25, 3.0))
    self.assertAnswer(other.rect(), QRectF(0.0, 0.0, 0.25, 3.0))
    self.assertAnswer(
        other.windowFrameGeometry(), QRectF(0.0, 0.0, 0.25, 3.0))
    self.assertAnswer(other.windowFrameRect(), QRectF(0.0, 0.0, 0.25, 3.0))
    self.assertAnswer(other.boundingRect(), QRectF(0.0, 0.0, 0.25, 3.0))
    self.assertAnswer(other.sceneBoundingRect(), QRectF(0.0, 0.0, 0.25, 3.0))
    self.assertAnswer(other.geometry(), QRectF(0.0, 0.0, 0.25, 3.0))
    self.assertAnswer(other.contentsRect(), QRectF(0.0, 0.0, 0.25, 3.0))

  def test_get_contents_margins(self) -> None:
    """What 'getContentsMargins' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::getContentsMargins(qreal *left, qreal *top,
    #      qreal *right, qreal *bottom) const
    self.assertAnswer(one.getContentsMargins(), (0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.getContentsMargins(), (0.0, 0.0, 0.0, 0.0))

  def test_get_window_frame_margins(self) -> None:
    """What 'getWindowFrameMargins' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::getWindowFrameMargins(qreal *left, qreal *top,
    #      qreal *right, qreal *bottom) const
    self.assertAnswer(one.getWindowFrameMargins(), (0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.getWindowFrameMargins(), (0.0, 0.0, 0.0, 0.0))

  def test_unset_window_frame_margins(self) -> None:
    """What 'unsetWindowFrameMargins' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::unsetWindowFrameMargins()
    one.unsetWindowFrameMargins()
    other.unsetWindowFrameMargins()

  def test_grab_shortcut(self) -> None:
    """What 'grabShortcut' answers."""
    one, other = self.one, self.other
    #  int QGraphicsWidget::grabShortcut(const QKeySequence &sequence,
    #      Qt::ShortcutContext context)
    one.grabShortcut(
        QKeySequence('Ctrl+A'), Qt.ShortcutContext.WindowShortcut)
    other.grabShortcut(
        QKeySequence('Alt+F4'),
        Qt.ShortcutContext.WidgetWithChildrenShortcut)
    one.grabShortcut(QKeySequence('Ctrl+A'))

  def test_release_shortcut(self) -> None:
    """What 'releaseShortcut' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::releaseShortcut(int id)
    one.releaseShortcut(2)
    other.releaseShortcut(3)

  def test_add_action(self) -> None:
    """What 'addAction' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::addAction(QAction *action)
    action = QAction('Hello World')
    one.addAction(action)
    self.assertEqual(len(one.actions()), 1)
    action2 = QAction('abcdefgh')
    other.addAction(action2)
    self.assertEqual(len(other.actions()), 1)

  def test_add_actions(self) -> None:
    """What 'addActions' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::addActions(const QList<QAction *> &actions)
    one.addActions(QList[QAction]([QAction(), QAction()]))
    self.assertEqual(len(one.actions()), 2)
    other.addActions(QList[QAction]([QAction(), QAction()]))
    self.assertEqual(len(other.actions()), 2)

  def test_insert_actions(self) -> None:
    """What 'insertActions' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::insertActions(QAction *before, const
    #      QList<QAction *> &actions)
    before = QAction('Hello World')
    one.insertActions(before, QList[QAction]([QAction(), QAction()]))
    self.assertEqual(len(one.actions()), 2)
    before2 = QAction('abcdefgh')
    other.insertActions(before2, QList[QAction]([QAction(), QAction()]))
    self.assertEqual(len(other.actions()), 2)

  def test_insert_action(self) -> None:
    """What 'insertAction' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::insertAction(QAction *before, QAction *action)
    before = QAction('Hello World')
    action = QAction('Hello World')
    one.insertAction(before, action)
    self.assertEqual(len(one.actions()), 1)
    before2 = QAction('abcdefgh')
    action2 = QAction('abcdefgh')
    other.insertAction(before2, action2)
    self.assertEqual(len(other.actions()), 1)

  def test_remove_action(self) -> None:
    """What 'removeAction' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::removeAction(QAction *action)
    action = QAction('Hello World')
    one.removeAction(action)
    action2 = QAction('abcdefgh')
    other.removeAction(action2)

  def test_paint(self) -> None:
    """What 'paint' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::paint(QPainter *painter, const
    #      QStyleOptionGraphicsItem *option, QWidget *widget)
    painter = QPainter(QPixmap(40, 30))
    widget = QWidget()
    one.paint(painter, QStyleOptionGraphicsItem(), widget)
    painter2 = QPainter(QPixmap(40, 30))
    widget2 = QWidget()
    other.paint(painter2, QStyleOptionGraphicsItem(), widget2)
    painter3 = QPainter(QPixmap(40, 30))
    one.paint(painter3, QStyleOptionGraphicsItem())

  def test_paint_window_frame(self) -> None:
    """What 'paintWindowFrame' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::paintWindowFrame(QPainter *painter, const
    #      QStyleOptionGraphicsItem *option, QWidget *widget)
    painter = QPainter(QPixmap(40, 30))
    widget = QWidget()
    one.paintWindowFrame(painter, QStyleOptionGraphicsItem(), widget)
    painter2 = QPainter(QPixmap(40, 30))
    widget2 = QWidget()
    other.paintWindowFrame(painter2, QStyleOptionGraphicsItem(), widget2)
    painter3 = QPainter(QPixmap(40, 30))
    one.paintWindowFrame(painter3, QStyleOptionGraphicsItem())

  def test_geometry_changed(self) -> None:
    """What 'geometryChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::geometryChanged()
    self.assertEmits(one.geometryChanged, (), ())
    self.assertEmits(other.geometryChanged, (), ())

  def test_layout_changed(self) -> None:
    """What 'layoutChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::layoutChanged()
    self.assertEmits(one.layoutChanged, (), ())
    self.assertEmits(other.layoutChanged, (), ())

  def test_close(self) -> None:
    """What 'close' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsWidget::close()
    self.assertAnswer(one.close(), True)
    self.assertAnswer(one.isVisible(), False)
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(other.close(), True)
    self.assertAnswer(other.isVisible(), False)
    self.assertAnswer(other.isEmpty(), True)

  def test_init_style_option(self) -> None:
    """What 'initStyleOption' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::initStyleOption(QStyleOption *option) const
    option = QStyleOption()
    one.initStyleOption(option)
    option = QStyleOption()
    other.initStyleOption(option)

  def test_update_geometry(self) -> None:
    """What 'updateGeometry' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::updateGeometry()
    one.updateGeometry()
    other.updateGeometry()

  def test_item_change(self) -> None:
    """What 'itemChange' answers."""
    one, other = self.one, self.other
    #  QVariant QGraphicsWidget::itemChange(GraphicsItemChange change, const
    #      QVariant &value)
    self.assertAnswer(
        one.itemChange(
            QGraphicsItem.GraphicsItemChange.ItemVisibleChange, QVariant(5)),
        QVariant(5))
    self.assertAnswer(one.size(), QSizeF(50.0, 50.0))
    self.assertAnswer(one.rect(), QRectF(0.0, 0.0, 50.0, 50.0))
    self.assertAnswer(
        one.windowFrameGeometry(), QRectF(0.0, 0.0, 50.0, 50.0))
    self.assertAnswer(one.windowFrameRect(), QRectF(0.0, 0.0, 50.0, 50.0))
    self.assertAnswer(one.boundingRect(), QRectF(0.0, 0.0, 50.0, 50.0))
    self.assertAnswer(one.sceneBoundingRect(), QRectF(0.0, 0.0, 50.0, 50.0))
    self.assertAnswer(one.geometry(), QRectF(0.0, 0.0, 50.0, 50.0))
    self.assertAnswer(one.contentsRect(), QRectF(0.0, 0.0, 50.0, 50.0))
    self.assertAnswer(
        other.itemChange(
            QGraphicsItem.GraphicsItemChange
            .ItemTransformOriginPointHasChanged,
            QVariant('12')),
        QVariant('12'))

  def test_property_change(self) -> None:
    """What 'propertyChange' answers."""
    one, other = self.one, self.other
    #  QVariant QGraphicsWidget::propertyChange(const QString &propertyName,
    #      const QVariant &value)
    self.assertAnswer(
        one.propertyChange('Hello World', QVariant(5)), QVariant(5))
    self.assertAnswer(
        other.propertyChange('abcdefgh', QVariant('12')), QVariant('12'))

  def test_scene_event(self) -> None:
    """What 'sceneEvent' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsWidget::sceneEvent(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.sceneEvent(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.sceneEvent(event), False)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.sceneEvent(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.sceneEvent(event), False)

  def test_window_frame_event(self) -> None:
    """What 'windowFrameEvent' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsWidget::windowFrameEvent(QEvent *e)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.windowFrameEvent(e), True)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.windowFrameEvent(e), True)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.windowFrameEvent(e), True)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.windowFrameEvent(e), True)

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsWidget::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)

  def test_change_event(self) -> None:
    """What 'changeEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::changeEvent(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    one.changeEvent(event)
    event = QEvent(QEvent.Type.Leave)
    other.changeEvent(event)

  def test_close_event(self) -> None:
    """What 'closeEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::closeEvent(QCloseEvent *event)
    event = QCloseEvent()
    one.closeEvent(event)
    event = QCloseEvent()
    other.closeEvent(event)

  def test_focus_in_event(self) -> None:
    """What 'focusInEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::focusInEvent(QFocusEvent *event)
    event = QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusInEvent(event)
    event = QFocusEvent(QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusInEvent(event)

  def test_focus_next_prev_child(self) -> None:
    """What 'focusNextPrevChild' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsWidget::focusNextPrevChild(bool next)
    self.assertAnswer(one.focusNextPrevChild(True), False)
    self.assertAnswer(other.focusNextPrevChild(False), False)
    self.assertAnswer(one.focusNextPrevChild(True), False)
    self.assertAnswer(other.focusNextPrevChild(False), False)

  def test_focus_out_event(self) -> None:
    """What 'focusOutEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::focusOutEvent(QFocusEvent *event)
    event = QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusOutEvent(event)
    event = QFocusEvent(QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusOutEvent(event)

  def test_hide_event(self) -> None:
    """What 'hideEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::hideEvent(QHideEvent *event)
    event = QHideEvent()
    one.hideEvent(event)
    event = QHideEvent()
    other.hideEvent(event)

  def test_move_event(self) -> None:
    """What 'moveEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::moveEvent(QGraphicsSceneMoveEvent *event)
    event = QGraphicsSceneMoveEvent()
    one.moveEvent(event)
    event = QGraphicsSceneMoveEvent()
    other.moveEvent(event)

  def test_polish_event(self) -> None:
    """What 'polishEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::polishEvent()
    one.polishEvent()
    other.polishEvent()

  def test_resize_event(self) -> None:
    """What 'resizeEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::resizeEvent(QGraphicsSceneResizeEvent *event)
    event = QGraphicsSceneResizeEvent()
    one.resizeEvent(event)
    event = QGraphicsSceneResizeEvent()
    other.resizeEvent(event)

  def test_show_event(self) -> None:
    """What 'showEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::showEvent(QShowEvent *event)
    event = QShowEvent()
    one.showEvent(event)
    event = QShowEvent()
    other.showEvent(event)

  def test_hover_move_event(self) -> None:
    """What 'hoverMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::hoverMoveEvent(QGraphicsSceneHoverEvent *event)
    event = QGraphicsSceneHoverEvent(QEvent.Type.GraphicsSceneHoverEnter)
    one.hoverMoveEvent(event)
    event = QGraphicsSceneHoverEvent(QEvent.Type.GraphicsSceneHoverLeave)
    other.hoverMoveEvent(event)

  def test_hover_leave_event(self) -> None:
    """What 'hoverLeaveEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::hoverLeaveEvent(QGraphicsSceneHoverEvent *event)
    event = QGraphicsSceneHoverEvent(QEvent.Type.GraphicsSceneHoverEnter)
    one.hoverLeaveEvent(event)
    event = QGraphicsSceneHoverEvent(QEvent.Type.GraphicsSceneHoverLeave)
    other.hoverLeaveEvent(event)

  def test_grab_mouse_event(self) -> None:
    """What 'grabMouseEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::grabMouseEvent(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    one.grabMouseEvent(event)
    event = QEvent(QEvent.Type.Leave)
    other.grabMouseEvent(event)

  def test_ungrab_mouse_event(self) -> None:
    """What 'ungrabMouseEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::ungrabMouseEvent(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    one.ungrabMouseEvent(event)
    event = QEvent(QEvent.Type.Leave)
    other.ungrabMouseEvent(event)

  def test_grab_keyboard_event(self) -> None:
    """What 'grabKeyboardEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::grabKeyboardEvent(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    one.grabKeyboardEvent(event)
    event = QEvent(QEvent.Type.Leave)
    other.grabKeyboardEvent(event)

  def test_ungrab_keyboard_event(self) -> None:
    """What 'ungrabKeyboardEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsWidget::ungrabKeyboardEvent(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    one.ungrabKeyboardEvent(event)
    event = QEvent(QEvent.Type.Leave)
    other.ungrabKeyboardEvent(event)

class TestQGraphicsWidgetOfQt(TestQGraphicsWidget):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
