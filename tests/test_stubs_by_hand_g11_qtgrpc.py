"""
TestStubsByHandG11QtGrpc tests the functions of QtGrpc written by hand on
2026-12-06 in the place of their stubs: the four ways to start a call on a
channel ('call', 'serverStream', 'clientStream', 'bidiStream'), the
constructor of QGrpcOperation, and 'serializer',
'setServerInitialMetadata' and 'setServerTrailingMetadata' of
QGrpcOperationContext. Where C++ moves a value in, Python hands Qt a copy
and keeps its own. They run against the real target files. Where a check
stands on a ritual the target files here do not have yet, or on a part of
Qt not installed here, it is skipped, saying so.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
import time
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List, Tuple


def _app() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


def _spin(until: Callable, seconds: float) -> None:
  """Runs the events of the application until 'until' gives True, or for
  'seconds' at most."""
  from cutienator.QtCore import QCoreApplication
  end = time.time() + seconds
  while not until() and time.time() < end:
    QCoreApplication.processEvents()
    time.sleep(0.01)


class TestStubsByHandG11QtGrpc(BaseTest):
  """The functions of QtGrpc written by hand on 2026-12-06."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants."""
    cls.app = _app()

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet, or on QtGrpc where it
    is not installed."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  def _channel(self) -> Any:
    """Gives a channel to a port nobody listens on, held by a shared
    pointer as one Qt gave by 'QGrpcClientBase.channel'. A channel Python
    made itself holds none: see 'test_operation_refused'."""
    from cutienator.QtCore import QUrl
    from cutienator.QtGrpc import QGrpcHttp2Channel
    from cutienator.occult import Rituals
    channel = QGrpcHttp2Channel(QUrl('http://127.0.0.1:1'))
    address = self._orSkip(lambda: channel.uglySide.getAddress())
    tag = 'QGrpcClientBase__ssp_QAbstractGrpcChannel'
    held = Rituals.callFrom('QtGrpc', 'ritual_share_%s' % tag, address)
    channel._holdShared('QtGrpc', tag, held)
    return channel

  def _operation(self, channel: Any) -> Any:
    """Gives a new QGrpcOperation on the channel, None too."""
    from cutienator.QtGrpc import QGrpcCallOptions, QGrpcOperation, QtGrpc
    return self._orSkip(lambda: QGrpcOperation(
        QtGrpc.RpcDescriptor(), QGrpcCallOptions(), channel))

  def _metadataClass(self) -> Any:
    """Gives the class 'QMultiHash[QByteArray, QByteArray]', or skips
    where no file completes it yet."""
    from cutienator.QtCore import QByteArray, QMultiHash
    from cutienator.QtGrpc import QGrpcOperationContext
    self.assertIsNotNone(QGrpcOperationContext)
    try:
      cls = QMultiHash[QByteArray, QByteArray]
      cls()
    except TypeError as missing:
      self.skipTest('needs QMultiHash[QByteArray, QByteArray] completed '
                    'by QtCore: %s' % str(missing)[:120])
    return cls

  @staticmethod
  def _peek(holder: Any, ritual: str) -> List[Tuple[str, str]]:
    """Reads a map Qt keeps inside 'holder', by the ritual of its getter,
    without owning it."""
    from cutienator.QtCore import QByteArray, QMultiHash
    found = QMultiHash[QByteArray, QByteArray]._cuteAt(
        holder.uglySide.call(ritual))
    return sorted((k.data(), v.data()) for k, v in found.items())

  def test_operation_of_a_channel(self) -> None:
    """An operation on a channel held by a shared pointer is valid, and
    its context has the serializer of the channel."""
    channel = self._channel()
    operation = self._operation(channel)
    self.assertFalse(operation.isFinished())
    context = operation.context()
    serializer = self._orSkip(lambda: context.serializer())
    self.assertIs(serializer, channel.serializer())
    self.assertIs(context.operation(), operation)

  def test_operation_without_channel(self) -> None:
    """None is an empty weak pointer: Qt finishes the operation as
    invalid, and its context has no serializer."""
    from cutienator.QtGrpc import QtGrpc
    operation = self._operation(None)
    statuses = []
    operation.finished.connect(statuses.append)
    self.assertIsNone(self._orSkip(
        lambda: operation.context().serializer()))
    _spin(lambda: bool(statuses), 2.0)
    self.assertEqual(len(statuses), 1)
    self.assertEqual(statuses[0].code(), QtGrpc.StatusCode.Aborted)
    self.assertEqual(statuses[0].message(), 'Channel is not available')

  def test_operation_refused(self) -> None:
    """What is no channel is refused before C++, and so is a channel
    Python cannot make a shared pointer of."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QUrl
    from cutienator.QtGrpc import QGrpcCallOptions, QGrpcHttp2Channel
    from cutienator.QtGrpc import QGrpcOperation, QtGrpc
    with self.assertRaises(DispatchException):
      QGrpcOperation(QtGrpc.RpcDescriptor(), QGrpcCallOptions(), 5)
    made = QGrpcHttp2Channel(QUrl('http://127.0.0.1:1'))
    self._orSkip(lambda: made.uglySide.getAddress())
    with self.assertRaises(TypeError):
      QGrpcOperation(QtGrpc.RpcDescriptor(), QGrpcCallOptions(), made)

  def test_call_keeps_the_message(self) -> None:
    """'call' hands Qt a copy of the message, which stays as it was, and
    starts the call: nobody listens, so it finishes unavailable."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtCore import QByteArray
    from cutienator.QtGrpc import QtGrpc
    channel = self._channel()
    operation = self._operation(channel)
    statuses = []
    operation.finished.connect(statuses.append)
    data = QByteArray(b'payload')
    self._orSkip(lambda: channel.call(operation.context(), data))
    self.assertEqual(data.data(), 'payload')
    self.assertEqual(data.size(), 7)
    with self.assertRaises(DispatchException):
      channel.call(None, data)
    _spin(lambda: bool(statuses), 5.0)
    self.assertEqual(len(statuses), 1)
    self.assertEqual(statuses[0].code(), QtGrpc.StatusCode.Unavailable)
    self.assertTrue(operation.isFinished())

  def test_streams_keep_the_message(self) -> None:
    """'serverStream', 'clientStream' and 'bidiStream' hand Qt a copy of
    the message, which stays as it was."""
    from cutienator.QtCore import QByteArray
    channel = self._channel()
    for name in ('serverStream', 'clientStream', 'bidiStream'):
      with self.subTest(name=name):
        operation = self._operation(channel)
        data = QByteArray(b'xyz')
        start = getattr(channel, name)
        self._orSkip(lambda: start(operation.context(), data))
        self.assertEqual(data.data(), 'xyz')
        self.assertEqual(data.size(), 3)
    _spin(lambda: False, 0.5)

  def test_metadata_setters_copy(self) -> None:
    """The metadata setters hand Qt a copy of the map, which stays as it
    was, and the context and the operation have what was set."""
    from cutienator.QtCore import QByteArray
    cls = self._metadataClass()
    channel = self._channel()
    operation = self._operation(channel)
    context = operation.context()
    B = QByteArray
    given = cls.__cast_as__([(B(b'k'), B(b'v')), (B(b'a'), B(b'b'))])
    self._orSkip(lambda: context.setServerInitialMetadata(given))
    self.assertEqual(len(given), 2)
    self.assertEqual(self._peek(
        context,
        'ritual_ZNKR21QGrpcOperationContext21serverInitialMetadataEv'),
        [('a', 'b'), ('k', 'v')])
    self.assertEqual(self._peek(
        operation, 'ritual_ZNKR14QGrpcOperation21serverInitialMetadataEv'),
        [('a', 'b'), ('k', 'v')])
    trailing = cls.__cast_as__([(B(b't'), B(b'1'))])
    trailing.insert(B(b't'), B(b'2'))
    self._orSkip(lambda: context.setServerTrailingMetadata(
        [(B(b'x'), B(b'y'))]))
    context.setServerTrailingMetadata(trailing)
    self.assertEqual(len(trailing), 2)
    self.assertEqual(self._peek(
        context,
        'ritual_ZNKR21QGrpcOperationContext22serverTrailingMetadataEv'),
        [('t', '1'), ('t', '2')])
