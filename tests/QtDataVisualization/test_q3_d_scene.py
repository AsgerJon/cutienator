"""
TestQ3DScene asks each function of Q3DScene what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QPoint, QRect
from cutienator.QtDataVisualization import Q3DCamera, Q3DLight, Q3DScene
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQ3DScene(CharonTest):
  """The functions of Q3DScene."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = Q3DScene()
    self.other = Q3DScene()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Q3DScene::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        Q3DScene.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(Q3DScene.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(Q3DScene.tr('Hello World'), 'Hello World')
    self.assertAnswer(Q3DScene.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_invalid_selection_point(self) -> None:
    """What 'invalidSelectionPoint' answers."""
    #  QPoint Q3DScene::invalidSelectionPoint()
    self.assertAnswer(Q3DScene.invalidSelectionPoint(), QPoint(-1, -1))

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Q3DScene::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_viewport(self) -> None:
    """What 'viewport' answers."""
    one, other = self.one, self.other
    #  QRect Q3DScene::viewport() const
    self.assertAnswer(one.viewport(), QRect(0, 0, 0, 0))
    self.assertAnswer(other.viewport(), QRect(0, 0, 0, 0))

  def test_primary_sub_viewport(self) -> None:
    """What 'primarySubViewport' answers."""
    one, other = self.one, self.other
    #  QRect Q3DScene::primarySubViewport() const
    self.assertAnswer(one.primarySubViewport(), QRect(0, 0, 0, 0))
    self.assertAnswer(other.primarySubViewport(), QRect(0, 0, 0, 0))

  def test_secondary_sub_viewport(self) -> None:
    """What 'secondarySubViewport' answers."""
    one, other = self.one, self.other
    #  QRect Q3DScene::secondarySubViewport() const
    self.assertAnswer(one.secondarySubViewport(), QRect(0, 0, 0, 0))
    self.assertAnswer(other.secondarySubViewport(), QRect(0, 0, 0, 0))

  def test_selection_query_position(self) -> None:
    """What 'selectionQueryPosition' answers."""
    one, other = self.one, self.other
    #  QPoint Q3DScene::selectionQueryPosition() const
    self.assertAnswer(one.selectionQueryPosition(), QPoint(-1, -1))
    self.assertAnswer(other.selectionQueryPosition(), QPoint(-1, -1))

  def test_graph_position_query(self) -> None:
    """What 'graphPositionQuery' answers."""
    one, other = self.one, self.other
    #  QPoint Q3DScene::graphPositionQuery() const
    self.assertAnswer(one.graphPositionQuery(), QPoint(-1, -1))
    self.assertAnswer(other.graphPositionQuery(), QPoint(-1, -1))

  def test_is_slicing_active(self) -> None:
    """What 'isSlicingActive' answers."""
    one, other = self.one, self.other
    #  bool Q3DScene::isSlicingActive() const
    self.assertAnswer(one.isSlicingActive(), False)
    self.assertAnswer(other.isSlicingActive(), False)

  def test_is_secondary_subview_on_top(self) -> None:
    """What 'isSecondarySubviewOnTop' answers."""
    one, other = self.one, self.other
    #  bool Q3DScene::isSecondarySubviewOnTop() const
    self.assertAnswer(one.isSecondarySubviewOnTop(), True)
    self.assertAnswer(other.isSecondarySubviewOnTop(), True)

  def test_active_camera(self) -> None:
    """What 'activeCamera' answers."""
    one, other = self.one, self.other
    #  Q3DCamera *Q3DScene::activeCamera() const
    self.assertIs(type(one.activeCamera()), Q3DCamera)
    self.assertIs(type(other.activeCamera()), Q3DCamera)

  def test_active_light(self) -> None:
    """What 'activeLight' answers."""
    one, other = self.one, self.other
    #  Q3DLight *Q3DScene::activeLight() const
    self.assertIs(type(one.activeLight()), Q3DLight)
    self.assertIs(type(other.activeLight()), Q3DLight)

  def test_device_pixel_ratio(self) -> None:
    """What 'devicePixelRatio' answers."""
    one, other = self.one, self.other
    #  float Q3DScene::devicePixelRatio() const
    self.assertAnswer(one.devicePixelRatio(), 1.0)
    self.assertAnswer(other.devicePixelRatio(), 1.0)

  def test_set_primary_sub_viewport(self) -> None:
    """What 'setPrimarySubViewport' answers."""
    one, other = self.one, self.other
    #  void Q3DScene::setPrimarySubViewport(const QRect &primarySubViewport)
    one.setPrimarySubViewport(QRect(2, 3, 40, 30))
    self.assertAnswer(one.viewport(), QRect(0, 0, 42, 33))
    self.assertAnswer(one.primarySubViewport(), QRect(2, 3, 40, 30))
    other.setPrimarySubViewport(QRect(-5, 10, 25, 15))
    self.assertAnswer(other.viewport(), QRect(0, 0, 20, 25))
    self.assertAnswer(other.primarySubViewport(), QRect(-5, 10, 25, 15))

  def test_set_secondary_sub_viewport(self) -> None:
    """What 'setSecondarySubViewport' answers."""
    one, other = self.one, self.other
    #  void Q3DScene::setSecondarySubViewport(const QRect
    #      &secondarySubViewport)
    one.setSecondarySubViewport(QRect(2, 3, 40, 30))
    self.assertAnswer(one.viewport(), QRect(0, 0, 42, 33))
    self.assertAnswer(one.primarySubViewport(), QRect(0, 0, 42, 33))
    self.assertAnswer(one.secondarySubViewport(), QRect(2, 3, 40, 30))
    other.setSecondarySubViewport(QRect(-5, 10, 25, 15))
    self.assertAnswer(other.viewport(), QRect(0, 0, 20, 25))
    self.assertAnswer(other.primarySubViewport(), QRect(0, 0, 20, 25))
    self.assertAnswer(other.secondarySubViewport(), QRect(-5, 10, 25, 15))

  def test_set_selection_query_position(self) -> None:
    """What 'setSelectionQueryPosition' answers."""
    one, other = self.one, self.other
    #  void Q3DScene::setSelectionQueryPosition(const QPoint &point)
    one.setSelectionQueryPosition(QPoint(3, -4))
    self.assertAnswer(one.selectionQueryPosition(), QPoint(3, -4))
    other.setSelectionQueryPosition(QPoint(-7, 5))
    self.assertAnswer(other.selectionQueryPosition(), QPoint(-7, 5))

  def test_set_graph_position_query(self) -> None:
    """What 'setGraphPositionQuery' answers."""
    one, other = self.one, self.other
    #  void Q3DScene::setGraphPositionQuery(const QPoint &point)
    one.setGraphPositionQuery(QPoint(3, -4))
    self.assertAnswer(one.graphPositionQuery(), QPoint(3, -4))
    other.setGraphPositionQuery(QPoint(-7, 5))
    self.assertAnswer(other.graphPositionQuery(), QPoint(-7, 5))

  def test_set_slicing_active(self) -> None:
    """What 'setSlicingActive' answers."""
    one, other = self.one, self.other
    #  void Q3DScene::setSlicingActive(bool isSlicing)
    one.setSlicingActive(True)
    self.assertAnswer(one.isSlicingActive(), True)
    self.assertAnswer(one.isSecondarySubviewOnTop(), False)
    other.setSlicingActive(False)

  def test_set_secondary_subview_on_top(self) -> None:
    """What 'setSecondarySubviewOnTop' answers."""
    one, other = self.one, self.other
    #  void Q3DScene::setSecondarySubviewOnTop(bool isSecondaryOnTop)
    one.setSecondarySubviewOnTop(True)
    other.setSecondarySubviewOnTop(False)
    self.assertAnswer(other.isSecondarySubviewOnTop(), False)

  def test_set_active_camera(self) -> None:
    """What 'setActiveCamera' answers."""
    one, other = self.one, self.other
    #  void Q3DScene::setActiveCamera(Q3DCamera *camera)
    camera = Q3DCamera()
    one.setActiveCamera(camera)
    self.assertEqual(len(one.children()), 3)
    camera2 = Q3DCamera()
    other.setActiveCamera(camera2)
    self.assertEqual(len(other.children()), 3)

  def test_set_active_light(self) -> None:
    """What 'setActiveLight' answers."""
    one, other = self.one, self.other
    #  void Q3DScene::setActiveLight(Q3DLight *light)
    light = Q3DLight()
    one.setActiveLight(light)
    self.assertEqual(len(one.children()), 3)
    light2 = Q3DLight()
    other.setActiveLight(light2)
    self.assertEqual(len(other.children()), 3)

  def test_set_device_pixel_ratio(self) -> None:
    """What 'setDevicePixelRatio' answers."""
    one, other = self.one, self.other
    #  void Q3DScene::setDevicePixelRatio(float pixelRatio)
    one.setDevicePixelRatio(1.5)
    self.assertAnswer(one.devicePixelRatio(), 1.5)
    other.setDevicePixelRatio(0.25)
    self.assertAnswer(other.devicePixelRatio(), 0.25)

  def test_made(self) -> None:
    """What a new Q3DScene answers."""
    #  Q3DScene::Q3DScene(QObject *parent)
    parent = QObject()
    made = Q3DScene(parent)
    parent2 = QObject()
    made = Q3DScene(parent2)
    made = Q3DScene()

  def test_is_point_in_primary_sub_view(self) -> None:
    """What 'isPointInPrimarySubView' answers."""
    one, other = self.one, self.other
    #  bool Q3DScene::isPointInPrimarySubView(const QPoint &point)
    self.assertAnswer(one.isPointInPrimarySubView(QPoint(3, -4)), False)
    self.assertAnswer(other.isPointInPrimarySubView(QPoint(-7, 5)), False)
    self.assertAnswer(one.isPointInPrimarySubView(QPoint(12, 9)), False)
    self.assertAnswer(other.isPointInPrimarySubView(QPoint(3, -4)), False)

  def test_is_point_in_secondary_sub_view(self) -> None:
    """What 'isPointInSecondarySubView' answers."""
    one, other = self.one, self.other
    #  bool Q3DScene::isPointInSecondarySubView(const QPoint &point)
    self.assertAnswer(one.isPointInSecondarySubView(QPoint(3, -4)), False)
    self.assertAnswer(other.isPointInSecondarySubView(QPoint(-7, 5)), False)
    self.assertAnswer(one.isPointInSecondarySubView(QPoint(12, 9)), False)
    self.assertAnswer(other.isPointInSecondarySubView(QPoint(3, -4)), False)

  def test_viewport_changed(self) -> None:
    """What 'viewportChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DScene::viewportChanged(const QRect &viewport)
    self.assertEmits(
        one.viewportChanged, (QRect(2, 3, 40, 30),), (QRect(2, 3, 40, 30),))
    self.assertEmits(
        other.viewportChanged,
        (QRect(-5, 10, 25, 15),),
        (QRect(-5, 10, 25, 15),))

  def test_primary_sub_viewport_changed(self) -> None:
    """What 'primarySubViewportChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DScene::primarySubViewportChanged(const QRect &subViewport)
    self.assertEmits(
        one.primarySubViewportChanged,
        (QRect(2, 3, 40, 30),),
        (QRect(2, 3, 40, 30),))
    self.assertEmits(
        other.primarySubViewportChanged,
        (QRect(-5, 10, 25, 15),),
        (QRect(-5, 10, 25, 15),))

  def test_secondary_sub_viewport_changed(self) -> None:
    """What 'secondarySubViewportChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DScene::secondarySubViewportChanged(const QRect &subViewport)
    self.assertEmits(
        one.secondarySubViewportChanged,
        (QRect(2, 3, 40, 30),),
        (QRect(2, 3, 40, 30),))
    self.assertEmits(
        other.secondarySubViewportChanged,
        (QRect(-5, 10, 25, 15),),
        (QRect(-5, 10, 25, 15),))

  def test_secondary_subview_on_top_changed(self) -> None:
    """What 'secondarySubviewOnTopChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DScene::secondarySubviewOnTopChanged(bool isSecondaryOnTop)
    self.assertEmits(one.secondarySubviewOnTopChanged, (True,), (True,))
    self.assertEmits(other.secondarySubviewOnTopChanged, (False,), (False,))

  def test_slicing_active_changed(self) -> None:
    """What 'slicingActiveChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DScene::slicingActiveChanged(bool isSlicingActive)
    self.assertEmits(one.slicingActiveChanged, (True,), (True,))
    self.assertEmits(other.slicingActiveChanged, (False,), (False,))

  def test_active_camera_changed(self) -> None:
    """What 'activeCameraChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DScene::activeCameraChanged(Q3DCamera *camera)
    camera = Q3DCamera()
    self.assertEmits(one.activeCameraChanged, (camera,), (camera,))
    camera2 = Q3DCamera()
    self.assertEmits(other.activeCameraChanged, (camera2,), (camera2,))

  def test_active_light_changed(self) -> None:
    """What 'activeLightChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DScene::activeLightChanged(Q3DLight *light)
    light = Q3DLight()
    self.assertEmits(one.activeLightChanged, (light,), (light,))
    light2 = Q3DLight()
    self.assertEmits(other.activeLightChanged, (light2,), (light2,))

  def test_device_pixel_ratio_changed(self) -> None:
    """What 'devicePixelRatioChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DScene::devicePixelRatioChanged(float pixelRatio)
    self.assertEmits(one.devicePixelRatioChanged, (1.5,), (1.5,))
    self.assertEmits(other.devicePixelRatioChanged, (0.25,), (0.25,))

  def test_selection_query_position_changed(self) -> None:
    """What 'selectionQueryPositionChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DScene::selectionQueryPositionChanged(const QPoint &position)
    self.assertEmits(
        one.selectionQueryPositionChanged,
        (QPoint(3, -4),),
        (QPoint(3, -4),))
    self.assertEmits(
        other.selectionQueryPositionChanged,
        (QPoint(-7, 5),),
        (QPoint(-7, 5),))

  def test_graph_position_query_changed(self) -> None:
    """What 'graphPositionQueryChanged' answers."""
    one, other = self.one, self.other
    #  void Q3DScene::graphPositionQueryChanged(const QPoint &position)
    self.assertEmits(
        one.graphPositionQueryChanged, (QPoint(3, -4),), (QPoint(3, -4),))
    self.assertEmits(
        other.graphPositionQueryChanged, (QPoint(-7, 5),), (QPoint(-7, 5),))
