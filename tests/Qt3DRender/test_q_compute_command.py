"""
TestQComputeCommand asks each function of QComputeCommand what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QComputeCommand
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQComputeCommand(CharonTest):
  """The functions of QComputeCommand."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QComputeCommand()
    self.other = QComputeCommand()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QComputeCommand::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QComputeCommand.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QComputeCommand.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QComputeCommand.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QComputeCommand.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QComputeCommand::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_work_group_x(self) -> None:
    """What 'workGroupX' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QComputeCommand::workGroupX() const
    self.assertAnswer(one.workGroupX(), 1)
    self.assertAnswer(other.workGroupX(), 1)

  def test_work_group_y(self) -> None:
    """What 'workGroupY' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QComputeCommand::workGroupY() const
    self.assertAnswer(one.workGroupY(), 1)
    self.assertAnswer(other.workGroupY(), 1)

  def test_work_group_z(self) -> None:
    """What 'workGroupZ' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QComputeCommand::workGroupZ() const
    self.assertAnswer(one.workGroupZ(), 1)
    self.assertAnswer(other.workGroupZ(), 1)

  def test_run_type(self) -> None:
    """What 'runType' answers."""
    one, other = self.one, self.other
    #  RunType Qt3DRender::QComputeCommand::runType() const
    self.assertAnswer(one.runType(), QComputeCommand.RunType.Continuous)
    self.assertAnswer(other.runType(), QComputeCommand.RunType.Continuous)

  def test_set_work_group_x(self) -> None:
    """What 'setWorkGroupX' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QComputeCommand::setWorkGroupX(int workGroupX)
    one.setWorkGroupX(2)
    self.assertAnswer(one.workGroupX(), 2)
    other.setWorkGroupX(3)
    self.assertAnswer(other.workGroupX(), 3)

  def test_set_work_group_y(self) -> None:
    """What 'setWorkGroupY' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QComputeCommand::setWorkGroupY(int workGroupY)
    one.setWorkGroupY(2)
    self.assertAnswer(one.workGroupY(), 2)
    other.setWorkGroupY(3)
    self.assertAnswer(other.workGroupY(), 3)

  def test_set_work_group_z(self) -> None:
    """What 'setWorkGroupZ' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QComputeCommand::setWorkGroupZ(int workGroupZ)
    one.setWorkGroupZ(2)
    self.assertAnswer(one.workGroupZ(), 2)
    other.setWorkGroupZ(3)
    self.assertAnswer(other.workGroupZ(), 3)

  def test_set_run_type(self) -> None:
    """What 'setRunType' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QComputeCommand::setRunType(RunType runType)
    one.setRunType(QComputeCommand.RunType.Manual)
    self.assertAnswer(one.runType(), QComputeCommand.RunType.Manual)
    other.setRunType(QComputeCommand.RunType.Manual)
    self.assertAnswer(other.runType(), QComputeCommand.RunType.Manual)

  def test_made(self) -> None:
    """What a new QComputeCommand answers."""
    #  Qt3DRender::QComputeCommand::QComputeCommand(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QComputeCommand(parent)
    parent2 = QNode()
    made = QComputeCommand(parent2)
    made = QComputeCommand()

  def test_trigger(self) -> None:
    """What 'trigger' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QComputeCommand::trigger(int frameCount)
    one.trigger(2)
    other.trigger(3)
    one.trigger()
    #  void Qt3DRender::QComputeCommand::trigger(int workGroupX, int
    #      workGroupY, int workGroupZ, int frameCount)
    one.trigger(2, 3, 5, 7)
    self.assertAnswer(one.workGroupX(), 2)
    self.assertAnswer(one.workGroupY(), 3)
    self.assertAnswer(one.workGroupZ(), 5)
    other.trigger(3, 5, 7, 2)
    self.assertAnswer(other.workGroupX(), 3)
    self.assertAnswer(other.workGroupY(), 5)
    self.assertAnswer(other.workGroupZ(), 7)
    one.trigger(2, 3, 5)

  def test_work_group_xchanged(self) -> None:
    """What 'workGroupXChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QComputeCommand::workGroupXChanged()
    self.assertEmits(one.workGroupXChanged, (), ())
    self.assertEmits(other.workGroupXChanged, (), ())

  def test_work_group_ychanged(self) -> None:
    """What 'workGroupYChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QComputeCommand::workGroupYChanged()
    self.assertEmits(one.workGroupYChanged, (), ())
    self.assertEmits(other.workGroupYChanged, (), ())

  def test_work_group_zchanged(self) -> None:
    """What 'workGroupZChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QComputeCommand::workGroupZChanged()
    self.assertEmits(one.workGroupZChanged, (), ())
    self.assertEmits(other.workGroupZChanged, (), ())

  def test_run_type_changed(self) -> None:
    """What 'runTypeChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QComputeCommand::runTypeChanged()
    self.assertEmits(one.runTypeChanged, (), ())
    self.assertEmits(other.runTypeChanged, (), ())
