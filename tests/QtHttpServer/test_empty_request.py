"""
TestEmptyRequest asks a request that holds nothing. By hand, on what Charon
found on 2026-12-25 (the ledger's P318).
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy

from worktoy.work_test import BaseTest

from cutienator.QtCore import QByteArray, QDebug, QString, QStringList
from cutienator.QtCore import QStringListModel, QVariant
from cutienator.QtHttpServer import QHttpServerRequest


class TestEmptyRequest(BaseTest):
  """Qt follows the address inside of a request without a look: each of
  these ended the program."""

  __questions__ = (
      'url', 'query', 'method', 'headers', 'body', 'remoteAddress',
      'remotePort', 'localAddress', 'localPort', 'sslConfiguration')

  def test_questions(self) -> None:
    """One a program makes, and copies of it."""
    made = QHttpServerRequest()
    for one in (made, QHttpServerRequest(made), copy.copy(made)):
      for name in self.__questions__:
        with self.subTest(name=name):
          with self.assertRaises(ValueError):
            getattr(one, name)()
      with self.assertRaises(ValueError):
        one.value(QByteArray(b'Host'))

  def test_swapped(self) -> None:
    """Two empty ones stay empty."""
    one, other = QHttpServerRequest(), QHttpServerRequest()
    one.swap(other)
    for each in (one, other):
      with self.assertRaises(ValueError):
        each.url()

  def test_written(self) -> None:
    """Qt asks for its address as it writes one down; what shows an object
    in Python never fails."""
    text, made = QString(), QHttpServerRequest()
    for value in (made, [made], QVariant.fromValue(made)):
      with self.subTest(kind=type(value).__name__):
        with self.assertRaises(ValueError):
          _ = QDebug(text) << value
        with self.assertRaises(ValueError):
          QDebug.toString(value)
    self.assertIn('QHttpServerRequest object at', '%s and %r' % (made, made))

  def test_index_of_no_model(self) -> None:
    """The same way asks whether the model of a place is still there."""
    model = QStringListModel(QStringList(['a', 'b']))
    index = model.index(1, 0)
    text = QString()
    _ = QDebug(text) << index
    self.assertIn('QModelIndex(1,0', str(text))
