"""
TestQPlaneGeometry asks each function of QPlaneGeometry what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QAttribute, QNode
from cutienator.Qt3DExtras import QPlaneGeometry
from cutienator.QtCore import QSize
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQPlaneGeometry(CharonTest):
  """The functions of QPlaneGeometry."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPlaneGeometry()
    self.other = QPlaneGeometry()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DExtras::QPlaneGeometry::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QPlaneGeometry.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QPlaneGeometry.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QPlaneGeometry.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPlaneGeometry.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DExtras::QPlaneGeometry::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_resolution(self) -> None:
    """What 'resolution' answers."""
    one, other = self.one, self.other
    #  QSize Qt3DExtras::QPlaneGeometry::resolution() const
    self.assertAnswer(one.resolution(), QSize(2, 2))
    self.assertAnswer(other.resolution(), QSize(2, 2))

  def test_width(self) -> None:
    """What 'width' answers."""
    one, other = self.one, self.other
    #  float Qt3DExtras::QPlaneGeometry::width() const
    self.assertAnswer(one.width(), 1.0)
    self.assertAnswer(other.width(), 1.0)

  def test_height(self) -> None:
    """What 'height' answers."""
    one, other = self.one, self.other
    #  float Qt3DExtras::QPlaneGeometry::height() const
    self.assertAnswer(one.height(), 1.0)
    self.assertAnswer(other.height(), 1.0)

  def test_mirrored(self) -> None:
    """What 'mirrored' answers."""
    one, other = self.one, self.other
    #  bool Qt3DExtras::QPlaneGeometry::mirrored() const
    self.assertAnswer(one.mirrored(), False)
    self.assertAnswer(other.mirrored(), False)

  def test_position_attribute(self) -> None:
    """What 'positionAttribute' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QAttribute *Qt3DExtras::QPlaneGeometry::positionAttribute()
    #      const
    self.assertIs(type(one.positionAttribute()), QAttribute)
    self.assertIs(type(other.positionAttribute()), QAttribute)

  def test_normal_attribute(self) -> None:
    """What 'normalAttribute' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QAttribute *Qt3DExtras::QPlaneGeometry::normalAttribute()
    #      const
    self.assertIs(type(one.normalAttribute()), QAttribute)
    self.assertIs(type(other.normalAttribute()), QAttribute)

  def test_tex_coord_attribute(self) -> None:
    """What 'texCoordAttribute' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QAttribute *Qt3DExtras::QPlaneGeometry::texCoordAttribute()
    #      const
    self.assertIs(type(one.texCoordAttribute()), QAttribute)
    self.assertIs(type(other.texCoordAttribute()), QAttribute)

  def test_tangent_attribute(self) -> None:
    """What 'tangentAttribute' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QAttribute *Qt3DExtras::QPlaneGeometry::tangentAttribute()
    #      const
    self.assertIs(type(one.tangentAttribute()), QAttribute)
    self.assertIs(type(other.tangentAttribute()), QAttribute)

  def test_index_attribute(self) -> None:
    """What 'indexAttribute' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QAttribute *Qt3DExtras::QPlaneGeometry::indexAttribute()
    #      const
    self.assertIs(type(one.indexAttribute()), QAttribute)
    self.assertIs(type(other.indexAttribute()), QAttribute)

  def test_set_resolution(self) -> None:
    """What 'setResolution' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QPlaneGeometry::setResolution(const QSize
    #      &resolution)
    one.setResolution(QSize(30, 20))
    self.assertAnswer(one.resolution(), QSize(30, 20))
    other.setResolution(QSize(7, 45))
    self.assertAnswer(other.resolution(), QSize(7, 45))

  def test_set_width(self) -> None:
    """What 'setWidth' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QPlaneGeometry::setWidth(float width)
    one.setWidth(1.5)
    self.assertAnswer(one.width(), 1.5)
    other.setWidth(0.25)
    self.assertAnswer(other.width(), 0.25)

  def test_set_height(self) -> None:
    """What 'setHeight' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QPlaneGeometry::setHeight(float height)
    one.setHeight(1.5)
    self.assertAnswer(one.height(), 1.5)
    other.setHeight(0.25)
    self.assertAnswer(other.height(), 0.25)

  def test_set_mirrored(self) -> None:
    """What 'setMirrored' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QPlaneGeometry::setMirrored(bool mirrored)
    one.setMirrored(True)
    self.assertAnswer(one.mirrored(), True)
    other.setMirrored(False)

  def test_made(self) -> None:
    """What a new QPlaneGeometry answers."""
    #  Qt3DExtras::QPlaneGeometry::QPlaneGeometry(QNode *parent)
    parent = QNode()
    made = QPlaneGeometry(parent)
    parent2 = QNode()
    made = QPlaneGeometry(parent2)
    made = QPlaneGeometry()

  def test_update_vertices(self) -> None:
    """What 'updateVertices' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QPlaneGeometry::updateVertices()
    one.updateVertices()
    other.updateVertices()

  def test_update_indices(self) -> None:
    """What 'updateIndices' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QPlaneGeometry::updateIndices()
    one.updateIndices()
    other.updateIndices()

  def test_resolution_changed(self) -> None:
    """What 'resolutionChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QPlaneGeometry::resolutionChanged(const QSize
    #      &resolution)
    self.assertEmits(
        one.resolutionChanged, (QSize(30, 20),), (QSize(30, 20),))
    self.assertEmits(
        other.resolutionChanged, (QSize(7, 45),), (QSize(7, 45),))

  def test_width_changed(self) -> None:
    """What 'widthChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QPlaneGeometry::widthChanged(float width)
    self.assertEmits(one.widthChanged, (1.5,), (1.5,))
    self.assertEmits(other.widthChanged, (0.25,), (0.25,))

  def test_height_changed(self) -> None:
    """What 'heightChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QPlaneGeometry::heightChanged(float height)
    self.assertEmits(one.heightChanged, (1.5,), (1.5,))
    self.assertEmits(other.heightChanged, (0.25,), (0.25,))

  def test_mirrored_changed(self) -> None:
    """What 'mirroredChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QPlaneGeometry::mirroredChanged(bool mirrored)
    self.assertEmits(one.mirroredChanged, (True,), (True,))
    self.assertEmits(other.mirroredChanged, (False,), (False,))
