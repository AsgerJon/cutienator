"""
TestSharedModel shares a model between two nodes of this program, over a
socket of the machine. By hand: Charon leaves what works on the network to
it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import time
from typing import Any, Callable

from worktoy.work_test import BaseTest

from cutienator.QtCore import QCoreApplication, QEventLoop, Qt, QUrl
from cutienator.QtCore import QStringList, QStringListModel, QVariant
from cutienator.QtRemoteObjects import QRemoteObjectHost
from cutienator.QtRemoteObjects import QRemoteObjectNode
from cutienator.QtRemoteObjects import InitialAction


class TestSharedModel(BaseTest):
  """QRemoteObjectHost and QRemoteObjectNode."""

  @classmethod
  def setUpClass(cls) -> None:
    """Sockets need an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def until(self, isDone: Callable[[], Any]) -> None:
    """Lets Qt work until something is so."""
    end = time.monotonic() + 30
    while not isDone():
      self.assertLess(time.monotonic(), end, 'it took too long')
      QCoreApplication.processEvents(
          QEventLoop.ProcessEventsFlag.AllEvents, 10)

  def test_model(self) -> None:
    """What one node changes the other one sees, and the other way."""
    url = QUrl('local:charon_%d_%d' % (
        os.getpid(), time.monotonic_ns() % 10**6))
    host, node = QRemoteObjectHost(url), QRemoteObjectNode()
    self.assertEqual(host.hostUrl(), url)
    self.assertEqual(host.lastError(), QRemoteObjectNode.ErrorCode.NoError)
    model = QStringListModel(QStringList(['a', 'b', 'c']))
    role = Qt.ItemDataRole.DisplayRole
    self.assertTrue(host.enableRemoting(
        model, 'words', [role.value, Qt.ItemDataRole.EditRole.value]))
    self.assertTrue(node.connectToNode(url))
    there = node.acquireModel(
        'words', InitialAction.PrefetchData, [role.value])
    self.until(lambda: there.isInitialized() and there.rowCount() == 3)
    self.until(lambda: there.hasData(there.index(2, 0), role))
    self.assertEqual(
        [there.data(there.index(row, 0), role).toString()
         for row in range(3)], ['a', 'b', 'c'])
    self.assertTrue(model.setData(model.index(1, 0), QVariant('changed')))
    self.until(lambda: there.data(
        there.index(1, 0), role).toString() == 'changed')
    self.assertTrue(model.removeRows(0, 1))
    self.until(lambda: there.rowCount() == 2)
    self.assertTrue(host.disableRemoting(model))

  def test_what_is_set(self) -> None:
    """How often it asks whether the other one is there."""
    one, told = QRemoteObjectNode(), []
    one.heartbeatIntervalChanged.connect(told.append)
    one.setHeartbeatInterval(500)
    self.assertEqual(one.heartbeatInterval(), 500)
    self.assertEqual(told, [500])
    self.assertFalse(one.connectToNode(QUrl('hay:stack')))
    self.assertNotEqual(
        one.lastError(), QRemoteObjectNode.ErrorCode.NoError)
