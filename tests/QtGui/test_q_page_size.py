"""
TestQPageSize asks each function of QPageSize what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QRect, QRectF, QSize, QSizeF
from cutienator.QtGui import QGuiApplication, QPageSize

from tests.charon_test import CharonTest


class TestQPageSize(CharonTest):
  """The functions of QPageSize."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPageSize(
        QSizeF(2.5, 4.0),
        QPageSize.Unit.Point,
        'Hello World',
        QPageSize.SizeMatchPolicy.FuzzyOrientationMatch)
    self.other = QPageSize()

  def test_is_equivalent_to(self) -> None:
    """What 'isEquivalentTo' answers."""
    one, other = self.one, self.other
    #  bool QPageSize::isEquivalentTo(const QPageSize &other) const
    self.assertAnswer(one.isEquivalentTo(other), False)
    self.assertAnswer(other.isEquivalentTo(one), False)
    self.assertAnswer(one.isEquivalentTo(one), True)
    self.assertAnswer(
        other.isEquivalentTo(
            QPageSize(
                QSizeF(2.5, 4.0),
                QPageSize.Unit.Point,
                'Hello World',
                QPageSize.SizeMatchPolicy.FuzzyOrientationMatch)),
        False)

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QPageSize::isValid() const
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(other.isValid(), False)

  def test_key(self) -> None:
    """What 'key' answers."""
    one, other = self.one, self.other
    #  QString QPageSize::key() const
    self.assertAnswer(one.key(), 'Custom.2.5x4')
    self.assertAnswer(other.key(), '')
    #  QString QPageSize::key(PageSizeId pageSizeId)
    self.assertAnswer(QPageSize.key(QPageSize.PageSizeId.Legal), 'Legal')
    self.assertAnswer(
        QPageSize.key(QPageSize.PageSizeId.Envelope10), 'Env10')

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QPageSize::name() const
    self.assertAnswer(one.name(), 'Hello World')
    self.assertAnswer(other.name(), '')
    #  QString QPageSize::name(PageSizeId pageSizeId)
    self.assertAnswer(QPageSize.name(QPageSize.PageSizeId.Legal), 'Legal')
    self.assertAnswer(
        QPageSize.name(QPageSize.PageSizeId.Envelope10), 'Envelope US 10')

  def test_id(self) -> None:
    """What 'id' answers."""
    one, other = self.one, self.other
    #  PageSizeId QPageSize::id() const
    self.assertAnswer(one.id(), QPageSize.PageSizeId.Custom)
    self.assertAnswer(other.id(), QPageSize.PageSizeId.Custom)
    #  PageSizeId QPageSize::id(const QSize &pointSize, SizeMatchPolicy
    #      matchPolicy)
    self.assertAnswer(
        QPageSize.id(
            QSize(30, 20), QPageSize.SizeMatchPolicy.FuzzyOrientationMatch),
        QPageSize.PageSizeId.Custom)
    self.assertAnswer(
        QPageSize.id(QSize(7, 45), QPageSize.SizeMatchPolicy.ExactMatch),
        QPageSize.PageSizeId.Custom)
    self.assertAnswer(
        QPageSize.id(QSize(30, 20)), QPageSize.PageSizeId.Custom)
    #  PageSizeId QPageSize::id(const QSizeF &size, Unit units,
    #      SizeMatchPolicy matchPolicy)
    self.assertAnswer(
        QPageSize.id(
            QSizeF(2.5, 4.0),
            QPageSize.Unit.Point,
            QPageSize.SizeMatchPolicy.FuzzyOrientationMatch),
        QPageSize.PageSizeId.Custom)
    self.assertAnswer(
        QPageSize.id(
            QSizeF(6.25, 1.5),
            QPageSize.Unit.Cicero,
            QPageSize.SizeMatchPolicy.ExactMatch),
        QPageSize.PageSizeId.Custom)
    self.assertAnswer(
        QPageSize.id(QSizeF(2.5, 4.0), QPageSize.Unit.Point),
        QPageSize.PageSizeId.Custom)
    #  PageSizeId QPageSize::id(int windowsId)
    self.assertAnswer(QPageSize.id(2), QPageSize.PageSizeId.LetterSmall)
    self.assertAnswer(QPageSize.id(3), QPageSize.PageSizeId.Tabloid)

  def test_windows_id(self) -> None:
    """What 'windowsId' answers."""
    one, other = self.one, self.other
    #  int QPageSize::windowsId() const
    self.assertAnswer(one.windowsId(), 256)
    self.assertAnswer(other.windowsId(), 0)
    #  int QPageSize::windowsId(PageSizeId pageSizeId)
    self.assertAnswer(QPageSize.windowsId(QPageSize.PageSizeId.Legal), 5)
    self.assertAnswer(
        QPageSize.windowsId(QPageSize.PageSizeId.Envelope10), 20)

  def test_definition_size(self) -> None:
    """What 'definitionSize' answers."""
    one, other = self.one, self.other
    #  QSizeF QPageSize::definitionSize() const
    self.assertAnswer(one.definitionSize(), QSizeF(2.5, 4.0))
    self.assertAnswer(other.definitionSize(), QSizeF(-1.0, -1.0))
    #  QSizeF QPageSize::definitionSize(PageSizeId pageSizeId)
    self.assertAnswer(
        QPageSize.definitionSize(QPageSize.PageSizeId.Legal),
        QSizeF(8.5, 14.0))
    self.assertAnswer(
        QPageSize.definitionSize(QPageSize.PageSizeId.Envelope10),
        QSizeF(4.12, 9.5))

  def test_definition_units(self) -> None:
    """What 'definitionUnits' answers."""
    one, other = self.one, self.other
    #  Unit QPageSize::definitionUnits() const
    self.assertAnswer(one.definitionUnits(), QPageSize.Unit.Point)
    self.assertAnswer(other.definitionUnits(), QPageSize.Unit(-1))
    #  Unit QPageSize::definitionUnits(PageSizeId pageSizeId)
    self.assertAnswer(
        QPageSize.definitionUnits(QPageSize.PageSizeId.Legal),
        QPageSize.Unit.Inch)
    self.assertAnswer(
        QPageSize.definitionUnits(QPageSize.PageSizeId.Envelope10),
        QPageSize.Unit.Inch)

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other = self.one, self.other
    #  QSizeF QPageSize::size(Unit units) const
    self.assertAnswer(one.size(QPageSize.Unit.Point), QSizeF(2.5, 4.0))
    self.assertAnswer(other.size(QPageSize.Unit.Cicero), QSizeF(-1.0, -1.0))
    #  QSizeF QPageSize::size(PageSizeId pageSizeId, Unit units)
    self.assertAnswer(
        QPageSize.size(QPageSize.PageSizeId.Legal, QPageSize.Unit.Point),
        QSizeF(612.0, 1008.0))
    self.assertAnswer(
        QPageSize.size(
            QPageSize.PageSizeId.Envelope10, QPageSize.Unit.Cicero),
        QSizeF(23.22, 53.48))

  def test_size_points(self) -> None:
    """What 'sizePoints' answers."""
    one, other = self.one, self.other
    #  QSize QPageSize::sizePoints() const
    self.assertAnswer(one.sizePoints(), QSize(3, 4))
    self.assertAnswer(other.sizePoints(), QSize(-1, -1))
    #  QSize QPageSize::sizePoints(PageSizeId pageSizeId)
    self.assertAnswer(
        QPageSize.sizePoints(QPageSize.PageSizeId.Legal), QSize(612, 1008))
    self.assertAnswer(
        QPageSize.sizePoints(QPageSize.PageSizeId.Envelope10),
        QSize(297, 684))

  def test_size_pixels(self) -> None:
    """What 'sizePixels' answers."""
    one, other = self.one, self.other
    #  QSize QPageSize::sizePixels(int resolution) const
    self.assertAnswer(one.sizePixels(2), QSize(0, 0))
    self.assertAnswer(other.sizePixels(3), QSize(-1, -1))
    #  QSize QPageSize::sizePixels(PageSizeId pageSizeId, int resolution)
    self.assertAnswer(
        QPageSize.sizePixels(QPageSize.PageSizeId.Legal, 2), QSize(17, 28))
    self.assertAnswer(
        QPageSize.sizePixels(QPageSize.PageSizeId.Envelope10, 3),
        QSize(12, 28))

  def test_rect(self) -> None:
    """What 'rect' answers."""
    one, other = self.one, self.other
    #  QRectF QPageSize::rect(Unit units) const
    self.assertAnswer(
        one.rect(QPageSize.Unit.Point), QRectF(0.0, 0.0, 2.5, 4.0))
    self.assertAnswer(
        other.rect(QPageSize.Unit.Cicero), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_rect_points(self) -> None:
    """What 'rectPoints' answers."""
    one, other = self.one, self.other
    #  QRect QPageSize::rectPoints() const
    self.assertAnswer(one.rectPoints(), QRect(0, 0, 3, 4))
    self.assertAnswer(other.rectPoints(), QRect(0, 0, 0, 0))

  def test_rect_pixels(self) -> None:
    """What 'rectPixels' answers."""
    one, other = self.one, self.other
    #  QRect QPageSize::rectPixels(int resolution) const
    self.assertAnswer(one.rectPixels(2), QRect(0, 0, 0, 0))
    self.assertAnswer(other.rectPixels(3), QRect(0, 0, 0, 0))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QPageSize &lhs, const QPageSize &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QPageSize(
            QSizeF(2.5, 4.0),
            QPageSize.Unit.Point,
            'Hello World',
            QPageSize.SizeMatchPolicy.FuzzyOrientationMatch),
        False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QPageSize &lhs, const QPageSize &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QPageSize(
            QSizeF(2.5, 4.0),
            QPageSize.Unit.Point,
            'Hello World',
            QPageSize.SizeMatchPolicy.FuzzyOrientationMatch),
        True)

  def test_made(self) -> None:
    """What a new QPageSize answers."""
    one, other = self.one, self.other
    #  QPageSize::QPageSize()
    made = QPageSize()
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.key(), '')
    self.assertAnswer(made.name(), '')
    self.assertAnswer(made.windowsId(), 0)
    self.assertAnswer(made.definitionSize(), QSizeF(-1.0, -1.0))
    self.assertAnswer(made.definitionUnits(), QPageSize.Unit(-1))
    self.assertAnswer(made.sizePoints(), QSize(-1, -1))
    self.assertAnswer(made.rectPoints(), QRect(0, 0, 0, 0))
    #  QPageSize::QPageSize(PageSizeId pageSizeId)
    made = QPageSize(QPageSize.PageSizeId.Legal)
    self.assertAnswer(made.key(), 'Legal')
    self.assertAnswer(made.name(), 'Legal')
    self.assertAnswer(made.id(), QPageSize.PageSizeId.Legal)
    self.assertAnswer(made.windowsId(), 5)
    self.assertAnswer(made.definitionSize(), QSizeF(8.5, 14.0))
    self.assertAnswer(made.definitionUnits(), QPageSize.Unit.Inch)
    self.assertAnswer(made.sizePoints(), QSize(612, 1008))
    self.assertAnswer(made.rectPoints(), QRect(0, 0, 612, 1008))
    made = QPageSize(QPageSize.PageSizeId.Envelope10)
    self.assertAnswer(made.key(), 'Env10')
    self.assertAnswer(made.name(), 'Envelope US 10')
    self.assertAnswer(made.id(), QPageSize.PageSizeId.Comm10E)
    self.assertAnswer(made.windowsId(), 20)
    self.assertAnswer(made.definitionSize(), QSizeF(4.12, 9.5))
    self.assertAnswer(made.definitionUnits(), QPageSize.Unit.Inch)
    self.assertAnswer(made.sizePoints(), QSize(297, 684))
    self.assertAnswer(made.rectPoints(), QRect(0, 0, 297, 684))
    #  QPageSize::QPageSize(const QSize &pointSize, const QString &name,
    #      SizeMatchPolicy matchPolicy)
    made = QPageSize(
        QSize(30, 20),
        'Hello World',
        QPageSize.SizeMatchPolicy.FuzzyOrientationMatch)
    self.assertAnswer(made.key(), 'Custom.30x20')
    self.assertAnswer(made.definitionSize(), QSizeF(30.0, 20.0))
    self.assertAnswer(made.sizePoints(), QSize(30, 20))
    self.assertAnswer(made.rectPoints(), QRect(0, 0, 30, 20))
    made = QPageSize(
        QSize(7, 45), 'abcdefgh', QPageSize.SizeMatchPolicy.ExactMatch)
    self.assertAnswer(made.key(), 'Custom.7x45')
    self.assertAnswer(made.name(), 'abcdefgh')
    self.assertAnswer(made.definitionSize(), QSizeF(7.0, 45.0))
    self.assertAnswer(made.sizePoints(), QSize(7, 45))
    self.assertAnswer(made.rectPoints(), QRect(0, 0, 7, 45))
    made = QPageSize(QSize(30, 20))
    self.assertAnswer(made.key(), 'Custom.30x20')
    self.assertAnswer(made.name(), 'Custom (30pt x 20pt)')
    self.assertAnswer(made.definitionSize(), QSizeF(30.0, 20.0))
    self.assertAnswer(made.sizePoints(), QSize(30, 20))
    self.assertAnswer(made.rectPoints(), QRect(0, 0, 30, 20))
    made = QPageSize(QSize(30, 20), 'Hello World')
    self.assertAnswer(made.key(), 'Custom.30x20')
    self.assertAnswer(made.definitionSize(), QSizeF(30.0, 20.0))
    self.assertAnswer(made.sizePoints(), QSize(30, 20))
    self.assertAnswer(made.rectPoints(), QRect(0, 0, 30, 20))
    #  QPageSize::QPageSize(const QSizeF &size, Unit units, const QString
    #      &name, SizeMatchPolicy matchPolicy)
    made = QPageSize(
        QSizeF(2.5, 4.0),
        QPageSize.Unit.Point,
        'Hello World',
        QPageSize.SizeMatchPolicy.FuzzyOrientationMatch)
    made = QPageSize(
        QSizeF(6.25, 1.5),
        QPageSize.Unit.Cicero,
        'abcdefgh',
        QPageSize.SizeMatchPolicy.ExactMatch)
    self.assertAnswer(made.key(), 'Custom.6.25x1.5CC')
    self.assertAnswer(made.name(), 'abcdefgh')
    self.assertAnswer(made.definitionSize(), QSizeF(6.25, 1.5))
    self.assertAnswer(made.definitionUnits(), QPageSize.Unit.Cicero)
    self.assertAnswer(made.sizePoints(), QSize(80, 19))
    self.assertAnswer(made.rectPoints(), QRect(0, 0, 80, 19))
    made = QPageSize(QSizeF(2.5, 4.0), QPageSize.Unit.Point)
    self.assertAnswer(made.name(), 'Custom (2.5pt x 4pt)')
    made = QPageSize(QSizeF(2.5, 4.0), QPageSize.Unit.Point, 'Hello World')
    #  QPageSize::QPageSize(const QPageSize &other)
    made = QPageSize(other)
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.key(), '')
    self.assertAnswer(made.name(), '')
    self.assertAnswer(made.windowsId(), 0)
    self.assertAnswer(made.definitionSize(), QSizeF(-1.0, -1.0))
    self.assertAnswer(made.definitionUnits(), QPageSize.Unit(-1))
    self.assertAnswer(made.sizePoints(), QSize(-1, -1))
    self.assertAnswer(made.rectPoints(), QRect(0, 0, 0, 0))
    made = QPageSize(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QPageSize::swap(QPageSize &other)
    one.swap(other)
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(one.key(), '')
    self.assertAnswer(one.name(), '')
    self.assertAnswer(one.windowsId(), 0)
    self.assertAnswer(one.definitionSize(), QSizeF(-1.0, -1.0))
    self.assertAnswer(one.definitionUnits(), QPageSize.Unit(-1))
    self.assertAnswer(one.sizePoints(), QSize(-1, -1))
    self.assertAnswer(one.rectPoints(), QRect(0, 0, 0, 0))
    other.swap(one)
