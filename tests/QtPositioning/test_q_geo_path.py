"""
TestQGeoPath asks each function of QGeoPath what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QList, QVariant
from cutienator.QtPositioning import QGeoCoordinate, QGeoPath, QGeoShape

from tests.charon_test import CharonTest


class TestQGeoPath(CharonTest):
  """The functions of QGeoPath."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGeoPath()
    self.other = QGeoPath()

  def test_path(self) -> None:
    """What 'path' answers."""
    one, other = self.one, self.other
    #  const QList<QGeoCoordinate> &QGeoPath::path() const
    self.assertAnswer(one.path(), QList[QGeoCoordinate]([]))
    self.assertAnswer(other.path(), QList[QGeoCoordinate]([]))

  def test_variant_path(self) -> None:
    """What 'variantPath' answers."""
    one, other = self.one, self.other
    #  QVariantList QGeoPath::variantPath() const
    self.assertAnswer(one.variantPath(), QList[QVariant]([]))
    self.assertAnswer(other.variantPath(), QList[QVariant]([]))

  def test_width(self) -> None:
    """What 'width' answers."""
    one, other = self.one, self.other
    #  qreal QGeoPath::width() const
    self.assertAnswer(one.width(), 0.0)
    self.assertAnswer(other.width(), 0.0)

  def test_translated(self) -> None:
    """What 'translated' answers."""
    one, other = self.one, self.other
    #  QGeoPath QGeoPath::translated(double degreesLatitude, double
    #      degreesLongitude) const
    given = one.translated(1.5, 0.25)
    self.assertIs(type(given), QGeoPath)
    given = other.translated(0.25, 3.0)
    self.assertIs(type(given), QGeoPath)

  def test_length(self) -> None:
    """What 'length' answers."""
    one, other = self.one, self.other
    #  double QGeoPath::length(qsizetype indexFrom, qsizetype indexTo) const
    self.assertAnswer(one.length(2, 3), 0.0)
    self.assertAnswer(other.length(3, 5), 0.0)
    self.assertAnswer(one.length(), 0.0)
    self.assertAnswer(one.length(2), 0.0)

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other = self.one, self.other
    #  qsizetype QGeoPath::size() const
    self.assertAnswer(one.size(), 0)
    self.assertAnswer(other.size(), 0)

  def test_coordinate_at(self) -> None:
    """What 'coordinateAt' answers."""
    one, other = self.one, self.other
    #  QGeoCoordinate QGeoPath::coordinateAt(qsizetype index) const
    self.assertAnswer(one.coordinateAt(2), QGeoCoordinate())
    self.assertAnswer(other.coordinateAt(3), QGeoCoordinate())

  def test_contains_coordinate(self) -> None:
    """What 'containsCoordinate' answers."""
    one, other = self.one, self.other
    #  bool QGeoPath::containsCoordinate(const QGeoCoordinate &coordinate)
    #      const
    self.assertAnswer(
        one.containsCoordinate(QGeoCoordinate(1.5, 0.25, 3.0)), False)
    self.assertAnswer(other.containsCoordinate(QGeoCoordinate()), False)
    self.assertAnswer(
        one.containsCoordinate(QGeoCoordinate(1.5, 0.25, 3.0)), False)
    self.assertAnswer(other.containsCoordinate(QGeoCoordinate()), False)

  def test_to_string(self) -> None:
    """What 'toString' answers."""
    one, other = self.one, self.other
    #  QString QGeoPath::toString() const
    self.assertAnswer(one.toString(), 'QGeoPath([  ])')
    self.assertAnswer(other.toString(), 'QGeoPath([  ])')

  def test_set_path(self) -> None:
    """What 'setPath' answers."""
    one, other = self.one, self.other
    #  void QGeoPath::setPath(const QList<QGeoCoordinate> &path)
    one.setPath(
        QList[QGeoCoordinate](
            [
                QGeoCoordinate(1.5, 0.25, 3.0),
                QGeoCoordinate(),
                QGeoCoordinate(1.5, 0.25, 3.0)]))
    other.setPath(
        QList[QGeoCoordinate](
            [
                QGeoCoordinate(),
                QGeoCoordinate(1.5, 0.25, 3.0),
                QGeoCoordinate()]))

  def test_set_variant_path(self) -> None:
    """What 'setVariantPath' answers."""
    one, other = self.one, self.other
    #  void QGeoPath::setVariantPath(const QVariantList &path)
    one.setVariantPath(
        QList[QVariant](
            [
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12')]))
    other.setVariantPath(
        QList[QVariant](
            [
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5)]))

  def test_set_width(self) -> None:
    """What 'setWidth' answers."""
    one, other = self.one, self.other
    #  void QGeoPath::setWidth(const qreal &width)
    one.setWidth(1.5)
    self.assertAnswer(one.width(), 1.5)
    other.setWidth(0.25)
    self.assertAnswer(other.width(), 0.25)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDataStream &operator<<(QDataStream &stream, const QGeoPath &path)
    self.assertAnswer(
        self.written(one),
        QByteArray(
            b'\x00\x00\x00\x03\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00'))
    self.assertAnswer(
        self.written(other),
        QByteArray(
            b'\x00\x00\x00\x03\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00'))

  def test_made(self) -> None:
    """What a new QGeoPath answers."""
    one, other = self.one, self.other
    #  QGeoPath::QGeoPath()
    made = QGeoPath()
    #  QGeoPath::QGeoPath(const QList<QGeoCoordinate> &path, const qreal
    #      &width)
    made = QGeoPath(
        QList[QGeoCoordinate](
            [
                QGeoCoordinate(1.5, 0.25, 3.0),
                QGeoCoordinate(),
                QGeoCoordinate(1.5, 0.25, 3.0)]),
        1.5)
    self.assertAnswer(made.width(), 1.5)
    made = QGeoPath(
        QList[QGeoCoordinate](
            [
                QGeoCoordinate(),
                QGeoCoordinate(1.5, 0.25, 3.0),
                QGeoCoordinate()]),
        0.25)
    self.assertAnswer(made.width(), 0.25)
    made = QGeoPath(
        QList[QGeoCoordinate](
            [
                QGeoCoordinate(1.5, 0.25, 3.0),
                QGeoCoordinate(),
                QGeoCoordinate(1.5, 0.25, 3.0)]))
    #  QGeoPath::QGeoPath(const QGeoPath &other)
    made = QGeoPath(other)
    made = QGeoPath(one)
    #  QGeoPath::QGeoPath(const QGeoShape &other)
    made = QGeoPath(QGeoShape())
    made = QGeoPath(QGeoShape())

  def test_clear_path(self) -> None:
    """What 'clearPath' answers."""
    one, other = self.one, self.other
    #  void QGeoPath::clearPath()
    one.clearPath()
    other.clearPath()

  def test_translate(self) -> None:
    """What 'translate' answers."""
    one, other = self.one, self.other
    #  void QGeoPath::translate(double degreesLatitude, double
    #      degreesLongitude)
    one.translate(1.5, 0.25)
    other.translate(0.25, 3.0)

  def test_add_coordinate(self) -> None:
    """What 'addCoordinate' answers."""
    one, other = self.one, self.other
    #  void QGeoPath::addCoordinate(const QGeoCoordinate &coordinate)
    one.addCoordinate(QGeoCoordinate(1.5, 0.25, 3.0))
    self.assertAnswer(
        one.path(), QList[QGeoCoordinate]([QGeoCoordinate(1.5, 0.25, 3.0)]))
    self.assertAnswer(one.size(), 1)
    self.assertAnswer(
        one.toString(), 'QGeoPath([ 1° 30\' 0.0" N, 0° 15\' 0.0" E, 3m, ])')
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.center(), QGeoCoordinate(1.5, 0.25))
    other.addCoordinate(QGeoCoordinate())

  def test_insert_coordinate(self) -> None:
    """What 'insertCoordinate' answers."""
    one, other = self.one, self.other
    #  void QGeoPath::insertCoordinate(qsizetype index, const QGeoCoordinate
    #      &coordinate)
    one.insertCoordinate(2, QGeoCoordinate(1.5, 0.25, 3.0))
    other.insertCoordinate(3, QGeoCoordinate())

  def test_replace_coordinate(self) -> None:
    """What 'replaceCoordinate' answers."""
    one, other = self.one, self.other
    #  void QGeoPath::replaceCoordinate(qsizetype index, const QGeoCoordinate
    #      &coordinate)
    one.replaceCoordinate(2, QGeoCoordinate(1.5, 0.25, 3.0))
    other.replaceCoordinate(3, QGeoCoordinate())

  def test_remove_coordinate(self) -> None:
    """What 'removeCoordinate' answers."""
    one, other = self.one, self.other
    #  void QGeoPath::removeCoordinate(const QGeoCoordinate &coordinate)
    one.removeCoordinate(QGeoCoordinate(1.5, 0.25, 3.0))
    other.removeCoordinate(QGeoCoordinate())
    #  void QGeoPath::removeCoordinate(qsizetype index)
    one.removeCoordinate(2)
    other.removeCoordinate(3)
