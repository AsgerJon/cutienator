"""
TestQTextBoundaryFinder asks each function of QTextBoundaryFinder what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QTextBoundaryFinder

from tests.charon_test import CharonTest


class TestQTextBoundaryFinder(CharonTest):
  """The functions of QTextBoundaryFinder."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextBoundaryFinder()
    self.other = QTextBoundaryFinder()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QTextBoundaryFinder::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  BoundaryType QTextBoundaryFinder::type() const
    self.assertAnswer(one.type(), QTextBoundaryFinder.BoundaryType.Grapheme)
    self.assertAnswer(
        other.type(), QTextBoundaryFinder.BoundaryType.Grapheme)

  def test_string(self) -> None:
    """What 'string' answers."""
    one, other = self.one, self.other
    #  QString QTextBoundaryFinder::string() const
    self.assertAnswer(one.string(), '')
    self.assertAnswer(other.string(), '')

  def test_position(self) -> None:
    """What 'position' answers."""
    one, other = self.one, self.other
    #  qsizetype QTextBoundaryFinder::position() const
    self.assertAnswer(one.position(), 0)
    self.assertAnswer(other.position(), 0)

  def test_is_at_boundary(self) -> None:
    """What 'isAtBoundary' answers."""
    one, other = self.one, self.other
    #  bool QTextBoundaryFinder::isAtBoundary() const
    self.assertAnswer(one.isAtBoundary(), False)
    self.assertAnswer(other.isAtBoundary(), False)

  def test_boundary_reasons(self) -> None:
    """What 'boundaryReasons' answers."""
    one, other = self.one, self.other
    #  BoundaryReasons QTextBoundaryFinder::boundaryReasons() const
    self.assertAnswer(
        one.boundaryReasons(),
        QTextBoundaryFinder.BoundaryReasons.NotAtBoundary)
    self.assertAnswer(
        other.boundaryReasons(),
        QTextBoundaryFinder.BoundaryReasons.NotAtBoundary)

  def test_set_position(self) -> None:
    """What 'setPosition' answers."""
    one, other = self.one, self.other
    #  void QTextBoundaryFinder::setPosition(qsizetype position)
    one.setPosition(2)
    other.setPosition(3)

  def test_made(self) -> None:
    """What a new QTextBoundaryFinder answers."""
    one, other = self.one, self.other
    #  QTextBoundaryFinder::QTextBoundaryFinder()
    made = QTextBoundaryFinder()
    #  QTextBoundaryFinder::QTextBoundaryFinder(const QTextBoundaryFinder
    #      &other)
    made = QTextBoundaryFinder(other)
    made = QTextBoundaryFinder(one)
    #  QTextBoundaryFinder::QTextBoundaryFinder(BoundaryType type, const
    #      QString &string)
    made = QTextBoundaryFinder(
        QTextBoundaryFinder.BoundaryType.Word, 'Hello World')
    self.assertAnswer(made.isValid(), True)
    self.assertAnswer(made.type(), QTextBoundaryFinder.BoundaryType.Word)
    self.assertAnswer(made.string(), 'Hello World')
    self.assertAnswer(made.isAtBoundary(), True)
    self.assertAnswer(
        made.boundaryReasons(), QTextBoundaryFinder.BoundaryReasons(63))
    made = QTextBoundaryFinder(
        QTextBoundaryFinder.BoundaryType.Line, 'abcdefgh')
    self.assertAnswer(made.isValid(), True)
    self.assertAnswer(made.type(), QTextBoundaryFinder.BoundaryType.Line)
    self.assertAnswer(made.string(), 'abcdefgh')
    self.assertAnswer(made.isAtBoundary(), True)
    self.assertAnswer(
        made.boundaryReasons(), QTextBoundaryFinder.BoundaryReasons(191))

  def test_to_start(self) -> None:
    """What 'toStart' answers."""
    one, other = self.one, self.other
    #  void QTextBoundaryFinder::toStart()
    one.toStart()
    other.toStart()

  def test_to_end(self) -> None:
    """What 'toEnd' answers."""
    one, other = self.one, self.other
    #  void QTextBoundaryFinder::toEnd()
    one.toEnd()
    other.toEnd()

  def test_to_next_boundary(self) -> None:
    """What 'toNextBoundary' answers."""
    one, other = self.one, self.other
    #  qsizetype QTextBoundaryFinder::toNextBoundary()
    self.assertAnswer(one.toNextBoundary(), -1)
    self.assertAnswer(one.position(), -1)
    self.assertAnswer(other.toNextBoundary(), -1)
    self.assertAnswer(other.position(), -1)

  def test_to_previous_boundary(self) -> None:
    """What 'toPreviousBoundary' answers."""
    one, other = self.one, self.other
    #  qsizetype QTextBoundaryFinder::toPreviousBoundary()
    self.assertAnswer(one.toPreviousBoundary(), -1)
    self.assertAnswer(one.position(), -1)
    self.assertAnswer(other.toPreviousBoundary(), -1)
    self.assertAnswer(other.position(), -1)
