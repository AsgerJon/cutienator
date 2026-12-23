"""
TestLedgerEldritchPlatformMenu tests what was written by hand on 2026-12-15
for the menu Qt's platform has behind a QMenu: QPlatformMenu,
QPlatformMenuItem and QPlatformMenuBar of QtGui, 'platformMenu' and
'setPlatformMenu' of QMenu, and 'platformMenuBar' of QMenuBar. They run
against the real target files on Qt's platform 'offscreen', which has no
menus of its own: so the menus here are of classes of Python, which QMenu
fills and Qt removes. That the functions reach a menu the system made is
shown by having C++ call those of a class of Python in its place.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import json
import os
import re
import subprocess
import sys
import weakref
from typing import TYPE_CHECKING
from unittest import mock

from worktoy.waitaminute import TypeException
from worktoy.waitaminute.dispatch import DispatchException
from worktoy.waitaminute.meta import MissingImplementation
from worktoy.work_test import BaseTest

from cutienator.cute import CuteMixin
from cutienator.occult import Rituals, Ugly
from cutienator.QtCore import QCoreApplication, QEvent, QObject, QRect
from cutienator.QtGui import QAction, QActionGroup, QColor, QFont
from cutienator.QtGui import QGuiApplication
from cutienator.QtGui import QIcon, QKeySequence, QPixmap, QPlatformMenu
from cutienator.QtGui import QPlatformMenuBar, QPlatformMenuItem, QWindow
from cutienator.QtWidgets import QApplication, QMenu, QMenuBar

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RITUALS = os.path.join(ROOT, 'src', 'cutienator', 'occult', 'rituals')

#  The abstract methods of each class, with something each takes.
_ITEM = (
  ('setText', 'a'), ('setIcon', QIcon), ('setMenu', None),
  ('setVisible', True), ('setIsSeparator', True), ('setFont', QFont),
  ('setRole', QPlatformMenuItem.MenuRole.CopyRole), ('setCheckable', True),
  ('setChecked', True), ('setShortcut', QKeySequence),
  ('setEnabled', False), ('setIconSize', 24),
)
_MENU = (
  ('syncSeparatorsCollapsible', True), ('setText', 'a'), ('setIcon', QIcon),
  ('setEnabled', False), ('setVisible', True),
)


def _noting(name: str) -> Callable:
  """A function of one argument that notes it in 'said' under its name."""

  def write(self: Any, value: Any) -> None:
    """Notes the value."""
    self.said[name] = value

  return write


class _Entry(QPlatformMenuItem):
  """An entry noting what it is told."""

  def __init__(self) -> None:
    """It was told nothing yet."""
    super().__init__()
    self.said = dict()

  setText = _noting('setText')
  setIcon = _noting('setIcon')
  setMenu = _noting('setMenu')
  setVisible = _noting('setVisible')
  setIsSeparator = _noting('setIsSeparator')
  setFont = _noting('setFont')
  setRole = _noting('setRole')
  setCheckable = _noting('setCheckable')
  setChecked = _noting('setChecked')
  setShortcut = _noting('setShortcut')
  setEnabled = _noting('setEnabled')
  setIconSize = _noting('setIconSize')
  setHasExclusiveGroup = _noting('setHasExclusiveGroup')
  setNativeContents = _noting('setNativeContents')


class _Menu(QPlatformMenu):
  """A menu keeping its entries in a list, and noting what it is told."""

  def __init__(self) -> None:
    """There is no entry yet."""
    super().__init__()
    self.items = []  # type: List[Any]
    self.calls = []  # type: List[Any]
    self.said = dict()

  syncSeparatorsCollapsible = _noting('syncSeparatorsCollapsible')
  setText = _noting('setText')
  setIcon = _noting('setIcon')
  setEnabled = _noting('setEnabled')
  setVisible = _noting('setVisible')

  def insertMenuItem(self, menuItem: Any, before: Any) -> None:
    """Puts the entry before another, or at the end."""
    self.calls.append(('insert', menuItem, before))
    place = len(self.items)
    if before is not None:
      place = self.items.index(before)
    self.items.insert(place, menuItem)

  def removeMenuItem(self, menuItem: Any) -> None:
    """Takes the entry out."""
    self.calls.append(('remove', menuItem))
    if menuItem is not None:
      self.items.remove(menuItem)

  def syncMenuItem(self, menuItem: Any) -> None:
    """Notes the entry."""
    self.calls.append(('sync', menuItem))

  def menuItemAt(self, position: int) -> Any:
    """The entry at a place."""
    if 0 <= position < len(self.items):
      return self.items[position]
    return None

  def menuItemForTag(self, tag: int) -> Any:
    """The entry of a number."""
    for item in self.items:
      if item.tag() == tag:
        return item
    return None

  def createMenuItem(self) -> Any:
    """An entry of Python's."""
    return _Entry()

  def createSubMenu(self) -> Any:
    """A menu like this one."""
    return _Menu()

  def texts(self) -> List[str]:
    """What the entries say."""
    return [item.said['setText'] for item in self.items]


