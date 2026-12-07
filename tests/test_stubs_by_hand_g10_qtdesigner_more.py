"""
TestStubsByHandG10QtDesignerMore tests the stubs written by hand on
2026-12-06 in QDesignerLayoutDecorationExtension ('currentCell',
'insertWidget'), QGrpcInterceptorChain ('addImpl', 'capabilities',
'capabilitiesAt') and the constructors of QGrpcBidiStream,
QGrpcCallReply, QGrpcClientStream and QGrpcServerStream. They run
against the real target files. Where a check stands on a ritual the
target files here do not have (one written by hand on 2026-12-06, or any
of a part of Qt that is not installed here, as QtGrpc may not be), it is
skipped, saying so: the four horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import sys
import weakref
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


class TestStubsByHandG10QtDesignerMore(BaseTest):
  """The stubs of QtDesigner and QtGrpc of the group, written by hand."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants."""
    cls.app = _app()

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  @staticmethod
  def _createInterceptors() -> Tuple[Any, Any]:
    """Gives an interceptor built on two of Qt's interceptor classes and
    one built on another."""
    from cutienator.QtGrpc import (
        QGrpcCancelInterceptor, QGrpcFinishedInterceptor,
        QGrpcStartInterceptor)

    class Guard(QGrpcStartInterceptor, QGrpcFinishedInterceptor):
      """Starts and finishes."""

      def onStart(self, context: Any, message: Any, options: Any) -> Any:
        """Lets the call go on."""
        return QGrpcStartInterceptor.Continuation.Proceed

      def onFinished(self, context: Any, status: Any) -> None:
        """Does nothing."""

    class Tap(QGrpcCancelInterceptor):
      """Cancels."""

      def onCancel(self, context: Any) -> None:
        """Does nothing."""

    return Guard(), Tap()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QDesignerLayoutDecorationExtension   # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_layout_cell_refused_before_cpp(self) -> None:
    """'insertWidget' refuses a cell that is no pair of ints of C before
    it asks for the C++ object, which only Qt Designer makes."""
    from worktoy.waitaminute import TypeException
    from cutienator.QtDesigner import QDesignerLayoutDecorationExtension
    cls = QDesignerLayoutDecorationExtension
    extension = cls.__new__(cls)
    for cell in [(1,), (1, 2, 3), 'ab', b'ab', 5, None, {1, 2},
                 {1: 2, 3: 4}]:
      with self.assertRaises(TypeError):
        extension.insertWidget(None, cell)
    for cell in [(1.5, 2), (True, 1), (1, '2')]:
      with self.assertRaises(TypeException):
        extension.insertWidget(None, cell)
    for cell in [(2 ** 31, 0), (0, -2 ** 31 - 1)]:
      with self.assertRaises(OverflowError):
        extension.insertWidget(None, cell)
    #  A good cell reaches the C++ object, which Python cannot make.
    for cell in [(2 ** 31 - 1, -2 ** 31), [0, 1]]:
      with self.assertRaises(TypeError) as caught:
        extension.insertWidget(None, cell)
      self.assertIn('cannot be made from Python', str(caught.exception))
    with self.assertRaises(TypeError) as caught:
      extension.currentCell()
    self.assertIn('cannot be made from Python', str(caught.exception))

  def test_layout_left_out_for_a_class_of_python(self) -> None:
    """The two stay functions Qt calls itself that a class of Python
    cannot write anew."""
    from cutienator.QtDesigner import QDesignerLayoutDecorationExtension
    leftOut = vars(QDesignerLayoutDecorationExtension)[
        '__virtual_left_out__']
    self.assertEqual(sorted(leftOut), ['currentCell', 'insertWidget'])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QGrpcInterceptorChain  # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_chain_capabilities(self) -> None:
    """What the chain does, all together and at each place; a place it
    does not have is refused."""
    from cutienator.QtGrpc import QGrpcInterceptorChain, QtGrpc
    capability = QtGrpc.InterceptorCapability
    chain = self._orSkip(QGrpcInterceptorChain)
    self.assertEqual(
        self._orSkip(chain.capabilities), QtGrpc.InterceptorCapabilities(0))
    guard, tap = self._createInterceptors()
    self._orSkip(lambda: chain.add(guard))
    chain.add(tap)
    both = capability.Start | capability.Finished
    self.assertEqual(chain.capabilities(), both | capability.Cancel)
    self.assertEqual(chain.capabilitiesAt(0), both)
    self.assertEqual(chain.capabilitiesAt(1), capability.Cancel)
    for index in (2, -1):
      with self.assertRaises(IndexError):
        chain.capabilitiesAt(index)
    with self.assertRaises(OverflowError):
      chain.capabilitiesAt(2 ** 63)
    chain.clear()

  def test_chain_add_impl(self) -> None:
    """'addImpl' adds the interceptor with the bindings given, keeps it
    for as long as Qt holds it, and calls the deleter with it when Qt
    lets go."""
    from cutienator.QtGrpc import QGrpcInterceptorChain, QtGrpc
    from cutienator.QtGrpc import QtGrpcPrivate
    binding = QtGrpcPrivate.InterceptorCapabilityBinding
    capability = QtGrpc.InterceptorCapability
    chain = self._orSkip(QGrpcInterceptorChain)
    guard, tap = self._createInterceptors()
    found = self._orSkip(lambda: binding.extractFrom(guard))
    seen = []  # type: List[str]
    added = self._orSkip(lambda: chain.addImpl(
        guard, lambda one: seen.append(type(one).__name__), found))
    self.assertIs(added, True)
    self.assertIs(
        chain.addImpl(tap, None, iter(binding.extractFrom(tap))), True)
    self.assertEqual(chain.size(), 2)
    self.assertTrue(chain.hasHandlerFor(capability.Start))
    self.assertTrue(chain.hasHandlerFor(capability.Cancel))
    marks = weakref.ref(guard), weakref.ref(tap)
    del guard, tap, found
    gc.collect()
    self.assertTrue(all(mark() is not None for mark in marks))
    self.assertEqual(seen, [])
    chain.clear()
    gc.collect()
    self.assertEqual(seen, ['Guard'])
    self.assertTrue(all(mark() is None for mark in marks))

  def test_chain_add_impl_some_bindings(self) -> None:
    """Some of the bindings of an interceptor: Qt calls it for those
    alone."""
    from cutienator.QtGrpc import QGrpcInterceptorChain, QtGrpc
    from cutienator.QtGrpc import QtGrpcPrivate
    binding = QtGrpcPrivate.InterceptorCapabilityBinding
    capability = QtGrpc.InterceptorCapability
    chain = self._orSkip(QGrpcInterceptorChain)
    guard, _ = self._createInterceptors()
    found = self._orSkip(lambda: binding.extractFrom(guard))
    self.assertIs(self._orSkip(
        lambda: chain.addImpl(guard, None, found[1:])), True)
    self.assertEqual(chain.capabilities(), capability.Finished)
    self.assertFalse(chain.hasHandlerFor(capability.Start))
    chain.clear()

  def test_chain_add_impl_deleter_raises(self) -> None:
    """What the deleter raises is raised where Python was, and Qt still
    lets go of the interceptor."""
    from cutienator.QtGrpc import QGrpcInterceptorChain
    from cutienator.QtGrpc import QtGrpcPrivate
    binding = QtGrpcPrivate.InterceptorCapabilityBinding
    chain = self._orSkip(QGrpcInterceptorChain)
    guard, _ = self._createInterceptors()
    found = self._orSkip(lambda: binding.extractFrom(guard))

    def deleter(one: Any) -> None:
      """Fails."""
      raise KeyError('the deleter failed')

    self._orSkip(lambda: chain.addImpl(guard, deleter, found))
    with self.assertRaises(KeyError):
      chain.clear()
    self.assertEqual(chain.size(), 0)

  def test_chain_add_impl_deleter_raises_at_set(self) -> None:
    """What the deleter raises as 'set' puts other interceptors in the
    place of its own is raised by 'set', and the chain holds the new
    ones."""
    from cutienator.QtGrpc import QGrpcInterceptorChain
    from cutienator.QtGrpc import QtGrpcPrivate
    binding = QtGrpcPrivate.InterceptorCapabilityBinding
    chain = self._orSkip(QGrpcInterceptorChain)
    guard, tap = self._createInterceptors()
    found = self._orSkip(lambda: binding.extractFrom(guard))
    calls = []  # type: List[Any]

    def deleter(one: Any) -> None:
      """Fails."""
      calls.append(one)
      raise KeyError('the deleter failed')

    self._orSkip(lambda: chain.addImpl(guard, deleter, found))
    with self.assertRaises(KeyError):
      chain.set(tap)
    self.assertEqual(len(calls), 1)
    self.assertIs(calls[0], guard)
    self.assertEqual(chain.size(), 1)
    chain.clear()

  def test_chain_add_impl_refuses(self) -> None:
    """What C++ refuses, or Qt asserts, is refused before C++, and the
    chain stays as it was."""
    from worktoy.waitaminute import TypeException
    from cutienator.QtGrpc import QGrpcInterceptorChain
    from cutienator.QtGrpc import QtGrpcPrivate
    binding = QtGrpcPrivate.InterceptorCapabilityBinding
    chain = self._orSkip(QGrpcInterceptorChain)
    guard, tap = self._createInterceptors()
    found = self._orSkip(lambda: binding.extractFrom(guard))
    with self.assertRaises(TypeError):
      chain.addImpl(None, None, found)
    with self.assertRaises(TypeError):
      chain.addImpl(object(), None, found)
    with self.assertRaises(TypeError):
      chain.addImpl(guard, 5, found)
    with self.assertRaises(TypeException):
      chain.addImpl(guard, None, 5)
    with self.assertRaises(TypeException):
      chain.addImpl(guard, None, [object()])
    with self.assertRaises(ValueError):
      chain.addImpl(guard, None, [])
    with self.assertRaises(ValueError):
      chain.addImpl(guard, None, binding.extractFrom(tap))
    with self.assertRaises(ValueError):
      chain.addImpl(guard, None, [binding()])
    self.assertEqual(chain.size(), 0)
    kept = vars(QGrpcInterceptorChain).get('__impl_kept__', None)
    self.assertNotIn(guard, [one for one, _, _ in (kept or {}).values()])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The constructors of the four operations  # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_operations_made_from_python(self) -> None:
    """Each of the four made with no channel: of its own class, of the
    method and the service given, of the type of call its class is; the
    text Qt keeps the views of lives as long as the object."""
    from cutienator.QtCore import QLatin1String
    from cutienator.QtGrpc import (
        QGrpcBidiStream, QGrpcCallOptions, QGrpcCallReply,
        QGrpcClientStream, QGrpcServerStream, QtGrpc)
    kinds = QtGrpc.RpcType
    for cls, kind in [(QGrpcBidiStream, kinds.BidiStreaming),
                      (QGrpcCallReply, kinds.UnaryCall),
                      (QGrpcClientStream, kinds.ClientStreaming),
                      (QGrpcServerStream, kinds.ServerStreaming)]:
      service, method = QLatin1String('pkg.Svc'), QLatin1String('Talk')
      made = self._orSkip(lambda: cls(
          service, method, QGrpcCallOptions(), None,
          cls.PrivateConstructor()))
      del service, method
      gc.collect()
      self.assertIsInstance(made, cls)
      self.assertEqual(made.metaObject().className(), cls.__name__)
      self.assertEqual(made.method().toString(), 'Talk')
      context = made.context()
      self.assertEqual(context.service().toString(), 'pkg.Svc')
      self.assertEqual(context.descriptor().type, kind)
      self.assertFalse(made.isFinished())

  def test_operations_refuse(self) -> None:
    """An argument of another class than Qt takes is refused before
    C++, text that is no QLatin1String among them, and a channel Python
    owns nothing of: a shared pointer made to it would remove it a
    second time."""
    from worktoy.waitaminute import TypeException
    from cutienator.QtCore import QLatin1String, QUrl
    from cutienator.QtGrpc import (
        QGrpcBidiStream, QGrpcCallOptions, QGrpcCallReply,
        QGrpcClientStream, QGrpcHttp2Channel, QGrpcServerStream)
    for cls in (QGrpcBidiStream, QGrpcCallReply, QGrpcClientStream,
                QGrpcServerStream):
      tag = cls.PrivateConstructor
      text = QLatin1String('a')
      options = QGrpcCallOptions()
      for given in [('a', text, options, None, tag()),
                    (text, b'b', options, None, tag()),
                    (text, text, None, None, tag()),
                    (text, text, options, 5, tag()),
                    (text, text, options, None, None),
                    (text, text, options, None,
                     QGrpcBidiStream.PrivateConstructor()
                     if cls is not QGrpcBidiStream
                     else QGrpcCallReply.PrivateConstructor())]:
        with self.assertRaises(TypeException):
          cls(*given)
    tag = QGrpcBidiStream.PrivateConstructor
    channel = self._orSkip(
        lambda: QGrpcHttp2Channel(QUrl('http://localhost:50051')))
    self._orSkip(lambda: channel.uglySide)
    with self.assertRaises(TypeError) as caught:
      QGrpcBidiStream(
          QLatin1String('a'), QLatin1String('b'), QGrpcCallOptions(),
          channel, tag())
    self.assertIn('shared pointer', str(caught.exception))
