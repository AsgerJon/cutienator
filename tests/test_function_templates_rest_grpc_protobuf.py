"""
TestFunctionTemplatesRestGrpcProtobuf tests the templates of Qt's QtGrpc
and QtProtobuf written by hand on 2026-12-06: the interceptors of a
QGrpcInterceptorChain ('add' and 'set', on Qt's public template since
2026-12-08), the value of a
'QtProtobufPrivate.QProtobufOneof' ('value', 'isEqual'), and
'QProtobufRepeatedIterator.fromHash'. They run against the real target
files. Where a check stands on a ritual the target files here do not have
(one written by hand on 2026-12-06, or any of a part of Qt that is not
installed here, as QtGrpc and QtProtobuf may not be), it is skipped,
saying so: the four horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import gc
import weakref
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List, Tuple

#  The place of each of Qt's interceptor classes among the eight, which
#  the C++ object Qt is handed for an interceptor of Python calls
#  'QGrpcInterceptorChain._callInterceptor' with (since 2026-12-08, on
#  Qt's public template 'add').
ON_START, ON_RECEIVED, ON_WRITES_DONE, ON_FINISHED, ON_CANCEL = 0, 2, 4, 6, 7


class TestFunctionTemplatesRestGrpcProtobuf(BaseTest):
  """The templates of QtGrpc and QtProtobuf, written by hand."""

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  @staticmethod
  def _createInterceptors() -> Tuple[Any, Any, List[Any]]:
    """Gives an interceptor built on two of Qt's interceptor classes,
    one built on three others, and the list both write what Qt handed
    them into."""
    from cutienator.QtCore import QByteArray
    from cutienator.QtGrpc import (
        QGrpcCancelInterceptor, QGrpcFinishedInterceptor,
        QGrpcMessageReceivedInterceptor, QGrpcStartInterceptor,
        QGrpcWritesDoneInterceptor)
    seen = []  # type: List[Any]

    class Guard(QGrpcStartInterceptor, QGrpcFinishedInterceptor):
      """Starts and finishes."""

      answer = QGrpcStartInterceptor.Continuation.Proceed  # type: Any

      def onStart(self, context: Any, message: Any, options: Any) -> Any:
        """Notes what Qt handed over, and gives the answer set."""
        seen.append(('start', context, message, options))
        if isinstance(self.answer, BaseException):
          raise self.answer
        return self.answer

      def onFinished(self, context: Any, status: Any) -> None:
        """Notes the code of the status."""
        seen.append(('finished', status.code()))

    class Tap(QGrpcMessageReceivedInterceptor, QGrpcCancelInterceptor,
              QGrpcWritesDoneInterceptor):
      """Receives, cancels, and fails at the end of the writes."""

      def onMessageReceived(self, context: Any, messageData: Any) -> None:
        """Notes the bytes and changes them in place."""
        seen.append(('received', bytes(messageData)))
        messageData.append(QByteArray(b'!'))

      def onCancel(self, context: Any) -> None:
        """Notes where the context is."""
        seen.append(('cancel', context.uglySide.getAddress()))

      def onWritesDone(self, context: Any) -> None:
        """Raises."""
        raise ValueError('the writes went wrong')

    return Guard(), Tap(), seen

  @staticmethod
  def _countKept() -> List[Tuple[str, int]]:
    """Gives the interceptors the chains of Qt hold: the name of the
    class of each, and how many times it is held, one for each C++ object
    Qt was handed for it."""
    import collections
    import cutienator.QtGrpc._q_grpc_interceptor_chain as module
    state = vars(module).get('__chain_interceptors__', None)
    held = dict() if state is None else state[0]
    counted = collections.Counter(
        type(one).__name__ for one in held.values())
    return sorted(counted.items())

  @staticmethod
  def _call(interceptor: Any, place: int, *handed: Any) -> int:
    """Calls the function at 'place' of an interceptor as the C++ object
    Qt is handed for it does, with the addresses of what Qt hands it."""
    from cutienator.QtGrpc import QGrpcInterceptorChain
    first, second, third = (*handed, None, None, None)[:3]
    from cutienator.occult import Rituals
    given = QGrpcInterceptorChain._callInterceptor(
        interceptor, place, first, second, third)
    #  Raised where Python was, as when Qt's call returns to Python.
    Rituals._raiseKept()
    return given

  @staticmethod
  def _createBox(typeId: int, held: Any) -> Any:
    """Gives a QVariant of the type of a number, holding a copy of the
    number of C given."""
    from cutienator.occult import Rituals
    from cutienator.QtCore import QVariant
    return QVariant._cuteOwning(Rituals.callFrom(
        'QtCore', 'ritual_cute_variant_of', typeId, ctypes.addressof(held)))

  def test_iterator_holds_its_hash(self) -> None:
    """The iterator keeps the QHash it walks, and is removed when let go
    of: many are made and let go."""
    from cutienator.QtCore import QHash
    from cutienator.QtProtobuf import QProtobufRepeatedIterator
    table = QHash[int, int]({1: 2})
    walker = self._orSkip(lambda: QProtobufRepeatedIterator.fromHash(table))
    mark = weakref.ref(table)
    del table
    gc.collect()
    self.assertIsNotNone(mark())
    self.assertTrue(walker.hasNext())
    self.assertIsNotNone(walker.uglySide.getDeleteRitual())
    for _ in range(500):
      one = QProtobufRepeatedIterator.fromHash(mark())
      one.addNext()
      del one
    del walker
    gc.collect()
    self.assertIsNone(mark())
    #  One Python made itself is not valid, and is Python's own as well:
    #  the class is left to Python to remove (the ledger's P65).
    plain = QProtobufRepeatedIterator()
    self.assertFalse(plain.isValid())
    self.assertEqual(
        plain.uglySide.getDeleteRitual(),
        'ritual_ZN25QProtobufRepeatedIteratorD1Ev')

  def test_iterator_refuses(self) -> None:
    """What is no QHash, and a QHash of types Qt's template refuses."""
    from cutienator.QtCore import QHash, QMap, QVariant
    from cutienator.QtProtobuf import QProtobufRepeatedIterator
    for given in ({1: 'a'}, None, [(1, 'a')], QHash, 5):
      with self.assertRaises(TypeError):
        QProtobufRepeatedIterator.fromHash(given)
    with self.assertRaises(TypeError):
      QProtobufRepeatedIterator.fromHash(
          QMap[str, QVariant]({'a': QVariant(1)}))
    for wrong in (QHash[str, QVariant]({'a': QVariant(1)}),
                  QHash['qsizetype', 'qsizetype']()):
      with self.assertRaises(TypeError):
        self._orSkip(lambda: QProtobufRepeatedIterator.fromHash(wrong))

  def test_capabilities_of_interceptors(self) -> None:
    """Qt reads off each interceptor added the capabilities of the
    interceptor classes its class is built on, and of no other, as of a
    class of C++ (on Qt's public template 'add', since 2026-12-08)."""
    from cutienator import QtGrpc
    from cutienator.QtGrpc import QGrpcInterceptorChain
    capability = QtGrpc.InterceptorCapability
    guard, tap, _ = self._createInterceptors()
    self.assertEqual(QGrpcInterceptorChain._findInterceptorMask(guard),
                     (1 << 0) | (1 << 6))
    self.assertEqual(QGrpcInterceptorChain._findInterceptorMask(tap),
                     (1 << 2) | (1 << 4) | (1 << 7))
    chain = QGrpcInterceptorChain()
    self._orSkip(lambda: chain.add(guard))
    chain.add(tap)
    self.assertEqual(
        chain.capabilitiesAt(0).value,
        (capability.Start | capability.Finished).value)
    self.assertEqual(
        chain.capabilitiesAt(1).value,
        (capability.MessageReceived | capability.WritesDone
         | capability.Cancel).value)
    self.assertEqual(
        chain.capabilities().value,
        (capability.Start | capability.Finished | capability.MessageReceived
         | capability.WritesDone | capability.Cancel).value)
    chain.clear()

  def test_qt_calls_the_interceptor(self) -> None:
    """The function of each interceptor class, called as the C++ object
    Qt is handed calls it, reaches the function the program wrote, with
    cute objects; a change made is seen."""
    from cutienator.QtCore import QByteArray
    from cutienator import QtGrpc
    from cutienator.QtGrpc import (
        QGrpcCallOptions, QGrpcInterceptionContext, QGrpcStatus)
    from cutienator.QtProtobuf import QProtobufMessage
    guard, tap, seen = self._createInterceptors()
    #  Memory standing in for the context and the message of Qt, which
    #  the functions are only handed.
    room = (ctypes.c_char * 256)()
    context = ctypes.addressof(room)
    message = context + 128
    options = QGrpcCallOptions()
    given = self._orSkip(lambda: self._call(
        guard, ON_START, context, message, options.uglySide.getAddress()))
    self.assertEqual(given, 0)
    name, handedContext, handedMessage, handedOptions = seen.pop()
    self.assertEqual(name, 'start')
    self.assertIsInstance(handedContext, QGrpcInterceptionContext)
    self.assertEqual(handedContext.uglySide.getAddress(), context)
    self.assertIsInstance(handedMessage, QProtobufMessage)
    self.assertEqual(handedMessage.uglySide.getAddress(), message)
    self.assertIs(handedOptions, options)
    del handedContext, handedMessage
    status = QGrpcStatus(QtGrpc.StatusCode.Aborted)
    self._call(guard, ON_FINISHED, context, status.uglySide.getAddress())
    self.assertEqual(seen.pop(), ('finished', QtGrpc.StatusCode.Aborted))
    data = QByteArray(b'abc')
    self._call(tap, ON_RECEIVED, context, data.uglySide.getAddress())
    self.assertEqual(seen.pop(), ('received', b'abc'))
    self.assertEqual(bytes(data), b'abc!')
    self._call(tap, ON_CANCEL, context)
    self.assertEqual(seen.pop(), ('cancel', context))
    self.assertEqual(seen, [])

  def test_what_an_interceptor_raises(self) -> None:
    """What a function of an interceptor raises is raised where Python
    was, and Qt goes on calling afterwards; 'onStart' gives Qt its
    Continuation, and what is none is refused."""
    from cutienator.QtGrpc import QGrpcStartInterceptor
    guard, tap, seen = self._createInterceptors()
    room = (ctypes.c_char * 64)()
    context = ctypes.addressof(room)
    with self.assertRaises(ValueError) as caught:
      self._call(tap, ON_WRITES_DONE, context)
    self.assertIn('the writes went wrong', str(caught.exception))
    self._call(tap, ON_CANCEL, context)
    self.assertEqual(seen.pop(), ('cancel', context))

    def callStart() -> int:
      """Calls 'onStart' as Qt does, with no message and no options."""
      return self._call(guard, ON_START, context, None, None)

    self.assertEqual(callStart(), 0)
    guard.answer = QGrpcStartInterceptor.Continuation.Drop
    self.assertEqual(callStart(), 1)
    guard.answer = None
    with self.assertRaises(TypeError):
      callStart()
    guard.answer = KeyError('refused')
    with self.assertRaises(KeyError):
      callStart()
    guard.answer = QGrpcStartInterceptor.Continuation.Proceed
    self.assertEqual(callStart(), 0)
    #  An interceptor Python has let go of.
    with self.assertRaises(RuntimeError):
      self._call(None, ON_CANCEL, context)

  def test_chain_adds_interceptors(self) -> None:
    """'add': the chain grows, and has a handler for
    each capability of what was added; None adds nothing."""
    from cutienator import QtGrpc
    from cutienator.QtGrpc import QGrpcInterceptorChain
    capability = QtGrpc.InterceptorCapability
    guard, tap, _ = self._createInterceptors()
    chain = QGrpcInterceptorChain()
    self.assertIs(self._orSkip(lambda: chain.add(guard)), True)
    self.assertEqual(chain.size(), 1)
    self.assertTrue(chain.hasHandlerFor(capability.Start))
    self.assertTrue(chain.hasHandlerFor(capability.Finished))
    self.assertFalse(chain.hasHandlerFor(capability.Cancel))
    self.assertIs(chain.add(tap), True)
    self.assertEqual(chain.size(), 2)
    for held in (capability.MessageReceived, capability.WritesDone,
                 capability.Cancel):
      self.assertTrue(chain.hasHandlerFor(held))
    self.assertFalse(chain.hasHandlerFor(capability.InitialMetadata))
    self.assertFalse(chain.hasHandlerFor(capability.WriteMessage))
    #  As a null pointer of C++: Qt warns, and nothing is added.
    self.assertIs(chain.add(None), False)
    self.assertEqual(chain.size(), 2)
    chain.clear()
    self.assertTrue(chain.isEmpty())

  def test_chain_keeps_and_lets_go(self) -> None:
    """The chain keeps an interceptor the program let go of, for as long
    as Qt keeps the C++ object it was handed for it, and lets go when Qt
    removes that."""
    from cutienator.QtGrpc import QGrpcInterceptorChain
    guard, tap, seen = self._createInterceptors()
    before = self._countKept()
    chain = QGrpcInterceptorChain()
    self._orSkip(lambda: chain.add(guard))
    chain.add(tap)
    mark = weakref.ref(guard)
    del guard, tap
    gc.collect()
    self.assertIsNotNone(mark())
    self.assertEqual(
        self._countKept(), sorted([*before, ('Guard', 1), ('Tap', 1)]))
    #  Held twice by one chain and once by another: Qt lets go one at a
    #  time.
    chain.add(mark())
    other = QGrpcInterceptorChain()
    other.add(mark())
    self.assertEqual(
        self._countKept(), sorted([*before, ('Guard', 3), ('Tap', 1)]))
    chain.clear()
    gc.collect()
    self.assertEqual(self._countKept(), sorted([*before, ('Guard', 1)]))
    self.assertIsNotNone(mark())
    other.clear()
    gc.collect()
    self.assertEqual(self._countKept(), before)
    self.assertIsNone(mark())

  def test_chain_sets_interceptors(self) -> None:
    """'set' puts any number of interceptors in the
    place of what the chain held, which it lets go of; with a None among
    them the chain stays as it was."""
    from cutienator import QtGrpc
    from cutienator.QtGrpc import QGrpcInterceptorChain
    capability = QtGrpc.InterceptorCapability
    guard, tap, _ = self._createInterceptors()
    before = self._countKept()
    chain = QGrpcInterceptorChain()
    self._orSkip(lambda: chain.add(guard))
    self.assertIs(chain.set(tap, None), False)
    self.assertEqual(chain.size(), 1)
    self.assertTrue(chain.hasHandlerFor(capability.Start))
    self.assertEqual(self._countKept(), sorted([*before, ('Guard', 1)]))
    self.assertIs(chain.set(tap), True)
    self.assertEqual(chain.size(), 1)
    self.assertFalse(chain.hasHandlerFor(capability.Start))
    self.assertTrue(chain.hasHandlerFor(capability.Cancel))
    self.assertEqual(self._countKept(), sorted([*before, ('Tap', 1)]))
    self.assertIs(chain.set(guard, tap, guard), True)
    self.assertEqual(chain.size(), 3)
    self.assertEqual(
        self._countKept(), sorted([*before, ('Guard', 2), ('Tap', 1)]))
    #  A swap of Qt moves what is held, and lets go of nothing.
    other = QGrpcInterceptorChain()
    other.swap(chain)
    self.assertEqual((chain.size(), other.size()), (0, 3))
    self.assertEqual(
        self._countKept(), sorted([*before, ('Guard', 2), ('Tap', 1)]))
    other.clear()
    self.assertEqual(self._countKept(), before)

  def test_chain_refuses(self) -> None:
    """What Qt's templates refuse while C++ compiles is refused before
    C++: an object of no interceptor class, an interceptor class itself,
    and 'set' of nothing."""
    from cutienator.QtGrpc import (
        QGrpcCallOptions, QGrpcInterceptorChain, QGrpcStartInterceptor)
    chain = QGrpcInterceptorChain()
    with self.assertRaises(TypeError):
      chain.set()
    for wrong in (5, 'text', object(), QGrpcCallOptions(),
                  QGrpcStartInterceptor):
      with self.assertRaises(TypeError):
        QGrpcInterceptorChain._findInterceptorMask(wrong)
      with self.assertRaises(TypeError):
        chain.add(wrong)
      with self.assertRaises(TypeError):
        chain.set(wrong)
      #  Refused though a None stands before it, as C++ compiles before
      #  it looks for one.
      with self.assertRaises(TypeError):
        chain.set(None, wrong)
    with self.assertRaises(TypeError):
      QGrpcInterceptorChain._findInterceptorMask(None)

  def test_metadata_interceptors_wait(self) -> None:
    """An interceptor class whose function cannot be handed to Python
    yet is refused loudly, also beside one that can, and the chain stays
    as it was."""
    from cutienator.QtGrpc import (
        QGrpcCancelInterceptor, QGrpcInitialMetadataInterceptor,
        QGrpcInterceptorChain, QGrpcTrailingMetadataInterceptor)
    waiting = [
        one for one in (QGrpcInitialMetadataInterceptor,
                        QGrpcTrailingMetadataInterceptor)
        if not vars(one).get('__virtual_functions__', None)]
    if not waiting:
      self.skipTest('every interceptor class hands its function to Python')

    class Mixed(QGrpcCancelInterceptor, *waiting):
      """Built on what can be handed over and on what cannot."""

      def onCancel(self, context: Any) -> None:
        """Does nothing."""

      def onInitialMetadata(self, context: Any, metadata: Any) -> None:
        """Does nothing."""

      def onTrailingMetadata(self, context: Any, metadata: Any) -> None:
        """Does nothing."""

    chain = QGrpcInterceptorChain()
    with self.assertRaises(NotImplementedError) as caught:
      chain.add(Mixed())
    self.assertIn('Mixed', str(caught.exception))
    self.assertIn(waiting[0].__name__, str(caught.exception))
    with self.assertRaises(NotImplementedError):
      chain.set(Mixed())
