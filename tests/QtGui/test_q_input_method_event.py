"""
TestQInputMethodEvent asks each function of QInputMethodEvent what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QInputMethodEvent

from tests.charon_test import CharonTest


class TestQInputMethodEvent(CharonTest):
  """The functions of QInputMethodEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QInputMethodEvent()
    self.other = QInputMethodEvent()

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QInputMethodEvent *QInputMethodEvent::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_attributes(self) -> None:
    """What 'attributes' answers."""
    one, other = self.one, self.other
    #  const QList<Attribute> &QInputMethodEvent::attributes() const
    self.assertEqual(len(one.attributes()), 0)
    self.assertEqual(len(other.attributes()), 0)

  def test_preedit_string(self) -> None:
    """What 'preeditString' answers."""
    one, other = self.one, self.other
    #  const QString &QInputMethodEvent::preeditString() const
    self.assertAnswer(one.preeditString(), '')
    self.assertAnswer(other.preeditString(), '')

  def test_commit_string(self) -> None:
    """What 'commitString' answers."""
    one, other = self.one, self.other
    #  const QString &QInputMethodEvent::commitString() const
    self.assertAnswer(one.commitString(), '')
    self.assertAnswer(other.commitString(), '')

  def test_replacement_start(self) -> None:
    """What 'replacementStart' answers."""
    one, other = self.one, self.other
    #  int QInputMethodEvent::replacementStart() const
    self.assertAnswer(one.replacementStart(), 0)
    self.assertAnswer(other.replacementStart(), 0)

  def test_replacement_length(self) -> None:
    """What 'replacementLength' answers."""
    one, other = self.one, self.other
    #  int QInputMethodEvent::replacementLength() const
    self.assertAnswer(one.replacementLength(), 0)
    self.assertAnswer(other.replacementLength(), 0)

  def test_set_commit_string(self) -> None:
    """What 'setCommitString' answers."""
    one, other = self.one, self.other
    #  void QInputMethodEvent::setCommitString(const QString &commitString,
    #      int replaceFrom, int replaceLength)
    one.setCommitString('Hello World', 2, 3)
    self.assertAnswer(one.commitString(), 'Hello World')
    self.assertAnswer(one.replacementStart(), 2)
    self.assertAnswer(one.replacementLength(), 3)
    other.setCommitString('abcdefgh', 3, 5)
    self.assertAnswer(other.commitString(), 'abcdefgh')
    self.assertAnswer(other.replacementStart(), 3)
    self.assertAnswer(other.replacementLength(), 5)
    one.setCommitString('Hello World')
    self.assertAnswer(one.replacementStart(), 0)
    self.assertAnswer(one.replacementLength(), 0)
    one.setCommitString('Hello World', 2)
    self.assertAnswer(one.replacementStart(), 2)

  def test_made(self) -> None:
    """What a new QInputMethodEvent answers."""
    one, other = self.one, self.other
    #  QInputMethodEvent::QInputMethodEvent(const QInputMethodEvent &a0)
    made = QInputMethodEvent(other)
    made = QInputMethodEvent(one)
    #  QInputMethodEvent::QInputMethodEvent()
    made = QInputMethodEvent()

class TestQInputMethodEventOfQt(TestQInputMethodEvent):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
