"""
TestHandedToEachOther tests two objects of which one was handed to the other,
and one of them goes while the other is in use.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import importlib
import os
import subprocess
import sys
import time
import unittest
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

import cutienator.QtWidgets as W
from cutienator.occult import Rituals
from cutienator.QtCore import QAbstractEventDispatcher, QBasicTimer
from cutienator.QtCore import QCoreApplication, QEvent, QEventLoop
from cutienator.QtCore import QEventLoopLocker, QMimeData, QObject, QPointF
from cutienator.QtCore import QSortFilterProxyModel, QThread, QTimer
from cutienator.QtGui import QDrag, QGuiApplication, QInputDevice
from cutienator.QtGui import QStandardItem, QStandardItemModel

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class TestHandedToEachOther(BaseTest):
  """The ledger's P272."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = W.QApplication.instance() or W.QApplication(sys.argv[:1])

  def _needs(self, *parts: str) -> None:
    """Skips a test for a part that is not installed."""
    for part in parts:
      if part not in Rituals.getInstalledParts():
        raise unittest.SkipTest('%s is not installed here' % part)

  def _remove(self, one: QObject) -> None:
    """Has Qt remove an object."""
    one.deleteLater()
    QCoreApplication.sendPostedEvents(one, QEvent.Type.DeferredDelete.value)
    self.assertTrue(one.uglySide.isGone())

  def _stays(self, one: Any) -> None:
    """A program neither removes it nor gives it another parent."""
    with self.assertRaises(RuntimeError):
      one.deleteLater()
    with self.assertRaises(RuntimeError):
      one.setParent(None)

  @staticmethod
  def _model() -> QStandardItemModel:
    """A model of three rows and two columns."""
    model = QStandardItemModel(3, 2)
    for row in range(3):
      model.setItem(row, 0, QStandardItem('a%d' % row))
    return model

  def _drawn(self, widget: W.QWidget) -> None:
    """Shows a widget, has it place what it holds, and draws it."""
    widget.show()
    widget.resize(widget.width() + 40, widget.height() + 30)
    self.app.processEvents()
    self.assertFalse(widget.grab().isNull())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  VIEWS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_widget_in_a_cell(self) -> None:
    """The view goes on without one that was removed, and takes another."""
    for kind in (W.QListView, W.QTableView, W.QTreeView):
      model, view = self._model(), kind()
      view.setModel(model)
      index, button = model.index(0, 0), W.QPushButton('b')
      view.setIndexWidget(index, button)
      self._drawn(view)
      self.assertIs(view.indexWidget(index), button)
      self._remove(button)
      self.assertIsNone(view.indexWidget(index))
      self._drawn(view)
      other, last = W.QPushButton('c'), W.QPushButton('d')
      view.setIndexWidget(index, other)
      view.setIndexWidget(index, last)
      self.assertIs(view.indexWidget(index), last)
      self._drawn(view)

  def test_a_widget_at_an_item(self) -> None:
    """The same of the three views with items of their own."""
    table, rows = W.QTableWidget(2, 2), W.QListWidget()
    tree = W.QTreeWidget()
    rows.addItems(['a', 'b'])
    item = W.QTreeWidgetItem(['a'])
    tree.addTopLevelItem(item)
    buttons = [W.QPushButton(word) for word in 'abc']
    table.setCellWidget(0, 1, buttons[0])
    rows.setItemWidget(rows.item(0), buttons[1])
    tree.setItemWidget(item, 0, buttons[2])
    self.assertIs(table.cellWidget(0, 1), buttons[0])
    self.assertIs(rows.itemWidget(rows.item(0)), buttons[1])
    self.assertIs(tree.itemWidget(item, 0), buttons[2])
    for view, button in zip((table, rows, tree), buttons):
      self._drawn(view)
      self._remove(button)
      self._drawn(view)
    self.assertIsNone(table.cellWidget(0, 1))

  def test_delegates(self) -> None:
    """That of a row and that of a column: the one of all takes over."""
    for kind in (W.QListView, W.QTableView, W.QTreeView):
      model, view = self._model(), kind()
      view.setModel(model)
      row, column, more = [W.QStyledItemDelegate() for _ in range(3)]
      view.setItemDelegateForRow(0, row)
      view.setItemDelegateForColumn(0, column)
      self._drawn(view)
      self._remove(row)
      self.assertIsNone(view.itemDelegateForRow(0))
      self._drawn(view)
      view.setItemDelegateForColumn(0, more)
      self._remove(column)
      self.assertIs(view.itemDelegateForColumn(0), more)
      self._remove(more)
      index = model.index(0, 0)
      self.assertIs(view.itemDelegateForIndex(index), view.itemDelegate())
      self._drawn(view)

  def test_items_belong_to_one(self) -> None:
    """What a view removes is not handed to a second one."""
    first, second = W.QTableWidget(2, 2), W.QTableWidget(2, 2)
    across, down = W.QTableWidgetItem('a'), W.QTableWidgetItem('b')
    pattern, top = W.QTableWidgetItem('c'), W.QTreeWidgetItem(['d'])
    trees = W.QTreeWidget(), W.QTreeWidget()
    for _ in range(2):
      first.setHorizontalHeaderItem(0, across)
      first.setVerticalHeaderItem(0, down)
      first.setItemPrototype(pattern)
      trees[0].setHeaderItem(top)
    with self.assertRaises(ValueError):
      first.setHorizontalHeaderItem(1, across)
    with self.assertRaises(ValueError):
      second.setHorizontalHeaderItem(0, across)
    with self.assertRaises(ValueError):
      second.setVerticalHeaderItem(0, down)
    with self.assertRaises(ValueError):
      second.setItemPrototype(pattern)
    with self.assertRaises(ValueError):
      trees[1].setHeaderItem(top)
    taken = first.takeHorizontalHeaderItem(0)
    self.assertIs(taken, across)
    second.setHorizontalHeaderItem(0, taken)
    self.assertIs(second.horizontalHeaderItem(0), across)
    self._drawn(second)

  def test_makers_of_editors(self) -> None:
    """A factory removes what makes its editors, and no other has it."""

    class Mine(W.QItemEditorCreatorBase):
      """Makes a field for text."""

      def createWidget(self, parent: W.QWidget) -> W.QWidget:
        """The field."""
        return W.QLineEdit(parent)

      def valuePropertyName(self) -> bytes:
        """Where the text is."""
        return b'text'

    room, factory, other = W.QWidget(), *[
        W.QItemEditorFactory() for _ in range(2)]
    empty = W.QItemEditorFactory(factory)
    maker = Mine()
    factory.registerEditor(10, maker)
    factory.registerEditor(11, maker)
    self.assertIsInstance(factory.createEditor(11, room), W.QLineEdit)
    with self.assertRaises(ValueError):
      other.registerEditor(10, maker)
    with self.assertRaises(ValueError):
      W.QItemEditorFactory(factory)
    makers = Mine(), Mine()
    other.registerEditor(10, makers[0])
    empty.registerEditor(10, makers[1])
    self.assertIsInstance(empty.createEditor(10, room), W.QLineEdit)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WIDGETS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_bar_of_a_tab_widget(self) -> None:
    """One that goes gives way to one with the same tabs."""
    for mine in (False, True):
      tabs = W.QTabWidget()
      if mine:
        tabs.setTabBar(W.QTabBar())
      pages = [W.QLabel(word) for word in 'abc']
      for page in pages:
        tabs.addTab(page, page.text())
      tabs.setCurrentIndex(1)
      tabs.setTabToolTip(2, 'last')
      self._drawn(tabs)
      self._remove(tabs.tabBar())
      self.assertEqual([tabs.tabText(i) for i in range(3)], [*'abc'])
      self.assertEqual(tabs.tabToolTip(2), 'last')
      self.assertIs(tabs.currentWidget(), pages[1])
      tabs.removeTab(0)
      tabs.setCurrentIndex(1)
      self.assertIs(tabs.currentWidget(), pages[2])
      self._drawn(tabs)

  def test_a_tab_widget_in_itself(self) -> None:
    """Where it keeps its pages is no page of it."""
    tabs = W.QTabWidget()
    stack = tabs.findChild(W.QStackedWidget)
    with self.assertRaises(ValueError):
      tabs.addTab(stack, 'a')
    with self.assertRaises(ValueError):
      tabs.insertTab(0, stack, 'a')
    self.assertEqual(tabs.count(), 0)
    other = W.QStackedWidget(tabs)
    tabs.addTab(other, 'a')
    self.assertIs(tabs.widget(0), other)

  def test_a_widget_on_two_tabs(self) -> None:
    """It is on the last one it was put on, and off that before it goes."""
    side = W.QTabBar.ButtonPosition.LeftSide
    first, second, button = W.QTabBar(), W.QTabBar(), W.QPushButton('x')
    for bar in (first, second):
      bar.addTab('one')
      bar.addTab('two')
      bar.setTabButton(0, side, button)
      self._drawn(bar)
    self.assertIsNone(first.tabButton(0, side))
    self.assertIs(second.tabButton(0, side), button)
    second.setTabButton(1, side, button)
    self.assertIsNone(second.tabButton(0, side))
    self._remove(button)
    for bar in (first, second):
      self.assertIsNone(bar.tabButton(1, side))
      self._drawn(bar)

  def test_the_menu_of_a_sub_window(self) -> None:
    """It stays a window of its own, as Qt shows it as one."""
    window, menu = W.QMdiSubWindow(), W.QMenu('x')
    menu.addAction('one')
    window.setSystemMenu(menu)
    self.assertIs(window.systemMenu(), menu)
    self.assertIs(menu.parentWidget(), window)
    self.assertTrue(menu.isWindow())
    window.show()
    window.showSystemMenu()
    menu.close()
    self._remove(menu)
    self.assertIsNone(window.systemMenu())

  def test_a_completer_with_no_widget(self) -> None:
    """There is no place to show anything at."""
    completer, edit = W.QCompleter(['abc', 'abd']), W.QLineEdit()
    completer.setCompletionPrefix('ab')
    with self.assertRaises(RuntimeError):
      completer.complete()
    edit.setCompleter(completer)
    edit.show()
    completer.complete()
    self.assertTrue(completer.popup().isVisible())
    completer.popup().hide()
    completer.setParent(None)
    self._remove(edit)
    with self.assertRaises(RuntimeError):
      completer.complete()

  def test_a_popup_of_two(self) -> None:
    """The completer it is shown by removes it."""
    first, second = W.QCompleter(['abc']), W.QCompleter(['abd'])
    popup = W.QListView()
    first.setPopup(popup)
    first.setPopup(popup)
    with self.assertRaises(ValueError):
      second.setPopup(popup)
    self.assertIs(first.popup(), popup)

  def test_a_file_dialog(self) -> None:
    """It shows its files with no proxy, once that has gone."""
    dialog, proxy = W.QFileDialog(), QSortFilterProxyModel()
    dialog.setOption(W.QFileDialog.Option.DontUseNativeDialog)
    dialog.setProxyModel(proxy)
    self.assertIs(dialog.proxyModel(), proxy)
    self._drawn(dialog)
    self._remove(proxy)
    self.assertIsNone(dialog.proxyModel())
    self._drawn(dialog)
    dialog.selectFile('x')
    dialog.close()

  def test_a_layout_of_two(self) -> None:
    """Qt said it was refused, and kept it for both."""
    first, second = W.QGraphicsWidget(), W.QGraphicsWidget()
    layout = W.QGraphicsLinearLayout()
    first.setLayout(layout)
    first.setLayout(layout)
    with self.assertRaises(ValueError):
      second.setLayout(layout)
    self.assertIsNone(second.layout())
    self.assertIs(first.layout(), layout)
    first.setLayout(None)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE APPLICATION  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_what_the_application_uses(self) -> None:
    """None of it goes before the application does."""
    room = W.QWidget()
    self._stays(W.QApplication.style())
    self._stays(room.style())
    self._stays(QGuiApplication.primaryScreen())
    self._stays(QGuiApplication.clipboard())
    self._stays(QGuiApplication.styleHints())
    self._stays(QGuiApplication.inputMethod())
    self._stays(QInputDevice.primaryKeyboard())
    self._stays(self.app.thread())
    self._stays(QAbstractEventDispatcher.instance())
    self._drawn(room)

  def test_the_style_of_the_application(self) -> None:
    """A scene does not take it for its own, and a QProxyStyle built on it
    gives it back."""
    scene, style = W.QGraphicsScene(), W.QApplication.style()
    with self.assertRaises(RuntimeError):
      scene.setStyle(style)
    for way in range(3):
      proxy = W.QProxyStyle(style) if way != 1 else W.QProxyStyle()
      if way == 1:
        proxy.setBaseStyle(style)
      if way == 2:
        room = W.QWidget()
        proxy.setParent(room)
        self._remove(room)
      else:
        self._remove(proxy)
      self.assertTrue(proxy.uglySide.isGone())
      self.assertIs(W.QApplication.style(), style)
      self._drawn(W.QLineEdit('a'))

  def test_the_icons_of_a_dialog(self) -> None:
    """Those Qt made for one go with it."""
    first, second = W.QFileDialog(), W.QFileDialog()
    for dialog in (first, second):
      dialog.setOption(W.QFileDialog.Option.DontUseNativeDialog)
    held = first.iconProvider()
    with self.assertRaises(ValueError):
      second.setIconProvider(held)
    mine = W.QFileIconProvider()
    second.setIconProvider(mine)
    self.assertIs(second.iconProvider(), mine)
    self._drawn(second)

  def test_what_a_program_made(self) -> None:
    """Its own of the same classes goes."""
    room, style = W.QWidget(), W.QStyleFactory.create('Fusion')
    room.setStyle(style)
    self._remove(style)
    self.assertIs(room.style(), W.QApplication.style())
    self._drawn(room)
    for thread in (QThread(), QThread.create(len, 'abc')):
      self._remove(thread)

  def _run(self, program: str) -> str:
    """What a program of its own says, which ends well."""
    env = dict(os.environ, PYTHONPATH=os.pathsep.join(
        [os.path.abspath(p) for p in sys.path if p]))
    ran = subprocess.run(
        [sys.executable, '-B', '-c', program], capture_output=True,
        text=True, env=env, timeout=120)
    self.assertEqual(ran.returncode, 0, ran.stderr)
    return ran.stdout

  def test_an_application_asked_to_go(self) -> None:
    """In its loop it goes as the loop has ended, and not before."""
    said = self._run("""
from cutienator.QtCore import QTimer
from cutienator.QtWidgets import QApplication, QWidget
app = QApplication([])
room = QWidget()
room.show()
app.destroyed.connect(lambda *_: print('gone', flush=True))
QTimer.singleShot(0, app.deleteLater)
QTimer.singleShot(50, lambda: print('works', room.isVisible(), flush=True))
QTimer.singleShot(100, app.quit)
app.exec()
print('ended', flush=True)
""")
    words = said.split()
    self.assertEqual(words[:2], ['works', 'True'])
    self.assertIn('ended', words)
    self._run("""
from cutienator.QtCore import QTimer
from cutienator.QtWidgets import QApplication
app = QApplication([])
app.aboutToQuit.connect(app.deleteLater)
QTimer.singleShot(20, app.quit)
app.exec()
""")

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QML AND QUICK  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_values_of_an_engine(self) -> None:
    """They say that the engine has gone."""
    self._needs('QtQml')
    from cutienator.QtQml import QJSEngine, QJSManagedValue
    engine = QJSEngine()
    value = QJSManagedValue(engine.evaluate('({a: 1})'), engine)
    text, first = QJSManagedValue('abc', engine), value.prototype()
    self.assertEqual(value.property('a').toInt(), 1)
    self._remove(engine)
    for each in (value, text, first):
      with self.assertRaises(RuntimeError):
        each.prototype()
      with self.assertRaises(RuntimeError):
        each.toString()

  def test_a_window_and_its_control(self) -> None:
    """One made with a QQuickRenderControl has nothing to draw with once that
    has gone."""
    self._needs('QtQuick')
    from cutienator.QtQuick import QQuickItem, QQuickRenderControl
    from cutienator.QtQuick import QQuickWindow
    control, thread = QQuickRenderControl(), QThread()
    with self.assertRaises(RuntimeError):
      control.prepareThread(thread)
    window, item = QQuickWindow(control), QQuickItem()
    item.setParentItem(window.contentItem())
    self.assertIs(control.window(), window)
    self._remove(control)
    self.assertFalse(window.isSceneGraphInitialized())
    for word in ('Image', 'Rectangle', 'NinePatch', 'Text'):
      self.assertIsNone(getattr(window, 'create%sNode' % word)())
    self.assertIsNone(window.rendererInterface())
    self.assertIsNone(window.rhi())
    self.assertIsNone(item.textureProvider())
    with self.assertRaises(RuntimeError):
      window.grabWindow()
    self._remove(window)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THREE DIMENSIONS  # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_an_engine_of_a_scene(self) -> None:
    """It has its aspects alone, and shares its root."""
    self._needs('Qt3DCore', 'Qt3DLogic')
    from cutienator.Qt3DCore import QAspectEngine, QBoundingVolume, QEntity
    from cutienator.Qt3DCore import QGeometryView
    from cutienator.Qt3DLogic import QLogicAspect
    first, second, aspect = QAspectEngine(), QAspectEngine(), QLogicAspect()
    first.registerAspect(aspect)
    for engine in (first, second):
      with self.assertRaises(ValueError):
        engine.registerAspect(aspect)
    self._stays(aspect)
    self._stays(first.aspects()[0])
    first.unregisterAspect(aspect)
    self.assertEqual(len(first.aspects()), 0)
    root = QEntity()
    first.setRootEntity(root)
    self._stays(root)
    self.assertIs(first.rootEntity(), root)
    volume, view = QBoundingVolume(), QGeometryView()
    volume.setView(view)
    self.assertFalse(volume.updateImplicitBounds())

  def test_a_frame_graph_of_another_scene(self) -> None:
    """One scene draws by it, and no other."""
    self._needs('Qt3DCore', 'Qt3DRender')
    from cutienator.Qt3DCore import QAspectEngine, QEntity
    from cutienator.Qt3DRender import QFrameGraphNode, QRenderSettings
    engines, settings = [], []
    for _ in range(2):
      root, held = QEntity(), QRenderSettings()
      held.setActiveFrameGraph(QFrameGraphNode())
      root.addComponent(held)
      engines.append(QAspectEngine())
      engines[-1].setRootEntity(root)
      settings.append(held)
    first, second = [held.activeFrameGraph() for held in settings]
    with self.assertRaises(ValueError):
      settings[1].setActiveFrameGraph(first)
    self.assertIs(settings[1].activeFrameGraph(), second)
    other = QFrameGraphNode()
    settings[1].setActiveFrameGraph(other)
    self.assertIs(settings[1].activeFrameGraph(), other)

  def test_a_frame_graph_taken_out(self) -> None:
    """The settings hold the one they draw by where nothing else does."""
    self._needs('Qt3DCore', 'Qt3DRender')
    from cutienator.Qt3DCore import QAspectEngine, QEntity
    from cutienator.Qt3DRender import QFrameGraphNode, QRenderSettings
    root, place, settings = QEntity(), QEntity(), QRenderSettings()
    place.setParent(root)
    root.addComponent(settings)
    engine = QAspectEngine()
    engine.setRootEntity(root)
    first, second = QFrameGraphNode(place), QFrameGraphNode()
    settings.setActiveFrameGraph(first)
    self.assertIs(first.parentNode(), place)
    place.setParent(None)
    self.assertIs(first.parentNode(), settings)
    first.setParent(root)
    self.assertIs(first.parentNode(), root)
    first.setParent(None)
    self.assertIs(first.parentNode(), settings)
    settings.setActiveFrameGraph(second)
    first.setParent(None)
    self.assertIsNone(first.parentNode())

  def test_the_axis_of_a_formatter(self) -> None:
    """A formatter tells of none once it has gone."""
    self._needs('QtGraphs')
    from cutienator.QtGraphs import QValue3DAxis, QValue3DAxisFormatter
    formatter, axis = QValue3DAxisFormatter(), QValue3DAxis()
    formatter.setAxis(axis)
    self.assertIs(formatter.axis(), axis)
    self._remove(axis)
    self.assertIsNone(formatter.axis())
    formatter.markDirty(True)
    other = QValue3DAxis()
    formatter.setAxis(other)
    self.assertIs(formatter.axis(), other)

  def test_graphs(self) -> None:
    """A series, an axis and an item are out of the graph as they go."""
    self._needs('QtDataVisualization')
    from cutienator import QtDataVisualization as D
    graph = D.Q3DBars()
    if not graph.hasContext():
      raise unittest.SkipTest('there is no OpenGL here')
    series, more = D.QBar3DSeries(), D.QBar3DSeries()
    axis, item = D.QCategory3DAxis(), D.QCustom3DItem()
    graph.addSeries(series)
    graph.setPrimarySeries(more)
    graph.setColumnAxis(axis)
    graph.addCustomItem(item)
    hand = D.Q3DInputHandler()
    graph.setActiveInputHandler(hand)
    self.assertEqual(len(graph.seriesList()), 2)
    for one in (series, more, axis, item, hand):
      self._remove(one)
    self.assertEqual(len(graph.seriesList()), 0)
    self.assertEqual(len(graph.customItems()), 0)
    self.assertIsNot(graph.columnAxis(), None)
    self.assertEqual(graph.selectedLabelIndex(), -1)
    self._remove(graph)

  def _share(self, module: Any, one: Any, other: Any) -> None:
    """Things of two graphs of bars, each of which belongs to one."""
    rows = (
        (module.QBar3DSeries, 'removeSeries',
         ('addSeries', 'setPrimarySeries')),
        (module.QCategory3DAxis, 'releaseAxis', ('addAxis', 'setRowAxis')),
        (module.QValue3DAxis, 'releaseAxis', ('addAxis', 'setValueAxis')),
        (module.QCustom3DItem, 'releaseCustomItem', ('addCustomItem',)),
        (getattr(module, 'Q3DTheme', None) or module.QGraphsTheme,
         'releaseTheme', ('addTheme', 'setActiveTheme')),
    )
    for kind, out, ways in rows:
      thing = kind()
      for way in ways:
        getattr(one, way)(thing)
        with self.assertRaises(ValueError):
          getattr(other, way)(thing)
        getattr(one, way)(thing)
      getattr(one, out)(thing)
      getattr(other, ways[0])(thing)
      with self.assertRaises(ValueError):
        getattr(one, ways[0])(thing)
    with self.assertRaises(ValueError):
      one.insertSeries(0, other.seriesList()[0])
    for name in ('rowAxis', 'valueAxis', 'activeTheme'):
      held = getattr(other, name)()
      with self.assertRaises(ValueError):
        getattr(one, 'set' + name[0].upper() + name[1:])(held)
    axis = module.QCategory3DAxis()
    one.setColumnAxis(axis)
    with self.assertRaises(ValueError):
      one.setRowAxis(axis)
    self._remove(axis)
    self.assertIsNot(one.columnAxis(), axis)
    for name in ('rowAxis', 'columnAxis', 'valueAxis', 'activeTheme'):
      held = getattr(one, name)()
      getattr(one, 'set' + name[0].upper() + name[1:])(held)
      self.assertIs(getattr(one, name)(), held)

  def test_two_graphs(self) -> None:
    """A series, an axis, an item and a theme belong to one graph."""
    self._needs('QtDataVisualization')
    from cutienator import QtDataVisualization as D
    one, other = D.Q3DBars(), D.Q3DBars()
    if not one.hasContext():
      raise unittest.SkipTest('there is no OpenGL here')
    self._share(D, one, other)
    hand = D.Q3DInputHandler()
    one.addInputHandler(hand)
    for way in (other.addInputHandler, other.setActiveInputHandler):
      with self.assertRaises(ValueError):
        way(hand)
    one.setActiveInputHandler(one.activeInputHandler())
    one.releaseInputHandler(hand)
    other.setActiveInputHandler(hand)
    self._remove(other)
    self._remove(one)

  def _changes(self, module: Any, graph: Any, room: W.QWidget) -> None:
    """A graph that is shown loses what it was given, and what it made."""
    room.resize(160, 120)
    room.show()
    given = (
        (module.QBar3DSeries, 'addSeries'),
        (module.QCategory3DAxis, 'setRowAxis'),
        (module.QValue3DAxis, 'setValueAxis'),
        (module.QCustom3DItem, 'addCustomItem'),
    )
    for kind, way in given:
      for _ in range(2):
        thing = kind()
        getattr(graph, way)(thing)
        self._remove(thing)
        self.app.processEvents()
    self.assertEqual(len(graph.seriesList()), 0)
    self.assertEqual(len(graph.customItems()), 0)
    for name in ('rowAxis', 'columnAxis', 'valueAxis'):
      held = getattr(graph, name)()
      self._remove(held)
      self.app.processEvents()
      self.assertIsNotNone(getattr(graph, name)())
      self.assertIsNot(getattr(graph, name)(), held)
      getattr(graph, 'set' + name[0].upper() + name[1:])(None)
      self.app.processEvents()
    held = graph.activeTheme()
    graph.releaseTheme(held)
    self.app.processEvents()
    self.assertIsNot(graph.activeTheme(), held)

  def test_what_a_graph_loses(self) -> None:
    """It takes each out before it goes, and makes what it needs."""
    self._needs('QtDataVisualization')
    from cutienator import QtDataVisualization as D
    graph = D.Q3DBars()
    if not graph.hasContext():
      raise unittest.SkipTest('there is no OpenGL here')
    self._changes(D, graph, graph)
    self._remove(graph)

  def test_what_a_graph_in_a_widget_loses(self) -> None:
    """The same of one that a QQuickWidget shows."""
    self._needs('QtGraphs', 'QtGraphsWidgets', 'QtQuickWidgets')
    from cutienator import QtGraphs as G
    from cutienator.QtGraphsWidgets import Q3DBarsWidgetItem
    from cutienator.QtQuickWidgets import QQuickWidget
    graph, room = Q3DBarsWidgetItem(), QQuickWidget()
    graph.setWidget(room)
    self._changes(G, graph, room)
    theme = G.QGraphsTheme()
    graph.setActiveTheme(theme)
    self._remove(theme)
    self.app.processEvents()
    self.assertIsNotNone(graph.activeTheme())
    room.close()

  def test_two_graphs_in_widgets(self) -> None:
    """The same of those that a QQuickWidget shows."""
    self._needs('QtGraphs', 'QtGraphsWidgets', 'QtQuickWidgets')
    from cutienator import QtGraphs as G
    from cutienator.QtGraphsWidgets import Q3DBarsWidgetItem
    from cutienator.QtQuickWidgets import QQuickWidget
    one, other = Q3DBarsWidgetItem(), Q3DBarsWidgetItem()
    rooms = QQuickWidget(), QQuickWidget()
    one.setWidget(rooms[0])
    other.setWidget(rooms[1])
    self._share(G, one, other)
    series = G.QBar3DSeries()
    one.addSeries(series)
    other.removeSeries(series)
    self.assertEqual(len(one.seriesList()), 1)
    one.removeSeries(series)
    self.assertIsNone(series.parent())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OTHERS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_document(self) -> None:
    """Its layout is one made for it, and goes with it."""
    from cutienator.QtGui import QAbstractUndoItem, QTextDocument
    first, second = QTextDocument('abc'), QTextDocument('def')
    layout = first.documentLayout()
    self._stays(layout)
    with self.assertRaises(ValueError):
      second.setDocumentLayout(layout)
    first.setDocumentLayout(None)
    self.assertTrue(layout.uglySide.isGone())
    first.adjustSize()

    class Step(QAbstractUndoItem):
      """Does nothing."""

      def undo(self) -> None:
        """Nothing."""

      def redo(self) -> None:
        """Nothing."""

    step = Step()
    first.appendUndoItem(step)
    with self.assertRaises(ValueError):
      second.appendUndoItem(step)

  def test_a_pattern_of_items(self) -> None:
    """One model has it, and removes it."""
    first, second, item = self._model(), self._model(), QStandardItem('a')
    first.setItemPrototype(item)
    first.setItemPrototype(item)
    with self.assertRaises(ValueError):
      second.setItemPrototype(item)

  def test_a_context_of_opengl(self) -> None:
    """One that shares with it asks it no more, and no functions are had of
    one that was not created."""
    from cutienator.QtGui import QOpenGLContext, QOpenGLExtraFunctions
    from cutienator.QtGui import QOpenGLFunctions
    first, second = QOpenGLContext(), QOpenGLContext()
    second.setShareContext(first)
    self.assertIs(second.shareContext(), first)
    for kind in (QOpenGLFunctions, QOpenGLExtraFunctions):
      with self.assertRaises(ValueError):
        kind(first)
    self._remove(first)
    self.assertIsNone(second.shareContext())
    second.create()

  def test_charts(self) -> None:
    """A view shows an empty chart where its own has gone, and what one chart
    has no other takes."""
    self._needs('QtCharts')
    from cutienator import QtCharts as C
    from cutienator.QtCore import Qt
    first, second = C.QChart(), C.QChart()
    views = C.QChartView(first), C.QChartView()
    views[1].setChart(second)
    bottom = Qt.AlignmentFlag.AlignBottom
    line, axis = C.QLineSeries(), C.QValueAxis()
    line.append(1.0, 2.0)
    first.addSeries(line)
    first.addAxis(axis, bottom)
    line.attachAxis(axis)
    with self.assertRaises(ValueError):
      second.addSeries(line)
    with self.assertRaises(ValueError):
      second.addAxis(axis, bottom)
    with self.assertRaises(ValueError):
      second.setAxisX(axis)
    first.removeAxis(axis)
    first.removeSeries(line)
    second.addSeries(line)
    second.setAxisX(axis, line)
    self.assertIs(line.chart(), second)
    empty = C.QChartView()
    for view in (*views, empty):
      self._drawn(view)
      self._remove(view.chart())
      self.assertIsNotNone(view.chart())
      self._drawn(view)

  def test_bars_of_two_series(self) -> None:
    """A set of bars belongs to one series."""
    for part, kind in (('QtCharts', 'QBarSeries'),
                       ('QtCharts', 'QHorizontalStackedBarSeries'),
                       ('QtGraphs', 'QBarSeries')):
      if part not in Rituals.getInstalledParts():
        continue
      module = importlib.import_module('cutienator.%s' % part)
      one, two = [getattr(module, kind)() for _ in range(2)]
      mine, other = module.QBarSet('a'), module.QBarSet('b')
      self.assertTrue(one.append(mine))
      self.assertTrue(two.append(other))
      for way in (lambda: one.append(other), lambda: one.append([other]),
                  lambda: one.append(two.barSets()),
                  lambda: one.insert(0, other)):
        with self.assertRaises(ValueError):
          way()
      self.assertFalse(one.append(mine))
      self.assertEqual((one.count(), two.count()), (1, 1))
      self.assertTrue(two.take(other))
      self.assertTrue(one.insert(0, other))
      self.assertIs(one.barSets()[0], other)

  def test_the_renderer_of_a_picture(self) -> None:
    """An item handed the renderer it was made with keeps it."""
    self._needs('QtSvgWidgets')
    from cutienator.QtSvgWidgets import QGraphicsSvgItem
    item = QGraphicsSvgItem()
    held = item.renderer()
    item.setSharedRenderer(held)
    self.assertIs(item.renderer(), held)
    self.assertFalse(held.uglySide.isGone())
    held.load(b'<svg width="40" height="30" '
              b'xmlns="http://www.w3.org/2000/svg"/>')
    item.setSharedRenderer(held)
    self.assertEqual(item.boundingRect().width(), 40)

  def test_what_is_dragged_or_copied(self) -> None:
    """The drag or the clipboard has it, and removes it."""
    room, clipboard = W.QLabel('a'), QGuiApplication.clipboard()
    for owner in (QDrag(room), clipboard):
      data = QMimeData()
      data.setText('a')
      owner.setMimeData(data)
      self._stays(data)
      owner.setMimeData(data)
      for other in (QDrag(room), clipboard):
        if other is not owner:
          with self.assertRaises(ValueError):
            other.setMimeData(data)
      self.assertEqual(owner.mimeData().text(), 'a')

  def test_a_mapper_with_no_model(self) -> None:
    """It has the empty model it began with, and says that it has none."""
    model, mapper, edit = self._model(), W.QDataWidgetMapper(), W.QLineEdit()
    mapper.setModel(model)
    mapper.addMapping(edit, 0)
    mapper.toFirst()
    mapper.setModel(None)
    self.assertIsNone(mapper.model())
    self.assertTrue(mapper.submit())
    for move in (mapper.toFirst, mapper.toLast, mapper.toNext,
                 mapper.toPrevious, mapper.revert):
      move()
    mapper.setCurrentIndex(0)
    self.assertEqual(mapper.currentIndex(), -1)
    with self.assertRaises(TypeError):
      mapper.addMapping(None, 0, b'text')

  def test_a_seat_and_its_devices(self) -> None:
    """They go with the seat, and the seat with its compositor."""
    self._needs('QtWaylandCompositor')
    from cutienator import QtWaylandCompositor as C
    for goes in ('seat', 'compositor'):
      compositor = C.QWaylandCompositor()
      with self.assertRaises(RuntimeError):
        compositor.overrideSelection(QMimeData())
      seat = C.QWaylandSeat(compositor)
      seat.initialize()
      self.assertFalse(seat.isInitialized())
      item = C.QWaylandQuickItem()
      with self.assertRaises(RuntimeError):
        item.sendMouseMoveEvent(QPointF(1, 1), seat)
      made = [C.QWaylandPointer(seat), C.QWaylandKeyboard(seat),
              C.QWaylandTouch(seat), C.QWaylandDrag(seat)]
      self._remove(seat if goes == 'seat' else compositor)
      for one in (seat, *made):
        self.assertTrue(one.uglySide.isGone(), type(one).__name__)
      output = C.QWaylandOutput()
      item.setOutput(output)
      self._remove(output)
      self.assertIsNone(item.output())
      item.setOutput(C.QWaylandOutput())

  def test_the_root_of_a_window(self) -> None:
    """A Qt3DWindow lets go of a root that goes, and keeps its aspects."""
    self._needs('Qt3DCore', 'Qt3DExtras', 'Qt3DLogic', 'Qt3DRender')
    from cutienator.Qt3DCore import QEntity
    from cutienator.Qt3DExtras import QSpriteGrid, Qt3DWindow
    from cutienator.Qt3DLogic import QLogicAspect
    from cutienator.Qt3DRender import QTexture2D
    window, aspect = Qt3DWindow(), QLogicAspect()
    window.registerAspect(aspect)
    self._stays(aspect)
    with self.assertRaises(ValueError):
      Qt3DWindow().registerAspect(aspect)
    first, second = QEntity(), QEntity()
    window.setRootEntity(first)
    self._remove(first)
    window.setRootEntity(second)
    self.assertIsNotNone(second.parentNode())
    window.setRootEntity(None)
    self.assertIsNone(second.parentNode())
    grid, texture = QSpriteGrid(), QTexture2D()
    grid.setTexture(texture)
    self._remove(texture)
    self.assertIsNone(grid.texture())
    grid.setTexture(QTexture2D())

  def test_the_lines_of_an_area(self) -> None:
    """It holds them, and draws without one that goes."""
    self._needs('QtCharts')
    from cutienator.QtCharts import QAreaSeries, QChart, QChartView
    from cutienator.QtCharts import QLineSeries
    for goes in ('upper', 'lower', 'parent', 'none'):
      lines = [QLineSeries(), QLineSeries()]
      for x in range(4):
        lines[0].append(x, 3 + x % 2)
        lines[1].append(x, x % 2)
      area, chart = QAreaSeries(*lines), QChart()
      self.assertIsNone(area.parent())
      chart.addSeries(area)
      chart.createDefaultAxes()
      view = QChartView(chart)
      view.resize(200, 150)
      self.assertFalse(view.grab().isNull())
      if goes == 'parent':
        room = QObject()
        lines[0].setParent(room)
        self._remove(room)
      elif goes != 'none':
        self._remove(lines[goes == 'lower'])
      del lines
      gc.collect()
      self.app.processEvents()
      view.resize(220, 170)
      self.assertFalse(view.grab().isNull())
      left = goes in ('lower', 'none')
      self.assertEqual(area.upperSeries().count(), 4 if left else 0)
      self.assertEqual(area.lowerSeries() is None, goes == 'lower')
      self.assertEqual(len(chart.series()), 1)
      self.assertEqual(len(area.attachedAxes()), 2)
      area.setUpperSeries(QLineSeries())
      self.assertFalse(view.grab().isNull())

  def test_a_timer_of_an_object_that_goes(self) -> None:
    """A QBasicTimer sends nothing to what is no more."""
    seen = []

    class Mine(QObject):
      """Counts its events."""

      def timerEvent(self, event: Any) -> None:
        """One more."""
        seen.append(event)

    timers, mine = [QBasicTimer(), QBasicTimer()], Mine()
    for timer in timers:
      timer.start(1, mine)
    self._wait(lambda: len(seen) > 3)
    self._remove(mine)
    count = len(seen)
    done = []
    QTimer.singleShot(30, lambda: done.append(1))
    self._wait(lambda: done)
    self.assertEqual(len(seen), count)
    for timer in timers:
      timer.stop()

  def _wait(self, there: Any) -> None:
    """Lets Qt run until something is there."""
    end = time.monotonic() + 20
    while not there():
      self.app.processEvents()
      self.assertLess(time.monotonic(), end)

  def test_a_lock_of_a_loop_that_goes(self) -> None:
    """It is not removed after what it would tell of its end."""
    for kind in (QEventLoop, QThread):
      thing = kind()
      lock = QEventLoopLocker(thing)
      self._remove(thing)
      del lock
      gc.collect()

  def test_cookies_and_a_cache(self) -> None:
    """Managers may share a jar; a cache belongs to one."""
    self._needs('QtNetwork')
    from cutienator.QtCore import QUrl
    from cutienator.QtNetwork import QNetworkAccessManager, QNetworkCookie
    from cutienator.QtNetwork import QNetworkCookieJar, QNetworkDiskCache
    one, two = QNetworkAccessManager(), QNetworkAccessManager()
    jar, url = QNetworkCookieJar(), QUrl('http://a.b/')
    jar.setCookiesFromUrl([QNetworkCookie(b'a', b'b')], url)
    one.setCookieJar(jar)
    jar.setParent(None)
    two.setCookieJar(jar)
    self.assertEqual(len(one.cookieJar().cookiesForUrl(url)), 1)
    self._remove(jar)
    for manager in (one, two):
      self.assertEqual(len(manager.cookieJar().cookiesForUrl(url)), 0)
      manager.setCookieJar(QNetworkCookieJar())
    cache = QNetworkDiskCache()
    one.setCache(cache)
    one.setCache(cache)
    self._stays(cache)
    with self.assertRaises(ValueError):
      two.setCache(cache)
    one.setCache(None)
    self.assertTrue(cache.uglySide.isGone())

  def test_a_shader_that_goes(self) -> None:
    """Its program has it no more."""
    self._needs('QtOpenGL')
    from cutienator.QtGui import QOffscreenSurface, QOpenGLContext
    from cutienator.QtOpenGL import QOpenGLShader, QOpenGLShaderProgram
    context, surface = QOpenGLContext(), QOffscreenSurface()
    surface.create()
    if not (context.create() and context.makeCurrent(surface)):
      raise unittest.SkipTest('there is no OpenGL here')
    program = QOpenGLShaderProgram()
    shader = QOpenGLShader(QOpenGLShader.ShaderTypeBit.Vertex)
    self.assertTrue(shader.compileSourceCode(
        'void main() { gl_Position = vec4(0.); }'))
    self.assertTrue(program.addShader(shader))
    self._remove(shader)
    self.assertEqual(len(program.shaders()), 0)
    program.removeAllShaders()
    context.doneCurrent()

  def test_a_job_of_a_window(self) -> None:
    """The window removes it as it has run."""
    self._needs('QtQuick')
    from cutienator.QtCore import QRunnable
    from cutienator.QtQuick import QQuickWindow

    class Job(QRunnable):
      """One that does nothing."""

      def run(self) -> None:
        """Nothing."""

    job, stage = Job(), QQuickWindow.RenderStage.BeforeRenderingStage
    windows = QQuickWindow(), QQuickWindow()
    windows[0].scheduleRenderJob(job, stage)
    for window in windows:
      with self.assertRaises(ValueError):
        window.scheduleRenderJob(job, stage)

  def test_the_parts_of_a_widget(self) -> None:
    """What Qt made inside of one for its own use no program removes."""
    split, bar, spin = W.QSplitter(), W.QToolBar(), W.QSpinBox()
    split.addWidget(W.QLabel('a'))
    split.addWidget(W.QLabel('b'))
    action, combo, edit = bar.addAction('a'), W.QComboBox(), W.QLineEdit()
    between = bar.addSeparator()
    table, window = W.QTableWidget(2, 2), W.QMainWindow()
    dock, box = W.QDockWidget(), W.QMessageBox()
    combo.setEditable(True)
    edit.setClearButtonEnabled(True)
    wizard, days, tabs = W.QWizard(), W.QCalendarWidget(), W.QTabWidget()
    wizard.addPage(W.QWizardPage())
    button = W.QWizard.WizardButton.NextButton
    parts = [
        split.handle(1), bar.widgetForAction(action),
        bar.widgetForAction(between), spin.findChild(W.QLineEdit),
        combo.lineEdit(), edit.findChild(W.QToolButton),
        wizard.button(button), tabs.findChild(W.QStackedWidget),
        days.findChild(W.QToolButton, 'qt_calendar_prevmonth'),
        table.findChild(W.QAbstractButton),
        window.layout(), bar.layout(), dock.layout(), box.layout(),
        *wizard.findChildren(W.QLayout),
    ]
    for number, part in enumerate(parts):
      with self.subTest(number=number):
        self._stays(part)
    with self.assertRaises(RuntimeError):
      W.QWidgetAction(bar).deleteWidget(parts[1])
    with self.assertRaises(RuntimeError):
      W.QWidget().setLayout(window.layout())

  def test_what_is_no_part(self) -> None:
    """What a function made for the program, or a program put there."""
    window, bar = W.QMainWindow(), W.QToolBar()
    menu = window.menuBar().addMenu('a')
    edit = W.QLineEdit()
    bar.addWidget(edit)
    box, message = W.QDialogButtonBox(), W.QMessageBox()
    room = W.QMdiArea()
    for one in (window.addToolBar('a'), menu, edit,
                box.addButton(W.QDialogButtonBox.StandardButton.Ok),
                message.addButton(W.QMessageBox.StandardButton.Ok),
                room.addSubWindow(W.QLabel('a'))):
      self._remove(one)
    self.assertEqual(len(box.buttons()), 0)
    self.assertEqual(len(message.buttons()), 0)
    self.assertEqual(len(room.subWindowList()), 0)
    page, wizard = W.QWizardPage(), W.QWizard()
    wizard.addPage(page)
    for holder in (W.QWidget(), page):
      layout = W.QVBoxLayout(holder)
      layout.addWidget(W.QLabel('a'))
      self._remove(layout)
      self.assertIsNone(holder.layout())
    room, other = W.QWidget(), W.QWidget()
    layout = W.QVBoxLayout(room)
    other.setLayout(layout)
    self.assertIs(other.layout(), layout)

  def test_an_observer(self) -> None:
    """One server has it, and removes it."""
    self._needs('QtSerialBus')
    from cutienator import QtSerialBus as S

    class Mine(S.QModbusTcpConnectionObserver):
      """Takes all."""

      def acceptNewConnection(self, client: Any) -> bool:
        """Takes it."""
        return True

    first, second, one = S.QModbusTcpServer(), S.QModbusTcpServer(), Mine()
    first.installConnectionObserver(one)
    with self.assertRaises(ValueError):
      second.installConnectionObserver(one)

  def test_the_driver_of_a_database(self) -> None:
    """A database and its copies have it, and remove it."""
    self._needs('QtSql')
    from cutienator.QtSql import QSqlDatabase
    if 'QSQLITE' not in [*QSqlDatabase.drivers()]:
      raise unittest.SkipTest('there is no SQLite here')
    base = QSqlDatabase.addDatabase('QSQLITE', 'p272')
    base.setDatabaseName(':memory:')
    self.assertTrue(base.open())
    driver, copied = base.driver(), QSqlDatabase(base)
    self._stays(driver)
    with self.assertRaises(ValueError):
      QSqlDatabase(driver)
    with self.assertRaises(ValueError):
      QSqlDatabase.addDatabase(driver, 'p272b')
    self.assertIs(copied.driver(), driver)
    self.assertTrue(copied.isOpen())
    base.close()
    del base, copied
    gc.collect()
    QSqlDatabase.removeDatabase('p272')
    self.assertTrue(driver.uglySide.isGone())

  def test_masks_of_a_socket(self) -> None:
    """Qt's own takes the place of one that has gone."""
    self._needs('QtWebSockets')
    from cutienator.QtWebSockets import QMaskGenerator, QWebSocket

    class Mine(QMaskGenerator):
      """Masks with one number."""

      def seed(self) -> bool:
        """It needs none."""
        return True

      def nextMask(self) -> int:
        """The number."""
        return 5

    socket, mine = QWebSocket(), Mine()
    socket.setMaskGenerator(mine)
    self.assertIs(socket.maskGenerator(), mine)
    self._remove(mine)
    self.assertIsNotNone(socket.maskGenerator())
    socket.ping()

  def test_a_task_of_the_network(self) -> None:
    """It says that it cannot start, once what sends has gone."""
    self._needs('QtNetwork', 'QtTaskTree')
    from cutienator.QtNetwork import QNetworkAccessManager
    from cutienator.QtTaskTree import QNetworkReplyWrapper
    task, manager, said = QNetworkReplyWrapper(), QNetworkAccessManager(), []
    task.setNetworkAccessManager(manager)
    task.done.connect(lambda *given: said.append(given))
    self._remove(manager)
    task.start()
    self.assertEqual(len(said), 1)

  def test_a_group_of_stacks(self) -> None:
    """A QUndoStack that is not in the group is not made the active one."""
    from cutienator.QtGui import QUndoGroup, QUndoStack
    group, stack, other = QUndoGroup(), QUndoStack(), QUndoStack()
    group.setActiveStack(stack)
    self.assertIsNone(group.activeStack())
    group.addStack(other)
    group.setActiveStack(other)
    self.assertIs(group.activeStack(), other)
    self._remove(other)
    self._remove(stack)
    self.assertIsNone(group.activeStack())
    self.assertFalse(group.canRedo())

  def test_a_state_of_history(self) -> None:
    """It has no way to go by default once that has gone."""
    self._needs('QtStateMachine')
    from cutienator.QtStateMachine import QHistoryState, QSignalTransition
    state, way = QHistoryState(), QSignalTransition()
    state.setDefaultTransition(way)
    self.assertIs(state.defaultTransition(), way)
    self._remove(way)
    self.assertIsNone(state.defaultTransition())
    self.assertIsNone(state.defaultState())

  def test_a_designer(self) -> None:
    """What the core of a designer is for is of no use without it."""
    self._needs('QtDesigner')
    from cutienator.QtDesigner import QDesignerFormEditorInterface
    from cutienator.QtDesigner import QDesignerIntegration
    core = QDesignerFormEditorInterface()
    integration = QDesignerIntegration(core)
    self._remove(core)
    with self.assertRaises(RuntimeError):
      integration.updateCustomWidgetPlugins()

  def tearDown(self) -> None:
    """What a test left goes, and nothing asks for it any more."""
    gc.collect()
    self.app.processEvents()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete.value)
    BaseTest.tearDown(self)


if __name__ == '__main__':  # pragma: no cover
  unittest.main()
