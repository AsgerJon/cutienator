"""
TestQWidget asks each function of QWidget what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QEvent, QList, QLocale, QMargins
from cutienator.QtCore import QMimeData, QObject, QPoint, QPointF, QRect
from cutienator.QtCore import QSize, QSizeF, QVariant, Qt
from cutienator.QtGui import QAction, QActionEvent, QBitmap, QCloseEvent
from cutienator.QtGui import QColor, QContextMenuEvent, QCursor
from cutienator.QtGui import QDragEnterEvent, QDragLeaveEvent, QDragMoveEvent
from cutienator.QtGui import QDropEvent, QEnterEvent, QFocusEvent, QFont
from cutienator.QtGui import QFontInfo, QFontMetrics, QHideEvent, QIcon
from cutienator.QtGui import QInputMethodEvent, QKeyEvent, QKeySequence
from cutienator.QtGui import QMouseEvent, QMoveEvent, QPaintDevice
from cutienator.QtGui import QPaintEvent, QPainter, QPalette, QPicture
from cutienator.QtGui import QPixmap, QRegion, QResizeEvent, QScreen
from cutienator.QtGui import QShowEvent, QWheelEvent, QWindow
from cutienator.QtWidgets import QApplication, QCommonStyle
from cutienator.QtWidgets import QGraphicsBlurEffect, QHBoxLayout
from cutienator.QtWidgets import QSizePolicy, QWidget

from tests.charon_test import CharonTest


class TestQWidget(CharonTest):
  """The functions of QWidget."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWidget()
    self.other = QWidget()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWidget::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QWidget.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QWidget.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QWidget.tr('Hello World'), 'Hello World')
    self.assertAnswer(QWidget.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_create_window_container(self) -> None:
    """What 'createWindowContainer' answers."""
    #  QWidget *QWidget::createWindowContainer(QWindow *window, QWidget
    #      *parent, Qt::WindowFlags flags)
    window = QWindow()
    parent = QWidget()
    self.assertIs(
        type(
            QWidget.createWindowContainer(
                window, parent, Qt.WindowFlags.Window)),
        QWidget)
    window2 = QWindow()
    parent2 = QWidget()
    self.assertIs(
        type(
            QWidget.createWindowContainer(
                window2,
                parent2,
                Qt.WindowFlags.WindowFullscreenButtonHint)),
        QWidget)
    window3 = QWindow()
    self.assertIs(type(QWidget.createWindowContainer(window3)), QWidget)
    window4 = QWindow()
    parent3 = QWidget()
    self.assertIs(
        type(QWidget.createWindowContainer(window4, parent3)), QWidget)

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QWidget::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_dev_type(self) -> None:
    """What 'devType' answers."""
    one, other = self.one, self.other
    #  int QWidget::devType() const
    self.assertAnswer(one.devType(), 1)
    self.assertAnswer(other.devType(), 1)

  def test_internal_win_id(self) -> None:
    """What 'internalWinId' answers."""
    one, other = self.one, self.other
    #  WId QWidget::internalWinId() const
    self.assertAnswer(one.internalWinId(), 0)
    self.assertAnswer(other.internalWinId(), 0)

  def test_effective_win_id(self) -> None:
    """What 'effectiveWinId' answers."""
    one, other = self.one, self.other
    #  WId QWidget::effectiveWinId() const
    self.assertAnswer(one.effectiveWinId(), 0)
    self.assertAnswer(other.effectiveWinId(), 0)

  def test_is_top_level(self) -> None:
    """What 'isTopLevel' answers."""
    one, other = self.one, self.other
    #  bool QWidget::isTopLevel() const
    self.assertAnswer(one.isTopLevel(), True)
    self.assertAnswer(other.isTopLevel(), True)

  def test_is_window(self) -> None:
    """What 'isWindow' answers."""
    one, other = self.one, self.other
    #  bool QWidget::isWindow() const
    self.assertAnswer(one.isWindow(), True)
    self.assertAnswer(other.isWindow(), True)

  def test_is_modal(self) -> None:
    """What 'isModal' answers."""
    one, other = self.one, self.other
    #  bool QWidget::isModal() const
    self.assertAnswer(one.isModal(), False)
    self.assertAnswer(other.isModal(), False)

  def test_window_modality(self) -> None:
    """What 'windowModality' answers."""
    one, other = self.one, self.other
    #  Qt::WindowModality QWidget::windowModality() const
    self.assertAnswer(one.windowModality(), Qt.WindowModality.NonModal)
    self.assertAnswer(other.windowModality(), Qt.WindowModality.NonModal)

  def test_is_enabled(self) -> None:
    """What 'isEnabled' answers."""
    one, other = self.one, self.other
    #  bool QWidget::isEnabled() const
    self.assertAnswer(one.isEnabled(), True)
    self.assertAnswer(other.isEnabled(), True)

  def test_is_enabled_to(self) -> None:
    """What 'isEnabledTo' answers."""
    one, other = self.one, self.other
    #  bool QWidget::isEnabledTo(const QWidget *a0) const
    self.assertAnswer(one.isEnabledTo(other), True)
    self.assertAnswer(other.isEnabledTo(one), True)
    self.assertAnswer(one.isEnabledTo(one), True)
    a0 = QWidget()
    self.assertAnswer(other.isEnabledTo(a0), True)

  def test_frame_geometry(self) -> None:
    """What 'frameGeometry' answers."""
    one, other = self.one, self.other
    #  QRect QWidget::frameGeometry() const
    self.assertAnswer(one.frameGeometry(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.frameGeometry(), QRect(0, 0, 640, 480))

  def test_geometry(self) -> None:
    """What 'geometry' answers."""
    one, other = self.one, self.other
    #  const QRect &QWidget::geometry() const
    self.assertAnswer(one.geometry(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.geometry(), QRect(0, 0, 640, 480))

  def test_normal_geometry(self) -> None:
    """What 'normalGeometry' answers."""
    one, other = self.one, self.other
    #  QRect QWidget::normalGeometry() const
    self.assertAnswer(one.normalGeometry(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.normalGeometry(), QRect(0, 0, 640, 480))

  def test_x(self) -> None:
    """What 'x' answers."""
    one, other = self.one, self.other
    #  int QWidget::x() const
    self.assertAnswer(one.x(), 0)
    self.assertAnswer(other.x(), 0)

  def test_y(self) -> None:
    """What 'y' answers."""
    one, other = self.one, self.other
    #  int QWidget::y() const
    self.assertAnswer(one.y(), 0)
    self.assertAnswer(other.y(), 0)

  def test_pos(self) -> None:
    """What 'pos' answers."""
    one, other = self.one, self.other
    #  QPoint QWidget::pos() const
    self.assertAnswer(one.pos(), QPoint(0, 0))
    self.assertAnswer(other.pos(), QPoint(0, 0))

  def test_frame_size(self) -> None:
    """What 'frameSize' answers."""
    one, other = self.one, self.other
    #  QSize QWidget::frameSize() const
    self.assertAnswer(one.frameSize(), QSize(640, 480))
    self.assertAnswer(other.frameSize(), QSize(640, 480))

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other = self.one, self.other
    #  QSize QWidget::size() const
    self.assertAnswer(one.size(), QSize(640, 480))
    self.assertAnswer(other.size(), QSize(640, 480))

  def test_width(self) -> None:
    """What 'width' answers."""
    one, other = self.one, self.other
    #  int QWidget::width() const
    self.assertAnswer(one.width(), 640)
    self.assertAnswer(other.width(), 640)

  def test_height(self) -> None:
    """What 'height' answers."""
    one, other = self.one, self.other
    #  int QWidget::height() const
    self.assertAnswer(one.height(), 480)
    self.assertAnswer(other.height(), 480)

  def test_rect(self) -> None:
    """What 'rect' answers."""
    one, other = self.one, self.other
    #  QRect QWidget::rect() const
    self.assertAnswer(one.rect(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.rect(), QRect(0, 0, 640, 480))

  def test_children_rect(self) -> None:
    """What 'childrenRect' answers."""
    one, other = self.one, self.other
    #  QRect QWidget::childrenRect() const
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 0, 0))
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 0, 0))

  def test_children_region(self) -> None:
    """What 'childrenRegion' answers."""
    one, other = self.one, self.other
    #  QRegion QWidget::childrenRegion() const
    self.assertAnswer(one.childrenRegion(), QRegion())
    self.assertAnswer(other.childrenRegion(), QRegion())

  def test_minimum_size(self) -> None:
    """What 'minimumSize' answers."""
    one, other = self.one, self.other
    #  QSize QWidget::minimumSize() const
    self.assertAnswer(one.minimumSize(), QSize(0, 0))
    self.assertAnswer(other.minimumSize(), QSize(0, 0))

  def test_maximum_size(self) -> None:
    """What 'maximumSize' answers."""
    one, other = self.one, self.other
    #  QSize QWidget::maximumSize() const
    self.assertAnswer(one.maximumSize(), QSize(16777215, 16777215))
    self.assertAnswer(other.maximumSize(), QSize(16777215, 16777215))

  def test_minimum_width(self) -> None:
    """What 'minimumWidth' answers."""
    one, other = self.one, self.other
    #  int QWidget::minimumWidth() const
    self.assertAnswer(one.minimumWidth(), 0)
    self.assertAnswer(other.minimumWidth(), 0)

  def test_minimum_height(self) -> None:
    """What 'minimumHeight' answers."""
    one, other = self.one, self.other
    #  int QWidget::minimumHeight() const
    self.assertAnswer(one.minimumHeight(), 0)
    self.assertAnswer(other.minimumHeight(), 0)

  def test_maximum_width(self) -> None:
    """What 'maximumWidth' answers."""
    one, other = self.one, self.other
    #  int QWidget::maximumWidth() const
    self.assertAnswer(one.maximumWidth(), 16777215)
    self.assertAnswer(other.maximumWidth(), 16777215)

  def test_maximum_height(self) -> None:
    """What 'maximumHeight' answers."""
    one, other = self.one, self.other
    #  int QWidget::maximumHeight() const
    self.assertAnswer(one.maximumHeight(), 16777215)
    self.assertAnswer(other.maximumHeight(), 16777215)

  def test_size_increment(self) -> None:
    """What 'sizeIncrement' answers."""
    one, other = self.one, self.other
    #  QSize QWidget::sizeIncrement() const
    self.assertAnswer(one.sizeIncrement(), QSize(0, 0))
    self.assertAnswer(other.sizeIncrement(), QSize(0, 0))

  def test_base_size(self) -> None:
    """What 'baseSize' answers."""
    one, other = self.one, self.other
    #  QSize QWidget::baseSize() const
    self.assertAnswer(one.baseSize(), QSize(0, 0))
    self.assertAnswer(other.baseSize(), QSize(0, 0))

  def test_map_to_global(self) -> None:
    """What 'mapToGlobal' answers."""
    one, other = self.one, self.other
    #  QPointF QWidget::mapToGlobal(const QPointF &a0) const
    self.assertAnswer(
        one.mapToGlobal(QPointF(1.5, -2.0)), QPointF(1.5, -2.0))
    self.assertAnswer(
        other.mapToGlobal(QPointF(-0.75, 3.25)), QPointF(-0.75, 3.25))
    #  QPoint QWidget::mapToGlobal(const QPoint &a0) const
    self.assertAnswer(one.mapToGlobal(QPoint(3, -4)), QPoint(3, -4))
    self.assertAnswer(other.mapToGlobal(QPoint(-7, 5)), QPoint(-7, 5))

  def test_map_from_global(self) -> None:
    """What 'mapFromGlobal' answers."""
    one, other = self.one, self.other
    #  QPointF QWidget::mapFromGlobal(const QPointF &a0) const
    self.assertAnswer(
        one.mapFromGlobal(QPointF(1.5, -2.0)), QPointF(1.5, -2.0))
    self.assertAnswer(
        other.mapFromGlobal(QPointF(-0.75, 3.25)), QPointF(-0.75, 3.25))
    #  QPoint QWidget::mapFromGlobal(const QPoint &a0) const
    self.assertAnswer(one.mapFromGlobal(QPoint(3, -4)), QPoint(3, -4))
    self.assertAnswer(other.mapFromGlobal(QPoint(-7, 5)), QPoint(-7, 5))

  def test_map_to_parent(self) -> None:
    """What 'mapToParent' answers."""
    one, other = self.one, self.other
    #  QPointF QWidget::mapToParent(const QPointF &a0) const
    self.assertAnswer(
        one.mapToParent(QPointF(1.5, -2.0)), QPointF(1.5, -2.0))
    self.assertAnswer(
        other.mapToParent(QPointF(-0.75, 3.25)), QPointF(-0.75, 3.25))
    #  QPoint QWidget::mapToParent(const QPoint &a0) const
    self.assertAnswer(one.mapToParent(QPoint(3, -4)), QPoint(3, -4))
    self.assertAnswer(other.mapToParent(QPoint(-7, 5)), QPoint(-7, 5))

  def test_map_from_parent(self) -> None:
    """What 'mapFromParent' answers."""
    one, other = self.one, self.other
    #  QPointF QWidget::mapFromParent(const QPointF &a0) const
    self.assertAnswer(
        one.mapFromParent(QPointF(1.5, -2.0)), QPointF(1.5, -2.0))
    self.assertAnswer(
        other.mapFromParent(QPointF(-0.75, 3.25)), QPointF(-0.75, 3.25))
    #  QPoint QWidget::mapFromParent(const QPoint &a0) const
    self.assertAnswer(one.mapFromParent(QPoint(3, -4)), QPoint(3, -4))
    self.assertAnswer(other.mapFromParent(QPoint(-7, 5)), QPoint(-7, 5))

  def test_map_to(self) -> None:
    """What 'mapTo' answers."""
    one, other = self.one, self.other
    #  QPointF QWidget::mapTo(const QWidget *a0, const QPointF &a1) const
    self.assertAnswer(
        one.mapTo(other, QPointF(1.5, -2.0)), QPointF(1.5, -2.0))
    self.assertAnswer(
        other.mapTo(one, QPointF(-0.75, 3.25)), QPointF(-0.75, 3.25))
    #  QPoint QWidget::mapTo(const QWidget *a0, const QPoint &a1) const
    self.assertAnswer(one.mapTo(other, QPoint(3, -4)), QPoint(3, -4))
    self.assertAnswer(other.mapTo(one, QPoint(-7, 5)), QPoint(-7, 5))

  def test_map_from(self) -> None:
    """What 'mapFrom' answers."""
    one, other = self.one, self.other
    #  QPointF QWidget::mapFrom(const QWidget *a0, const QPointF &a1) const
    self.assertAnswer(
        one.mapFrom(other, QPointF(1.5, -2.0)), QPointF(1.5, -2.0))
    self.assertAnswer(
        other.mapFrom(one, QPointF(-0.75, 3.25)), QPointF(-0.75, 3.25))
    #  QPoint QWidget::mapFrom(const QWidget *a0, const QPoint &a1) const
    self.assertAnswer(one.mapFrom(other, QPoint(3, -4)), QPoint(3, -4))
    self.assertAnswer(other.mapFrom(one, QPoint(-7, 5)), QPoint(-7, 5))

  def test_window(self) -> None:
    """What 'window' answers."""
    one, other = self.one, self.other
    #  QWidget *QWidget::window() const
    self.assertIs(type(one.window()), QWidget)
    self.assertIs(type(other.window()), QWidget)

  def test_native_parent_widget(self) -> None:
    """What 'nativeParentWidget' answers."""
    one, other = self.one, self.other
    #  QWidget *QWidget::nativeParentWidget() const
    self.assertIsNone(one.nativeParentWidget())
    self.assertIsNone(other.nativeParentWidget())

  def test_top_level_widget(self) -> None:
    """What 'topLevelWidget' answers."""
    one, other = self.one, self.other
    #  QWidget *QWidget::topLevelWidget() const
    self.assertIs(type(one.topLevelWidget()), QWidget)
    self.assertIs(type(other.topLevelWidget()), QWidget)

  def test_palette(self) -> None:
    """What 'palette' answers."""
    one, other = self.one, self.other
    #  const QPalette &QWidget::palette() const
    given = one.palette()
    self.assertIs(type(given), QPalette)
    given = other.palette()
    self.assertIs(type(given), QPalette)

  def test_background_role(self) -> None:
    """What 'backgroundRole' answers."""
    one, other = self.one, self.other
    #  QPalette::ColorRole QWidget::backgroundRole() const
    self.assertAnswer(one.backgroundRole(), QPalette.ColorRole.Window)
    self.assertAnswer(other.backgroundRole(), QPalette.ColorRole.Window)

  def test_foreground_role(self) -> None:
    """What 'foregroundRole' answers."""
    one, other = self.one, self.other
    #  QPalette::ColorRole QWidget::foregroundRole() const
    self.assertAnswer(one.foregroundRole(), QPalette.ColorRole.WindowText)
    self.assertAnswer(other.foregroundRole(), QPalette.ColorRole.WindowText)

  def test_font_metrics(self) -> None:
    """What 'fontMetrics' answers."""
    one, other = self.one, self.other
    #  QFontMetrics QWidget::fontMetrics() const
    given = one.fontMetrics()
    self.assertIs(type(given), QFontMetrics)
    self.assertAnswer(given.height(), 12)
    self.assertAnswer(given.lineWidth(), 1)
    self.assertAnswer(given.fontDpi(), 96.0)
    given = other.fontMetrics()
    self.assertIs(type(given), QFontMetrics)
    self.assertAnswer(given.height(), 12)
    self.assertAnswer(given.lineWidth(), 1)
    self.assertAnswer(given.fontDpi(), 96.0)

  def test_font_info(self) -> None:
    """What 'fontInfo' answers."""
    one, other = self.one, self.other
    #  QFontInfo QWidget::fontInfo() const
    given = one.fontInfo()
    self.assertIs(type(given), QFontInfo)
    self.assertAnswer(given.italic(), False)
    self.assertAnswer(given.style(), QFont.Style.StyleNormal)
    self.assertAnswer(given.weight(), 400)
    self.assertAnswer(given.bold(), False)
    self.assertAnswer(given.underline(), False)
    self.assertAnswer(given.overline(), False)
    self.assertAnswer(given.strikeOut(), False)
    self.assertAnswer(given.styleHint(), QFont.StyleHint.AnyStyle)
    self.assertEqual(len(given.variableAxes()), 0)
    self.assertAnswer(given.legacyWeight(), 50)
    self.assertAnswer(given.exactMatch(), False)
    given = other.fontInfo()
    self.assertIs(type(given), QFontInfo)
    self.assertAnswer(given.italic(), False)
    self.assertAnswer(given.style(), QFont.Style.StyleNormal)
    self.assertAnswer(given.weight(), 400)
    self.assertAnswer(given.bold(), False)
    self.assertAnswer(given.underline(), False)
    self.assertAnswer(given.overline(), False)
    self.assertAnswer(given.strikeOut(), False)
    self.assertAnswer(given.styleHint(), QFont.StyleHint.AnyStyle)
    self.assertEqual(len(given.variableAxes()), 0)
    self.assertAnswer(given.legacyWeight(), 50)
    self.assertAnswer(given.exactMatch(), False)

  def test_cursor(self) -> None:
    """What 'cursor' answers."""
    one, other = self.one, self.other
    #  QCursor QWidget::cursor() const
    given = one.cursor()
    self.assertIs(type(given), QCursor)
    given = other.cursor()
    self.assertIs(type(given), QCursor)

  def test_has_mouse_tracking(self) -> None:
    """What 'hasMouseTracking' answers."""
    one, other = self.one, self.other
    #  bool QWidget::hasMouseTracking() const
    self.assertAnswer(one.hasMouseTracking(), False)
    self.assertAnswer(other.hasMouseTracking(), False)

  def test_under_mouse(self) -> None:
    """What 'underMouse' answers."""
    one, other = self.one, self.other
    #  bool QWidget::underMouse() const
    self.assertAnswer(one.underMouse(), False)
    self.assertAnswer(other.underMouse(), False)

  def test_has_tablet_tracking(self) -> None:
    """What 'hasTabletTracking' answers."""
    one, other = self.one, self.other
    #  bool QWidget::hasTabletTracking() const
    self.assertAnswer(one.hasTabletTracking(), False)
    self.assertAnswer(other.hasTabletTracking(), False)

  def test_mask(self) -> None:
    """What 'mask' answers."""
    one, other = self.one, self.other
    #  QRegion QWidget::mask() const
    self.assertAnswer(one.mask(), QRegion())
    self.assertAnswer(other.mask(), QRegion())

  def test_graphics_effect(self) -> None:
    """What 'graphicsEffect' answers."""
    one, other = self.one, self.other
    #  QGraphicsEffect *QWidget::graphicsEffect() const
    self.assertIsNone(one.graphicsEffect())
    self.assertIsNone(other.graphicsEffect())

  def test_style_sheet(self) -> None:
    """What 'styleSheet' answers."""
    one, other = self.one, self.other
    #  QString QWidget::styleSheet() const
    self.assertAnswer(one.styleSheet(), '')
    self.assertAnswer(other.styleSheet(), '')

  def test_window_title(self) -> None:
    """What 'windowTitle' answers."""
    one, other = self.one, self.other
    #  QString QWidget::windowTitle() const
    self.assertAnswer(one.windowTitle(), '')
    self.assertAnswer(other.windowTitle(), '')

  def test_window_icon(self) -> None:
    """What 'windowIcon' answers."""
    one, other = self.one, self.other
    #  QIcon QWidget::windowIcon() const
    given = one.windowIcon()
    self.assertIs(type(given), QIcon)
    given = other.windowIcon()
    self.assertIs(type(given), QIcon)

  def test_window_icon_text(self) -> None:
    """What 'windowIconText' answers."""
    one, other = self.one, self.other
    #  QString QWidget::windowIconText() const
    self.assertAnswer(one.windowIconText(), '')
    self.assertAnswer(other.windowIconText(), '')

  def test_window_role(self) -> None:
    """What 'windowRole' answers."""
    one, other = self.one, self.other
    #  QString QWidget::windowRole() const
    self.assertAnswer(one.windowRole(), '')
    self.assertAnswer(other.windowRole(), '')

  def test_window_file_path(self) -> None:
    """What 'windowFilePath' answers."""
    one, other = self.one, self.other
    #  QString QWidget::windowFilePath() const
    self.assertAnswer(one.windowFilePath(), '')
    self.assertAnswer(other.windowFilePath(), '')

  def test_window_opacity(self) -> None:
    """What 'windowOpacity' answers."""
    one, other = self.one, self.other
    #  qreal QWidget::windowOpacity() const
    self.assertAnswer(one.windowOpacity(), 1.0)
    self.assertAnswer(other.windowOpacity(), 1.0)

  def test_is_window_modified(self) -> None:
    """What 'isWindowModified' answers."""
    one, other = self.one, self.other
    #  bool QWidget::isWindowModified() const
    self.assertAnswer(one.isWindowModified(), False)
    self.assertAnswer(other.isWindowModified(), False)

  def test_tool_tip(self) -> None:
    """What 'toolTip' answers."""
    one, other = self.one, self.other
    #  QString QWidget::toolTip() const
    self.assertAnswer(one.toolTip(), '')
    self.assertAnswer(other.toolTip(), '')

  def test_tool_tip_duration(self) -> None:
    """What 'toolTipDuration' answers."""
    one, other = self.one, self.other
    #  int QWidget::toolTipDuration() const
    self.assertAnswer(one.toolTipDuration(), -1)
    self.assertAnswer(other.toolTipDuration(), -1)

  def test_status_tip(self) -> None:
    """What 'statusTip' answers."""
    one, other = self.one, self.other
    #  QString QWidget::statusTip() const
    self.assertAnswer(one.statusTip(), '')
    self.assertAnswer(other.statusTip(), '')

  def test_whats_this(self) -> None:
    """What 'whatsThis' answers."""
    one, other = self.one, self.other
    #  QString QWidget::whatsThis() const
    self.assertAnswer(one.whatsThis(), '')
    self.assertAnswer(other.whatsThis(), '')

  def test_accessible_name(self) -> None:
    """What 'accessibleName' answers."""
    one, other = self.one, self.other
    #  QString QWidget::accessibleName() const
    self.assertAnswer(one.accessibleName(), '')
    self.assertAnswer(other.accessibleName(), '')

  def test_accessible_description(self) -> None:
    """What 'accessibleDescription' answers."""
    one, other = self.one, self.other
    #  QString QWidget::accessibleDescription() const
    self.assertAnswer(one.accessibleDescription(), '')
    self.assertAnswer(other.accessibleDescription(), '')

  def test_accessible_identifier(self) -> None:
    """What 'accessibleIdentifier' answers."""
    one, other = self.one, self.other
    #  QString QWidget::accessibleIdentifier() const
    self.assertAnswer(one.accessibleIdentifier(), '')
    self.assertAnswer(other.accessibleIdentifier(), '')

  def test_layout_direction(self) -> None:
    """What 'layoutDirection' answers."""
    one, other = self.one, self.other
    #  Qt::LayoutDirection QWidget::layoutDirection() const
    self.assertAnswer(one.layoutDirection(), Qt.LayoutDirection.LeftToRight)
    self.assertAnswer(
        other.layoutDirection(), Qt.LayoutDirection.LeftToRight)

  def test_is_right_to_left(self) -> None:
    """What 'isRightToLeft' answers."""
    one, other = self.one, self.other
    #  bool QWidget::isRightToLeft() const
    self.assertAnswer(one.isRightToLeft(), False)
    self.assertAnswer(other.isRightToLeft(), False)

  def test_is_left_to_right(self) -> None:
    """What 'isLeftToRight' answers."""
    one, other = self.one, self.other
    #  bool QWidget::isLeftToRight() const
    self.assertAnswer(one.isLeftToRight(), True)
    self.assertAnswer(other.isLeftToRight(), True)

  def test_is_active_window(self) -> None:
    """What 'isActiveWindow' answers."""
    one, other = self.one, self.other
    #  bool QWidget::isActiveWindow() const
    self.assertAnswer(one.isActiveWindow(), False)
    self.assertAnswer(other.isActiveWindow(), False)

  def test_focus_policy(self) -> None:
    """What 'focusPolicy' answers."""
    one, other = self.one, self.other
    #  Qt::FocusPolicy QWidget::focusPolicy() const
    self.assertAnswer(one.focusPolicy(), Qt.FocusPolicy.NoFocus)
    self.assertAnswer(other.focusPolicy(), Qt.FocusPolicy.NoFocus)

  def test_has_focus(self) -> None:
    """What 'hasFocus' answers."""
    one, other = self.one, self.other
    #  bool QWidget::hasFocus() const
    self.assertAnswer(one.hasFocus(), False)
    self.assertAnswer(other.hasFocus(), False)

  def test_focus_proxy(self) -> None:
    """What 'focusProxy' answers."""
    one, other = self.one, self.other
    #  QWidget *QWidget::focusProxy() const
    self.assertIsNone(one.focusProxy())
    self.assertIsNone(other.focusProxy())

  def test_context_menu_policy(self) -> None:
    """What 'contextMenuPolicy' answers."""
    one, other = self.one, self.other
    #  Qt::ContextMenuPolicy QWidget::contextMenuPolicy() const
    self.assertAnswer(
        one.contextMenuPolicy(), Qt.ContextMenuPolicy.DefaultContextMenu)
    self.assertAnswer(
        other.contextMenuPolicy(), Qt.ContextMenuPolicy.DefaultContextMenu)

  def test_updates_enabled(self) -> None:
    """What 'updatesEnabled' answers."""
    one, other = self.one, self.other
    #  bool QWidget::updatesEnabled() const
    self.assertAnswer(one.updatesEnabled(), True)
    self.assertAnswer(other.updatesEnabled(), True)

  def test_graphics_proxy_widget(self) -> None:
    """What 'graphicsProxyWidget' answers."""
    one, other = self.one, self.other
    #  QGraphicsProxyWidget *QWidget::graphicsProxyWidget() const
    self.assertIsNone(one.graphicsProxyWidget())
    self.assertIsNone(other.graphicsProxyWidget())

  def test_is_visible(self) -> None:
    """What 'isVisible' answers."""
    one, other = self.one, self.other
    #  bool QWidget::isVisible() const
    self.assertAnswer(one.isVisible(), False)
    self.assertAnswer(other.isVisible(), False)

  def test_is_visible_to(self) -> None:
    """What 'isVisibleTo' answers."""
    one, other = self.one, self.other
    #  bool QWidget::isVisibleTo(const QWidget *a0) const
    self.assertAnswer(one.isVisibleTo(other), False)
    self.assertAnswer(other.isVisibleTo(one), False)
    self.assertAnswer(one.isVisibleTo(one), False)
    a0 = QWidget()
    self.assertAnswer(other.isVisibleTo(a0), False)

  def test_is_hidden(self) -> None:
    """What 'isHidden' answers."""
    one, other = self.one, self.other
    #  bool QWidget::isHidden() const
    self.assertAnswer(one.isHidden(), True)
    self.assertAnswer(other.isHidden(), True)

  def test_is_minimized(self) -> None:
    """What 'isMinimized' answers."""
    one, other = self.one, self.other
    #  bool QWidget::isMinimized() const
    self.assertAnswer(one.isMinimized(), False)
    self.assertAnswer(other.isMinimized(), False)

  def test_is_maximized(self) -> None:
    """What 'isMaximized' answers."""
    one, other = self.one, self.other
    #  bool QWidget::isMaximized() const
    self.assertAnswer(one.isMaximized(), False)
    self.assertAnswer(other.isMaximized(), False)

  def test_is_full_screen(self) -> None:
    """What 'isFullScreen' answers."""
    one, other = self.one, self.other
    #  bool QWidget::isFullScreen() const
    self.assertAnswer(one.isFullScreen(), False)
    self.assertAnswer(other.isFullScreen(), False)

  def test_window_state(self) -> None:
    """What 'windowState' answers."""
    one, other = self.one, self.other
    #  Qt::WindowStates QWidget::windowState() const
    self.assertAnswer(one.windowState(), Qt.WindowStates.WindowNoState)
    self.assertAnswer(other.windowState(), Qt.WindowStates.WindowNoState)

  def test_size_hint(self) -> None:
    """What 'sizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QWidget::sizeHint() const
    self.assertAnswer(one.sizeHint(), QSize(-1, -1))
    self.assertAnswer(other.sizeHint(), QSize(-1, -1))

  def test_minimum_size_hint(self) -> None:
    """What 'minimumSizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QWidget::minimumSizeHint() const
    self.assertAnswer(one.minimumSizeHint(), QSize(-1, -1))
    self.assertAnswer(other.minimumSizeHint(), QSize(-1, -1))

  def test_size_policy(self) -> None:
    """What 'sizePolicy' answers."""
    one, other = self.one, self.other
    #  QSizePolicy QWidget::sizePolicy() const
    self.assertAnswer(
        one.sizePolicy(),
        QSizePolicy(
            QSizePolicy.Policy(5),
            QSizePolicy.Policy(5),
            QSizePolicy.ControlType(1)))
    self.assertAnswer(
        other.sizePolicy(),
        QSizePolicy(
            QSizePolicy.Policy(5),
            QSizePolicy.Policy(5),
            QSizePolicy.ControlType(1)))

  def test_height_for_width(self) -> None:
    """What 'heightForWidth' answers."""
    one, other = self.one, self.other
    #  int QWidget::heightForWidth(int a0) const
    self.assertAnswer(one.heightForWidth(2), -1)
    self.assertAnswer(other.heightForWidth(3), -1)

  def test_has_height_for_width(self) -> None:
    """What 'hasHeightForWidth' answers."""
    one, other = self.one, self.other
    #  bool QWidget::hasHeightForWidth() const
    self.assertAnswer(one.hasHeightForWidth(), False)
    self.assertAnswer(other.hasHeightForWidth(), False)

  def test_visible_region(self) -> None:
    """What 'visibleRegion' answers."""
    one, other = self.one, self.other
    #  QRegion QWidget::visibleRegion() const
    self.assertAnswer(one.visibleRegion(), QRegion())
    self.assertAnswer(other.visibleRegion(), QRegion())

  def test_contents_margins(self) -> None:
    """What 'contentsMargins' answers."""
    one, other = self.one, self.other
    #  QMargins QWidget::contentsMargins() const
    self.assertAnswer(one.contentsMargins(), QMargins(0, 0, 0, 0))
    self.assertAnswer(other.contentsMargins(), QMargins(0, 0, 0, 0))

  def test_contents_rect(self) -> None:
    """What 'contentsRect' answers."""
    one, other = self.one, self.other
    #  QRect QWidget::contentsRect() const
    self.assertAnswer(one.contentsRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.contentsRect(), QRect(0, 0, 640, 480))

  def test_layout(self) -> None:
    """What 'layout' answers."""
    one, other = self.one, self.other
    #  QLayout *QWidget::layout() const
    self.assertIsNone(one.layout())
    self.assertIsNone(other.layout())

  def test_focus_widget(self) -> None:
    """What 'focusWidget' answers."""
    one, other = self.one, self.other
    #  QWidget *QWidget::focusWidget() const
    self.assertIsNone(one.focusWidget())
    self.assertIsNone(other.focusWidget())

  def test_next_in_focus_chain(self) -> None:
    """What 'nextInFocusChain' answers."""
    one, other = self.one, self.other
    #  QWidget *QWidget::nextInFocusChain() const
    self.assertIs(type(one.nextInFocusChain()), QWidget)
    self.assertIs(type(other.nextInFocusChain()), QWidget)

  def test_previous_in_focus_chain(self) -> None:
    """What 'previousInFocusChain' answers."""
    one, other = self.one, self.other
    #  QWidget *QWidget::previousInFocusChain() const
    self.assertIs(type(one.previousInFocusChain()), QWidget)
    self.assertIs(type(other.previousInFocusChain()), QWidget)

  def test_accept_drops(self) -> None:
    """What 'acceptDrops' answers."""
    one, other = self.one, self.other
    #  bool QWidget::acceptDrops() const
    self.assertAnswer(one.acceptDrops(), False)
    self.assertAnswer(other.acceptDrops(), False)

  def test_actions(self) -> None:
    """What 'actions' answers."""
    one, other = self.one, self.other
    #  QList<QAction *> QWidget::actions() const
    self.assertEqual(len(one.actions()), 0)
    self.assertEqual(len(other.actions()), 0)

  def test_parent_widget(self) -> None:
    """What 'parentWidget' answers."""
    one, other = self.one, self.other
    #  QWidget *QWidget::parentWidget() const
    self.assertIsNone(one.parentWidget())
    self.assertIsNone(other.parentWidget())

  def test_window_flags(self) -> None:
    """What 'windowFlags' answers."""
    one, other = self.one, self.other
    #  Qt::WindowFlags QWidget::windowFlags() const
    self.assertAnswer(one.windowFlags(), Qt.WindowFlags(-2013204479))
    self.assertAnswer(other.windowFlags(), Qt.WindowFlags(-2013204479))

  def test_window_type(self) -> None:
    """What 'windowType' answers."""
    one, other = self.one, self.other
    #  Qt::WindowType QWidget::windowType() const
    self.assertAnswer(one.windowType(), Qt.WindowType.Window)
    self.assertAnswer(other.windowType(), Qt.WindowType.Window)

  def test_child_at(self) -> None:
    """What 'childAt' answers."""
    one, other = self.one, self.other
    #  QWidget *QWidget::childAt(int x, int y) const
    self.assertIsNone(one.childAt(2, 3))
    self.assertIsNone(other.childAt(3, 5))
    #  QWidget *QWidget::childAt(const QPoint &p) const
    self.assertIsNone(one.childAt(QPoint(3, -4)))
    self.assertIsNone(other.childAt(QPoint(-7, 5)))
    #  QWidget *QWidget::childAt(const QPointF &p) const
    self.assertIsNone(one.childAt(QPointF(1.5, -2.0)))
    self.assertIsNone(other.childAt(QPointF(-0.75, 3.25)))

  def test_test_attribute(self) -> None:
    """What 'testAttribute' answers."""
    one, other = self.one, self.other
    #  bool QWidget::testAttribute(Qt::WidgetAttribute a0) const
    self.assertAnswer(
        one.testAttribute(Qt.WidgetAttribute.WA_UnderMouse), False)
    self.assertAnswer(
        other.testAttribute(Qt.WidgetAttribute.WA_AttributeCount), False)
    self.assertAnswer(
        one.testAttribute(Qt.WidgetAttribute.WA_QuitOnClose), True)
    self.assertAnswer(
        other.testAttribute(Qt.WidgetAttribute.WA_RightToLeft), False)

  def test_paint_engine(self) -> None:
    """What 'paintEngine' answers."""
    one, other = self.one, self.other
    #  QPaintEngine *QWidget::paintEngine() const
    self.assertIsNone(one.paintEngine())
    self.assertIsNone(other.paintEngine())

  def test_is_ancestor_of(self) -> None:
    """What 'isAncestorOf' answers."""
    one, other = self.one, self.other
    #  bool QWidget::isAncestorOf(const QWidget *child) const
    self.assertAnswer(one.isAncestorOf(other), False)
    self.assertAnswer(other.isAncestorOf(one), False)
    self.assertAnswer(one.isAncestorOf(one), True)
    child = QWidget()
    self.assertAnswer(other.isAncestorOf(child), False)

  def test_auto_fill_background(self) -> None:
    """What 'autoFillBackground' answers."""
    one, other = self.one, self.other
    #  bool QWidget::autoFillBackground() const
    self.assertAnswer(one.autoFillBackground(), False)
    self.assertAnswer(other.autoFillBackground(), False)

  def test_backing_store(self) -> None:
    """What 'backingStore' answers."""
    one, other = self.one, self.other
    #  QBackingStore *QWidget::backingStore() const
    self.assertIsNone(one.backingStore())
    self.assertIsNone(other.backingStore())

  def test_window_handle(self) -> None:
    """What 'windowHandle' answers."""
    one, other = self.one, self.other
    #  QWindow *QWidget::windowHandle() const
    self.assertIsNone(one.windowHandle())
    self.assertIsNone(other.windowHandle())

  def test_screen(self) -> None:
    """What 'screen' answers."""
    one, other = self.one, self.other
    #  QScreen *QWidget::screen() const
    self.assertIs(type(one.screen()), QScreen)
    self.assertIs(type(other.screen()), QScreen)

  def test_metric(self) -> None:
    """What 'metric' answers."""
    one, other = self.one, self.other
    #  int QWidget::metric(PaintDeviceMetric a0) const
    self.assertAnswer(
        one.metric(QPaintDevice.PaintDeviceMetric.PdmWidth), 640)
    self.assertAnswer(
        other.metric(
            QPaintDevice.PaintDeviceMetric.PdmDevicePixelRatioF_EncodedB),
        0)

  def test_redirected(self) -> None:
    """What 'redirected' answers."""
    one, other = self.one, self.other
    #  QPaintDevice *QWidget::redirected(QPoint *offset) const
    offset = QPoint(3, -4)
    self.assertIsNone(one.redirected(offset))
    self.assertAnswer(offset, QPoint(0, 0))
    offset = QPoint(-7, 5)
    self.assertIsNone(other.redirected(offset))
    self.assertAnswer(offset, QPoint(0, 0))

  def test_shared_painter(self) -> None:
    """What 'sharedPainter' answers."""
    one, other = self.one, self.other
    #  QPainter *QWidget::sharedPainter() const
    self.assertIsNone(one.sharedPainter())
    self.assertIsNone(other.sharedPainter())

  def test_input_method_query(self) -> None:
    """What 'inputMethodQuery' answers."""
    one, other = self.one, self.other
    #  QVariant QWidget::inputMethodQuery(Qt::InputMethodQuery a0) const
    self.assertAnswer(
        one.inputMethodQuery(Qt.InputMethodQuery.ImEnabled), QVariant())
    self.assertAnswer(
        other.inputMethodQuery(Qt.InputMethodQuery.ImQueryAll), QVariant())

  def test_input_method_hints(self) -> None:
    """What 'inputMethodHints' answers."""
    one, other = self.one, self.other
    #  Qt::InputMethodHints QWidget::inputMethodHints() const
    self.assertAnswer(one.inputMethodHints(), Qt.InputMethodHints.ImhNone)
    self.assertAnswer(other.inputMethodHints(), Qt.InputMethodHints.ImhNone)

  def test_set_style(self) -> None:
    """What 'setStyle' answers."""
    one, other = self.one, self.other
    #  void QWidget::setStyle(QStyle *a0)
    a0 = QCommonStyle()
    one.setStyle(a0)
    a02 = QCommonStyle()
    other.setStyle(a02)

  def test_set_window_modality(self) -> None:
    """What 'setWindowModality' answers."""
    one, other = self.one, self.other
    #  void QWidget::setWindowModality(Qt::WindowModality windowModality)
    one.setWindowModality(Qt.WindowModality.WindowModal)
    self.assertAnswer(one.isModal(), True)
    self.assertAnswer(one.windowModality(), Qt.WindowModality.WindowModal)
    other.setWindowModality(Qt.WindowModality.ApplicationModal)
    self.assertAnswer(other.isModal(), True)
    self.assertAnswer(
        other.windowModality(), Qt.WindowModality.ApplicationModal)

  def test_set_enabled(self) -> None:
    """What 'setEnabled' answers."""
    one, other = self.one, self.other
    #  void QWidget::setEnabled(bool a0)
    one.setEnabled(True)
    other.setEnabled(False)
    self.assertAnswer(other.isEnabled(), False)

  def test_set_disabled(self) -> None:
    """What 'setDisabled' answers."""
    one, other = self.one, self.other
    #  void QWidget::setDisabled(bool a0)
    one.setDisabled(True)
    self.assertAnswer(one.isEnabled(), False)
    other.setDisabled(False)

  def test_set_window_modified(self) -> None:
    """What 'setWindowModified' answers."""
    one, other = self.one, self.other
    #  void QWidget::setWindowModified(bool a0)
    one.setWindowModified(True)
    self.assertAnswer(one.isWindowModified(), True)
    other.setWindowModified(False)

  def test_set_minimum_size(self) -> None:
    """What 'setMinimumSize' answers."""
    one, other = self.one, self.other
    #  void QWidget::setMinimumSize(const QSize &a0)
    one.setMinimumSize(QSize(30, 20))
    self.assertAnswer(one.minimumSize(), QSize(30, 20))
    self.assertAnswer(one.minimumWidth(), 30)
    self.assertAnswer(one.minimumHeight(), 20)
    other.setMinimumSize(QSize(7, 45))
    self.assertAnswer(other.minimumSize(), QSize(7, 45))
    self.assertAnswer(other.minimumWidth(), 7)
    self.assertAnswer(other.minimumHeight(), 45)
    #  void QWidget::setMinimumSize(int minw, int minh)
    one.setMinimumSize(2, 3)
    self.assertAnswer(one.minimumSize(), QSize(2, 3))
    self.assertAnswer(one.minimumWidth(), 2)
    self.assertAnswer(one.minimumHeight(), 3)
    other.setMinimumSize(3, 5)
    self.assertAnswer(other.minimumSize(), QSize(3, 5))
    self.assertAnswer(other.minimumWidth(), 3)
    self.assertAnswer(other.minimumHeight(), 5)

  def test_set_maximum_size(self) -> None:
    """What 'setMaximumSize' answers."""
    one, other = self.one, self.other
    #  void QWidget::setMaximumSize(const QSize &a0)
    one.setMaximumSize(QSize(30, 20))
    self.assertAnswer(one.frameGeometry(), QRect(0, 0, 30, 20))
    self.assertAnswer(one.geometry(), QRect(0, 0, 30, 20))
    self.assertAnswer(one.normalGeometry(), QRect(0, 0, 30, 20))
    self.assertAnswer(one.frameSize(), QSize(30, 20))
    self.assertAnswer(one.size(), QSize(30, 20))
    self.assertAnswer(one.width(), 30)
    self.assertAnswer(one.height(), 20)
    self.assertAnswer(one.rect(), QRect(0, 0, 30, 20))
    self.assertAnswer(one.maximumSize(), QSize(30, 20))
    self.assertAnswer(one.maximumWidth(), 30)
    self.assertAnswer(one.maximumHeight(), 20)
    self.assertAnswer(one.contentsRect(), QRect(0, 0, 30, 20))
    other.setMaximumSize(QSize(7, 45))
    self.assertAnswer(other.frameGeometry(), QRect(0, 0, 7, 45))
    self.assertAnswer(other.geometry(), QRect(0, 0, 7, 45))
    self.assertAnswer(other.normalGeometry(), QRect(0, 0, 7, 45))
    self.assertAnswer(other.frameSize(), QSize(7, 45))
    self.assertAnswer(other.size(), QSize(7, 45))
    self.assertAnswer(other.width(), 7)
    self.assertAnswer(other.height(), 45)
    self.assertAnswer(other.rect(), QRect(0, 0, 7, 45))
    self.assertAnswer(other.maximumSize(), QSize(7, 45))
    self.assertAnswer(other.maximumWidth(), 7)
    self.assertAnswer(other.maximumHeight(), 45)
    self.assertAnswer(other.contentsRect(), QRect(0, 0, 7, 45))
    #  void QWidget::setMaximumSize(int maxw, int maxh)
    one.setMaximumSize(2, 3)
    self.assertAnswer(one.frameGeometry(), QRect(0, 0, 2, 3))
    self.assertAnswer(one.geometry(), QRect(0, 0, 2, 3))
    self.assertAnswer(one.normalGeometry(), QRect(0, 0, 2, 3))
    self.assertAnswer(one.frameSize(), QSize(2, 3))
    self.assertAnswer(one.size(), QSize(2, 3))
    self.assertAnswer(one.width(), 2)
    self.assertAnswer(one.height(), 3)
    self.assertAnswer(one.rect(), QRect(0, 0, 2, 3))
    self.assertAnswer(one.maximumSize(), QSize(2, 3))
    self.assertAnswer(one.maximumWidth(), 2)
    self.assertAnswer(one.maximumHeight(), 3)
    self.assertAnswer(one.contentsRect(), QRect(0, 0, 2, 3))
    self.assertAnswer(one.widthMM(), 0)
    self.assertAnswer(one.heightMM(), 0)
    other.setMaximumSize(3, 5)
    self.assertAnswer(other.frameGeometry(), QRect(0, 0, 3, 5))
    self.assertAnswer(other.geometry(), QRect(0, 0, 3, 5))
    self.assertAnswer(other.normalGeometry(), QRect(0, 0, 3, 5))
    self.assertAnswer(other.frameSize(), QSize(3, 5))
    self.assertAnswer(other.size(), QSize(3, 5))
    self.assertAnswer(other.width(), 3)
    self.assertAnswer(other.height(), 5)
    self.assertAnswer(other.rect(), QRect(0, 0, 3, 5))
    self.assertAnswer(other.maximumSize(), QSize(3, 5))
    self.assertAnswer(other.maximumWidth(), 3)
    self.assertAnswer(other.maximumHeight(), 5)
    self.assertAnswer(other.contentsRect(), QRect(0, 0, 3, 5))
    self.assertAnswer(other.widthMM(), 0)
    self.assertAnswer(other.heightMM(), 1)

  def test_set_minimum_width(self) -> None:
    """What 'setMinimumWidth' answers."""
    one, other = self.one, self.other
    #  void QWidget::setMinimumWidth(int minw)
    one.setMinimumWidth(2)
    self.assertAnswer(one.minimumSize(), QSize(2, 0))
    self.assertAnswer(one.minimumWidth(), 2)
    other.setMinimumWidth(3)
    self.assertAnswer(other.minimumSize(), QSize(3, 0))
    self.assertAnswer(other.minimumWidth(), 3)

  def test_set_minimum_height(self) -> None:
    """What 'setMinimumHeight' answers."""
    one, other = self.one, self.other
    #  void QWidget::setMinimumHeight(int minh)
    one.setMinimumHeight(2)
    self.assertAnswer(one.minimumSize(), QSize(0, 2))
    self.assertAnswer(one.minimumHeight(), 2)
    other.setMinimumHeight(3)
    self.assertAnswer(other.minimumSize(), QSize(0, 3))
    self.assertAnswer(other.minimumHeight(), 3)

  def test_set_maximum_width(self) -> None:
    """What 'setMaximumWidth' answers."""
    one, other = self.one, self.other
    #  void QWidget::setMaximumWidth(int maxw)
    one.setMaximumWidth(2)
    self.assertAnswer(one.frameGeometry(), QRect(0, 0, 2, 480))
    self.assertAnswer(one.geometry(), QRect(0, 0, 2, 480))
    self.assertAnswer(one.normalGeometry(), QRect(0, 0, 2, 480))
    self.assertAnswer(one.frameSize(), QSize(2, 480))
    self.assertAnswer(one.size(), QSize(2, 480))
    self.assertAnswer(one.width(), 2)
    self.assertAnswer(one.rect(), QRect(0, 0, 2, 480))
    self.assertAnswer(one.maximumSize(), QSize(2, 16777215))
    self.assertAnswer(one.maximumWidth(), 2)
    self.assertAnswer(one.contentsRect(), QRect(0, 0, 2, 480))
    self.assertAnswer(one.widthMM(), 0)
    other.setMaximumWidth(3)
    self.assertAnswer(other.frameGeometry(), QRect(0, 0, 3, 480))
    self.assertAnswer(other.geometry(), QRect(0, 0, 3, 480))
    self.assertAnswer(other.normalGeometry(), QRect(0, 0, 3, 480))
    self.assertAnswer(other.frameSize(), QSize(3, 480))
    self.assertAnswer(other.size(), QSize(3, 480))
    self.assertAnswer(other.width(), 3)
    self.assertAnswer(other.rect(), QRect(0, 0, 3, 480))
    self.assertAnswer(other.maximumSize(), QSize(3, 16777215))
    self.assertAnswer(other.maximumWidth(), 3)
    self.assertAnswer(other.contentsRect(), QRect(0, 0, 3, 480))
    self.assertAnswer(other.widthMM(), 0)

  def test_set_maximum_height(self) -> None:
    """What 'setMaximumHeight' answers."""
    one, other = self.one, self.other
    #  void QWidget::setMaximumHeight(int maxh)
    one.setMaximumHeight(2)
    self.assertAnswer(one.frameGeometry(), QRect(0, 0, 640, 2))
    self.assertAnswer(one.geometry(), QRect(0, 0, 640, 2))
    self.assertAnswer(one.normalGeometry(), QRect(0, 0, 640, 2))
    self.assertAnswer(one.frameSize(), QSize(640, 2))
    self.assertAnswer(one.size(), QSize(640, 2))
    self.assertAnswer(one.height(), 2)
    self.assertAnswer(one.rect(), QRect(0, 0, 640, 2))
    self.assertAnswer(one.maximumSize(), QSize(16777215, 2))
    self.assertAnswer(one.maximumHeight(), 2)
    self.assertAnswer(one.contentsRect(), QRect(0, 0, 640, 2))
    self.assertAnswer(one.heightMM(), 0)
    other.setMaximumHeight(3)
    self.assertAnswer(other.frameGeometry(), QRect(0, 0, 640, 3))
    self.assertAnswer(other.geometry(), QRect(0, 0, 640, 3))
    self.assertAnswer(other.normalGeometry(), QRect(0, 0, 640, 3))
    self.assertAnswer(other.frameSize(), QSize(640, 3))
    self.assertAnswer(other.size(), QSize(640, 3))
    self.assertAnswer(other.height(), 3)
    self.assertAnswer(other.rect(), QRect(0, 0, 640, 3))
    self.assertAnswer(other.maximumSize(), QSize(16777215, 3))
    self.assertAnswer(other.maximumHeight(), 3)
    self.assertAnswer(other.contentsRect(), QRect(0, 0, 640, 3))
    self.assertAnswer(other.heightMM(), 0)

  def test_set_size_increment(self) -> None:
    """What 'setSizeIncrement' answers."""
    one, other = self.one, self.other
    #  void QWidget::setSizeIncrement(const QSize &a0)
    one.setSizeIncrement(QSize(30, 20))
    self.assertAnswer(one.sizeIncrement(), QSize(30, 20))
    other.setSizeIncrement(QSize(7, 45))
    self.assertAnswer(other.sizeIncrement(), QSize(7, 45))
    #  void QWidget::setSizeIncrement(int w, int h)
    one.setSizeIncrement(2, 3)
    self.assertAnswer(one.sizeIncrement(), QSize(2, 3))
    other.setSizeIncrement(3, 5)
    self.assertAnswer(other.sizeIncrement(), QSize(3, 5))

  def test_set_base_size(self) -> None:
    """What 'setBaseSize' answers."""
    one, other = self.one, self.other
    #  void QWidget::setBaseSize(const QSize &a0)
    one.setBaseSize(QSize(30, 20))
    self.assertAnswer(one.baseSize(), QSize(30, 20))
    other.setBaseSize(QSize(7, 45))
    self.assertAnswer(other.baseSize(), QSize(7, 45))
    #  void QWidget::setBaseSize(int basew, int baseh)
    one.setBaseSize(2, 3)
    self.assertAnswer(one.baseSize(), QSize(2, 3))
    other.setBaseSize(3, 5)
    self.assertAnswer(other.baseSize(), QSize(3, 5))

  def test_set_fixed_size(self) -> None:
    """What 'setFixedSize' answers."""
    one, other = self.one, self.other
    #  void QWidget::setFixedSize(const QSize &a0)
    one.setFixedSize(QSize(30, 20))
    self.assertAnswer(one.frameGeometry(), QRect(0, 0, 30, 20))
    self.assertAnswer(one.geometry(), QRect(0, 0, 30, 20))
    self.assertAnswer(one.normalGeometry(), QRect(0, 0, 30, 20))
    self.assertAnswer(one.frameSize(), QSize(30, 20))
    self.assertAnswer(one.size(), QSize(30, 20))
    self.assertAnswer(one.width(), 30)
    self.assertAnswer(one.height(), 20)
    self.assertAnswer(one.rect(), QRect(0, 0, 30, 20))
    self.assertAnswer(one.minimumSize(), QSize(30, 20))
    self.assertAnswer(one.maximumSize(), QSize(30, 20))
    self.assertAnswer(one.minimumWidth(), 30)
    self.assertAnswer(one.minimumHeight(), 20)
    self.assertAnswer(one.maximumWidth(), 30)
    self.assertAnswer(one.maximumHeight(), 20)
    self.assertAnswer(one.contentsRect(), QRect(0, 0, 30, 20))
    other.setFixedSize(QSize(7, 45))
    self.assertAnswer(other.frameGeometry(), QRect(0, 0, 7, 45))
    self.assertAnswer(other.geometry(), QRect(0, 0, 7, 45))
    self.assertAnswer(other.normalGeometry(), QRect(0, 0, 7, 45))
    self.assertAnswer(other.frameSize(), QSize(7, 45))
    self.assertAnswer(other.size(), QSize(7, 45))
    self.assertAnswer(other.width(), 7)
    self.assertAnswer(other.height(), 45)
    self.assertAnswer(other.rect(), QRect(0, 0, 7, 45))
    self.assertAnswer(other.minimumSize(), QSize(7, 45))
    self.assertAnswer(other.maximumSize(), QSize(7, 45))
    self.assertAnswer(other.minimumWidth(), 7)
    self.assertAnswer(other.minimumHeight(), 45)
    self.assertAnswer(other.maximumWidth(), 7)
    self.assertAnswer(other.maximumHeight(), 45)
    self.assertAnswer(other.contentsRect(), QRect(0, 0, 7, 45))
    #  void QWidget::setFixedSize(int w, int h)
    one.setFixedSize(2, 3)
    self.assertAnswer(one.frameGeometry(), QRect(0, 0, 2, 3))
    self.assertAnswer(one.geometry(), QRect(0, 0, 2, 3))
    self.assertAnswer(one.normalGeometry(), QRect(0, 0, 2, 3))
    self.assertAnswer(one.frameSize(), QSize(2, 3))
    self.assertAnswer(one.size(), QSize(2, 3))
    self.assertAnswer(one.width(), 2)
    self.assertAnswer(one.height(), 3)
    self.assertAnswer(one.rect(), QRect(0, 0, 2, 3))
    self.assertAnswer(one.minimumSize(), QSize(2, 3))
    self.assertAnswer(one.maximumSize(), QSize(2, 3))
    self.assertAnswer(one.minimumWidth(), 2)
    self.assertAnswer(one.minimumHeight(), 3)
    self.assertAnswer(one.maximumWidth(), 2)
    self.assertAnswer(one.maximumHeight(), 3)
    self.assertAnswer(one.contentsRect(), QRect(0, 0, 2, 3))
    self.assertAnswer(one.widthMM(), 0)
    self.assertAnswer(one.heightMM(), 0)
    other.setFixedSize(3, 5)
    self.assertAnswer(other.frameGeometry(), QRect(0, 0, 3, 5))
    self.assertAnswer(other.geometry(), QRect(0, 0, 3, 5))
    self.assertAnswer(other.normalGeometry(), QRect(0, 0, 3, 5))
    self.assertAnswer(other.frameSize(), QSize(3, 5))
    self.assertAnswer(other.size(), QSize(3, 5))
    self.assertAnswer(other.width(), 3)
    self.assertAnswer(other.height(), 5)
    self.assertAnswer(other.rect(), QRect(0, 0, 3, 5))
    self.assertAnswer(other.minimumSize(), QSize(3, 5))
    self.assertAnswer(other.maximumSize(), QSize(3, 5))
    self.assertAnswer(other.minimumWidth(), 3)
    self.assertAnswer(other.minimumHeight(), 5)
    self.assertAnswer(other.maximumWidth(), 3)
    self.assertAnswer(other.maximumHeight(), 5)
    self.assertAnswer(other.contentsRect(), QRect(0, 0, 3, 5))
    self.assertAnswer(other.widthMM(), 0)
    self.assertAnswer(other.heightMM(), 1)

  def test_set_fixed_width(self) -> None:
    """What 'setFixedWidth' answers."""
    one, other = self.one, self.other
    #  void QWidget::setFixedWidth(int w)
    one.setFixedWidth(2)
    self.assertAnswer(one.frameGeometry(), QRect(0, 0, 2, 480))
    self.assertAnswer(one.geometry(), QRect(0, 0, 2, 480))
    self.assertAnswer(one.normalGeometry(), QRect(0, 0, 2, 480))
    self.assertAnswer(one.frameSize(), QSize(2, 480))
    self.assertAnswer(one.size(), QSize(2, 480))
    self.assertAnswer(one.width(), 2)
    self.assertAnswer(one.rect(), QRect(0, 0, 2, 480))
    self.assertAnswer(one.minimumSize(), QSize(2, 0))
    self.assertAnswer(one.maximumSize(), QSize(2, 16777215))
    self.assertAnswer(one.minimumWidth(), 2)
    self.assertAnswer(one.maximumWidth(), 2)
    self.assertAnswer(one.contentsRect(), QRect(0, 0, 2, 480))
    self.assertAnswer(one.widthMM(), 0)
    other.setFixedWidth(3)
    self.assertAnswer(other.frameGeometry(), QRect(0, 0, 3, 480))
    self.assertAnswer(other.geometry(), QRect(0, 0, 3, 480))
    self.assertAnswer(other.normalGeometry(), QRect(0, 0, 3, 480))
    self.assertAnswer(other.frameSize(), QSize(3, 480))
    self.assertAnswer(other.size(), QSize(3, 480))
    self.assertAnswer(other.width(), 3)
    self.assertAnswer(other.rect(), QRect(0, 0, 3, 480))
    self.assertAnswer(other.minimumSize(), QSize(3, 0))
    self.assertAnswer(other.maximumSize(), QSize(3, 16777215))
    self.assertAnswer(other.minimumWidth(), 3)
    self.assertAnswer(other.maximumWidth(), 3)
    self.assertAnswer(other.contentsRect(), QRect(0, 0, 3, 480))
    self.assertAnswer(other.widthMM(), 0)

  def test_set_fixed_height(self) -> None:
    """What 'setFixedHeight' answers."""
    one, other = self.one, self.other
    #  void QWidget::setFixedHeight(int h)
    one.setFixedHeight(2)
    self.assertAnswer(one.frameGeometry(), QRect(0, 0, 640, 2))
    self.assertAnswer(one.geometry(), QRect(0, 0, 640, 2))
    self.assertAnswer(one.normalGeometry(), QRect(0, 0, 640, 2))
    self.assertAnswer(one.frameSize(), QSize(640, 2))
    self.assertAnswer(one.size(), QSize(640, 2))
    self.assertAnswer(one.height(), 2)
    self.assertAnswer(one.rect(), QRect(0, 0, 640, 2))
    self.assertAnswer(one.minimumSize(), QSize(0, 2))
    self.assertAnswer(one.maximumSize(), QSize(16777215, 2))
    self.assertAnswer(one.minimumHeight(), 2)
    self.assertAnswer(one.maximumHeight(), 2)
    self.assertAnswer(one.contentsRect(), QRect(0, 0, 640, 2))
    self.assertAnswer(one.heightMM(), 0)
    other.setFixedHeight(3)
    self.assertAnswer(other.frameGeometry(), QRect(0, 0, 640, 3))
    self.assertAnswer(other.geometry(), QRect(0, 0, 640, 3))
    self.assertAnswer(other.normalGeometry(), QRect(0, 0, 640, 3))
    self.assertAnswer(other.frameSize(), QSize(640, 3))
    self.assertAnswer(other.size(), QSize(640, 3))
    self.assertAnswer(other.height(), 3)
    self.assertAnswer(other.rect(), QRect(0, 0, 640, 3))
    self.assertAnswer(other.minimumSize(), QSize(0, 3))
    self.assertAnswer(other.maximumSize(), QSize(16777215, 3))
    self.assertAnswer(other.minimumHeight(), 3)
    self.assertAnswer(other.maximumHeight(), 3)
    self.assertAnswer(other.contentsRect(), QRect(0, 0, 640, 3))
    self.assertAnswer(other.heightMM(), 0)

  def test_set_palette(self) -> None:
    """What 'setPalette' answers."""
    one, other = self.one, self.other
    #  void QWidget::setPalette(const QPalette &a0)
    one.setPalette(QPalette(QColor(12, 34, 56)))
    other.setPalette(QPalette(QColor(200, 100, 50)))

  def test_set_background_role(self) -> None:
    """What 'setBackgroundRole' answers."""
    one, other = self.one, self.other
    #  void QWidget::setBackgroundRole(QPalette::ColorRole a0)
    one.setBackgroundRole(QPalette.ColorRole.Button)
    other.setBackgroundRole(QPalette.ColorRole.Accent)

  def test_set_foreground_role(self) -> None:
    """What 'setForegroundRole' answers."""
    one, other = self.one, self.other
    #  void QWidget::setForegroundRole(QPalette::ColorRole a0)
    one.setForegroundRole(QPalette.ColorRole.Button)
    other.setForegroundRole(QPalette.ColorRole.Accent)

  def test_set_font(self) -> None:
    """What 'setFont' answers."""
    one, other = self.one, self.other
    #  void QWidget::setFont(const QFont &a0)
    one.setFont(QFont('Hello World', 12))
    self.assertAnswer(one.font(), QFont('Hello World', 12, 400, False))
    other.setFont(QFont('abcdefgh', 9, 75))
    self.assertAnswer(other.font(), QFont('abcdefgh', 9, 75, False))

  def test_set_cursor(self) -> None:
    """What 'setCursor' answers."""
    one, other = self.one, self.other
    #  void QWidget::setCursor(const QCursor &a0)
    one.setCursor(QCursor(Qt.CursorShape.CrossCursor))
    other.setCursor(QCursor(Qt.CursorShape.WaitCursor))

  def test_set_mouse_tracking(self) -> None:
    """What 'setMouseTracking' answers."""
    one, other = self.one, self.other
    #  void QWidget::setMouseTracking(bool enable)
    one.setMouseTracking(True)
    self.assertAnswer(one.hasMouseTracking(), True)
    other.setMouseTracking(False)

  def test_set_tablet_tracking(self) -> None:
    """What 'setTabletTracking' answers."""
    one, other = self.one, self.other
    #  void QWidget::setTabletTracking(bool enable)
    one.setTabletTracking(True)
    self.assertAnswer(one.hasTabletTracking(), True)
    other.setTabletTracking(False)

  def test_set_mask(self) -> None:
    """What 'setMask' answers."""
    one, other = self.one, self.other
    #  void QWidget::setMask(const QBitmap &a0)
    one.setMask(QBitmap(2, 3))
    other.setMask(QBitmap())
    #  void QWidget::setMask(const QRegion &a0)
    one.setMask(QRegion(QRect(2, 3, 40, 30)))
    self.assertAnswer(one.mask(), QRegion(QRect(2, 3, 40, 30)))
    other.setMask(QRegion(QRect(-5, 10, 25, 15)))
    self.assertAnswer(other.mask(), QRegion(QRect(-5, 10, 25, 15)))

  def test_set_graphics_effect(self) -> None:
    """What 'setGraphicsEffect' answers."""
    one, other = self.one, self.other
    #  void QWidget::setGraphicsEffect(QGraphicsEffect *effect)
    effect = QGraphicsBlurEffect()
    one.setGraphicsEffect(effect)
    effect2 = QGraphicsBlurEffect()
    other.setGraphicsEffect(effect2)

  def test_set_window_title(self) -> None:
    """What 'setWindowTitle' answers."""
    one, other = self.one, self.other
    #  void QWidget::setWindowTitle(const QString &a0)
    one.setWindowTitle('Hello World')
    self.assertAnswer(one.windowTitle(), 'Hello World')
    other.setWindowTitle('abcdefgh')
    self.assertAnswer(other.windowTitle(), 'abcdefgh')

  def test_set_style_sheet(self) -> None:
    """What 'setStyleSheet' answers."""
    one, other = self.one, self.other
    #  void QWidget::setStyleSheet(const QString &styleSheet)
    one.setStyleSheet('Hello World')
    self.assertAnswer(one.styleSheet(), 'Hello World')
    other.setStyleSheet('abcdefgh')
    self.assertAnswer(other.styleSheet(), 'abcdefgh')

  def test_set_window_icon(self) -> None:
    """What 'setWindowIcon' answers."""
    one, other = self.one, self.other
    #  void QWidget::setWindowIcon(const QIcon &icon)
    one.setWindowIcon(QIcon())
    other.setWindowIcon(QIcon())

  def test_set_window_icon_text(self) -> None:
    """What 'setWindowIconText' answers."""
    one, other = self.one, self.other
    #  void QWidget::setWindowIconText(const QString &a0)
    one.setWindowIconText('Hello World')
    self.assertAnswer(one.windowIconText(), 'Hello World')
    other.setWindowIconText('abcdefgh')
    self.assertAnswer(other.windowIconText(), 'abcdefgh')

  def test_set_window_role(self) -> None:
    """What 'setWindowRole' answers."""
    one, other = self.one, self.other
    #  void QWidget::setWindowRole(const QString &a0)
    one.setWindowRole('Hello World')
    self.assertAnswer(one.windowRole(), 'Hello World')
    other.setWindowRole('abcdefgh')
    self.assertAnswer(other.windowRole(), 'abcdefgh')

  def test_set_window_file_path(self) -> None:
    """What 'setWindowFilePath' answers."""
    one, other = self.one, self.other
    #  void QWidget::setWindowFilePath(const QString &filePath)
    one.setWindowFilePath('Hello World')
    self.assertAnswer(one.windowTitle(), 'Hello World[*]')
    self.assertAnswer(one.windowFilePath(), 'Hello World')
    other.setWindowFilePath('abcdefgh')
    self.assertAnswer(other.windowTitle(), 'abcdefgh[*]')
    self.assertAnswer(other.windowFilePath(), 'abcdefgh')

  def test_set_window_opacity(self) -> None:
    """What 'setWindowOpacity' answers."""
    one, other = self.one, self.other
    #  void QWidget::setWindowOpacity(qreal level)
    one.setWindowOpacity(1.5)
    other.setWindowOpacity(0.25)
    self.assertAnswer(other.windowOpacity(), 0.24705882352941178)

  def test_set_tool_tip(self) -> None:
    """What 'setToolTip' answers."""
    one, other = self.one, self.other
    #  void QWidget::setToolTip(const QString &a0)
    one.setToolTip('Hello World')
    self.assertAnswer(one.toolTip(), 'Hello World')
    other.setToolTip('abcdefgh')
    self.assertAnswer(other.toolTip(), 'abcdefgh')

  def test_set_tool_tip_duration(self) -> None:
    """What 'setToolTipDuration' answers."""
    one, other = self.one, self.other
    #  void QWidget::setToolTipDuration(int msec)
    one.setToolTipDuration(2)
    self.assertAnswer(one.toolTipDuration(), 2)
    other.setToolTipDuration(3)
    self.assertAnswer(other.toolTipDuration(), 3)

  def test_set_status_tip(self) -> None:
    """What 'setStatusTip' answers."""
    one, other = self.one, self.other
    #  void QWidget::setStatusTip(const QString &a0)
    one.setStatusTip('Hello World')
    self.assertAnswer(one.statusTip(), 'Hello World')
    other.setStatusTip('abcdefgh')
    self.assertAnswer(other.statusTip(), 'abcdefgh')

  def test_set_whats_this(self) -> None:
    """What 'setWhatsThis' answers."""
    one, other = self.one, self.other
    #  void QWidget::setWhatsThis(const QString &a0)
    one.setWhatsThis('Hello World')
    self.assertAnswer(one.whatsThis(), 'Hello World')
    other.setWhatsThis('abcdefgh')
    self.assertAnswer(other.whatsThis(), 'abcdefgh')

  def test_set_accessible_name(self) -> None:
    """What 'setAccessibleName' answers."""
    one, other = self.one, self.other
    #  void QWidget::setAccessibleName(const QString &name)
    one.setAccessibleName('Hello World')
    self.assertAnswer(one.accessibleName(), 'Hello World')
    other.setAccessibleName('abcdefgh')
    self.assertAnswer(other.accessibleName(), 'abcdefgh')

  def test_set_accessible_description(self) -> None:
    """What 'setAccessibleDescription' answers."""
    one, other = self.one, self.other
    #  void QWidget::setAccessibleDescription(const QString &description)
    one.setAccessibleDescription('Hello World')
    self.assertAnswer(one.accessibleDescription(), 'Hello World')
    other.setAccessibleDescription('abcdefgh')
    self.assertAnswer(other.accessibleDescription(), 'abcdefgh')

  def test_set_accessible_identifier(self) -> None:
    """What 'setAccessibleIdentifier' answers."""
    one, other = self.one, self.other
    #  void QWidget::setAccessibleIdentifier(const QString &identifier)
    one.setAccessibleIdentifier('Hello World')
    self.assertAnswer(one.accessibleIdentifier(), 'Hello World')
    other.setAccessibleIdentifier('abcdefgh')
    self.assertAnswer(other.accessibleIdentifier(), 'abcdefgh')

  def test_set_layout_direction(self) -> None:
    """What 'setLayoutDirection' answers."""
    one, other = self.one, self.other
    #  void QWidget::setLayoutDirection(Qt::LayoutDirection direction)
    one.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
    self.assertAnswer(one.layoutDirection(), Qt.LayoutDirection.RightToLeft)
    self.assertAnswer(one.isRightToLeft(), True)
    self.assertAnswer(one.isLeftToRight(), False)
    other.setLayoutDirection(Qt.LayoutDirection.LayoutDirectionAuto)

  def test_set_locale(self) -> None:
    """What 'setLocale' answers."""
    one, other = self.one, self.other
    #  void QWidget::setLocale(const QLocale &locale)
    one.setLocale(QLocale(QLocale.Language.German, QLocale.Country.Germany))
    self.assertAnswer(one.locale(), QLocale('de_DE'))
    other.setLocale(
        QLocale(QLocale.Language.English, QLocale.Country.UnitedStates))
    self.assertAnswer(other.locale(), QLocale('en_US'))

  def test_set_focus(self) -> None:
    """What 'setFocus' answers."""
    one, other = self.one, self.other
    #  void QWidget::setFocus()
    one.setFocus()
    other.setFocus()
    #  void QWidget::setFocus(Qt::FocusReason reason)
    one.setFocus(Qt.FocusReason.TabFocusReason)
    other.setFocus(Qt.FocusReason.NoFocusReason)

  def test_set_focus_policy(self) -> None:
    """What 'setFocusPolicy' answers."""
    one, other = self.one, self.other
    #  void QWidget::setFocusPolicy(Qt::FocusPolicy policy)
    one.setFocusPolicy(Qt.FocusPolicy.TabFocus)
    self.assertAnswer(one.focusPolicy(), Qt.FocusPolicy.TabFocus)
    other.setFocusPolicy(Qt.FocusPolicy.WheelFocus)
    self.assertAnswer(other.focusPolicy(), Qt.FocusPolicy.WheelFocus)

  def test_set_focus_proxy(self) -> None:
    """What 'setFocusProxy' answers."""
    one, other = self.one, self.other
    #  void QWidget::setFocusProxy(QWidget *a0)
    a0 = QWidget()
    one.setFocusProxy(a0)
    a02 = QWidget()
    other.setFocusProxy(a02)

  def test_set_context_menu_policy(self) -> None:
    """What 'setContextMenuPolicy' answers."""
    one, other = self.one, self.other
    #  void QWidget::setContextMenuPolicy(Qt::ContextMenuPolicy policy)
    one.setContextMenuPolicy(Qt.ContextMenuPolicy.DefaultContextMenu)
    other.setContextMenuPolicy(Qt.ContextMenuPolicy.PreventContextMenu)
    self.assertAnswer(
        other.contextMenuPolicy(), Qt.ContextMenuPolicy.PreventContextMenu)

  def test_set_shortcut_enabled(self) -> None:
    """What 'setShortcutEnabled' answers."""
    one, other = self.one, self.other
    #  void QWidget::setShortcutEnabled(int id, bool enable)
    one.setShortcutEnabled(2, True)
    other.setShortcutEnabled(3, False)
    one.setShortcutEnabled(2)

  def test_set_shortcut_auto_repeat(self) -> None:
    """What 'setShortcutAutoRepeat' answers."""
    one, other = self.one, self.other
    #  void QWidget::setShortcutAutoRepeat(int id, bool enable)
    one.setShortcutAutoRepeat(2, True)
    other.setShortcutAutoRepeat(3, False)
    one.setShortcutAutoRepeat(2)

  def test_set_updates_enabled(self) -> None:
    """What 'setUpdatesEnabled' answers."""
    one, other = self.one, self.other
    #  void QWidget::setUpdatesEnabled(bool enable)
    one.setUpdatesEnabled(True)
    other.setUpdatesEnabled(False)
    self.assertAnswer(other.updatesEnabled(), False)

  def test_set_visible(self) -> None:
    """What 'setVisible' answers."""
    one, other = self.one, self.other
    #  void QWidget::setVisible(bool visible)
    one.setVisible(True)
    self.assertAnswer(one.isVisible(), True)
    self.assertAnswer(one.isHidden(), False)
    self.assertAnswer(one.visibleRegion(), QRegion(QRect(0, 0, 640, 480)))
    other.setVisible(False)

  def test_set_hidden(self) -> None:
    """What 'setHidden' answers."""
    one, other = self.one, self.other
    #  void QWidget::setHidden(bool hidden)
    one.setHidden(True)
    other.setHidden(False)
    self.assertAnswer(other.isVisible(), True)
    self.assertAnswer(other.isHidden(), False)
    self.assertAnswer(other.visibleRegion(), QRegion(QRect(0, 0, 640, 480)))

  def test_set_geometry(self) -> None:
    """What 'setGeometry' answers."""
    one, other = self.one, self.other
    #  void QWidget::setGeometry(int x, int y, int w, int h)
    one.setGeometry(2, 3, 5, 7)
    self.assertAnswer(one.frameGeometry(), QRect(2, 3, 5, 7))
    self.assertAnswer(one.geometry(), QRect(2, 3, 5, 7))
    self.assertAnswer(one.normalGeometry(), QRect(2, 3, 5, 7))
    self.assertAnswer(one.x(), 2)
    self.assertAnswer(one.y(), 3)
    self.assertAnswer(one.pos(), QPoint(2, 3))
    self.assertAnswer(one.frameSize(), QSize(5, 7))
    self.assertAnswer(one.size(), QSize(5, 7))
    self.assertAnswer(one.width(), 5)
    self.assertAnswer(one.height(), 7)
    self.assertAnswer(one.rect(), QRect(0, 0, 5, 7))
    self.assertAnswer(one.contentsRect(), QRect(0, 0, 5, 7))
    self.assertAnswer(one.widthMM(), 1)
    other.setGeometry(3, 5, 7, 2)
    self.assertAnswer(other.frameGeometry(), QRect(3, 5, 7, 2))
    self.assertAnswer(other.geometry(), QRect(3, 5, 7, 2))
    self.assertAnswer(other.normalGeometry(), QRect(3, 5, 7, 2))
    self.assertAnswer(other.x(), 3)
    self.assertAnswer(other.y(), 5)
    self.assertAnswer(other.pos(), QPoint(3, 5))
    self.assertAnswer(other.frameSize(), QSize(7, 2))
    self.assertAnswer(other.size(), QSize(7, 2))
    self.assertAnswer(other.width(), 7)
    self.assertAnswer(other.height(), 2)
    self.assertAnswer(other.rect(), QRect(0, 0, 7, 2))
    self.assertAnswer(other.contentsRect(), QRect(0, 0, 7, 2))
    self.assertAnswer(other.heightMM(), 0)
    #  void QWidget::setGeometry(const QRect &a0)
    one.setGeometry(QRect(2, 3, 40, 30))
    self.assertAnswer(one.frameGeometry(), QRect(2, 3, 40, 30))
    self.assertAnswer(one.geometry(), QRect(2, 3, 40, 30))
    self.assertAnswer(one.normalGeometry(), QRect(2, 3, 40, 30))
    self.assertAnswer(one.frameSize(), QSize(40, 30))
    self.assertAnswer(one.size(), QSize(40, 30))
    self.assertAnswer(one.width(), 40)
    self.assertAnswer(one.height(), 30)
    self.assertAnswer(one.rect(), QRect(0, 0, 40, 30))
    self.assertAnswer(one.contentsRect(), QRect(0, 0, 40, 30))
    other.setGeometry(QRect(-5, 10, 25, 15))
    self.assertAnswer(other.frameGeometry(), QRect(-5, 10, 25, 15))
    self.assertAnswer(other.geometry(), QRect(-5, 10, 25, 15))
    self.assertAnswer(other.normalGeometry(), QRect(-5, 10, 25, 15))
    self.assertAnswer(other.x(), -5)
    self.assertAnswer(other.y(), 10)
    self.assertAnswer(other.pos(), QPoint(-5, 10))
    self.assertAnswer(other.frameSize(), QSize(25, 15))
    self.assertAnswer(other.size(), QSize(25, 15))
    self.assertAnswer(other.width(), 25)
    self.assertAnswer(other.height(), 15)
    self.assertAnswer(other.rect(), QRect(0, 0, 25, 15))
    self.assertAnswer(other.contentsRect(), QRect(0, 0, 25, 15))

  def test_set_window_state(self) -> None:
    """What 'setWindowState' answers."""
    one, other = self.one, self.other
    #  void QWidget::setWindowState(Qt::WindowStates state)
    one.setWindowState(Qt.WindowStates.WindowMinimized)
    self.assertAnswer(one.isMinimized(), True)
    self.assertAnswer(one.windowState(), Qt.WindowStates.WindowMinimized)
    other.setWindowState(Qt.WindowStates.WindowActive)
    self.assertAnswer(other.windowState(), Qt.WindowStates.WindowActive)

  def test_set_size_policy(self) -> None:
    """What 'setSizePolicy' answers."""
    one, other = self.one, self.other
    #  void QWidget::setSizePolicy(QSizePolicy a0)
    one.setSizePolicy(
        QSizePolicy(
            QSizePolicy.Policy.Minimum,
            QSizePolicy.Policy.Ignored,
            QSizePolicy.ControlType.DefaultType))
    self.assertAnswer(
        one.sizePolicy(),
        QSizePolicy(
            QSizePolicy.Policy(1),
            QSizePolicy.Policy(13),
            QSizePolicy.ControlType(1)))
    other.setSizePolicy(QSizePolicy())
    self.assertAnswer(
        other.sizePolicy(),
        QSizePolicy(
            QSizePolicy.Policy(0),
            QSizePolicy.Policy(0),
            QSizePolicy.ControlType(1)))
    #  void QWidget::setSizePolicy(QSizePolicy::Policy horizontal,
    #      QSizePolicy::Policy vertical)
    one.setSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Ignored)
    other.setSizePolicy(
        QSizePolicy.Policy.Ignored, QSizePolicy.Policy.MinimumExpanding)
    self.assertAnswer(
        other.sizePolicy(),
        QSizePolicy(
            QSizePolicy.Policy(13),
            QSizePolicy.Policy(3),
            QSizePolicy.ControlType(1)))

  def test_set_contents_margins(self) -> None:
    """What 'setContentsMargins' answers."""
    one, other = self.one, self.other
    #  void QWidget::setContentsMargins(int left, int top, int right, int
    #      bottom)
    one.setContentsMargins(2, 3, 5, 7)
    self.assertAnswer(one.contentsMargins(), QMargins(2, 3, 5, 7))
    self.assertAnswer(one.contentsRect(), QRect(2, 3, 633, 470))
    other.setContentsMargins(3, 5, 7, 2)
    self.assertAnswer(other.contentsMargins(), QMargins(3, 5, 7, 2))
    self.assertAnswer(other.contentsRect(), QRect(3, 5, 630, 473))
    #  void QWidget::setContentsMargins(const QMargins &margins)
    one.setContentsMargins(QMargins(1, 2, 3, 4))
    self.assertAnswer(one.contentsMargins(), QMargins(1, 2, 3, 4))
    self.assertAnswer(one.contentsRect(), QRect(1, 2, 636, 474))
    other.setContentsMargins(QMargins(9, 7, 5, 6))
    self.assertAnswer(other.contentsMargins(), QMargins(9, 7, 5, 6))
    self.assertAnswer(other.contentsRect(), QRect(9, 7, 626, 467))

  def test_set_layout(self) -> None:
    """What 'setLayout' answers."""
    one, other = self.one, self.other
    #  void QWidget::setLayout(QLayout *a0)
    a0 = QHBoxLayout()
    one.setLayout(a0)
    self.assertAnswer(one.sizeHint(), QSize(22, 22))
    self.assertAnswer(one.minimumSizeHint(), QSize(22, 22))
    self.assertEqual(len(one.children()), 1)
    a02 = QHBoxLayout()
    other.setLayout(a02)
    self.assertAnswer(other.sizeHint(), QSize(22, 22))
    self.assertAnswer(other.minimumSizeHint(), QSize(22, 22))
    self.assertEqual(len(other.children()), 1)

  def test_set_parent(self) -> None:
    """What 'setParent' answers."""
    one, other = self.one, self.other
    #  void QWidget::setParent(QWidget *parent)
    parent = QWidget()
    one.setParent(parent)
    self.assertAnswer(one.isTopLevel(), False)
    self.assertAnswer(one.isWindow(), False)
    self.assertAnswer(one.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(one.isHidden(), False)
    self.assertAnswer(one.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(one.windowType(), Qt.WindowType.Widget)
    parent2 = QWidget()
    other.setParent(parent2)
    self.assertAnswer(other.isTopLevel(), False)
    self.assertAnswer(other.isWindow(), False)
    self.assertAnswer(other.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(other.isHidden(), False)
    self.assertAnswer(other.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(other.windowType(), Qt.WindowType.Widget)
    #  void QWidget::setParent(QWidget *parent, Qt::WindowFlags f)
    parent3 = QWidget()
    one.setParent(parent3, Qt.WindowFlags.Window)
    self.assertAnswer(one.isTopLevel(), True)
    self.assertAnswer(one.isWindow(), True)
    self.assertAnswer(one.normalGeometry(), QRect(0, 0, 640, 480))
    self.assertAnswer(one.isHidden(), True)
    self.assertAnswer(one.windowFlags(), Qt.WindowFlags(-2013204479))
    self.assertAnswer(one.windowType(), Qt.WindowType.Window)
    parent4 = QWidget()
    other.setParent(parent4, Qt.WindowFlags.WindowFullscreenButtonHint)

  def test_set_accept_drops(self) -> None:
    """What 'setAcceptDrops' answers."""
    one, other = self.one, self.other
    #  void QWidget::setAcceptDrops(bool on)
    one.setAcceptDrops(True)
    self.assertAnswer(one.acceptDrops(), True)
    other.setAcceptDrops(False)

  def test_set_window_flags(self) -> None:
    """What 'setWindowFlags' answers."""
    one, other = self.one, self.other
    #  void QWidget::setWindowFlags(Qt::WindowFlags type)
    one.setWindowFlags(Qt.WindowFlags.Window)
    other.setWindowFlags(Qt.WindowFlags.WindowFullscreenButtonHint)

  def test_set_window_flag(self) -> None:
    """What 'setWindowFlag' answers."""
    one, other = self.one, self.other
    #  void QWidget::setWindowFlag(Qt::WindowType a0, bool on)
    one.setWindowFlag(Qt.WindowType.Window, True)
    other.setWindowFlag(Qt.WindowType.WindowFullscreenButtonHint, False)
    self.assertAnswer(
        other.windowFlags(),
        Qt.WindowFlags.Window |
        Qt.WindowFlags.WindowTitleHint |
        Qt.WindowFlags.WindowSystemMenuHint |
        Qt.WindowFlags.WindowMinimizeButtonHint |
        Qt.WindowFlags.WindowMaximizeButtonHint |
        Qt.WindowFlags.WindowCloseButtonHint)
    one.setWindowFlag(Qt.WindowType.Window)

  def test_set_attribute(self) -> None:
    """What 'setAttribute' answers."""
    one, other = self.one, self.other
    #  void QWidget::setAttribute(Qt::WidgetAttribute a0, bool on)
    one.setAttribute(Qt.WidgetAttribute.WA_UnderMouse, True)
    self.assertAnswer(one.underMouse(), True)
    other.setAttribute(Qt.WidgetAttribute.WA_AttributeCount, False)
    one.setAttribute(Qt.WidgetAttribute.WA_UnderMouse)

  def test_set_auto_fill_background(self) -> None:
    """What 'setAutoFillBackground' answers."""
    one, other = self.one, self.other
    #  void QWidget::setAutoFillBackground(bool enabled)
    one.setAutoFillBackground(True)
    self.assertAnswer(one.autoFillBackground(), True)
    other.setAutoFillBackground(False)

  def test_set_input_method_hints(self) -> None:
    """What 'setInputMethodHints' answers."""
    one, other = self.one, self.other
    #  void QWidget::setInputMethodHints(Qt::InputMethodHints hints)
    one.setInputMethodHints(Qt.InputMethodHints.ImhHiddenText)
    self.assertAnswer(
        one.inputMethodHints(), Qt.InputMethodHints.ImhHiddenText)
    other.setInputMethodHints(Qt.InputMethodHints.ImhExclusiveInputMask)
    self.assertAnswer(
        other.inputMethodHints(), Qt.InputMethodHints.ImhExclusiveInputMask)

  def test_made(self) -> None:
    """What a new QWidget answers."""
    #  QWidget::QWidget(QWidget *parent, Qt::WindowFlags f)
    parent = QWidget()
    made = QWidget(parent, Qt.WindowFlags.Window)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    parent2 = QWidget()
    made = QWidget(parent2, Qt.WindowFlags.WindowFullscreenButtonHint)
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    made = QWidget()
    parent3 = QWidget()
    made = QWidget(parent3)
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)

  def test_create_win_id(self) -> None:
    """What 'createWinId' answers."""
    one, other = self.one, self.other
    #  void QWidget::createWinId()
    one.createWinId()
    other.createWinId()

  def test_unset_cursor(self) -> None:
    """What 'unsetCursor' answers."""
    one, other = self.one, self.other
    #  void QWidget::unsetCursor()
    one.unsetCursor()
    other.unsetCursor()

  def test_clear_mask(self) -> None:
    """What 'clearMask' answers."""
    one, other = self.one, self.other
    #  void QWidget::clearMask()
    one.clearMask()
    other.clearMask()

  def test_render(self) -> None:
    """What 'render' answers."""
    one, other = self.one, self.other
    #  void QWidget::render(QPaintDevice *target, const QPoint &targetOffset,
    #      const QRegion &sourceRegion, RenderFlags renderFlags)
    target = QPicture()
    one.render(
        target,
        QPoint(3, -4),
        QRegion(QRect(2, 3, 40, 30)),
        QWidget.RenderFlags.DrawWindowBackground)
    target2 = QPicture()
    other.render(
        target2,
        QPoint(-7, 5),
        QRegion(QRect(-5, 10, 25, 15)),
        QWidget.RenderFlags.IgnoreMask)
    target3 = QPicture()
    one.render(target3)
    target4 = QPicture()
    one.render(target4, QPoint(3, -4))
    target5 = QPicture()
    one.render(target5, QPoint(3, -4), QRegion(QRect(2, 3, 40, 30)))
    #  void QWidget::render(QPainter *painter, const QPoint &targetOffset,
    #      const QRegion &sourceRegion, RenderFlags renderFlags)
    painter = QPainter(QPixmap(40, 30))
    one.render(
        painter,
        QPoint(3, -4),
        QRegion(QRect(2, 3, 40, 30)),
        QWidget.RenderFlags.DrawWindowBackground)
    painter2 = QPainter(QPixmap(40, 30))
    other.render(
        painter2,
        QPoint(-7, 5),
        QRegion(QRect(-5, 10, 25, 15)),
        QWidget.RenderFlags.IgnoreMask)
    painter3 = QPainter(QPixmap(40, 30))
    one.render(painter3)
    painter4 = QPainter(QPixmap(40, 30))
    one.render(painter4, QPoint(3, -4))
    painter5 = QPainter(QPixmap(40, 30))
    one.render(painter5, QPoint(3, -4), QRegion(QRect(2, 3, 40, 30)))

  def test_grab(self) -> None:
    """What 'grab' answers."""
    one, other = self.one, self.other
    #  QPixmap QWidget::grab(const QRect &rectangle)
    given = one.grab(QRect(2, 3, 40, 30))
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.depth(), 32)
    self.assertAnswer(given.isDetached(), True)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    given = other.grab(QRect(-5, 10, 25, 15))
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.depth(), 32)
    self.assertAnswer(given.isDetached(), True)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)
    given = one.grab()
    self.assertIs(type(given), QPixmap)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.depth(), 32)
    self.assertAnswer(given.deviceIndependentSize(), QSizeF(640.0, 480.0))
    self.assertAnswer(given.isDetached(), True)
    self.assertAnswer(given.logicalDpiX(), 96)
    self.assertAnswer(given.logicalDpiY(), 96)
    self.assertAnswer(given.physicalDpiX(), 96)
    self.assertAnswer(given.physicalDpiY(), 96)

  def test_grab_gesture(self) -> None:
    """What 'grabGesture' answers."""
    one, other = self.one, self.other
    #  void QWidget::grabGesture(Qt::GestureType type, Qt::GestureFlags
    #      flags)
    one.grabGesture(
        Qt.GestureType.TapGesture,
        Qt.GestureFlags.DontStartGestureOnChildren)
    other.grabGesture(
        Qt.GestureType.CustomGesture,
        Qt.GestureFlags.IgnoredGesturesPropagateToParent)
    one.grabGesture(Qt.GestureType.TapGesture)

  def test_ungrab_gesture(self) -> None:
    """What 'ungrabGesture' answers."""
    one, other = self.one, self.other
    #  void QWidget::ungrabGesture(Qt::GestureType type)
    one.ungrabGesture(Qt.GestureType.TapGesture)
    other.ungrabGesture(Qt.GestureType.CustomGesture)

  def test_unset_layout_direction(self) -> None:
    """What 'unsetLayoutDirection' answers."""
    one, other = self.one, self.other
    #  void QWidget::unsetLayoutDirection()
    one.unsetLayoutDirection()
    other.unsetLayoutDirection()

  def test_unset_locale(self) -> None:
    """What 'unsetLocale' answers."""
    one, other = self.one, self.other
    #  void QWidget::unsetLocale()
    one.unsetLocale()
    other.unsetLocale()

  def test_activate_window(self) -> None:
    """What 'activateWindow' answers."""
    one, other = self.one, self.other
    #  void QWidget::activateWindow()
    one.activateWindow()
    other.activateWindow()

  def test_clear_focus(self) -> None:
    """What 'clearFocus' answers."""
    one, other = self.one, self.other
    #  void QWidget::clearFocus()
    one.clearFocus()
    other.clearFocus()

  def test_grab_mouse(self) -> None:
    """What 'grabMouse' answers."""
    one, other = self.one, self.other
    #  void QWidget::grabMouse()
    one.grabMouse()
    other.grabMouse()
    #  void QWidget::grabMouse(const QCursor &a0)
    one.grabMouse(QCursor(Qt.CursorShape.CrossCursor))
    other.grabMouse(QCursor(Qt.CursorShape.WaitCursor))

  def test_release_mouse(self) -> None:
    """What 'releaseMouse' answers."""
    one, other = self.one, self.other
    #  void QWidget::releaseMouse()
    one.releaseMouse()
    other.releaseMouse()

  def test_grab_keyboard(self) -> None:
    """What 'grabKeyboard' answers."""
    one, other = self.one, self.other
    #  void QWidget::grabKeyboard()
    one.grabKeyboard()
    other.grabKeyboard()

  def test_release_keyboard(self) -> None:
    """What 'releaseKeyboard' answers."""
    one, other = self.one, self.other
    #  void QWidget::releaseKeyboard()
    one.releaseKeyboard()
    other.releaseKeyboard()

  def test_grab_shortcut(self) -> None:
    """What 'grabShortcut' answers."""
    one, other = self.one, self.other
    #  int QWidget::grabShortcut(const QKeySequence &key, Qt::ShortcutContext
    #      context)
    one.grabShortcut(
        QKeySequence('Ctrl+A'), Qt.ShortcutContext.WindowShortcut)
    other.grabShortcut(
        QKeySequence('Alt+F4'),
        Qt.ShortcutContext.WidgetWithChildrenShortcut)
    one.grabShortcut(QKeySequence('Ctrl+A'))

  def test_release_shortcut(self) -> None:
    """What 'releaseShortcut' answers."""
    one, other = self.one, self.other
    #  void QWidget::releaseShortcut(int id)
    one.releaseShortcut(2)
    other.releaseShortcut(3)

  def test_update(self) -> None:
    """What 'update' answers."""
    one, other = self.one, self.other
    #  void QWidget::update()
    one.update()
    other.update()
    #  void QWidget::update(int x, int y, int w, int h)
    one.update(2, 3, 5, 7)
    other.update(3, 5, 7, 2)
    #  void QWidget::update(const QRect &a0)
    one.update(QRect(2, 3, 40, 30))
    other.update(QRect(-5, 10, 25, 15))
    #  void QWidget::update(const QRegion &a0)
    one.update(QRegion(QRect(2, 3, 40, 30)))
    other.update(QRegion(QRect(-5, 10, 25, 15)))

  def test_repaint(self) -> None:
    """What 'repaint' answers."""
    one, other = self.one, self.other
    #  void QWidget::repaint()
    one.repaint()
    other.repaint()
    #  void QWidget::repaint(int x, int y, int w, int h)
    one.repaint(2, 3, 5, 7)
    other.repaint(3, 5, 7, 2)
    #  void QWidget::repaint(const QRect &a0)
    one.repaint(QRect(2, 3, 40, 30))
    other.repaint(QRect(-5, 10, 25, 15))
    #  void QWidget::repaint(const QRegion &a0)
    one.repaint(QRegion(QRect(2, 3, 40, 30)))
    other.repaint(QRegion(QRect(-5, 10, 25, 15)))

  def test_show(self) -> None:
    """What 'show' answers."""
    one, other = self.one, self.other
    #  void QWidget::show()
    one.show()
    self.assertAnswer(one.isVisible(), True)
    self.assertAnswer(one.isHidden(), False)
    self.assertAnswer(one.visibleRegion(), QRegion(QRect(0, 0, 640, 480)))
    other.show()
    self.assertAnswer(other.isVisible(), True)
    self.assertAnswer(other.isHidden(), False)
    self.assertAnswer(other.visibleRegion(), QRegion(QRect(0, 0, 640, 480)))

  def test_hide(self) -> None:
    """What 'hide' answers."""
    one, other = self.one, self.other
    #  void QWidget::hide()
    one.hide()
    other.hide()

  def test_show_minimized(self) -> None:
    """What 'showMinimized' answers."""
    one, other = self.one, self.other
    #  void QWidget::showMinimized()
    one.showMinimized()
    self.assertAnswer(one.isVisible(), True)
    self.assertAnswer(one.isHidden(), False)
    self.assertAnswer(one.isMinimized(), True)
    self.assertAnswer(one.windowState(), Qt.WindowStates.WindowMinimized)
    self.assertAnswer(one.visibleRegion(), QRegion(QRect(0, 0, 640, 480)))
    other.showMinimized()
    self.assertAnswer(other.isVisible(), True)
    self.assertAnswer(other.isHidden(), False)
    self.assertAnswer(other.isMinimized(), True)
    self.assertAnswer(other.windowState(), Qt.WindowStates.WindowMinimized)
    self.assertAnswer(other.visibleRegion(), QRegion(QRect(0, 0, 640, 480)))

  def test_show_maximized(self) -> None:
    """What 'showMaximized' answers."""
    one, other = self.one, self.other
    #  void QWidget::showMaximized()
    one.showMaximized()
    self.assertAnswer(one.isVisible(), True)
    self.assertAnswer(one.isHidden(), False)
    self.assertAnswer(one.isMaximized(), True)
    self.assertAnswer(one.windowState(), Qt.WindowStates.WindowMaximized)
    self.assertAnswer(one.visibleRegion(), QRegion(QRect(0, 0, 640, 480)))
    other.showMaximized()
    self.assertAnswer(other.isVisible(), True)
    self.assertAnswer(other.isHidden(), False)
    self.assertAnswer(other.isMaximized(), True)
    self.assertAnswer(other.windowState(), Qt.WindowStates.WindowMaximized)
    self.assertAnswer(other.visibleRegion(), QRegion(QRect(0, 0, 640, 480)))

  def test_show_full_screen(self) -> None:
    """What 'showFullScreen' answers."""
    one, other = self.one, self.other
    #  void QWidget::showFullScreen()
    one.showFullScreen()
    self.assertAnswer(one.isVisible(), True)
    self.assertAnswer(one.isHidden(), False)
    self.assertAnswer(one.isFullScreen(), True)
    self.assertAnswer(one.windowState(), Qt.WindowStates.WindowFullScreen)
    self.assertAnswer(one.visibleRegion(), QRegion(QRect(0, 0, 640, 480)))
    other.showFullScreen()
    self.assertAnswer(other.isVisible(), True)
    self.assertAnswer(other.isHidden(), False)
    self.assertAnswer(other.isFullScreen(), True)
    self.assertAnswer(other.windowState(), Qt.WindowStates.WindowFullScreen)
    self.assertAnswer(other.visibleRegion(), QRegion(QRect(0, 0, 640, 480)))

  def test_show_normal(self) -> None:
    """What 'showNormal' answers."""
    one, other = self.one, self.other
    #  void QWidget::showNormal()
    one.showNormal()
    self.assertAnswer(one.isVisible(), True)
    self.assertAnswer(one.isHidden(), False)
    self.assertAnswer(one.visibleRegion(), QRegion(QRect(0, 0, 640, 480)))
    other.showNormal()
    self.assertAnswer(other.isVisible(), True)
    self.assertAnswer(other.isHidden(), False)
    self.assertAnswer(other.visibleRegion(), QRegion(QRect(0, 0, 640, 480)))

  def test_close(self) -> None:
    """What 'close' answers."""
    one, other = self.one, self.other
    #  bool QWidget::close()
    self.assertAnswer(one.close(), True)
    self.assertAnswer(other.close(), True)

  def test_raise(self) -> None:
    """What 'raise_' answers."""
    one, other = self.one, self.other
    #  void QWidget::raise()
    one.raise_()
    other.raise_()

  def test_lower(self) -> None:
    """What 'lower' answers."""
    one, other = self.one, self.other
    #  void QWidget::lower()
    one.lower()
    other.lower()

  def test_stack_under(self) -> None:
    """What 'stackUnder' answers."""
    one, other = self.one, self.other
    #  void QWidget::stackUnder(QWidget *a0)
    a0 = QWidget()
    one.stackUnder(a0)
    a02 = QWidget()
    other.stackUnder(a02)

  def test_move(self) -> None:
    """What 'move' answers."""
    one, other = self.one, self.other
    #  void QWidget::move(int x, int y)
    one.move(2, 3)
    self.assertAnswer(one.frameGeometry(), QRect(2, 3, 640, 480))
    self.assertAnswer(one.geometry(), QRect(2, 3, 640, 480))
    self.assertAnswer(one.normalGeometry(), QRect(2, 3, 640, 480))
    self.assertAnswer(one.x(), 2)
    self.assertAnswer(one.y(), 3)
    self.assertAnswer(one.pos(), QPoint(2, 3))
    other.move(3, 5)
    self.assertAnswer(other.frameGeometry(), QRect(3, 5, 640, 480))
    self.assertAnswer(other.geometry(), QRect(3, 5, 640, 480))
    self.assertAnswer(other.normalGeometry(), QRect(3, 5, 640, 480))
    self.assertAnswer(other.x(), 3)
    self.assertAnswer(other.y(), 5)
    self.assertAnswer(other.pos(), QPoint(3, 5))
    #  void QWidget::move(const QPoint &a0)
    one.move(QPoint(3, -4))
    self.assertAnswer(one.frameGeometry(), QRect(3, -4, 640, 480))
    self.assertAnswer(one.geometry(), QRect(3, -4, 640, 480))
    self.assertAnswer(one.normalGeometry(), QRect(3, -4, 640, 480))
    self.assertAnswer(one.x(), 3)
    self.assertAnswer(one.y(), -4)
    self.assertAnswer(one.pos(), QPoint(3, -4))
    other.move(QPoint(-7, 5))
    self.assertAnswer(other.frameGeometry(), QRect(-7, 5, 640, 480))
    self.assertAnswer(other.geometry(), QRect(-7, 5, 640, 480))
    self.assertAnswer(other.normalGeometry(), QRect(-7, 5, 640, 480))
    self.assertAnswer(other.x(), -7)
    self.assertAnswer(other.pos(), QPoint(-7, 5))

  def test_resize(self) -> None:
    """What 'resize' answers."""
    one, other = self.one, self.other
    #  void QWidget::resize(int w, int h)
    one.resize(2, 3)
    self.assertAnswer(one.frameGeometry(), QRect(0, 0, 2, 3))
    self.assertAnswer(one.geometry(), QRect(0, 0, 2, 3))
    self.assertAnswer(one.normalGeometry(), QRect(0, 0, 2, 3))
    self.assertAnswer(one.frameSize(), QSize(2, 3))
    self.assertAnswer(one.size(), QSize(2, 3))
    self.assertAnswer(one.width(), 2)
    self.assertAnswer(one.height(), 3)
    self.assertAnswer(one.rect(), QRect(0, 0, 2, 3))
    self.assertAnswer(one.contentsRect(), QRect(0, 0, 2, 3))
    self.assertAnswer(one.widthMM(), 0)
    self.assertAnswer(one.heightMM(), 0)
    other.resize(3, 5)
    self.assertAnswer(other.frameGeometry(), QRect(0, 0, 3, 5))
    self.assertAnswer(other.geometry(), QRect(0, 0, 3, 5))
    self.assertAnswer(other.normalGeometry(), QRect(0, 0, 3, 5))
    self.assertAnswer(other.frameSize(), QSize(3, 5))
    self.assertAnswer(other.size(), QSize(3, 5))
    self.assertAnswer(other.width(), 3)
    self.assertAnswer(other.height(), 5)
    self.assertAnswer(other.rect(), QRect(0, 0, 3, 5))
    self.assertAnswer(other.contentsRect(), QRect(0, 0, 3, 5))
    self.assertAnswer(other.widthMM(), 0)
    self.assertAnswer(other.heightMM(), 1)
    #  void QWidget::resize(const QSize &a0)
    one.resize(QSize(30, 20))
    self.assertAnswer(one.frameGeometry(), QRect(0, 0, 30, 20))
    self.assertAnswer(one.geometry(), QRect(0, 0, 30, 20))
    self.assertAnswer(one.normalGeometry(), QRect(0, 0, 30, 20))
    self.assertAnswer(one.frameSize(), QSize(30, 20))
    self.assertAnswer(one.size(), QSize(30, 20))
    self.assertAnswer(one.width(), 30)
    self.assertAnswer(one.height(), 20)
    self.assertAnswer(one.rect(), QRect(0, 0, 30, 20))
    self.assertAnswer(one.contentsRect(), QRect(0, 0, 30, 20))
    other.resize(QSize(7, 45))
    self.assertAnswer(other.frameGeometry(), QRect(0, 0, 7, 45))
    self.assertAnswer(other.geometry(), QRect(0, 0, 7, 45))
    self.assertAnswer(other.normalGeometry(), QRect(0, 0, 7, 45))
    self.assertAnswer(other.frameSize(), QSize(7, 45))
    self.assertAnswer(other.size(), QSize(7, 45))
    self.assertAnswer(other.width(), 7)
    self.assertAnswer(other.height(), 45)
    self.assertAnswer(other.rect(), QRect(0, 0, 7, 45))
    self.assertAnswer(other.contentsRect(), QRect(0, 0, 7, 45))

  def test_restore_geometry(self) -> None:
    """What 'restoreGeometry' answers."""
    one, other = self.one, self.other
    #  bool QWidget::restoreGeometry(const QByteArray &geometry)
    self.assertAnswer(one.restoreGeometry(QByteArray(b'Hello World')), False)
    self.assertAnswer(other.restoreGeometry(QByteArray(b'abcdefgh')), False)
    self.assertAnswer(one.restoreGeometry(QByteArray(b'x=1; y=2')), False)
    self.assertAnswer(
        other.restoreGeometry(QByteArray(b'Hello World')), False)

  def test_adjust_size(self) -> None:
    """What 'adjustSize' answers."""
    one, other = self.one, self.other
    #  void QWidget::adjustSize()
    one.adjustSize()
    other.adjustSize()

  def test_override_window_state(self) -> None:
    """What 'overrideWindowState' answers."""
    one, other = self.one, self.other
    #  void QWidget::overrideWindowState(Qt::WindowStates state)
    one.overrideWindowState(Qt.WindowStates.WindowMinimized)
    self.assertAnswer(one.isMinimized(), True)
    self.assertAnswer(one.windowState(), Qt.WindowStates.WindowMinimized)
    other.overrideWindowState(Qt.WindowStates.WindowActive)
    self.assertAnswer(other.windowState(), Qt.WindowStates.WindowActive)

  def test_update_geometry(self) -> None:
    """What 'updateGeometry' answers."""
    one, other = self.one, self.other
    #  void QWidget::updateGeometry()
    one.updateGeometry()
    other.updateGeometry()

  def test_scroll(self) -> None:
    """What 'scroll' answers."""
    one, other = self.one, self.other
    #  void QWidget::scroll(int dx, int dy)
    one.scroll(2, 3)
    other.scroll(3, 5)
    #  void QWidget::scroll(int dx, int dy, const QRect &a2)
    one.scroll(2, 3, QRect(2, 3, 40, 30))
    other.scroll(3, 5, QRect(-5, 10, 25, 15))

  def test_add_action(self) -> None:
    """What 'addAction' answers."""
    one, other = self.one, self.other
    #  void QWidget::addAction(QAction *action)
    action = QAction('Hello World')
    one.addAction(action)
    self.assertEqual(len(one.actions()), 1)
    action2 = QAction('abcdefgh')
    other.addAction(action2)
    self.assertEqual(len(other.actions()), 1)
    #  QAction *QWidget::addAction(const QString &text)
    self.assertIs(type(one.addAction('Hello World')), QAction)
    self.assertEqual(len(one.actions()), 2)
    self.assertEqual(len(one.children()), 1)
    self.assertIs(type(other.addAction('abcdefgh')), QAction)
    self.assertEqual(len(other.actions()), 2)
    self.assertEqual(len(other.children()), 1)
    #  QAction *QWidget::addAction(const QIcon &icon, const QString &text)
    self.assertIs(type(one.addAction(QIcon(), 'Hello World')), QAction)
    self.assertEqual(len(one.actions()), 3)
    self.assertEqual(len(one.children()), 2)
    self.assertIs(type(other.addAction(QIcon(), 'abcdefgh')), QAction)
    self.assertEqual(len(other.actions()), 3)
    self.assertEqual(len(other.children()), 2)
    #  QAction *QWidget::addAction(const QString &text, const QObject
    #      *receiver, const char *member, Qt::ConnectionType type)
    receiver = QObject()
    self.assertIs(
        type(
            one.addAction(
                'Hello World',
                receiver,
                'Hello World',
                Qt.ConnectionType.DirectConnection)),
        QAction)
    self.assertEqual(len(one.actions()), 4)
    self.assertEqual(len(one.children()), 3)
    receiver2 = QObject()
    self.assertIs(
        type(
            other.addAction(
                'abcdefgh',
                receiver2,
                'abcdefgh',
                Qt.ConnectionType.SingleShotConnection)),
        QAction)
    self.assertEqual(len(other.actions()), 4)
    self.assertEqual(len(other.children()), 3)
    receiver3 = QObject()
    self.assertIs(
        type(one.addAction('Hello World', receiver3, 'Hello World')),
        QAction)
    self.assertEqual(len(one.actions()), 5)
    self.assertEqual(len(one.children()), 4)
    #  QAction *QWidget::addAction(const QIcon &icon, const QString &text,
    #      const QObject *receiver, const char *member, Qt::ConnectionType
    #      type)
    receiver4 = QObject()
    self.assertIs(
        type(
            one.addAction(
                QIcon(),
                'Hello World',
                receiver4,
                'Hello World',
                Qt.ConnectionType.DirectConnection)),
        QAction)
    self.assertEqual(len(one.actions()), 6)
    self.assertEqual(len(one.children()), 5)
    receiver5 = QObject()
    self.assertIs(
        type(
            other.addAction(
                QIcon(),
                'abcdefgh',
                receiver5,
                'abcdefgh',
                Qt.ConnectionType.SingleShotConnection)),
        QAction)
    self.assertEqual(len(other.actions()), 5)
    self.assertEqual(len(other.children()), 4)
    receiver6 = QObject()
    self.assertIs(
        type(
            one.addAction(QIcon(), 'Hello World', receiver6, 'Hello World')),
        QAction)
    self.assertEqual(len(one.actions()), 7)
    self.assertEqual(len(one.children()), 6)
    #  QAction *QWidget::addAction(const QString &text, const QKeySequence
    #      &shortcut)
    self.assertIs(
        type(one.addAction('Hello World', QKeySequence('Ctrl+A'))), QAction)
    self.assertEqual(len(one.actions()), 8)
    self.assertEqual(len(one.children()), 7)
    self.assertIs(
        type(other.addAction('abcdefgh', QKeySequence('Alt+F4'))), QAction)
    self.assertEqual(len(other.actions()), 6)
    self.assertEqual(len(other.children()), 5)
    #  QAction *QWidget::addAction(const QIcon &icon, const QString &text,
    #      const QKeySequence &shortcut)
    self.assertIs(
        type(one.addAction(QIcon(), 'Hello World', QKeySequence('Ctrl+A'))),
        QAction)
    self.assertEqual(len(one.actions()), 9)
    self.assertEqual(len(one.children()), 8)
    self.assertIs(
        type(other.addAction(QIcon(), 'abcdefgh', QKeySequence('Alt+F4'))),
        QAction)
    self.assertEqual(len(other.actions()), 7)
    self.assertEqual(len(other.children()), 6)
    #  QAction *QWidget::addAction(const QString &text, const QKeySequence
    #      &shortcut, const QObject *receiver, const char *member,
    #      Qt::ConnectionType type)
    receiver7 = QObject()
    self.assertIs(
        type(
            one.addAction(
                'Hello World',
                QKeySequence('Ctrl+A'),
                receiver7,
                'Hello World',
                Qt.ConnectionType.DirectConnection)),
        QAction)
    self.assertEqual(len(one.actions()), 10)
    self.assertEqual(len(one.children()), 9)
    receiver8 = QObject()
    self.assertIs(
        type(
            other.addAction(
                'abcdefgh',
                QKeySequence('Alt+F4'),
                receiver8,
                'abcdefgh',
                Qt.ConnectionType.SingleShotConnection)),
        QAction)
    self.assertEqual(len(other.actions()), 8)
    self.assertEqual(len(other.children()), 7)
    receiver9 = QObject()
    self.assertIs(
        type(
            one.addAction(
                'Hello World',
                QKeySequence('Ctrl+A'),
                receiver9,
                'Hello World')),
        QAction)
    self.assertEqual(len(one.actions()), 11)
    self.assertEqual(len(one.children()), 10)
    #  QAction *QWidget::addAction(const QIcon &icon, const QString &text,
    #      const QKeySequence &shortcut, const QObject *receiver, const char
    #      *member, Qt::ConnectionType type)
    receiver10 = QObject()
    self.assertIs(
        type(
            one.addAction(
                QIcon(),
                'Hello World',
                QKeySequence('Ctrl+A'),
                receiver10,
                'Hello World',
                Qt.ConnectionType.DirectConnection)),
        QAction)
    self.assertEqual(len(one.actions()), 12)
    self.assertEqual(len(one.children()), 11)
    receiver11 = QObject()
    self.assertIs(
        type(
            other.addAction(
                QIcon(),
                'abcdefgh',
                QKeySequence('Alt+F4'),
                receiver11,
                'abcdefgh',
                Qt.ConnectionType.SingleShotConnection)),
        QAction)
    self.assertEqual(len(other.actions()), 9)
    self.assertEqual(len(other.children()), 8)
    receiver12 = QObject()
    self.assertIs(
        type(
            one.addAction(
                QIcon(),
                'Hello World',
                QKeySequence('Ctrl+A'),
                receiver12,
                'Hello World')),
        QAction)
    self.assertEqual(len(one.actions()), 13)
    self.assertEqual(len(one.children()), 12)

  def test_add_actions(self) -> None:
    """What 'addActions' answers."""
    one, other = self.one, self.other
    #  void QWidget::addActions(const QList<QAction *> &actions)
    one.addActions(QList[QAction]([QAction(), QAction()]))
    self.assertEqual(len(one.actions()), 2)
    other.addActions(QList[QAction]([QAction(), QAction()]))
    self.assertEqual(len(other.actions()), 2)

  def test_insert_actions(self) -> None:
    """What 'insertActions' answers."""
    one, other = self.one, self.other
    #  void QWidget::insertActions(QAction *before, const QList<QAction *>
    #      &actions)
    before = QAction('Hello World')
    one.insertActions(before, QList[QAction]([QAction(), QAction()]))
    self.assertEqual(len(one.actions()), 2)
    before2 = QAction('abcdefgh')
    other.insertActions(before2, QList[QAction]([QAction(), QAction()]))
    self.assertEqual(len(other.actions()), 2)

  def test_insert_action(self) -> None:
    """What 'insertAction' answers."""
    one, other = self.one, self.other
    #  void QWidget::insertAction(QAction *before, QAction *action)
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
    #  void QWidget::removeAction(QAction *action)
    action = QAction('Hello World')
    one.removeAction(action)
    action2 = QAction('abcdefgh')
    other.removeAction(action2)

  def test_ensure_polished(self) -> None:
    """What 'ensurePolished' answers."""
    one, other = self.one, self.other
    #  void QWidget::ensurePolished() const
    one.ensurePolished()
    other.ensurePolished()

  def test_window_title_changed(self) -> None:
    """What 'windowTitleChanged' answers."""
    one, other = self.one, self.other
    #  void QWidget::windowTitleChanged(const QString &title)
    self.assertEmits(
        one.windowTitleChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.windowTitleChanged, ('abcdefgh',), ('abcdefgh',))

  def test_window_icon_text_changed(self) -> None:
    """What 'windowIconTextChanged' answers."""
    one, other = self.one, self.other
    #  void QWidget::windowIconTextChanged(const QString &iconText)
    self.assertEmits(
        one.windowIconTextChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(
        other.windowIconTextChanged, ('abcdefgh',), ('abcdefgh',))

  def test_custom_context_menu_requested(self) -> None:
    """What 'customContextMenuRequested' answers."""
    one, other = self.one, self.other
    #  void QWidget::customContextMenuRequested(const QPoint &pos)
    self.assertEmits(
        one.customContextMenuRequested, (QPoint(3, -4),), (QPoint(3, -4),))
    self.assertEmits(
        other.customContextMenuRequested, (QPoint(-7, 5),), (QPoint(-7, 5),))

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QWidget::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), True)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), True)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), True)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), True)

  def test_mouse_press_event(self) -> None:
    """What 'mousePressEvent' answers."""
    one, other = self.one, self.other
    #  void QWidget::mousePressEvent(QMouseEvent *event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mousePressEvent(event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mousePressEvent(event)

  def test_mouse_release_event(self) -> None:
    """What 'mouseReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QWidget::mouseReleaseEvent(QMouseEvent *event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseReleaseEvent(event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseReleaseEvent(event)

  def test_mouse_double_click_event(self) -> None:
    """What 'mouseDoubleClickEvent' answers."""
    one, other = self.one, self.other
    #  void QWidget::mouseDoubleClickEvent(QMouseEvent *event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseDoubleClickEvent(event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseDoubleClickEvent(event)

  def test_mouse_move_event(self) -> None:
    """What 'mouseMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QWidget::mouseMoveEvent(QMouseEvent *event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseMoveEvent(event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseMoveEvent(event)

  def test_wheel_event(self) -> None:
    """What 'wheelEvent' answers."""
    one, other = self.one, self.other
    #  void QWidget::wheelEvent(QWheelEvent *event)
    event = QWheelEvent(
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        QPoint(0, 0),
        QPoint(0, 120),
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.NoModifier,
        Qt.ScrollPhase.NoScrollPhase,
        False)
    one.wheelEvent(event)
    event = QWheelEvent(
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        QPoint(0, 0),
        QPoint(0, -240),
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.NoModifier,
        Qt.ScrollPhase.NoScrollPhase,
        False)
    other.wheelEvent(event)

  def test_key_press_event(self) -> None:
    """What 'keyPressEvent' answers."""
    one, other = self.one, self.other
    #  void QWidget::keyPressEvent(QKeyEvent *event)
    event = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyPressEvent(event)
    event = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyPressEvent(event)

  def test_key_release_event(self) -> None:
    """What 'keyReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QWidget::keyReleaseEvent(QKeyEvent *event)
    event = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyReleaseEvent(event)
    event = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyReleaseEvent(event)

  def test_focus_in_event(self) -> None:
    """What 'focusInEvent' answers."""
    one, other = self.one, self.other
    #  void QWidget::focusInEvent(QFocusEvent *event)
    event = QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusInEvent(event)
    event = QFocusEvent(QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusInEvent(event)

  def test_focus_out_event(self) -> None:
    """What 'focusOutEvent' answers."""
    one, other = self.one, self.other
    #  void QWidget::focusOutEvent(QFocusEvent *event)
    event = QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusOutEvent(event)
    event = QFocusEvent(QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusOutEvent(event)

  def test_enter_event(self) -> None:
    """What 'enterEvent' answers."""
    one, other = self.one, self.other
    #  void QWidget::enterEvent(QEnterEvent *event)
    event = QEnterEvent(
        QPointF(1.5, 2.0), QPointF(1.5, 2.0), QPointF(11.5, 12.0))
    one.enterEvent(event)
    event = QEnterEvent(
        QPointF(3.0, 4.5), QPointF(3.0, 4.5), QPointF(13.0, 14.5))
    other.enterEvent(event)

  def test_leave_event(self) -> None:
    """What 'leaveEvent' answers."""
    one, other = self.one, self.other
    #  void QWidget::leaveEvent(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    one.leaveEvent(event)
    event = QEvent(QEvent.Type.Leave)
    other.leaveEvent(event)

  def test_paint_event(self) -> None:
    """What 'paintEvent' answers."""
    one, other = self.one, self.other
    #  void QWidget::paintEvent(QPaintEvent *event)
    event = QPaintEvent(QRect(1, 2, 30, 20))
    one.paintEvent(event)
    event = QPaintEvent(QRect(0, 0, 5, 4))
    other.paintEvent(event)

  def test_move_event(self) -> None:
    """What 'moveEvent' answers."""
    one, other = self.one, self.other
    #  void QWidget::moveEvent(QMoveEvent *event)
    event = QMoveEvent(QPoint(4, 3), QPoint(2, 1))
    one.moveEvent(event)
    event = QMoveEvent(QPoint(25, 15), QPoint(4, 3))
    other.moveEvent(event)

  def test_resize_event(self) -> None:
    """What 'resizeEvent' answers."""
    one, other = self.one, self.other
    #  void QWidget::resizeEvent(QResizeEvent *event)
    event = QResizeEvent(QSize(40, 30), QSize(20, 10))
    one.resizeEvent(event)
    event = QResizeEvent(QSize(25, 15), QSize(40, 30))
    other.resizeEvent(event)

  def test_close_event(self) -> None:
    """What 'closeEvent' answers."""
    one, other = self.one, self.other
    #  void QWidget::closeEvent(QCloseEvent *event)
    event = QCloseEvent()
    one.closeEvent(event)
    event = QCloseEvent()
    other.closeEvent(event)

  def test_context_menu_event(self) -> None:
    """What 'contextMenuEvent' answers."""
    one, other = self.one, self.other
    #  void QWidget::contextMenuEvent(QContextMenuEvent *event)
    event = QContextMenuEvent(
        QContextMenuEvent.Reason.Keyboard, QPoint(4, 3), QPoint(14, 13))
    one.contextMenuEvent(event)
    event = QContextMenuEvent(
        QContextMenuEvent.Reason.Keyboard, QPoint(4, 3), QPoint(14, 13))
    other.contextMenuEvent(event)

  def test_action_event(self) -> None:
    """What 'actionEvent' answers."""
    one, other = self.one, self.other
    #  void QWidget::actionEvent(QActionEvent *event)
    event = QActionEvent(QEvent.Type.ActionAdded.value, QAction('a'))
    one.actionEvent(event)
    event = QActionEvent(QEvent.Type.ActionAdded.value, QAction('a'))
    other.actionEvent(event)

  def test_drag_enter_event(self) -> None:
    """What 'dragEnterEvent' answers."""
    one, other = self.one, self.other
    #  void QWidget::dragEnterEvent(QDragEnterEvent *event)
    event = QDragEnterEvent(
        QPoint(3, 4),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.dragEnterEvent(event)
    event = QDragEnterEvent(
        QPoint(3, 4),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    other.dragEnterEvent(event)

  def test_drag_move_event(self) -> None:
    """What 'dragMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QWidget::dragMoveEvent(QDragMoveEvent *event)
    event = QDragMoveEvent(
        QPoint(3, 4),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.dragMoveEvent(event)
    event = QDragMoveEvent(
        QPoint(3, 4),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    other.dragMoveEvent(event)

  def test_drag_leave_event(self) -> None:
    """What 'dragLeaveEvent' answers."""
    one, other = self.one, self.other
    #  void QWidget::dragLeaveEvent(QDragLeaveEvent *event)
    event = QDragLeaveEvent()
    one.dragLeaveEvent(event)
    event = QDragLeaveEvent()
    other.dragLeaveEvent(event)

  def test_drop_event(self) -> None:
    """What 'dropEvent' answers."""
    one, other = self.one, self.other
    #  void QWidget::dropEvent(QDropEvent *event)
    event = QDropEvent(
        QPointF(1.5, 2.0),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.dropEvent(event)
    event = QDropEvent(
        QPointF(1.5, 2.0),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    other.dropEvent(event)

  def test_show_event(self) -> None:
    """What 'showEvent' answers."""
    one, other = self.one, self.other
    #  void QWidget::showEvent(QShowEvent *event)
    event = QShowEvent()
    one.showEvent(event)
    event = QShowEvent()
    other.showEvent(event)

  def test_hide_event(self) -> None:
    """What 'hideEvent' answers."""
    one, other = self.one, self.other
    #  void QWidget::hideEvent(QHideEvent *event)
    event = QHideEvent()
    one.hideEvent(event)
    event = QHideEvent()
    other.hideEvent(event)

  def test_change_event(self) -> None:
    """What 'changeEvent' answers."""
    one, other = self.one, self.other
    #  void QWidget::changeEvent(QEvent *a0)
    a0 = QEvent(QEvent.Type.EnabledChange)
    one.changeEvent(a0)
    a0 = QEvent(QEvent.Type.Leave)
    other.changeEvent(a0)

  def test_init_painter(self) -> None:
    """What 'initPainter' answers."""
    one, other = self.one, self.other
    #  void QWidget::initPainter(QPainter *painter) const
    painter = QPainter(QPixmap(40, 30))
    one.initPainter(painter)
    painter2 = QPainter(QPixmap(40, 30))
    other.initPainter(painter2)

  def test_input_method_event(self) -> None:
    """What 'inputMethodEvent' answers."""
    one, other = self.one, self.other
    #  void QWidget::inputMethodEvent(QInputMethodEvent *a0)
    a0 = QInputMethodEvent()
    one.inputMethodEvent(a0)
    a0 = QInputMethodEvent()
    other.inputMethodEvent(a0)

  def test_update_micro_focus(self) -> None:
    """What 'updateMicroFocus' answers."""
    one, other = self.one, self.other
    #  void QWidget::updateMicroFocus(Qt::InputMethodQuery query)
    one.updateMicroFocus(Qt.InputMethodQuery.ImEnabled)
    other.updateMicroFocus(Qt.InputMethodQuery.ImQueryAll)
    one.updateMicroFocus()

  def test_destroy(self) -> None:
    """What 'destroy' answers."""
    one, other = self.one, self.other
    #  void QWidget::destroy(bool destroyWindow, bool destroySubWindows)
    one.destroy(True, False)
    other.destroy(False, True)
    one.destroy()
    one.destroy(True)

  def test_focus_next_prev_child(self) -> None:
    """What 'focusNextPrevChild' answers."""
    one, other = self.one, self.other
    #  bool QWidget::focusNextPrevChild(bool next)
    self.assertAnswer(one.focusNextPrevChild(True), False)
    self.assertAnswer(other.focusNextPrevChild(False), False)
    self.assertAnswer(one.focusNextPrevChild(True), False)
    self.assertAnswer(other.focusNextPrevChild(False), False)

  def test_focus_next_child(self) -> None:
    """What 'focusNextChild' answers."""
    one, other = self.one, self.other
    #  bool QWidget::focusNextChild()
    self.assertAnswer(one.focusNextChild(), False)
    self.assertAnswer(other.focusNextChild(), False)

  def test_focus_previous_child(self) -> None:
    """What 'focusPreviousChild' answers."""
    one, other = self.one, self.other
    #  bool QWidget::focusPreviousChild()
    self.assertAnswer(one.focusPreviousChild(), False)
    self.assertAnswer(other.focusPreviousChild(), False)

class TestQWidgetOfQt(TestQWidget):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
