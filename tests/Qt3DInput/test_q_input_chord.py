"""
TestQInputChord asks each function of QInputChord what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DInput import QActionInput, QInputChord
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQInputChord(CharonTest):
  """The functions of QInputChord."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QInputChord()
    self.other = QInputChord()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DInput::QInputChord::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QInputChord.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QInputChord.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QInputChord.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QInputChord.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DInput::QInputChord::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_timeout(self) -> None:
    """What 'timeout' answers."""
    one, other = self.one, self.other
    #  int Qt3DInput::QInputChord::timeout() const
    self.assertAnswer(one.timeout(), 0)
    self.assertAnswer(other.timeout(), 0)

  def test_chords(self) -> None:
    """What 'chords' answers."""
    one, other = self.one, self.other
    #  QList<QAbstractActionInput *> Qt3DInput::QInputChord::chords() const
    self.assertEqual(len(one.chords()), 0)
    self.assertEqual(len(other.chords()), 0)

  def test_set_timeout(self) -> None:
    """What 'setTimeout' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QInputChord::setTimeout(int timeout)
    one.setTimeout(2)
    self.assertAnswer(one.timeout(), 2)
    other.setTimeout(3)
    self.assertAnswer(other.timeout(), 3)

  def test_made(self) -> None:
    """What a new QInputChord answers."""
    #  Qt3DInput::QInputChord::QInputChord(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QInputChord(parent)
    parent2 = QNode()
    made = QInputChord(parent2)
    made = QInputChord()

  def test_add_chord(self) -> None:
    """What 'addChord' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QInputChord::addChord(QAbstractActionInput *input)
    input = QActionInput()
    one.addChord(input)
    self.assertEqual(len(one.chords()), 1)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    input2 = QActionInput()
    other.addChord(input2)
    self.assertEqual(len(other.chords()), 1)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_remove_chord(self) -> None:
    """What 'removeChord' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QInputChord::removeChord(QAbstractActionInput *input)
    input = QActionInput()
    one.removeChord(input)
    input2 = QActionInput()
    other.removeChord(input2)

  def test_timeout_changed(self) -> None:
    """What 'timeoutChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QInputChord::timeoutChanged(int timeout)
    self.assertEmits(one.timeoutChanged, (2,), (2,))
    self.assertEmits(other.timeoutChanged, (3,), (3,))
