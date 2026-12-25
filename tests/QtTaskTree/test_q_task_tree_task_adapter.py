"""
TestQTaskTreeTaskAdapter asks each function of QTaskTreeTaskAdapter what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtTaskTree import QTaskInterface, QTaskTree
from cutienator.QtTaskTree import QTaskTreeTaskAdapter

from tests.charon_test import CharonTest


class TestQTaskTreeTaskAdapter(CharonTest):
  """The functions of QTaskTreeTaskAdapter."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTaskTreeTaskAdapter()
    self.other = QTaskTreeTaskAdapter()

  def test_call(self) -> None:
    """What 'operator()' answers."""
    one, other = self.one, self.other
    #  void QtTaskTree::QTaskTreeTaskAdapter::operator()(QTaskTree *task,
    #      QTaskInterface *iface) const
    task = QTaskTree()
    iface = QTaskInterface()
    one(task, iface)
    task2 = QTaskTree()
    iface2 = QTaskInterface()
    other(task2, iface2)

  def test_made(self) -> None:
    """What a new QTaskTreeTaskAdapter answers."""
    one, other = self.one, self.other
    #  QtTaskTree::QTaskTreeTaskAdapter::QTaskTreeTaskAdapter()
    made = QTaskTreeTaskAdapter()
    #  QtTaskTree::QTaskTreeTaskAdapter::QTaskTreeTaskAdapter(const
    #      QtTaskTree::QTaskTreeTaskAdapter &other)
    made = QTaskTreeTaskAdapter(other)
    made = QTaskTreeTaskAdapter(one)
