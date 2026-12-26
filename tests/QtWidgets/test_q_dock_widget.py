"""
TestQDockWidget asks each function of QDockWidget what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QRect, QSize, Qt
from cutienator.QtGui import QAction, QCloseEvent, QPaintEvent, QRegion
from cutienator.QtWidgets import QApplication, QDockWidget
from cutienator.QtWidgets import QStyleOptionDockWidget, QWidget

from tests.charon_test import CharonTest


class TestQDockWidget(CharonTest):
  """The functions of QDockWidget."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDockWidget()
    self.other = QDockWidget()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QDockWidget::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QDockWidget.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QDockWidget.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QDockWidget.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QDockWidget.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QDockWidget::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_widget(self) -> None:
    """What 'widget' answers."""
    one, other = self.one, self.other
    #  QWidget *QDockWidget::widget() const
    self.assertIsNone(one.widget())
    self.assertIsNone(other.widget())

  def test_features(self) -> None:
    """What 'features' answers."""
    one, other = self.one, self.other
    #  DockWidgetFeatures QDockWidget::features() const
    self.assertAnswer(
        one.features(),
        QDockWidget.DockWidgetFeatures.DockWidgetClosable |
        QDockWidget.DockWidgetFeatures.DockWidgetMovable |
        QDockWidget.DockWidgetFeatures.DockWidgetFloatable)
    self.assertAnswer(
        other.features(),
        QDockWidget.DockWidgetFeatures.DockWidgetClosable |
        QDockWidget.DockWidgetFeatures.DockWidgetMovable |
        QDockWidget.DockWidgetFeatures.DockWidgetFloatable)

  def test_is_floating(self) -> None:
    """What 'isFloating' answers."""
    one, other = self.one, self.other
    #  bool QDockWidget::isFloating() const
    self.assertAnswer(one.isFloating(), True)
    self.assertAnswer(other.isFloating(), True)

  def test_allowed_areas(self) -> None:
    """What 'allowedAreas' answers."""
    one, other = self.one, self.other
    #  Qt::DockWidgetAreas QDockWidget::allowedAreas() const
    self.assertAnswer(
        one.allowedAreas(), Qt.DockWidgetAreas.DockWidgetArea_Mask)
    self.assertAnswer(
        other.allowedAreas(), Qt.DockWidgetAreas.DockWidgetArea_Mask)

  def test_title_bar_widget(self) -> None:
    """What 'titleBarWidget' answers."""
    one, other = self.one, self.other
    #  QWidget *QDockWidget::titleBarWidget() const
    self.assertIsNone(one.titleBarWidget())
    self.assertIsNone(other.titleBarWidget())

  def test_dock_location(self) -> None:
    """What 'dockLocation' answers."""
    one, other = self.one, self.other
    #  Qt::DockWidgetArea QDockWidget::dockLocation() const
    self.assertAnswer(one.dockLocation(), Qt.DockWidgetArea.NoDockWidgetArea)
    self.assertAnswer(
        other.dockLocation(), Qt.DockWidgetArea.NoDockWidgetArea)

  def test_is_area_allowed(self) -> None:
    """What 'isAreaAllowed' answers."""
    one, other = self.one, self.other
    #  bool QDockWidget::isAreaAllowed(Qt::DockWidgetArea area) const
    self.assertAnswer(
        one.isAreaAllowed(Qt.DockWidgetArea.LeftDockWidgetArea), True)
    self.assertAnswer(
        other.isAreaAllowed(Qt.DockWidgetArea.DockWidgetArea_Mask), True)
    self.assertAnswer(
        one.isAreaAllowed(Qt.DockWidgetArea.TopDockWidgetArea), True)
    self.assertAnswer(
        other.isAreaAllowed(Qt.DockWidgetArea.RightDockWidgetArea), True)

  def test_toggle_view_action(self) -> None:
    """What 'toggleViewAction' answers."""
    one, other = self.one, self.other
    #  QAction *QDockWidget::toggleViewAction() const
    self.assertIs(type(one.toggleViewAction()), QAction)
    self.assertIs(type(other.toggleViewAction()), QAction)

  def test_set_widget(self) -> None:
    """What 'setWidget' answers."""
    one, other = self.one, self.other
    #  void QDockWidget::setWidget(QWidget *widget)
    widget = QWidget()
    one.setWidget(widget)
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    self.assertEqual(len(one.children()), 5)
    widget2 = QWidget()
    other.setWidget(widget2)
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    self.assertEqual(len(other.children()), 5)

  def test_set_features(self) -> None:
    """What 'setFeatures' answers."""
    one, other = self.one, self.other
    #  void QDockWidget::setFeatures(DockWidgetFeatures features)
    one.setFeatures(QDockWidget.DockWidgetFeatures.DockWidgetClosable)
    self.assertAnswer(
        one.features(), QDockWidget.DockWidgetFeatures.DockWidgetClosable)
    other.setFeatures(QDockWidget.DockWidgetFeatures.Reserved)
    self.assertAnswer(
        other.features(),
        QDockWidget.DockWidgetFeatures.DockWidgetFeatureMask)

  def test_set_floating(self) -> None:
    """What 'setFloating' answers."""
    one, other = self.one, self.other
    #  void QDockWidget::setFloating(bool floating)
    one.setFloating(True)
    self.assertAnswer(one.windowType(), Qt.WindowType.Tool)
    other.setFloating(False)
    self.assertAnswer(
        other.windowFlags(),
        Qt.WindowFlags.Window | Qt.WindowFlags.FramelessWindowHint)

  def test_set_allowed_areas(self) -> None:
    """What 'setAllowedAreas' answers."""
    one, other = self.one, self.other
    #  void QDockWidget::setAllowedAreas(Qt::DockWidgetAreas areas)
    one.setAllowedAreas(Qt.DockWidgetAreas.LeftDockWidgetArea)
    self.assertAnswer(
        one.allowedAreas(), Qt.DockWidgetAreas.LeftDockWidgetArea)
    other.setAllowedAreas(Qt.DockWidgetAreas.DockWidgetArea_Mask)

  def test_set_title_bar_widget(self) -> None:
    """What 'setTitleBarWidget' answers."""
    one, other = self.one, self.other
    #  void QDockWidget::setTitleBarWidget(QWidget *widget)
    widget = QWidget()
    one.setTitleBarWidget(widget)
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    self.assertAnswer(one.hasMouseTracking(), True)
    self.assertAnswer(one.windowFlags(), Qt.WindowFlags(2059))
    self.assertAnswer(one.windowType(), Qt.WindowType.Tool)
    self.assertEqual(len(one.children()), 6)
    widget2 = QWidget()
    other.setTitleBarWidget(widget2)
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    self.assertAnswer(other.hasMouseTracking(), True)
    self.assertAnswer(other.windowFlags(), Qt.WindowFlags(2059))
    self.assertAnswer(other.windowType(), Qt.WindowType.Tool)
    self.assertEqual(len(other.children()), 6)

  def test_made(self) -> None:
    """What a new QDockWidget answers."""
    #  QDockWidget::QDockWidget(const QString &title, QWidget *parent,
    #      Qt::WindowFlags flags)
    parent = QWidget()
    made = QDockWidget('Hello World', parent, Qt.WindowFlags.Window)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowTitle(), 'Hello World')
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    parent2 = QWidget()
    made = QDockWidget(
        'abcdefgh', parent2, Qt.WindowFlags.WindowFullscreenButtonHint)
    self.assertAnswer(made.isFloating(), False)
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
    self.assertAnswer(made.windowTitle(), 'abcdefgh')
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    made = QDockWidget('Hello World')
    self.assertAnswer(made.windowTitle(), 'Hello World')
    parent3 = QWidget()
    made = QDockWidget('Hello World', parent3)
    self.assertAnswer(made.isFloating(), False)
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
    self.assertAnswer(made.windowTitle(), 'Hello World')
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    #  QDockWidget::QDockWidget(QWidget *parent, Qt::WindowFlags flags)
    parent4 = QWidget()
    made = QDockWidget(parent4, Qt.WindowFlags.Window)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    parent5 = QWidget()
    made = QDockWidget(parent5, Qt.WindowFlags.WindowFullscreenButtonHint)
    self.assertAnswer(made.isFloating(), False)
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
    made = QDockWidget()
    parent6 = QWidget()
    made = QDockWidget(parent6)
    self.assertAnswer(made.isFloating(), False)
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

  def test_features_changed(self) -> None:
    """What 'featuresChanged' answers."""
    one, other = self.one, self.other
    #  void QDockWidget::featuresChanged(QDockWidget::DockWidgetFeatures
    #      features)
    self.assertEmits(
        one.featuresChanged,
        (QDockWidget.DockWidgetFeatures.DockWidgetClosable,),
        (QDockWidget.DockWidgetFeatures.DockWidgetClosable,))
    self.assertEmits(
        other.featuresChanged,
        (QDockWidget.DockWidgetFeatures.Reserved,),
        (QDockWidget.DockWidgetFeatures.Reserved,))

  def test_top_level_changed(self) -> None:
    """What 'topLevelChanged' answers."""
    one, other = self.one, self.other
    #  void QDockWidget::topLevelChanged(bool topLevel)
    self.assertEmits(one.topLevelChanged, (True,), (True,))
    self.assertEmits(other.topLevelChanged, (False,), (False,))

  def test_allowed_areas_changed(self) -> None:
    """What 'allowedAreasChanged' answers."""
    one, other = self.one, self.other
    #  void QDockWidget::allowedAreasChanged(Qt::DockWidgetAreas
    #      allowedAreas)
    self.assertEmits(
        one.allowedAreasChanged,
        (Qt.DockWidgetAreas.LeftDockWidgetArea,),
        (Qt.DockWidgetAreas.LeftDockWidgetArea,))
    self.assertEmits(
        other.allowedAreasChanged,
        (Qt.DockWidgetAreas.DockWidgetArea_Mask,),
        (Qt.DockWidgetAreas.DockWidgetArea_Mask,))

  def test_visibility_changed(self) -> None:
    """What 'visibilityChanged' answers."""
    one, other = self.one, self.other
    #  void QDockWidget::visibilityChanged(bool visible)
    self.assertEmits(one.visibilityChanged, (True,), (True,))
    self.assertEmits(other.visibilityChanged, (False,), (False,))

  def test_dock_location_changed(self) -> None:
    """What 'dockLocationChanged' answers."""
    one, other = self.one, self.other
    #  void QDockWidget::dockLocationChanged(Qt::DockWidgetArea area)
    self.assertEmits(
        one.dockLocationChanged,
        (Qt.DockWidgetArea.LeftDockWidgetArea,),
        (Qt.DockWidgetArea.LeftDockWidgetArea,))
    self.assertEmits(
        other.dockLocationChanged,
        (Qt.DockWidgetArea.DockWidgetArea_Mask,),
        (Qt.DockWidgetArea.DockWidgetArea_Mask,))

  def test_change_event(self) -> None:
    """What 'changeEvent' answers."""
    one, other = self.one, self.other
    #  void QDockWidget::changeEvent(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    one.changeEvent(event)
    event = QEvent(QEvent.Type.Leave)
    other.changeEvent(event)

  def test_close_event(self) -> None:
    """What 'closeEvent' answers."""
    one, other = self.one, self.other
    #  void QDockWidget::closeEvent(QCloseEvent *event)
    event = QCloseEvent()
    one.closeEvent(event)
    event = QCloseEvent()
    other.closeEvent(event)

  def test_paint_event(self) -> None:
    """What 'paintEvent' answers."""
    one, other = self.one, self.other
    #  void QDockWidget::paintEvent(QPaintEvent *event)
    event = QPaintEvent(QRect(1, 2, 30, 20))
    one.paintEvent(event)
    event = QPaintEvent(QRect(0, 0, 5, 4))
    other.paintEvent(event)

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QDockWidget::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), True)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), True)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), True)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), True)

  def test_init_style_option(self) -> None:
    """What 'initStyleOption' answers."""
    one, other = self.one, self.other
    #  void QDockWidget::initStyleOption(QStyleOptionDockWidget *option)
    #      const
    option = QStyleOptionDockWidget()
    one.initStyleOption(option)
    option = QStyleOptionDockWidget()
    other.initStyleOption(option)

class TestQDockWidgetOfQt(TestQDockWidget):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
