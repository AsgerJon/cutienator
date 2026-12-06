"""
TestFunctionTemplatesRestGrpcProtobuf tests the templates of Qt's QtGrpc
and QtProtobuf written by hand on 2026-12-06: the interceptors of a
QGrpcInterceptorChain ('add', 'set' and their inner steps, with
'QtGrpcPrivate.InterceptorCapabilityBinding.extractFrom'), the value of a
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

#  The rituals of the functions Qt calls of its interceptor classes, by
#  which a test calls one as Qt's chain does: through the address a
#  binding holds.
ON_START = (
    'ritual_ZN21QGrpcStartInterceptor7onStartER24QGrpcInterceptionContextR'
    '16QProtobufMessageR16QGrpcCallOptions')
ON_FINISHED = (
    'ritual_ZN24QGrpcFinishedInterceptor10onFinishedER24QGrpcInterceptionC'
    'ontextR11QGrpcStatus')
ON_RECEIVED = (
    'ritual_ZN31QGrpcMessageReceivedInterceptor17onMessageReceivedER24QGrp'
    'cInterceptionContextR10QByteArray')
ON_CANCEL = (
    'ritual_ZN22QGrpcCancelInterceptor8onCancelER24QGrpcInterceptionContex'
    't')
ON_WRITES_DONE = (
    'ritual_ZN26QGrpcWritesDoneInterceptor12onWritesDoneER24QGrpcIntercept'
    'ionContext')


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
    class of each, and how many times it is held."""
    from cutienator.QtGrpc import QGrpcInterceptorChain
    table = vars(QGrpcInterceptorChain).get('__kept_interceptors__', None)
    return sorted((type(one).__name__, count)
                  for one, count in (table or dict()).values())

  @staticmethod
  def _createBox(typeId: int, held: Any) -> Any:
    """Gives a QVariant of the type of a number, holding a copy of the
    number of C given."""
    from cutienator.occult import Rituals
    from cutienator.QtCore import QVariant
    return QVariant._cuteOwning(Rituals.callFrom(
        'QtCore', 'ritual_cute_variant_of', typeId, ctypes.addressof(held)))

  def test_oneof_gives_what_it_holds(self) -> None:
    """'value' with the type as an argument, for each type Python has as
    its own, and for a QByteArray."""
    from cutienator.QtCore import QByteArray, QVariant
    from cutienator.QtProtobuf import QtProtobufPrivate
    oneof = QtProtobufPrivate.QProtobufOneof()
    self._orSkip(lambda: oneof.setValue(QVariant(7), 3))
    self.assertEqual(oneof.value(int), 7)
    self.assertIs(type(oneof.value(int)), int)
    for given, cls in ((True, bool), (-2 ** 31, int), (1.5, float),
                       ('text', str), (b'by\x00te', bytes)):
      oneof.setValue(QVariant.fromValue(given), 4)
      found = oneof.value(cls)
      self.assertIs(type(found), cls)
      self.assertEqual(found, given)
    oneof.setValue(QVariant.fromValue(b'held'), 5)
    self.assertEqual(bytes(oneof.value(QByteArray)), b'held')
    self.assertEqual(oneof.fieldNumber(), 5)

  def test_oneof_gives_sized_numbers(self) -> None:
    """'value' of protobuf's whole numbers of 32 and 64 bits, by the type
    of C++ each is on this system, at the ends of what each holds."""
    from cutienator.cute import qint32, qint64, quint32, quint64
    from cutienator.occult import Rituals
    from cutienator.QtProtobuf import QtProtobufPrivate
    oneof = QtProtobufPrivate.QProtobufOneof()
    cases = (
        (32, True, qint32, ctypes.c_int32, -2 ** 31),
        (32, False, quint32, ctypes.c_uint32, 2 ** 32 - 1),
        (64, True, qint64, ctypes.c_int64, -2 ** 63),
        (64, False, quint64, ctypes.c_uint64, 2 ** 64 - 1),
    )
    for bits, hasSign, cls, place, number in cases:
      typeId = self._orSkip(lambda: Rituals.callFrom(
          'QtProtobuf', 'ritual_cute_oneof_number_type', bits, hasSign))
      self.assertGreater(typeId, 0)
      oneof.setValue(self._createBox(typeId, place(number)), 9)
      found = oneof.value(cls)
      self.assertIs(type(found), cls)
      self.assertEqual(int(found), number)
      self.assertTrue(oneof.isEqual(cls(number), 9))
      self.assertFalse(oneof.isEqual(cls(1), 9))
      self.assertFalse(oneof.isEqual(cls(number), 8))
      if cls is not qint32:
        #  Another type than the oneof holds: no value as in C++, and
        #  nothing equal.
        with self.assertRaises(TypeError):
          oneof.value(int)
        self.assertFalse(oneof.isEqual(1, 9))
    self.assertEqual(Rituals.callFrom(
        'QtProtobuf', 'ritual_cute_oneof_number_type', 16, True), 0)

  def test_oneof_gives_an_enum(self) -> None:
    """'value' and 'isEqual' of an enum Qt's meta-objects know."""
    from cutienator.QtCore import QMetaType, Qt
    from cutienator.QtProtobuf import QtProtobufPrivate
    oneof = QtProtobufPrivate.QProtobufOneof()
    typeId = QMetaType.fromType(Qt.Orientation).id()
    number = Qt.Orientation.Vertical.value
    box = self._createBox(typeId, ctypes.c_int(number))
    self._orSkip(lambda: oneof.setValue(box, 5))
    self.assertIs(oneof.value(Qt.Orientation), Qt.Orientation.Vertical)
    self.assertTrue(oneof.isEqual(Qt.Orientation.Vertical, 5))
    self.assertFalse(oneof.isEqual(Qt.Orientation.Horizontal, 5))
    self.assertFalse(oneof.isEqual(Qt.Orientation.Vertical, 6))
    with self.assertRaises(TypeError):
      oneof.value(int)

  def test_oneof_is_equal(self) -> None:
    """'isEqual' takes its type from the value: the field, the type and
    the value all have to be the same."""
    from cutienator.cute import quint32
    from cutienator.QtCore import QByteArray, QVariant
    from cutienator.QtProtobuf import QtProtobufPrivate
    oneof = QtProtobufPrivate.QProtobufOneof()
    self._orSkip(lambda: oneof.isEqual(0, 0))
    self.assertFalse(oneof.isEqual(0, 0))
    for given, other in ((7, 8), (True, False), (1.5, 2.5), ('a', 'b'),
                         (b'a\x00', b'a')):
      oneof.setValue(QVariant.fromValue(given), 3)
      self.assertTrue(oneof.isEqual(given, 3))
      self.assertFalse(oneof.isEqual(other, 3))
      self.assertFalse(oneof.isEqual(given, 4))
      self.assertFalse(oneof.isEqual(quint32(1), 3))
    self.assertTrue(oneof.isEqual(QByteArray(b'a\x00'), 3))
    self.assertFalse(oneof.isEqual('a\x00', 3))
    oneof.setValue(QVariant(1), 3)
    #  An int is C++'s 'int', and True is a 'bool': another type.
    self.assertFalse(oneof.isEqual(True, 3))
    self.assertFalse(oneof.isEqual(1.0, 3))

  def test_oneof_refuses(self) -> None:
    """What Qt's templates refuse while C++ compiles is refused before
    C++, and so is a number C++'s 'int' does not hold."""
    from cutienator.cute import qint16, quint8
    from cutienator.QtCore import Qt, QVariant
    from cutienator.QtProtobuf import QProtobufMessage, QtProtobufPrivate
    oneof = QtProtobufPrivate.QProtobufOneof()
    for cls in (list, dict, object, complex, QVariant, QProtobufMessage,
                Qt.AlignmentFlag):
      with self.assertRaises(TypeError):
        oneof.value(cls)
    for given in (None, [1], 1j, bytearray(b'a'), object()):
      with self.assertRaises(TypeError):
        oneof.isEqual(given, 1)
    for given, field in ((2 ** 31, 1), (-2 ** 31 - 1, 1), ('a', 2 ** 31)):
      with self.assertRaises(OverflowError):
        oneof.isEqual(given, field)
    #  From here on the target file of QtProtobuf is asked. Nothing held,
    #  and a value of another type: no value to give.
    self._orSkip(lambda: oneof.fieldNumber())
    with self.assertRaises(TypeError):
      oneof.value(int)
    oneof.setValue(QVariant('text'), 2)
    with self.assertRaises(TypeError):
      oneof.value(int)
    self.assertEqual(oneof.value(str), 'text')
    #  Protobuf has no whole number of 8 or of 16 bits.
    for cls in (quint8, qint16):
      with self.assertRaises(TypeError):
        oneof.value(cls)
      with self.assertRaises(TypeError):
        oneof.isEqual(cls(1), 2)

  def test_oneof_raw_value_is_a_copy(self) -> None:
    """'rawValue' gives a copy each time, and the oneof keeps its own."""
    from cutienator.QtCore import QVariant
    from cutienator.QtProtobuf import QtProtobufPrivate
    oneof = QtProtobufPrivate.QProtobufOneof()
    self._orSkip(lambda: oneof.setValue(QVariant('kept'), 2))
    names = [oneof.rawValue().typeName() for _ in range(20)]
    gc.collect()
    self.assertEqual(names, ['QString'] * 20)
    self.assertEqual(oneof.value(str), 'kept')
    self.assertEqual(QtProtobufPrivate.QProtobufOneof(oneof).value(str),
                     'kept')

  def test_what_stays_a_stub(self) -> None:
    """The templates over classes cutienator has no cute class of."""
    from cutienator.QtProtobuf import QProtobufRepeatedIterator
    from cutienator.QtProtobuf import QtProtobufPrivate
    for stub in (QtProtobufPrivate.QProtobufOneof.message,
                 QProtobufRepeatedIterator.fromList,
                 QProtobufRepeatedIterator.MakeImpl):
      with self.assertRaises(NotImplementedError):
        stub()

  def test_iterator_reads_and_fills_a_hash(self) -> None:
    """'fromHash' of a QHash of numbers and text: Qt's iterator gives
    each pair as a message, and puts a new one in."""
    from cutienator.QtCore import QHash, QVariant
    from cutienator.QtProtobuf import QProtobufRepeatedIterator
    table = QHash[int, str]({1: 'one'})
    walker = self._orSkip(lambda: QProtobufRepeatedIterator.fromHash(table))
    self.assertIsInstance(walker, QProtobufRepeatedIterator)
    self.assertTrue(walker.isValid())
    self.assertTrue(walker.hasNext())
    entry = walker.next()
    self.assertEqual(entry.metaObject().className(),
                     'QProtobufMapEntry<int, QString>')
    self.assertEqual(entry.property('key').value(), 1)
    self.assertEqual(entry.property('value').value(), 'one')
    self.assertFalse(walker.hasNext())
    added = walker.addNext()
    self.assertTrue(added.setProperty('key', QVariant(2)))
    self.assertTrue(added.setProperty('value', QVariant('two')))
    walker.push()
    self.assertEqual(sorted(table.items()), [(1, 'one'), (2, 'two')])

  def test_iterator_of_each_specialization(self) -> None:
    """The three specializations Qt's template takes that cutienator has,
    at the ends of what an 'int' holds, and with a zero byte."""
    from cutienator.QtCore import QByteArray, QHash, QVariant
    from cutienator.QtProtobuf import QProtobufRepeatedIterator
    numbers = QHash[int, int]()
    walker = self._orSkip(
        lambda: QProtobufRepeatedIterator.fromHash(numbers))
    self.assertFalse(walker.hasNext())
    added = walker.addNext()
    added.setProperty('key', QVariant(-2 ** 31))
    added.setProperty('value', QVariant(2 ** 31 - 1))
    walker.push()
    self.assertEqual(sorted(numbers.items()), [(-2 ** 31, 2 ** 31 - 1)])
    self.assertEqual(added.metaObject().className(),
                     'QProtobufMapEntry<int, int>')
    blobs = QHash[int, QByteArray]({7: QByteArray(b'a\x00b')})
    entry = QProtobufRepeatedIterator.fromHash(blobs).next()
    self.assertEqual(entry.property('key').value(), 7)
    self.assertEqual(entry.property('value').value(), b'a\x00b')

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
    #  One Python made itself is as before: not valid, and never removed.
    plain = QProtobufRepeatedIterator()
    self.assertFalse(plain.isValid())
    self.assertIsNone(plain.uglySide.getDeleteRitual())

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

  def test_bindings_of_an_interceptor(self) -> None:
    """'extractFrom' gives one binding for each interceptor class the
    object is built on, in Qt's order, each with an address of its
    own."""
    from cutienator.QtGrpc import QtGrpc, QtGrpcPrivate
    binding = QtGrpcPrivate.InterceptorCapabilityBinding
    capability = QtGrpc.InterceptorCapability
    guard, tap, _ = self._createInterceptors()
    found = self._orSkip(lambda: binding.extractFrom(guard))
    self.assertIsInstance(found, tuple)
    self.assertEqual([one.capability for one in found],
                     [capability.Start, capability.Finished])
    for one in found:
      self.assertIsInstance(one, binding)
    tapped = binding.extractFrom(tap)
    self.assertEqual(
        [one.capability for one in tapped],
        [capability.MessageReceived, capability.WritesDone,
         capability.Cancel])
    addresses = [one.interface for one in (*found, *tapped)]
    self.assertEqual(len(set(addresses)), 5)
    #  The same C++ object stands for the interceptor at each asking.
    again = binding.extractFrom(guard)
    self.assertEqual([one.interface for one in again],
                     [one.interface for one in found])

  def test_qt_calls_the_interceptor(self) -> None:
    """Qt's own function of each interceptor class, called through the
    address of its binding as Qt's chain calls it, reaches the function
    the program wrote, with cute objects; a change made is seen."""
    from cutienator.occult import Rituals
    from cutienator.QtCore import QByteArray
    from cutienator.QtGrpc import (
        QGrpcCallOptions, QGrpcInterceptionContext, QGrpcStatus, QtGrpc,
        QtGrpcPrivate)
    from cutienator.QtProtobuf import QProtobufMessage
    binding = QtGrpcPrivate.InterceptorCapabilityBinding
    capability = QtGrpc.InterceptorCapability
    guard, tap, seen = self._createInterceptors()
    found = self._orSkip(lambda: binding.extractFrom(guard))
    places = {one.capability: one.interface
              for one in (*found, *binding.extractFrom(tap))}
    #  Memory standing in for the context and the message of Qt, which
    #  the functions are only handed.
    room = (ctypes.c_char * 256)()
    context = ctypes.addressof(room)
    message = context + 128
    options = QGrpcCallOptions()
    given = Rituals.callFrom(
        'QtGrpc', ON_START, places[capability.Start], context, message,
        options.uglySide.getAddress())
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
    Rituals.callFrom(
        'QtGrpc', ON_FINISHED, places[capability.Finished], context,
        status.uglySide.getAddress())
    self.assertEqual(seen.pop(), ('finished', QtGrpc.StatusCode.Aborted))
    data = QByteArray(b'abc')
    Rituals.callFrom(
        'QtGrpc', ON_RECEIVED, places[capability.MessageReceived], context,
        data.uglySide.getAddress())
    self.assertEqual(seen.pop(), ('received', b'abc'))
    self.assertEqual(bytes(data), b'abc!')
    Rituals.callFrom(
        'QtGrpc', ON_CANCEL, places[capability.Cancel], context)
    self.assertEqual(seen.pop(), ('cancel', context))
    self.assertEqual(seen, [])

  def test_what_an_interceptor_raises(self) -> None:
    """What a function of an interceptor raises is raised where Python
    was, and Qt goes on calling afterwards; 'onStart' gives Qt its
    Continuation, and what is none is refused."""
    from cutienator.occult import Rituals
    from cutienator.QtGrpc import QGrpcStartInterceptor, QtGrpc
    from cutienator.QtGrpc import QtGrpcPrivate
    binding = QtGrpcPrivate.InterceptorCapabilityBinding
    capability = QtGrpc.InterceptorCapability
    guard, tap, seen = self._createInterceptors()
    found = self._orSkip(lambda: binding.extractFrom(tap))
    places = {one.capability: one.interface for one in found}
    room = (ctypes.c_char * 64)()
    context = ctypes.addressof(room)
    with self.assertRaises(ValueError) as caught:
      Rituals.callFrom(
          'QtGrpc', ON_WRITES_DONE, places[capability.WritesDone], context)
    self.assertIn('the writes went wrong', str(caught.exception))
    Rituals.callFrom(
        'QtGrpc', ON_CANCEL, places[capability.Cancel], context)
    self.assertEqual(seen.pop(), ('cancel', context))
    start = binding.extractFrom(guard)[0].interface

    def callStart() -> int:
      """Calls 'onStart' as Qt does, with no message and no options."""
      return Rituals.callFrom(
          'QtGrpc', ON_START, start, context, None, None)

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

  def test_chain_adds_interceptors(self) -> None:
    """'add' and its inner step: the chain grows, and has a handler for
    each capability of what was added; None adds nothing."""
    from cutienator.QtGrpc import QGrpcInterceptorChain, QtGrpc
    capability = QtGrpc.InterceptorCapability
    guard, tap, _ = self._createInterceptors()
    chain = QGrpcInterceptorChain()
    self.assertIs(self._orSkip(lambda: chain.add(guard)), True)
    self.assertEqual(chain.size(), 1)
    self.assertTrue(chain.hasHandlerFor(capability.Start))
    self.assertTrue(chain.hasHandlerFor(capability.Finished))
    self.assertFalse(chain.hasHandlerFor(capability.Cancel))
    self.assertIs(chain.addHelper(tap), True)
    self.assertEqual(chain.size(), 2)
    for held in (capability.MessageReceived, capability.WritesDone,
                 capability.Cancel):
      self.assertTrue(chain.hasHandlerFor(held))
    self.assertFalse(chain.hasHandlerFor(capability.InitialMetadata))
    self.assertFalse(chain.hasHandlerFor(capability.WriteMessage))
    #  As a null pointer of C++: Qt warns, and nothing is added.
    self.assertIs(chain.add(None), False)
    self.assertIs(chain.addHelper(None), False)
    self.assertEqual(chain.size(), 2)
    chain.clear()
    self.assertTrue(chain.isEmpty())

  def test_chain_keeps_and_lets_go(self) -> None:
    """The chain keeps an interceptor the program let go of, for as long
    as Qt may call it, and lets go when Qt does."""
    from cutienator.occult import Rituals
    from cutienator.QtGrpc import QGrpcInterceptorChain, QtGrpcPrivate
    binding = QtGrpcPrivate.InterceptorCapabilityBinding
    guard, tap, seen = self._createInterceptors()
    start = self._orSkip(lambda: binding.extractFrom(guard))[0].interface
    before = self._countKept()
    chain = QGrpcInterceptorChain()
    chain.add(guard)
    chain.add(tap)
    mark = weakref.ref(guard)
    del guard, tap
    gc.collect()
    self.assertIsNotNone(mark())
    self.assertEqual(
        self._countKept(), sorted([*before, ('Guard', 1), ('Tap', 1)]))
    room = (ctypes.c_char * 64)()
    self.assertEqual(Rituals.callFrom(
        'QtGrpc', ON_START, start, ctypes.addressof(room), None, None), 0)
    self.assertEqual(seen.pop()[0], 'start')
    seen.clear()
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
    """'set' and its inner step put any number of interceptors in the
    place of what the chain held, which it lets go of; with a None among
    them the chain stays as it was."""
    from cutienator.QtGrpc import QGrpcInterceptorChain, QtGrpc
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
    self.assertIs(chain.setHelper(guard, tap, guard), True)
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
        QGrpcCallOptions, QGrpcInterceptorChain, QGrpcStartInterceptor,
        QtGrpcPrivate)
    binding = QtGrpcPrivate.InterceptorCapabilityBinding
    chain = QGrpcInterceptorChain()
    with self.assertRaises(TypeError):
      chain.set()
    with self.assertRaises(TypeError):
      chain.setHelper()
    for wrong in (5, 'text', object(), QGrpcCallOptions(),
                  QGrpcStartInterceptor):
      with self.assertRaises(TypeError):
        binding.extractFrom(wrong)
      with self.assertRaises(TypeError):
        chain.add(wrong)
      with self.assertRaises(TypeError):
        chain.addHelper(wrong)
      with self.assertRaises(TypeError):
        chain.set(wrong)
      #  Refused though a None stands before it, as C++ compiles before
      #  it looks for one.
      with self.assertRaises(TypeError):
        chain.set(None, wrong)
    with self.assertRaises(TypeError):
      binding.extractFrom(None)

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
