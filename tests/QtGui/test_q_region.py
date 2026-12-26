"""
TestQRegion asks each function of QRegion what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QPoint, QRect
from cutienator.QtGui import QBitmap, QGuiApplication, QRegion

from tests.charon_test import CharonTest


class TestQRegion(CharonTest):
  """The functions of QRegion."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRegion(QRect(2, 3, 40, 30))
    self.other = QRegion(QRect(-5, 10, 25, 15))
    self.empty = QRegion()

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QRegion::isEmpty() const
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(empty.isEmpty(), True)

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QRegion::isNull() const
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(other.isNull(), False)
    self.assertAnswer(empty.isNull(), True)

  def test_begin(self) -> None:
    """What 'begin' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  const_iterator QRegion::begin() const
    self.assertIsNotNone(one.begin())
    self.assertIsNotNone(other.begin())
    self.assertIsNone(empty.begin())

  def test_cbegin(self) -> None:
    """What 'cbegin' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  const_iterator QRegion::cbegin() const
    self.assertIsNotNone(one.cbegin())
    self.assertIsNotNone(other.cbegin())
    self.assertIsNone(empty.cbegin())

  def test_contains(self) -> None:
    """What 'contains' answers."""
    one, other = self.one, self.other
    #  bool QRegion::contains(const QPoint &p) const
    self.assertAnswer(one.contains(QPoint(3, -4)), False)
    self.assertAnswer(other.contains(QPoint(-7, 5)), False)
    self.assertAnswer(one.contains(QPoint(12, 9)), True)
    self.assertAnswer(other.contains(QPoint(3, -4)), False)
    #  bool QRegion::contains(const QRect &r) const
    self.assertAnswer(one.contains(QRect(2, 3, 40, 30)), True)
    self.assertAnswer(other.contains(QRect(-5, 10, 25, 15)), True)
    self.assertAnswer(one.contains(QRect(20, 8, 12, 60)), True)
    self.assertAnswer(other.contains(QRect(2, 3, 40, 30)), True)

  def test_translated(self) -> None:
    """What 'translated' answers."""
    one, other = self.one, self.other
    #  QRegion QRegion::translated(int dx, int dy) const
    self.assertAnswer(one.translated(2, 3), QRegion(QRect(4, 6, 40, 30)))
    self.assertAnswer(other.translated(3, 5), QRegion(QRect(-2, 15, 25, 15)))
    #  QRegion QRegion::translated(const QPoint &p) const
    self.assertAnswer(
        one.translated(QPoint(3, -4)), QRegion(QRect(5, -1, 40, 30)))
    self.assertAnswer(
        other.translated(QPoint(-7, 5)), QRegion(QRect(-12, 15, 25, 15)))

  def test_united(self) -> None:
    """What 'united' answers."""
    one, other = self.one, self.other
    #  QRegion QRegion::united(const QRect &r) const
    self.assertAnswer(
        one.united(QRect(2, 3, 40, 30)), QRegion(QRect(2, 3, 40, 30)))
    self.assertAnswer(
        other.united(QRect(-5, 10, 25, 15)), QRegion(QRect(-5, 10, 25, 15)))

  def test_intersected(self) -> None:
    """What 'intersected' answers."""
    one, other = self.one, self.other
    #  QRegion QRegion::intersected(const QRegion &r) const
    self.assertAnswer(one.intersected(other), QRegion(QRect(2, 10, 18, 15)))
    self.assertAnswer(other.intersected(one), QRegion(QRect(2, 10, 18, 15)))
    #  QRegion QRegion::intersected(const QRect &r) const
    self.assertAnswer(
        one.intersected(QRect(2, 3, 40, 30)), QRegion(QRect(2, 3, 40, 30)))
    self.assertAnswer(
        other.intersected(QRect(-5, 10, 25, 15)),
        QRegion(QRect(-5, 10, 25, 15)))

  def test_subtracted(self) -> None:
    """What 'subtracted' answers."""
    one, other = self.one, self.other
    #  QRegion QRegion::subtracted(const QRegion &r) const
    self.assertAnswer(other.subtracted(one), QRegion(QRect(-5, 10, 7, 15)))

  def test_intersects(self) -> None:
    """What 'intersects' answers."""
    one, other = self.one, self.other
    #  bool QRegion::intersects(const QRegion &r) const
    self.assertAnswer(one.intersects(other), True)
    self.assertAnswer(other.intersects(one), True)
    self.assertAnswer(one.intersects(one), True)
    self.assertAnswer(other.intersects(QRegion(QRect(2, 3, 40, 30))), True)
    #  bool QRegion::intersects(const QRect &r) const
    self.assertAnswer(one.intersects(QRect(2, 3, 40, 30)), True)
    self.assertAnswer(other.intersects(QRect(-5, 10, 25, 15)), True)
    self.assertAnswer(one.intersects(QRect(20, 8, 12, 60)), True)
    self.assertAnswer(other.intersects(QRect(2, 3, 40, 30)), True)

  def test_bounding_rect(self) -> None:
    """What 'boundingRect' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QRect QRegion::boundingRect() const
    self.assertAnswer(one.boundingRect(), QRect(2, 3, 40, 30))
    self.assertAnswer(other.boundingRect(), QRect(-5, 10, 25, 15))
    self.assertAnswer(empty.boundingRect(), QRect(0, 0, 0, 0))

  def test_rect_count(self) -> None:
    """What 'rectCount' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QRegion::rectCount() const
    self.assertAnswer(one.rectCount(), 1)
    self.assertAnswer(other.rectCount(), 1)
    self.assertAnswer(empty.rectCount(), 0)

  def test_add(self) -> None:
    """What 'operator+' answers."""
    one, other = self.one, self.other
    #  QRegion QRegion::operator+(const QRect &r) const
    self.assertAnswer(
        one + QRect(2, 3, 40, 30), QRegion(QRect(2, 3, 40, 30)))
    self.assertAnswer(
        other + QRect(-5, 10, 25, 15), QRegion(QRect(-5, 10, 25, 15)))

  def test_and(self) -> None:
    """What 'operator&' answers."""
    one, other = self.one, self.other
    #  QRegion QRegion::operator&(const QRegion &r) const
    self.assertAnswer(one & other, QRegion(QRect(2, 10, 18, 15)))
    self.assertAnswer(other & one, QRegion(QRect(2, 10, 18, 15)))
    #  QRegion QRegion::operator&(const QRect &r) const
    self.assertAnswer(
        one & QRect(2, 3, 40, 30), QRegion(QRect(2, 3, 40, 30)))
    self.assertAnswer(
        other & QRect(-5, 10, 25, 15), QRegion(QRect(-5, 10, 25, 15)))

  def test_sub(self) -> None:
    """What 'operator-' answers."""
    one, other = self.one, self.other
    #  QRegion QRegion::operator-(const QRegion &r) const
    self.assertAnswer(other - one, QRegion(QRect(-5, 10, 7, 15)))

  def test_ior(self) -> None:
    """What 'operator|=' answers."""
    one, other = self.one, self.other
    #  QRegion &QRegion::operator|=(const QRegion &r)
    one |= other
    other |= one

  def test_iadd(self) -> None:
    """What 'operator+=' answers."""
    one, other = self.one, self.other
    #  QRegion &QRegion::operator+=(const QRegion &r)
    one += other
    other += one
    #  QRegion &QRegion::operator+=(const QRect &r)
    one += QRect(2, 3, 40, 30)
    other += QRect(-5, 10, 25, 15)

  def test_iand(self) -> None:
    """What 'operator&=' answers."""
    one, other = self.one, self.other
    #  QRegion &QRegion::operator&=(const QRegion &r)
    one &= other
    self.assertAnswer(one, QRegion(QRect(2, 10, 18, 15)))
    other &= one
    self.assertAnswer(other, QRegion(QRect(2, 10, 18, 15)))
    #  QRegion &QRegion::operator&=(const QRect &r)
    one &= QRect(2, 3, 40, 30)
    self.assertAnswer(one, QRegion(QRect(2, 10, 18, 15)))
    other &= QRect(-5, 10, 25, 15)
    self.assertAnswer(other, QRegion(QRect(2, 10, 18, 15)))

  def test_isub(self) -> None:
    """What 'operator-=' answers."""
    one, other = self.one, self.other
    #  QRegion &QRegion::operator-=(const QRegion &r)
    one -= other
    other -= one
    self.assertAnswer(other, QRegion(QRect(-5, 10, 25, 15)))

  def test_ixor(self) -> None:
    """What 'operator^=' answers."""
    one, other = self.one, self.other
    #  QRegion &QRegion::operator^=(const QRegion &r)
    one ^= other
    other ^= one
    self.assertAnswer(other, QRegion(QRect(2, 3, 40, 30)))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QRegion::operator==(const QRegion &r) const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QRegion(QRect(2, 3, 40, 30)), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QRegion::operator!=(const QRegion &r) const
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QRegion(QRect(2, 3, 40, 30)), True)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDataStream &operator<<(QDataStream &a0, const QRegion &a1)
    self.assertAnswer(
        self.written(one),
        QByteArray(
            b'\x00\x00\x00\x18\x00\x00\x00\n\x00\x00\x00\x01\x00\x00\x00'
            b'\x02\x00\x00\x00\x03\x00\x00\x00)\x00\x00\x00 '))
    self.assertAnswer(
        self.written(other),
        QByteArray(
            b'\x00\x00\x00\x18\x00\x00\x00\n\x00\x00\x00\x01\xff\xff\xff'
            b'\xfb\x00\x00\x00\n\x00\x00\x00\x13\x00\x00\x00\x18'))

  def test_made(self) -> None:
    """What a new QRegion answers."""
    #  QRegion::QRegion()
    self.assertAnswer(QRegion(), QRegion())
    #  QRegion::QRegion(int x, int y, int w, int h, RegionType t)
    self.assertAnswer(QRegion(2, 3, 5, 7), QRegion(QRect(2, 3, 5, 7)))
    #  QRegion::QRegion(const QRect &r, RegionType t)
    self.assertAnswer(
        QRegion(QRect(2, 3, 40, 30)), QRegion(QRect(2, 3, 40, 30)))
    #  QRegion::QRegion(const QRegion &region)
    self.assertAnswer(
        QRegion(QRegion(QRect(-5, 10, 25, 15))),
        QRegion(QRect(-5, 10, 25, 15)))
    self.assertAnswer(
        QRegion(QRegion(QRect(2, 3, 40, 30))), QRegion(QRect(2, 3, 40, 30)))
    #  QRegion::QRegion(const QBitmap &bitmap)
    self.assertAnswer(QRegion(QBitmap()), QRegion())

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QRegion::swap(QRegion &other)
    given = QRegion(QRect(2, 3, 40, 30))
    one.swap(given)
    self.assertAnswer(one, QRegion(QRect(2, 3, 40, 30)))
    self.assertAnswer(given, QRegion(QRect(2, 3, 40, 30)))
    given = QRegion(QRect(-5, 10, 25, 15))
    other.swap(given)
    self.assertAnswer(other, QRegion(QRect(-5, 10, 25, 15)))
    self.assertAnswer(given, QRegion(QRect(-5, 10, 25, 15)))

  def test_translate(self) -> None:
    """What 'translate' answers."""
    one, other = self.one, self.other
    #  void QRegion::translate(int dx, int dy)
    one.translate(2, 3)
    self.assertAnswer(one, QRegion(QRect(4, 6, 40, 30)))
    other.translate(3, 5)
    self.assertAnswer(other, QRegion(QRect(-2, 15, 25, 15)))
    #  void QRegion::translate(const QPoint &p)
    one.translate(QPoint(3, -4))
    self.assertAnswer(one, QRegion(QRect(7, 2, 40, 30)))
    other.translate(QPoint(-7, 5))
    self.assertAnswer(other, QRegion(QRect(-9, 20, 25, 15)))

  def test_rects(self) -> None:
    """What 'rects' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QSpan<const QRect> QRegion::rects() const, one rectangle at a time
    one.rects()
    self.assertAnswer(one, QRegion(QRect(2, 3, 40, 30)))
    other.rects()
    self.assertAnswer(other, QRegion(QRect(-5, 10, 25, 15)))
    empty.rects()
    self.assertAnswer(empty, QRegion())
