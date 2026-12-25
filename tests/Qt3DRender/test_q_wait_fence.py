"""
TestQWaitFence asks each function of QWaitFence what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QWaitFence
from cutienator.QtCore import QVariant
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQWaitFence(CharonTest):
  """The functions of QWaitFence."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWaitFence()
    self.other = QWaitFence()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QWaitFence::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QWaitFence.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QWaitFence.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QWaitFence.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWaitFence.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QWaitFence::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_handle_type(self) -> None:
    """What 'handleType' answers."""
    one, other = self.one, self.other
    #  HandleType Qt3DRender::QWaitFence::handleType() const
    self.assertAnswer(one.handleType(), QWaitFence.HandleType.NoHandle)
    self.assertAnswer(other.handleType(), QWaitFence.HandleType.NoHandle)

  def test_handle(self) -> None:
    """What 'handle' answers."""
    one, other = self.one, self.other
    #  QVariant Qt3DRender::QWaitFence::handle() const
    self.assertAnswer(one.handle(), QVariant())
    self.assertAnswer(other.handle(), QVariant())

  def test_wait_on_cpu(self) -> None:
    """What 'waitOnCPU' answers."""
    one, other = self.one, self.other
    #  bool Qt3DRender::QWaitFence::waitOnCPU() const
    self.assertAnswer(one.waitOnCPU(), False)
    self.assertAnswer(other.waitOnCPU(), False)

  def test_timeout(self) -> None:
    """What 'timeout' answers."""
    one, other = self.one, self.other
    #  quint64 Qt3DRender::QWaitFence::timeout() const
    self.assertAnswer(one.timeout(), 18446744073709551615)
    self.assertAnswer(other.timeout(), 18446744073709551615)

  def test_set_handle_type(self) -> None:
    """What 'setHandleType' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QWaitFence::setHandleType(HandleType type)
    one.setHandleType(QWaitFence.HandleType.OpenGLFenceId)
    self.assertAnswer(one.handleType(), QWaitFence.HandleType.OpenGLFenceId)
    other.setHandleType(QWaitFence.HandleType.OpenGLFenceId)
    self.assertAnswer(
        other.handleType(), QWaitFence.HandleType.OpenGLFenceId)

  def test_set_handle(self) -> None:
    """What 'setHandle' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QWaitFence::setHandle(QVariant handle)
    one.setHandle(QVariant(5))
    self.assertAnswer(one.handle(), QVariant(5))
    other.setHandle(QVariant('12'))
    self.assertAnswer(other.handle(), QVariant('12'))

  def test_set_wait_on_cpu(self) -> None:
    """What 'setWaitOnCPU' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QWaitFence::setWaitOnCPU(bool waitOnCPU)
    one.setWaitOnCPU(True)
    self.assertAnswer(one.waitOnCPU(), True)
    other.setWaitOnCPU(False)

  def test_set_timeout(self) -> None:
    """What 'setTimeout' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QWaitFence::setTimeout(quint64 timeout)
    one.setTimeout(2)
    self.assertAnswer(one.timeout(), 2)
    other.setTimeout(3)
    self.assertAnswer(other.timeout(), 3)

  def test_made(self) -> None:
    """What a new QWaitFence answers."""
    #  Qt3DRender::QWaitFence::QWaitFence(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QWaitFence(parent)
    parent2 = QNode()
    made = QWaitFence(parent2)
    made = QWaitFence()

  def test_wait_on_cpuchanged(self) -> None:
    """What 'waitOnCPUChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QWaitFence::waitOnCPUChanged(bool waitOnCPU)
    self.assertEmits(one.waitOnCPUChanged, (True,), (True,))
    self.assertEmits(other.waitOnCPUChanged, (False,), (False,))

  def test_timeout_changed(self) -> None:
    """What 'timeoutChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QWaitFence::timeoutChanged(quint64 timeoutChanged)
    self.assertEmits(one.timeoutChanged, (2,), (2,))
    self.assertEmits(other.timeoutChanged, (3,), (3,))

  def test_handle_type_changed(self) -> None:
    """What 'handleTypeChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QWaitFence::handleTypeChanged(HandleType handleType)
    self.assertEmits(
        one.handleTypeChanged,
        (QWaitFence.HandleType.OpenGLFenceId,),
        (QWaitFence.HandleType.OpenGLFenceId,))
    self.assertEmits(
        other.handleTypeChanged,
        (QWaitFence.HandleType.OpenGLFenceId,),
        (QWaitFence.HandleType.OpenGLFenceId,))

  def test_handle_changed(self) -> None:
    """What 'handleChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QWaitFence::handleChanged(QVariant handle)
    self.assertEmits(one.handleChanged, (QVariant(5),), (QVariant(5),))
    self.assertEmits(
        other.handleChanged, (QVariant('12'),), (QVariant('12'),))