class _Giving(_Menu):
  """A menu whose 'createMenuItem' gives or raises what it was told."""

  given = None  # type: Any

  def createMenuItem(self) -> Any:
    """Gives it or raises it."""
    if isinstance(self.given, BaseException):
      raise self.given
    return self.given


class _Bare(_Menu):
  """A menu that leaves 'createMenuItem' to Qt."""

  createMenuItem = QPlatformMenu.createMenuItem


class _Bar(QPlatformMenuBar):
  """A bar noting what it is told."""

  def __init__(self) -> None:
    """It was told nothing yet."""
    super().__init__()
    self.calls = []  # type: List[Any]
    self.menu = None  # type: Any

  def insertMenu(self, menu: Any, before: Any) -> None:
    """Notes both."""
    self.calls.append(('insert', menu, before))

  def removeMenu(self, menu: Any) -> None:
    """Notes the menu."""
    self.calls.append(('remove', menu))

  def syncMenu(self, menuItem: Any) -> None:
    """Notes the menu."""
    self.calls.append(('sync', menuItem))

  def handleReparent(self, newParentWindow: Any) -> None:
    """Notes the window."""
    self.calls.append(('window', newParentWindow))

  def menuForTag(self, tag: int) -> Any:
    """Gives the menu there is, for one number."""
    return self.menu if tag == 7 else None


def _asSystem() -> Any:
  """Has an object of a class of Python stand for one of the system's own:
  what cutienator calls on it reaches the class through C++."""
  return mock.patch.object(Ugly, 'isOurs', lambda self: False)


