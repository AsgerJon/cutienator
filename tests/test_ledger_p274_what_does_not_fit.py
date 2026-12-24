"""
TestWhatDoesNotFit tests objects handed to where they cannot be: to
themselves, to each other in a circle, or back to what gave them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import gc
import sys
import unittest

from worktoy.work_test import BaseTest

import cutienator.QtWidgets as W
from cutienator.occult import Rituals
from cutienator.QtCore import QIdentityProxyModel, QItemSelection
from cutienator.QtCore import QItemSelectionModel, QParallelAnimationGroup
from cutienator.QtCore import QPauseAnimation, QPoint, QPointF
from cutienator.QtCore import QSequentialAnimationGroup
from cutienator.QtCore import QSortFilterProxyModel, Qt, QTimer
from cutienator.QtCore import QTransposeProxyModel
from cutienator.QtGui import QStandardItem, QStandardItemModel
from cutienator.QtGui import QTextCharFormat


class TestWhatDoesNotFit(BaseTest):
  """The ledger's P274."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = W.QApplication.instance() or W.QApplication(sys.argv[:1])

  def _needs(self, *parts: str) -> None:
    """Skips a test for a part that is not installed."""
    for part in parts:
      if part not in Rituals.getInstalledParts():
        raise unittest.SkipTest('%s is not installed here' % part)

  def test_a_widget_in_its_own_layout(self) -> None:
    """Each function that takes it goes around for ever in Qt."""
    field = W.QFormLayout.ItemRole.FieldRole
    ways = (
        (W.QGridLayout, lambda layout, room: layout.addWidget(room)),
        (W.QFormLayout, lambda layout, room: layout.setWidget(
            0, field, room)),
        (W.QStackedLayout, lambda layout, room: layout.addWidget(room)),
        (W.QStackedLayout, lambda layout, room: layout.insertWidget(
            0, room)),
        (W.QVBoxLayout, lambda layout, room: layout.setMenuBar(room)),
        (W.QVBoxLayout, lambda layout, room: layout.addChildWidget(room)),
    )
    for kind, way in ways:
      room = W.QWidget()
      layout = kind(room)
      with self.assertRaises(ValueError):
        way(layout, room)
      self.assertEqual(layout.count(), 0)
      way(layout, W.QLabel('a'))
      room.show()
      self.assertFalse(room.grab().isNull())
    room, label = W.QWidget(), W.QLabel('a')
    layout = W.QVBoxLayout(room)
    layout.addWidget(label)
    with self.assertRaises(ValueError):
      layout.replaceWidget(label, room)
    self.assertIs(layout.itemAt(0).widget(), label)

  def test_a_layout_that_has_the_widget(self) -> None:
    """The widget was put into it before it was for the widget."""
    outer = W.QWidget()
    room = W.QWidget(outer)
    for given in (room, outer):
      layout, inner = W.QVBoxLayout(), W.QHBoxLayout()
      layout.addWidget(W.QLabel('a'))
      layout.addLayout(inner)
      inner.addWidget(given)
      with self.assertRaises(ValueError):
        room.setLayout(layout)
      self.assertIsNone(room.layout())
      inner.removeWidget(given)
      given.setParent(None if given is outer else outer)
    layout = W.QVBoxLayout()
    layout.addWidget(W.QLabel('a'))
    room.setLayout(layout)
    self.assertIs(room.layout(), layout)

  def test_the_title_of_a_dock(self) -> None:
    """A button of the title that goes is no title."""
    dock = W.QDockWidget('a')
    buttons = dock.findChildren(W.QAbstractButton)
    self.assertGreater(len(buttons), 0)
    for button in buttons:
      with self.assertRaises(ValueError):
        dock.setTitleBarWidget(button)
    title = W.QPushButton('b')
    dock.setTitleBarWidget(title)
    self.assertIs(dock.titleBarWidget(), title)
    dock.setTitleBarWidget(None)

  def test_bars_handed_back(self) -> None:
    """What has a bar keeps it, and takes none that another has."""
    first, second = W.QTabWidget(), W.QTabWidget()
    first.addTab(W.QLabel('a'), 'a')
    bar = first.tabBar()
    first.setTabBar(bar)
    self.assertIs(first.tabBar(), bar)
    self.assertEqual(bar.count(), 1)
    with self.assertRaises(ValueError):
      second.setTabBar(bar)
    area, other = W.QScrollArea(), W.QScrollArea()
    across, down = area.horizontalScrollBar(), area.verticalScrollBar()
    area.setHorizontalScrollBar(across)
    area.setVerticalScrollBar(down)
    self.assertIs(area.horizontalScrollBar(), across)
    self.assertIs(area.verticalScrollBar(), down)
    for given in (across, down):
      with self.assertRaises(ValueError):
        other.setHorizontalScrollBar(given)
      with self.assertRaises(ValueError):
        other.setVerticalScrollBar(given)
    with self.assertRaises(ValueError):
      area.setVerticalScrollBar(across)
    mine = W.QScrollBar()
    area.setVerticalScrollBar(mine)
    self.assertIs(area.verticalScrollBar(), mine)
    for part in area.findChildren(W.QWidget):
      if part.objectName().startswith('qt_scrollarea_'):
        with self.assertRaises(ValueError):
          area.addScrollBarWidget(part, Qt.AlignmentFlag.AlignLeft)
    area.show()
    self.assertFalse(area.grab().isNull())

  def test_inner_parts(self) -> None:
    """What Qt made inside of a widget is nothing to put there."""
    model = QStandardItemModel(2, 1)
    for view in (W.QListView(), W.QTableView(), W.QTreeView()):
      view.setModel(model)
      with self.assertRaises(ValueError):
        view.setIndexWidget(model.index(0, 0), view.viewport())
      view.setViewport(view.viewport())
      view.show()
      self.assertFalse(view.grab().isNull())
    area = W.QScrollArea()
    with self.assertRaises(ValueError):
      area.setWidget(area.viewport())
    area.setWidget(W.QLabel('a'))
    self.assertEqual(area.widget().text(), 'a')

  def test_the_pages_of_a_wizard(self) -> None:
    """A page is in one wizard, and in one place of it."""
    first, second, page = W.QWizard(), W.QWizard(), W.QWizardPage()
    number = first.addPage(page)
    for wizard in (first, second):
      with self.assertRaises(ValueError):
        wizard.addPage(page)
      with self.assertRaises(ValueError):
        wizard.setPage(7, page)
    self.assertEqual([*first.pageIds()], [number])
    first.removePage(number)
    second.setPage(7, page)
    self.assertIs(second.page(7), page)
    second.show()
    self.assertFalse(second.grab().isNull())

  def test_what_a_completer_found(self) -> None:
    """It is no model to find something in for the same completer."""
    completer, filtered = W.QCompleter(['abc', 'b']), QSortFilterProxyModel()
    completer.setCompletionPrefix('a')
    found = completer.completionModel()
    filtered.setSourceModel(found)
    for given in (found, filtered):
      with self.assertRaises(ValueError):
        completer.setModel(given)
    self.assertEqual(completer.completionCount(), 1)
    other = W.QCompleter()
    other.setModel(filtered)
    self.assertIs(other.model(), filtered)

  def test_a_machine_in_itself(self) -> None:
    """Nor in a state it has."""
    self._needs('QtStateMachine')
    from cutienator.QtStateMachine import QState, QStateMachine
    machine, other, state = QStateMachine(), QStateMachine(), QState()
    with self.assertRaises(ValueError):
      machine.addState(machine)
    machine.addState(other)
    with self.assertRaises(ValueError):
      other.addState(machine)
    other.addState(state)
    self.assertIs(state.parent(), other)

  def test_graphics_widgets_in_each_other(self) -> None:
    """As other items: they are objects too, and were looked at as those."""
    for kind in (W.QGraphicsWidget, W.QGraphicsRectItem):
      first, second, third = [kind() for _ in range(3)]
      first.setParentItem(second)
      second.setParentItem(third)
      with self.assertRaises(ValueError):
        third.setParentItem(first)
      with self.assertRaises(ValueError):
        second.setParentItem(second)
      self.assertIs(first.parentItem(), second)
      self.assertIsNone(third.parentItem())

  def test_what_a_wizard_and_a_column_view_have(self) -> None:
    """The parts of a wizard are not beside them, nor a view in itself."""
    wizard, columns = W.QWizard(), W.QColumnView()
    wizard.addPage(W.QWizardPage())
    inner = [each for each in wizard.findChildren(W.QWidget)
             if type(each) is W.QWidget and each.parentWidget() is wizard]
    self.assertGreater(len(inner), 0)
    for each in inner:
      with self.assertRaises(ValueError):
        wizard.setSideWidget(each)
    side = W.QLabel('a')
    wizard.setSideWidget(side)
    self.assertIs(wizard.sideWidget(), side)
    columns.setModel(QStandardItemModel(2, 1))
    with self.assertRaises(ValueError):
      columns.setPreviewWidget(columns)

  def test_what_is_selected_elsewhere(self) -> None:
    """A tree with items of its own takes what selects in its model alone."""
    tree, other = W.QTreeWidget(), QStandardItemModel(2, 1)
    tree.addTopLevelItem(W.QTreeWidgetItem(['a']))
    held = tree.selectionModel()
    with self.assertRaises(ValueError):
      tree.setSelectionModel(QItemSelectionModel(other))
    self.assertIs(tree.selectionModel(), held)
    mine = QItemSelectionModel(tree.model())
    tree.setSelectionModel(mine)
    self.assertIs(tree.selectionModel(), mine)
    tree.topLevelItem(0).setSelected(True)
    self.assertEqual(len(tree.selectedItems()), 1)
    self.assertTrue(mine.hasSelection())

  def test_a_format_of_no_family(self) -> None:
    """The first of no families is no text."""
    form = QTextCharFormat()
    self.assertEqual(form.fontFamily(), '')
    form.setFontFamilies([])
    self.assertEqual(form.fontFamily(), '')
    form.setFontFamilies(['a', 'b'])
    self.assertEqual(form.fontFamily(), 'a')

  def test_the_handle_of_a_splitter(self) -> None:
    """It is nothing a splitter has beside its handles."""
    first, second = W.QSplitter(), W.QSplitter()
    for splitter in (first, second):
      splitter.addWidget(W.QLabel('a'))
      splitter.addWidget(W.QLabel('b'))
    handle = first.handle(1)
    for splitter in (first, second):
      with self.assertRaises(ValueError):
        splitter.addWidget(handle)
      with self.assertRaises(ValueError):
        splitter.insertWidget(0, handle)
      with self.assertRaises(ValueError):
        splitter.replaceWidget(0, handle)
      self.assertEqual(splitter.count(), 2)

  def test_a_bar_on_its_own_tab(self) -> None:
    """Neither the bar nor what it is in is a button on a tab of it."""
    room = W.QWidget()
    bar, side = W.QTabBar(room), W.QTabBar.ButtonPosition.LeftSide
    bar.addTab('a')
    for given in (bar, room):
      with self.assertRaises(ValueError):
        bar.setTabButton(0, side, given)
    self.assertIsNone(bar.tabButton(0, side))

  def test_a_style_on_itself(self) -> None:
    """Two that are built on each other ask each other for ever."""
    first, second = W.QProxyStyle(), W.QProxyStyle()
    with self.assertRaises(ValueError):
      first.setBaseStyle(first)
    first.setBaseStyle(second)
    with self.assertRaises(ValueError):
      second.setBaseStyle(first)
    room = W.QPushButton('a')
    room.setStyle(first)
    room.show()
    self.assertFalse(room.grab().isNull())
    room.setStyle(None)

  def test_a_menu_that_is_a_part(self) -> None:
    """One that was given a parent is a window again as it is opened."""
    room = W.QWidget()
    button, bar = W.QPushButton('a', room), W.QMenuBar(room)
    room.show()
    for way in ('popup', 'button', 'of the bar', 'in a layout'):
      menu = bar.addMenu('x') if way == 'of the bar' else W.QMenu('x')
      menu.addAction('one')
      if way == 'in a layout':
        inner = W.QWidget(room)
        W.QVBoxLayout(inner).addWidget(menu)
      else:
        menu.setParent(room)
      self.assertFalse(menu.isWindow())
      if way == 'button':
        button.setMenu(menu)
        QTimer.singleShot(50, menu.close)
        button.showMenu()
      else:
        menu.popup(QPoint(5, 5))
        self.assertTrue(menu.isVisible())
      self.assertTrue(menu.isWindow())
      menu.close()

  def test_masks_of_items(self) -> None:
    """Each would ask the next whether a place is inside of it."""
    self._needs('QtQuick')
    from cutienator.QtQuick import QQuickItem
    first, second, third = [QQuickItem() for _ in range(3)]
    first.setContainmentMask(second)
    second.setContainmentMask(third)
    with self.assertRaises(ValueError):
      third.setContainmentMask(first)
    with self.assertRaises(ValueError):
      second.setContainmentMask(first)
    self.assertFalse(first.contains(QPointF(1.0, 1.0)))
    second.setContainmentMask(None)
    third.setContainmentMask(first)
    self.assertIs(third.containmentMask(), first)

  def test_slices_in_slices(self) -> None:
    """A slice is no part of itself, nor of one in it."""
    self._needs('QtGraphs')
    from cutienator.QtGraphs import QPieSlice
    whole, part, other = [QPieSlice(word, 1.0) for word in 'abc']
    self.assertTrue(whole.append(part))
    self.assertTrue(part.append(other))
    for given in (whole, part, other):
      with self.assertRaises(ValueError):
        other.append(given)
      with self.assertRaises(ValueError):
        other.append([given])
      with self.assertRaises(ValueError):
        other.insert(0, given)
      with self.assertRaises(ValueError):
        other.replaceAll([given])
    with self.assertRaises(ValueError):
      part.replace(0, whole)
    with self.assertRaises(ValueError):
      part.replace(other, whole)
    self.assertEqual(other.subSlicesCount(), 0)
    self.assertIs(whole.subSlices()[0], part)

  def test_the_content_of_a_view(self) -> None:
    """Qt shows an item, and removed anything else it was handed."""
    self._needs('QtQuick', 'QtQuickWidgets')
    from cutienator.QtCore import QObject, QUrl
    from cutienator.QtQuick import QQuickItem, QQuickView
    from cutienator.QtQuickWidgets import QQuickWidget
    for view in (QQuickView(), QQuickWidget()):
      window = view if isinstance(view, QQuickView) else view.quickWindow()
      for given in (view, view.engine(), QObject()):
        with self.assertRaises(TypeError):
          view.setContent(QUrl(), None, given)
        self.assertFalse(given.uglySide.isGone())
      with self.assertRaises(ValueError):
        view.setContent(QUrl(), None, window.contentItem())
      item = QQuickItem()
      view.setContent(QUrl(), None, item)
      self.assertIs(view.rootObject(), item)
      view.setContent(QUrl(), None, None)

  def test_events_a_program_sends(self) -> None:
    """A paint outside of any, and the number of no timer."""
    from cutienator.QtCore import QCoreApplication, QRect, QTimerEvent
    from cutienator.QtGui import QPaintEvent
    box, edit = W.QGroupBox('a'), W.QLineEdit('abc')
    for widget in (box, edit):
      widget.resize(80, 50)
      widget.show()
    paint, timer = QPaintEvent(QRect(0, 0, 9, 9)), QTimerEvent(0)
    box.paintEvent(paint)
    QCoreApplication.sendEvent(box, paint)
    edit.timerEvent(timer)
    QCoreApplication.sendEvent(edit, timer)
    self.assertFalse(box.grab().isNull())

  def test_a_renderer_with_no_context(self) -> None:
    """It makes a framebuffer object where OpenGL is current."""
    self._needs('QtQuick', 'QtOpenGL')
    from cutienator.QtCore import QSize
    from cutienator.QtGui import QOpenGLContext
    from cutienator.QtQuick import QQuickFramebufferObject

    class Mine(QQuickFramebufferObject.Renderer):
      """One that draws nothing."""

      def render(self) -> None:
        """Nothing."""

    self.assertIsNone(QOpenGLContext.currentContext())
    with self.assertRaises(RuntimeError):
      Mine().createFramebufferObject(QSize(9, 9))

  def test_a_module_registered_twice(self) -> None:
    """Qt ends the program there; one that has gone gives its name back."""
    self._needs('QtQml')
    from cutienator.QtQml import QQmlModuleRegistration
    call = ctypes.CFUNCTYPE(None)(lambda: None)
    where = ctypes.cast(call, ctypes.c_void_p).value
    first = QQmlModuleRegistration('some.module', where)
    first.uglySide.getAddress()
    with self.assertRaises(ValueError):
      QQmlModuleRegistration('some.module', 1, where)
    del first
    gc.collect()
    second = QQmlModuleRegistration('some.module', where)
    self.assertGreater(second.uglySide.getAddress(), 0)
    del second
    gc.collect()

  def test_a_proxy_handed_back(self) -> None:
    """A series that is handed the proxy it has keeps it."""
    self._needs('QtGraphs', 'QtDataVisualization')
    from cutienator import QtDataVisualization, QtGraphs
    for kind, proxy in ((getattr(part, 'Q%s3DSeries' % word),
                         getattr(part, 'Q%sDataProxy' % word))
                        for part in (QtDataVisualization, QtGraphs)
                        for word in ('Bar', 'Scatter', 'Surface')):
      series = kind()
      held = series.dataProxy()
      series.setDataProxy(held)
      self.assertIs(series.dataProxy(), held)
      self.assertFalse(held.uglySide.isGone())
      other = proxy()
      series.setDataProxy(other)
      self.assertIs(series.dataProxy(), other)
      self.assertTrue(held.uglySide.isGone())

  def test_the_root_of_a_model(self) -> None:
    """The item a model has all others in goes into nothing."""
    model, other = QStandardItemModel(), QStandardItemModel()
    item = QStandardItem('a')
    model.appendRow(item)
    other.appendRow(QStandardItem('b'))
    ways = (
        lambda root: model.appendRow(root),
        lambda root: model.appendRow([root]),
        lambda root: model.insertRow(0, root),
        lambda root: model.insertRow(0, [root]),
        lambda root: model.appendColumn([root]),
        lambda root: model.insertColumn(0, [root]),
        lambda root: model.setItem(0, root),
        lambda root: model.setItem(0, 0, root),
        lambda root: item.appendRow(root),
        lambda root: item.appendRow([root]),
        lambda root: item.appendRows([root]),
        lambda root: item.appendColumn([root]),
        lambda root: item.insertRow(0, root),
        lambda root: item.insertRow(0, [root]),
        lambda root: item.insertRows(0, [root]),
        lambda root: item.insertColumn(0, [root]),
        lambda root: item.setChild(0, root),
        lambda root: item.setChild(0, 0, root),
    )
    for each in (model, other):
      for way in ways:
        with self.assertRaises(ValueError):
          way(each.invisibleRootItem())
    self.assertEqual((model.rowCount(), model.columnCount()), (1, 1))
    self.assertIs(model.item(0), item)
    self.assertFalse(item.hasChildren())

  def test_items_in_a_circle(self) -> None:
    """An item is no part of itself, nor of one in it."""
    top, middle, low = [QStandardItem(word) for word in 'abc']
    top.appendRow(middle)
    middle.appendRow(low)
    for given in (top, middle, low):
      with self.assertRaises(ValueError):
        low.appendRow(given)
      with self.assertRaises(ValueError):
        low.appendRows([QStandardItem('d'), given])
      with self.assertRaises(ValueError):
        low.setChild(0, 0, given)
    self.assertFalse(low.hasChildren())
    self.assertIsNone(top.parent())
    low.appendRow(QStandardItem('d'))
    self.assertEqual(low.child(0).text(), 'd')
    model = QStandardItemModel()
    model.appendRow(top)
    self.assertIs(model.item(0), top)

  def test_animations_in_a_circle(self) -> None:
    """A group is no part of itself, nor of one in it."""
    outer, inner = QSequentialAnimationGroup(), QParallelAnimationGroup()
    outer.addAnimation(inner)
    for group, given in ((outer, outer), (inner, inner), (inner, outer)):
      with self.assertRaises(ValueError):
        group.addAnimation(given)
      with self.assertRaises(ValueError):
        group.insertAnimation(0, given)
    inner.addAnimation(QPauseAnimation(20))
    self.assertEqual(outer.duration(), 20)
    self.assertEqual(outer.animationCount(), 1)

  def test_engines_of_a_printer(self) -> None:
    """Qt removes those a printer was made with as others come."""
    self._needs('QtPrintSupport')
    from cutienator.QtPrintSupport import QPrinter
    printer, other = QPrinter(), QPrinter()
    for each in (printer, other):
      each.setOutputFormat(QPrinter.PdfFormat)
      each.setCreator('someone')
    engines = printer.printEngine(), printer.paintEngine()
    printer.setEngines(*engines)
    self.assertEqual(printer.creator(), 'someone')
    self.assertIs(printer.printEngine(), engines[0])
    for given in (
        (engines[0], None), (None, engines[1]), (None, None),
        (other.printEngine(), other.paintEngine()),
        (engines[0], other.paintEngine())):
      with self.assertRaises(ValueError):
        printer.setEngines(*given)
      self.assertEqual(printer.creator(), 'someone')

  def test_an_index_of_another_model(self) -> None:
    """Two proxies of Qt trust an index to be one of their own."""
    model = QStandardItemModel(4, 4)
    model.setItem(0, QStandardItem('a'))
    model.item(0).appendRow(QStandardItem('b'))
    model.setItem(1, 1, QStandardItem('c'))
    sorting = QSortFilterProxyModel()
    sorting.setSourceModel(model)
    for kind in (QIdentityProxyModel, QTransposeProxyModel):
      proxy = kind()
      proxy.setSourceModel(model)
      inner = model.index(0, 0, model.index(0, 0))
      for index in (sorting.index(2, 1), model.index(2, 1), inner):
        for ask in (
            proxy.data, proxy.itemData, proxy.flags, proxy.buddy, proxy.span,
            proxy.parent, proxy.rowCount, proxy.columnCount,
            proxy.hasChildren, proxy.mapToSource, proxy.clearItemData,
            lambda given: proxy.setData(given, 'd'),
            lambda given: proxy.sibling(0, 0, given),
            lambda given: proxy.index(0, 0, given),
            lambda given: proxy.insertRows(0, 1, given),
            lambda given: proxy.removeColumns(0, 1, given),
            lambda given: proxy.match(given, 0, 'a')):
          with self.assertRaises(ValueError):
            ask(index)
        chosen = proxy.mapSelectionToSource(QItemSelection(index, index))
        self.assertEqual(len(chosen.indexes()), 0)
      for index in (sorting.index(2, 1), proxy.index(0, 0)):
        with self.assertRaises(ValueError):
          proxy.mapFromSource(index)
      self.assertEqual((model.rowCount(), model.columnCount()), (4, 4))
      mine = proxy.mapFromSource(model.index(1, 1))
      self.assertEqual(proxy.data(mine), 'c')
      self.assertEqual(proxy.mapToSource(mine), model.index(1, 1))
      self.assertFalse(proxy.parent(mine).isValid())
      self.assertTrue(proxy.mapFromSource(inner).parent().isValid())
      with self.assertRaises(ValueError):
        kind().mapFromSource(model.index(1, 1))


if __name__ == '__main__':  # pragma: no cover
  unittest.main()
