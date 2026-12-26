"""
Ledger P244: None where Qt reads through what it is handed. C++ takes nothing
for every object it is handed by its address, and 762 calls of the kind ended
the program, as 'stack.addWidget(None)'. The signatures take none there now:
what 'bin/dev_tooling/never_none.txt' names, an event and a QPainter.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import os
import re
import sys
from typing import Any, Dict, Iterator, List, Tuple
from unittest import TestCase

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BIN = os.path.join(ROOT, 'bin')
if BIN not in sys.path:
  sys.path.insert(0, BIN)

from cutienator.QtCore import QEvent, QModelIndex, QObject, QRect  # NOQA
from cutienator.QtGui import QFont, QStandardItemModel  # NOQA
from cutienator.QtGui import QTextCursor, QUndoGroup  # NOQA
from cutienator.QtWidgets import QApplication, QButtonGroup  # NOQA
from cutienator.QtWidgets import QGraphicsRectItem  # NOQA
from cutienator.QtWidgets import QGraphicsScene, QGraphicsView  # NOQA
from cutienator.QtWidgets import QItemDelegate, QLabel  # NOQA
from cutienator.QtWidgets import QMainWindow, QMenu, QMenuBar  # NOQA
from cutienator.QtWidgets import QPushButton, QSplitter  # NOQA
from cutienator.QtWidgets import QStackedWidget  # NOQA
from cutienator.QtWidgets import QStyleOption, QTableView  # NOQA
from cutienator.QtWidgets import QTextEdit, QWidget  # NOQA
from dev_tooling import FunctionPlan  # NOQA
from dev_tooling.class_tables import NEVER_NONE, QUIET_EVENTS  # NOQA
from dev_tooling.class_tables import TAKES_NO_EVENT  # NOQA

#  The abstract one of the class below takes None, so these must name it, and
#  they refuse it themselves (the ledger's P339).
REFUSED_INSIDE = ('createIntegration',)


class TestNoneRefused(TestCase):
  """What is said where a program hands over None."""

  @classmethod
  def setUpClass(cls) -> None:
    """There is one application."""
    cls.app = QApplication.instance() or QApplication([])

  def test_ordinary_calls(self) -> None:
    """Each ended the program."""
    window, scene, group = QMainWindow(), QGraphicsScene(), QButtonGroup()
    view, item = QGraphicsView(scene), QGraphicsRectItem()
    for name, call in dict(
        stack=lambda: QStackedWidget().addWidget(None),
        splitter=lambda: QSplitter().insertWidget(0, None),
        bar=lambda: QMenuBar().addMenu(None),
        menu=lambda: QMenu().insertMenu(None, None),
        tools=lambda: window.addToolBar(None),
        button=lambda: group.addButton(None),
        fit=lambda: view.fitInView(None),
        center=lambda: view.centerOn(None),
        render=lambda: scene.render(None),
        paint=lambda: item.paint(None, None, None),
        choice=lambda: QTableView().setSelectionModel(None),
        option=lambda: QStyleOption().initFrom(None),
        cursor=lambda: QTextCursor(None),
        font=lambda: QFont(QFont(), None),
        undo=lambda: QUndoGroup().addStack(None),
        event=lambda: QLabel('a').event(None),
        press=lambda: QPushButton('a').mousePressEvent(None),
        send=lambda: QApplication.sendEvent(window, None),
        filter=lambda: window.eventFilter(window, None)).items():
      with self.subTest(name):
        with self.assertRaises(TypeError):
          call()

  def test_events_with_nothing_in_them(self) -> None:
    """'self.resizeEvent(None)' lays out what a widget has; a class whose
    function of Qt reads the event refuses it, also by 'super()'."""
    laid = []  # type: List[Any]

    class Panel(QWidget):
      """A widget that lays itself out."""

      def resizeEvent(self, event: Any) -> None:
        """Called by Qt, and by the panel."""
        laid.append(event)
        super().resizeEvent(event)

    class Page(QTextEdit):
      """An editor that does the same."""

      def resizeEvent(self, event: Any) -> None:
        """Called by Qt, and by the page."""
        super().resizeEvent(event)

    Panel().resizeEvent(None)
    self.assertEqual(laid, [None])
    for name in ('showEvent', 'hideEvent', 'moveEvent', 'paintEvent',
                 'timerEvent', 'enterEvent', 'leaveEvent'):
      getattr(QWidget(), name)(None)
    for wrong in (Page(), QTextEdit()):
      with self.assertRaises(TypeError):
        wrong.resizeEvent(None)

  def test_where_none_is_right(self) -> None:
    """No model, no parent, no menu before which one is put."""
    view = QTableView()
    view.setModel(QStandardItemModel(1, 1))
    view.setModel(None)
    self.assertIsNone(view.model())
    menu, other = QMenu('a'), QMenu('b')
    menu.insertMenu(None, other)
    self.assertEqual(len(menu.actions()), 1)
    label = QLabel(None)
    label.setParent(None)
    self.assertIsNone(label.parent())

  def test_what_qt_hands_on_itself(self) -> None:
    """Qt edits a cell with no event, and a program hands that on."""
    given = []  # type: List[Any]

    class View(QTableView):
      """A table that looks on as a cell is edited."""

      def edit(self, *args: Any) -> Any:
        """Called by Qt."""
        given.append(args[-1])
        return super().edit(*args)

    model = QStandardItemModel(1, 1)
    view = View()
    view.setModel(model)
    view.show()
    QTableView.edit(view, model.index(0, 0))
    self.assertIn(None, given)
    delegate = QItemDelegate()
    self.assertIsInstance(delegate.textRectangle(
        None, QRect(0, 0, 50, 20), QFont(), 'text'), QRect)

  @staticmethod
  def _named(node: Any) -> str:
    """The last name of a class in a signature."""
    if isinstance(node, ast.Attribute):
      return node.attr
    return node.id if isinstance(node, ast.Name) else ''

  def _functions(self) -> Iterator[Tuple[str, Any, List[List[str]], str]]:
    """Each function of each class file that takes None somewhere: the file,
    the function, its signatures, and the ritual it calls."""
    top = os.path.join(ROOT, 'src', 'cutienator')
    for part in sorted(os.listdir(top)):
      if not part.startswith('Qt'):
        continue
      for folder, _, names in os.walk(os.path.join(top, part)):
        for name in sorted(names):
          if not name.endswith('.py'):
            continue
          path = os.path.join(folder, name)
          with open(path, encoding='utf-8') as file:
            text = file.read()
          if '(NoneType' not in text and ', NoneType' not in text:
            continue
          for node in ast.walk(ast.parse(text)):
            if not isinstance(node, ast.FunctionDef):
              continue
            forms = [
                [self._named(arg) for arg in one.args]
                for one in node.decorator_list if isinstance(one, ast.Call)
                and self._named(one.func) == 'overload']
            if not any('NoneType' in form for form in forms):
              continue
            called = [
                each.value for each in ast.walk(node)
                if isinstance(each, ast.Constant)
                and isinstance(each.value, str)
                and re.fullmatch(r'ritual_(?:own_)?_?Z\w+', each.value)]
            yield path, node, forms, called[0] if called else ''

  def test_every_class_file(self) -> None:
    """None is taken for no event, no painter, and nothing the table
    names."""
    found = []  # type: List[str]
    count = 0
    for path, node, forms, ritual in self._functions():
      count += 1
      if 'WrappedEvent' in ritual:
        #  By hand: a TypeError that says why.
        continue
      never = NEVER_NONE.get(re.sub('^ritual_(?:own_)?', '', ritual), ())
      gap = len(node.args.args) - len(node.args.defaults)
      for place in range(max(map(len, forms))):
        taken = {form[place] for form in forms if len(form) > place}
        if 'NoneType' not in taken or place + 1 >= gap:
          continue
        if node.name in QUIET_EVENTS:
          said = 'self._needEvent(' in '\n'.join(
              ast.unparse(line) for line in node.body)
          wrong = place in never and not said
        elif node.name in REFUSED_INSIDE:
          wrong = place in never and 'raise ValueError(' not in '\n'.join(
              ast.unparse(line) for line in node.body)
        else:
          wrong = place in never or (
              node.name not in TAKES_NO_EVENT and any(
                  each == 'QPainter' or each.endswith('Event')
                  for each in taken))
        if wrong:
          found.append('%s %s %d' % (
              os.path.basename(path), node.name, place))
    self.assertGreater(count, 1000)
    self.assertEqual(found, [])

  def test_what_class_generator_knows(self) -> None:
    """The rule the class files were changed by."""

    def says(ritual: str, name: str, place: int, holder: str,
             default: Any = None) -> bool:
      """What 'FunctionPlan' says of one argument."""
      plan = dict(ritualName=ritual, name=name)  # type: Dict[str, Any]
      return FunctionPlan.isNeverNone(
          plan, place, dict(default=default, holder=holder))

    stack = 'ritual_ZN14QStackedWidget12insertWidgetEiP7QWidget'
    self.assertTrue(says(stack, 'insertWidget', 1, 'QWidget'))
    self.assertFalse(says(stack, 'insertWidget', 0, 'QWidget'))
    self.assertFalse(says('ritual_a', 'setModel', 0, 'QAbstractItemModel'))
    self.assertTrue(says('ritual_a', 'keyPressEvent', 0, 'QKeyEvent'))
    self.assertTrue(says('ritual_a', 'draw', 0, 'QPainter'))
    self.assertFalse(says('ritual_a', 'resizeEvent', 0, 'QResizeEvent'))
    self.assertTrue(says('ritual_ZN9QTextEdit11resizeEventEP12QResizeEvent',
                         'resizeEvent', 0, 'QResizeEvent'))
    self.assertFalse(says('ritual_a', 'edit', 2, 'QEvent'))
    self.assertFalse(says('ritual_a', 'f', 0, 'QEvent', dict(text='None')))

  def test_an_event_that_is_one(self) -> None:
    """Goes where it went."""
    self.assertIsInstance(
        QObject().event(QEvent(QEvent.Type.User)), bool)
    self.assertIsInstance(
        QLabel('a').event(QEvent(QEvent.Type.User)), bool)
    self.assertFalse(QTableView().model() is not None)
    self.assertFalse(QModelIndex().isValid())
