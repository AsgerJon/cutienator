"""
TestQBoundingVolume asks each function of QBoundingVolume what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QBoundingVolume, QGeometryView, QNode
from cutienator.QtGui import QGuiApplication, QVector3D

from tests.charon_test import CharonTest


class TestQBoundingVolume(CharonTest):
  """The functions of QBoundingVolume."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBoundingVolume()
    self.other = QBoundingVolume()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DCore::QBoundingVolume::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QBoundingVolume.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QBoundingVolume.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QBoundingVolume.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QBoundingVolume.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DCore::QBoundingVolume::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_view(self) -> None:
    """What 'view' answers."""
    one, other = self.one, self.other
    #  QGeometryView *Qt3DCore::QBoundingVolume::view() const
    self.assertIsNone(one.view())
    self.assertIsNone(other.view())

  def test_implicit_min_point(self) -> None:
    """What 'implicitMinPoint' answers."""
    one, other = self.one, self.other
    #  QVector3D Qt3DCore::QBoundingVolume::implicitMinPoint() const
    self.assertAnswer(one.implicitMinPoint(), QVector3D(0.0, 0.0, 0.0))
    self.assertAnswer(other.implicitMinPoint(), QVector3D(0.0, 0.0, 0.0))

  def test_implicit_max_point(self) -> None:
    """What 'implicitMaxPoint' answers."""
    one, other = self.one, self.other
    #  QVector3D Qt3DCore::QBoundingVolume::implicitMaxPoint() const
    self.assertAnswer(one.implicitMaxPoint(), QVector3D(0.0, 0.0, 0.0))
    self.assertAnswer(other.implicitMaxPoint(), QVector3D(0.0, 0.0, 0.0))

  def test_are_implicit_points_valid(self) -> None:
    """What 'areImplicitPointsValid' answers."""
    one, other = self.one, self.other
    #  bool Qt3DCore::QBoundingVolume::areImplicitPointsValid() const
    self.assertAnswer(one.areImplicitPointsValid(), False)
    self.assertAnswer(other.areImplicitPointsValid(), False)

  def test_min_point(self) -> None:
    """What 'minPoint' answers."""
    one, other = self.one, self.other
    #  QVector3D Qt3DCore::QBoundingVolume::minPoint() const
    self.assertAnswer(one.minPoint(), QVector3D(0.0, 0.0, 0.0))
    self.assertAnswer(other.minPoint(), QVector3D(0.0, 0.0, 0.0))

  def test_max_point(self) -> None:
    """What 'maxPoint' answers."""
    one, other = self.one, self.other
    #  QVector3D Qt3DCore::QBoundingVolume::maxPoint() const
    self.assertAnswer(one.maxPoint(), QVector3D(0.0, 0.0, 0.0))
    self.assertAnswer(other.maxPoint(), QVector3D(0.0, 0.0, 0.0))

  def test_set_view(self) -> None:
    """What 'setView' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QBoundingVolume::setView(QGeometryView *view)
    view = QGeometryView()
    one.setView(view)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    view2 = QGeometryView()
    other.setView(view2)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_set_min_point(self) -> None:
    """What 'setMinPoint' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QBoundingVolume::setMinPoint(const QVector3D &minPoint)
    one.setMinPoint(QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(one.minPoint(), QVector3D(1.5, -2.0, 0.5))
    other.setMinPoint(QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(other.minPoint(), QVector3D(0.25, 3.0, 1.0))

  def test_set_max_point(self) -> None:
    """What 'setMaxPoint' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QBoundingVolume::setMaxPoint(const QVector3D &maxPoint)
    one.setMaxPoint(QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(one.maxPoint(), QVector3D(1.5, -2.0, 0.5))
    other.setMaxPoint(QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(other.maxPoint(), QVector3D(0.25, 3.0, 1.0))

  def test_made(self) -> None:
    """What a new QBoundingVolume answers."""
    #  Qt3DCore::QBoundingVolume::QBoundingVolume(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QBoundingVolume(parent)
    parent2 = QNode()
    made = QBoundingVolume(parent2)
    made = QBoundingVolume()

  def test_view_changed(self) -> None:
    """What 'viewChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QBoundingVolume::viewChanged(QGeometryView *view)
    view = QGeometryView()
    self.assertEmits(one.viewChanged, (view,), (view,))
    view2 = QGeometryView()
    self.assertEmits(other.viewChanged, (view2,), (view2,))

  def test_implicit_min_point_changed(self) -> None:
    """What 'implicitMinPointChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QBoundingVolume::implicitMinPointChanged(const
    #      QVector3D &implicitMinPoint)
    self.assertEmits(
        one.implicitMinPointChanged,
        (QVector3D(1.5, -2.0, 0.5),),
        (QVector3D(1.5, -2.0, 0.5),))
    self.assertEmits(
        other.implicitMinPointChanged,
        (QVector3D(0.25, 3.0, 1.0),),
        (QVector3D(0.25, 3.0, 1.0),))

  def test_implicit_max_point_changed(self) -> None:
    """What 'implicitMaxPointChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QBoundingVolume::implicitMaxPointChanged(const
    #      QVector3D &implicitMaxPoint)
    self.assertEmits(
        one.implicitMaxPointChanged,
        (QVector3D(1.5, -2.0, 0.5),),
        (QVector3D(1.5, -2.0, 0.5),))
    self.assertEmits(
        other.implicitMaxPointChanged,
        (QVector3D(0.25, 3.0, 1.0),),
        (QVector3D(0.25, 3.0, 1.0),))

  def test_implicit_points_valid_changed(self) -> None:
    """What 'implicitPointsValidChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QBoundingVolume::implicitPointsValidChanged(bool
    #      implicitPointsValid)
    self.assertEmits(one.implicitPointsValidChanged, (True,), (True,))
    self.assertEmits(other.implicitPointsValidChanged, (False,), (False,))

  def test_min_point_changed(self) -> None:
    """What 'minPointChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QBoundingVolume::minPointChanged(QVector3D minPoint)
    self.assertEmits(
        one.minPointChanged,
        (QVector3D(1.5, -2.0, 0.5),),
        (QVector3D(1.5, -2.0, 0.5),))
    self.assertEmits(
        other.minPointChanged,
        (QVector3D(0.25, 3.0, 1.0),),
        (QVector3D(0.25, 3.0, 1.0),))

  def test_max_point_changed(self) -> None:
    """What 'maxPointChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QBoundingVolume::maxPointChanged(QVector3D maxPoint)
    self.assertEmits(
        one.maxPointChanged,
        (QVector3D(1.5, -2.0, 0.5),),
        (QVector3D(1.5, -2.0, 0.5),))
    self.assertEmits(
        other.maxPointChanged,
        (QVector3D(0.25, 3.0, 1.0),),
        (QVector3D(0.25, 3.0, 1.0),))
