"""
TestQAction asks each function of QAction what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QList, QObject, QVariant, Qt
from cutienator.QtGui import QAction, QActionGroup, QFont, QGuiApplication
from cutienator.QtGui import QIcon, QKeySequence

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
    #  QString QAction::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QAction.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QAction.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAction.tr('Hello World'), 'Hello World')
    self.assertAnswer(QAction.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QAction::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_associated_objects(self) -> None:
    """What 'associatedObjects' answers."""
    one, other = self.one, self.other
    #  QList<QObject *> QAction::associatedObjects() const
    self.assertEqual(len(one.associatedObjects()), 0)
    self.assertEqual(len(other.associatedObjects()), 0)

  def test_action_group(self) -> None:
    """What 'actionGroup' answers."""
    one, other = self.one, self.other
    #  QActionGroup *QAction::actionGroup() const
    self.assertIsNone(one.actionGroup())
    self.assertIsNone(other.actionGroup())

  def test_icon(self) -> None:
    """What 'icon' answers."""
    one, other = self.one, self.other
    #  QIcon QAction::icon() const
    given = one.icon()
    self.assertIs(type(given), QIcon)
    given = other.icon()
    self.assertIs(type(given), QIcon)

  def test_text(self) -> None:
    """What 'text' answers."""
    one, other = self.one, self.other
    #  QString QAction::text() const
    self.assertAnswer(one.text(), '')
    self.assertAnswer(other.text(), '')

  def test_icon_text(self) -> None:
    """What 'iconText' answers."""
    one, other = self.one, self.other
    #  QString QAction::iconText() const
    self.assertAnswer(one.iconText(), '')
    self.assertAnswer(other.iconText(), '')

  def test_tool_tip(self) -> None:
    """What 'toolTip' answers."""
    one, other = self.one, self.other
    #  QString QAction::toolTip() const
    self.assertAnswer(one.toolTip(), '')
    self.assertAnswer(other.toolTip(), '')

  def test_status_tip(self) -> None:
    """What 'statusTip' answers."""
    one, other = self.one, self.other
    #  QString QAction::statusTip() const
    self.assertAnswer(one.statusTip(), '')
    self.assertAnswer(other.statusTip(), '')

  def test_whats_this(self) -> None:
    """What 'whatsThis' answers."""
    one, other = self.one, self.other
    #  QString QAction::whatsThis() const
    self.assertAnswer(one.whatsThis(), '')
    self.assertAnswer(other.whatsThis(), '')

  def test_priority(self) -> None:
    """What 'priority' answers."""
    one, other = self.one, self.other
    #  Priority QAction::priority() const
    self.assertAnswer(one.priority(), QAction.Priority.NormalPriority)
    self.assertAnswer(other.priority(), QAction.Priority.NormalPriority)

  def test_is_separator(self) -> None:
    """What 'isSeparator' answers."""
    one, other = self.one, self.other
    #  bool QAction::isSeparator() const
    self.assertAnswer(one.isSeparator(), False)
    self.assertAnswer(other.isSeparator(), False)

  def test_shortcut(self) -> None:
    """What 'shortcut' answers."""
    one, other = self.one, self.other
    #  QKeySequence QAction::shortcut() const
    self.assertAnswer(one.shortcut(), QKeySequence())
    self.assertAnswer(other.shortcut(), QKeySequence())

  def test_shortcuts(self) -> None:
    """What 'shortcuts' answers."""
    one, other = self.one, self.other
    #  QList<QKeySequence> QAction::shortcuts() const
    self.assertAnswer(one.shortcuts(), QList[QKeySequence]([]))
    self.assertAnswer(other.shortcuts(), QList[QKeySequence]([]))

  def test_shortcut_context(self) -> None:
    """What 'shortcutContext' answers."""
    one, other = self.one, self.other
    #  Qt::ShortcutContext QAction::shortcutContext() const
    self.assertAnswer(
        one.shortcutContext(), Qt.ShortcutContext.WindowShortcut)
    self.assertAnswer(
        other.shortcutContext(), Qt.ShortcutContext.WindowShortcut)

  def test_auto_repeat(self) -> None:
    """What 'autoRepeat' answers."""
    one, other = self.one, self.other
    #  bool QAction::autoRepeat() const
    self.assertAnswer(one.autoRepeat(), True)
    self.assertAnswer(other.autoRepeat(), True)

  def test_is_checkable(self) -> None:
    """What 'isCheckable' answers."""
    one, other = self.one, self.other
    #  bool QAction::isCheckable() const
    self.assertAnswer(one.isCheckable(), False)
    self.assertAnswer(other.isCheckable(), False)

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  QVariant QAction::data() const
    self.assertAnswer(one.data(), QVariant())
    self.assertAnswer(other.data(), QVariant())

  def test_is_checked(self) -> None:
    """What 'isChecked' answers."""
    one, other = self.one, self.other
    #  bool QAction::isChecked() const
    self.assertAnswer(one.isChecked(), False)
    self.assertAnswer(other.isChecked(), False)

  def test_is_enabled(self) -> None:
    """What 'isEnabled' answers."""
    one, other = self.one, self.other
    #  bool QAction::isEnabled() const
    self.assertAnswer(one.isEnabled(), True)
    self.assertAnswer(other.isEnabled(), True)

  def test_is_visible(self) -> None:
    """What 'isVisible' answers."""
    one, other = self.one, self.other
    #  bool QAction::isVisible() const
    self.assertAnswer(one.isVisible(), True)
    self.assertAnswer(other.isVisible(), True)

  def test_menu_role(self) -> None:
    """What 'menuRole' answers."""
    one, other = self.one, self.other
    #  MenuRole QAction::menuRole() const
    self.assertAnswer(one.menuRole(), QAction.MenuRole.TextHeuristicRole)
    self.assertAnswer(other.menuRole(), QAction.MenuRole.TextHeuristicRole)

  def test_is_icon_visible_in_menu(self) -> None:
    """What 'isIconVisibleInMenu' answers."""
    one, other = self.one, self.other
    #  bool QAction::isIconVisibleInMenu() const
    self.assertAnswer(one.isIconVisibleInMenu(), True)
    self.assertAnswer(other.isIconVisibleInMenu(), True)

  def test_is_shortcut_visible_in_context_menu(self) -> None:
    """What 'isShortcutVisibleInContextMenu' answers."""
    one, other = self.one, self.other
    #  bool QAction::isShortcutVisibleInContextMenu() const
    self.assertAnswer(one.isShortcutVisibleInContextMenu(), True)
    self.assertAnswer(other.isShortcutVisibleInContextMenu(), True)

  def test_set_action_group(self) -> None:
    """What 'setActionGroup' answers."""
    one, other = self.one, self.other
    #  void QAction::setActionGroup(QActionGroup *group)
    group = QActionGroup(QObject())
    one.setActionGroup(group)
    group2 = QActionGroup(QObject())
    other.setActionGroup(group2)

  def test_set_icon(self) -> None:
    """What 'setIcon' answers."""
    one, other = self.one, self.other
    #  void QAction::setIcon(const QIcon &icon)
    one.setIcon(QIcon())
    other.setIcon(QIcon())

  def test_set_text(self) -> None:
    """What 'setText' answers."""
    one, other = self.one, self.other
    #  void QAction::setText(const QString &text)
    one.setText('Hello World')
    self.assertAnswer(one.text(), 'Hello World')
    self.assertAnswer(one.iconText(), 'Hello World')
    self.assertAnswer(one.toolTip(), 'Hello World')
    other.setText('abcdefgh')
    self.assertAnswer(other.text(), 'abcdefgh')
    self.assertAnswer(other.iconText(), 'abcdefgh')
    self.assertAnswer(other.toolTip(), 'abcdefgh')

  def test_set_icon_text(self) -> None:
    """What 'setIconText' answers."""
    one, other = self.one, self.other
    #  void QAction::setIconText(const QString &text)
    one.setIconText('Hello World')
    self.assertAnswer(one.text(), 'Hello World')
    self.assertAnswer(one.iconText(), 'Hello World')
    self.assertAnswer(one.toolTip(), 'Hello World')
    other.setIconText('abcdefgh')
    self.assertAnswer(other.text(), 'abcdefgh')
    self.assertAnswer(other.iconText(), 'abcdefgh')
    self.assertAnswer(other.toolTip(), 'abcdefgh')

  def test_set_tool_tip(self) -> None:
    """What 'setToolTip' answers."""
    one, other = self.one, self.other
    #  void QAction::setToolTip(const QString &tip)
    one.setToolTip('Hello World')
    self.assertAnswer(one.toolTip(), 'Hello World')
    other.setToolTip('abcdefgh')
    self.assertAnswer(other.toolTip(), 'abcdefgh')

  def test_set_status_tip(self) -> None:
    """What 'setStatusTip' answers."""
    one, other = self.one, self.other
    #  void QAction::setStatusTip(const QString &statusTip)
    one.setStatusTip('Hello World')
    self.assertAnswer(one.statusTip(), 'Hello World')
    other.setStatusTip('abcdefgh')
    self.assertAnswer(other.statusTip(), 'abcdefgh')

  def test_set_whats_this(self) -> None:
    """What 'setWhatsThis' answers."""
    one, other = self.one, self.other
    #  void QAction::setWhatsThis(const QString &what)
    one.setWhatsThis('Hello World')
    self.assertAnswer(one.whatsThis(), 'Hello World')
    other.setWhatsThis('abcdefgh')
    self.assertAnswer(other.whatsThis(), 'abcdefgh')

  def test_set_priority(self) -> None:
    """What 'setPriority' answers."""
    one, other = self.one, self.other
    #  void QAction::setPriority(Priority priority)
    one.setPriority(QAction.Priority.NormalPriority)
    other.setPriority(QAction.Priority.HighPriority)
    self.assertAnswer(other.priority(), QAction.Priority.HighPriority)

  def test_set_separator(self) -> None:
    """What 'setSeparator' answers."""
    one, other = self.one, self.other
    #  void QAction::setSeparator(bool b)
    one.setSeparator(True)
    self.assertAnswer(one.isSeparator(), True)
    other.setSeparator(False)

  def test_set_shortcut(self) -> None:
    """What 'setShortcut' answers."""
    one, other = self.one, self.other
    #  void QAction::setShortcut(const QKeySequence &shortcut)
    one.setShortcut(QKeySequence('Ctrl+A'))
    self.assertAnswer(one.shortcut(), QKeySequence('Ctrl+A'))
    self.assertAnswer(
        one.shortcuts(), QList[QKeySequence]([QKeySequence('Ctrl+A')]))
    other.setShortcut(QKeySequence('Alt+F4'))
    self.assertAnswer(other.shortcut(), QKeySequence('Alt+F4'))
    self.assertAnswer(
        other.shortcuts(), QList[QKeySequence]([QKeySequence('Alt+F4')]))

  def test_set_shortcuts(self) -> None:
    """What 'setShortcuts' answers."""
    one, other = self.one, self.other
    #  void QAction::setShortcuts(const QList<QKeySequence> &shortcuts)
    one.setShortcuts(
        QList[QKeySequence](
            [
                QKeySequence('Ctrl+A'),
                QKeySequence('Alt+F4'),
                QKeySequence('Ctrl+A')]))
    self.assertAnswer(one.shortcut(), QKeySequence('Ctrl+A'))
    self.assertAnswer(
        one.shortcuts(),
        QList[QKeySequence](
            [
                QKeySequence('Ctrl+A'),
                QKeySequence('Alt+F4'),
                QKeySequence('Ctrl+A')]))
    other.setShortcuts(
        QList[QKeySequence](
            [
                QKeySequence('Alt+F4'),
                QKeySequence('Ctrl+A'),
                QKeySequence('Alt+F4')]))
    self.assertAnswer(other.shortcut(), QKeySequence('Alt+F4'))
    self.assertAnswer(
        other.shortcuts(),
        QList[QKeySequence](
            [
                QKeySequence('Alt+F4'),
                QKeySequence('Ctrl+A'),
                QKeySequence('Alt+F4')]))
    #  void QAction::setShortcuts(QKeySequence::StandardKey a0)
    one.setShortcuts(QKeySequence.StandardKey.HelpContents)
    self.assertAnswer(one.shortcut(), QKeySequence('F1'))
    self.assertAnswer(
        one.shortcuts(),
        QList[QKeySequence]([QKeySequence('F1'), QKeySequence('Help')]))
    other.setShortcuts(QKeySequence.StandardKey.Cancel)
    self.assertAnswer(other.shortcut(), QKeySequence('Esc'))
    self.assertAnswer(
        other.shortcuts(),
        QList[QKeySequence]([QKeySequence('Esc'), QKeySequence('Cancel')]))

  def test_set_shortcut_context(self) -> None:
    """What 'setShortcutContext' answers."""
    one, other = self.one, self.other
    #  void QAction::setShortcutContext(Qt::ShortcutContext context)
    one.setShortcutContext(Qt.ShortcutContext.WindowShortcut)
    other.setShortcutContext(Qt.ShortcutContext.WidgetWithChildrenShortcut)
    self.assertAnswer(
        other.shortcutContext(),
        Qt.ShortcutContext.WidgetWithChildrenShortcut)

  def test_set_auto_repeat(self) -> None:
    """What 'setAutoRepeat' answers."""
    one, other = self.one, self.other
    #  void QAction::setAutoRepeat(bool a0)
    one.setAutoRepeat(True)
    other.setAutoRepeat(False)
    self.assertAnswer(other.autoRepeat(), False)

  def test_set_font(self) -> None:
    """What 'setFont' answers."""
    one, other = self.one, self.other
    #  void QAction::setFont(const QFont &font)
    one.setFont(QFont('Hello World', 12))
    self.assertAnswer(one.font(), QFont('Hello World', 12, 400, False))
    other.setFont(QFont('abcdefgh', 9, 75))
    self.assertAnswer(other.font(), QFont('abcdefgh', 9, 75, False))

  def test_set_checkable(self) -> None:
    """What 'setCheckable' answers."""
    one, other = self.one, self.other
    #  void QAction::setCheckable(bool a0)
    one.setCheckable(True)
    self.assertAnswer(one.isCheckable(), True)
    other.setCheckable(False)

  def test_set_data(self) -> None:
    """What 'setData' answers."""
    one, other = self.one, self.other
    #  void QAction::setData(const QVariant &var)
    one.setData(QVariant(5))
    self.assertAnswer(one.data(), QVariant(5))
    other.setData(QVariant('12'))
    self.assertAnswer(other.data(), QVariant('12'))

  def test_set_menu_role(self) -> None:
    """What 'setMenuRole' answers."""
    one, other = self.one, self.other
    #  void QAction::setMenuRole(MenuRole menuRole)
    one.setMenuRole(QAction.MenuRole.TextHeuristicRole)
    other.setMenuRole(QAction.MenuRole.QuitRole)
    self.assertAnswer(other.menuRole(), QAction.MenuRole.QuitRole)

  def test_set_icon_visible_in_menu(self) -> None:
    """What 'setIconVisibleInMenu' answers."""
    one, other = self.one, self.other
    #  void QAction::setIconVisibleInMenu(bool visible)
    one.setIconVisibleInMenu(True)
    other.setIconVisibleInMenu(False)
    self.assertAnswer(other.isIconVisibleInMenu(), False)

  def test_set_shortcut_visible_in_context_menu(self) -> None:
    """What 'setShortcutVisibleInContextMenu' answers."""
    one, other = self.one, self.other
    #  void QAction::setShortcutVisibleInContextMenu(bool show)
    one.setShortcutVisibleInContextMenu(True)
    other.setShortcutVisibleInContextMenu(False)
    self.assertAnswer(other.isShortcutVisibleInContextMenu(), False)

  def test_set_checked(self) -> None:
    """What 'setChecked' answers."""
    one, other = self.one, self.other
    #  void QAction::setChecked(bool a0)
    one.setChecked(True)
    other.setChecked(False)

  def test_set_enabled(self) -> None:
    """What 'setEnabled' answers."""
    one, other = self.one, self.other
    #  void QAction::setEnabled(bool a0)
    one.setEnabled(True)
    other.setEnabled(False)
    self.assertAnswer(other.isEnabled(), False)

  def test_set_disabled(self) -> None:
    """What 'setDisabled' answers."""
    one, other = self.one, self.other
    #  void QAction::setDisabled(bool b)
    one.setDisabled(True)
    self.assertAnswer(one.isEnabled(), False)
    other.setDisabled(False)

  def test_set_visible(self) -> None:
    """What 'setVisible' answers."""
    one, other = self.one, self.other
    #  void QAction::setVisible(bool a0)
    one.setVisible(True)
    other.setVisible(False)
    self.assertAnswer(other.isEnabled(), False)
    self.assertAnswer(other.isVisible(), False)

  def test_made(self) -> None:
    """What a new QAction answers."""
    #  QAction::QAction(QObject *parent)
    parent = QObject()
    made = QAction(parent)
    parent2 = QObject()
    made = QAction(parent2)
    made = QAction()
    #  QAction::QAction(const QString &text, QObject *parent)
    parent3 = QObject()
    made = QAction('Hello World', parent3)
    self.assertAnswer(made.text(), 'Hello World')
    self.assertAnswer(made.iconText(), 'Hello World')
    self.assertAnswer(made.toolTip(), 'Hello World')
    parent4 = QObject()
    made = QAction('abcdefgh', parent4)
    self.assertAnswer(made.text(), 'abcdefgh')
    self.assertAnswer(made.iconText(), 'abcdefgh')
    self.assertAnswer(made.toolTip(), 'abcdefgh')
    made = QAction('Hello World')
    self.assertAnswer(made.text(), 'Hello World')
    self.assertAnswer(made.iconText(), 'Hello World')
    self.assertAnswer(made.toolTip(), 'Hello World')
    #  QAction::QAction(const QIcon &icon, const QString &text, QObject
    #      *parent)
    parent5 = QObject()
    made = QAction(QIcon(), 'Hello World', parent5)
    self.assertAnswer(made.text(), 'Hello World')
    self.assertAnswer(made.iconText(), 'Hello World')
    self.assertAnswer(made.toolTip(), 'Hello World')
    parent6 = QObject()
    made = QAction(QIcon(), 'abcdefgh', parent6)
    self.assertAnswer(made.text(), 'abcdefgh')
    self.assertAnswer(made.iconText(), 'abcdefgh')
    self.assertAnswer(made.toolTip(), 'abcdefgh')
    made = QAction(QIcon(), 'Hello World')
    self.assertAnswer(made.text(), 'Hello World')
    self.assertAnswer(made.iconText(), 'Hello World')
    self.assertAnswer(made.toolTip(), 'Hello World')

  def test_activate(self) -> None:
    """What 'activate' answers."""
    one, other = self.one, self.other
    #  void QAction::activate(ActionEvent event)
    one.activate(QAction.ActionEvent.Hover)
    other.activate(QAction.ActionEvent.Hover)

  def test_show_status_text(self) -> None:
    """What 'showStatusText' answers."""
    one, other = self.one, self.other
    #  bool QAction::showStatusText(QObject *object)
    object = QObject()
    self.assertAnswer(one.showStatusText(object), True)
    object2 = QObject()
    self.assertAnswer(other.showStatusText(object2), True)
    object3 = QObject()
    self.assertAnswer(one.showStatusText(object3), True)
    object4 = QObject()
    self.assertAnswer(other.showStatusText(object4), True)
    self.assertAnswer(one.showStatusText(), False)

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QAction::event(QEvent *a0)
    a0 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(a0), False)
    a0 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(a0), False)
    a0 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(a0), False)
    a0 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(a0), False)

  def test_trigger(self) -> None:
    """What 'trigger' answers."""
    one, other = self.one, self.other
    #  void QAction::trigger()
    one.trigger()
    other.trigger()

  def test_hover(self) -> None:
    """What 'hover' answers."""
    one, other = self.one, self.other
    #  void QAction::hover()
    one.hover()
    other.hover()

  def test_toggle(self) -> None:
    """What 'toggle' answers."""
    one, other = self.one, self.other
    #  void QAction::toggle()
    one.toggle()
    other.toggle()

  def test_reset_enabled(self) -> None:
    """What 'resetEnabled' answers."""
    one, other = self.one, self.other
    #  void QAction::resetEnabled()
    one.resetEnabled()
    other.resetEnabled()

  def test_changed(self) -> None:
    """What 'changed' answers."""
    one, other = self.one, self.other
    #  void QAction::changed()
    self.assertEmits(one.changed, (), ())
    self.assertEmits(other.changed, (), ())

  def test_enabled_changed(self) -> None:
    """What 'enabledChanged' answers."""
    one, other = self.one, self.other
    #  void QAction::enabledChanged(bool enabled)
    self.assertEmits(one.enabledChanged, (True,), (True,))
    self.assertEmits(other.enabledChanged, (False,), (False,))

  def test_checkable_changed(self) -> None:
    """What 'checkableChanged' answers."""
    one, other = self.one, self.other
    #  void QAction::checkableChanged(bool checkable)
    self.assertEmits(one.checkableChanged, (True,), (True,))
    self.assertEmits(other.checkableChanged, (False,), (False,))

  def test_visible_changed(self) -> None:
    """What 'visibleChanged' answers."""
    one, other = self.one, self.other
    #  void QAction::visibleChanged()
    self.assertEmits(one.visibleChanged, (), ())
    self.assertEmits(other.visibleChanged, (), ())

  def test_triggered(self) -> None:
    """What 'triggered' answers."""
    one, other = self.one, self.other
    #  void QAction::triggered(bool checked)
    self.assertEmits(one.triggered, (True,), (True,))
    self.assertEmits(other.triggered, (False,), (False,))
    self.assertEmits(one.triggered, (), (False,))

  def test_hovered(self) -> None:
    """What 'hovered' answers."""
    one, other = self.one, self.other
    #  void QAction::hovered()
    self.assertEmits(one.hovered, (), ())
    self.assertEmits(other.hovered, (), ())

  def test_toggled(self) -> None:
    """What 'toggled' answers."""
    one, other = self.one, self.other
    #  void QAction::toggled(bool a0)
    self.assertEmits(one.toggled, (True,), (True,))
    self.assertEmits(other.toggled, (False,), (False,))

class TestQActionOfQt(TestQAction):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
