"""
TestQPen asks each function of QPen what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QList, Qt
from cutienator.QtGui import QBrush, QColor, QGuiApplication, QPen

from tests.charon_test import CharonTest


class TestQPen(CharonTest):
  """The functions of QPen."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPen(QBrush(QColor(12, 34, 56)), 2.5)
    self.other = QPen(
        QBrush(QColor(200, 100, 50)), 1.0, Qt.PenStyle.DashLine)
    self.empty = QPen()

  def test_style(self) -> None:
    """What 'style' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  Qt::PenStyle QPen::style() const
    self.assertAnswer(one.style(), Qt.PenStyle.SolidLine)
    self.assertAnswer(other.style(), Qt.PenStyle.DashLine)
    self.assertAnswer(empty.style(), Qt.PenStyle.SolidLine)

  def test_dash_pattern(self) -> None:
    """What 'dashPattern' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QList<qreal> QPen::dashPattern() const
    self.assertAnswer(one.dashPattern(), QList[float]([]))
    self.assertAnswer(other.dashPattern(), QList[float]([4.0, 2.0]))
    self.assertAnswer(empty.dashPattern(), QList[float]([]))

  def test_dash_offset(self) -> None:
    """What 'dashOffset' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal QPen::dashOffset() const
    self.assertAnswer(one.dashOffset(), 0.0)
    self.assertAnswer(other.dashOffset(), 0.0)
    self.assertAnswer(empty.dashOffset(), 0.0)

  def test_miter_limit(self) -> None:
    """What 'miterLimit' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal QPen::miterLimit() const
    self.assertAnswer(one.miterLimit(), 2.0)
    self.assertAnswer(other.miterLimit(), 2.0)
    self.assertAnswer(empty.miterLimit(), 2.0)

  def test_width_f(self) -> None:
    """What 'widthF' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal QPen::widthF() const
    self.assertAnswer(one.widthF(), 2.5)
    self.assertAnswer(other.widthF(), 1.0)
    self.assertAnswer(empty.widthF(), 1.0)

  def test_width(self) -> None:
    """What 'width' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QPen::width() const
    self.assertAnswer(one.width(), 3)
    self.assertAnswer(other.width(), 1)
    self.assertAnswer(empty.width(), 1)

  def test_color(self) -> None:
    """What 'color' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QColor QPen::color() const
    self.assertAnswer(one.color(), QColor(12, 34, 56, 255))
    self.assertAnswer(other.color(), QColor(200, 100, 50, 255))
    self.assertAnswer(empty.color(), QColor(0, 0, 0, 255))

  def test_brush(self) -> None:
    """What 'brush' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QBrush QPen::brush() const
    self.assertAnswer(
        one.brush(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        other.brush(), QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        empty.brush(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))

  def test_is_solid(self) -> None:
    """What 'isSolid' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QPen::isSolid() const
    self.assertAnswer(one.isSolid(), True)
    self.assertAnswer(other.isSolid(), True)
    self.assertAnswer(empty.isSolid(), True)

  def test_cap_style(self) -> None:
    """What 'capStyle' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  Qt::PenCapStyle QPen::capStyle() const
    self.assertAnswer(one.capStyle(), Qt.PenCapStyle.SquareCap)
    self.assertAnswer(other.capStyle(), Qt.PenCapStyle.SquareCap)
    self.assertAnswer(empty.capStyle(), Qt.PenCapStyle.SquareCap)

  def test_join_style(self) -> None:
    """What 'joinStyle' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  Qt::PenJoinStyle QPen::joinStyle() const
    self.assertAnswer(one.joinStyle(), Qt.PenJoinStyle.BevelJoin)
    self.assertAnswer(other.joinStyle(), Qt.PenJoinStyle.BevelJoin)
    self.assertAnswer(empty.joinStyle(), Qt.PenJoinStyle.BevelJoin)

  def test_is_cosmetic(self) -> None:
    """What 'isCosmetic' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QPen::isCosmetic() const
    self.assertAnswer(one.isCosmetic(), False)
    self.assertAnswer(other.isCosmetic(), False)
    self.assertAnswer(empty.isCosmetic(), False)

  def test_set_style(self) -> None:
    """What 'setStyle' answers."""
    one, other = self.one, self.other
    #  void QPen::setStyle(Qt::PenStyle a0)
    one.setStyle(Qt.PenStyle.SolidLine)
    self.assertAnswer(
        one,
        QPen(
            QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
            2.5,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    other.setStyle(Qt.PenStyle.MPenStyle)
    self.assertAnswer(
        other,
        QPen(
            QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(15),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))

  def test_set_dash_pattern(self) -> None:
    """What 'setDashPattern' answers."""
    one, other = self.one, self.other
    #  void QPen::setDashPattern(const QList<qreal> &pattern)
    one.setDashPattern(
        QList[float]([1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5]))
    other.setDashPattern(
        QList[float]([0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5]))

  def test_set_dash_offset(self) -> None:
    """What 'setDashOffset' answers."""
    one, other = self.one, self.other
    #  void QPen::setDashOffset(qreal doffset)
    one.setDashOffset(1.5)
    other.setDashOffset(0.25)

  def test_set_miter_limit(self) -> None:
    """What 'setMiterLimit' answers."""
    one, other = self.one, self.other
    #  void QPen::setMiterLimit(qreal limit)
    one.setMiterLimit(1.5)
    other.setMiterLimit(0.25)

  def test_set_width_f(self) -> None:
    """What 'setWidthF' answers."""
    one, other = self.one, self.other
    #  void QPen::setWidthF(qreal width)
    one.setWidthF(1.5)
    self.assertAnswer(
        one,
        QPen(
            QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
            1.5,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    other.setWidthF(0.25)
    self.assertAnswer(
        other,
        QPen(
            QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(1)),
            0.25,
            Qt.PenStyle(2),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))

  def test_set_width(self) -> None:
    """What 'setWidth' answers."""
    one, other = self.one, self.other
    #  void QPen::setWidth(int width)
    one.setWidth(2)
    self.assertAnswer(
        one,
        QPen(
            QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
            2.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    other.setWidth(3)
    self.assertAnswer(
        other,
        QPen(
            QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(1)),
            3.0,
            Qt.PenStyle(2),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))

  def test_set_color(self) -> None:
    """What 'setColor' answers."""
    one, other = self.one, self.other
    #  void QPen::setColor(const QColor &color)
    one.setColor(QColor(12, 34, 56))
    self.assertAnswer(
        one,
        QPen(
            QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
            2.5,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    other.setColor(QColor(200, 100, 50, 128))
    self.assertAnswer(
        other,
        QPen(
            QBrush(QColor(200, 100, 50, 128), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(2),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))

  def test_set_brush(self) -> None:
    """What 'setBrush' answers."""
    one, other = self.one, self.other
    #  void QPen::setBrush(const QBrush &brush)
    one.setBrush(QBrush(QColor(12, 34, 56)))
    self.assertAnswer(
        one,
        QPen(
            QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
            2.5,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    other.setBrush(QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    self.assertAnswer(
        other,
        QPen(
            QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)),
            1.0,
            Qt.PenStyle(2),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))

  def test_set_cap_style(self) -> None:
    """What 'setCapStyle' answers."""
    one, other = self.one, self.other
    #  void QPen::setCapStyle(Qt::PenCapStyle pcs)
    one.setCapStyle(Qt.PenCapStyle.SquareCap)
    self.assertAnswer(
        one,
        QPen(
            QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
            2.5,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    other.setCapStyle(Qt.PenCapStyle.MPenCapStyle)
    self.assertAnswer(
        other,
        QPen(
            QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(2),
            Qt.PenCapStyle(48),
            Qt.PenJoinStyle(64)))

  def test_set_join_style(self) -> None:
    """What 'setJoinStyle' answers."""
    one, other = self.one, self.other
    #  void QPen::setJoinStyle(Qt::PenJoinStyle pcs)
    one.setJoinStyle(Qt.PenJoinStyle.BevelJoin)
    self.assertAnswer(
        one,
        QPen(
            QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
            2.5,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    other.setJoinStyle(Qt.PenJoinStyle.MPenJoinStyle)
    self.assertAnswer(
        other,
        QPen(
            QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(2),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(448)))

  def test_set_cosmetic(self) -> None:
    """What 'setCosmetic' answers."""
    one, other = self.one, self.other
    #  void QPen::setCosmetic(bool cosmetic)
    one.setCosmetic(True)
    other.setCosmetic(False)
    self.assertAnswer(
        other,
        QPen(
            QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(2),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QPen::operator==(const QPen &p) const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QPen(QBrush(QColor(12, 34, 56)), 2.5), False)
    #  bool operator==(const QPen &lhs, const QColor &rhs)
    self.assertAnswer(one == QColor(12, 34, 56), False)
    self.assertAnswer(other == QColor(200, 100, 50, 128), False)
    self.assertAnswer(one == QColor(0, 255, 127), False)
    self.assertAnswer(other == QColor(12, 34, 56), False)
    #  bool operator==(const QPen &lhs, const Qt::PenStyle &rhs)
    self.assertAnswer(one == Qt.PenStyle.SolidLine, False)
    self.assertAnswer(other == Qt.PenStyle.MPenStyle, False)
    self.assertAnswer(one == Qt.PenStyle.DashDotLine, False)
    self.assertAnswer(other == Qt.PenStyle.DotLine, False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QPen::operator!=(const QPen &p) const
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QPen(QBrush(QColor(12, 34, 56)), 2.5), True)
    #  bool operator!=(const QPen &lhs, const QColor &rhs)
    self.assertAnswer(one != QColor(12, 34, 56), True)
    self.assertAnswer(other != QColor(200, 100, 50, 128), True)
    self.assertAnswer(one != QColor(0, 255, 127), True)
    self.assertAnswer(other != QColor(12, 34, 56), True)
    #  bool operator!=(const QPen &lhs, const Qt::PenStyle &rhs)
    self.assertAnswer(one != Qt.PenStyle.SolidLine, True)
    self.assertAnswer(other != Qt.PenStyle.MPenStyle, True)
    self.assertAnswer(one != Qt.PenStyle.DashDotLine, True)
    self.assertAnswer(other != Qt.PenStyle.DotLine, True)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDataStream &operator<<(QDataStream &a0, const QPen &a1)
    self.assertAnswer(
        self.written(one),
        QByteArray(
            b'\x00Q\x00@\x04\x00\x00\x00\x00\x00\x00\x01\x01\xff\xff\x0c'
            b'\x0c""88\x00\x00?\xf0\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00'
            b'\x00@\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00'))
    self.assertAnswer(
        self.written(other),
        QByteArray(
            b'\x00R\x00?\xf0\x00\x00\x00\x00\x00\x00\x01\x01\xff\xff\xc8'
            b'\xc8dd22\x00\x00?\xf0\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00\x00?\xf0\x00\x00\x00\x00\x00'
            b'\x00@\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x02@\x10\x00'
            b'\x00\x00\x00\x00\x00@\x00\x00\x00\x00\x00\x00\x00\x00\x00'
            b'\x00\x00\x00\x00\x00\x00\x00'))

  def test_made(self) -> None:
    """What a new QPen answers."""
    #  QPen::QPen()
    self.assertAnswer(
        QPen(),
        QPen(
            QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    #  QPen::QPen(Qt::PenStyle a0)
    self.assertAnswer(
        QPen(Qt.PenStyle.SolidLine),
        QPen(
            QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(
        QPen(Qt.PenStyle.MPenStyle),
        QPen(
            QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(15),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    #  QPen::QPen(const QColor &color)
    self.assertAnswer(
        QPen(QColor(12, 34, 56)),
        QPen(
            QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(
        QPen(QColor(200, 100, 50, 128)),
        QPen(
            QBrush(QColor(200, 100, 50, 128), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    #  QPen::QPen(const QBrush &brush, qreal width, Qt::PenStyle s,
    #      Qt::PenCapStyle c, Qt::PenJoinStyle j)
    self.assertAnswer(
        QPen(
            QBrush(QColor(12, 34, 56)),
            1.5,
            Qt.PenStyle.SolidLine,
            Qt.PenCapStyle.SquareCap,
            Qt.PenJoinStyle.BevelJoin),
        QPen(
            QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
            1.5,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(
        QPen(
            QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern),
            0.25,
            Qt.PenStyle.MPenStyle,
            Qt.PenCapStyle.MPenCapStyle,
            Qt.PenJoinStyle.MPenJoinStyle),
        QPen(
            QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)),
            0.25,
            Qt.PenStyle(15),
            Qt.PenCapStyle(48),
            Qt.PenJoinStyle(448)))
    self.assertAnswer(
        QPen(QBrush(QColor(12, 34, 56)), 1.5),
        QPen(
            QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
            1.5,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(
        QPen(QBrush(QColor(12, 34, 56)), 1.5, Qt.PenStyle.SolidLine),
        QPen(
            QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
            1.5,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(
        QPen(
            QBrush(QColor(12, 34, 56)),
            1.5,
            Qt.PenStyle.SolidLine,
            Qt.PenCapStyle.SquareCap),
        QPen(
            QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
            1.5,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    #  QPen::QPen(const QPen &pen)
    self.assertAnswer(
        QPen(QPen(QBrush(QColor(200, 100, 50)), 1.0, Qt.PenStyle.DashLine)),
        QPen(
            QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(2),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(
        QPen(QPen(QBrush(QColor(12, 34, 56)), 2.5)),
        QPen(
            QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
            2.5,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QPen::swap(QPen &other)
    given = QPen(QBrush(QColor(12, 34, 56)), 2.5)
    one.swap(given)
    self.assertAnswer(
        one,
        QPen(
            QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
            2.5,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(
        given,
        QPen(
            QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
            2.5,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    given = QPen(QBrush(QColor(200, 100, 50)), 1.0, Qt.PenStyle.DashLine)
    other.swap(given)
    self.assertAnswer(
        other,
        QPen(
            QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(2),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(
        given,
        QPen(
            QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(2),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))

  def test_is_detached(self) -> None:
    """What 'isDetached' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QPen::isDetached()
    self.assertAnswer(one.isDetached(), True)
    self.assertAnswer(
        one,
        QPen(
            QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
            2.5,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(other.isDetached(), True)
    self.assertAnswer(
        other,
        QPen(
            QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(2),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(empty.isDetached(), False)
    self.assertAnswer(
        empty,
        QPen(
            QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
