"""
TestQPlaneGeometryView asks each function of QPlaneGeometryView what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DExtras import QPlaneGeometryView
from cutienator.QtCore import QSize
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQPlaneGeometryView(CharonTest):
  """The functions of QPlaneGeometryView."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPlaneGeometryView()
    self.other = QPlaneGeometryView()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DExtras::QPlaneGeometryView::tr(const char *s, const char
    #      *c, int n)
    self.assertAnswer(
        QPlaneGeometryView.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QPlaneGeometryView.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QPlaneGeometryView.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPlaneGeometryView.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DExtras::QPlaneGeometryView::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_width(self) -> None:
    """What 'width' answers."""
    one, other = self.one, self.other
    #  float Qt3DExtras::QPlaneGeometryView::width() const
    self.assertAnswer(one.width(), 1.0)
    self.assertAnswer(other.width(), 1.0)

  def test_height(self) -> None:
    """What 'height' answers."""
    one, other = self.one, self.other
    #  float Qt3DExtras::QPlaneGeometryView::height() const
    self.assertAnswer(one.height(), 1.0)
    self.assertAnswer(other.height(), 1.0)

  def test_mesh_resolution(self) -> None:
    """What 'meshResolution' answers."""
    one, other = self.one, self.other
    #  QSize Qt3DExtras::QPlaneGeometryView::meshResolution() const
    self.assertAnswer(one.meshResolution(), QSize(2, 2))
    self.assertAnswer(other.meshResolution(), QSize(2, 2))

  def test_mirrored(self) -> None:
    """What 'mirrored' answers."""
    one, other = self.one, self.other
    #  bool Qt3DExtras::QPlaneGeometryView::mirrored() const
    self.assertAnswer(one.mirrored(), False)
    self.assertAnswer(other.mirrored(), False)

  def test_set_width(self) -> None:
    """What 'setWidth' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QPlaneGeometryView::setWidth(float width)
    one.setWidth(1.5)
    self.assertAnswer(one.width(), 1.5)
    other.setWidth(0.25)
    self.assertAnswer(other.width(), 0.25)

  def test_set_height(self) -> None:
    """What 'setHeight' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QPlaneGeometryView::setHeight(float height)
    one.setHeight(1.5)
    self.assertAnswer(one.height(), 1.5)
    other.setHeight(0.25)
    self.assertAnswer(other.height(), 0.25)

  def test_set_mesh_resolution(self) -> None:
    """What 'setMeshResolution' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QPlaneGeometryView::setMeshResolution(const QSize
    #      &resolution)
    one.setMeshResolution(QSize(30, 20))
    self.assertAnswer(one.meshResolution(), QSize(30, 20))
    other.setMeshResolution(QSize(7, 45))
    self.assertAnswer(other.meshResolution(), QSize(7, 45))

  def test_set_mirrored(self) -> None:
    """What 'setMirrored' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QPlaneGeometryView::setMirrored(bool mirrored)
    one.setMirrored(True)
    self.assertAnswer(one.mirrored(), True)
    other.setMirrored(False)

  def test_made(self) -> None:
    """What a new QPlaneGeometryView answers."""
    #  Qt3DExtras::QPlaneGeometryView::QPlaneGeometryView(Qt3DCore::QNode
    #      *parent)
    parent = QNode()
    made = QPlaneGeometryView(parent)
    parent2 = QNode()
    made = QPlaneGeometryView(parent2)
    made = QPlaneGeometryView()

  def test_mesh_resolution_changed(self) -> None:
    """What 'meshResolutionChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QPlaneGeometryView::meshResolutionChanged(const QSize
    #      &meshResolution)
    self.assertEmits(
        one.meshResolutionChanged, (QSize(30, 20),), (QSize(30, 20),))
    self.assertEmits(
        other.meshResolutionChanged, (QSize(7, 45),), (QSize(7, 45),))

  def test_width_changed(self) -> None:
    """What 'widthChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QPlaneGeometryView::widthChanged(float width)
    self.assertEmits(one.widthChanged, (1.5,), (1.5,))
    self.assertEmits(other.widthChanged, (0.25,), (0.25,))

  def test_height_changed(self) -> None:
    """What 'heightChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QPlaneGeometryView::heightChanged(float height)
    self.assertEmits(one.heightChanged, (1.5,), (1.5,))
    self.assertEmits(other.heightChanged, (0.25,), (0.25,))

  def test_mirrored_changed(self) -> None:
    """What 'mirroredChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QPlaneGeometryView::mirroredChanged(bool mirrored)
    self.assertEmits(one.mirroredChanged, (True,), (True,))
    self.assertEmits(other.mirroredChanged, (False,), (False,))
