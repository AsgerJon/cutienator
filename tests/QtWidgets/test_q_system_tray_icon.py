"""
TestQSystemTrayIcon asks each function of QSystemTrayIcon what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QIcon
from cutienator.QtWidgets import QApplication, QMenu, QSystemTrayIcon

from tests.charon_test import CharonTest


class TestQSystemTrayIcon(CharonTest):
  """The functions of QSystemTrayIcon."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSystemTrayIcon()
    self.other = QSystemTrayIcon()

  def test_context_menu(self) -> None:
    """What 'contextMenu' answers."""
    one, other = self.one, self.other
    #  QMenu *QSystemTrayIcon::contextMenu() const
    self.assertIsNone(one.contextMenu())
    self.assertIsNone(other.contextMenu())

  def test_icon(self) -> None:
    """What 'icon' answers."""
    one, other = self.one, self.other
    #  QIcon QSystemTrayIcon::icon() const
    given = one.icon()
    self.assertIs(type(given), QIcon)
    given = other.icon()
    self.assertIs(type(given), QIcon)

  def test_tool_tip(self) -> None:
    """What 'toolTip' answers."""
    one, other = self.one, self.other
    #  QString QSystemTrayIcon::toolTip() const
    self.assertAnswer(one.toolTip(), '')
    self.assertAnswer(other.toolTip(), '')

  def test_set_context_menu(self) -> None:
    """What 'setContextMenu' answers."""
    one, other = self.one, self.other
    #  void QSystemTrayIcon::setContextMenu(QMenu *menu)
    menu = QMenu()
    one.setContextMenu(menu)
    menu2 = QMenu()
    other.setContextMenu(menu2)

  def test_set_icon(self) -> None:
    """What 'setIcon' answers."""
    one, other = self.one, self.other
    #  void QSystemTrayIcon::setIcon(const QIcon &icon)
    one.setIcon(QIcon())
    other.setIcon(QIcon())

  def test_set_tool_tip(self) -> None:
    """What 'setToolTip' answers."""
    one, other = self.one, self.other
    #  void QSystemTrayIcon::setToolTip(const QString &tip)
    one.setToolTip('Hello World')
    self.assertAnswer(one.toolTip(), 'Hello World')
    other.setToolTip('abcdefgh')
    self.assertAnswer(other.toolTip(), 'abcdefgh')

  def test_made(self) -> None:
    """What a new QSystemTrayIcon answers."""
    #  QSystemTrayIcon::QSystemTrayIcon(QObject *parent)
    parent = QObject()
    made = QSystemTrayIcon(parent)
    parent2 = QObject()
    made = QSystemTrayIcon(parent2)
    made = QSystemTrayIcon()
    #  QSystemTrayIcon::QSystemTrayIcon(const QIcon &icon, QObject *parent)
    parent3 = QObject()
    made = QSystemTrayIcon(QIcon(), parent3)
    parent4 = QObject()
    made = QSystemTrayIcon(QIcon(), parent4)
    made = QSystemTrayIcon(QIcon())

  def test_activated(self) -> None:
    """What 'activated' answers."""
    one, other = self.one, self.other
    #  void QSystemTrayIcon::activated(QSystemTrayIcon::ActivationReason
    #      reason)
    self.assertEmits(
        one.activated,
        (QSystemTrayIcon.ActivationReason.Context,),
        (QSystemTrayIcon.ActivationReason.Context,))
    self.assertEmits(
        other.activated,
        (QSystemTrayIcon.ActivationReason.MiddleClick,),
        (QSystemTrayIcon.ActivationReason.MiddleClick,))

  def test_message_clicked(self) -> None:
    """What 'messageClicked' answers."""
    one, other = self.one, self.other
    #  void QSystemTrayIcon::messageClicked()
    self.assertEmits(one.messageClicked, (), ())
    self.assertEmits(other.messageClicked, (), ())

class TestQSystemTrayIconOfQt(TestQSystemTrayIcon):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
