"""
TestQSSGBounds3 asks each function of QSSGBounds3 what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import Qt
from cutienator.QtGui import QGuiApplication, QMatrix3x3, QMatrix4x4
from cutienator.QtGui import QVector3D
from cutienator.QtQuick3DUtils import QSSGBounds3

from tests.charon_test import CharonTest


class TestQSSGBounds3(CharonTest):
  """The functions of QSSGBounds3."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSSGBounds3(
        QVector3D(1.5, -2.0, 0.5), QVector3D(0.25, 3.0, 1.0))
    self.other = QSSGBounds3()

  def test_center_extents(self) -> None:
    """What 'centerExtents' answers."""
    #  static QSSGBounds3 QSSGBounds3::centerExtents(const QVector3D &center,
    #      const QVector3D &extent)
    given = QSSGBounds3.centerExtents(
        QVector3D(1.5, -2.0, 0.5), QVector3D(0.25, 3.0, 1.0))
    self.assertIs(type(given), QSSGBounds3)
    self.assertAnswer(given.isEmpty(), False)
    self.assertAnswer(given.center(), QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(given.extents(), QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(given.dimensions(), QVector3D(0.5, 6.0, 2.0))
    given = QSSGBounds3.centerExtents(
        QVector3D(0.25, 3.0, 1.0), QVector3D(4.0, 0.5, -1.5))
    self.assertIs(type(given), QSSGBounds3)
    self.assertAnswer(given.center(), QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(given.extents(), QVector3D(4.0, 0.5, -1.5))
    self.assertAnswer(given.dimensions(), QVector3D(8.0, 1.0, -3.0))

  def test_transform(self) -> None:
    """What 'transform' answers."""
    one, other = self.one, self.other
    #  static QSSGBounds3 QSSGBounds3::transform(const QMatrix3x3 &matrix,
    #      const QSSGBounds3 &bounds)
    given = QSSGBounds3.transform(QMatrix3x3(Qt.Initialization(3)), other)
    self.assertIs(type(given), QSSGBounds3)
    given = QSSGBounds3.transform(QMatrix3x3(), one)
    self.assertIs(type(given), QSSGBounds3)
    self.assertAnswer(given.center(), QVector3D(0.875, 0.5, 0.75))
    self.assertAnswer(given.extents(), QVector3D(-0.625, 2.5, 0.25))
    self.assertAnswer(given.dimensions(), QVector3D(-1.25, 5.0, 0.5))
    #  void QSSGBounds3::transform(const QMatrix4x4 &inMatrix)
    one.transform(
        QMatrix4x4(
            1.0,
            0.5,
            0.0,
            2.0,
            0.0,
            2.0,
            0.25,
            1.0,
            0.0,
            0.0,
            1.5,
            3.0,
            0.0,
            0.0,
            0.0,
            1.0))
    other.transform(
        QMatrix4x4(
            0.5,
            0.0,
            1.0,
            0.0,
            0.0,
            1.0,
            0.0,
            -2.0,
            -1.0,
            0.0,
            0.5,
            4.0,
            0.0,
            0.0,
            0.0,
            1.0))

  def test_set_empty(self) -> None:
    """What 'setEmpty' answers."""
    one, other = self.one, self.other
    #  void QSSGBounds3::setEmpty()
    one.setEmpty()
    self.assertAnswer(one.center(), QVector3D(0.0, 0.0, 0.0))
    self.assertAnswer(
        one.extents(),
        QVector3D(float('-inf'), float('-inf'), float('-inf')))
    self.assertAnswer(
        one.dimensions(),
        QVector3D(float('-inf'), float('-inf'), float('-inf')))
    other.setEmpty()

  def test_set_infinite(self) -> None:
    """What 'setInfinite' answers."""
    one, other = self.one, self.other
    #  void QSSGBounds3::setInfinite()
    one.setInfinite()
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.center(), QVector3D(0.0, 0.0, 0.0))
    self.assertAnswer(
        one.extents(), QVector3D(float('inf'), float('inf'), float('inf')))
    self.assertAnswer(
        one.dimensions(),
        QVector3D(float('inf'), float('inf'), float('inf')))
    other.setInfinite()
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(
        other.extents(), QVector3D(float('inf'), float('inf'), float('inf')))
    self.assertAnswer(
        other.dimensions(),
        QVector3D(float('inf'), float('inf'), float('inf')))

  def test_made(self) -> None:
    """What a new QSSGBounds3 answers."""
    one, other = self.one, self.other
    #  QSSGBounds3::QSSGBounds3()
    made = QSSGBounds3()
    self.assertAnswer(made.center(), QVector3D(0.0, 0.0, 0.0))
    self.assertAnswer(
        made.extents(),
        QVector3D(float('-inf'), float('-inf'), float('-inf')))
    self.assertAnswer(
        made.dimensions(),
        QVector3D(float('-inf'), float('-inf'), float('-inf')))
    #  QSSGBounds3::QSSGBounds3(const QVector3D &minimum, const QVector3D
    #      &maximum)
    made = QSSGBounds3(QVector3D(1.5, -2.0, 0.5), QVector3D(0.25, 3.0, 1.0))
    made = QSSGBounds3(QVector3D(0.25, 3.0, 1.0), QVector3D(4.0, 0.5, -1.5))
    self.assertAnswer(made.center(), QVector3D(2.125, 1.75, -0.25))
    self.assertAnswer(made.extents(), QVector3D(1.875, -1.25, -1.25))
    self.assertAnswer(made.dimensions(), QVector3D(3.75, -2.5, -2.5))
    #  QSSGBounds3::QSSGBounds3(const QSSGBounds3 &other)
    made = QSSGBounds3(other)
    self.assertAnswer(made.center(), QVector3D(0.0, 0.0, 0.0))
    self.assertAnswer(
        made.extents(),
        QVector3D(float('-inf'), float('-inf'), float('-inf')))
    self.assertAnswer(
        made.dimensions(),
        QVector3D(float('-inf'), float('-inf'), float('-inf')))
    made = QSSGBounds3(one)

  def test_include(self) -> None:
    """What 'include' answers."""
    one, other = self.one, self.other
    #  void QSSGBounds3::include(const QVector3D &v)
    one.include(QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.center(), QVector3D(1.5, 0.5, 0.75))
    self.assertAnswer(one.extents(), QVector3D(0.0, 2.5, 0.25))
    self.assertAnswer(one.dimensions(), QVector3D(0.0, 5.0, 0.5))
    other.include(QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(other.center(), QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(other.extents(), QVector3D(0.0, 0.0, 0.0))
    self.assertAnswer(other.dimensions(), QVector3D(0.0, 0.0, 0.0))
    #  void QSSGBounds3::include(const QSSGBounds3 &b)
    one.include(other)
    self.assertAnswer(one.center(), QVector3D(0.875, 0.5, 0.75))
    self.assertAnswer(one.extents(), QVector3D(0.625, 2.5, 0.25))
    self.assertAnswer(one.dimensions(), QVector3D(1.25, 5.0, 0.5))
    other.include(one)
    self.assertAnswer(other.center(), QVector3D(0.875, 0.5, 0.75))
    self.assertAnswer(other.extents(), QVector3D(0.625, 2.5, 0.25))
    self.assertAnswer(other.dimensions(), QVector3D(1.25, 5.0, 0.5))

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QSSGBounds3::isEmpty() const
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(other.isEmpty(), True)

  def test_is_finite(self) -> None:
    """What 'isFinite' answers."""
    one, other = self.one, self.other
    #  bool QSSGBounds3::isFinite() const
    self.assertAnswer(one.isFinite(), True)
    self.assertAnswer(other.isFinite(), True)

  def test_intersects(self) -> None:
    """What 'intersects' answers."""
    one, other = self.one, self.other
    #  bool QSSGBounds3::intersects(const QSSGBounds3 &b) const
    self.assertAnswer(one.intersects(other), False)
    self.assertAnswer(other.intersects(one), False)
    self.assertAnswer(one.intersects(one), False)
    self.assertAnswer(
        other.intersects(
            QSSGBounds3(
                QVector3D(1.5, -2.0, 0.5), QVector3D(0.25, 3.0, 1.0))),
        False)

  def test_intersects1_d(self) -> None:
    """What 'intersects1D' answers."""
    one, other = self.one, self.other
    #  bool QSSGBounds3::intersects1D(const QSSGBounds3 &a, quint32 axis)
    #      const
    self.assertAnswer(one.intersects1D(other, 2), False)

  def test_contains(self) -> None:
    """What 'contains' answers."""
    one, other = self.one, self.other
    #  bool QSSGBounds3::contains(const QVector3D &v) const
    self.assertAnswer(one.contains(QVector3D(1.5, -2.0, 0.5)), False)
    self.assertAnswer(other.contains(QVector3D(0.25, 3.0, 1.0)), False)
    self.assertAnswer(one.contains(QVector3D(4.0, 0.5, -1.5)), False)
    self.assertAnswer(other.contains(QVector3D(1.5, -2.0, 0.5)), False)

  def test_is_inside(self) -> None:
    """What 'isInside' answers."""
    one, other = self.one, self.other
    #  bool QSSGBounds3::isInside(const QSSGBounds3 &box) const
    self.assertAnswer(one.isInside(other), False)
    self.assertAnswer(other.isInside(one), True)
    self.assertAnswer(one.isInside(one), True)
    self.assertAnswer(
        other.isInside(
            QSSGBounds3(
                QVector3D(1.5, -2.0, 0.5), QVector3D(0.25, 3.0, 1.0))),
        True)

  def test_center(self) -> None:
    """What 'center' answers."""
    one, other = self.one, self.other
    #  QVector3D QSSGBounds3::center() const
    self.assertAnswer(one.center(), QVector3D(0.875, 0.5, 0.75))
    self.assertAnswer(other.center(), QVector3D(0.0, 0.0, 0.0))
    #  float QSSGBounds3::center(quint32 axis) const
    self.assertAnswer(one.center(2), 0.75)

  def test_extents(self) -> None:
    """What 'extents' answers."""
    one, other = self.one, self.other
    #  QVector3D QSSGBounds3::extents() const
    self.assertAnswer(one.extents(), QVector3D(-0.625, 2.5, 0.25))
    self.assertAnswer(
        other.extents(),
        QVector3D(float('-inf'), float('-inf'), float('-inf')))
    #  float QSSGBounds3::extents(quint32 axis) const
    self.assertAnswer(one.extents(2), 0.25)

  def test_dimensions(self) -> None:
    """What 'dimensions' answers."""
    one, other = self.one, self.other
    #  QVector3D QSSGBounds3::dimensions() const
    self.assertAnswer(one.dimensions(), QVector3D(-1.25, 5.0, 0.5))
    self.assertAnswer(
        other.dimensions(),
        QVector3D(float('-inf'), float('-inf'), float('-inf')))

  def test_scale(self) -> None:
    """What 'scale' answers."""
    one, other = self.one, self.other
    #  void QSSGBounds3::scale(float scale)
    one.scale(1.5)
    self.assertAnswer(one.extents(), QVector3D(-0.9375, 3.75, 0.375))
    self.assertAnswer(one.dimensions(), QVector3D(-1.875, 7.5, 0.75))
    other.scale(0.25)
    self.assertAnswer(other.isFinite(), False)

  def test_fatten(self) -> None:
    """What 'fatten' answers."""
    one, other = self.one, self.other
    #  void QSSGBounds3::fatten(double distance)
    one.fatten(1.5)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.extents(), QVector3D(0.875, 4.0, 1.75))
    self.assertAnswer(one.dimensions(), QVector3D(1.75, 8.0, 3.5))
    other.fatten(0.25)

  def test_get_support(self) -> None:
    """What 'getSupport' answers."""
    one, other = self.one, self.other
    #  QVector3D QSSGBounds3::getSupport(const QVector3D &direction) const
    self.assertAnswer(
        one.getSupport(QVector3D(1.5, -2.0, 0.5)),
        QVector3D(0.25, -2.0, 1.0))
    self.assertAnswer(
        other.getSupport(QVector3D(0.25, 3.0, 1.0)),
        QVector3D(float('-inf'), float('-inf'), float('-inf')))
