"""
TestQSpacerItem asks each function of QSpacerItem what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QRect, QSize, Qt
from cutienator.QtWidgets import QApplication, QSizePolicy, QSpacerItem

from tests.charon_test import CharonTest


class TestQSpacerItem(CharonTest):
  """The functions of QSpacerItem."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSpacerItem(
        2, 3, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Ignored)
    self.other = QSpacerItem(3, 5)

  def test_size_hint(self) -> None:
    """What 'sizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QSpacerItem::sizeHint() const
    self.assertAnswer(one.sizeHint(), QSize(2, 3))
    self.assertAnswer(other.sizeHint(), QSize(3, 5))

  def test_minimum_size(self) -> None:
    """What 'minimumSize' answers."""
    one, other = self.one, self.other
    #  QSize QSpacerItem::minimumSize() const
    self.assertAnswer(one.minimumSize(), QSize(2, 0))
    self.assertAnswer(other.minimumSize(), QSize(3, 5))

  def test_maximum_size(self) -> None:
    """What 'maximumSize' answers."""
    one, other = self.one, self.other
    #  QSize QSpacerItem::maximumSize() const
    self.assertAnswer(one.maximumSize(), QSize(524287, 524287))
    self.assertAnswer(other.maximumSize(), QSize(524287, 524287))

  def test_expanding_directions(self) -> None:
    """What 'expandingDirections' answers."""
    one, other = self.one, self.other
    #  Qt::Orientations QSpacerItem::expandingDirections() const
    self.assertAnswer(one.expandingDirections(), Qt.Orientations(0))
    self.assertAnswer(other.expandingDirections(), Qt.Orientations(0))

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QSpacerItem::isEmpty() const
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(other.isEmpty(), True)

  def test_geometry(self) -> None:
    """What 'geometry' answers."""
    one, other = self.one, self.other
    #  QRect QSpacerItem::geometry() const
    self.assertAnswer(one.geometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(other.geometry(), QRect(0, 0, 0, 0))

  def test_size_policy(self) -> None:
    """What 'sizePolicy' answers."""
    one, other = self.one, self.other
    #  QSizePolicy QSpacerItem::sizePolicy() const
    self.assertAnswer(
        one.sizePolicy(),
        QSizePolicy(
            QSizePolicy.Policy(1),
            QSizePolicy.Policy(13),
            QSizePolicy.ControlType(1)))
    self.assertAnswer(
        other.sizePolicy(),
        QSizePolicy(
            QSizePolicy.Policy(1),
            QSizePolicy.Policy(1),
            QSizePolicy.ControlType(1)))

  def test_set_geometry(self) -> None:
    """What 'setGeometry' answers."""
    one, other = self.one, self.other
    #  void QSpacerItem::setGeometry(const QRect &a0)
    one.setGeometry(QRect(2, 3, 40, 30))
    self.assertAnswer(one.geometry(), QRect(2, 3, 40, 30))
    other.setGeometry(QRect(-5, 10, 25, 15))
    self.assertAnswer(other.geometry(), QRect(-5, 10, 25, 15))

  def test_made(self) -> None:
    """What a new QSpacerItem answers."""
    one, other = self.one, self.other
    #  QSpacerItem::QSpacerItem(int w, int h, QSizePolicy::Policy hData,
    #      QSizePolicy::Policy vData)
    made = QSpacerItem(
        2, 3, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Ignored)
    made = QSpacerItem(
        3,
        5,
        QSizePolicy.Policy.Ignored,
        QSizePolicy.Policy.MinimumExpanding)
    self.assertAnswer(made.sizeHint(), QSize(3, 5))
    self.assertAnswer(made.minimumSize(), QSize(0, 5))
    self.assertAnswer(made.expandingDirections(), Qt.Orientations.Vertical)
    self.assertAnswer(
        made.sizePolicy(),
        QSizePolicy(
            QSizePolicy.Policy(13),
            QSizePolicy.Policy(3),
            QSizePolicy.ControlType(1)))
    made = QSpacerItem(2, 3)
    self.assertAnswer(made.minimumSize(), QSize(2, 3))
    self.assertAnswer(
        made.sizePolicy(),
        QSizePolicy(
            QSizePolicy.Policy(1),
            QSizePolicy.Policy(1),
            QSizePolicy.ControlType(1)))
    made = QSpacerItem(2, 3, QSizePolicy.Policy.Minimum)
    self.assertAnswer(made.minimumSize(), QSize(2, 3))
    self.assertAnswer(
        made.sizePolicy(),
        QSizePolicy(
            QSizePolicy.Policy(1),
            QSizePolicy.Policy(1),
            QSizePolicy.ControlType(1)))
    #  QSpacerItem::QSpacerItem(const QSpacerItem &other)
    made = QSpacerItem(other)
    self.assertAnswer(made.sizeHint(), QSize(3, 5))
    self.assertAnswer(made.minimumSize(), QSize(3, 5))
    self.assertAnswer(
        made.sizePolicy(),
        QSizePolicy(
            QSizePolicy.Policy(1),
            QSizePolicy.Policy(1),
            QSizePolicy.ControlType(1)))
    made = QSpacerItem(one)

  def test_change_size(self) -> None:
    """What 'changeSize' answers."""
    one, other = self.one, self.other
    #  void QSpacerItem::changeSize(int w, int h, QSizePolicy::Policy hData,
    #      QSizePolicy::Policy vData)
    one.changeSize(
        2, 3, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Ignored)
    other.changeSize(
        3,
        5,
        QSizePolicy.Policy.Ignored,
        QSizePolicy.Policy.MinimumExpanding)
    self.assertAnswer(other.minimumSize(), QSize(0, 5))
    self.assertAnswer(other.expandingDirections(), Qt.Orientations.Vertical)
    self.assertAnswer(
        other.sizePolicy(),
        QSizePolicy(
            QSizePolicy.Policy(13),
            QSizePolicy.Policy(3),
            QSizePolicy.ControlType(1)))
    one.changeSize(2, 3)
    self.assertAnswer(one.minimumSize(), QSize(2, 3))
    self.assertAnswer(
        one.sizePolicy(),
        QSizePolicy(
            QSizePolicy.Policy(1),
            QSizePolicy.Policy(1),
            QSizePolicy.ControlType(1)))
    one.changeSize(2, 3, QSizePolicy.Policy.Minimum)

  def test_spacer_item(self) -> None:
    """What 'spacerItem' answers."""
    one, other = self.one, self.other
    #  QSpacerItem *QSpacerItem::spacerItem()
    self.assertIsNotNone(one.spacerItem())
    self.assertIsNotNone(other.spacerItem())

class TestQSpacerItemOfQt(TestQSpacerItem):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
