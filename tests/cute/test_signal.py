"""
TestSignal tests what signals do in the rarer cases: functions with no
signature, types no function of Python takes, connections Qt refuses, objects
that go between two steps, and slots Qt calls by themselves. The everyday use
is in 'test_cute_signal'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import gc
import sys
import threading
from types import SimpleNamespace
from typing import TYPE_CHECKING, List
from unittest import SkipTest
from unittest.mock import patch

from worktoy.dispatch import overload
from worktoy.work_test import BaseTest

from cutienator.QtCore import QCoreApplication, QEvent, QMetaObject
from cutienator.QtCore import QObject, QPoint, QTimer, Qt, QVariant
from cutienator.cute import Property, Signal, Slot
from cutienator.occult import Rituals, ViewUgly

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class Told(QObject):
  """An object with signals of its own."""
  told = Signal(int)
  many = Signal(int, str)
  named = Signal(object)


class TestSignal(BaseTest):
  """Tests of 'Signal'."""

  #@ HELPERS

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    if 'QtWidgets' not in Rituals.getInstalledParts():
      raise SkipTest('QtWidgets is not installed here')
    from cutienator.QtWidgets import QApplication
    cls.app = QCoreApplication.instance() or QApplication(sys.argv[:1])
    if not isinstance(cls.app, QApplication):
      raise SkipTest('another test made another application')

  @staticmethod
  def _needs(partName: str) -> None:
    """Skips the test where a part of Qt is not installed."""
    if partName not in Rituals.getInstalledParts():
      raise SkipTest('%s is not installed here' % partName)

  @staticmethod
  def _remove(target: Any) -> None:
    """Has Qt remove an object now."""
    target.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)

  @staticmethod
  def _method(target: Any, signature: str) -> Any:
    """Gives a method of an object by its signature."""
    meta = target.metaObject()
    return meta.method(meta.indexOfMethod(signature))

  #@ WHAT A FUNCTION TAKES

  def test_how_many_arguments(self) -> None:
    """Of forms, the longest that is no longer than what is handed over; all
    where each is longer; and a function with no signature takes all."""

    class Own(QObject):
      """An object with forms of two lengths."""

      @overload(int, int)
      def two(self, one: int, other: int) -> None:
        """Takes two."""

      @overload(int, int, int)
      def two(self, one: int, other: int, more: int) -> None:
        """Takes three."""

    own, count = Own(), Signal._countTaken
    self.assertEqual(
        [count(own.two, handed) for handed in (1, 2, 3, 4)], [1, 2, 3, 3])
    self.assertEqual(count(lambda one: None, 3), 1)

  def test_type_that_is_no_class(self) -> None:
    """A type written with brackets fits itself alone, and what may be
    anything fits every type where Qt says no more."""
    fits = Signal._typeFits
    self.assertIs(fits(List[int], List[int], False), True)
    self.assertIs(fits(List[int], List[str], False), False)
    self.assertIs(fits(List[int], int, True), False)
    self.assertIs(fits(object, int, True), True)
    self.assertIs(fits(object, int, False), False)
    self.assertIs(fits(QTimer, QObject, False), True)
    self.assertIs(fits(QObject, QTimer, False), False)
    self.assertIs(fits(QObject, QTimer, True), True)

    class Own(QObject):
      """An object whose signal hands over a list of numbers."""
      told = Signal(List[int])

    own, heard = Own(), []
    own.told.connect(heard.append)
    own.told.connect(heard.append, Qt.ConnectionType.QueuedConnection)
    own.told.emit([1, 2])
    self.assertEqual(heard, [[1, 2]])
    QCoreApplication.processEvents()
    self.assertEqual(heard, [[1, 2], [1, 2]])

  def test_forms_of_a_signal_in_brackets(self) -> None:
    """A signal connected to a form of another read in brackets emits that
    form, also once no cute object of the other is left."""
    from cutienator.QtWidgets import QComboBox, QSpinBox
    spin, combo, heard = QSpinBox(), QComboBox(), []
    combo.addItems(['a', 'b', 'c'])
    self.assertEqual(
        Signal._findSlotForms(combo.activated[int]), [(int,)])
    combo.activated[int].connect(heard.append)
    spin.valueChanged.connect(combo.activated[int])
    spin.setValue(2)
    self.assertEqual(heard, [2])
    timer = QTimer()
    self.assertEqual(Signal._findSlotForms(timer.timeout), [()])

  def test_signal_read_anew(self) -> None:
    """The signal of an object of Qt's own is found again, in the form in
    brackets, once its cute object is gone; the 'emit' of one of no object
    is no signal of an object."""
    from cutienator.QtWidgets import QComboBox, QWidget
    window = QWidget()
    combo = QComboBox(window)
    held = Signal._holdSignalSlot(combo.activated[int], 0)
    before, name = held(), combo.objectName()
    self.assertEqual(before.__self__.getFieldName(), 'activated')
    self.assertEqual(name, '')
    chosen = combo.activated[int]
    with patch('weakref.ref', lambda one: (lambda: None)):
      held = Signal._holdSignalSlot(chosen, 0)
      loose = Signal._holdSignalSlot(chosen, None)
    found = held()
    self.assertIs(found.__self__.__tied_object__, combo)
    self.assertEqual(found.__self__.__chosen_form__, (int,))
    self.assertIsNone(loose())
    self.assertIsNone(Signal._findEmitted(Told.told.emit))
    self.assertIsNone(Signal._findEmitted(window.show))

  def test_what_tells_two_functions_apart(self) -> None:
    """A signal by its object and name, a method by its object and function,
    any other weakly where it can be, and by itself where not; also once Qt
    has removed the object."""
    one, two, find = Told(), Told(), Signal._findIdentity
    self.assertEqual(find(one.told), find(one.told))
    self.assertNotEqual(find(one.told), find(two.told))
    self.assertNotEqual(find(one.told), find(one.many))
    self.assertEqual(find(one.objectName), find(one.objectName))

    class Slotted:
      """A function no weak reference is to."""
      __slots__ = ()

      def __call__(self) -> None:
        """Does nothing."""

    function = Slotted()
    self.assertEqual(find(function), ('function', function))
    told, name = one.told, one.objectName
    link = Signal._findLinkIdentity
    self.assertEqual(link(told)[1], one._addressAs('QObject'))
    self.assertEqual(link(name)[0], 'QObject')
    self._remove(one)
    self.assertEqual(link(told), find(told))
    self.assertEqual(link(name), find(name))

  #@ CONNECTIONS

  def test_refused_by_qt(self) -> None:
    """Where Qt refuses the direct connection beside one it may queue, none
    is made, and nothing is kept of it; where it refuses the connection
    itself, the other ends too."""
    sender, call = Told(), Rituals.callFrom
    made = []

    def refusing(at: int) -> Any:
      """Has Qt refuse a connection by its number."""
      def run(partName: str, name: str, *args: Any) -> Any:
        """Counts the connections, and refuses that one."""
        if name == 'ritual_cute_connection_made':
          made.append(name)
          if len(made) == at:
            return False
        return call(partName, name, *args)
      return run

    for at in (1, 2):
      with self.subTest(at=at):
        made.clear()
        links = dict(Signal.__signal_links__)
        records = dict(Signal.__queued_records__)
        with patch.object(Rituals, 'callFrom', refusing(at)):
          with self.assertRaises(RuntimeError) as caught:
            sender.named.connect(
                lambda given: None, Qt.ConnectionType.QueuedConnection)
        self.assertIn('Qt refused', str(caught.exception))
        gc.collect()
        self.assertEqual(
            {key for key in Signal.__signal_links__ if key not in links},
            set())
        self.assertEqual(Signal.__queued_records__, records)
    heard = []
    sender.named.connect(heard.append)
    sender.named.emit(5)
    self.assertEqual(heard, [5])

  def test_form_refused_after_another(self) -> None:
    """Where one of two forms of a function is refused, the other is not
    connected either."""
    from cutienator.QtWidgets import QComboBox
    combo, count = QComboBox(), []
    combo.addItems(['a', 'b'])

    class Own(QObject):
      """An object with a slot of two forms."""

      @overload(int)
      def take(self, given: int) -> None:
        """Takes a number."""
        count.append(given)

      @overload(str)
      def take(self, given: str) -> None:
        """Takes a text."""
        count.append(given)

    own, connect = Own(), Signal._connectMethod
    tried = []

    def failing(self: Any, *args: Any) -> Any:
      """Refuses the second."""
      tried.append(args)
      if len(tried) == 2:
        raise RuntimeError('refused')
      return connect(self, *args)

    with patch.object(Signal, '_chooseMethods', (
        lambda self, methods, slot, sender: methods * 2)):
      with patch.object(Signal, '_connectMethod', failing):
        with self.assertRaises(RuntimeError):
          combo.currentIndexChanged.connect(own.take)
    self.assertEqual(len(tried), 2)
    count.clear()
    combo.setCurrentIndex(1)
    self.assertEqual(count, [])

  def test_items_gone_before_the_call(self) -> None:
    """A lambda held by the cute object of its sender is gone with it, and
    the connection with the sender."""
    from cutienator.QtWidgets import QPushButton, QWidget
    window, heard = QWidget(), []
    button = QPushButton('a', window)
    button.clicked.connect(lambda *_: heard.append(1))
    button.click()
    self.assertEqual(heard, [1])
    key = max(Signal.__signal_links__)
    held = Signal.__signal_links__[key][0]
    self.assertIsNotNone(held())
    with patch.dict(vars(held.__held_on__())['__held_slots__'], clear=True):
      self.assertIsNone(held())
    self.assertIsNotNone(held())
    slots = vars(button)['__held_slots__']
    slots[-9] = held
    #  Held by its parent no more: the class holds the functions again, but
    #  for one whose connection is over.
    Signal.senderLoose(button._addressAs('QObject'), button)
    self.assertEqual(slots, {})
    button.click()
    self.assertEqual(heard, [1, 1])
    other = QPushButton('b', window)
    other.pressed.connect(print)
    other.clicked.connect(lambda *_: heard.append(2))
    held = Signal.__signal_links__[max(Signal.__signal_links__)][0]
    self.assertIsNotNone(held())
    del other, window
    gc.collect()
    self.assertIsNone(held())
    child = QPushButton('c', button)
    with patch('weakref.ref', lambda one: (lambda: None)):
      gone = Signal._holdOnSender(child, -5, print, None)
    self.assertIsNone(gone())

  def test_queued_while_an_exception_is_kept(self) -> None:
    """While a slot's exception waits to be raised, Qt goes on: what a queued
    call is handed then is noted by what Python has of it already, and the
    call comes once the exception was raised."""
    from cutienator.QtCore import QItemSelectionModel, QStringListModel
    from cutienator.QtWidgets import QButtonGroup, QPushButton
    queued, heard = Qt.ConnectionType.QueuedConnection, []

    def fails(*_: Any) -> None:
      """Raises."""
      raise ValueError('kept')

    button, group = QPushButton('a'), QButtonGroup()
    group.addButton(button)
    button.pressed.connect(fails)
    group.buttonPressed.connect(heard.append, queued)
    with self.assertRaises(ValueError):
      button.click()
    self.assertEqual(heard, [])
    QCoreApplication.processEvents()
    self.assertEqual(heard, [button])
    model = QStringListModel(['a', 'b'])
    chosen = QItemSelectionModel(model)
    chosen.currentChanged.connect(fails)
    chosen.currentRowChanged.connect(
        lambda now, before: heard.append(now.data()), queued)
    with self.assertRaises(ValueError):
      chosen.setCurrentIndex(
          model.index(1, 0), chosen.SelectionFlag.NoUpdate)
    QCoreApplication.processEvents()
    self.assertEqual(heard, [button, 'b'])

  def test_noting_for_a_connection_that_is_over(self) -> None:
    """Where Qt ended the connection itself, the one noting for it ends at
    its next call, but not while an exception is kept."""
    from cutienator.QtWidgets import QButtonGroup, QPushButton
    queued, heard = Qt.ConnectionType.QueuedConnection, []
    fail = [True]

    def fails() -> None:
      """Raises at first."""
      if fail[0]:
        raise ValueError('kept')

    button, group = QPushButton('a'), QButtonGroup()
    group.addButton(button)
    button.pressed.connect(fails)
    group.buttonPressed.connect(heard.append, queued)
    key = max(Signal.__queued_watchers__)
    noting = Signal.__queued_watchers__[key][0]
    Signal.__queued_records__.pop(key)
    with self.assertRaises(ValueError):
      button.click()
    self.assertIn(noting, Signal.__signal_links__)
    fail[0] = False
    button.click()
    gc.collect()
    self.assertNotIn(noting, Signal.__signal_links__)

  def test_watching_that_is_over(self) -> None:
    """The direct connection noting what queued calls are handed ends as the
    connection it is for ends."""
    sender, heard = Told(), []
    queued = Qt.ConnectionType.QueuedConnection
    connection = sender.named.connect(heard.append, queued)
    self.assertIs(QObject.disconnect(connection), True)
    before = len(Signal.__signal_links__)
    sender.named.emit(5)
    QCoreApplication.processEvents()
    self.assertEqual(heard, [])
    sender.named.emit(6)
    self.assertLessEqual(len(Signal.__signal_links__), before)

  def test_nothing_is_done_by_the_function_that_notes(self) -> None:
    """What stands at the function of a noting connection does nothing, and
    a record that is gone is let go of without a word."""
    self.assertIsNone(Signal._noFunction())
    Signal.__record_places__[-7] = (0, 'nowhere')
    Signal._dropRecord(-7)
    self.assertNotIn(-7, Signal.__record_places__)

  #@ EMITTING

  def test_emit_in_brackets_of_a_program(self) -> None:
    """One form of a signal of a program is emitted alone, and refused with
    what is of another."""
    class Own(QObject):
      """An object with two forms of one signal."""
      told = Signal()

      @told.connect
      @overload(int)
      def hear(self, given: int) -> None:
        """Hears a number."""
        heard.append(given)

      @told.connect
      @overload(str)
      def hear(self, given: str) -> None:
        """Hears a text."""
        heard.append(given)

    heard, own = [], Own()
    own.told[str].emit('a')
    own.told[int].emit(5)
    self.assertEqual(heard, ['a', 5])
    with self.assertRaises(TypeError):
      own.told[str].emit(5)
    with self.assertRaises(TypeError):
      own.told[int].emit('a')
    self.assertEqual(heard, ['a', 5])

  def test_eldritch_signal(self) -> None:
    """A signal Qt alone can emit in C++ is emitted by its name, in the form
    the arguments are of."""
    timer, heard = QTimer(), []
    timer.timeout.connect(lambda: heard.append('timeout'))
    timer.objectNameChanged.connect(heard.append)
    Signal.emitThroughMeta(timer, 'timeout')
    Signal.emitThroughMeta(timer, 'objectNameChanged', 'a')
    self.assertEqual(heard, ['timeout', 'a'])
    with self.assertRaises(LookupError) as caught:
      Signal.emitThroughMeta(timer, 'nosuch')
    self.assertIn("'QTimer' has no signal 'nosuch'", str(caught.exception))
    for args in ((5,), ('a', 'b'), ()):
      with self.subTest(args=args):
        with self.assertRaises(TypeError) as caught:
          Signal.emitThroughMeta(timer, 'objectNameChanged', *args)
        self.assertIn('Its forms: (str)', str(caught.exception))
    self.assertEqual(heard, ['timeout', 'a'])

  def test_member_for_a_form_in_brackets(self) -> None:
    """A whole number is one of a form naming an enumerating class where a
    member has it; none is where the form names another class."""
    fits = Signal._fitsChosen
    self.assertIs(fits(2, Qt.Orientation), True)
    self.assertIs(fits(77, Qt.Orientation), False)
    self.assertIs(fits(True, Qt.Orientation), False)
    self.assertIs(fits(2, QPoint), False)
    self.assertIs(fits('a', int), False)

  #@ TYPES

  def test_types_qt_does_not_know(self) -> None:
    """A class of Python with nothing of Qt goes over as itself; a class of
    cutienator that stands for none of Qt goes nowhere."""
    from cutienator.cute import CuteMixin
    self.assertEqual(Signal._typeNameOf(QPoint), 'QPoint')
    with self.assertRaises(TypeError) as caught:
      Signal._typeNameOf(CuteMixin)
    self.assertIn('cannot hand over', ' '.join(
        str(caught.exception).split()))
    with self.assertRaises(TypeError):
      Signal._typeNameOf(5)

  def test_types_of_the_meta_types(self) -> None:
    """Whether a type of Python may be one of C++ is said by both: what
    cannot be told apart fits."""
    from cutienator.QtCore import QMetaType
    fits = Signal._typeFitsMeta
    self.assertIs(fits(List[int], 2), True)
    self.assertIs(fits(object, 2), True)
    self.assertIs(fits(list, QMetaType.type('QVariantList')), True)
    self.assertIs(fits(list, QMetaType.type('QPoint')), True)
    self.assertIs(fits(QPoint, QMetaType.type('QPoint')), True)
    self.assertIs(fits(QPoint, QMetaType.type('QUrl')), False)

  def test_name_of_a_type_in_brackets(self) -> None:
    """A type may be named as C++ writes it, 'const' and '&' with it."""
    timer, heard = QTimer(), []
    for name in ('QString', 'const QString &', 'const QString&'):
      with self.subTest(name=name):
        timer.objectNameChanged[name].connect(heard.append)
        timer.setObjectName(name)
        self.assertEqual(heard.pop(), name)
        timer.objectNameChanged.disconnect()
    with self.assertRaises((TypeError, LookupError, KeyError)):
      timer.objectNameChanged['QUrl'].connect(heard.append)

  def test_reference_in_brackets(self) -> None:
    """So may one Qt hands by a plain reference, which has no number."""
    self._needs('QtSql')
    from cutienator.QtSql import QSqlTableModel
    model = QSqlTableModel()
    method = self._method(model, 'beforeInsert(QSqlRecord&)')
    self.assertIs(
        Signal._nameFitsMeta('QSqlRecord &', method, 0), True)
    self.assertIs(Signal._nameFitsMeta('QSqlField &', method, 0), False)

  def test_type_nobody_has(self) -> None:
    """A signal whose type names no class Python has says so."""
    self._needs('QtQml')
    from cutienator.QtQml import QQmlComponent, QQmlEngine
    engine = QQmlEngine()
    component = QQmlComponent(engine)
    component.setData(
        b'import QtQml\nQtObject { signal told(list<date> given) }', '')
    item = component.create()
    method = self._method(item, 'told(QList<QDateTime>)')
    with self.assertRaises(TypeError) as caught:
      Signal._findArgumentType(method, 0)
    self.assertIn('QList<QDateTime>', str(caught.exception))

  def test_method_of_no_signal(self) -> None:
    """A method that is no form of a signal of a program has no number."""
    one = Told()
    declared = vars(Told)['told']
    self.assertEqual(
        declared._findNumber(self._method(one, 'told(qlonglong)'), one), 0)
    self.assertIsNone(declared._findNumber(
        self._method(one, 'deleteLater()'), one))
    self.assertIsNone(declared._findNumber(
        self._method(one, 'many(qlonglong,QString)'), one))
    self.assertEqual(declared._findMethodForms(
        self._method(one, 'deleteLater()'), one), [()])
    self.assertEqual(vars(Told)['many']._findMethodForms(
        self._method(one, 'many(qlonglong,QString)'), one), [(int, str)])

  def test_forms_nothing_tells_apart(self) -> None:
    """Of forms of as many arguments of which none may be what Qt says, all
    are given."""
    from cutienator.QtCore import QModelIndex
    from cutienator.QtWidgets import QCompleter
    completer = QCompleter()
    signal, method = completer.activated, self._method(
        completer, 'activated(QModelIndex)')
    self.assertEqual(
        signal._findMethodForms(method, completer)[0], (QModelIndex,))
    with patch.object(Signal, '_typeFitsMeta', return_value=False):
      forms = signal._findMethodForms(method, completer)
    self.assertIn((str,), forms)
    self.assertIn((QModelIndex,), forms)

  def test_what_qt_lends(self) -> None:
    """What stands for an argument Qt lends is found by its class, or by the
    type Qt says where the form names no object; another type is refused."""
    self._needs('QtSql')
    self._needs('QtNetwork')
    from cutienator.QtNetwork import QAuthenticator, QTcpSocket
    from cutienator.QtSql import QSqlTableModel
    socket, model = QTcpSocket(), QSqlTableModel()
    asked = self._method(
        socket, 'proxyAuthenticationRequired(QNetworkProxy,QAuthenticator*)')
    record = self._method(model, 'beforeInsert(QSqlRecord&)')
    given = QAuthenticator()
    given.setUser('me')
    room = ctypes.c_void_p(given._addressAs('QAuthenticator'))
    for kind in (QAuthenticator, type(None)):
      lend = Signal._makeLender(kind, asked, 1, 0)
      found = lend(ctypes.addressof(room), [])
      self.assertIsInstance(found, QAuthenticator)
      self.assertEqual(found.user(), 'me')
    with self.assertRaises(TypeError) as caught:
      Signal._makeLender(int, record, 0, 0)
    self.assertIn("a 'int' as the 'QSqlRecord&' it is", str(
        caught.exception))
    point = self._method(self._pointed(), 'told(QPoint)')
    self.assertIsNone(Signal._findUntyped(point, 0, 0))
    with patch.object(Signal, '_findNamedClass', return_value=None):
      with self.assertRaises(TypeError) as caught:
        Signal._findArgumentType(record, 0)
    self.assertIn("Python a 'QSqlRecord&' yet", str(caught.exception))

  def test_a_text_qt_lends(self) -> None:
    """A text the function puts its answer into, as the 'QString &' of
    'QOpcUaKeyPair.passphraseNeeded', is a QString for the call (the ledger's
    P371). Asked of a stand-in for the method: few have QtOpcUa."""
    from cutienator.QtCore import QByteArray, QString

    class Told:
      """What a QMetaMethod says of 'needed(QString&)'."""

      def parameterTypeName(self, index: int) -> QByteArray:
        """The type at a place."""
        return QByteArray(b'QString&')

    text = QString('pass')
    lend = Signal._makeLender(str, Told(), 0, 0)
    lent = lend(text.uglySide.getAddress(), [])
    self.assertIsInstance(lent, QString)
    lent.append('word')
    self.assertEqual(text, 'password')

  def test_a_class_inside_another(self) -> None:
    """The name C++ has for a class inside a class or in a namespace leads
    to its cute class, and one that is nowhere to none (the ledger's
    P372)."""
    from cutienator.QtCore import QTimeZone
    from cutienator.QtCore import QtMetaContainerPrivate
    for name, wanted in (
        ('QTimeZone::OffsetData', QTimeZone.OffsetData),
        ('QtMetaContainerPrivate::Sequence',
         QtMetaContainerPrivate.Sequence),
        ('QTimeZone::Nothing', None), ('Nowhere::Nothing', None),
        ('QtCore::QTimeZone', None)):
      with self.subTest(name=name):
        self.assertIs(Signal._findNamedClass(name), wanted)
    if 'Qt3DCore' in Rituals.getInstalledParts():
      from cutienator.Qt3DCore import QNodeId
      self.assertIs(Signal._findNamedClass('Qt3DCore::QNodeId'), QNodeId)

  @staticmethod
  def _pointed() -> Any:
    """Gives an object with a signal of a point."""

    class Own(QObject):
      """An object with such a signal."""
      told = Signal(QPoint)

    return Own()

  def test_what_is_watched(self) -> None:
    """A QObject a queued call is handed is noted as one, also where the
    form names any value there."""

    class Own(QObject):
      """An object whose signal hands over an object."""
      handed = Signal(QObject)

    method = self._method(Own(), 'handed(QObject*)')
    for given in (QObject, QTimer, object):
      with self.subTest(given=given):
        self.assertEqual(
            Signal._findWatched(
                method, (given,), (print,),
                Qt.ConnectionType.QueuedConnection.value, False),
            ((0, QObject if given is object else given),))
    self.assertEqual(Signal._findWatched(
        method, (QObject,), (print,),
        Qt.ConnectionType.DirectConnection.value, False), ())

  def test_name_in_two_parts(self) -> None:
    """Of two parts with a class of a name, of which neither is what C++
    calls so, the first is given."""
    first = type('QTwice', (), {'__qt_class__': 'One::QTwice'})
    second = type('QTwice', (), {'__qt_class__': 'Two::QTwice'})
    third = type('QTwice', (), {'__qt_class__': 'QTwice'})
    names = ('cutienator.QtA', 'cutienator.QtB', 'cutienator.QtC')
    for held, wanted in (
        ((first, second), first), ((first, second, third), third),
        ((), None)):
      modules = dict(zip(names, (
          SimpleNamespace(QTwice=each) for each in held)))
      with patch.dict(sys.modules, modules):
        self.assertIs(Signal._findNamedClass('QTwice'), wanted)

  def test_readers(self) -> None:
    """The function reading an argument Qt hands over is made for what the
    form names and what Qt says."""
    from cutienator.QtCore import QMetaType
    from cutienator.cute import CuteMixin
    given = QTimer()
    held = ctypes.c_void_p(given._addressAs('QObject'))
    args = (ctypes.c_void_p * 2)(None, ctypes.addressof(held))
    read = Signal._makeReader(object, QMetaType.type('QObject*'))
    self.assertIs(read(ctypes.addressof(args), 1), given)
    with self.assertRaises(TypeError) as caught:
      Signal._makeReader(CuteMixin, QMetaType.type('QPoint'))
    self.assertIn("Python a 'CuteMixin' yet", str(caught.exception))

  def test_name_of_a_class_with_no_number(self) -> None:
    """A class Qt's meta-types do not know goes by its own name."""
    from cutienator.QtCore import QMetaType
    self.assertEqual(Signal._registeredNameOf(QPoint, 'QPoint'), 'QPoint')
    with patch.object(QMetaType, 'fromType', side_effect=TypeError):
      self.assertEqual(Signal._registeredNameOf(QPoint, 'own'), 'own')
    with patch.object(QMetaType, 'fromType', return_value=QMetaType()):
      self.assertEqual(Signal._registeredNameOf(QPoint, 'own'), 'own')

  #@ SLOTS QT CALLS

  def test_slot_gives_another_type(self) -> None:
    """A slot that gives what its hint does not say raises, and gives
    nothing where a signal calls it."""

    class Own(QObject):
      """An object with a slot that says one thing and gives another."""

      @Slot()
      def number(self) -> int:
        """Gives a text."""
        return 'no number'

    from cutienator.QtCore import qReturnArg
    own, sender = Own(), QTimer()
    with self.assertRaises(TypeError) as caught:
      QMetaObject.invokeMethod(own, 'number', qReturnArg(int))
    self.assertIn("gave 'no number', and its return hint says 'int'", str(
        caught.exception))
    sender.timeout.connect(own.number)
    sender.timeout.emit()

  def test_index_for_a_slot(self) -> None:
    """A slot Qt calls is handed the index of a row."""
    from cutienator.QtCore import QModelIndex, QStringListModel

    class Own(QObject):
      """An object with such a slot."""
      heard = None

      @Slot(QModelIndex)
      def take(self, index: Any) -> None:
        """Reads the row."""
        self.heard = index.data()

    own, model = Own(), QStringListModel(['a', 'b'])
    self.assertIs(
        QMetaObject.invokeMethod(own, 'take', model.index(1, 0)), True)
    self.assertEqual(own.heard, 'b')

  def test_slot_that_is_none(self) -> None:
    """Qt asks for a slot by the list and the place it is at: one that is
    not there is a fault of cutienator, and is raised; while an exception
    is kept, none is called."""

    class Own(QObject):
      """An object with one slot."""
      count = 0

      @Slot()
      def plain(self) -> None:
        """Counts."""
        self.count += 1

    own = Own()
    where, meta = own._addressAs('QObject'), Signal.__class_lists__[Own][0]
    room = (ctypes.c_void_p * 1)()
    call = Signal._callClassSlot
    args = ctypes.addressof(room)
    place = next(place for held, place in Signal.__slot_entries__
                 if held == meta)
    self.assertEqual(call(where, meta, place, args), 0)
    self.assertEqual(own.count, 1)
    with patch.object(ViewUgly, 'isTelling', return_value=True):
      #  A model tells a view only what the view has to know.
      self.assertEqual(call(where, meta, place, args), 0)
    self.assertEqual(own.count, 1)
    self.assertEqual(call(where, meta, 99, args), 1)
    with self.assertRaises(RuntimeError) as caught:
      own.objectName()
    self.assertIn('no slot of a program there', str(caught.exception))
    Rituals.keepException(ValueError('kept'))
    self.assertEqual(call(where, meta, place, args), 1)
    self.assertEqual(own.count, 1)
    with self.assertRaises(ValueError):
      own.objectName()

  #@ THE LIST OF A CLASS

  def test_class_with_no_list(self) -> None:
    """A class of a program whose list was refused raises the same again,
    or makes it of the first object; one never made is said so."""

    class Own(QObject):
      """An object with a signal."""
      told = Signal(int)

    held = Signal.__class_lists__[Own]
    refused = NotImplementedError('no list')
    try:
      Signal.__class_lists__[Own] = refused
      with self.assertRaises(NotImplementedError) as caught:
        Signal._findClassList(Own)
      self.assertIs(caught.exception, refused)
      own = Own()
      heard = []
      own.told.connect(heard.append)
      own.told.emit(5)
      self.assertEqual(heard, [5])
      del Signal.__class_lists__[Own]
      with self.assertRaises(RuntimeError) as caught:
        Own()
      self.assertIn('has no extra method list', str(caught.exception))
    finally:
      Signal.__class_lists__[Own] = held

    class Child(Own):
      """A class built on it."""
      more = Signal(str)

    both = Signal.__class_lists__[Own], Signal.__class_lists__[Child]
    try:
      Signal.__class_lists__[Own] = Signal.__class_lists__[Child] = refused
      child, heard = Child(), []
      child.told.connect(heard.append)
      child.more.connect(heard.append)
      child.told.emit(5)
      child.more.emit('a')
      self.assertEqual(heard, [5, 'a'])
    finally:
      Signal.__class_lists__[Own], Signal.__class_lists__[Child] = both

  def test_class_of_no_qt(self) -> None:
    """The list of Qt's class is that of the nearest class of Qt: a class
    built on none has none."""

    class Nothing:
      """No class of Qt."""

      @classmethod
      def _mainOrder(cls) -> tuple:
        """Itself."""
        return cls.__mro__

    with self.assertRaises(TypeError) as caught:
      Signal._findQtMethodList(Nothing)
    self.assertIn('Nothing is no cute class', str(caught.exception))

  def test_answers_of_a_sort_forgotten(self) -> None:
    """What C++ kept of the answers of the program while Qt sorted is
    forgotten once a slot has run."""
    here, told = threading.get_ident(), []

    class Own(QObject):
      """An object with a slot that sorted."""

      @Slot()
      def sort(self) -> None:
        """Has C++ keep something."""
        Rituals.__kept_orders__[here] = [lambda: told.append(1) or True]

    own = Own()
    where, meta = own._addressAs('QObject'), Signal.__class_lists__[Own][0]
    place = next(place for held, place in Signal.__slot_entries__
                 if held == meta)
    room = (ctypes.c_void_p * 1)()
    self.assertEqual(Signal._callClassSlot(
        where, meta, place, ctypes.addressof(room)), 0)
    self.assertEqual(told, [1])
    self.assertNotIn(here, Rituals.__kept_orders__)

  def test_enumerating_class_of_two_classes(self) -> None:
    """An enumerating class two classes of a program have is told of by the
    list of the one whose body it is written in, or where that is no QObject
    by that of the first class built on it."""
    from worktoy.keenum import Kee
    from cutienator.cute import CuteNum

    class Beside:
      """No QObject, with an enumerating class."""

      class Side(CuteNum):
        """Two sides."""
        Left = Kee[int](1)
        Right = Kee[int](2)

    class One(QObject, Beside):
      """A QObject with it."""

    class Two(QObject, Beside):
      """Another."""

    self.assertEqual(vars(Beside.Side)['__enumerating_list__'],
                     Signal.__class_lists__[One][0])
    for made in (One(), Two()):
      meta = made.metaObject()
      self.assertGreaterEqual(meta.indexOfEnumerator('Side'), 0)

    class First(QObject):
      """Writes it."""

      class Mode(CuteNum):
        """Two modes."""
        On = Kee[int](1)
        Off = Kee[int](2)

      mode = Property(Mode, lambda self: self.Mode.Off)

    class Second(QObject):
      """Uses it."""
      Mode = First.Mode
      mode = Property(First.Mode, lambda self: First.Mode.On)

    self.assertEqual(
        vars(First.Mode)['__enumerating_list__'],
        Signal.__class_lists__[First][0])
    for one, number in ((First(), 2), (Second(), 1)):
      self.assertEqual(
          getattr(one.property('mode').value(), 'value', one.property(
              'mode').value()), number)

  #@ BY NAME

  def test_connect_by_name(self) -> None:
    """'connectSlotsByName' finds the signals of children by the names of
    slots, warns of a slot it finds none for, and leaves alone a class with
    no such slots."""
    from cutienator.QtCore import qInstallMessageHandler
    from cutienator.QtWidgets import QPushButton, QWidget

    class Plain(QWidget):
      """A window with no such slot."""

    class Window(QWidget):
      """A window with four."""

      def __init__(self) -> None:
        """Has two children."""
        QWidget.__init__(self)
        self.heard = []
        for name in ('ok', 'no'):
          button = QPushButton(name, self)
          button.setObjectName(name)

      @Slot()
      def on_ok_clicked(self) -> None:
        """Hears one."""
        self.heard.append('ok')

      @Slot(int)
      def on_no_nosuch(self, given: int) -> None:
        """There is no such signal."""

      @Slot()
      def on_no_text(self) -> None:
        """That is a function."""

      @Slot()
      def on_short(self) -> None:
        """Names no object."""

    self.assertIs(Signal.connectByName(Plain()), False)
    window, texts = Window(), []
    before = qInstallMessageHandler(
        lambda kind, context, text: texts.append(text))
    try:
      self.assertIs(Signal.connectByName(window), True)
    finally:
      qInstallMessageHandler(before)
    window.findChild(QPushButton, 'ok').click()
    self.assertEqual(window.heard, ['ok'])
    self.assertEqual(sorted(texts), [
        'QMetaObject::connectSlotsByName: No matching signal for %s' % name
        for name in ('on_no_nosuch(qlonglong)', 'on_no_text()')])
