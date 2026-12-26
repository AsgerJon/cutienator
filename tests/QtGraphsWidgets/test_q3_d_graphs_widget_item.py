"""
TestQ3DGraphsWidgetItem asks each function of Q3DGraphsWidgetItem what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QLocale, QObject, QPoint, QPointF, Qt
from cutienator.QtGraphs import QGraphsTheme, QtGraphs3D
from cutienator.QtGraphsWidgets import Q3DBarsWidgetItem, Q3DGraphsWidgetItem
from cutienator.QtGui import QVector2D, QVector3D, QWheelEvent
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQ3DGraphsWidgetItem(CharonTest):
  """The functions of Q3DGraphsWidgetItem."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = Q3DBarsWidgetItem()
    self.other = Q3DBarsWidgetItem()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Q3DGraphsWidgetItem::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        Q3DGraphsWidgetItem.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        Q3DGraphsWidgetItem.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(Q3DGraphsWidgetItem.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        Q3DGraphsWidgetItem.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Q3DGraphsWidgetItem::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_widget(self) -> None:
    """What 'widget' answers."""
    one, other = self.one, self.other
    #  QQuickWidget *Q3DGraphsWidgetItem::widget() const
    self.assertIsNone(one.widget())
    self.assertIsNone(other.widget())

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool Q3DGraphsWidgetItem::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)

  def test_event_filter(self) -> None:
    """What 'eventFilter' answers."""
    one, other = self.one, self.other
    #  bool Q3DGraphsWidgetItem::eventFilter(QObject *obj, QEvent *event)
    obj = QObject()
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.eventFilter(obj, event), False)
    obj2 = QObject()
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.eventFilter(obj2, event), False)
    obj3 = QObject()
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.eventFilter(obj3, event), False)
    obj4 = QObject()
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.eventFilter(obj4, event), False)

  def test_active_theme_changed(self) -> None:
    """What 'activeThemeChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::activeThemeChanged(QGraphsTheme
    #      *activeTheme)
    activeTheme = QGraphsTheme()
    self.assertEmits(one.activeThemeChanged, (activeTheme,), (activeTheme,))
    activeTheme2 = QGraphsTheme()
    self.assertEmits(
        other.activeThemeChanged, (activeTheme2,), (activeTheme2,))

  def test_shadow_quality_changed(self) -> None:
    """What 'shadowQualityChanged' answers."""
    one, other = self.one, self.other
    #  void
    #      Q3DGraphsWidgetItem::shadowQualityChanged(QtGraphs3D::ShadowQualit
    #      y quality)
    self.assertEmits(
        one.shadowQualityChanged,
        (QtGraphs3D.ShadowQuality.Low,),
        (QtGraphs3D.ShadowQuality.Low,))
    self.assertEmits(
        other.shadowQualityChanged,
        (QtGraphs3D.ShadowQuality.SoftHigh,),
        (QtGraphs3D.ShadowQuality.SoftHigh,))

  def test_transparency_technique_changed(self) -> None:
    """What 'transparencyTechniqueChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::transparencyTechniqueChanged(QtGraphs3D::Tra
    #      nsparencyTechnique technique)
    self.assertEmits(
        one.transparencyTechniqueChanged,
        (QtGraphs3D.TransparencyTechnique.Approximate,),
        (QtGraphs3D.TransparencyTechnique.Approximate,))
    self.assertEmits(
        other.transparencyTechniqueChanged,
        (QtGraphs3D.TransparencyTechnique.Accurate,),
        (QtGraphs3D.TransparencyTechnique.Accurate,))

  def test_selection_mode_changed(self) -> None:
    """What 'selectionModeChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::selectionModeChanged(const
    #      QtGraphs3D::SelectionFlags selectionMode)
    self.assertEmits(
        one.selectionModeChanged,
        (QtGraphs3D.SelectionFlags.Item,),
        (QtGraphs3D.SelectionFlags.Item,))
    self.assertEmits(
        other.selectionModeChanged,
        (QtGraphs3D.SelectionFlags.MultiSeries,),
        (QtGraphs3D.SelectionFlags.MultiSeries,))

  def test_selected_element_changed(self) -> None:
    """What 'selectedElementChanged' answers."""
    one, other = self.one, self.other
    #  void
    #      Q3DGraphsWidgetItem::selectedElementChanged(QtGraphs3D::ElementTyp
    #      e type)
    self.assertEmits(
        one.selectedElementChanged,
        (QtGraphs3D.ElementType.Series,),
        (QtGraphs3D.ElementType.Series,))
    self.assertEmits(
        other.selectedElementChanged,
        (QtGraphs3D.ElementType.CustomItem,),
        (QtGraphs3D.ElementType.CustomItem,))

  def test_measure_fps_changed(self) -> None:
    """What 'measureFpsChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::measureFpsChanged(bool enabled)
    self.assertEmits(one.measureFpsChanged, (True,), (True,))
    self.assertEmits(other.measureFpsChanged, (False,), (False,))

  def test_current_fps_changed(self) -> None:
    """What 'currentFpsChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::currentFpsChanged(int fps)
    self.assertEmits(one.currentFpsChanged, (2,), (2,))
    self.assertEmits(other.currentFpsChanged, (3,), (3,))

  def test_ortho_projection_changed(self) -> None:
    """What 'orthoProjectionChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::orthoProjectionChanged(bool enabled)
    self.assertEmits(one.orthoProjectionChanged, (True,), (True,))
    self.assertEmits(other.orthoProjectionChanged, (False,), (False,))

  def test_aspect_ratio_changed(self) -> None:
    """What 'aspectRatioChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::aspectRatioChanged(qreal ratio)
    self.assertEmits(one.aspectRatioChanged, (1.5,), (1.5,))
    self.assertEmits(other.aspectRatioChanged, (0.25,), (0.25,))

  def test_optimization_hint_changed(self) -> None:
    """What 'optimizationHintChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::optimizationHintChanged(QtGraphs3D::Optimiza
    #      tionHint hint)
    self.assertEmits(
        one.optimizationHintChanged,
        (QtGraphs3D.OptimizationHint.Legacy,),
        (QtGraphs3D.OptimizationHint.Legacy,))
    self.assertEmits(
        other.optimizationHintChanged,
        (QtGraphs3D.OptimizationHint.Legacy,),
        (QtGraphs3D.OptimizationHint.Legacy,))

  def test_polar_changed(self) -> None:
    """What 'polarChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::polarChanged(bool enabled)
    self.assertEmits(one.polarChanged, (True,), (True,))
    self.assertEmits(other.polarChanged, (False,), (False,))

  def test_label_margin_changed(self) -> None:
    """What 'labelMarginChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::labelMarginChanged(float margin)
    self.assertEmits(one.labelMarginChanged, (1.5,), (1.5,))
    self.assertEmits(other.labelMarginChanged, (0.25,), (0.25,))

  def test_radial_label_offset_changed(self) -> None:
    """What 'radialLabelOffsetChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::radialLabelOffsetChanged(float offset)
    self.assertEmits(one.radialLabelOffsetChanged, (1.5,), (1.5,))
    self.assertEmits(other.radialLabelOffsetChanged, (0.25,), (0.25,))

  def test_horizontal_aspect_ratio_changed(self) -> None:
    """What 'horizontalAspectRatioChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::horizontalAspectRatioChanged(qreal ratio)
    self.assertEmits(one.horizontalAspectRatioChanged, (1.5,), (1.5,))
    self.assertEmits(other.horizontalAspectRatioChanged, (0.25,), (0.25,))

  def test_locale_changed(self) -> None:
    """What 'localeChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::localeChanged(const QLocale &locale)
    self.assertEmits(
        one.localeChanged,
        (QLocale(QLocale.Language.German, QLocale.Country.Germany),),
        (QLocale('de_DE'),))
    self.assertEmits(
        other.localeChanged,
        (QLocale(QLocale.Language.English, QLocale.Country.UnitedStates),),
        (QLocale('en_US'),))

  def test_queried_graph_position_changed(self) -> None:
    """What 'queriedGraphPositionChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::queriedGraphPositionChanged(QVector3D data)
    self.assertEmits(
        one.queriedGraphPositionChanged,
        (QVector3D(1.5, -2.0, 0.5),),
        (QVector3D(1.5, -2.0, 0.5),))
    self.assertEmits(
        other.queriedGraphPositionChanged,
        (QVector3D(0.25, 3.0, 1.0),),
        (QVector3D(0.25, 3.0, 1.0),))

  def test_margin_changed(self) -> None:
    """What 'marginChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::marginChanged(qreal margin)
    self.assertEmits(one.marginChanged, (1.5,), (1.5,))
    self.assertEmits(other.marginChanged, (0.25,), (0.25,))

  def test_cutoff_margin_changed(self) -> None:
    """What 'cutoffMarginChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::cutoffMarginChanged(qreal newMargin)
    self.assertEmits(one.cutoffMarginChanged, (1.5,), (1.5,))
    self.assertEmits(other.cutoffMarginChanged, (0.25,), (0.25,))

  def test_camera_preset_changed(self) -> None:
    """What 'cameraPresetChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::cameraPresetChanged(QtGraphs3D::CameraPreset
    #      preset)
    self.assertEmits(
        one.cameraPresetChanged,
        (QtGraphs3D.CameraPreset.FrontLow,),
        (QtGraphs3D.CameraPreset.FrontLow,))
    self.assertEmits(
        other.cameraPresetChanged,
        (QtGraphs3D.CameraPreset.DirectlyBelow,),
        (QtGraphs3D.CameraPreset.DirectlyBelow,))

  def test_camera_xrotation_changed(self) -> None:
    """What 'cameraXRotationChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::cameraXRotationChanged(float rotation)
    self.assertEmits(one.cameraXRotationChanged, (1.5,), (1.5,))
    self.assertEmits(other.cameraXRotationChanged, (0.25,), (0.25,))

  def test_camera_yrotation_changed(self) -> None:
    """What 'cameraYRotationChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::cameraYRotationChanged(float rotation)
    self.assertEmits(one.cameraYRotationChanged, (1.5,), (1.5,))
    self.assertEmits(other.cameraYRotationChanged, (0.25,), (0.25,))

  def test_camera_zoom_level_changed(self) -> None:
    """What 'cameraZoomLevelChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::cameraZoomLevelChanged(float zoomLevel)
    self.assertEmits(one.cameraZoomLevelChanged, (1.5,), (1.5,))
    self.assertEmits(other.cameraZoomLevelChanged, (0.25,), (0.25,))

  def test_camera_target_position_changed(self) -> None:
    """What 'cameraTargetPositionChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::cameraTargetPositionChanged(QVector3D
    #      target)
    self.assertEmits(
        one.cameraTargetPositionChanged,
        (QVector3D(1.5, -2.0, 0.5),),
        (QVector3D(1.5, -2.0, 0.5),))
    self.assertEmits(
        other.cameraTargetPositionChanged,
        (QVector3D(0.25, 3.0, 1.0),),
        (QVector3D(0.25, 3.0, 1.0),))

  def test_min_camera_zoom_level_changed(self) -> None:
    """What 'minCameraZoomLevelChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::minCameraZoomLevelChanged(float zoomLevel)
    self.assertEmits(one.minCameraZoomLevelChanged, (1.5,), (1.5,))
    self.assertEmits(other.minCameraZoomLevelChanged, (0.25,), (0.25,))

  def test_max_camera_zoom_level_changed(self) -> None:
    """What 'maxCameraZoomLevelChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::maxCameraZoomLevelChanged(float zoomLevel)
    self.assertEmits(one.maxCameraZoomLevelChanged, (1.5,), (1.5,))
    self.assertEmits(other.maxCameraZoomLevelChanged, (0.25,), (0.25,))

  def test_min_camera_xrotation_changed(self) -> None:
    """What 'minCameraXRotationChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::minCameraXRotationChanged(float rotation)
    self.assertEmits(one.minCameraXRotationChanged, (1.5,), (1.5,))
    self.assertEmits(other.minCameraXRotationChanged, (0.25,), (0.25,))

  def test_min_camera_yrotation_changed(self) -> None:
    """What 'minCameraYRotationChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::minCameraYRotationChanged(float rotation)
    self.assertEmits(one.minCameraYRotationChanged, (1.5,), (1.5,))
    self.assertEmits(other.minCameraYRotationChanged, (0.25,), (0.25,))

  def test_max_camera_xrotation_changed(self) -> None:
    """What 'maxCameraXRotationChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::maxCameraXRotationChanged(float rotation)
    self.assertEmits(one.maxCameraXRotationChanged, (1.5,), (1.5,))
    self.assertEmits(other.maxCameraXRotationChanged, (0.25,), (0.25,))

  def test_max_camera_yrotation_changed(self) -> None:
    """What 'maxCameraYRotationChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::maxCameraYRotationChanged(float rotation)
    self.assertEmits(one.maxCameraYRotationChanged, (1.5,), (1.5,))
    self.assertEmits(other.maxCameraYRotationChanged, (0.25,), (0.25,))

  def test_wrap_camera_xrotation_changed(self) -> None:
    """What 'wrapCameraXRotationChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::wrapCameraXRotationChanged(bool wrap)
    self.assertEmits(one.wrapCameraXRotationChanged, (True,), (True,))
    self.assertEmits(other.wrapCameraXRotationChanged, (False,), (False,))

  def test_wrap_camera_yrotation_changed(self) -> None:
    """What 'wrapCameraYRotationChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::wrapCameraYRotationChanged(bool wrap)
    self.assertEmits(one.wrapCameraYRotationChanged, (True,), (True,))
    self.assertEmits(other.wrapCameraYRotationChanged, (False,), (False,))

  def test_msaa_samples_changed(self) -> None:
    """What 'msaaSamplesChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::msaaSamplesChanged(int samples)
    self.assertEmits(one.msaaSamplesChanged, (2,), (2,))
    self.assertEmits(other.msaaSamplesChanged, (3,), (3,))

  def test_long_pressed(self) -> None:
    """What 'longPressed' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::longPressed()
    self.assertEmits(one.longPressed, (), ())
    self.assertEmits(other.longPressed, (), ())

  def test_dragged(self) -> None:
    """What 'dragged' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::dragged(QVector2D delta)
    self.assertEmits(
        one.dragged, (QVector2D(1.5, -2.0),), (QVector2D(1.5, -2.0),))
    self.assertEmits(
        other.dragged, (QVector2D(0.25, 3.0),), (QVector2D(0.25, 3.0),))

  def test_wheel(self) -> None:
    """What 'wheel' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::wheel(QWheelEvent *event)
    event = QWheelEvent(
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        QPoint(0, 0),
        QPoint(0, 120),
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.NoModifier,
        Qt.ScrollPhase.NoScrollPhase,
        False)
    self.assertEmits(one.wheel, (event,), (event,))
    event = QWheelEvent(
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        QPoint(0, 0),
        QPoint(0, -240),
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.NoModifier,
        Qt.ScrollPhase.NoScrollPhase,
        False)
    self.assertEmits(other.wheel, (event,), (event,))

  def test_pinch(self) -> None:
    """What 'pinch' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::pinch(qreal delta)
    self.assertEmits(one.pinch, (1.5,), (1.5,))
    self.assertEmits(other.pinch, (0.25,), (0.25,))

  def test_mouse_move(self) -> None:
    """What 'mouseMove' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::mouseMove(QPoint mousePos)
    self.assertEmits(one.mouseMove, (QPoint(3, -4),), (QPoint(3, -4),))
    self.assertEmits(other.mouseMove, (QPoint(-7, 5),), (QPoint(-7, 5),))

  def test_zoom_enabled_changed(self) -> None:
    """What 'zoomEnabledChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::zoomEnabledChanged(bool enable)
    self.assertEmits(one.zoomEnabledChanged, (True,), (True,))
    self.assertEmits(other.zoomEnabledChanged, (False,), (False,))

  def test_zoom_at_target_enabled_changed(self) -> None:
    """What 'zoomAtTargetEnabledChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::zoomAtTargetEnabledChanged(bool enable)
    self.assertEmits(one.zoomAtTargetEnabledChanged, (True,), (True,))
    self.assertEmits(other.zoomAtTargetEnabledChanged, (False,), (False,))

  def test_rotation_enabled_changed(self) -> None:
    """What 'rotationEnabledChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::rotationEnabledChanged(bool enable)
    self.assertEmits(one.rotationEnabledChanged, (True,), (True,))
    self.assertEmits(other.rotationEnabledChanged, (False,), (False,))

  def test_pan_enabled_changed(self) -> None:
    """What 'panEnabledChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::panEnabledChanged(bool enable)
    self.assertEmits(one.panEnabledChanged, (True,), (True,))
    self.assertEmits(other.panEnabledChanged, (False,), (False,))

  def test_drag_mode_changed(self) -> None:
    """What 'dragModeChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::dragModeChanged(QtGraphs3D::DragMode
    #      dragMode)
    self.assertEmits(
        one.dragModeChanged,
        (QtGraphs3D.DragMode.Pan,),
        (QtGraphs3D.DragMode.Pan,))
    self.assertEmits(
        other.dragModeChanged,
        (QtGraphs3D.DragMode.Pan,),
        (QtGraphs3D.DragMode.Pan,))

  def test_selection_enabled_changed(self) -> None:
    """What 'selectionEnabledChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::selectionEnabledChanged(bool enable)
    self.assertEmits(one.selectionEnabledChanged, (True,), (True,))
    self.assertEmits(other.selectionEnabledChanged, (False,), (False,))

  def test_ambient_light_strength_changed(self) -> None:
    """What 'ambientLightStrengthChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::ambientLightStrengthChanged()
    self.assertEmits(one.ambientLightStrengthChanged, (), ())
    self.assertEmits(other.ambientLightStrengthChanged, (), ())

  def test_light_strength_changed(self) -> None:
    """What 'lightStrengthChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::lightStrengthChanged()
    self.assertEmits(one.lightStrengthChanged, (), ())
    self.assertEmits(other.lightStrengthChanged, (), ())

  def test_shadow_strength_changed(self) -> None:
    """What 'shadowStrengthChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::shadowStrengthChanged()
    self.assertEmits(one.shadowStrengthChanged, (), ())
    self.assertEmits(other.shadowStrengthChanged, (), ())

  def test_light_color_changed(self) -> None:
    """What 'lightColorChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::lightColorChanged()
    self.assertEmits(one.lightColorChanged, (), ())
    self.assertEmits(other.lightColorChanged, (), ())

  def test_grid_line_type_changed(self) -> None:
    """What 'gridLineTypeChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DGraphsWidgetItem::gridLineTypeChanged()
    self.assertEmits(one.gridLineTypeChanged, (), ())
    self.assertEmits(other.gridLineTypeChanged, (), ())

class TestQ3DGraphsWidgetItemOfQt(TestQ3DGraphsWidgetItem):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
