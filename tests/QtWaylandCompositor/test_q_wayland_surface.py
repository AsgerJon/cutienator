"""
TestQWaylandSurface asks each function of QWaylandSurface what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QPoint, QPointF, QRect, QRectF, QSize, Qt
from cutienator.QtGui import QGuiApplication, QRegion
from cutienator.QtWaylandCompositor import QWaylandSurface, QWaylandView

from tests.charon_test import CharonTest


class TestQWaylandSurface(CharonTest):
  """The functions of QWaylandSurface."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWaylandSurface()
    self.other = QWaylandSurface()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWaylandSurface::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QWaylandSurface.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QWaylandSurface.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QWaylandSurface.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWaylandSurface.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QWaylandSurface::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_is_initialized(self) -> None:
    """What 'isInitialized' answers."""
    one, other = self.one, self.other
    #  bool QWaylandSurface::isInitialized() const
    self.assertAnswer(one.isInitialized(), False)
    self.assertAnswer(other.isInitialized(), False)

  def test_client(self) -> None:
    """What 'client' answers."""
    one, other = self.one, self.other
    #  QWaylandClient *QWaylandSurface::client() const
    self.assertIsNone(one.client())
    self.assertIsNone(other.client())

  def test_wayland_client(self) -> None:
    """What 'waylandClient' answers."""
    one, other = self.one, self.other
    #  ::wl_client *QWaylandSurface::waylandClient() const
    self.assertIsNone(one.waylandClient())
    self.assertIsNone(other.waylandClient())

  def test_role(self) -> None:
    """What 'role' answers."""
    one, other = self.one, self.other
    #  QWaylandSurfaceRole *QWaylandSurface::role() const
    self.assertIsNone(one.role())
    self.assertIsNone(other.role())

  def test_has_content(self) -> None:
    """What 'hasContent' answers."""
    one, other = self.one, self.other
    #  bool QWaylandSurface::hasContent() const
    self.assertAnswer(one.hasContent(), False)
    self.assertAnswer(other.hasContent(), False)

  def test_source_geometry(self) -> None:
    """What 'sourceGeometry' answers."""
    one, other = self.one, self.other
    #  QRectF QWaylandSurface::sourceGeometry() const
    self.assertAnswer(one.sourceGeometry(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.sourceGeometry(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_destination_size(self) -> None:
    """What 'destinationSize' answers."""
    one, other = self.one, self.other
    #  QSize QWaylandSurface::destinationSize() const
    self.assertAnswer(one.destinationSize(), QSize(-1, -1))
    self.assertAnswer(other.destinationSize(), QSize(-1, -1))

  def test_buffer_size(self) -> None:
    """What 'bufferSize' answers."""
    one, other = self.one, self.other
    #  QSize QWaylandSurface::bufferSize() const
    self.assertAnswer(one.bufferSize(), QSize(-1, -1))
    self.assertAnswer(other.bufferSize(), QSize(-1, -1))

  def test_buffer_scale(self) -> None:
    """What 'bufferScale' answers."""
    one, other = self.one, self.other
    #  int QWaylandSurface::bufferScale() const
    self.assertAnswer(one.bufferScale(), 1)
    self.assertAnswer(other.bufferScale(), 1)

  def test_content_orientation(self) -> None:
    """What 'contentOrientation' answers."""
    one, other = self.one, self.other
    #  Qt::ScreenOrientation QWaylandSurface::contentOrientation() const
    self.assertAnswer(
        one.contentOrientation(), Qt.ScreenOrientation.PrimaryOrientation)
    self.assertAnswer(
        other.contentOrientation(), Qt.ScreenOrientation.PrimaryOrientation)

  def test_origin(self) -> None:
    """What 'origin' answers."""
    one, other = self.one, self.other
    #  Origin QWaylandSurface::origin() const
    self.assertAnswer(one.origin(), QWaylandSurface.Origin.OriginBottomLeft)
    self.assertAnswer(
        other.origin(), QWaylandSurface.Origin.OriginBottomLeft)

  def test_compositor(self) -> None:
    """What 'compositor' answers."""
    one, other = self.one, self.other
    #  QWaylandCompositor *QWaylandSurface::compositor() const
    self.assertIsNone(one.compositor())
    self.assertIsNone(other.compositor())

  def test_input_region_contains(self) -> None:
    """What 'inputRegionContains' answers."""
    one, other = self.one, self.other
    #  bool QWaylandSurface::inputRegionContains(const QPoint &p) const
    self.assertAnswer(one.inputRegionContains(QPoint(3, -4)), True)
    self.assertAnswer(other.inputRegionContains(QPoint(-7, 5)), True)
    self.assertAnswer(one.inputRegionContains(QPoint(12, 9)), True)
    self.assertAnswer(other.inputRegionContains(QPoint(3, -4)), True)
    #  bool QWaylandSurface::inputRegionContains(const QPointF &position)
    #      const
    self.assertAnswer(one.inputRegionContains(QPointF(1.5, -2.0)), True)
    self.assertAnswer(other.inputRegionContains(QPointF(-0.75, 3.25)), True)
    self.assertAnswer(one.inputRegionContains(QPointF(4.0, 0.5)), True)
    self.assertAnswer(other.inputRegionContains(QPointF(1.5, -2.0)), True)

  def test_is_destroyed(self) -> None:
    """What 'isDestroyed' answers."""
    one, other = self.one, self.other
    #  bool QWaylandSurface::isDestroyed() const
    self.assertAnswer(one.isDestroyed(), False)
    self.assertAnswer(other.isDestroyed(), False)

  def test_primary_view(self) -> None:
    """What 'primaryView' answers."""
    one, other = self.one, self.other
    #  QWaylandView *QWaylandSurface::primaryView() const
    self.assertIsNone(one.primaryView())
    self.assertIsNone(other.primaryView())

  def test_views(self) -> None:
    """What 'views' answers."""
    one, other = self.one, self.other
    #  QList<QWaylandView *> QWaylandSurface::views() const
    self.assertEqual(len(one.views()), 0)
    self.assertEqual(len(other.views()), 0)

  def test_is_cursor_surface(self) -> None:
    """What 'isCursorSurface' answers."""
    one, other = self.one, self.other
    #  bool QWaylandSurface::isCursorSurface() const
    self.assertAnswer(one.isCursorSurface(), False)
    self.assertAnswer(other.isCursorSurface(), False)

  def test_inhibits_idle(self) -> None:
    """What 'inhibitsIdle' answers."""
    one, other = self.one, self.other
    #  bool QWaylandSurface::inhibitsIdle() const
    self.assertAnswer(one.inhibitsIdle(), False)
    self.assertAnswer(other.inhibitsIdle(), False)

  def test_is_opaque(self) -> None:
    """What 'isOpaque' answers."""
    one, other = self.one, self.other
    #  bool QWaylandSurface::isOpaque() const
    self.assertAnswer(one.isOpaque(), False)
    self.assertAnswer(other.isOpaque(), False)

  def test_input_method_control(self) -> None:
    """What 'inputMethodControl' answers."""
    one, other = self.one, self.other
    #  QWaylandInputMethodControl *QWaylandSurface::inputMethodControl()
    #      const
    self.assertIsNone(one.inputMethodControl())
    self.assertIsNone(other.inputMethodControl())

  def test_set_primary_view(self) -> None:
    """What 'setPrimaryView' answers."""
    one, other = self.one, self.other
    #  void QWaylandSurface::setPrimaryView(QWaylandView *view)
    view = QWaylandView()
    one.setPrimaryView(view)
    self.assertEqual(len(one.views()), 1)
    view2 = QWaylandView()
    other.setPrimaryView(view2)
    self.assertEqual(len(other.views()), 1)

  def test_made(self) -> None:
    """What a new QWaylandSurface answers."""
    #  QWaylandSurface::QWaylandSurface()
    made = QWaylandSurface()

  def test_frame_started(self) -> None:
    """What 'frameStarted' answers."""
    one, other = self.one, self.other
    #  void QWaylandSurface::frameStarted()
    one.frameStarted()
    other.frameStarted()

  def test_mark_as_cursor_surface(self) -> None:
    """What 'markAsCursorSurface' answers."""
    one, other = self.one, self.other
    #  void QWaylandSurface::markAsCursorSurface(bool cursorSurface)
    one.markAsCursorSurface(True)
    self.assertAnswer(one.isCursorSurface(), True)
    other.markAsCursorSurface(False)

  def test_has_content_changed(self) -> None:
    """What 'hasContentChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandSurface::hasContentChanged()
    self.assertEmits(one.hasContentChanged, (), ())
    self.assertEmits(other.hasContentChanged, (), ())

  def test_damaged(self) -> None:
    """What 'damaged' answers."""
    one, other = self.one, self.other
    #  void QWaylandSurface::damaged(const QRegion &rect)
    self.assertEmits(
        one.damaged,
        (QRegion(QRect(2, 3, 40, 30)),),
        (QRegion(QRect(2, 3, 40, 30)),))
    self.assertEmits(
        other.damaged,
        (QRegion(QRect(-5, 10, 25, 15)),),
        (QRegion(QRect(-5, 10, 25, 15)),))

  def test_parent_changed(self) -> None:
    """What 'parentChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandSurface::parentChanged(QWaylandSurface *newParent,
    #      QWaylandSurface *oldParent)
    newParent = QWaylandSurface()
    oldParent = QWaylandSurface()
    self.assertEmits(
        one.parentChanged, (newParent, oldParent), (newParent, oldParent))
    newParent2 = QWaylandSurface()
    oldParent2 = QWaylandSurface()
    self.assertEmits(
        other.parentChanged,
        (newParent2, oldParent2),
        (newParent2, oldParent2))

  def test_child_added(self) -> None:
    """What 'childAdded' answers."""
    one, other = self.one, self.other
    #  void QWaylandSurface::childAdded(QWaylandSurface *child)
    child = QWaylandSurface()
    self.assertEmits(one.childAdded, (child,), (child,))
    child2 = QWaylandSurface()
    self.assertEmits(other.childAdded, (child2,), (child2,))

  def test_source_geometry_changed(self) -> None:
    """What 'sourceGeometryChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandSurface::sourceGeometryChanged()
    self.assertEmits(one.sourceGeometryChanged, (), ())
    self.assertEmits(other.sourceGeometryChanged, (), ())

  def test_destination_size_changed(self) -> None:
    """What 'destinationSizeChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandSurface::destinationSizeChanged()
    self.assertEmits(one.destinationSizeChanged, (), ())
    self.assertEmits(other.destinationSizeChanged, (), ())

  def test_buffer_size_changed(self) -> None:
    """What 'bufferSizeChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandSurface::bufferSizeChanged()
    self.assertEmits(one.bufferSizeChanged, (), ())
    self.assertEmits(other.bufferSizeChanged, (), ())

  def test_buffer_scale_changed(self) -> None:
    """What 'bufferScaleChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandSurface::bufferScaleChanged()
    self.assertEmits(one.bufferScaleChanged, (), ())
    self.assertEmits(other.bufferScaleChanged, (), ())

  def test_offset_for_next_frame(self) -> None:
    """What 'offsetForNextFrame' answers."""
    one, other = self.one, self.other
    #  void QWaylandSurface::offsetForNextFrame(const QPoint &offset)
    self.assertEmits(
        one.offsetForNextFrame, (QPoint(3, -4),), (QPoint(3, -4),))
    self.assertEmits(
        other.offsetForNextFrame, (QPoint(-7, 5),), (QPoint(-7, 5),))

  def test_content_orientation_changed(self) -> None:
    """What 'contentOrientationChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandSurface::contentOrientationChanged()
    self.assertEmits(one.contentOrientationChanged, (), ())
    self.assertEmits(other.contentOrientationChanged, (), ())

  def test_surface_destroyed(self) -> None:
    """What 'surfaceDestroyed' answers."""
    one, other = self.one, self.other
    #  void QWaylandSurface::surfaceDestroyed()
    self.assertEmits(one.surfaceDestroyed, (), ())
    self.assertEmits(other.surfaceDestroyed, (), ())

  def test_origin_changed(self) -> None:
    """What 'originChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandSurface::originChanged()
    self.assertEmits(one.originChanged, (), ())
    self.assertEmits(other.originChanged, (), ())

  def test_subsurface_position_changed(self) -> None:
    """What 'subsurfacePositionChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandSurface::subsurfacePositionChanged(const QPoint
    #      &position)
    self.assertEmits(
        one.subsurfacePositionChanged, (QPoint(3, -4),), (QPoint(3, -4),))
    self.assertEmits(
        other.subsurfacePositionChanged, (QPoint(-7, 5),), (QPoint(-7, 5),))

  def test_subsurface_place_above(self) -> None:
    """What 'subsurfacePlaceAbove' answers."""
    one, other = self.one, self.other
    #  void QWaylandSurface::subsurfacePlaceAbove(QWaylandSurface *sibling)
    sibling = QWaylandSurface()
    self.assertEmits(one.subsurfacePlaceAbove, (sibling,), (sibling,))
    sibling2 = QWaylandSurface()
    self.assertEmits(other.subsurfacePlaceAbove, (sibling2,), (sibling2,))

  def test_subsurface_place_below(self) -> None:
    """What 'subsurfacePlaceBelow' answers."""
    one, other = self.one, self.other
    #  void QWaylandSurface::subsurfacePlaceBelow(QWaylandSurface *sibling)
    sibling = QWaylandSurface()
    self.assertEmits(one.subsurfacePlaceBelow, (sibling,), (sibling,))
    sibling2 = QWaylandSurface()
    self.assertEmits(other.subsurfacePlaceBelow, (sibling2,), (sibling2,))

  def test_cursor_surface_changed(self) -> None:
    """What 'cursorSurfaceChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandSurface::cursorSurfaceChanged()
    self.assertEmits(one.cursorSurfaceChanged, (), ())
    self.assertEmits(other.cursorSurfaceChanged, (), ())

  def test_inhibits_idle_changed(self) -> None:
    """What 'inhibitsIdleChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandSurface::inhibitsIdleChanged()
    self.assertEmits(one.inhibitsIdleChanged, (), ())
    self.assertEmits(other.inhibitsIdleChanged, (), ())

  def test_is_opaque_changed(self) -> None:
    """What 'isOpaqueChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandSurface::isOpaqueChanged()
    self.assertEmits(one.isOpaqueChanged, (), ())
    self.assertEmits(other.isOpaqueChanged, (), ())

  def test_configure(self) -> None:
    """What 'configure' answers."""
    one, other = self.one, self.other
    #  void QWaylandSurface::configure(bool hasBuffer)
    self.assertEmits(one.configure, (True,), (True,))
    self.assertEmits(other.configure, (False,), (False,))

  def test_redraw(self) -> None:
    """What 'redraw' answers."""
    one, other = self.one, self.other
    #  void QWaylandSurface::redraw()
    self.assertEmits(one.redraw, (), ())
    self.assertEmits(other.redraw, (), ())
