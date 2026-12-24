"""
TestWhatGoesFirst tests two and three objects that Qt has read each other by
a bare address, where one of them goes, moves or was never there.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import os
import sys
import time
import unittest
from typing import TYPE_CHECKING

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from worktoy.work_test import BaseTest  # NOQA

from cutienator.occult import Rituals  # NOQA
from cutienator.QtCore import QCoreApplication, QEvent, QMimeData  # NOQA
from cutienator.QtCore import QObject, QRectF, QSizeF  # NOQA
from cutienator.QtCore import QStringListModel, Qt  # NOQA
from cutienator.QtGui import QAction, QDrag, QKeyEvent  # NOQA
from cutienator.QtGui import QStandardItem, QStandardItemModel  # NOQA
from cutienator.QtGui import QTextCursor, QTextDocument, QTextFrame  # NOQA
from cutienator.QtGui import QTextList, QTextListFormat, QTextTable  # NOQA
from cutienator.QtWidgets import QApplication, QCompleter  # NOQA
from cutienator.QtWidgets import QFormLayout, QGridLayout  # NOQA
from cutienator.QtWidgets import QGraphicsAnchorLayout  # NOQA
from cutienator.QtWidgets import QGraphicsBlurEffect  # NOQA
from cutienator.QtWidgets import QGraphicsGridLayout  # NOQA
from cutienator.QtWidgets import QGraphicsLayout  # NOQA
from cutienator.QtWidgets import QGraphicsLayoutItem  # NOQA
from cutienator.QtWidgets import QGraphicsLinearLayout  # NOQA
from cutienator.QtWidgets import QGraphicsRectItem, QGraphicsTextItem  # NOQA
from cutienator.QtWidgets import QGraphicsScene, QGraphicsWidget  # NOQA
from cutienator.QtWidgets import QLineEdit, QListView, QMenu  # NOQA
from cutienator.QtWidgets import QProxyStyle  # NOQA
from cutienator.QtWidgets import QRhiWidget, QStyledItemDelegate  # NOQA
from cutienator.QtWidgets import QTableView, QTreeView, QTreeWidget  # NOQA
from cutienator.QtWidgets import QVBoxLayout, QWidget  # NOQA

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class TestWhatGoesFirst(BaseTest):
  """The ledger's P280."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def _turns(self, seconds: float = 0.02) -> None:
    """Lets the events turn, with every removal asked for."""
    end = time.monotonic() + seconds
    while time.monotonic() < end:
      self.app.processEvents()
      QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
      time.sleep(0.002)

  def _goes(self, one: QObject) -> None:
    """The program removes it."""
    one.deleteLater()
    self._turns()
    self.assertTrue(one.uglySide.isGone())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  A TEXT # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_piece_of_a_text(self) -> None:
    """A table, a list and the root of a document go with their text alone;
    a QTextCursor removes that, and undo brings it back."""
    document = QTextDocument('one\ntwo')
    cursor = QTextCursor(document)
    table = cursor.insertTable(2, 2)
    cursor.movePosition(QTextCursor.MoveOperation.End)
    ones = cursor.insertList(QTextListFormat.Style.ListDisc)
    for piece in (table, ones, document.rootFrame()):
      for parent in (None, QObject()):
        with self.assertRaises(RuntimeError):
          piece.setParent(parent)
      with self.assertRaises(RuntimeError) as caught:
        piece.deleteLater()
      self.assertIn('removeSelectedText', str(caught.exception))
    self._turns()
    cursor.setPosition(table.firstPosition() - 1)
    cursor.setPosition(
        table.lastPosition() + 1, QTextCursor.MoveMode.KeepAnchor)
    self.assertIn('table', document.toHtml())
    cursor.removeSelectedText()
    self.assertNotIn('<table', document.toHtml())
    document.undo()
    self.assertIn('<table', document.toHtml())

  def test_a_piece_in_no_text(self) -> None:
    """One the program makes itself reads the document as well: it takes no
    other parent, and may be removed."""
    for make in (QTextFrame, QTextTable, QTextList):
      with self.subTest(make=make.__name__):
        document = QTextDocument('one')
        first, second = make(document), make(document)
        with self.assertRaises(RuntimeError):
          first.setParent(QObject())
        first.setParent(document)
        self._goes(second)
        self._goes(document)
        self.assertTrue(first.uglySide.isGone())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WIDGETS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_widget_that_draws_by_the_gpu(self) -> None:
    """It moves out of a window that goes, and goes after it; where it is
    shown again it draws anew."""
    seen = []

    class Drawn(QRhiWidget):
      """Notes what Qt asks of it."""

      def initialize(self, buffer: Any) -> None:
        """Asked once for each QRhi."""
        seen.append('initialize')

      def render(self, buffer: Any) -> None:
        """Asked for each picture."""
        seen.append('render')

    for shown in (False, True):
      with self.subTest(shown=shown):
        del seen[:]
        first, second = QWidget(), QWidget()
        for window in (first, second):
          QVBoxLayout(window)
          window.resize(80, 80)
        made = Drawn()
        first.layout().addWidget(made)
        first.show()
        self._turns(0.3)
        isDrawn = 'render' in seen
        self.assertEqual(made.rhi() is not None, isDrawn)
        made.setParent(second)
        self._goes(first)
        self.assertIsNone(made.rhi())
        self.assertTrue(made.grabFramebuffer().isNull() or isDrawn)
        if shown:
          del seen[:]
          second.layout().addWidget(made)
          second.show()
          made.show()
          self._turns(0.3)
          self.assertEqual('render' in seen, isDrawn)
          self.assertEqual('initialize' in seen, isDrawn)
        self._goes(made)
        self._goes(second)

  def test_an_action_of_another_menu(self) -> None:
    """A menu notes its address alone: it takes its own actions."""
    menu, other = QMenu(), QMenu()
    own, foreign = menu.addAction('own'), other.addAction('foreign')
    with self.assertRaises(ValueError):
      menu.setActiveAction(foreign)
    with self.assertRaises(ValueError):
      menu.setActiveAction(QAction('loose'))
    menu.setActiveAction(own)
    self.assertIs(menu.activeAction(), own)
    self._goes(own)
    self.assertIsNone(menu.activeAction())
    for kind in (QEvent.Type.KeyPress, QEvent.Type.KeyRelease):
      QCoreApplication.sendEvent(menu, QKeyEvent(
          kind, Qt.Key.Key_Return, Qt.KeyboardModifier.NoModifier))
    menu.setActiveAction(None)

  def test_the_item_a_layout_item_draws_by(self) -> None:
    """As it goes the layout item has none; and a widget is its own."""

    class Piece(QGraphicsLayoutItem):
      """Drawn by an item of the scene."""

      def sizeHint(self, which: Any, constraint: Any = None) -> QSizeF:
        """Asked by Qt."""
        return QSizeF(10, 10)

      def setGeometry(self, rect: Any) -> None:
        """Asked by Qt."""

    for make in (QGraphicsRectItem, QGraphicsTextItem):
      with self.subTest(make=make.__name__):
        scene, item, piece = QGraphicsScene(), make(), Piece()
        scene.addItem(item)
        piece.setGraphicsItem(item)
        self.assertIs(piece.graphicsItem(), item)
        scene.clear()
        self.assertIsNone(piece.graphicsItem())
        layout, room = QGraphicsLinearLayout(), QGraphicsWidget()
        room.setLayout(layout)
        scene.addItem(room)
        layout.addItem(piece)
        room.adjustSize()
    widget = QGraphicsWidget()
    widget.setGraphicsItem(widget)
    with self.assertRaises(ValueError):
      widget.setGraphicsItem(QGraphicsRectItem())
    with self.assertRaises(ValueError):
      widget.setGraphicsItem(None)

  def test_an_effect_and_its_source(self) -> None:
    """The source goes with the effect, and is no parent for it."""
    item, effect = QGraphicsRectItem(0, 0, 9, 9), QGraphicsBlurEffect()
    item.setGraphicsEffect(effect)
    with self.assertRaises(ValueError):
      effect.setParent(effect.source())
    self.assertIs(item.graphicsEffect(), effect)

  def test_the_style_of_a_graphics_widget(self) -> None:
    """As it goes the widget has that of its scene, and its layout reads
    that one."""
    scene, widget = QGraphicsScene(), QGraphicsWidget()
    layout = QGraphicsLinearLayout()
    widget.setLayout(layout)
    scene.addItem(widget)
    for _ in range(3):
      style = QProxyStyle()
      widget.setStyle(style)
      self.assertIs(widget.style(), style)
      self._goes(style)
      self.assertIs(widget.style(), scene.style())
      widget.adjustSize()
      layout.getContentsMargins()
    kept, other = QProxyStyle(), QProxyStyle()
    widget.setStyle(kept)
    widget.setStyle(other)
    self._goes(kept)
    self.assertIs(widget.style(), other)
    widget.setStyle(None)
    self._goes(other)
    layout.getContentsMargins()

  def test_the_parent_of_a_layout_of_widgets(self) -> None:
    """A widget, a layout or none: Qt reads any other as a layout."""
    for make in (QVBoxLayout, QGridLayout, QFormLayout):
      with self.subTest(make=make.__name__):
        layout, outer = make(), QVBoxLayout()
        with self.assertRaises(ValueError):
          layout.setParent(QObject())
        self.assertIsNone(layout.parent())
        layout.setParent(outer)
        layout.spacing()
        layout.setParent(None)
        window = QWidget()
        layout.setParent(window)
        layout.spacing()
        self._goes(window)
        self.assertTrue(layout.uglySide.isGone())

  def test_a_delegate_that_goes(self) -> None:
    """The view gets a plain one, as it had at first; one that was replaced
    before goes and changes nothing."""
    model = QStandardItemModel()
    model.appendRow([QStandardItem('a'), QStandardItem('b')])
    for make in (QTableView, QTreeView, QListView, QTreeWidget):
      with self.subTest(make=make.__name__):
        view = make()
        if make is not QTreeWidget:
          view.setModel(model)
        first, second = QStyledItemDelegate(), QStyledItemDelegate()
        view.setItemDelegate(first)
        view.setItemDelegate(second)
        self._goes(first)
        self.assertIs(view.itemDelegate(), second)
        self._goes(second)
        plain = view.itemDelegate()
        self.assertIsInstance(plain, QStyledItemDelegate)
        view.sizeHintForColumn(0)
        for ask in ('resizeColumnsToContents', 'resizeRowsToContents'):
          if hasattr(view, ask):
            getattr(view, ask)()
        view.grab()
        parent = QObject()
        view.setItemDelegate(QStyledItemDelegate(parent))
        self._goes(parent)
        self.assertIsInstance(view.itemDelegate(), QStyledItemDelegate)
        view.setItemDelegate(QStyledItemDelegate(view))
        self._goes(view)

  def test_the_model_of_a_completer(self) -> None:
    """Its popup takes that alone, whoever made the popup."""
    for given in (False, True):
      with self.subTest(given=given):
        edit, completer = QLineEdit(), QCompleter(['abc', 'abd'])
        edit.setCompleter(completer)
        popup = QTableView() if given else completer.popup()
        if given:
          completer.setPopup(popup)
        for model in (QStringListModel(['x']), None):
          with self.assertRaises(ValueError):
            popup.setModel(model)
        popup.setModel(completer.completionModel())
        completer.setModel(QStringListModel(['abq']))
        completer.setCompletionPrefix('ab')
        self.assertEqual(popup.model().rowCount(), 1)
        self._goes(completer)
        self._goes(edit)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  A SCENE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_parent_of_a_layout(self) -> None:
    """A layout that was told its parent hears that it has gone."""
    for make in (QGraphicsLinearLayout, QGraphicsGridLayout,
                 QGraphicsAnchorLayout):
      with self.subTest(make=make.__name__):
        layout, owner = make(), QGraphicsWidget()
        layout.setParentLayoutItem(owner)
        self.assertIs(layout.parentLayoutItem(), owner)
        self._goes(owner)
        self.assertIsNone(layout.parentLayoutItem())
        layout.invalidate()
        layout.activate()

  def test_a_layout_of_the_program(self) -> None:
    """What is in it goes on without it: a class of Python has no destructor
    that would take it out, as Qt's own words ask for."""

    class Pile(QGraphicsLayout):
      """Puts one upon the other."""

      def __init__(self) -> None:
        """Nothing is in it."""
        QGraphicsLayout.__init__(self)
        self.held = []

      def add(self, item: Any) -> None:
        """Takes one."""
        self.held.append(item)
        self.addChildLayoutItem(item)
        self.invalidate()

      def count(self) -> int:
        """Asked by Qt."""
        return len(self.held)

      def itemAt(self, index: int) -> Any:
        """Asked by Qt."""
        return self.held[index]

      def removeAt(self, index: int) -> None:
        """Asked by Qt."""
        self.held.pop(index).setParentLayoutItem(None)

      def sizeHint(self, which: Any, constraint: Any = None) -> Any:
        """Asked by Qt."""
        return self.held[0].effectiveSizeHint(which)

    scene, owner = QGraphicsScene(), QGraphicsWidget()
    scene.addItem(owner)
    inner, pile = [QGraphicsWidget() for _ in range(3)], Pile()
    owner.setLayout(pile)
    for one in inner:
      pile.add(one)
    self.assertIs(inner[0].parentLayoutItem(), pile)
    owner.setLayout(QGraphicsLinearLayout())
    del pile
    gc.collect()
    self._turns()
    for one in inner:
      self.assertIsNone(one.parentLayoutItem())
      one.setGeometry(QRectF(0, 0, 9, 9))
    self._goes(inner[1])
    self._goes(owner)
    self._goes(scene)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CHARTS # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _series(self) -> Any:
    """Gives each class of series with what makes a part of it."""
    if 'QtCharts' not in Rituals.getInstalledParts():
      self.skipTest('QtCharts is not here')
    from cutienator import QtCharts as Charts
    yield Charts.QPieSeries, lambda: Charts.QPieSlice('a', 1)
    yield Charts.QBarSeries, lambda: Charts.QBarSet('a')
    yield Charts.QBoxPlotSeries, lambda: Charts.QBoxSet(1, 2, 3, 4, 5)
    yield Charts.QCandlestickSeries, (
        lambda: Charts.QCandlestickSet(1, 4, 0, 3, 7))

  def test_a_part_of_a_series(self) -> None:
    """It is of the series alone from then on, whoever had it before; and
    'take' gives it back for good."""
    for make, makePart in self._series():
      for one in (True, False):
        with self.subTest(make=make.__name__, one=one):
          series, other = make(), QObject()
          parts = [makePart() for _ in range(3)]
          for part in parts:
            part.setParent(other)
          if one:
            self.assertTrue(series.append(parts[0]))
            self.assertTrue(series.insert(0, parts[1]))
            self.assertTrue(series.append(parts[2]))
          else:
            self.assertTrue(series.append(parts))
          self._goes(other)
          self.assertEqual(series.count(), 3)
          for part in parts:
            self.assertIs(part.parent(), series)
            part.setParent(series)
            with self.assertRaises(RuntimeError):
              part.setParent(QObject())
          self.assertTrue(series.take(parts[0]))
          self.assertIsNone(parts[0].parent())
          self._goes(parts[1])
          self.assertEqual(series.count(), 1)
          self._goes(series)
          self.assertFalse(parts[0].uglySide.isGone())
          self.assertTrue(parts[2].uglySide.isGone())

  def test_a_mapper_that_takes_the_place(self) -> None:
    """A model mapper fills the series from its model as a part comes, and
    removes that part before 'append' is back."""
    from cutienator import QtCharts as Charts
    model = QStandardItemModel(3, 7)
    for row in range(3):
      for column in range(7):
        model.setItem(row, column, QStandardItem(str(row + column)))
    mapper, series = Charts.QHBoxPlotModelMapper(), Charts.QBoxPlotSeries()
    mapper.setFirstBoxSetRow(0)
    mapper.setLastBoxSetRow(2)
    mapper.setModel(model)
    mapper.setSeries(series)
    for add in (series.append, lambda one: series.insert(0, one)):
      part = Charts.QBoxSet(1, 2, 3, 4, 5)
      add(part)
      self._turns()
      self.assertTrue(part.uglySide.isGone())
    self.assertGreater(series.count(), 0)

  def test_a_chart_with_a_parent(self) -> None:
    """It goes with that one, and the view shows an empty one from then on;
    where the view goes too nothing else happens."""
    from cutienator import QtCharts as Charts
    chart, parent = Charts.QChart(), QObject()
    view = Charts.QChartView(chart)
    chart.setParent(parent)
    self._goes(parent)
    self.assertTrue(chart.uglySide.isGone())
    self.assertIsNot(view.chart(), chart)
    view.chart().setTitle('new')
    view.resize(90, 80)
    for isOut in (False, True):
      chart, item = Charts.QChart(), QGraphicsWidget()
      view.setChart(chart)
      view.scene().addItem(item)
      chart.setParentItem(item)
      if isOut:
        view.scene().removeItem(item)
      self._goes(item)
      self.assertTrue(chart.uglySide.isGone())
      self.assertIsNot(view.chart(), chart)
      view.resize(80 + isOut, 80)
    window = QWidget()
    second = Charts.QChartView(Charts.QChart(), window)
    second.chart().setParent(window)
    self._goes(window)
    self._goes(view)

  def test_a_part_of_a_graph(self) -> None:
    """A formatter is of its axis, and a proxy of its series; another one in
    its place removes it."""
    import importlib
    for name in ('QtGraphs', 'QtDataVisualization'):
      if name not in Rituals.getInstalledParts():
        continue
      graphs = importlib.import_module('cutienator.%s' % name)
      for owner, part, put in (
          (graphs.QValue3DAxis, graphs.QValue3DAxisFormatter,
           'setFormatter'),
          (graphs.QBar3DSeries, graphs.QBarDataProxy, 'setDataProxy'),
          (graphs.QSurface3DSeries, graphs.QSurfaceDataProxy,
           'setDataProxy')):
        with self.subTest(name=name, owner=owner.__name__):
          one, held, other = owner(), part(), QObject()
          held.setParent(other)
          getattr(one, put)(held)
          self.assertIs(held.parent(), one)
          with self.assertRaises(RuntimeError):
            held.setParent(other)
          self._goes(other)
          getattr(one, put)(part())
          self._turns()
          self.assertTrue(held.uglySide.isGone())
          self._goes(one)

  def test_what_a_graph_has(self) -> None:
    """Its series, axes, themes and items are its own until it releases
    them; where there is OpenGL to draw by."""
    if 'QtDataVisualization' not in Rituals.getInstalledParts():
      self.skipTest('QtDataVisualization is not here')
    from cutienator import QtDataVisualization as Graphs
    try:
      graph = Graphs.Q3DScatter()
      graph.scene()
    except RuntimeError as error:
      self.skipTest(str(error)[:60])
    for make, give, release in (
        (Graphs.QValue3DAxis, 'addAxis', 'releaseAxis'),
        (Graphs.QScatter3DSeries, 'addSeries', 'removeSeries'),
        (Graphs.Q3DTheme, 'addTheme', 'releaseTheme'),
        (Graphs.Q3DInputHandler, 'addInputHandler', 'releaseInputHandler'),
        (Graphs.QCustom3DItem, 'addCustomItem', 'releaseCustomItem')):
      with self.subTest(give=give):
        part, other = make(), QObject()
        part.setParent(other)
        getattr(graph, give)(part)
        with self.assertRaises(RuntimeError) as caught:
          part.setParent(other)
        self.assertIn("'%s'" % release, str(caught.exception))
        self._goes(other)
        self.assertFalse(part.uglySide.isGone())
        getattr(graph, release)(part)
        self.assertIsNone(part.parent())
        part.setParent(QObject(self.app))
    graph.axes()
    graph.seriesList()
    self._goes(graph)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE REST # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_data_with_a_parent(self) -> None:
    """A QDrag and the clipboard remove what they are given: they take none
    that its parent removes as well."""
    source, parent = QWidget(), QObject()
    for taker in (QDrag(source), self.app.clipboard()):
      with self.subTest(taker=type(taker).__name__):
        data = QMimeData()
        data.setText('a')
        data.setParent(parent)
        with self.assertRaises(ValueError):
          taker.setMimeData(data)
        data.setParent(None)
        taker.setMimeData(data)
        self.assertEqual(taker.mimeData().text(), 'a')
        with self.assertRaises(RuntimeError):
          data.setParent(parent)
    self._goes(parent)
    self.app.clipboard().clear()

  def test_a_factory_that_gives_nothing(self) -> None:
    """QML gets a QNetworkAccessManager all the same, also where the function
    of the program raises, which comes out here."""
    if 'QtQml' not in Rituals.getInstalledParts():
      self.skipTest('QtQml is not here')
    from cutienator.QtNetwork import QNetworkAccessManager
    from cutienator.QtQml import QQmlEngine
    from cutienator.QtQml import QQmlNetworkAccessManagerFactory

    class Factory(QQmlNetworkAccessManagerFactory):
      """Gives none."""

      isRaising = False

      def create(self, parent: QObject) -> None:
        """Asked by Qt."""
        if self.isRaising:
          raise ValueError('mine')

    engine, factory = QQmlEngine(), Factory()
    engine.setNetworkAccessManagerFactory(factory)
    self.assertIsInstance(
        engine.networkAccessManager(), QNetworkAccessManager)
    engine, factory = QQmlEngine(), Factory()
    factory.isRaising = True
    engine.setNetworkAccessManagerFactory(factory)
    with self.assertRaises(ValueError):
      engine.networkAccessManager()
    self.assertIsInstance(
        engine.networkAccessManager(), QNetworkAccessManager)

  def test_the_parts_of_a_form(self) -> None:
    """'saveDom' writes some parts of a form anew, and Qt deletes those that
    were there: their cute objects are empty then, and the others stay."""
    if 'QtDesigner' not in Rituals.getInstalledParts():
      self.skipTest('QtDesigner is not here')
    from cutienator import QtDesigner as Designer

    class Builder(Designer.QFormBuilder):
      """Writes connections of its own."""

      def saveConnections(self) -> Any:
        """Asked by Qt."""
        return Designer.DomConnections()

    form = Designer.DomUI()
    held, slots = Designer.DomConnections(), Designer.DomSlots()
    form.setElementConnections(held)
    form.setElementSlots(slots)
    Builder().saveDom(form, QWidget())
    with self.assertRaises(RuntimeError):
      held.elementConnection()
    self.assertEqual(len(slots.elementSignal()), 0)
    self.assertEqual(len(form.elementConnections().elementConnection()), 0)

  def test_a_node_past_its_own_function(self) -> None:
    """A node of Qt 3D has a 'setParent' of its own."""
    if 'Qt3DCore' not in Rituals.getInstalledParts():
      self.skipTest('Qt3DCore is not here')
    from cutienator.Qt3DCore import QNode
    node, other = QNode(), QNode()
    for parent in (QObject(), other, None):
      with self.assertRaises(RuntimeError):
        QObject.setParent(node, parent)
    node.setParent(other)
    self.assertIs(node.parentNode(), other)

  def test_the_theme_of_a_graph(self) -> None:
    """The active one is one of the graph, whoever had it before."""
    if 'QtGraphsWidgets' not in Rituals.getInstalledParts():
      self.skipTest('QtGraphsWidgets is not here')
    from cutienator.QtGraphs import QGraphsTheme
    from cutienator.QtGraphsWidgets import Q3DScatterWidgetItem
    from cutienator.QtQuickWidgets import QQuickWidget
    graph, theme, other = Q3DScatterWidgetItem(), QGraphsTheme(), QObject()
    room = QQuickWidget()
    graph.setWidget(room)
    theme.setParent(other)
    graph.setActiveTheme(theme)
    self._goes(other)
    self.assertFalse(theme.uglySide.isGone())
    self.assertIs(graph.activeTheme(), theme)
    self.assertIn(theme, list(graph.themes()))

  def test_an_output_and_its_window(self) -> None:
    """Of a compositor nobody has started."""
    if 'QtWaylandCompositor' not in Rituals.getInstalledParts():
      self.skipTest('QtWaylandCompositor is not here')
    from cutienator.QtGui import QWindow
    from cutienator.QtWaylandCompositor import QWaylandCompositor
    from cutienator.QtWaylandCompositor import QWaylandOutput
    compositor, other = QWaylandCompositor(), QWaylandCompositor()
    output, window = QWaylandOutput(), QWindow()
    output.setWindow(window)
    self.assertIs(output.window(), window)
    self._goes(window)
    self.assertIsNone(output.window())
    compositor.setDefaultOutput(output)
    output.setCompositor(compositor)
    with self.assertRaises(RuntimeError):
      output.setCompositor(other)
    self._goes(output)
    self.assertEqual(len(compositor.outputs()), 0)
    self._goes(compositor)

  def test_vulkan_that_is_not_there(self) -> None:
    """A window whose QVulkanInstance was not created says so, and is shown
    empty."""
    if not hasattr(__import__('cutienator.QtGui').QtGui, 'QVulkanWindow'):
      self.skipTest('this Qt has no Vulkan')
    from cutienator.QtGui import QVulkanInstance, QVulkanWindow
    try:
      window, instance = QVulkanWindow(), QVulkanInstance()
    except NotImplementedError as missing:
      self.skipTest(str(missing)[:90])
    self.assertEqual(window.availablePhysicalDevices(), [])
    window.setVulkanInstance(instance)
    for ask in ('availablePhysicalDevices', 'supportedDeviceExtensions',
                'supportedSampleCounts'):
      with self.assertRaises(RuntimeError) as caught:
        getattr(window, ask)()
      self.assertIn("'create()'", str(caught.exception))
    window.show()
    self._turns(0.1)
    self.assertIs(window.vulkanInstance(), instance)
    window.hide()
    self.assertFalse(Rituals.hasKeptException())


if __name__ == '__main__':
  unittest.main()
