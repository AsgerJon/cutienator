"""
TestQLayer asks each function of QLayer what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QLayer
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQLayer(CharonTest):
  """The functions of QLayer."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QLayer()
    self.other = QLayer()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QLayer::tr(const char *s, const char *c, int n)
    self.assertAnswer(QLayer.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QLayer.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QLayer.tr('Hello World'), 'Hello World')
    self.assertAnswer(QLayer.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QLayer::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_recursive(self) -> None:
    """What 'recursive' answers."""
    one, other = self.one, self.other
    #  bool Qt3DRender::QLayer::recursive() const
    self.assertAnswer(one.recursive(), False)
    self.assertAnswer(other.recursive(), False)

  def test_set_recursive(self) -> None:
    """What 'setRecursive' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QLayer::setRecursive(bool recursive)
    one.setRecursive(True)
    self.assertAnswer(one.recursive(), True)
    other.setRecursive(False)

  def test_made(self) -> None:
    """What a new QLayer answers."""
    #  Qt3DRender::QLayer::QLayer(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QLayer(parent)
    parent2 = QNode()
    made = QLayer(parent2)
    made = QLayer()

  def test_recursive_changed(self) -> None:
    """What 'recursiveChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QLayer::recursiveChanged()
    self.assertEmits(one.recursiveChanged, (), ())
    self.assertEmits(other.recursiveChanged, (), ())