class TestLedgerEldritchPlatformMenu(BaseTest):
  """
  TestLedgerEldritchPlatformMenu tests the menu behind a QMenu.
  """

  @classmethod
  def setUpClass(cls) -> None:
    """Makes the application."""
    super().setUpClass()
    cls.app = QApplication.instance() or QApplication(sys.argv)

  def setUp(self) -> None:
    """Looks that nothing raised before is still kept."""
    super().setUp()
    self.assertFalse(Rituals.hasKeptException())

  @staticmethod
  def _let() -> None:
    """Lets Qt and Python remove what goes."""
    gc.collect()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
    Ugly.releaseGone()
    gc.collect()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The classes  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  def test_names(self) -> None:
    """Each class has the functions its docstring names, and says how many
    there are."""
    for cls, count, signals in (
        (QPlatformMenuItem, 20, ('activated', 'hovered')),
        (QPlatformMenu, 24, ('aboutToShow', 'aboutToHide')),
        (QPlatformMenuBar, 9, ())):
      told = cls.__doc__.partition('What exists')[2]
      told = told.partition('What to expect')[0]
      self.assertIn('%d names in all' % count, ' '.join(told.split()))
      names = re.findall(r"'(\w+)'", told.partition('names in all')[2])
      names = [name for name in names if name not in (
          'MenuRole', 'MenuType', '__init__')]
      self.assertEqual(len(names), count)
      for name in names:
        self.assertIn(name, cls.__dict__)
      self.assertEqual(cls.__dict__.get('__qt_signals__', ()), signals)
      self.assertTrue(issubclass(cls, QObject))

  def test_rituals(self) -> None:
    """Every ritual a class file names is in its sigil file, and C++ takes
    over every function of the table."""
    for cls, stem, count in (
        (QPlatformMenuItem, 'item', 23), (QPlatformMenu, '', 27),
        (QPlatformMenuBar, 'bar', 12)):
      tail = '_%s' % stem if stem else ''
      with open(os.path.join(
          RITUALS, 'QtGuiRituals', 'q_platform_menu%s.json' % tail)) as file:
        sigils = json.load(file)['sigils']
      self.assertEqual(len(sigils), count)
      module = sys.modules[cls.__module__]
      with open(module.__file__, encoding='utf-8') as file:
        text = file.read()
      named = {*re.findall(r"'(ritual_\w+)'", text)}
      self.assertFalse(named - {*sigils})
      left = {'ritual_method_list_%s' % cls.__name__}
      self.assertEqual({*sigils} - named, left)
      with open(os.path.join(
          RITUALS, 'QtGuiRituals', 'q_platform_menu%s.cpp' % tail)) as file:
        written = file.read().replace('"\n        "', '')
      for variants in cls.__virtual_functions__.values():
        for key, _, _ in variants:
          self.assertEqual(written.count('"%s"' % key), 1, key)

  def test_members(self) -> None:
    """The enumerating classes have Qt's numbers, and the roles those of
    QAction."""
    roles = QPlatformMenuItem.MenuRole
    self.assertEqual([role.value for role in roles], [*range(12)])
    for role in QAction.MenuRole:
      self.assertEqual(roles(role.value).name, role.name)
    self.assertEqual([one.value for one in QPlatformMenu.MenuType], [0, 1])

  def test_abstract(self) -> None:
    """None of the classes is made by itself, and an abstract method has no
    function of Qt's to run."""
    for cls in (QPlatformMenuItem, QPlatformMenu, QPlatformMenuBar):
      self.assertRaises(MissingImplementation, cls)
    for side, name, args in (
        (_Entry(), 'setText', ('a',)), (_Entry(), 'setMenu', (None,)),
        (_Menu(), 'setText', ('a',)), (_Menu(), 'menuItemAt', (0,)),
        (_Menu(), 'menuItemForTag', (0,)),
        (_Menu(), 'insertMenuItem', (None, None)),
        (_Bar(), 'menuForTag', (0,)), (_Bar(), 'removeMenu', (None,))):
      with self.assertRaises(NotImplementedError) as caught:
        getattr(super(type(side), side), name)(*args)
      self.assertIn("'%s'" % name, str(caught.exception))

  def test_written_by_qt(self) -> None:
    """What Qt writes itself runs on an object of a class of a program."""
    entry, side, bar = _Entry(), _Menu(), _Bar()
    for one in (entry, side):
      self.assertEqual(one.tag(), one.uglySide.getAddress())
      one.setTag(2 ** 63 + 5)
      self.assertEqual(one.tag(), 2 ** 63 + 5)
      self.assertRaises(OverflowError, one.setTag, -1)
    super(_Entry, entry).setNativeContents(5)
    super(_Entry, entry).setHasExclusiveGroup(True)
    self.assertEqual(entry.said, {})
    self.assertTrue(side.isEnabled())
    side.setMinimumWidth(40)
    side.setFont(QFont())
    side.setMenuType(QPlatformMenu.MenuType.EditMenu)
    side.dismiss()
    self.assertEqual(side.said, {})
    for window in (None, QWindow()):
      side.showPopup(window, QRect(0, 0, 5, 5), None)
      self.assertEqual(side.said, {'setVisible': True})
      side.said.clear()
    side.showPopup(None, QRect(), entry)
    self.assertIsNone(super(_Menu, side).createMenuItem())
    self.assertIsNone(super(_Menu, side).createSubMenu())
    self.assertIsNone(bar.parentWindow())
    self.assertIsNone(bar.createMenu())
    for one, cls in ((entry, 'QPlatformMenuItem'), (side, 'QPlatformMenu'),
                     (bar, 'QPlatformMenuBar')):
      meta = one.metaObject()
      self.assertEqual(meta.className(), type(one).__name__)
      self.assertEqual(meta.superClass().className(), cls)
      self.assertEqual(type(one).tr('word'), 'word')

  def test_without_application(self) -> None:
    """With no QGuiApplication the platform is not there to be asked, which
    ends a program of C++: None is given."""
    script = '\n'.join((
        'import sys', 'sys.path.insert(0, %r)' % os.path.join(ROOT, 'tests'),
        'import test_ledger_eldritch_platform_menu as here',
        'from cutienator.QtCore import QCoreApplication',
        'for _ in range(2):',
        '  side, bar = here._Bare(), here._Bar()',
        '  print(side.createMenuItem(), bar.createMenu(),',
        '        super(here._Menu, side).createSubMenu())',
        '  app = QCoreApplication(sys.argv)'))
    out = subprocess.run(
        [sys.executable, '-B', '-c', script], stdout=subprocess.PIPE,
        env={**os.environ, 'QT_QPA_PLATFORM': 'offscreen'}, timeout=120)
    self.assertEqual(out.returncode, 0)
    self.assertEqual(out.stdout.decode().split('\n')[:2],
                     ['None None None'] * 2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Behind a QMenu # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  def test_filled(self) -> None:
    """QMenu tells a menu every QAction it has, with all it shows, and what
    the entries were handed may be kept."""
    menu = QMenu()
    self.assertIsNone(menu.platformMenu())
    picture = QPixmap(16, 16)
    picture.fill(QColor('red'))
    first = menu.addAction('Open')
    first.setShortcut(QKeySequence('Ctrl+O'))
    first.setIcon(QIcon(picture))
    first.setMenuRole(QAction.MenuRole.AboutRole)
    menu.addSeparator()
    group = QActionGroup(menu)
    last = menu.addAction('Close')
    last.setCheckable(True)
    last.setChecked(True)
    last.setEnabled(False)
    group.addAction(last)
    side = _Menu()
    menu.setPlatformMenu(side)
    self.assertIs(menu.platformMenu(), side)
    self._let()
    self.assertEqual(side.texts(), ['Open', '', 'Close'])
    one, line, two = (item.said for item in side.items)
    self.assertEqual(one['setShortcut'].toString(), 'Ctrl+O')
    self.assertFalse(one['setIcon'].isNull())
    self.assertEqual(one['setIcon'].pixmap(16, 16).width(), 16)
    self.assertIs(one['setRole'], QPlatformMenuItem.MenuRole.AboutRole)
    self.assertIsNone(one['setMenu'])
    self.assertIsInstance(one['setFont'].family(), str)
    self.assertEqual([x['setIsSeparator'] for x in (one, line, two)],
                     [False, True, False])
    self.assertEqual([x['setChecked'] for x in (one, line, two)],
                     [False, False, True])
    self.assertEqual([x['setEnabled'] for x in (one, two)], [True, False])
    self.assertEqual([x['setHasExclusiveGroup'] for x in (one, two)],
                     [False, True])
    self.assertGreater(one['setIconSize'], 0)
    self.assertEqual(
        side.said, {'syncSeparatorsCollapsible': True, 'setEnabled': True})
    menu.setPlatformMenu(None)
    self.assertIsNone(menu.platformMenu())

  def test_changes(self) -> None:
    """Each change of the QMenu is told, and an entry is gone once its
    QAction left."""
    menu = QMenu()
    first = menu.addAction('a')
    last = menu.addAction('c')
    side = _Menu()
    menu.setPlatformMenu(side)
    entry = side.items[0]
    side.calls.clear()
    first.setText('A')
    self.assertEqual(side.calls, [('sync', entry)])
    between = QAction('b', menu)
    menu.insertAction(last, between)
    self.assertEqual(side.texts(), ['A', 'b', 'c'])
    self.assertIs(side.calls[-1][2], side.items[2])
    side.calls.clear()
    menu.removeAction(first)
    self.assertEqual(side.calls, [('remove', entry)])
    self.assertRaises(RuntimeError, entry.tag)
    self.assertEqual(side.texts(), ['b', 'c'])
    menu.setEnabled(False)
    menu.setSeparatorsCollapsible(False)
    self.assertEqual(side.said, {
        'syncSeparatorsCollapsible': False, 'setEnabled': False})
    menu.setPlatformMenu(None)

  def test_menu_in_menu(self) -> None:
    """A QMenu in the QMenu gets the menu 'createSubMenu' gives."""
    menu = QMenu()
    inner = menu.addMenu('more')
    inner.addAction('x')
    side = _Menu()
    menu.setPlatformMenu(side)
    under = inner.platformMenu()
    self.assertIsInstance(under, _Menu)
    self.assertIs(side.items[0].said['setMenu'], under)
    self.assertEqual(under.texts(), ['x'])
    inner.addAction('y')
    self.assertEqual(under.texts(), ['x', 'y'])
    menu.setPlatformMenu(None)

  def test_signals(self) -> None:
    """An entry triggers its QAction, and a menu has its QMenu tell that it
    is shown."""
    menu = QMenu()
    action = menu.addAction('a')
    side = _Menu()
    menu.setPlatformMenu(side)
    seen = []  # type: List[str]
    action.triggered.connect(lambda checked=False: seen.append('picked'))
    action.hovered.connect(lambda: seen.append('pointed at'))
    menu.aboutToShow.connect(lambda: seen.append('shown'))
    menu.aboutToHide.connect(lambda: seen.append('hidden'))
    side.aboutToShow.emit()
    side.items[0].hovered.emit()
    side.items[0].activated.emit()
    side.aboutToHide.emit()
    self.assertEqual(seen, ['shown', 'hidden'])
    self.app.processEvents()
    self.assertEqual(seen[2:], ['pointed at', 'picked'])
    menu.setPlatformMenu(None)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Who removes it # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  def test_removed_by_qt(self) -> None:
    """The menu is Qt's: kept while its QMenu has it, gone as another takes
    its place and with the QMenu."""
    menu = QMenu()
    menu.addAction('a')
    side = weakref.ref(_Menu())
    self._let()
    self.assertIsNone(side())
    made = _Menu()
    side = weakref.ref(made)
    menu.setPlatformMenu(made)
    del made
    self._let()
    self.assertIs(menu.platformMenu(), side())
    self.assertEqual(side().texts(), ['a'])
    made = _Menu()
    menu.setPlatformMenu(made)
    self._let()
    self.assertIsNone(side())
    side = weakref.ref(made)
    del made
    menu.deleteLater()
    del menu
    self._let()
    self.assertIsNone(side())

  def test_entries_with_parent(self) -> None:
    """An entry whose parent is its menu goes with the menu."""
    menu = QMenu()
    menu.addAction('a')
    side = _Menu()
    menu.setPlatformMenu(side)
    entry = side.items[0]
    entry.setParent(side)
    menu.setPlatformMenu(None)
    self.assertRaises(RuntimeError, side.tag)
    self.assertRaises(RuntimeError, entry.tag)

  def test_same_again(self) -> None:
    """The one that is there already is refused, as Qt removes it and goes
    on with it: the program ended. One with a parent stays."""
    menu = QMenu()
    menu.addAction('a')
    side = _Menu()
    menu.setPlatformMenu(side)
    with self.assertRaises(ValueError) as caught:
      menu.setPlatformMenu(side)
    self.assertIn("'_Menu' is behind this QMenu already", str(
        caught.exception))
    self.assertIs(menu.platformMenu(), side)
    holder = QObject()
    side.setParent(holder)
    menu.setPlatformMenu(side)
    menu.setPlatformMenu(None)
    self.assertIs(side.parent(), holder)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  What QMenu reads without looking # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  def test_no_entry_to_give(self) -> None:
    """A menu with no entry to give is refused, as is one 'createSubMenu'
    gives. QMenu ended the program at the first QAction."""
    menu = QMenu()
    menu.addAction('a')
    with self.assertRaises(TypeError) as caught:
      menu.setPlatformMenu(_Bare())
    self.assertIn("'_Bare' writes no 'createMenuItem'", str(
        caught.exception))
    self.assertIsNone(menu.platformMenu())
    self.assertRaises(DispatchException, menu.setPlatformMenu, 'a')

    class Outer(_Menu):
      """A menu giving one with no entry to give."""

      def createSubMenu(self) -> Any:
        """Gives it."""
        return _Bare()

    menu = QMenu()
    inner = menu.addMenu('more')
    inner.addAction('x')
    with self.assertRaises(TypeError) as caught:
      menu.setPlatformMenu(Outer())
    self.assertIn("'_Bare' writes no 'createMenuItem'", str(
        caught.exception))
    self.assertIsNone(inner.platformMenu())
    menu.setPlatformMenu(None)

  def test_platform_gives_entries(self) -> None:
    """Where the platform has menus of its own, a class may leave the entry
    to it. What is asked for to find out is removed again."""
    side, entry = _Bare(), _Entry()
    gone = weakref.ref(entry)
    with mock.patch.object(
        QPlatformMenuItem, '_cuteAt', lambda address: entry):
      side._checkItems()
    del entry
    self._let()
    self.assertIsNone(gone())
    with _asSystem():
      side._checkItems()

  def test_entry_refused(self) -> None:
    """What 'createMenuItem' raises, or gives that is no entry, is raised
    where the QMenu was told, and the QMenu goes on."""
    side = _Giving()
    menu = QMenu()
    menu.setPlatformMenu(side)
    for given, refusal, words in (
        (ValueError('mine'), ValueError, 'mine'),
        (None, TypeError, "'_Giving.createMenuItem' gave None"),
        ('a', TypeError, "has to give 'QPlatformMenuItem'")):
      side.given = given
      with self.assertRaises(refusal) as caught:
        menu.addAction('a')
      self.assertIn(words, str(caught.exception))
      self.assertEqual(side.items, [])
    self.assertEqual(len(menu.actions()), 3)
    side.calls.clear()
    menu.removeAction(menu.actions()[0])
    self.assertEqual(side.calls, [('remove', None)])
    side.given = _Entry()
    menu.addAction('b')
    self.assertEqual(side.texts(), ['b'])
    menu.setPlatformMenu(None)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  A menu the system made # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  def test_calls_reach_the_system(self) -> None:
    """On an eldritch object each function reaches the class C++ has it of,
    with what it was handed."""
    for make, wanted in ((_Entry, _ITEM), (_Menu, _MENU)):
      side = make()
      base = super(make, side)
      for name, value in wanted:
        value = value() if isinstance(value, type) else value
        with _asSystem():
          getattr(base, name)(value)
        if value is None or isinstance(value, (bool, int, str)):
          self.assertEqual(side.said[name], value)
        else:
          self.assertIs(side.said[name], value)

  def test_entries_of_the_system(self) -> None:
    """Entries and menus are handed on, and looked up, by their objects."""
    side, entry, other, bar = _Menu(), _Entry(), _Entry(), _Bar()
    window, base, above = QWindow(), super(_Menu, side), super(_Bar, bar)
    with _asSystem():
      base.insertMenuItem(entry, None)
      base.insertMenuItem(other, entry)
      base.syncMenuItem(entry)
      self.assertIs(base.menuItemAt(1), entry)
      self.assertIsNone(base.menuItemAt(2))
      self.assertIs(base.menuItemForTag(other.tag()), other)
      base.removeMenuItem(entry)
      super(_Entry, entry).setMenu(side)
      base.showPopup(window, QRect(), other)
      above.insertMenu(side, None)
      above.insertMenu(side, side)
      above.syncMenu(side)
      above.removeMenu(side)
      above.handleReparent(window)
      above.handleReparent(None)
      bar.menu = side
      self.assertIs(above.menuForTag(7), side)
      self.assertIsNone(above.menuForTag(8))
    self.assertEqual(side.calls, [
        ('insert', entry, None), ('insert', other, entry), ('sync', entry),
        ('remove', entry)])
    self.assertIs(entry.said['setMenu'], side)
    self.assertEqual(bar.calls, [
        ('insert', side, None), ('insert', side, side), ('sync', side),
        ('remove', side), ('window', window), ('window', None)])

  def test_only_its_own(self) -> None:
    """The classes of the system take what they are handed for their own
    without looking: nothing else is handed to them."""
    handed = QPlatformMenuItem._handedTo
    self.assertIsNone(handed('before', None, QPlatformMenuItem, True))
    for given in (None, 'a', _Menu()):
      with self.assertRaises(TypeException):
        handed('menuItem', given, QPlatformMenuItem)
    with self.assertRaises(TypeError) as caught:
      handed('menuItem', _Entry(), QPlatformMenuItem)
    self.assertIn("'menuItem' is a '_Entry' Python made", str(
        caught.exception))

  def test_popup_on_windows(self) -> None:
    """Windows reads what is behind the window without looking."""
    window = QWindow()
    check = QPlatformMenu._checkPopup
    check(None)
    with mock.patch.object(
        QGuiApplication, 'platformName', lambda: 'windows'):
      for refused in (None, window):
        self.assertRaises(ValueError, check, refused)
      window.create()
      check(window)
    window.destroy()

  def test_bar(self) -> None:
    """The bar of the platform: none here. One there is is given as an
    object of the class."""
    bar = QMenuBar()
    self.assertIsNone(bar.platformMenuBar())
    made = _Bar()
    real = bar.uglySide
    side = mock.Mock(call=mock.Mock(
        return_value=made.uglySide.getAddress()))
    bar.__ugly_side__ = side
    self.assertIs(bar.platformMenuBar(), made)
    side.call.assert_called_once_with(
        'ritual_cute_menu_bar_platform_menu_bar')
    bar.__ugly_side__ = real
    self.assertIsNone(CuteMixin._cuteAt(None))
