"""
TestLedgerP187Used tests what becomes of a window the program lets go of,
where something with no parent that one of its children uses names it,
built by hand on 2026-12-19 (the ledger's P187). A model a view used, a
source a proxy used, an event filter installed on the window: the cute
object of each was held by a table of cutienator until the user went, so
that one naming the window kept the window, and all in it, for as long as
the program ran. Now the cute object of each object using it holds it, as
the cute object of a parent holds those of its children since P117, so
that Python's collector sees the circle and takes the window once nothing
else holds it. What still has to work beside that is tested too: a model
of Python the program let go of answers its view, one used by two windows
stays while the second uses it, a model put in the place of another goes,
and a lambda on 'destroyed' runs. What each test expects was first seen
with Qt 6.12.0.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import sys
from typing import Any, Callable, List

from worktoy.work_test import BaseTest

from cutienator.QtCore import (
  QAbstractListModel, QCoreApplication, QEvent, QObject,
  QSortFilterProxyModel, QStringListModel)
from cutienator.QtGui import QStandardItemModel
from cutienator.QtWidgets import (
  QApplication, QComboBox, QListView, QPushButton, QTreeView, QWidget)
from cutienator.occult import Ugly


class Words(QAbstractListModel):
  """A model of Python of three rows."""

  def rowCount(self, parent: Any = None) -> int:
    """Three rows."""
    return 3

  def data(self, index: Any, role: Any = None) -> Any:
    """The row as a word, for the role of the text alone."""
    if role is not None and int(role) != 0:
      return None
    return 'word %d' % index.row()


class Filter(QObject):
  """An event filter counting what it lets through."""

  def eventFilter(self, watched: Any, event: Any) -> bool:
    """Counts the event, and lets it through."""
    Filter.seen = getattr(Filter, 'seen', 0) + 1
    return False


class TestLedgerP187Used(BaseTest):
  """Windows held by what their children use, and what that answers."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application."""
    cls.app = QCoreApplication.instance()
    if cls.app is None:
      cls.app = QApplication(sys.argv[:1])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _settle() -> None:
    """Has Python collect, and Qt remove what waits for it."""
    for _ in range(4):
      gc.collect()
      QCoreApplication.sendPostedEvents(
          None, QEvent.Type.DeferredDelete)
      QCoreApplication.processEvents()

  @staticmethod
  def _watch(thing: QObject, name: str, told: List[str]) -> None:
    """Notes the name in 'told' as Qt removes the thing."""
    thing.destroyed.connect(lambda *_: told.append(name))

  def _goes(self, use: Callable[[QWidget], Any]) -> bool:
    """Makes a window, has 'use' do something with it, lets go of it,
    and says whether Qt removed it."""
    removed = []  # type: List[str]
    window = QWidget()
    self._watch(window, 'window', removed)
    use(window)
    del window
    self._settle()
    return True if removed else False

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WINDOWS HELD BY WHAT THEIR CHILDREN USE  # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_model_naming_the_window(self) -> None:
    """A model with no parent, used by a view of the window, naming the
    window: the window goes."""

    def use(window: QWidget) -> None:
      """Gives a view of the window a model naming it."""
      model = QStandardItemModel()
      model.owner = window
      QTreeView(window).setModel(model)

    self.assertIs(self._goes(use), True)

  def test_a_model_of_python_naming_the_window(self) -> None:
    """The same with a model of Python."""

    def use(window: QWidget) -> None:
      """Gives a view of the window a model of Python naming it."""
      model = Words()
      model.owner = window
      QListView(window).setModel(model)

    self.assertIs(self._goes(use), True)

  def test_a_lambda_on_the_model(self) -> None:
    """A lambda on a signal of the model names the window."""

    def use(window: QWidget) -> None:
      """Connects a lambda naming the window to the model."""
      model = QStandardItemModel()
      model.rowsInserted.connect(lambda *_: window.update())
      QTreeView(window).setModel(model)

    self.assertIs(self._goes(use), True)

  def test_a_source_naming_the_window(self) -> None:
    """A proxy of the window, its source with no parent naming it."""

    def use(window: QWidget) -> None:
      """Gives a proxy of the window a source naming it."""
      source = QStandardItemModel()
      source.owner = window
      QSortFilterProxyModel(window).setSourceModel(source)

    self.assertIs(self._goes(use), True)

  def test_a_chain_of_models(self) -> None:
    """A view of the window, a proxy with no parent, and its source with
    no parent naming the window."""

    def use(window: QWidget) -> None:
      """Chains a source naming the window through a proxy."""
      proxy, source = QSortFilterProxyModel(), QStandardItemModel()
      source.owner = window
      proxy.setSourceModel(source)
      QTreeView(window).setModel(proxy)

    self.assertIs(self._goes(use), True)

  def test_a_filter_naming_the_window(self) -> None:
    """An event filter with no parent, naming the window, installed on
    it, and one installed on a button of it."""

    def use(window: QWidget) -> None:
      """Installs two filters naming the window."""
      first, second = Filter(), Filter()
      first.owner = second.owner = window
      window.installEventFilter(first)
      QPushButton('x', window).installEventFilter(second)

    self.assertIs(self._goes(use), True)

  def test_two_views_of_the_window(self) -> None:
    """Two views of the window share a model naming it."""

    def use(window: QWidget) -> None:
      """Gives both views the model."""
      model = QStandardItemModel()
      model.owner = window
      QTreeView(window).setModel(model)
      QListView(window).setModel(model)

    self.assertIs(self._goes(use), True)

  def test_a_view_qt_made(self) -> None:
    """The view Qt made for a combo box, given a model naming the
    window."""

    def use(window: QWidget) -> None:
      """Gives the combo box's own view the model."""
      model = QStringListModel(['a', 'b'])
      model.owner = window
      QComboBox(window).view().setModel(model)

    self.assertIs(self._goes(use), True)

  def test_held_by_the_view(self) -> None:
    """The cute object of the view holds that of the model, in the place
    of the table; once the view goes, nothing does."""
    window = QWidget()
    view = QTreeView(window)
    model = QStandardItemModel()
    view.setModel(model)
    ugly = model.uglySide
    address = ugly.getAddress()
    self.assertIs(ugly.isHeldBySides(), True)
    self.assertNotIn(address, Ugly.__kept_uglies__)
    self.assertIs(Ugly.__held_index__.get(address), ugly)
    view.deleteLater()
    del view
    self._settle()
    self.assertIs(ugly.isKept(), False)
    self.assertNotIn(address, Ugly.__held_index__)
    self.assertEqual(model.rowCount(), 0)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHAT STILL ANSWERS # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_model_of_python_let_go_of(self) -> None:
    """A model of Python the program let go of, used by a view of a
    window it holds: Qt still reaches its functions."""
    window = QWidget()
    view = QListView(window)
    view.setModel(Words())
    self._settle()
    model = view.model()
    self.assertIsInstance(model, Words)
    self.assertEqual(model.data(model.index(2, 0)), 'word 2')

  def test_a_view_with_no_parent(self) -> None:
    """A view with no parent the program holds, a model of Python it let
    go of: the model answers; then both go."""
    told = []  # type: List[str]
    view = QListView()
    model = Words()
    self._watch(model, 'model', told)
    view.setModel(model)
    del model
    self._settle()
    found = view.model()
    self.assertEqual(found.data(found.index(0, 0)), 'word 0')
    del found, view
    self._settle()
    self.assertEqual(told, ['model'])

  def test_two_windows_share_a_model(self) -> None:
    """Views of two windows share a model naming the first: the first
    stays while the second's view uses the model, and both go once the
    program lets go of the second."""
    told = []  # type: List[str]
    first, second = QWidget(), QWidget()
    self._watch(first, 'first', told)
    self._watch(second, 'second', told)
    model = QStandardItemModel()
    self._watch(model, 'model', told)
    model.owner = first
    QTreeView(first).setModel(model)
    QTreeView(second).setModel(model)
    del first, model
    self._settle()
    self.assertEqual(told, [])
    self.assertEqual(second.findChild(QTreeView).model().rowCount(), 0)
    del second
    self._settle()
    self.assertEqual(sorted(told), ['first', 'model', 'second'])

  def test_the_view_goes_first(self) -> None:
    """The view goes while the program holds the model: the model
    answers, then goes as the program lets go of it."""
    told = []  # type: List[str]
    window = QWidget()
    view = QTreeView(window)
    model = Words()
    self._watch(model, 'model', told)
    view.setModel(model)
    view.deleteLater()
    del view
    self._settle()
    self.assertEqual(model.data(model.index(1, 0)), 'word 1')
    del model
    self._settle()
    self.assertEqual(told, ['model'])

  def test_a_model_put_in_the_place_of_another(self) -> None:
    """The first model goes as the program lets go of it, the second
    answers the view."""
    told = []  # type: List[str]
    window = QWidget()
    view = QTreeView(window)
    first, second = QStringListModel(['a']), QStringListModel(['b', 'c'])
    self._watch(first, 'first', told)
    view.setModel(first)
    view.setModel(second)
    del first, second
    self._settle()
    self.assertEqual(told, ['first'])
    self.assertEqual(view.model().rowCount(), 2)

  def test_a_filter_let_go_of(self) -> None:
    """A filter the program let go of, on a window it holds, still sees
    events; one removed from it goes."""
    window = QWidget()
    window.installEventFilter(Filter())
    self._settle()
    Filter.seen = 0
    QCoreApplication.sendEvent(window, QEvent(QEvent.Type.User))
    self.assertEqual(Filter.seen, 1)
    told = []  # type: List[str]
    removed = Filter()
    self._watch(removed, 'filter', told)
    window.installEventFilter(removed)
    window.removeEventFilter(removed)
    del removed
    self._settle()
    self.assertEqual(told, ['filter'])

  def test_destroyed_is_told(self) -> None:
    """A lambda on 'destroyed' runs for a model nothing names, and for a
    model and a child naming the window, as the window goes."""
    told = []  # type: List[str]
    window = QWidget()
    self._watch(window, 'window', told)
    plain = QStandardItemModel()
    self._watch(plain, 'plain', told)
    QTreeView(window).setModel(plain)
    model = QStandardItemModel()
    model.owner = window
    self._watch(model, 'model', told)
    QListView(window).setModel(model)
    child = QPushButton('x', window)
    child.owner = window
    self._watch(child, 'child', told)
    del window, plain, model, child
    self._settle()
    self.assertEqual(sorted(told), ['child', 'model', 'plain', 'window'])
