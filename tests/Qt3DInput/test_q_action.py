"""
TestQAction asks each function of QAction what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DInput import QAction, QActionInput
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQAction(CharonTest):
  """The functions of QAction."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAction()
    self.other = QAction()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DInput::QAction::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QAction.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QAction.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAction.tr('Hello World'), 'Hello World')
    self.assertAnswer(QAction.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DInput::QAction::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_is_active(self) -> None:
    """What 'isActive' answers."""
    one, other = self.one, self.other
    #  bool Qt3DInput::QAction::isActive() const
    self.assertAnswer(one.isActive(), False)
    self.assertAnswer(other.isActive(), False)

  def test_inputs(self) -> None:
    """What 'inputs' answers."""
    one, other = self.one, self.other
    #  QList<QAbstractActionInput *> Qt3DInput::QAction::inputs() const
    self.assertEqual(len(one.inputs()), 0)
    self.assertEqual(len(other.inputs()), 0)

  def test_made(self) -> None:
    """What a new QAction answers."""
    #  Qt3DInput::QAction::QAction(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QAction(parent)
    parent2 = QNode()
    made = QAction(parent2)
    made = QAction()

  def test_add_input(self) -> None:
    """What 'addInput' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QAction::addInput(QAbstractActionInput *input)
    input = QActionInput()
    one.addInput(input)
    self.assertEqual(len(one.inputs()), 1)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    input2 = QActionInput()
    other.addInput(input2)
    self.assertEqual(len(other.inputs()), 1)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_remove_input(self) -> None:
    """What 'removeInput' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QAction::removeInput(QAbstractActionInput *input)
    input = QActionInput()
    one.removeInput(input)
    input2 = QActionInput()
    other.removeInput(input2)

  def test_active_changed(self) -> None:
    """What 'activeChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DInput::QAction::activeChanged(bool isActive)
    self.assertEmits(one.activeChanged, (True,), (True,))
    self.assertEmits(other.activeChanged, (False,), (False,))
