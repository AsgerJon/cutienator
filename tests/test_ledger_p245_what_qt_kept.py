"""
Ledger P245: many a class of Qt keeps the bare address of an object it was
handed, and is not told as that goes. What it hands out is looked at first
now, and where Qt itself reads through it, it is let go of in time.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import subprocess
import sys
from typing import Any, Callable, List
from unittest import TestCase

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import QCoreApplication, QEvent, QObject  # NOQA
from cutienator.QtCore import Qt, QTimer  # NOQA
from cutienator.QtGui import QOpenGLContext, QStandardItemModel  # NOQA
from cutienator.QtGui import QTextDocument  # NOQA
from cutienator.QtWidgets import QApplication, QColumnView  # NOQA
from cutienator.QtWidgets import QGraphicsScene  # NOQA
from cutienator.QtWidgets import QGraphicsSceneDragDropEvent  # NOQA
from cutienator.QtWidgets import QGraphicsTextItem, QLabel  # NOQA
from cutienator.QtWidgets import QPlainTextDocumentLayout  # NOQA
from cutienator.QtWidgets import QPlainTextEdit, QStyleOption  # NOQA
from cutienator.QtWidgets import QTabWidget, QTableView, QTextEdit  # NOQA
from cutienator.QtWidgets import QComboBox, QHeaderView  # NOQA
from cutienator.QtWidgets import QLineEdit, QMainWindow  # NOQA
from cutienator.QtWidgets import QMenuBar, QPushButton  # NOQA
from cutienator.QtWidgets import QScrollBar, QSpinBox  # NOQA
from cutienator.QtWidgets import QTabBar, QTableWidget  # NOQA
from cutienator.QtWidgets import QTreeWidget, QWidget, QWizard  # NOQA
from cutienator.QtWidgets import QWizardPage  # NOQA
from cutienator.occult import Rituals  # NOQA


def _part(name: str) -> Any:
  """A part of Qt, or None where it is not here."""
  if name not in Rituals.getInstalledParts():
    return None
  return __import__('cutienator.%s' % name, fromlist=['x'])


class TestWhatQtKept(TestCase):
  """What is there once an object is gone that Qt kept."""

  @classmethod
  def setUpClass(cls) -> None:
    """There is one application."""
    cls.app = QApplication.instance() or QApplication([])

  def setUp(self) -> None:
    """Holds what fills freed memory again."""
    self.kept = []  # type: List[Any]

  def _remove(self, *objects: Any) -> None:
    """Has Qt remove some objects, and their memory filled again."""
    for each in objects:
      each.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
    self.kept.append([bytes(range(200)) + bytes([i]) for i in range(200)])

  def _look(self, widget: QWidget) -> None:
    """Has a widget drawn, which reads all it has."""
    widget.show()
    widget.adjustSize()
    self.app.processEvents()
    widget.grab()

  def test_what_is_handed_out(self) -> None:
    """None for an object that is gone, and itself for one that is there."""
    option, event = QStyleOption(), QGraphicsSceneDragDropEvent()
    context, shared = QOpenGLContext(), QOpenGLContext()
    widget, source = QLabel('a'), QLabel('b')
    option.initFrom(widget)
    event.setSource(source)
    context.setShareContext(shared)
    self.assertIs(option.styleObject, widget)
    self.assertIs(event.source(), source)
    self._remove(widget, source, shared)
    self.assertIsNone(option.styleObject)
    self.assertIsNone(event.source())
    self.assertIsNone(context.shareContext())

  def test_a_new_child_is_there(self) -> None:
    """Qt tells of a child before its constructor is through."""
    seen = []  # type: List[Any]

    class Parent(QObject):
      """An object that looks at its children as they come."""

      def childEvent(self, event: Any) -> None:
        """Called by Qt."""
        seen.append((event.added(), event.child() is not None,
                     len(self.children())))

    parent = Parent()
    child = QTimer(parent)
    self.assertEqual(seen, [(True, True, 1)])
    self.assertIs(child.parent(), parent)

  def test_corners(self) -> None:
    """Of a tab widget and of a scroll area."""
    for corner in (Qt.Corner.TopLeftCorner, Qt.Corner.TopRightCorner):
      tabs, widget = QTabWidget(), QLabel('corner')
      tabs.addTab(QLabel('page'), 'page')
      tabs.setCornerWidget(widget, corner)
      self._look(tabs)
      self._remove(widget)
      self.assertIsNone(tabs.cornerWidget(corner))
      self._look(tabs)
      other = QLabel('other')
      tabs.setCornerWidget(other, corner)
      self.assertIs(tabs.cornerWidget(corner), other)
    area, widget = QTableView(), QLabel('corner')
    area.setCornerWidget(widget)
    self._remove(widget)
    self.assertIsNone(area.cornerWidget())
    self._look(area)

  def test_a_corner_widget_that_was_replaced(self) -> None:
    """Goes with no word, and the one there stays."""
    tabs, first, second = QTabWidget(), QLabel('a'), QLabel('b')
    tabs.setCornerWidget(first)
    tabs.setCornerWidget(second)
    self._remove(first)
    self.assertIs(tabs.cornerWidget(), second)
    self._remove(tabs)
    self.assertEqual(self.app.widgetAt(-5, -5), None)

  def test_a_viewport(self) -> None:
    """Gives way to a new one."""
    area, widget = QTableView(), QWidget()
    area.setModel(QStandardItemModel(2, 2))
    area.setViewport(widget)
    self._look(area)
    self._remove(widget)
    self.assertIsNotNone(area.viewport())
    self.assertIsNot(area.viewport(), widget)
    self._look(area)

  def test_beside_a_wizard_and_a_column(self) -> None:
    """The widget at the side, and the preview of a QColumnView."""
    wizard, side = QWizard(), QLabel('side')
    wizard.setSideWidget(side)
    self._look(wizard)
    self._remove(side)
    self.assertIsNone(wizard.sideWidget())
    self._look(wizard)
    view, preview = QColumnView(), QLabel('preview')
    view.setModel(QStandardItemModel(2, 1))
    view.setPreviewWidget(preview)
    self._look(view)
    self._remove(preview)
    self.assertIsNone(view.previewWidget())
    self._look(view)

  def test_a_document(self) -> None:
    """Alone, and with the object it is a child of; the editor goes on with
    one of its own."""

    def plain(document: QTextDocument) -> QTextDocument:
      """One a QPlainTextEdit takes."""
      document.setDocumentLayout(QPlainTextDocumentLayout(document))
      return document

    def same(document: QTextDocument) -> QTextDocument:
      """One any other takes."""
      return document

    makers = (
        (QTextEdit, same), (QPlainTextEdit, plain),
        (QGraphicsTextItem, same))  # type: Any
    for kind, fit in makers:
      for hasParent in (False, True):
        with self.subTest(kind=kind.__name__, hasParent=hasParent):
          holder, editor = QObject(), kind()
          document = fit(QTextDocument(holder if hasParent else None))
          editor.setDocument(document)
          self.assertIs(editor.document(), document)
          document.setPlainText('text')
          self._remove(holder if hasParent else document)
          self.assertIsNot(editor.document(), document)
          self.assertEqual(editor.toPlainText(), '')
          editor.setPlainText('new')
          self.assertEqual(editor.document().toPlainText(), 'new')
          if isinstance(editor, QWidget):
            self._look(editor)
          else:
            scene = QGraphicsScene()
            scene.addItem(editor)
            self.kept.append(scene)
            self.assertGreater(editor.boundingRect().width(), 0)

  def test_a_document_of_its_editor(self) -> None:
    """The usual parent of a document is the editor it is for."""
    for kind, layout in ((QTextEdit, False), (QPlainTextEdit, True)):
      for window in (False, True):
        editor, holder = kind(), QWidget()
        document = QTextDocument(editor)
        if layout:
          document.setDocumentLayout(QPlainTextDocumentLayout(document))
        editor.setDocument(document)
        editor.setPlainText('text')
        if window:
          editor.setParent(holder)
        self._look(holder if window else editor)
        self._remove(holder if window else editor)
        with self.assertRaises(RuntimeError):
          document.toPlainText()

  def test_a_child_that_goes(self) -> None:
    """A list kept by 'childEvent' loses the child that went."""

    class Holder(QWidget):
      """A widget with a list of its children."""

      def __init__(self) -> None:
        super().__init__()
        self.mine = []  # type: List[Any]

      def childEvent(self, event: Any) -> None:
        """Called by Qt."""
        if event.added():
          self.mine.append(event.child())
        elif event.removed():
          self.mine.remove(event.child())

    holder = Holder()
    one, two = QLabel('a', holder), QLabel('b', holder)
    self.assertEqual(holder.mine, [one, two])
    self._remove(one)
    self.assertEqual(holder.mine, [two])
    two.setParent(None)
    self.assertEqual(holder.mine, [])

  def test_the_class_of_what_qt_makes(self) -> None:
    """A filter on the application sees a widget while Qt is still at its
    constructor."""

    class Filter(QObject):
      """A filter that hands everything on, as many do."""

      def eventFilter(self, watched: Any, event: Any) -> bool:
        """Called by Qt."""
        return super().eventFilter(watched, event)

    looks = Filter()
    self.app.installEventFilter(looks)
    try:
      window = QMainWindow()
      self.assertIsInstance(window.menuBar(), QMenuBar)
      window.menuBar().addMenu('File')
      window.statusBar().showMessage('text')
      self.assertIs(window.menuBar(), window.menuBar())
      self._look(window)
    finally:
      self.app.removeEventFilter(looks)

  def test_buttons_of_tabs(self) -> None:
    """The close button Qt made for a tab, and one of a program."""
    tabs = QTabWidget()
    tabs.setTabsClosable(True)
    for name in 'abc':
      tabs.addTab(QLabel(name), name)
    side = QTabBar.ButtonPosition.RightSide
    bar = tabs.tabBar()
    self._look(tabs)
    self._remove(bar.tabButton(0, side))
    self.assertIsNone(bar.tabButton(0, side))
    self.assertIsNotNone(bar.tabButton(1, side))
    own = QPushButton('x')
    bar.setTabButton(2, side, own)
    bar.moveTab(2, 0)
    self._remove(own)
    self.assertIsNone(bar.tabButton(0, side))
    self._look(tabs)

  def test_parts_of_widgets(self) -> None:
    """Pages, headers, bars and fields a program gave."""
    wizard, page, other = QWizard(), QWizardPage(), QWizardPage()
    number = wizard.addPage(page)
    wizard.addPage(other)
    self._remove(page)
    self.assertNotIn(number, wizard.pageIds())
    self._look(wizard)
    button = QPushButton('Go')
    wizard.setButton(QWizard.WizardButton.NextButton, button)
    self._remove(button)
    self.assertIsNot(
        wizard.button(QWizard.WizardButton.NextButton), button)
    tree, table = QTreeWidget(), QTableWidget(2, 2)
    across, down = Qt.Orientation.Horizontal, Qt.Orientation.Vertical
    parts = [
        (tree, tree.setHeader, tree.header, QHeaderView(across)),
        (table, table.setHorizontalHeader, table.horizontalHeader,
         QHeaderView(across)),
        (table, table.setVerticalHeader, table.verticalHeader,
         QHeaderView(down)),
        (tree, tree.setVerticalScrollBar, tree.verticalScrollBar,
         QScrollBar()),
        (tree, tree.setHorizontalScrollBar, tree.horizontalScrollBar,
         QScrollBar())]  # type: List[Any]
    for widget, give, ask, part in parts:
      give(part)
      self.assertIs(ask(), part)
      self._remove(part)
      self.assertIsNot(ask(), part)
      self.assertIsNotNone(ask())
      self._look(widget)
    box, field = QComboBox(), QLineEdit()
    box.setLineEdit(field)
    self._remove(field)
    self.assertFalse(box.isEditable())
    self._look(box)
    count, field = QSpinBox(), QLineEdit()
    count.setLineEdit(field)
    self._remove(field)
    count.setValue(5)
    self.assertEqual(count.text(), '5')
    self._look(count)

  def test_sets_of_charts(self) -> None:
    """The sets of bars, boxes and candles leave their series."""
    package = _part('QtCharts')
    if package is None:
      self.skipTest('QtCharts is not here')
    for kind, make, ask in (
        (package.QBarSeries, lambda: package.QBarSet('a'), 'barSets'),
        (package.QBoxPlotSeries, lambda: package.QBoxSet('a'), 'boxSets'),
        (package.QCandlestickSeries,
         lambda: package.QCandlestickSet(1.0), 'sets')):  # type: Any
      with self.subTest(kind.__name__):
        chart, series = package.QChart(), kind()
        chart.addSeries(series)
        first, second, third = make(), make(), make()
        series.append(first)
        series.append([second])
        series.insert(0, third)
        self._remove(first, third)
        self.assertEqual(series.count(), 1)
        self.assertEqual([each is second
                          for each in getattr(series, ask)()], [True])
        self._remove(second)
        self.assertEqual(series.count(), 0)

  def test_slices(self) -> None:
    """A slice leaves its series, however it came in."""
    package = _part('QtCharts')
    if package is None:
      self.skipTest('QtCharts is not here')
    ways = (
        lambda series, one: series.append(one),
        lambda series, one: series.append([one]),
        lambda series, one: series.insert(0, one),
        lambda series, one: series << one)  # type: Any
    for number, way in enumerate(ways):
      with self.subTest(number):
        chart, series = package.QChart(), package.QPieSeries()
        chart.addSeries(series)
        series.append('stays', 1.0)
        one, taken = package.QPieSlice('goes', 3.0), []
        series.removed.connect(
            lambda slices, seen=taken: seen.append(len(slices)))
        way(series, one)
        self.assertEqual((series.count(), series.sum()), (2, 4.0))
        self._remove(one)
        self.assertEqual((series.count(), series.sum()), (1, 1.0))
        self.assertEqual(taken, [1])
        self.assertEqual([each.label() for each in series.slices()],
                         ['stays'])

  def test_the_source_of_a_transition(self) -> None:
    """A state machine that runs looks at an object that goes."""
    package = _part('QtStateMachine')
    if package is None:
      self.skipTest('QtStateMachine is not here')
    machine, button = package.QStateMachine(), QObject()
    first, second = package.QState(), package.QState()
    transition = package.QEventTransition(button, QEvent.Type.User)
    transition.setTargetState(second)
    transition.setEventSource(None)
    transition.setEventSource(button)
    first.addTransition(transition)
    machine.addState(first)
    machine.addState(second)
    machine.setInitialState(first)
    machine.start()
    self.app.processEvents()
    self._remove(button)
    self.assertIsNone(transition.eventSource())
    machine.stop()
    self.app.processEvents()
    self.assertFalse(machine.isRunning())

  def test_told_from_the_first_object_on(self) -> None:
    """The application is made before anything else of Qt is used."""
    program = '''
import sys
from cutienator.QtWidgets import QApplication, QStyleOption, QLabel
from cutienator.QtCore import QCoreApplication, QEvent
app = QApplication([])
option, widget = QStyleOption(), QLabel('a')
option.initFrom(widget)
widget.deleteLater()
QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
sys.exit(0 if option.styleObject is None else 3)
'''
    ran = subprocess.run(
        [sys.executable, '-B', '-c', program], timeout=120,
        env=dict(os.environ, MALLOC_PERTURB_='165'))
    self.assertEqual(ran.returncode, 0)
