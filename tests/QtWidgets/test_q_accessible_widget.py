"""
TestQAccessibleWidget asks each function of QAccessibleWidget what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QRect, QStringList
from cutienator.QtGui import QAccessible, QColor
from cutienator.QtWidgets import QAccessibleWidget, QAccessibleWidgetV2
from cutienator.QtWidgets import QApplication, QWidget

from tests.charon_test import CharonTest


class TestQAccessibleWidget(CharonTest):
  """The functions of QAccessibleWidget."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAccessibleWidgetV2(QWidget())
    self.other = QAccessibleWidgetV2(QWidget())

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QAccessibleWidget::isValid() const
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(other.isValid(), True)

  def test_window(self) -> None:
    """What 'window' answers."""
    one, other = self.one, self.other
    #  QWindow *QAccessibleWidget::window() const
    self.assertIsNone(one.window())
    self.assertIsNone(other.window())

  def test_child_count(self) -> None:
    """What 'childCount' answers."""
    one, other = self.one, self.other
    #  int QAccessibleWidget::childCount() const
    self.assertAnswer(one.childCount(), 0)
    self.assertAnswer(other.childCount(), 0)

  def test_focus_child(self) -> None:
    """What 'focusChild' answers."""
    one, other = self.one, self.other
    #  QAccessibleInterface *QAccessibleWidget::focusChild() const
    self.assertIsNone(one.focusChild())
    self.assertIsNone(other.focusChild())

  def test_rect(self) -> None:
    """What 'rect' answers."""
    one, other = self.one, self.other
    #  QRect QAccessibleWidget::rect() const
    self.assertAnswer(one.rect(), QRect(0, 0, 0, 0))
    self.assertAnswer(other.rect(), QRect(0, 0, 0, 0))

  def test_parent(self) -> None:
    """What 'parent' answers."""
    one, other = self.one, self.other
    #  QAccessibleInterface *QAccessibleWidget::parent() const
    self.assertIsNotNone(one.parent())
    self.assertIsNotNone(other.parent())

  def test_child(self) -> None:
    """What 'child' answers."""
    one, other = self.one, self.other
    #  QAccessibleInterface *QAccessibleWidget::child(int index) const
    self.assertIsNone(one.child(2))
    self.assertIsNone(other.child(3))

  def test_text(self) -> None:
    """What 'text' answers."""
    one, other = self.one, self.other
    #  QString QAccessibleWidget::text(QAccessible::Text t) const
    self.assertAnswer(one.text(QAccessible.Text.Description), '')
    self.assertAnswer(other.text(QAccessible.Text.UserText), '')

  def test_role(self) -> None:
    """What 'role' answers."""
    one, other = self.one, self.other
    #  QAccessible::Role QAccessibleWidget::role() const
    self.assertAnswer(one.role(), QAccessible.Role.Client)
    self.assertAnswer(other.role(), QAccessible.Role.Client)

  def test_foreground_color(self) -> None:
    """What 'foregroundColor' answers."""
    one, other = self.one, self.other
    #  QColor QAccessibleWidget::foregroundColor() const
    self.assertAnswer(one.foregroundColor(), QColor(0, 0, 0, 255))
    self.assertAnswer(other.foregroundColor(), QColor(0, 0, 0, 255))

  def test_background_color(self) -> None:
    """What 'backgroundColor' answers."""
    one, other = self.one, self.other
    #  QColor QAccessibleWidget::backgroundColor() const
    self.assertAnswer(one.backgroundColor(), QColor(239, 239, 239, 255))
    self.assertAnswer(other.backgroundColor(), QColor(239, 239, 239, 255))

  def test_action_names(self) -> None:
    """What 'actionNames' answers."""
    one, other = self.one, self.other
    #  QStringList QAccessibleWidget::actionNames() const
    self.assertAnswer(one.actionNames(), QStringList([]))
    self.assertAnswer(other.actionNames(), QStringList([]))

  def test_key_bindings_for_action(self) -> None:
    """What 'keyBindingsForAction' answers."""
    one, other = self.one, self.other
    #  QStringList QAccessibleWidget::keyBindingsForAction(const QString
    #      &actionName) const
    self.assertAnswer(
        one.keyBindingsForAction('Hello World'), QStringList([]))
    self.assertAnswer(
        other.keyBindingsForAction('abcdefgh'), QStringList([]))

  def test_widget(self) -> None:
    """What 'widget' answers."""
    one, other = self.one, self.other
    #  QWidget *QAccessibleWidget::widget() const
    self.assertIs(type(one.widget()), QWidget)
    self.assertIs(type(other.widget()), QWidget)

  def test_parent_object(self) -> None:
    """What 'parentObject' answers."""
    one, other = self.one, self.other
    #  QObject *QAccessibleWidget::parentObject() const
    self.assertIs(type(one.parentObject()), QApplication)
    self.assertIs(type(other.parentObject()), QApplication)

  def test_made(self) -> None:
    """What a new QAccessibleWidget answers."""
    #  QAccessibleWidget::QAccessibleWidget(QWidget *o, QAccessible::Role r)
    o5 = QWidget()
    made = QAccessibleWidget(o5, QAccessible.Role.TitleBar)
    o6 = QWidget()
    made = QAccessibleWidget(o6, QAccessible.Role.UserRole)
    o7 = QWidget()
    made = QAccessibleWidget(o7)
    #  QAccessibleWidget::QAccessibleWidget(QWidget *o, QAccessible::Role r,
    #      const QString &name)
    o8 = QWidget()
    made = QAccessibleWidget(o8, QAccessible.Role.TitleBar, 'Hello World')
    o9 = QWidget()
    made = QAccessibleWidget(o9, QAccessible.Role.UserRole, 'abcdefgh')

  def test_interface_cast(self) -> None:
    """What 'interface_cast' answers."""
    one, other = self.one, self.other
    #  void *QAccessibleWidget::interface_cast(QAccessible::InterfaceType t)
    one.interface_cast(QAccessible.InterfaceType.EditableTextInterface)
    other.interface_cast(QAccessible.InterfaceType.ViewportInterface)

  def test_do_action(self) -> None:
    """What 'doAction' answers."""
    one, other = self.one, self.other
    #  void QAccessibleWidget::doAction(const QString &actionName)
    one.doAction('Hello World')
    other.doAction('abcdefgh')

  def test_add_controlling_signal(self) -> None:
    """What 'addControllingSignal' answers."""
    one, other = self.one, self.other
    #  void QAccessibleWidget::addControllingSignal(const QString &signal)
    one.addControllingSignal('Hello World')
    other.addControllingSignal('abcdefgh')

class TestQAccessibleWidgetOfQt(TestQAccessibleWidget):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
