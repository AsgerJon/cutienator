"""
TestQAccessibleActionInterface asks each function of
QAccessibleActionInterface what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QAccessibleActionInterface, QGuiApplication

from tests.charon_test import CharonTest


class TestQAccessibleActionInterface(CharonTest):
  """The functions of QAccessibleActionInterface."""

  __needed_application__ = QGuiApplication


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAccessibleActionInterface::tr(const char *sourceText, const
    #      char *disambiguation, int n)
    self.assertAnswer(
        QAccessibleActionInterface.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QAccessibleActionInterface.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QAccessibleActionInterface.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAccessibleActionInterface.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_press_action(self) -> None:
    """What 'pressAction' answers."""
    #  const QString &QAccessibleActionInterface::pressAction()
    self.assertAnswer(QAccessibleActionInterface.pressAction(), 'Press')

  def test_increase_action(self) -> None:
    """What 'increaseAction' answers."""
    #  const QString &QAccessibleActionInterface::increaseAction()
    self.assertAnswer(
        QAccessibleActionInterface.increaseAction(), 'Increase')

  def test_decrease_action(self) -> None:
    """What 'decreaseAction' answers."""
    #  const QString &QAccessibleActionInterface::decreaseAction()
    self.assertAnswer(
        QAccessibleActionInterface.decreaseAction(), 'Decrease')

  def test_show_menu_action(self) -> None:
    """What 'showMenuAction' answers."""
    #  const QString &QAccessibleActionInterface::showMenuAction()
    self.assertAnswer(
        QAccessibleActionInterface.showMenuAction(), 'Show Menu')

  def test_set_focus_action(self) -> None:
    """What 'setFocusAction' answers."""
    #  const QString &QAccessibleActionInterface::setFocusAction()
    self.assertAnswer(
        QAccessibleActionInterface.setFocusAction(), 'Set Focus')

  def test_show_on_screen_action(self) -> None:
    """What 'showOnScreenAction' answers."""
    #  const QString &QAccessibleActionInterface::showOnScreenAction()
    self.assertAnswer(
        QAccessibleActionInterface.showOnScreenAction(), 'Show on Screen')

  def test_toggle_action(self) -> None:
    """What 'toggleAction' answers."""
    #  const QString &QAccessibleActionInterface::toggleAction()
    self.assertAnswer(QAccessibleActionInterface.toggleAction(), 'Toggle')

  def test_scroll_left_action(self) -> None:
    """What 'scrollLeftAction' answers."""
    #  QString QAccessibleActionInterface::scrollLeftAction()
    self.assertAnswer(
        QAccessibleActionInterface.scrollLeftAction(), 'Scroll Left')

  def test_scroll_right_action(self) -> None:
    """What 'scrollRightAction' answers."""
    #  QString QAccessibleActionInterface::scrollRightAction()
    self.assertAnswer(
        QAccessibleActionInterface.scrollRightAction(), 'Scroll Right')

  def test_scroll_up_action(self) -> None:
    """What 'scrollUpAction' answers."""
    #  QString QAccessibleActionInterface::scrollUpAction()
    self.assertAnswer(
        QAccessibleActionInterface.scrollUpAction(), 'Scroll Up')

  def test_scroll_down_action(self) -> None:
    """What 'scrollDownAction' answers."""
    #  QString QAccessibleActionInterface::scrollDownAction()
    self.assertAnswer(
        QAccessibleActionInterface.scrollDownAction(), 'Scroll Down')

  def test_next_page_action(self) -> None:
    """What 'nextPageAction' answers."""
    #  QString QAccessibleActionInterface::nextPageAction()
    self.assertAnswer(
        QAccessibleActionInterface.nextPageAction(), 'Next Page')

  def test_previous_page_action(self) -> None:
    """What 'previousPageAction' answers."""
    #  QString QAccessibleActionInterface::previousPageAction()
    self.assertAnswer(
        QAccessibleActionInterface.previousPageAction(), 'Previous Page')
