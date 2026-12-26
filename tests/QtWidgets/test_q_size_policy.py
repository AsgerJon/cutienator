"""
TestQSizePolicy asks each function of QSizePolicy what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, Qt
from cutienator.QtWidgets import QApplication, QSizePolicy

from tests.charon_test import CharonTest


class TestQSizePolicy(CharonTest):
  """The functions of QSizePolicy."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSizePolicy(
        QSizePolicy.Policy.Minimum,
        QSizePolicy.Policy.Ignored,
        QSizePolicy.ControlType.DefaultType)
    self.other = QSizePolicy()

  def test_horizontal_policy(self) -> None:
    """What 'horizontalPolicy' answers."""
    one, other = self.one, self.other
    #  Policy QSizePolicy::horizontalPolicy() const
    self.assertAnswer(one.horizontalPolicy(), QSizePolicy.Policy.Minimum)
    self.assertAnswer(other.horizontalPolicy(), QSizePolicy.Policy.Fixed)

  def test_vertical_policy(self) -> None:
    """What 'verticalPolicy' answers."""
    one, other = self.one, self.other
    #  Policy QSizePolicy::verticalPolicy() const
    self.assertAnswer(one.verticalPolicy(), QSizePolicy.Policy.Ignored)
    self.assertAnswer(other.verticalPolicy(), QSizePolicy.Policy.Fixed)

  def test_control_type(self) -> None:
    """What 'controlType' answers."""
    one, other = self.one, self.other
    #  ControlType QSizePolicy::controlType() const
    self.assertAnswer(one.controlType(), QSizePolicy.ControlType.DefaultType)
    self.assertAnswer(
        other.controlType(), QSizePolicy.ControlType.DefaultType)

  def test_expanding_directions(self) -> None:
    """What 'expandingDirections' answers."""
    one, other = self.one, self.other
    #  Qt::Orientations QSizePolicy::expandingDirections() const
    self.assertAnswer(one.expandingDirections(), Qt.Orientations(0))
    self.assertAnswer(other.expandingDirections(), Qt.Orientations(0))

  def test_has_height_for_width(self) -> None:
    """What 'hasHeightForWidth' answers."""
    one, other = self.one, self.other
    #  bool QSizePolicy::hasHeightForWidth() const
    self.assertAnswer(one.hasHeightForWidth(), False)
    self.assertAnswer(other.hasHeightForWidth(), False)

  def test_has_width_for_height(self) -> None:
    """What 'hasWidthForHeight' answers."""
    one, other = self.one, self.other
    #  bool QSizePolicy::hasWidthForHeight() const
    self.assertAnswer(one.hasWidthForHeight(), False)
    self.assertAnswer(other.hasWidthForHeight(), False)

  def test_horizontal_stretch(self) -> None:
    """What 'horizontalStretch' answers."""
    one, other = self.one, self.other
    #  int QSizePolicy::horizontalStretch() const
    self.assertAnswer(one.horizontalStretch(), 0)
    self.assertAnswer(other.horizontalStretch(), 0)

  def test_vertical_stretch(self) -> None:
    """What 'verticalStretch' answers."""
    one, other = self.one, self.other
    #  int QSizePolicy::verticalStretch() const
    self.assertAnswer(one.verticalStretch(), 0)
    self.assertAnswer(other.verticalStretch(), 0)

  def test_retain_size_when_hidden(self) -> None:
    """What 'retainSizeWhenHidden' answers."""
    one, other = self.one, self.other
    #  bool QSizePolicy::retainSizeWhenHidden() const
    self.assertAnswer(one.retainSizeWhenHidden(), False)
    self.assertAnswer(other.retainSizeWhenHidden(), False)

  def test_transposed(self) -> None:
    """What 'transposed' answers."""
    one, other = self.one, self.other
    #  QSizePolicy QSizePolicy::transposed() const
    self.assertAnswer(
        one.transposed(),
        QSizePolicy(
            QSizePolicy.Policy(13),
            QSizePolicy.Policy(1),
            QSizePolicy.ControlType(1)))
    self.assertAnswer(
        other.transposed(),
        QSizePolicy(
            QSizePolicy.Policy(0),
            QSizePolicy.Policy(0),
            QSizePolicy.ControlType(1)))

  def test_set_horizontal_policy(self) -> None:
    """What 'setHorizontalPolicy' answers."""
    one, other = self.one, self.other
    #  void QSizePolicy::setHorizontalPolicy(Policy d)
    one.setHorizontalPolicy(QSizePolicy.Policy.Minimum)
    other.setHorizontalPolicy(QSizePolicy.Policy.Ignored)
    self.assertAnswer(other.horizontalPolicy(), QSizePolicy.Policy.Ignored)
    self.assertAnswer(
        other.transposed(),
        QSizePolicy(
            QSizePolicy.Policy(0),
            QSizePolicy.Policy(13),
            QSizePolicy.ControlType(1)))

  def test_set_vertical_policy(self) -> None:
    """What 'setVerticalPolicy' answers."""
    one, other = self.one, self.other
    #  void QSizePolicy::setVerticalPolicy(Policy d)
    one.setVerticalPolicy(QSizePolicy.Policy.Minimum)
    self.assertAnswer(one.verticalPolicy(), QSizePolicy.Policy.Minimum)
    self.assertAnswer(
        one.transposed(),
        QSizePolicy(
            QSizePolicy.Policy(1),
            QSizePolicy.Policy(1),
            QSizePolicy.ControlType(1)))
    other.setVerticalPolicy(QSizePolicy.Policy.Ignored)
    self.assertAnswer(other.verticalPolicy(), QSizePolicy.Policy.Ignored)
    self.assertAnswer(
        other.transposed(),
        QSizePolicy(
            QSizePolicy.Policy(13),
            QSizePolicy.Policy(0),
            QSizePolicy.ControlType(1)))

  def test_set_control_type(self) -> None:
    """What 'setControlType' answers."""
    one, other = self.one, self.other
    #  void QSizePolicy::setControlType(ControlType type)
    one.setControlType(QSizePolicy.ControlType.DefaultType)
    other.setControlType(QSizePolicy.ControlType.ToolButton)
    self.assertAnswer(
        other.controlType(), QSizePolicy.ControlType.ToolButton)
    self.assertAnswer(
        other.transposed(),
        QSizePolicy(
            QSizePolicy.Policy(0),
            QSizePolicy.Policy(0),
            QSizePolicy.ControlType(16384)))

  def test_set_height_for_width(self) -> None:
    """What 'setHeightForWidth' answers."""
    one, other = self.one, self.other
    #  void QSizePolicy::setHeightForWidth(bool b)
    one.setHeightForWidth(True)
    self.assertAnswer(one.hasHeightForWidth(), True)
    other.setHeightForWidth(False)

  def test_set_width_for_height(self) -> None:
    """What 'setWidthForHeight' answers."""
    one, other = self.one, self.other
    #  void QSizePolicy::setWidthForHeight(bool b)
    one.setWidthForHeight(True)
    self.assertAnswer(one.hasWidthForHeight(), True)
    other.setWidthForHeight(False)

  def test_set_horizontal_stretch(self) -> None:
    """What 'setHorizontalStretch' answers."""
    one, other = self.one, self.other
    #  void QSizePolicy::setHorizontalStretch(int stretchFactor)
    one.setHorizontalStretch(2)
    self.assertAnswer(one.horizontalStretch(), 2)
    other.setHorizontalStretch(3)
    self.assertAnswer(other.horizontalStretch(), 3)

  def test_set_vertical_stretch(self) -> None:
    """What 'setVerticalStretch' answers."""
    one, other = self.one, self.other
    #  void QSizePolicy::setVerticalStretch(int stretchFactor)
    one.setVerticalStretch(2)
    self.assertAnswer(one.verticalStretch(), 2)
    other.setVerticalStretch(3)
    self.assertAnswer(other.verticalStretch(), 3)

  def test_set_retain_size_when_hidden(self) -> None:
    """What 'setRetainSizeWhenHidden' answers."""
    one, other = self.one, self.other
    #  void QSizePolicy::setRetainSizeWhenHidden(bool retainSize)
    one.setRetainSizeWhenHidden(True)
    self.assertAnswer(one.retainSizeWhenHidden(), True)
    other.setRetainSizeWhenHidden(False)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QSizePolicy::operator==(const QSizePolicy &s) const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QSizePolicy(
            QSizePolicy.Policy.Minimum,
            QSizePolicy.Policy.Ignored,
            QSizePolicy.ControlType.DefaultType),
        False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QSizePolicy::operator!=(const QSizePolicy &s) const
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QSizePolicy(
            QSizePolicy.Policy.Minimum,
            QSizePolicy.Policy.Ignored,
            QSizePolicy.ControlType.DefaultType),
        True)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDataStream &operator<<(QDataStream &a0, const QSizePolicy &a1)
    self.assertAnswer(self.written(one), QByteArray(b'\x00\x00\x00\xd1'))
    self.assertAnswer(self.written(other), QByteArray(b'\x00\x00\x00\x00'))

  def test_made(self) -> None:
    """What a new QSizePolicy answers."""
    one, other = self.one, self.other
    #  QSizePolicy::QSizePolicy()
    made = QSizePolicy()
    self.assertAnswer(made.horizontalPolicy(), QSizePolicy.Policy.Fixed)
    self.assertAnswer(made.verticalPolicy(), QSizePolicy.Policy.Fixed)
    self.assertAnswer(
        made.transposed(),
        QSizePolicy(
            QSizePolicy.Policy(0),
            QSizePolicy.Policy(0),
            QSizePolicy.ControlType(1)))
    #  QSizePolicy::QSizePolicy(Policy horizontal, Policy vertical,
    #      ControlType type)
    made = QSizePolicy(
        QSizePolicy.Policy.Minimum,
        QSizePolicy.Policy.Ignored,
        QSizePolicy.ControlType.DefaultType)
    made = QSizePolicy(
        QSizePolicy.Policy.Ignored,
        QSizePolicy.Policy.MinimumExpanding,
        QSizePolicy.ControlType.ToolButton)
    self.assertAnswer(made.horizontalPolicy(), QSizePolicy.Policy.Ignored)
    self.assertAnswer(
        made.verticalPolicy(), QSizePolicy.Policy.MinimumExpanding)
    self.assertAnswer(made.controlType(), QSizePolicy.ControlType.ToolButton)
    self.assertAnswer(made.expandingDirections(), Qt.Orientations.Vertical)
    self.assertAnswer(
        made.transposed(),
        QSizePolicy(
            QSizePolicy.Policy(3),
            QSizePolicy.Policy(13),
            QSizePolicy.ControlType(16384)))
    made = QSizePolicy(
        QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Ignored)
    #  QSizePolicy::QSizePolicy(const QSizePolicy &other)
    made = QSizePolicy(other)
    self.assertAnswer(made.horizontalPolicy(), QSizePolicy.Policy.Fixed)
    self.assertAnswer(made.verticalPolicy(), QSizePolicy.Policy.Fixed)
    self.assertAnswer(
        made.transposed(),
        QSizePolicy(
            QSizePolicy.Policy(0),
            QSizePolicy.Policy(0),
            QSizePolicy.ControlType(1)))
    made = QSizePolicy(one)

  def test_transpose(self) -> None:
    """What 'transpose' answers."""
    one, other = self.one, self.other
    #  void QSizePolicy::transpose()
    one.transpose()
    self.assertAnswer(one.horizontalPolicy(), QSizePolicy.Policy.Ignored)
    self.assertAnswer(one.verticalPolicy(), QSizePolicy.Policy.Minimum)
    self.assertAnswer(
        one.transposed(),
        QSizePolicy(
            QSizePolicy.Policy(1),
            QSizePolicy.Policy(13),
            QSizePolicy.ControlType(1)))
    other.transpose()
