"""
TestLedgerP157TakenOn tests the functions a class of Qt takes on from the
class it is built on by 'using', and which its own forms of the same name hid
until 2026-12-17 (the ledger's P157): 'QMessageBox().open()',
'app.palette()', 'model.parent()' and thirteen more.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import importlib
import sys
from types import FunctionType
from typing import TYPE_CHECKING
from unittest import SkipTest

from worktoy.dispatch import Dispatcher
from worktoy.mcls import BaseMeta
from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

from cutienator.occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List


class TestLedgerP157TakenOn(BaseTest):
  """Tests of the functions taken on by 'using'."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    if 'QtWidgets' not in Rituals.getInstalledParts():
      raise SkipTest('QtWidgets is not installed here')
    from cutienator.QtCore import QCoreApplication
    from cutienator.QtWidgets import QApplication
    cls.app = QCoreApplication.instance() or QApplication(sys.argv[:1])
    if not isinstance(cls.app, QApplication):
      raise SkipTest('another test made another application')

  def _opened(self, dialog: Any) -> None:
    """Opens a dialog with nothing in the parentheses, and has it say how it
    ended. The form with a receiver is there as before."""
    from cutienator.QtCore import Qt
    ended = []  # type: List[int]
    dialog.finished.connect(ended.append)
    self.assertIsNone(dialog.open())
    self.assertTrue(dialog.isVisible())
    self.assertIsNot(dialog.windowModality(), Qt.WindowModality.NonModal)
    dialog.reject()
    self.assertEqual(ended, [0])
    self.assertFalse(dialog.isVisible())
    with self.assertRaises(DispatchException):
      dialog.open(3)
    dialog.open(None, None)
    self.assertTrue(dialog.isVisible())
    dialog.reject()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE SIXTEEN  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_dialogs(self) -> None:
    """Each dialog of QtWidgets opens as a QDialog does."""
    from cutienator import QtWidgets
    for name in ('QColorDialog', 'QFileDialog', 'QFontDialog',
                 'QInputDialog', 'QMessageBox'):
      with self.subTest(name):
        dialog = getattr(QtWidgets, name)()
        if name in ('QColorDialog', 'QFileDialog', 'QFontDialog'):
          #  Never the dialog of the system.
          dialog.setOption(getattr(QtWidgets, name).DontUseNativeDialog)
        self._opened(dialog)

  def test_progress_dialog(self) -> None:
    """A QProgressDialog opens the same way; it ends by 'cancel'."""
    from cutienator.QtWidgets import QProgressDialog
    dialog = QProgressDialog()
    dialog.open()
    self.assertTrue(dialog.isVisible())
    dialog.cancel()
    self.assertTrue(dialog.wasCanceled())
    self.assertFalse(dialog.isVisible())

  def test_print_dialogs(self) -> None:
    """The three dialogs of QtPrintSupport take the form as well. They are
    not opened: each looks for the printers of the user."""
    if 'QtPrintSupport' not in Rituals.getInstalledParts():
      raise SkipTest('QtPrintSupport is not installed here')
    from cutienator import QtPrintSupport
    for name in ('QPageSetupDialog', 'QPrintDialog', 'QPrintPreviewDialog'):
      held = vars(getattr(QtPrintSupport, name))['open']
      counts = {len(one) for one in held._getDeclaredSigs()}
      self.assertEqual(counts, {0, 2}, name)

  def test_open_of_a_program(self) -> None:
    """A class of a program writes 'open' anew as before."""
    from cutienator.QtWidgets import QMessageBox
    seen = []  # type: List[bool]

    class Own(QMessageBox):
      """Notes that it is opened."""

      def open(self) -> None:
        """Notes it, and opens."""
        seen.append(True)
        super().open()

    box = Own()
    box.open()
    self.assertEqual(seen, [True])
    self.assertTrue(box.isVisible())
    box.reject()

  def test_palette(self) -> None:
    """The colors of the application itself, of the class and of an
    object."""
    from cutienator.QtGui import QPalette
    from cutienator.QtWidgets import QApplication, QPushButton
    for palette in (QApplication.palette(), self.app.palette(),
                    QApplication.palette('QPushButton'),
                    QApplication.palette(QPushButton())):
      self.assertIsInstance(palette, QPalette)
    self.assertEqual(QApplication.palette(), QApplication.palette(None))

  def test_parent_of_a_model(self) -> None:
    """'parent()' is the object a model belongs to, 'parent(index)' the
    index above another one."""
    from cutienator.QtCore import QIdentityProxyModel, QModelIndex, QObject
    from cutienator.QtCore import QSortFilterProxyModel, QStringListModel
    from cutienator.QtGui import QFileSystemModel, QStandardItemModel
    owner = QObject()
    for cls in (QStandardItemModel, QStringListModel, QIdentityProxyModel,
                QSortFilterProxyModel, QFileSystemModel):
      with self.subTest(cls.__name__):
        self.assertIsNone(cls().parent())
        model = cls(owner)
        self.assertIs(model.parent(), owner)
        self.assertIs(QObject.parent(model), owner)
        if cls is not QStringListModel:
          self.assertIsInstance(model.parent(QModelIndex()), QModelIndex)
        with self.assertRaises(DispatchException):
          model.parent(3)

  def test_parent_in_a_model_of_a_program(self) -> None:
    """A model of a program writes 'parent(self, child)' as before, and is
    made only with it."""
    from cutienator.QtCore import QAbstractItemModel, QModelIndex, QObject
    from worktoy.waitaminute.meta import MissingImplementation

    class Half(QAbstractItemModel):
      """Writes all but 'parent'."""

      def index(self, row: int, column: int, parent: Any = None) -> Any:
        """No index."""
        return QModelIndex()

      def rowCount(self, parent: Any = None) -> int:
        """No row."""
        return 0

      def columnCount(self, parent: Any = None) -> int:
        """No column."""
        return 0

      def data(self, index: Any, role: int = 0) -> Any:
        """No data."""
        return None

    class Whole(Half):
      """Writes 'parent' too."""

      def parent(self, child: Any) -> Any:
        """No index above."""
        return QModelIndex()

    with self.assertRaises(MissingImplementation):
      Half()
    owner = QObject()
    model = Whole(owner)
    self.assertFalse(model.parent(QModelIndex()).isValid())
    self.assertIs(QObject.parent(model), owner)

  def test_gesture_event(self) -> None:
    """The whole event is accepted and ignored, and not one gesture."""
    from cutienator.QtWidgets import QGestureEvent
    event = QGestureEvent([])
    event.accept()
    self.assertTrue(event.isAccepted())
    event.ignore()
    self.assertFalse(event.isAccepted())

  def test_stacked_layout(self) -> None:
    """'widget()' is that of an item of a layout, 'widget(0)' the first of
    the widgets in it."""
    from cutienator.QtWidgets import QLabel, QStackedLayout, QWidget
    window = QWidget()
    layout, label = QStackedLayout(window), QLabel('a')
    layout.addWidget(label)
    self.assertIsNone(layout.widget())
    self.assertIs(layout.widget(0), label)

  def test_mutex(self) -> None:
    """'tryLock()' locks one nobody has, and does not wait for another."""
    from cutienator.QtCore import QMutex
    mutex = QMutex()
    self.assertTrue(mutex.tryLock())
    self.assertFalse(mutex.tryLock())
    self.assertFalse(mutex.tryLock(1))
    mutex.unlock()
    self.assertTrue(mutex.tryLock())
    mutex.unlock()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  EVERY CLASS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_no_plain_function_hidden(self) -> None:
    """No class whose forms are written in overloads hides a function of the
    class it is built on that takes another count of arguments: that one is
    called through the class as well."""
    hidden = []  # type: List[str]
    for partName in ('QtCore', 'QtGui', 'QtWidgets', 'QtNetwork', 'QtQml',
                     'QtQuick', 'QtPrintSupport'):
      part = importlib.import_module('cutienator.%s' % partName)
      for name in part.__class_files__:
        try:
          cls = getattr(part, name)
        except (AttributeError, NotImplementedError):
          continue
        if isinstance(cls, BaseMeta) and hasattr(cls, '__qt_class__'):
          hidden += self._findHidden(cls)
    gc.collect()
    self.assertEqual(hidden, [])

  @staticmethod
  def _findHidden(cls: type) -> List[str]:
    """The names of a class that hide a plain function of a base class."""
    out = []  # type: List[str]
    written = cls.__dict__['__namespace__'].getOverloads()
    for key, held in vars(cls).items():
      if key.startswith('_') or key not in written:
        continue
      if not isinstance(held, Dispatcher):
        continue
      for base in cls.__mro__[1:]:
        if key not in base.__dict__:
          continue
        plain = base.__dict__[key]
        static = isinstance(plain, staticmethod)
        plain = getattr(plain, '__func__', plain)
        if isinstance(plain, FunctionType):
          count = plain.__code__.co_argcount - (0 if static else 1)
          if count not in {len(one) for one in held._getDeclaredSigs()}:
            out.append('%s.%s' % (cls.__name__, key))
        break
    return out
