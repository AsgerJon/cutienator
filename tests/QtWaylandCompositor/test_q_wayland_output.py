"""
TestQWaylandOutput asks each function of QWaylandOutput what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QPoint, QRect, QSize
from cutienator.QtGui import QGuiApplication, QWindow
from cutienator.QtWaylandCompositor import QWaylandCompositor, QWaylandOutput
from cutienator.QtWaylandCompositor import QWaylandOutputMode
from cutienator.QtWaylandCompositor import QWaylandSurface

from tests.charon_test import CharonTest


class TestQWaylandOutput(CharonTest):
  """The functions of QWaylandOutput."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWaylandOutput()
    self.other = QWaylandOutput()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWaylandOutput::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QWaylandOutput.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QWaylandOutput.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QWaylandOutput.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWaylandOutput.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QWaylandOutput::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_compositor(self) -> None:
    """What 'compositor' answers."""
    one, other = self.one, self.other
    #  QWaylandCompositor *QWaylandOutput::compositor() const
    self.assertIsNone(one.compositor())
    self.assertIsNone(other.compositor())

  def test_window(self) -> None:
    """What 'window' answers."""
    one, other = self.one, self.other
    #  QWindow *QWaylandOutput::window() const
    self.assertIsNone(one.window())
    self.assertIsNone(other.window())

  def test_manufacturer(self) -> None:
    """What 'manufacturer' answers."""
    one, other = self.one, self.other
    #  QString QWaylandOutput::manufacturer() const
    self.assertAnswer(one.manufacturer(), '')
    self.assertAnswer(other.manufacturer(), '')

  def test_model(self) -> None:
    """What 'model' answers."""
    one, other = self.one, self.other
    #  QString QWaylandOutput::model() const
    self.assertAnswer(one.model(), '')
    self.assertAnswer(other.model(), '')

  def test_position(self) -> None:
    """What 'position' answers."""
    one, other = self.one, self.other
    #  QPoint QWaylandOutput::position() const
    self.assertAnswer(one.position(), QPoint(0, 0))
    self.assertAnswer(other.position(), QPoint(0, 0))

  def test_modes(self) -> None:
    """What 'modes' answers."""
    one, other = self.one, self.other
    #  QList<QWaylandOutputMode> QWaylandOutput::modes() const
    self.assertEqual(len(one.modes()), 0)
    self.assertEqual(len(other.modes()), 0)

  def test_current_mode(self) -> None:
    """What 'currentMode' answers."""
    one, other = self.one, self.other
    #  QWaylandOutputMode QWaylandOutput::currentMode() const
    given = one.currentMode()
    self.assertIs(type(given), QWaylandOutputMode)
    given = other.currentMode()
    self.assertIs(type(given), QWaylandOutputMode)

  def test_geometry(self) -> None:
    """What 'geometry' answers."""
    one, other = self.one, self.other
    #  QRect QWaylandOutput::geometry() const
    self.assertAnswer(one.geometry(), QRect(0, 0, -1, -1))
    self.assertAnswer(other.geometry(), QRect(0, 0, -1, -1))

  def test_available_geometry(self) -> None:
    """What 'availableGeometry' answers."""
    one, other = self.one, self.other
    #  QRect QWaylandOutput::availableGeometry() const
    self.assertAnswer(one.availableGeometry(), QRect(0, 0, -1, -1))
    self.assertAnswer(other.availableGeometry(), QRect(0, 0, -1, -1))

  def test_physical_size(self) -> None:
    """What 'physicalSize' answers."""
    one, other = self.one, self.other
    #  QSize QWaylandOutput::physicalSize() const
    self.assertAnswer(one.physicalSize(), QSize(-1, -1))
    self.assertAnswer(other.physicalSize(), QSize(-1, -1))

  def test_subpixel(self) -> None:
    """What 'subpixel' answers."""
    one, other = self.one, self.other
    #  Subpixel QWaylandOutput::subpixel() const
    self.assertAnswer(
        one.subpixel(), QWaylandOutput.Subpixel.SubpixelUnknown)
    self.assertAnswer(
        other.subpixel(), QWaylandOutput.Subpixel.SubpixelUnknown)

  def test_transform(self) -> None:
    """What 'transform' answers."""
    one, other = self.one, self.other
    #  Transform QWaylandOutput::transform() const
    self.assertAnswer(
        one.transform(), QWaylandOutput.Transform.TransformNormal)
    self.assertAnswer(
        other.transform(), QWaylandOutput.Transform.TransformNormal)

  def test_scale_factor(self) -> None:
    """What 'scaleFactor' answers."""
    one, other = self.one, self.other
    #  int QWaylandOutput::scaleFactor() const
    self.assertAnswer(one.scaleFactor(), 1)
    self.assertAnswer(other.scaleFactor(), 1)

  def test_size_follows_window(self) -> None:
    """What 'sizeFollowsWindow' answers."""
    one, other = self.one, self.other
    #  bool QWaylandOutput::sizeFollowsWindow() const
    self.assertAnswer(one.sizeFollowsWindow(), False)
    self.assertAnswer(other.sizeFollowsWindow(), False)

  def test_set_compositor(self) -> None:
    """What 'setCompositor' answers."""
    one, other = self.one, self.other
    #  void QWaylandOutput::setCompositor(QWaylandCompositor *compositor)
    compositor = QWaylandCompositor()
    one.setCompositor(compositor)
    compositor2 = QWaylandCompositor()
    other.setCompositor(compositor2)

  def test_set_window(self) -> None:
    """What 'setWindow' answers."""
    one, other = self.one, self.other
    #  void QWaylandOutput::setWindow(QWindow *window)
    window = QWindow()
    one.setWindow(window)
    window2 = QWindow()
    other.setWindow(window2)

  def test_set_manufacturer(self) -> None:
    """What 'setManufacturer' answers."""
    one, other = self.one, self.other
    #  void QWaylandOutput::setManufacturer(const QString &manufacturer)
    one.setManufacturer('Hello World')
    self.assertAnswer(one.manufacturer(), 'Hello World')
    other.setManufacturer('abcdefgh')
    self.assertAnswer(other.manufacturer(), 'abcdefgh')

  def test_set_model(self) -> None:
    """What 'setModel' answers."""
    one, other = self.one, self.other
    #  void QWaylandOutput::setModel(const QString &model)
    one.setModel('Hello World')
    self.assertAnswer(one.model(), 'Hello World')
    other.setModel('abcdefgh')
    self.assertAnswer(other.model(), 'abcdefgh')

  def test_set_position(self) -> None:
    """What 'setPosition' answers."""
    one, other = self.one, self.other
    #  void QWaylandOutput::setPosition(const QPoint &pt)
    one.setPosition(QPoint(3, -4))
    self.assertAnswer(one.position(), QPoint(3, -4))
    self.assertAnswer(one.geometry(), QRect(3, -4, -1, -1))
    other.setPosition(QPoint(-7, 5))
    self.assertAnswer(other.position(), QPoint(-7, 5))
    self.assertAnswer(other.geometry(), QRect(-7, 5, -1, -1))

  def test_set_current_mode(self) -> None:
    """What 'setCurrentMode' answers."""
    one, other = self.one, self.other
    #  void QWaylandOutput::setCurrentMode(const QWaylandOutputMode &mode)
    one.setCurrentMode(QWaylandOutputMode(QSize(30, 20), 2))
    other.setCurrentMode(QWaylandOutputMode())

  def test_set_available_geometry(self) -> None:
    """What 'setAvailableGeometry' answers."""
    one, other = self.one, self.other
    #  void QWaylandOutput::setAvailableGeometry(const QRect
    #      &availableGeometry)
    one.setAvailableGeometry(QRect(2, 3, 40, 30))
    self.assertAnswer(one.availableGeometry(), QRect(2, 3, 40, 30))
    other.setAvailableGeometry(QRect(-5, 10, 25, 15))
    self.assertAnswer(other.availableGeometry(), QRect(-5, 10, 25, 15))

  def test_set_physical_size(self) -> None:
    """What 'setPhysicalSize' answers."""
    one, other = self.one, self.other
    #  void QWaylandOutput::setPhysicalSize(const QSize &size)
    one.setPhysicalSize(QSize(30, 20))
    self.assertAnswer(one.physicalSize(), QSize(30, 20))
    other.setPhysicalSize(QSize(7, 45))
    self.assertAnswer(other.physicalSize(), QSize(7, 45))

  def test_set_scale_factor(self) -> None:
    """What 'setScaleFactor' answers."""
    one, other = self.one, self.other
    #  void QWaylandOutput::setScaleFactor(int scale)
    one.setScaleFactor(2)
    self.assertAnswer(one.scaleFactor(), 2)
    other.setScaleFactor(3)
    self.assertAnswer(other.scaleFactor(), 3)

  def test_set_size_follows_window(self) -> None:
    """What 'setSizeFollowsWindow' answers."""
    one, other = self.one, self.other
    #  void QWaylandOutput::setSizeFollowsWindow(bool follow)
    one.setSizeFollowsWindow(True)
    self.assertAnswer(one.sizeFollowsWindow(), True)
    other.setSizeFollowsWindow(False)

  def test_made(self) -> None:
    """What a new QWaylandOutput answers."""
    #  QWaylandOutput::QWaylandOutput()
    made = QWaylandOutput()
    #  QWaylandOutput::QWaylandOutput(QWaylandCompositor *compositor, QWindow
    #      *window)
    compositor3 = QWaylandCompositor()
    window3 = QWindow()
    made = QWaylandOutput(compositor3, window3)
    compositor4 = QWaylandCompositor()
    window4 = QWindow()
    made = QWaylandOutput(compositor4, window4)

  def test_add_mode(self) -> None:
    """What 'addMode' answers."""
    one, other = self.one, self.other
    #  void QWaylandOutput::addMode(const QWaylandOutputMode &mode, bool
    #      preferred)
    one.addMode(QWaylandOutputMode(QSize(30, 20), 2), True)
    self.assertEqual(len(one.modes()), 1)
    other.addMode(QWaylandOutputMode(), False)
    one.addMode(QWaylandOutputMode(QSize(30, 20), 2))

  def test_frame_started(self) -> None:
    """What 'frameStarted' answers."""
    one, other = self.one, self.other
    #  void QWaylandOutput::frameStarted()
    one.frameStarted()
    other.frameStarted()

  def test_send_frame_callbacks(self) -> None:
    """What 'sendFrameCallbacks' answers."""
    one, other = self.one, self.other
    #  void QWaylandOutput::sendFrameCallbacks()
    one.sendFrameCallbacks()
    other.sendFrameCallbacks()

  def test_surface_leave(self) -> None:
    """What 'surfaceLeave' answers."""
    one, other = self.one, self.other
    #  void QWaylandOutput::surfaceLeave(QWaylandSurface *surface)
    surface = QWaylandSurface()
    one.surfaceLeave(surface)
    surface2 = QWaylandSurface()
    other.surfaceLeave(surface2)

  def test_update(self) -> None:
    """What 'update' answers."""
    one, other = self.one, self.other
    #  void QWaylandOutput::update()
    one.update()
    other.update()

  def test_compositor_changed(self) -> None:
    """What 'compositorChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandOutput::compositorChanged()
    self.assertEmits(one.compositorChanged, (), ())
    self.assertEmits(other.compositorChanged, (), ())

  def test_window_changed(self) -> None:
    """What 'windowChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandOutput::windowChanged()
    self.assertEmits(one.windowChanged, (), ())
    self.assertEmits(other.windowChanged, (), ())

  def test_position_changed(self) -> None:
    """What 'positionChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandOutput::positionChanged()
    self.assertEmits(one.positionChanged, (), ())
    self.assertEmits(other.positionChanged, (), ())

  def test_geometry_changed(self) -> None:
    """What 'geometryChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandOutput::geometryChanged()
    self.assertEmits(one.geometryChanged, (), ())
    self.assertEmits(other.geometryChanged, (), ())

  def test_mode_added(self) -> None:
    """What 'modeAdded' answers."""
    one, other = self.one, self.other
    #  void QWaylandOutput::modeAdded()
    self.assertEmits(one.modeAdded, (), ())
    self.assertEmits(other.modeAdded, (), ())

  def test_current_mode_changed(self) -> None:
    """What 'currentModeChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandOutput::currentModeChanged()
    self.assertEmits(one.currentModeChanged, (), ())
    self.assertEmits(other.currentModeChanged, (), ())

  def test_available_geometry_changed(self) -> None:
    """What 'availableGeometryChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandOutput::availableGeometryChanged()
    self.assertEmits(one.availableGeometryChanged, (), ())
    self.assertEmits(other.availableGeometryChanged, (), ())

  def test_physical_size_changed(self) -> None:
    """What 'physicalSizeChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandOutput::physicalSizeChanged()
    self.assertEmits(one.physicalSizeChanged, (), ())
    self.assertEmits(other.physicalSizeChanged, (), ())

  def test_scale_factor_changed(self) -> None:
    """What 'scaleFactorChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandOutput::scaleFactorChanged()
    self.assertEmits(one.scaleFactorChanged, (), ())
    self.assertEmits(other.scaleFactorChanged, (), ())

  def test_subpixel_changed(self) -> None:
    """What 'subpixelChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandOutput::subpixelChanged()
    self.assertEmits(one.subpixelChanged, (), ())
    self.assertEmits(other.subpixelChanged, (), ())

  def test_transform_changed(self) -> None:
    """What 'transformChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandOutput::transformChanged()
    self.assertEmits(one.transformChanged, (), ())
    self.assertEmits(other.transformChanged, (), ())

  def test_size_follows_window_changed(self) -> None:
    """What 'sizeFollowsWindowChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandOutput::sizeFollowsWindowChanged()
    self.assertEmits(one.sizeFollowsWindowChanged, (), ())
    self.assertEmits(other.sizeFollowsWindowChanged, (), ())

  def test_physical_size_follows_size_changed(self) -> None:
    """What 'physicalSizeFollowsSizeChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandOutput::physicalSizeFollowsSizeChanged()
    self.assertEmits(one.physicalSizeFollowsSizeChanged, (), ())
    self.assertEmits(other.physicalSizeFollowsSizeChanged, (), ())

  def test_manufacturer_changed(self) -> None:
    """What 'manufacturerChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandOutput::manufacturerChanged()
    self.assertEmits(one.manufacturerChanged, (), ())
    self.assertEmits(other.manufacturerChanged, (), ())

  def test_model_changed(self) -> None:
    """What 'modelChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandOutput::modelChanged()
    self.assertEmits(one.modelChanged, (), ())
    self.assertEmits(other.modelChanged, (), ())

  def test_window_destroyed(self) -> None:
    """What 'windowDestroyed' answers."""
    one, other = self.one, self.other
    #  void QWaylandOutput::windowDestroyed()
    self.assertEmits(one.windowDestroyed, (), ())
    self.assertEmits(other.windowDestroyed, (), ())

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QWaylandOutput::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)

  def test_set_subpixel(self) -> None:
    """What 'setSubpixel' answers."""
    one, other = self.one, self.other
    #  void QWaylandOutput::setSubpixel(const Subpixel &subpixel)
    one.setSubpixel(QWaylandOutput.Subpixel.SubpixelNone)
    self.assertAnswer(one.subpixel(), QWaylandOutput.Subpixel.SubpixelNone)
    other.setSubpixel(QWaylandOutput.Subpixel.SubpixelVerticalBgr)
    self.assertAnswer(
        other.subpixel(), QWaylandOutput.Subpixel.SubpixelVerticalBgr)

  def test_set_transform(self) -> None:
    """What 'setTransform' answers."""
    one, other = self.one, self.other
    #  void QWaylandOutput::setTransform(const Transform &transform)
    one.setTransform(QWaylandOutput.Transform.Transform90)
    self.assertAnswer(one.transform(), QWaylandOutput.Transform.Transform90)
    other.setTransform(QWaylandOutput.Transform.TransformFlipped270)
    self.assertAnswer(
        other.transform(), QWaylandOutput.Transform.TransformFlipped270)

class TestQWaylandOutputOfQt(TestQWaylandOutput):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
