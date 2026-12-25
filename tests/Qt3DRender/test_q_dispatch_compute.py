"""
TestQDispatchCompute asks each function of QDispatchCompute what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QDispatchCompute
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQDispatchCompute(CharonTest):
  """The functions of QDispatchCompute."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDispatchCompute()
    self.other = QDispatchCompute()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QDispatchCompute::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QDispatchCompute.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QDispatchCompute.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QDispatchCompute.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QDispatchCompute.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QDispatchCompute::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_work_group_x(self) -> None:
    """What 'workGroupX' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QDispatchCompute::workGroupX() const
    self.assertAnswer(one.workGroupX(), 1)
    self.assertAnswer(other.workGroupX(), 1)

  def test_work_group_y(self) -> None:
    """What 'workGroupY' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QDispatchCompute::workGroupY() const
    self.assertAnswer(one.workGroupY(), 1)
    self.assertAnswer(other.workGroupY(), 1)

  def test_work_group_z(self) -> None:
    """What 'workGroupZ' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QDispatchCompute::workGroupZ() const
    self.assertAnswer(one.workGroupZ(), 1)
    self.assertAnswer(other.workGroupZ(), 1)

  def test_set_work_group_x(self) -> None:
    """What 'setWorkGroupX' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QDispatchCompute::setWorkGroupX(int workGroupX)
    one.setWorkGroupX(2)
    self.assertAnswer(one.workGroupX(), 2)
    other.setWorkGroupX(3)
    self.assertAnswer(other.workGroupX(), 3)

  def test_set_work_group_y(self) -> None:
    """What 'setWorkGroupY' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QDispatchCompute::setWorkGroupY(int workGroupY)
    one.setWorkGroupY(2)
    self.assertAnswer(one.workGroupY(), 2)
    other.setWorkGroupY(3)
    self.assertAnswer(other.workGroupY(), 3)

  def test_set_work_group_z(self) -> None:
    """What 'setWorkGroupZ' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QDispatchCompute::setWorkGroupZ(int workGroupZ)
    one.setWorkGroupZ(2)
    self.assertAnswer(one.workGroupZ(), 2)
    other.setWorkGroupZ(3)
    self.assertAnswer(other.workGroupZ(), 3)

  def test_made(self) -> None:
    """What a new QDispatchCompute answers."""
    #  Qt3DRender::QDispatchCompute::QDispatchCompute(Qt3DCore::QNode
    #      *parent)
    parent = QNode()
    made = QDispatchCompute(parent)
    parent2 = QNode()
    made = QDispatchCompute(parent2)
    made = QDispatchCompute()

  def test_work_group_xchanged(self) -> None:
    """What 'workGroupXChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QDispatchCompute::workGroupXChanged()
    self.assertEmits(one.workGroupXChanged, (), ())
    self.assertEmits(other.workGroupXChanged, (), ())

  def test_work_group_ychanged(self) -> None:
    """What 'workGroupYChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QDispatchCompute::workGroupYChanged()
    self.assertEmits(one.workGroupYChanged, (), ())
    self.assertEmits(other.workGroupYChanged, (), ())

  def test_work_group_zchanged(self) -> None:
    """What 'workGroupZChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QDispatchCompute::workGroupZChanged()
    self.assertEmits(one.workGroupZChanged, (), ())
    self.assertEmits(other.workGroupZChanged, (), ())
