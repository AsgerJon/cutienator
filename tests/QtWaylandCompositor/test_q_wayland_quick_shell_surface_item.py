"""
TestQWaylandQuickShellSurfaceItem asks each function of
QWaylandQuickShellSurfaceItem what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtQuick import QQuickItem
from cutienator.QtWaylandCompositor import QWaylandIviSurface
from cutienator.QtWaylandCompositor import QWaylandQuickShellSurfaceItem

from tests.charon_test import CharonTest


class TestQWaylandQuickShellSurfaceItem(CharonTest):
  """The functions of QWaylandQuickShellSurfaceItem."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWaylandQuickShellSurfaceItem()
    self.other = QWaylandQuickShellSurfaceItem()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWaylandQuickShellSurfaceItem::tr(const char *s, const char
    #      *c, int n)
    self.assertAnswer(
        QWaylandQuickShellSurfaceItem.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QWaylandQuickShellSurfaceItem.tr('abcdefgh', 'x=1; y=2', 3),
        'abcdefgh')
    self.assertAnswer(
        QWaylandQuickShellSurfaceItem.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWaylandQuickShellSurfaceItem.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QWaylandQuickShellSurfaceItem::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_shell_surface(self) -> None:
    """What 'shellSurface' answers."""
    one, other = self.one, self.other
    #  QWaylandShellSurface *QWaylandQuickShellSurfaceItem::shellSurface()
    #      const
    self.assertIsNone(one.shellSurface())
    self.assertIsNone(other.shellSurface())

  def test_move_item(self) -> None:
    """What 'moveItem' answers."""
    one, other = self.one, self.other
    #  QQuickItem *QWaylandQuickShellSurfaceItem::moveItem() const
    self.assertIs(type(one.moveItem()), QWaylandQuickShellSurfaceItem)
    self.assertIs(type(other.moveItem()), QWaylandQuickShellSurfaceItem)

  def test_stays_on_top(self) -> None:
    """What 'staysOnTop' answers."""
    one, other = self.one, self.other
    #  bool QWaylandQuickShellSurfaceItem::staysOnTop() const
    self.assertAnswer(one.staysOnTop(), False)
    self.assertAnswer(other.staysOnTop(), False)

  def test_stays_on_bottom(self) -> None:
    """What 'staysOnBottom' answers."""
    one, other = self.one, self.other
    #  bool QWaylandQuickShellSurfaceItem::staysOnBottom() const
    self.assertAnswer(one.staysOnBottom(), False)
    self.assertAnswer(other.staysOnBottom(), False)

  def test_set_shell_surface(self) -> None:
    """What 'setShellSurface' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickShellSurfaceItem::setShellSurface(
    #      QWaylandShellSurface *shellSurface)
    shellSurface = QWaylandIviSurface()
    one.setShellSurface(shellSurface)
    self.assertEqual(len(one.children()), 1)
    shellSurface2 = QWaylandIviSurface()
    other.setShellSurface(shellSurface2)
    self.assertEqual(len(other.children()), 1)

  def test_set_move_item(self) -> None:
    """What 'setMoveItem' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickShellSurfaceItem::setMoveItem(QQuickItem *moveItem)
    moveItem = QQuickItem()
    one.setMoveItem(moveItem)
    moveItem2 = QQuickItem()
    other.setMoveItem(moveItem2)

  def test_set_auto_create_popup_items(self) -> None:
    """What 'setAutoCreatePopupItems' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickShellSurfaceItem::setAutoCreatePopupItems(bool
    #      enabled)
    one.setAutoCreatePopupItems(True)
    other.setAutoCreatePopupItems(False)

  def test_set_stays_on_top(self) -> None:
    """What 'setStaysOnTop' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickShellSurfaceItem::setStaysOnTop(bool on)
    one.setStaysOnTop(True)
    self.assertAnswer(one.staysOnTop(), True)
    other.setStaysOnTop(False)

  def test_set_stays_on_bottom(self) -> None:
    """What 'setStaysOnBottom' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickShellSurfaceItem::setStaysOnBottom(bool on)
    one.setStaysOnBottom(True)
    self.assertAnswer(one.staysOnBottom(), True)
    other.setStaysOnBottom(False)

  def test_made(self) -> None:
    """What a new QWaylandQuickShellSurfaceItem answers."""
    #  QWaylandQuickShellSurfaceItem::QWaylandQuickShellSurfaceItem(
    #      QQuickItem *parent)
    parent = QQuickItem()
    made = QWaylandQuickShellSurfaceItem(parent)
    parent2 = QQuickItem()
    made = QWaylandQuickShellSurfaceItem(parent2)
    made = QWaylandQuickShellSurfaceItem()

  def test_auto_create_popup_items(self) -> None:
    """What 'autoCreatePopupItems' answers."""
    one, other = self.one, self.other
    #  bool QWaylandQuickShellSurfaceItem::autoCreatePopupItems()
    self.assertAnswer(one.autoCreatePopupItems(), True)
    self.assertAnswer(other.autoCreatePopupItems(), True)

  def test_shell_surface_changed(self) -> None:
    """What 'shellSurfaceChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickShellSurfaceItem::shellSurfaceChanged()
    self.assertEmits(one.shellSurfaceChanged, (), ())
    self.assertEmits(other.shellSurfaceChanged, (), ())

  def test_move_item_changed(self) -> None:
    """What 'moveItemChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickShellSurfaceItem::moveItemChanged()
    self.assertEmits(one.moveItemChanged, (), ())
    self.assertEmits(other.moveItemChanged, (), ())

  def test_auto_create_popup_items_changed(self) -> None:
    """What 'autoCreatePopupItemsChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickShellSurfaceItem::autoCreatePopupItemsChanged()
    self.assertEmits(one.autoCreatePopupItemsChanged, (), ())
    self.assertEmits(other.autoCreatePopupItemsChanged, (), ())

  def test_stays_on_top_changed(self) -> None:
    """What 'staysOnTopChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickShellSurfaceItem::staysOnTopChanged()
    self.assertEmits(one.staysOnTopChanged, (), ())
    self.assertEmits(other.staysOnTopChanged, (), ())

  def test_stays_on_bottom_changed(self) -> None:
    """What 'staysOnBottomChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickShellSurfaceItem::staysOnBottomChanged()
    self.assertEmits(one.staysOnBottomChanged, (), ())
    self.assertEmits(other.staysOnBottomChanged, (), ())
