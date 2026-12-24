"""
TestWhatAProgramConnected tests 'disconnect' of an object with nothing named,
which leaves alone what Qt connected for its own.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys

from worktoy.work_test import BaseTest

from cutienator.QtCore import QBuffer, QCoreApplication, QEvent, QObject
from cutienator.QtCore import QTextStream, QTimer
from cutienator.QtGui import QStandardItem, QStandardItemModel
from cutienator.QtWidgets import QApplication, QListView, QPushButton
from cutienator.QtWidgets import QTableView, QTreeView


class TestWhatAProgramConnected(BaseTest):
  """The ledger's P273."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def _remove(self, one: QObject) -> None:
    """Has Qt remove an object."""
    one.deleteLater()
    QCoreApplication.sendPostedEvents(one, QEvent.Type.DeferredDelete.value)
    self.assertTrue(one.uglySide.isGone())

  def test_every_signal_of_an_object(self) -> None:
    """All functions connected to any of its signals, and no other's."""
    heard = []
    one, other = QPushButton('a'), QPushButton('b')
    self.assertFalse(one.disconnect())
    one.clicked.connect(lambda *_: heard.append('clicked'))
    one.pressed.connect(lambda: heard.append('pressed'))
    one.objectNameChanged.connect(heard.append)
    other.clicked.connect(lambda *_: heard.append('other'))
    one.click()
    one.setObjectName('x')
    self.assertEqual(heard, ['pressed', 'clicked', 'x'])
    self.assertTrue(one.disconnect())
    self.assertFalse(one.disconnect())
    one.click()
    one.setObjectName('y')
    other.click()
    self.assertEqual(heard, ['pressed', 'clicked', 'x', 'other'])
    one.clicked.connect(lambda *_: heard.append('again'))
    one.click()
    self.assertEqual(heard[-1], 'again')

  def test_by_their_names(self) -> None:
    """What 'QObject.connect' made of the names of a signal and a slot."""
    for end in (lambda one: one.disconnect(),
                lambda one: one.disconnect(None, None, None),
                lambda one: QObject.disconnect(one, None, None, None)):
      one, first, second = QPushButton('a'), QTimer(), QTimer()
      QObject.connect(one, '2clicked()', first, '1start()')
      second.connect(one, '2clicked()', '1start()')
      one.click()
      self.assertTrue(first.isActive() and second.isActive())
      first.stop()
      second.stop()
      self.assertTrue(end(one))
      self.assertFalse(end(one))
      one.click()
      self.assertFalse(first.isActive() or second.isActive())

  def test_a_model_in_its_views(self) -> None:
    """The views go on hearing of its rows, and of its end."""
    for kind in (QListView, QTableView, QTreeView):
      model, view, heard = QStandardItemModel(5, 1), kind(), []
      for row in range(5):
        model.setItem(row, 0, QStandardItem('a%d' % row))
      view.setModel(model)
      view.show()
      view.setCurrentIndex(model.index(4, 0))
      model.rowsRemoved.connect(lambda *_: heard.append(1))
      self.assertTrue(model.disconnect())
      model.removeRows(1, 4)
      self.assertEqual(heard, [])
      self.assertEqual(view.currentIndex().row(), 0)
      self.assertFalse(view.grab().isNull())
      self._remove(model)
      self.assertFalse(view.grab().isNull())
      self._remove(view)

  def test_what_cutienator_connected(self) -> None:
    """A device that a stream writes to lets go of it all the same."""
    device = QBuffer()
    device.open(QBuffer.OpenModeFlag.ReadWrite)
    stream = QTextStream(device)
    stream << 'abc'
    device.disconnect()
    stream.flush()
    self.assertEqual(bytes(device.data()), b'abc')
    self._remove(device)
    with self.assertRaises(RuntimeError):
      stream << 'def'

  def test_many_connections(self) -> None:
    """Those that have ended are let go of."""
    one = QTimer()
    for _ in range(2500):
      other = QTimer()
      QObject.connect(one, '2timeout()', other, '1start()')
      self._remove(other)
    held = sum(len(links) for links in QObject.__named_links__.values())
    self.assertLess(held, 1100)
    self.assertFalse(one.disconnect())


if __name__ == '__main__':  # pragma: no cover
  import unittest

  unittest.main()
