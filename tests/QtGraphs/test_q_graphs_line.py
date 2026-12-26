"""
TestQGraphsLine asks each function of QGraphsLine what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QVariant
from cutienator.QtGraphs import QGraphsLine
from cutienator.QtGui import QColor, QGuiApplication
from cutienator.QtQml import QJSValue

from tests.charon_test import CharonTest


class TestQGraphsLine(CharonTest):
  """The functions of QGraphsLine."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphsLine()
    self.other = QGraphsLine()

  def test_create(self) -> None:
    """What 'create' answers."""
    #  QVariant QGraphsLine::create(const QJSValue &params)
    self.assertAnswer(
        QGraphsLine.create(QJSValue(QJSValue.SpecialValue.UndefinedValue)),
        QVariant())
    self.assertAnswer(QGraphsLine.create(QJSValue()), QVariant())

  def test_main_color(self) -> None:
    """What 'mainColor' answers."""
    one, other = self.one, self.other
    #  QColor QGraphsLine::mainColor() const
    self.assertAnswer(one.mainColor(), QColor())
    self.assertAnswer(other.mainColor(), QColor())

  def test_sub_color(self) -> None:
    """What 'subColor' answers."""
    one, other = self.one, self.other
    #  QColor QGraphsLine::subColor() const
    self.assertAnswer(one.subColor(), QColor())
    self.assertAnswer(other.subColor(), QColor())

  def test_main_width(self) -> None:
    """What 'mainWidth' answers."""
    one, other = self.one, self.other
    #  qreal QGraphsLine::mainWidth() const
    self.assertAnswer(one.mainWidth(), 2.0)
    self.assertAnswer(other.mainWidth(), 2.0)

  def test_sub_width(self) -> None:
    """What 'subWidth' answers."""
    one, other = self.one, self.other
    #  qreal QGraphsLine::subWidth() const
    self.assertAnswer(one.subWidth(), 1.0)
    self.assertAnswer(other.subWidth(), 1.0)

  def test_label_text_color(self) -> None:
    """What 'labelTextColor' answers."""
    one, other = self.one, self.other
    #  QColor QGraphsLine::labelTextColor() const
    self.assertAnswer(one.labelTextColor(), QColor())
    self.assertAnswer(other.labelTextColor(), QColor())

  def test_set_main_color(self) -> None:
    """What 'setMainColor' answers."""
    one, other = self.one, self.other
    #  void QGraphsLine::setMainColor(QColor newColor)
    one.setMainColor(QColor(12, 34, 56))
    self.assertAnswer(one.mainColor(), QColor(12, 34, 56, 255))
    other.setMainColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.mainColor(), QColor(200, 100, 50, 128))

  def test_set_sub_color(self) -> None:
    """What 'setSubColor' answers."""
    one, other = self.one, self.other
    #  void QGraphsLine::setSubColor(QColor newColor)
    one.setSubColor(QColor(12, 34, 56))
    self.assertAnswer(one.subColor(), QColor(12, 34, 56, 255))
    other.setSubColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.subColor(), QColor(200, 100, 50, 128))

  def test_set_main_width(self) -> None:
    """What 'setMainWidth' answers."""
    one, other = self.one, self.other
    #  void QGraphsLine::setMainWidth(qreal newWidth)
    one.setMainWidth(1.5)
    self.assertAnswer(one.mainWidth(), 1.5)
    other.setMainWidth(0.25)
    self.assertAnswer(other.mainWidth(), 0.25)

  def test_set_sub_width(self) -> None:
    """What 'setSubWidth' answers."""
    one, other = self.one, self.other
    #  void QGraphsLine::setSubWidth(qreal newWidth)
    one.setSubWidth(1.5)
    self.assertAnswer(one.subWidth(), 1.5)
    other.setSubWidth(0.25)
    self.assertAnswer(other.subWidth(), 0.25)

  def test_set_label_text_color(self) -> None:
    """What 'setLabelTextColor' answers."""
    one, other = self.one, self.other
    #  void QGraphsLine::setLabelTextColor(QColor newColor)
    one.setLabelTextColor(QColor(12, 34, 56))
    self.assertAnswer(one.labelTextColor(), QColor(12, 34, 56, 255))
    other.setLabelTextColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.labelTextColor(), QColor(200, 100, 50, 128))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QGraphsLine &lhs, const QGraphsLine &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QGraphsLine(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QGraphsLine &lhs, const QGraphsLine &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QGraphsLine(), False)

  def test_made(self) -> None:
    """What a new QGraphsLine answers."""
    one, other = self.one, self.other
    #  QGraphsLine::QGraphsLine()
    made = QGraphsLine()
    #  QGraphsLine::QGraphsLine(const QGraphsLine &other)
    made = QGraphsLine(other)
    made = QGraphsLine(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QGraphsLine::swap(QGraphsLine &other)
    one.swap(other)
    other.swap(one)

  def test_detach(self) -> None:
    """What 'detach' answers."""
    one, other = self.one, self.other
    #  void QGraphsLine::detach()
    one.detach()
    other.detach()
