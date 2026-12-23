"""
Ledger P235: 'if index.data():' asks what the cell holds, and not whether
there is a QVariant.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import datetime
import gc
import os
import time
from unittest import TestCase

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import QByteArray, QCoreApplication  # NOQA
from cutienator.QtCore import QDate, QEvent, QMetaType, QObject  # NOQA
from cutienator.QtCore import QPoint, QSettings, QStringList, Qt  # NOQA
from cutienator.QtCore import QVariant  # NOQA
from cutienator.QtGui import QAction, QColor, QStandardItemModel  # NOQA
from cutienator.QtWidgets import QApplication, QLabel  # NOQA
from cutienator.QtWidgets import QTreeWidgetItem  # NOQA


class Falsy:
  """An object of a program that says it is not true."""

  def __bool__(self) -> bool:
    return False


class TestTruthOfVariants(TestCase):
  """What 'if' says of a QVariant."""

  @classmethod
  def setUpClass(cls) -> None:
    """Makes the application."""
    cls.app = QApplication.instance() or QApplication([])

  def test_as_the_value_itself(self) -> None:
    """Values Python has as its own, on both sides of true."""
    for value in (None, 0, 1, -1, 0.0, 0.5, '', 'a', '0', False, True, b'',
                  b'a', [], [0], {}, {'a': 0}, 2 ** 40):
      with self.subTest(value=value):
        self.assertIs(bool(QVariant.fromValue(value)), bool(value))

  def test_values_of_qt_and_of_python(self) -> None:
    """As their class says, and else true."""
    self.assertTrue(QVariant(QPoint(0, 0)))
    self.assertTrue(QVariant(QDate(2026, 1, 1)))
    self.assertTrue(QVariant.fromValue(QColor()))
    self.assertTrue(QVariant.fromValue(Qt.Key.Key_A))
    self.assertFalse(QVariant(QByteArray()))
    self.assertTrue(QVariant.fromValue(datetime.date(2026, 1, 1)))
    self.assertFalse(QVariant.fromValue(Falsy()))
    held = QObject()
    self.assertTrue(QVariant.fromValue(held))

  def test_a_long_list(self) -> None:
    """Its length is asked for, and nothing made of what is in it."""
    texts = ['a'] * 5
    for value in ([*range(20000)], {str(i): i for i in range(20000)}, texts,
                  QStringList(texts)):
      held = QVariant.fromValue(value)
      start = time.perf_counter()
      self.assertTrue(held)
      self.assertLess(time.perf_counter() - start, 0.05)
    self.assertFalse(QVariant(QStringList([])))

  def test_an_object_qt_has_removed(self) -> None:
    """Nobody holds the page any more, and Qt removed it: there is still an
    address, and 'value()' says that there is no object."""
    action, page = QAction('a'), QLabel('page')
    action.setData(QVariant.fromValue(page))
    self.assertTrue(action.data())
    self.assertIs(action.data().value(), page)
    page.deleteLater()
    del page
    gc.collect()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
    self.assertTrue(action.data())
    with self.assertRaises(RuntimeError) as caught:
      action.data().value()
    self.assertIn('Qt has removed', str(caught.exception).replace('\n', ' '))
    empty = QVariant(QMetaType.fromName(b'QObject*'))
    self.assertFalse(empty)

  def test_an_object_again_at_the_place(self) -> None:
    """C++ makes objects where others were: each that is there is found."""
    for _ in range(200):
      thing = QObject()
      held = QVariant.fromValue(thing)
      self.assertIs(held.value(), thing)
      del thing, held
      QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)

  def test_cells(self) -> None:
    """The cells of a model, and the rows of a tree."""
    model, role = QStandardItemModel(1, 4), Qt.ItemDataRole.UserRole
    for column, value in enumerate(('text', '', 0)):
      model.setData(model.index(0, column), value)
    cells = [model.index(0, column).data() for column in range(4)]
    self.assertEqual([bool(cell) for cell in cells],
                     [True, False, False, False])
    self.assertEqual([cell.isValid() for cell in cells],
                     [True, True, True, False])
    self.assertEqual((cells[1] or 'nothing'), 'nothing')
    row = QTreeWidgetItem(['a'])
    self.assertFalse(row.data(0, role))
    row.setData(0, role, 5)
    self.assertTrue(row.data(0, role))
    self.assertFalse(QObject().property('unknown'))

  def test_settings(self) -> None:
    """A setting that is not there, as a program asks for it."""
    settings = QSettings('nobody', 'truth')
    self.assertFalse(settings.value('unknown'))

  def test_a_type_python_cannot_take(self) -> None:
    """There is something, whatever it is."""
    found = QVariant(QMetaType.fromName(b'char16_t'))
    with self.assertRaises(TypeError):
      found.value()
    self.assertTrue(found)
