"""
TestQActionGroup asks each function of QActionGroup what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QAction, QActionGroup, QGuiApplication, QIcon

from tests.charon_test import CharonTest


class TestQActionGroup(CharonTest):
  """The functions of QActionGroup."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QActionGroup(QObject())
    self.other = QActionGroup(QObject())

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QActionGroup::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QActionGroup.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QActionGroup.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QActionGroup.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QActionGroup.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QActionGroup::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_actions(self) -> None:
    """What 'actions' answers."""
    one, other = self.one, self.other
    #  QList<QAction *> QActionGroup::actions() const
    self.assertEqual(len(one.actions()), 0)
    self.assertEqual(len(other.actions()), 0)

  def test_checked_action(self) -> None:
    """What 'checkedAction' answers."""
    one, other = self.one, self.other
    #  QAction *QActionGroup::checkedAction() const
    self.assertIsNone(one.checkedAction())
    self.assertIsNone(other.checkedAction())

  def test_is_exclusive(self) -> None:
    """What 'isExclusive' answers."""
    one, other = self.one, self.other
    #  bool QActionGroup::isExclusive() const
    self.assertAnswer(one.isExclusive(), True)
    self.assertAnswer(other.isExclusive(), True)

  def test_is_enabled(self) -> None:
    """What 'isEnabled' answers."""
    one, other = self.one, self.other
    #  bool QActionGroup::isEnabled() const
    self.assertAnswer(one.isEnabled(), True)
    self.assertAnswer(other.isEnabled(), True)

  def test_is_visible(self) -> None:
    """What 'isVisible' answers."""
    one, other = self.one, self.other
    #  bool QActionGroup::isVisible() const
    self.assertAnswer(one.isVisible(), True)
    self.assertAnswer(other.isVisible(), True)

  def test_exclusion_policy(self) -> None:
    """What 'exclusionPolicy' answers."""
    one, other = self.one, self.other
    #  ExclusionPolicy QActionGroup::exclusionPolicy() const
    self.assertAnswer(
        one.exclusionPolicy(), QActionGroup.ExclusionPolicy.Exclusive)
    self.assertAnswer(
        other.exclusionPolicy(), QActionGroup.ExclusionPolicy.Exclusive)

  def test_set_enabled(self) -> None:
    """What 'setEnabled' answers."""
    one, other = self.one, self.other
    #  void QActionGroup::setEnabled(bool a0)
    one.setEnabled(True)
    other.setEnabled(False)
    self.assertAnswer(other.isEnabled(), False)

  def test_set_disabled(self) -> None:
    """What 'setDisabled' answers."""
    one, other = self.one, self.other
    #  void QActionGroup::setDisabled(bool b)
    one.setDisabled(True)
    self.assertAnswer(one.isEnabled(), False)
    other.setDisabled(False)

  def test_set_visible(self) -> None:
    """What 'setVisible' answers."""
    one, other = self.one, self.other
    #  void QActionGroup::setVisible(bool a0)
    one.setVisible(True)
    other.setVisible(False)
    self.assertAnswer(other.isVisible(), False)

  def test_set_exclusive(self) -> None:
    """What 'setExclusive' answers."""
    one, other = self.one, self.other
    #  void QActionGroup::setExclusive(bool a0)
    one.setExclusive(True)
    other.setExclusive(False)
    self.assertAnswer(other.isExclusive(), False)
    self.assertAnswer(
        other.exclusionPolicy(), QActionGroup.ExclusionPolicy.NULL)

  def test_set_exclusion_policy(self) -> None:
    """What 'setExclusionPolicy' answers."""
    one, other = self.one, self.other
    #  void QActionGroup::setExclusionPolicy(ExclusionPolicy policy)
    one.setExclusionPolicy(QActionGroup.ExclusionPolicy.Exclusive)
    other.setExclusionPolicy(QActionGroup.ExclusionPolicy.ExclusiveOptional)
    self.assertAnswer(
        other.exclusionPolicy(),
        QActionGroup.ExclusionPolicy.ExclusiveOptional)

  def test_made(self) -> None:
    """What a new QActionGroup answers."""
    #  QActionGroup::QActionGroup(QObject *parent)
    parent3 = QObject()
    made = QActionGroup(parent3)
    parent4 = QObject()
    made = QActionGroup(parent4)

  def test_add_action(self) -> None:
    """What 'addAction' answers."""
    one, other = self.one, self.other
    #  QAction *QActionGroup::addAction(QAction *a)
    a = QAction('Hello World')
    self.assertIs(type(one.addAction(a)), QAction)
    self.assertEqual(len(one.actions()), 1)
    a2 = QAction('abcdefgh')
    self.assertIs(type(other.addAction(a2)), QAction)
    self.assertEqual(len(other.actions()), 1)
    #  QAction *QActionGroup::addAction(const QString &text)
    self.assertIs(type(one.addAction('Hello World')), QAction)
    self.assertEqual(len(one.actions()), 2)
    self.assertEqual(len(one.children()), 1)
    self.assertIs(type(other.addAction('abcdefgh')), QAction)
    self.assertEqual(len(other.actions()), 2)
    self.assertEqual(len(other.children()), 1)
    #  QAction *QActionGroup::addAction(const QIcon &icon, const QString
    #      &text)
    self.assertIs(type(one.addAction(QIcon(), 'Hello World')), QAction)
    self.assertEqual(len(one.actions()), 3)
    self.assertEqual(len(one.children()), 2)
    self.assertIs(type(other.addAction(QIcon(), 'abcdefgh')), QAction)
    self.assertEqual(len(other.actions()), 3)
    self.assertEqual(len(other.children()), 2)

  def test_remove_action(self) -> None:
    """What 'removeAction' answers."""
    one, other = self.one, self.other
    #  void QActionGroup::removeAction(QAction *a)
    a = QAction('Hello World')
    one.removeAction(a)
    a2 = QAction('abcdefgh')
    other.removeAction(a2)

  def test_triggered(self) -> None:
    """What 'triggered' answers."""
    one, other = self.one, self.other
    #  void QActionGroup::triggered(QAction *a0)
    a0 = QAction('Hello World')
    self.assertEmits(one.triggered, (a0,), (a0,))
    a02 = QAction('abcdefgh')
    self.assertEmits(other.triggered, (a02,), (a02,))

  def test_hovered(self) -> None:
    """What 'hovered' answers."""
    one, other = self.one, self.other
    #  void QActionGroup::hovered(QAction *a0)
    a0 = QAction('Hello World')
    self.assertEmits(one.hovered, (a0,), (a0,))
    a02 = QAction('abcdefgh')
    self.assertEmits(other.hovered, (a02,), (a02,))
