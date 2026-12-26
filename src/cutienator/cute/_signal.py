"""Signal is a signal of Qt on a cute class: one Qt declares, or one a
class of a program declares."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import collections
import ctypes
import inspect
import itertools
import re
import sys
import threading
import weakref
from types import FunctionType
from typing import TYPE_CHECKING

from worktoy.core import Object
from worktoy.core.sentinels import THIS
from worktoy.dispatch import Dispatcher
from worktoy.waitaminute import MissingVariable, TypeException

from ..occult import EndMark, IndexUgly, Rituals, Ugly, ViewUgly
from ._bytes_like import BytesLike
from ._plain_value import PlainValue
from ._property import Property
from ._slot import Slot
from ._cute_value import CuteValue
from ._cute_number import CuteNumber
from ._signal_overwrite import SignalOverwrite

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, List, Optional, Tuple

  Form = Tuple[type, ...]
  Reader = Callable[[int, int], Any]
  Lender = Callable[[int, List[Any]], Any]

#  The numbers QMetaType gives the types a signal hands over as numbers,
#  each with the type of C it is read as.
NUMBERS = {
    1: ctypes.c_bool,
    2: ctypes.c_int,
    3: ctypes.c_uint,
    4: ctypes.c_longlong,
    5: ctypes.c_ulonglong,
    6: ctypes.c_double,
    32: ctypes.c_long,
    33: ctypes.c_short,
    34: ctypes.c_byte,
    35: ctypes.c_ulong,
    36: ctypes.c_ushort,
    37: ctypes.c_ubyte,
    38: ctypes.c_float,
    40: ctypes.c_byte,
}
#  The type of C a sized whole number is handed over as, by the name
#  Qt's meta-types give it; see 'CuteNumber'.
SIZED = {
    'signed char': ctypes.c_byte,
    'uchar': ctypes.c_ubyte,
    'short': ctypes.c_short,
    'ushort': ctypes.c_ushort,
    'int': ctypes.c_int,
    'uint': ctypes.c_uint,
    'qlonglong': ctypes.c_longlong,
    'qulonglong': ctypes.c_ulonglong,
}
#  The type of C an enum of each size is read as.
ENUMS = {
    1: ctypes.c_byte,
    2: ctypes.c_short,
    4: ctypes.c_int,
    8: ctypes.c_longlong,
}
#  The same for an enum whose numbers have no sign, as the one byte of
#  'QCborStreamReader::Type', whose 'Array' is 128.
UNSIGNED_ENUMS = {
    1: ctypes.c_ubyte,
    2: ctypes.c_ushort,
    4: ctypes.c_uint,
    8: ctypes.c_ulonglong,
}
#  QMetaType's number of QString, of QObject *, and of void *.
QSTRING = 10
QOBJECT_STAR = 39
VOID_STAR = 31
QVARIANT = 41
#  QMetaType::User: the types built into Qt have the numbers below it.
USER_TYPE = 0x10000
#  The flags of QMetaType::TypeFlag telling an enum and a QObject *.
ENUMERATION = 0x10
#  QMetaType::IsUnsignedEnumeration: the numbers of the enum have no sign.
UNSIGNED_ENUMERATION = 0x100
POINTER_TO_QOBJECT = 0x8
#  QMetaType::IsPointer: a pointer to an object of a class that is no
#  QObject, as 'QListWidgetItem *'.
IS_POINTER = 0x800
#  The bit of Qt.ConnectionType.UniqueConnection, which Qt refuses for
#  a functor: Python sees to it itself; see '_connectMethod'.
UNIQUE_CONNECTION = 0x80
#  The number of Qt.ConnectionType.QueuedConnection, for which Qt copies what
#  a signal hands over; see '_connectMethod'.
QUEUED_CONNECTION = 2
#  The numbers of Qt.ConnectionType.AutoConnection, which Qt queues where
#  the receiver lives in another thread than the emission, and of
#  DirectConnection; and the bits of a type telling how Qt calls, beside
#  UniqueConnection and SingleShotConnection. See '_findWatched'.
AUTO_CONNECTION = 0
DIRECT_CONNECTION = 1
CALL_BITS = 0xf
#  'Qt::WA_StyledBackground'; see 'Signal._settleNamed'.
STYLED_BACKGROUND = 93
#  For each thread, the emissions going on now that carry the address of an
#  item, each with a mark of its begin; see 'Signal._beginCall'.
EMITTING = threading.local()
#  The words of 8 bytes that tell a QVariant, a QVariantList and a
#  QVariantMap from another, by the numbers Qt has for these types: the copy
#  a queued call has shares them; see 'Signal._watchedAt'.
CARRYING = {41: (0, 3), 9: (0, 1, 2), 8: (0,)}
#  The least and most whole number each type of C++ a signal of a
#  program hands a number as holds: 'qlonglong' for an int, 'int' for an
#  enum or flags of Qt, whose bits are taken with a sign or without.
LONG_RANGE = (-(1 << 63), (1 << 63) - 1)
ENUM_RANGE = (-(1 << 31), (1 << 32) - 1)
#  The least and most number of an 'int' of C++, and the most of a whole
#  number of 64 bits with no sign, which an enumerating class of a program
#  may have; see '_findEnumerating'.
INT_RANGE = (-(1 << 31), (1 << 31) - 1)
ULONG_MOST = (1 << 64) - 1
#  The names, without spaces, QMetaType gives QtRemoteObjects' pair
#  QRemoteObjectSourceLocation, 'QPair<QString,
#  QRemoteObjectSourceLocationInfo>': the name of the type itself, and
#  the name Qt's 'QT_DECL_METATYPE_EXTERN' registers it under. A signal
#  hands it to Python as a tuple (name, info); see '_makeReader'.
SOURCE_LOCATION = (
    'std::pair<QString,QRemoteObjectSourceLocationInfo>',
    'QRemoteObjectSourceLocation',
)


class Signal(Object):
  """
  A signal of Qt on a cute class. There are three kinds, all of this one
  class:

  - A signal Qt declares, as 'QAbstractButton.clicked'. The generated
    class names its signals in '__qt_signals__', and 'MetaCute' puts a
    'Signal' at each of those names around the function that emits it.
  - A signal a class of a program declares in its body:

      class Counter(QObject):
        changed = Signal(int)

    Each object of such a class gets the signals of its class added to
    the meta-object of its C++ object when it is made, so Qt knows them
    as its own: they connect, queue between threads and end with the
    object as every signal of Qt does.
  - A signal no class of Python knows, as one written in QML, read from
    its object: 'item.told.connect(f)'; see 'foundOn'.

  Read through the class, a 'Signal' is the declaration. Read through an
  object, it is a 'Signal' tied to that object, the same one at every
  read while one is held:

    button.clicked.connect(self.onClicked)
    counter.changed.emit(7)

  A tied 'Signal' holds its object, so a signal read through an object
  made for the read alone connects and disconnects in one line:

    QThread.currentThread().objectNameChanged.connect(self.onName)

  'connect' takes any function of Python, or the signal of another
  object, which it then emits, as PySide6 does, and gives the
  'QMetaObject.Connection' Qt made; 'disconnect' takes that, the
  function, or nothing for all; 'emit' emits. With
  'Qt.ConnectionType.UniqueConnection', a function connected to a form
  already is not connected to it again: 'connect' gives an empty
  connection where it connected no form anew, as Qt does. As in Qt,
  the function may take fewer arguments than the signal hands over,
  and gets the first ones. As in PySide6, a method of an object is held
  weakly: when the object goes, so does the connection. A method of a
  QObject of a class of Qt lasts as long as its C++ object, read anew
  through the cute object standing for it when the one it was read
  through is gone. Any other function is held for as long as the
  connection lasts. Qt ends the connection when the object that sends
  or the object of a method that receives goes; that receiving object,
  when it is a QObject, also decides the thread the function runs in,
  as in Qt.

  A cute function of overloads, as 'QTimer.start', is called in the
  longest form whose types take the first arguments the signal hands
  over, as Qt picks a slot: 'clicked(bool)' calls 'start()', not
  'start(int)', as bool is not int. 'connect' raises TypeError when no
  form takes them. A whole number handed to a form taking an enum of Qt
  is its member; a number no member has raises ValueError where Python
  was; a call 'setTimerType(99)' is refused too.

  A coroutine awaits a signal of an object, and goes on as it is emitted
  next, with what it hands over; see 'TiedSignal' and 'SignalWait':

    checked = await button.clicked

  What a function is handed
  ------------------------

  A value is a copy, which is the program's own. A QObject is the cute
  object standing for it. A few signals of Qt hand over an object for the
  function to change or to answer, as a 'QSqlRecord &' or a 'QAuthenticator
  *', and the function gets Qt's own:

    def fill(record: QSqlRecord) -> None:
      record.setValue('who', 'me')
      record.setGenerated('who', True)

    model.beforeInsert.connect(fill)
    page.newWindowRequested.connect(lambda asked: asked.openIn(other))

  Qt lends it for that call. Where the program keeps it, a value is the
  program's own copy from then on, as the 'QSqlRecord', and a QObject raises
  'RuntimeError' once Qt has removed it, as the request of a web page does.
  So does an event, as that of 'QPointingDevice.grabChanged', and one a
  signal of a program hands over, 'Signal(QKeyEvent)': it crosses by its
  address, and each function gets it for the call alone (his word of
  2026-12-20, the ledger's P161); an event the program made and emits
  stays its own. Nothing of that can wait for Qt's loop: 'connect' raises
  'ValueError' with 'Qt.ConnectionType.QueuedConnection', and Qt calls no
  method of an object that lives in another thread.

  A QObject a queued call is handed is noted as the signal is emitted, by
  a second connection Qt calls at once, and held until the call: the
  function gets that cute object, which raises 'RuntimeError' where Qt
  removed the object before the call, and is never read at an address Qt
  freed (the ledger's P104). So for 'QueuedConnection', and for
  'AutoConnection', which Qt queues where the receiver lives in another
  thread.

  Overloads
  ---------

  A signal Qt declares in several forms, as 'QCompleter.activated' with
  a 'QString' or a 'QModelIndex', emits the form whose types the
  arguments of 'emit' match, as overloads of a cute function pick one.
  'connect' connects the first form Qt declares, or, for a function with
  '@overload' records, the forms those name. As in PySide6, the types
  in brackets name one form, which 'connect', 'emit' and 'disconnect'
  then work on alone:

    completer.activated[QModelIndex].connect(self.onIndex)

  A form Qt makes of
  a default argument, as 'clicked()' of 'clicked(bool checked = false)',
  is the full form: the function takes what it can.

  A signal of a program declares its forms by its types,
  'Signal(int, str)', or, declared bare, by the records of the methods
  connected to it in the body of the class:

    class Thing(QObject):
      derp = Signal()

      @derp.connect
      @overload(int, int)
      def derpSlot(self, a: int, b: int) -> None: ...

      @derp.connect
      @overload(int)
      def derpSlot(self, a: int) -> None: ...

  Connected in the body of the class, a method is connected for every
  object of the class, when the object is made.

  The arguments of a signal declared by its types may be named, for QML,
  whose handler then reads them by name, as 'onTurned:
  console.log(number)':

    turned = Signal(int, str, arguments=['number', 'text'])

  A signal with no names hands QML its arguments all the same: '(number,
  text) => ...'. Its other forms, made by connected methods, have no
  names.

  The types a signal of a program takes: bool, int (as 'qlonglong'),
  float (as 'double'), str (as 'QString'), an enum or flags of Qt (as
  'int'), a QObject of any cute class (as 'QObject*', None for no
  object), an event of Qt (as 'const QKeyEvent*', lent for the call), a
  value class of Qt, as 'QPoint', and those of 'CuteValue'.
  'object' takes any object: what a QVariant holds, as a QPointF or a
  QColor, which reaches the slot as such (the ledger's P284), None, which
  crosses as an empty QVariant, and any other, as one of a class of Python,
  which crosses as itself, also through a queued connection (the ledger's
  P58; see 'CuteValue.carryOf'). A class of Python, 'Signal(Task)', takes
  its objects, and None, and hands them over so too (the ledger's P230). A
  number its type of C++ cannot hold raises OverflowError.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _makeLender(
      given: Any,
      method: Any,
      index: int,
      typeId: int,
  ) -> Optional[Lender]:
    """
    Gives the function giving an argument Qt lends a connected function for
    the call, or None for any other, which '_makeReader' reads:

    - one Qt passes by a plain reference, see '_findUntyped'. A QObject is
      the cute object standing for it, and Qt tells when it is gone. A value
      is C++'s own for the call, and the program's own copy after it.
    - one of '__lent_by_signals__', which Qt hands by its address for the
      call alone, as the 'QAuthenticator *' a name and a password are put
      into: a value, as above. A 'QString &' is a cute QString this way.
    - an event Qt hands by its address, as the 'const QPointerEvent *' of
      'QPointingDevice.grabChanged', or a signal of a program, as
      'Signal(QKeyEvent)' ('_parameterNameOf'). Nobody copies one: it is
      C++'s own for the call, and nobody's after it; one the program made
      and emitted stays its own.

    Parameters
    ----------

    given : Any
      The type of Python the form of the signal names there.

    method : Any
      The QMetaMethod of the signal.

    index : int
      The place of the argument.

    typeId : int
      What 'method.parameterType(index)' gives.

    Returns
    -------

    Optional[Lender]
      It takes the address Qt hands over at the place and the list
      'CuteMixin._settleSides' reads; see 'CuteMixin._cuteOfLent'.
    """
    from ..QtCore import QObject
    from ._cute_mixin import CuteMixin
    untyped = Signal._findUntyped(method, index, typeId)
    if untyped is None:
      flags = Signal._askMetaType(typeId)[0]
      if not flags & IS_POINTER or flags & POINTER_TO_QOBJECT:
        return None
    if given is type(None):
      given = Signal._findArgumentType(method, index)
    if given is str and untyped == 'QString&':
      #  A text the program puts its answer into, as the pass phrase of
      #  'QOpcUaKeyPair.passphraseNeeded': a 'str' cannot be changed, a cute
      #  QString can (2026-12-26, the ledger's P371).
      from ..QtCore import QString
      given = QString
    qtClass = getattr(given, '__qt_class__', None)
    if qtClass is None:
      if untyped is None:
        return None
      infoSpec = """A signal cannot hand Python a '%s' as the '%s' it is
      yet."""
      info = infoSpec % (getattr(given, '__name__', given), untyped)
      raise TypeError(' '.join(info.split()))
    how = 'address'
    if not issubclass(given, QObject):
      if qtClass in Signal.__lent_by_signals__:
        how = 'value'
      elif untyped is not None and untyped.endswith('&'):
        how = 'value'
      elif not CuteMixin._isEventClass(given) and untyped is None:
        return None
    if untyped is not None and untyped.endswith('&'):
      return lambda place, lentSides: CuteMixin._cuteOfLent(
          how, given, place, lentSides)
    return lambda place, lentSides: CuteMixin._cuteOfLent(
        how, given, ctypes.c_void_p.from_address(place).value, lentSides)

  @staticmethod
  def _findWatched(
      method: Any,
      types: Form,
      readers: Tuple[Optional[Reader], ...],
      typeValue: int,
      dying: bool,
  ) -> Tuple[Tuple[int, type], ...]:
    """
    Gives the places of a form where a signal hands a call Qt may queue
    a QObject, an item, an index, a list of these, or a QVariant, a list or
    a map that may have one inside, each with the cute class it is read as,
    the last with the number of its type as well; see '_watchQueued'. None
    where Qt calls the function at once,
    'DirectConnection', or waits for the call,
    'BlockingQueuedConnection'; none for 'destroyed', whose object goes
    anyway, nor where the function takes the address as an int, or Qt
    lends the object for the call.
    """
    from ..QtCore import QObject
    if dying or typeValue & CALL_BITS not in (
        AUTO_CONNECTION, QUEUED_CONNECTION):
      return ()
    out = []
    for index, given in enumerate(types):
      typeId = method.parameterType(index)
      if readers[index] is None or given is int or not typeId:
        continue
      flags = Signal._askMetaType(typeId)[0]
      if flags & POINTER_TO_QOBJECT or typeId == QOBJECT_STAR:
        if not (isinstance(given, type) and issubclass(given, QObject)):
          given = QObject
        out.append((index, given))
      elif Signal._tellsByAddress(given, typeId) or (
          Signal._namesModel(given)):
        out.append((index, given))
      elif typeId in CARRYING:
        out.append((index, (given, typeId)))
    return (*out,)

  @staticmethod
  def _namesModel(given: Any) -> bool:
    """Says whether an argument of a signal is a QModelIndex or a list of
    them, which have the bare address of a model, that Qt may have removed
    before a queued call comes. Written by hand on 2026-12-23 (the ledger's
    P227)."""
    from ..QtCore import QModelIndex
    return isinstance(given, type) and (
        given is QModelIndex
        or getattr(given, '__element_class__', None) is QModelIndex)

  @staticmethod
  def _tellsByAddress(given: Any, typeId: int) -> bool:
    """Says whether an argument of a signal is the address of an object that
    is no QObject, as an item, or a list of addresses: Qt may have removed
    what it names before a function connected to the signal is called."""
    if not isinstance(given, type):
      return False
    if getattr(given, '__element_crossing__', None) == 'address':
      return True
    return bool(typeId) and bool(
        Signal._askMetaType(typeId)[0] & IS_POINTER) and (
            Signal._isByAddress(given))

  @staticmethod
  def _argumentAt(args: int, index: int) -> int:
    """Gives the address of argument 'index' of the array of addresses
    Qt hands a slot."""
    size = ctypes.sizeof(ctypes.c_void_p)
    return ctypes.c_void_p.from_address(args + index * size).value

  @staticmethod
  def _countTaken(slot: Any, handed: int) -> int:
    """
    Gives how many of the arguments a signal hands over a function
    takes: all of them for a function taking any number, else as many
    as its parameters, at most what is handed over. For a cute function
    of overloads, the most that one of its forms takes.
    """
    dispatcher = Signal._findDispatcher(slot)
    if dispatcher is not None:
      counts = [len(sig.getRawTypes())
                for sig in BytesLike.getWrittenSigs(dispatcher)]
      fitting = [count for count in counts if count <= handed]
      return max(fitting) if fitting else handed
    try:
      parameters = Slot.readSignature(slot).parameters.values()
    except (TypeError, ValueError):
      return handed
    count = 0
    for parameter in parameters:
      if parameter.kind == parameter.VAR_POSITIONAL:
        return handed
      if parameter.kind in (parameter.POSITIONAL_ONLY,
                            parameter.POSITIONAL_OR_KEYWORD):
        count += 1
    return min(count, handed)

  @staticmethod
  def _typeFits(given: Any, taken: Any, loose: bool) -> bool:
    """
    Tells whether a function's parameter of the type 'taken' takes what
    a signal hands over as 'given'. As Qt's 'checkConnectArgs': the same
    type, or one built on it, and bool is not int, either way: a bool
    handed over is taken by a bool alone, and a parameter that is a bool
    takes a bool alone, though Python builds 'bool' on 'int'. Loose,
    also a whole number for a float, a sized number, an enum or flags of
    Qt, a QObject for a class built on it, as a signal whose
    meta-types alone name its types hands over any QObject as one, and
    'object', which may be any value, for every type.
    """
    from ..QtCore import QObject
    from ._cute_num import CuteNum
    from ._cute_flags import CuteFlags
    if taken is object or given is taken:
      return True
    if not (isinstance(given, type) and isinstance(taken, type)):
      return given == taken
    if given is bool or taken is bool:
      #  The two are the same type or they do not fit: worktoy takes no
      #  whole number for a bool, so a form chosen here would raise at
      #  each emission (the ledger's P69).
      return False
    if issubclass(given, taken):
      return True
    if not loose:
      return False
    if given is object:
      #  Any value, as a 'var' of QML: the function says at each call.
      return True
    if issubclass(given, int):
      return taken is float or issubclass(taken, (int, CuteNum, CuteFlags))
    return issubclass(given, QObject) and issubclass(taken, given)

  @staticmethod
  def _findSlotForms(slot: Any) -> Optional[List[Form]]:
    """Gives the forms a function connected to a signal may be called
    in, each as its types: those of a cute function of overloads, or
    those of the signal of an object it emits, the form in brackets
    alone for one read so, and what the meta-object says of one whose
    function names no types, as 'QTimer.timeout'. None for any other
    function, whose parameters '_countTaken' counts."""
    if isinstance(slot, Signal):
      target = slot._getTiedObject()
      if slot.__chosen_form__ is not None:
        methods = slot._findFormMethods(
            slot.__chosen_form__, slot._findMethods(target), target)
        return [slot._findTypes(method, target) for method in methods]
      emitting = slot.__emit_function__
      if emitting is None:
        forms = slot.getForms()
      elif isinstance(emitting, Dispatcher):
        forms = [(*sig.getRawTypes(),)
                 for sig in BytesLike.getWrittenSigs(emitting)]
      else:
        return [slot._findTypes(method, target)
                for method in slot._findMethods(target)]
      owner = slot.getFieldOwner() or type(target)
    else:
      dispatcher = Signal._findDispatcher(slot)
      if dispatcher is None:
        return None
      forms = [(*sig.getRawTypes(),)
               for sig in BytesLike.getWrittenSigs(dispatcher)]
      owner = type(getattr(slot, '__self__', None))
    return [(*(owner if each is THIS else each for each in form),)
            for form in forms]

  @staticmethod
  def _chooseForm(slot: Any, types: Form) -> Optional[Form]:
    """
    Gives the form of a cute function of overloads, or of a signal it
    emits, that a signal handing over 'types' calls, as Qt picks the
    slot of a name: the longest whose types take the first of those
    handed over, by '_typeFits'. A form taking only what Qt itself would
    take wins over a longer one taking a whole number as a float or an
    enum. None for a function of no overloads, which '_countTaken'
    counts.

    Raises
    ------

    TypeError
      No form of the function takes what the signal hands over.
    """
    forms = Signal._findSlotForms(slot)
    if forms is None:
      return None
    forms = sorted(forms, key=len, reverse=True)
    for loose in (False, True):
      for form in forms:
        if len(form) > len(types):
          continue
        if all(Signal._typeFits(given, taken, loose)
               for given, taken in zip(types, form)):
          return form
    infoSpec = """No form of '%s' takes what the signal hands over: %s.
    Its forms: %s.%s"""
    shown = ', '.join(getattr(t, '__name__', str(t)) for t in types)
    known = '; '.join('(%s)' % ', '.join(
        getattr(t, '__name__', str(t)) for t in form) for form in forms)
    name = getattr(slot, '__name__', repr(slot))
    crossing = bool in types or any(bool in form for form in forms)
    note = ' As in Qt, bool is not int.' if crossing else ''
    info = infoSpec % (name, shown or 'nothing', known, note)
    raise TypeError(' '.join(info.split()))

  @staticmethod
  def _findEmitted(slot: Any) -> Optional[Signal]:
    """Gives the signal of an object a function emits: the signal given,
    or the one whose 'emit' it is, as 'b.changed.emit', connected as
    the signal itself, as PySide6 connects it. None for any other
    function."""
    if isinstance(slot, Signal):
      return slot
    found = getattr(slot, '__self__', None)
    if not inspect.ismethod(slot) or not isinstance(found, Signal):
      return None
    if slot.__func__ is not Signal.emit or found.__tied_object__ is None:
      return None
    return found

  @staticmethod
  def _holdSlot(slot: Any) -> Callable[[], Any]:
    """Gives what gives the function back: weakly for a method of an
    object, as PySide6 holds one, else strongly. The 'emit' of the
    signal of an object as '_holdSignalSlot' holds it with no sender:
    the signal read through an object is made anew at a read when none
    is held, and the hold ends with the cute object of the signal."""
    emitted = Signal._findEmitted(slot)
    if emitted is not None:
      return Signal._holdSignalSlot(emitted, None)
    if inspect.ismethod(slot):
      held = weakref.WeakMethod(slot)
      return held
    return lambda: slot

  @staticmethod
  def _holdReceiverSlot(slot: Any, senderAddress: int) -> Callable[
      [], Any]:
    """
    Gives what gives the function of a connection back. A method of a
    QObject of a class of Qt, as 'QThread.currentThread().setObjectName',
    is held weakly, and when its cute object is gone, the method is read
    anew through the cute object standing for the same C++ object: that
    lives for as long as the connection, which Qt ends with it, as
    PySide6 keeps the method. Any other function as '_holdSlot' holds it.
    The sender's own method is held as '_holdSlot' holds it, as it may
    be called while the sender is being removed. The signal of an object
    is held as '_holdSignalSlot' holds it.
    """
    from ..QtCore import QObject
    if isinstance(slot, Signal):
      return Signal._holdSignalSlot(slot, senderAddress)
    receiver = getattr(slot, '__self__', None)
    if not inspect.ismethod(slot) or not isinstance(receiver, QObject):
      return Signal._holdSlot(slot)
    cuteClass = type(receiver)
    if '__qt_class__' not in vars(cuteClass):
      return Signal._holdSlot(slot)
    address = receiver._addressAs('QObject')
    if address == senderAddress:
      return Signal._holdSlot(slot)
    weak = weakref.WeakMethod(slot)
    function = slot.__func__

    def held() -> Any:
      """Gives the method, read anew when its cute object is gone."""
      found = weak()
      if found is not None:
        return found
      standing = cuteClass._cuteAt(address)
      return function.__get__(standing, type(standing))

    return held

  @staticmethod
  def _holdSignalSlot(
      target: Any,
      senderAddress: Optional[int],
  ) -> Callable[[], Any]:
    """
    Gives what gives the 'emit' of a signal of an object connected to
    another signal, as 'a.changed.connect(b.changed)', in the form read
    in brackets, if one was. The object is held weakly, as the object of
    a method is: a connection does not keep it. When its cute object is
    gone, the signal of an object of a class of Qt is read anew through
    the cute object standing for the same C++ object, as
    '_holdReceiverSlot' reads a method: Qt ends the connection with that
    C++ object, its context. That of any other object, or of the sender
    itself, is gone with it, and the connection ends. With no sender,
    'senderAddress' None, as the D-Bus receiver holds it through
    '_holdSlot', no connection of Qt ends with the C++ object, so the
    signal is gone with its cute object too: one read anew could stand
    at an address Qt has freed.
    """
    receiver = target._getTiedObject()
    name = target.getFieldName()
    chosen = target.__chosen_form__
    cuteClass = type(receiver)
    address = receiver._addressAs('QObject')
    standsAnew = senderAddress not in (None, address) and (
        '__qt_class__' in vars(cuteClass))
    weak = weakref.ref(receiver)

    def held() -> Any:
      """Gives the 'emit' of the signal, read anew when its cute object
      is gone, or None when the object is gone."""
      found = weak()
      if found is None:
        if not standsAnew:
          return None
        found = cuteClass._cuteAt(address)
      signal = getattr(found, name)
      if chosen is not None:
        signal = signal._makeTied(found, chosen)
      return signal.emit

    return held

  @staticmethod
  def _findIdentity(slot: Any) -> Any:
    """Gives what tells one function from another for 'disconnect': a
    method of an object by its object and function, which make a new
    method at each read; the 'emit' of the signal of an object, and the
    signal, by the object and the name of the signal; any other function
    weakly where it can be, which compares as the function does while it
    lives: the cute object of the sender may be all that holds it; see
    '_holdOnSender'."""
    emitted = Signal._findEmitted(slot)
    if emitted is not None:
      return 'Signal', id(emitted.__tied_object__), emitted.getFieldName()
    if inspect.ismethod(slot):
      return id(slot.__self__), slot.__func__
    try:
      return 'function', weakref.ref(slot)
    except TypeError:
      return 'function', slot

  @staticmethod
  def _findLinkIdentity(slot: Any) -> Any:
    """Gives what tells one function of a connection from another for
    'disconnect': a method of a QObject by the address of its C++
    object and its function, as any cute object standing for that C++
    object names the same method; the signal of an object by the
    address of its C++ object and its name; any other as
    '_findIdentity'. A method of a QObject Qt has removed has no
    connection left: it is told by its cute object, which no connection
    names."""
    from ..QtCore import QObject
    emitted = Signal._findEmitted(slot)
    if emitted is not None:
      receiver = emitted._getTiedObject()
      name = emitted.getFieldName()
      try:
        return 'Signal', receiver._addressAs('QObject'), name
      except RuntimeError:
        return Signal._findIdentity(emitted)
    receiver = getattr(slot, '__self__', None)
    if inspect.ismethod(slot) and isinstance(receiver, QObject):
      try:
        return 'QObject', receiver._addressAs('QObject'), slot.__func__
      except RuntimeError:
        pass
    return Signal._findIdentity(slot)

  @staticmethod
  def _readConnectionType(type_: Any) -> int:
    """
    Gives the number of a type of connection: a Qt.ConnectionType, or a
    join of its members by '|', with one way of calling at most, as
    'QueuedConnection | UniqueConnection'.

    Raises
    ------

    TypeException
      'type_' is no Qt.ConnectionType, nor a join of its members alone:
      a join of members of another enum, as 'Qt.TimerType', or a join by
      '&' or '^', would be read as another type of connection.

    ValueError
      The join names more than one way of calling, as
      'DirectConnection | QueuedConnection', which Qt would read as
      'BlockingQueuedConnection'.
    """
    from ..QtCore import Qt
    from ._cute_join import CuteJoin
    kind = Qt.ConnectionType
    if isinstance(type_, kind):
      return type_.value
    if not isinstance(type_, CuteJoin):
      raise TypeException('type_', type_, kind)
    members = [getattr(kind, name, None) for name in type_.getNames()]
    joined = 0
    for member in members:
      if not isinstance(member, kind):
        raise TypeException('type_', type_, kind)
      joined |= member.value
    if not members or joined != type_.value:
      raise TypeException('type_', type_, kind)
    #  'AutoConnection' is 0, and joins to the way joined with it.
    ways = sorted({member.name for member in members
                   if 0 < member.value < UNIQUE_CONNECTION})
    if len(ways) > 1:
      infoSpec = """A connection is made one way, not %s: Qt would read
      their join as another way."""
      info = infoSpec % ' and '.join(ways)
      raise ValueError(' '.join(info.split()))
    return type_.value

  @staticmethod
  def _findStanding(address: Optional[int]) -> Any:
    """Gives the cute object standing for a QObject Qt is removing, as
    'destroyed' hands it over, or None when there is none: no Ugly at
    the address, an Ugly whose cute object is gone, or one that was
    never given one, the two cases 'Ugly.getCuteSide' raises for.
    Nothing new is made around it, and nothing watches it: what is at
    the address is being removed."""
    if address is None:
      return None
    ugly = Ugly.__by_address__.get(address, None)
    if ugly is None:
      return None
    try:
      return ugly.getCuteSide()
    except (MissingVariable, RuntimeError):
      return None

  @staticmethod
  def _readFormsOf(slot: Any) -> List[Form]:
    """Gives the forms the '@overload' records of a function name, as
    the types of each, or nothing for a plain function."""
    found = getattr(slot, '_getSigFuncDict', None)
    if found is not None:
      return [(*sig.getRawTypes(),) for sig in found()]
    dispatcher = Signal._findDispatcher(slot)
    if dispatcher is None:
      return []
    return [(*sig.getRawTypes(),)
            for sig in BytesLike.getWrittenSigs(dispatcher)]

  @staticmethod
  def _findDispatcher(slot: Any) -> Optional[Dispatcher]:
    """Gives the cute function of overloads a function is, or is read
    from: a method of an object read through it is a plain function
    standing for the one in its class, found there by its name. None
    for any other function."""
    if isinstance(slot, Dispatcher):
      return slot
    if not inspect.ismethod(slot):
      return None
    found = inspect.getattr_static(
        type(slot.__self__), slot.__func__.__name__, None)
    return found if isinstance(found, Dispatcher) else None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables
  #  The function emitting a signal Qt declares; None for one of a
  #  program.
  __emit_function__ = None
  #  Whether a function of the class has the name of the signal and is called
  #  by it, as 'QWebSocket.error()'; see 'CalledSignal'.
  __is_called__ = False
  #  The forms of a signal of a program, each as its types.
  __signal_forms__ = None
  #  The names of the arguments of the form a signal of a program declares
  #  by its types, for QML; None where it names none.
  __argument_names__ = None
  #  The methods connected through a class, each as the class it was
  #  connected through, None for the body of the class the signal is
  #  declared in, and its name.
  __class_slots__ = None
  #  In a 'Signal' read through a class built on the one it is placed
  #  in: that class.
  __class_owner__ = None
  #  The 'Signal' tied to each object, made at a read when none is held,
  #  by the identity of the object, not by its equality: held weakly, so
  #  it goes when nothing reads it any more, and the object with it.
  __tied_signals__ = None
  #  In a 'Signal' tied to an object: the object, held for as long as
  #  the 'Signal' is, and the declaration it was read from.
  __tied_object__ = None
  __tied_declaration__ = None
  #  In a 'Signal' read with types in brackets, as 'activated[str]': the
  #  types, or the names of types of C++; None for all forms.
  __chosen_form__ = None
  #  Whether the signal is one no cute class declares, found by its name in
  #  the meta-object of an object, as one written in QML; and the
  #  declaration of each such name, made when it is first read: see
  #  'foundOn'.
  __found_by_name__ = False
  __found_declarations__ = dict()  # type: Dict[str, Signal]
  #  What each connection keeps, by the key Qt hands back with each
  #  call: the function, the readers of the arguments, how many it takes,
  #  the connection, what gives each argument Qt lends (see
  #  '_makeLender'), and, for a queued call of a QObject, what is noted
  #  or taken (see '_watchQueued').
  __signal_links__ = dict()  # type: Dict[int, list]

  #  The keys of the connections to 'layoutAboutToBeChanged' and
  #  'layoutChanged', which are not called for a change made while the
  #  signals were blocked; see 'ViewUgly' (the ledger's P248).
  __layout_keys__ = set()  # type: Set[int]
  #  What each 'connect' made, by the address of the C++ sender and the
  #  name of the signal, so that any cute object standing for the sender
  #  finds it: the function's identity, the connection, the method index of
  #  the form connected and the address of the object Qt has for its
  #  receiver, by the key of the connection; and the place of each key
  #  there. '_dropLink' lets go of both when Qt ends the connection.
  __sender_records__ = dict()  # type: Dict[Tuple[int, str], dict]
  #  The flags and the name of each type built into Qt a signal hands
  #  over, by its number; see '_askMetaType'.
  __known_types__ = dict()  # type: Dict[int, Tuple[int, str]]
  __record_places__ = dict()  # type: Dict[int, Tuple[int, str]]
  #  The keys of the connections whose function this class holds until
  #  the cute object of the sender is held by that of its parent, by the
  #  address of the sender; see 'senderHeld'.
  __loose_keys__ = dict()  # type: Dict[int, Set[int]]
  #  For each connection Qt may queue whose signal hands over a QObject,
  #  by its key: the cute objects noted as the signal was emitted, by the
  #  place and the address of each, in the order of the emissions; and
  #  the key and the connection of the direct connection noting them. See
  #  '_watchQueued' (the ledger's P104).
  __queued_records__ = dict()  # type: Dict[int, Dict[Any, Any]]
  __queued_watchers__ = dict()  # type: Dict[int, Tuple[int, Any]]
  #  The classes of Qt whose objects a signal hands by their address for the
  #  call alone, for the function to put its answer into; see '_makeLender'.
  __lent_by_signals__ = (
      'QAuthenticator', 'QSslPreSharedKeyAuthenticator',
      'QWebSocketCorsAuthenticator', 'QOpcUaErrorState', 'QString')
  __next_keys__ = itertools.count(1)
  #  The two functions of C every connection calls, made at the first.
  __call_function__ = None
  __drop_function__ = None
  #  The function of C Qt's call of a slot of a program comes to, made
  #  with the first extra method list holding one, and each such slot,
  #  by its list and place there: its name, form, and the readers of its
  #  arguments, made at its first call.
  __slot_call_function__ = None
  __slot_entries__ = dict()  # type: Dict[Tuple[int, int], list]
  #  The extra method list of each class of a program whose objects
  #  have signals of a program, made with the class, as its address,
  #  with the method index of each of those signals, by name and form;
  #  or the error the Qt of this machine gave; see 'settleClass'.
  __class_lists__ = weakref.WeakKeyDictionary()
  #  For each class built on QObject a property of a program holds, or QML
  #  makes objects of, the number and the name of the type of its address;
  #  see 'findObjectType'.
  __object_types__ = weakref.WeakKeyDictionary()
  #  Those of these classes whose list holds nothing but the name of the
  #  class; see 'settleClass'.
  __only_named__ = weakref.WeakSet()
  #  The extra method lists of a class built on QDBusInterface, one for
  #  each method list its objects tell Qt themselves, by the address of
  #  that list and the number of its methods: Qt removes the list of an
  #  interface with no name with the interface, and may make another at
  #  the same address. See 'settleObject' (the ledger's P131).
  __based_lists__ = weakref.WeakKeyDictionary()
  #  What an object of each class needs when it is made; see '_findPlan'.
  __class_plans__ = weakref.WeakKeyDictionary()

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getEmitFunction(self) -> Any:
    """Gives the function emitting a signal Qt declares, or None for a
    signal of a program."""
    return self.__emit_function__

  def isDeclaredByQt(self) -> bool:
    """Tells whether Qt declares the signal, as opposed to a class of a
    program."""
    return self.__emit_function__ is not None

  def getForms(self) -> List[Form]:
    """Gives the forms of a signal of a program, each as its types: the
    types it was declared with, else those of the '@overload' records
    of the methods connected in the body, else the one form taking
    nothing."""
    if self.__signal_forms__:
      return list(self.__signal_forms__)
    return [()]

  def getClassSlots(self, objectClass: Optional[type] = None) -> Tuple[
      str, ...]:
    """Gives the names of the methods connected through a class: those
    connected in the body of the class the signal is declared in, and,
    for an object of a class given, those connected through that class
    or one it is built on."""
    found = []  # type: List[str]
    for owner, name in self.__class_slots__ or ():
      if owner is None or (
          objectClass is not None and owner in objectClass.__mro__):
        if name not in found:
          found.append(name)
    return (*found,)

  def _getTiedObject(self) -> Any:
    """
    Gives the object a 'Signal' read through an object is tied to.

    Raises
    ------

    TypeError
      The 'Signal' was read through the class: it is the declaration,
      which has no object to connect or emit.
    """
    if self.__tied_object__ is None:
      infoSpec = """The signal '%s' was read through the class, where it
      is the declaration. Read it through an object to connect or emit
      it; in the body of a class, '@%s.connect' connects a method for
      every object."""
      name = self.getFieldName()
      info = infoSpec % (name, name)
      raise TypeError(' '.join(info.split()))
    return self.__tied_object__

  @classmethod
  def _getCallFunctions(cls) -> Tuple[Any, Any]:
    """Gives the two functions of C every connection calls: one for a
    call, with the key and Qt's arguments, and one for the end of the
    connection, with the key. Made once and held here, as C++ keeps
    only their addresses."""
    if cls.__call_function__ is None:
      callType = ctypes.CFUNCTYPE(None, ctypes.c_void_p, ctypes.c_void_p)
      dropType = ctypes.CFUNCTYPE(None, ctypes.c_void_p)
      type.__setattr__(cls, '__call_function__', callType(cls._callSlot))
      type.__setattr__(cls, '__drop_function__', dropType(cls._dropLink))
    return cls.__call_function__, cls.__drop_function__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setEmitFunction(self, function: Any) -> None:
    """
    Sets the function emitting a signal Qt declares: a cute function,
    of overloads or not, or the function standing at an eldritch
    signal, a signal Qt alone can emit in C++, as 'QTimer.timeout',
    which emits through Qt's meta-object; see 'emitThroughMeta'.
    'MetaCute' calls this when it puts the 'Signal' in place, and
    again when it builds that function anew, after a class one of its
    forms names is made.

    Raises
    ------

    TypeError
      What is given is no function.
    """
    if not isinstance(function, (Dispatcher, staticmethod, FunctionType)):
      infoSpec = """A signal of Qt emits through a cute function, not
      through '%s'."""
      info = infoSpec % type(function).__name__
      raise TypeError(' '.join(info.split()))
    self.__emit_function__ = function

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _callSlot(cls, key: int, args: int) -> None:
    """
    Calls the function of a connection, with the arguments Qt hands
    over, as many as it takes. A method whose object is gone ends the
    connection instead. Whatever is raised is kept by
    'Rituals.keepException', which raises it where Python was. While
    an exception is kept, no function is called: as rule 2 of
    'Rituals.keepException' says, Qt asks no further Python function
    then. A function connected to 'aboutToQuit' that called a ritual
    would else meet the kept exception, keep it again, and so stop the
    loop and have Qt emit 'aboutToQuit' again, over and over. What was
    noted for a queued call is taken all the same, so that each call
    takes what was noted for it; see '_watchQueued'.
    """
    try:
      link = cls.__signal_links__.get(key, None)
      if link is None:
        return
      if key in cls.__layout_keys__ and ViewUgly.isTelling():
        #  A change the program made while the signals were blocked: the
        #  views alone are told of it (the ledger's P248).
        return
      watch = link[5]
      if len(link) > 6:
        cls._beginCall(key, args, link[6])
      if watch is not None and watch[0] == 'notes':
        cls._noteQueued(key, watch[1], watch[2], args)
        return
      noted = None
      if watch is not None:
        noted = cls._takeNoted(key, watch[1], args)
      if Rituals.hasKeptException():
        return
      slot, readers, count, connection, lenders = link[:5]
      function = slot()
      if function is None:
        if connection is not None:
          from ..QtCore import QObject
          QObject.disconnect(connection)
          cls._endWatch(key)
        return
      if noted:
        readers = (*(cls._giving(noted[index]) if index in noted
                     else read for index, read in enumerate(readers)),)
      if lenders:
        cls._callLent(function, readers[:count], args, lenders)
        return
      values = [read(args, index + 1)
                for index, read in enumerate(readers[:count])]
      function(*values)
    except BaseException as exception:
      Rituals.keepException(exception)
    finally:
      if Rituals.__kept_orders__:
        #  The program may have changed how it sorts (the ledger's P227).
        Rituals.forgetOrders()

  @classmethod
  def _beginCall(
      cls, key: int, args: int, emitting: Tuple[int, int]) -> None:
    """
    Notes that a function connected to a signal is called that carries the
    address of an item: Qt calls one after the other with the very same
    arguments, and the first may have had Qt remove what the second is told
    of. The first of an emission makes a mark, and '_pointedAt' asks it. A
    function called before with the same arguments, or connected since, says
    that this is another emission. Written by hand on 2026-12-23 (the
    ledger's P227).

    Parameters
    ----------

    key : int
      The key of the connection.

    args : int
      Where the arguments are.

    emitting : Tuple[int, int]
      The address of the sender and the number of the signal.
    """
    known = vars(EMITTING).setdefault('calls', dict())
    held = known.get((args, *emitting), None)
    if held is None or key in held[1] or key > held[2]:
      #  Of those before only the ones this is made in go on: their arguments
      #  lie above these on the stack.
      for each in [each for each in known if each[0] <= args]:
        del known[each]
      held = (EndMark(), set(), next(Signal.__next_keys__))
      known[(args, *emitting)] = held
    held[1].add(key)
    EMITTING.mark = held[0]

  @staticmethod
  def _pointedAt(given: type, address: Optional[int]) -> Any:
    """Gives the cute object of an item a signal carries the address of. One
    an earlier function had Qt remove stands for nothing any more, and says
    so; see '_beginCall'."""
    if not address:
      return None
    mark = vars(EMITTING).get('mark', None)
    if mark is not None and mark.isGone(address):
      return given._cuteGoing(address)
    return given._cuteAt(address)

  @classmethod
  def _callLent(
      cls,
      function: Callable,
      readers: Tuple[Optional[Reader], ...],
      args: int,
      lenders: Dict[Any, Any],
  ) -> Any:
    """
    Calls a function with arguments of which Qt lends some for this call:
    see '_makeLender'. What the program keeps of them is settled as the
    function has returned or raised, before C++ goes on; see
    'CuteMixin._settleSides'.

    Parameters
    ----------

    function : Callable
      The function of the connection.

    readers : Tuple[Optional[Reader], ...]
      What reads each argument the function takes, None for one Qt lends.

    args : int
      The address of the array of addresses Qt hands over.

    lenders : Dict[Any, Any]
      What gives each argument Qt lends, by its place, and the name of the
      signal or slot under None.

    Returns
    -------

    Any
      What the function gave, for a slot Qt asks an answer of.
    """
    from ._cute_mixin import CuteMixin
    lentSides = []  # type: List[Any]

    def run() -> Any:
      """Holds the arguments no longer than the call."""
      return function(*(
          lenders[index](cls._argumentAt(args, index + 1), lentSides)
          if read is None else read(args, index + 1)
          for index, read in enumerate(readers)))

    try:
      return run()
    finally:
      CuteMixin._settleSides(lenders[None], lentSides)

  @classmethod
  def _dropLink(cls, key: int) -> None:
    """Lets go of what a connection kept, when Qt ends it: also what was
    noted for its queued calls, of which Qt makes none any more. The
    direct connection noting them ends at its next call; see
    '_noteQueued'."""
    link = cls.__signal_links__.pop(key, None)
    cls.__queued_records__.pop(key, None)
    cls.__queued_watchers__.pop(key, None)
    place = cls.__record_places__.get(key, None)
    if place is not None:
      loose = cls.__loose_keys__.get(place[0], None)
      if loose is not None:
        loose.discard(key)
        if not loose:
          del cls.__loose_keys__[place[0]]
    if link is not None:
      weak = getattr(link[0], '__held_on__', None)
      found = None if weak is None else weak()
      if found is not None:
        vars(found)['__held_slots__'].pop(key, None)
    cls._dropRecord(key)

  @classmethod
  def _watchQueued(
      cls,
      senderAddress: int,
      method: Any,
      context: Any,
      key: int,
      watched: Tuple[Tuple[int, type], ...],
  ) -> None:
    """
    Connects, before the connection of 'key', which Qt may queue, a
    direct one to the same form of the signal. At each emission it notes
    the cute object of each QObject handed over at the places 'watched'
    names, while the object is surely there; see '_noteQueued'. The
    queued call takes them in the same order ('_takeNoted'): a cute
    object Qt watches raises 'RuntimeError' once Qt has removed its
    object, where reading the address Qt queued would read memory Qt
    freed, and end the program (the ledger's P104, his word of
    2026-12-20). A noted object is held until its call, as a call of
    Python holds what it is handed.

    Raises
    ------

    RuntimeError
      Qt refused the connection. Nothing is noted then.
    """
    from ..QtCore import QMetaObject
    noteKey = next(Signal.__next_keys__)
    cls.__queued_records__[key] = dict()
    link = [Signal._noFunction, (), 0, None, {}, ('notes', key, watched),
            (senderAddress, method.methodIndex())]
    cls.__signal_links__[noteKey] = link
    call, drop = cls._getCallFunctions()
    address = Rituals.callFrom(
        'QtCore', 'ritual_cute_connect_slot', senderAddress,
        method.methodIndex(), context._addressAs('QObject'),
        ctypes.cast(call, ctypes.c_void_p).value,
        ctypes.cast(drop, ctypes.c_void_p).value, noteKey,
        DIRECT_CONNECTION)
    connection = QMetaObject.Connection._cuteOwning(address)
    if not Rituals.callFrom(
        'QtCore', 'ritual_cute_connection_made', address):
      cls.__queued_records__.pop(key, None)
      cls._dropLink(noteKey)
      infoSpec = """Qt refused the direct connection noting what the
      queued calls of method %d of the sender at %s are handed."""
      info = infoSpec % (method.methodIndex(), hex(senderAddress))
      raise RuntimeError(' '.join(info.split()))
    link[3] = connection
    cls.__queued_watchers__[key] = (noteKey, connection)

  @staticmethod
  def _noFunction() -> None:
    """Stands at the function of a direct connection noting what queued
    calls are handed, which calls none; see '_watchQueued'."""
    return None

  @classmethod
  def _noteQueued(
      cls,
      noteKey: int,
      key: int,
      watched: Tuple[Tuple[int, type], ...],
      args: int,
  ) -> None:
    """
    Notes, as a signal is emitted, the cute object of each QObject it
    hands a queued call of the connection of 'key'; see '_watchQueued'.
    While an exception is kept no ritual may run: only a cute object
    standing for the object already is noted, and None for the others,
    whose call reads Qt's address as before. Where the connection of
    'key' is over, this one ends itself.
    """
    from ..QtCore import QMetaType
    records = cls.__queued_records__.get(key, None)
    kept = Rituals.hasKeptException()
    if records is None:
      link = cls.__signal_links__.get(noteKey, None)
      if link is not None and link[3] is not None and not kept:
        from ..QtCore import QObject
        QObject.disconnect(link[3])
      return
    for index, objectClass in watched:
      address = cls._watchedAt(objectClass, args, index)
      if not address:
        continue
      if kept:
        found = None
        if not isinstance(address, tuple):
          found = Ugly.sideAt(address)
      elif isinstance(address, tuple):
        #  What it is itself, which guards what is in it from now on.
        read = objectClass
        if not isinstance(read, tuple):
          read = objectClass, QMetaType.fromType(objectClass).id()
        found = cls._makeReader(*read)(args, index + 1)
      else:
        found = cls._pointedAt(objectClass, address)
      records.setdefault((index, address), collections.deque()).append(
          found)

  @classmethod
  def _watchedAt(cls, objectClass: type, args: int, index: int) -> Any:
    """Gives what tells an argument of a queued call from those of others:
    the address of an object, None for none, the addresses in a list, or the
    words of an index, a QVariant, a list of values or a map."""
    place = cls._argumentAt(args, index + 1)
    if isinstance(objectClass, tuple):
      return (*(ctypes.c_int64.from_address(place + 8 * word).value
                for word in CARRYING[objectClass[1]]),)
    if cls._namesModel(objectClass):
      #  Of a list where its elements are and how many.
      return (*(ctypes.c_int64 * 3).from_address(place),)
    if getattr(objectClass, '__element_crossing__', None) != 'address':
      return ctypes.c_void_p.from_address(place).value
    kind = objectClass._getMadeSpecialization()
    partName, rituals = kind._getPartName(), kind.__list_rituals__
    return (*(
        Rituals.callFrom(partName, rituals['at'], place, k)
        for k in range(Rituals.callFrom(partName, rituals['size'], place))),)

  @classmethod
  def _takeNoted(
      cls,
      key: int,
      watched: Tuple[Tuple[int, type], ...],
      args: int,
  ) -> Dict[int, Any]:
    """
    Takes, for a call of the connection of 'key', the cute object noted
    for each QObject Qt hands it, by its place; see '_watchQueued'. One
    noted as None (see '_noteQueued'), or none noted at all, is left out:
    its reader reads Qt's address as before.
    """
    records = cls.__queued_records__.get(key, None)
    taken = dict()  # type: Dict[int, Any]
    if not records:
      return taken
    for index, objectClass in watched:
      address = cls._watchedAt(objectClass, args, index)
      queue = records.get((index, address), None) if address else None
      if not queue:
        continue
      found = queue.popleft()
      if not queue:
        del records[(index, address)]
      if found is not None:
        taken[index] = found
    return taken

  @classmethod
  def _endWatch(cls, key: int) -> None:
    """Ends the direct connection noting what the queued calls of the
    connection of 'key' are handed, as that connection ends; what was
    noted stays for the calls Qt still makes. See '_watchQueued'."""
    watcher = cls.__queued_watchers__.pop(key, None)
    if watcher is not None:
      from ..QtCore import QObject
      QObject.disconnect(watcher[1])

  @staticmethod
  def _giving(value: Any) -> Reader:
    """Gives a reader giving what was noted for a queued call, in the
    place of one reading Qt's address; see '_takeNoted'."""
    return lambda args, index: value

  @staticmethod
  def _holdsStrongly(slot: Any) -> bool:
    """Says whether a connection holds its function strongly: one that
    is neither a method nor a signal, as a lambda; see '_holdSlot'."""
    if isinstance(slot, Signal) or inspect.ismethod(slot):
      return False
    return True

  @classmethod
  def _holdOnSender(
      cls, sender: Any, key: int, slot: Any, held: Any) -> Any:
    """
    Gives what gives the function of a connection back. Where the cute
    object of the parent of the sender holds the sender's, as a button's
    is held by its window's, or those of the QObjects using it, as a
    model's by its views', the cute object of the sender holds the
    function: Python's collector then sees the circle of a lambda that
    names the window, and takes the window once nothing else holds it,
    the lambda with it. Any other sender leaves it as 'held' has it, held
    by this class until Qt ends the connection, or until the sender is
    held so; see 'senderHeld' and 'Ugly.isHeldBySides'. A sender held so
    no more hands them back; see 'senderLoose'.
    """
    if not sender.uglySide.isHeldBySides():
      address = sender._addressAs('QObject')
      cls.__loose_keys__.setdefault(address, set()).add(key)
      return held
    slots = vars(sender).get('__held_slots__', None)
    if slots is None:
      slots = dict()
      object.__setattr__(sender, '__held_slots__', slots)
    slots[key] = slot
    weak = weakref.ref(sender)

    def heldBySender() -> Any:
      """Gives the function, or None where the cute object of the
      sender is gone, with the circle it was in."""
      found = weak()
      if found is None:
        return None
      return vars(found)['__held_slots__'].get(key, None)

    heldBySender.__held_on__ = weak
    return heldBySender

  @classmethod
  def senderHeld(cls, address: int, sender: Any) -> None:
    """The cute object of the parent of a sender, or those of the
    QObjects using it, hold the sender's from here on: the functions this
    class held of its connections are held by the sender's; see
    '_holdOnSender'. 'Ugly' calls this."""
    keys = cls.__loose_keys__.pop(address, None)
    for key in keys or ():
      link = cls.__signal_links__.get(key, None)
      slot = None if link is None else link[0]()
      if slot is not None:
        link[0] = cls._holdOnSender(sender, key, slot, link[0])

  @classmethod
  def senderLoose(cls, address: int, sender: Any) -> None:
    """The cute object of a sender is held by that of its parent, or by
    those of the QObjects using it, no more: the functions of its
    connections it held are held by this class again, until Qt ends each
    connection, or the sender is held so anew, so that a lambda on its
    'destroyed' runs where the program lets go of it; see 'senderHeld'.
    'Ugly' calls this."""
    slots = vars(sender).get('__held_slots__', None)
    if not slots:
      return
    for key, slot in list(slots.items()):
      link = cls.__signal_links__.get(key, None)
      if link is not None:
        link[0] = cls._holdSlot(slot)
        cls.__loose_keys__.setdefault(address, set()).add(key)
    slots.clear()

  @classmethod
  def _dropRecord(cls, key: int) -> None:
    """Lets go of the record 'disconnect' finds a connection by."""
    cls.__layout_keys__.discard(key)
    place = cls.__record_places__.pop(key, None)
    if place is None:
      return
    records = cls.__sender_records__.get(place, None)
    if records is None:
      return
    records.pop(key, None)
    if not records:
      del cls.__sender_records__[place]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __get__(self, instance: Any, owner: type) -> Any:
    """
    Read through the class the signal is placed in, the declaration;
    through an object, the 'Signal' tied to it, see '__instance_get__';
    through a class built on the one it is placed in, a 'Signal' tied
    to that class, whose 'connect' connects a method for the objects of
    that class and of those built on it alone.
    """
    if instance is not None or owner is self.getFieldOwner():
      return super().__get__(instance, owner)
    view = Signal()
    view.__emit_function__ = self.__emit_function__
    view.__signal_forms__ = self.__signal_forms__
    view.__field_name__ = self.getFieldName()
    view.__field_owner__ = self.getFieldOwner()
    view.__class_owner__ = owner
    view.__tied_declaration__ = self
    return view

  def __instance_get__(self, instance: Any, owner: type, **kwargs) -> Any:
    """Gives the 'Signal' tied to the object read through, the same one
    at each read while one is held. It holds the object, and is found
    by the identity of the object, whatever its '__eq__' says."""
    if self.__tied_signals__ is None:
      self.__tied_signals__ = weakref.WeakValueDictionary()
    tied = self.__tied_signals__.get(id(instance), None)
    if tied is None or tied.__tied_object__ is not instance:
      tied = self._makeTied(instance, None)
      self.__tied_signals__[id(instance)] = tied
    return tied

  def __instance_set__(self, instance: Any, value: Any, **kwargs) -> Any:
    """Refuses 'button.clicked = f' and 'self.finished = False': says that
    the name is a signal's; see 'SignalOverwrite'."""
    raise SignalOverwrite(instance, self, value)

  def __getitem__(self, types: Any) -> Signal:
    """
    Gives the signal of the object in one of its forms, named by its
    types in brackets, as PySide6 reads 'completer.activated[QModelIndex]':
    a type, several in a tuple, or the name of a type of C++ as Qt
    writes it, as 'activated["QString"]'. Its 'connect' connects that
    form alone, its 'emit' emits it, and its 'disconnect' ends the
    connections of that form alone.

    Raises
    ------

    TypeError
      The 'Signal' was read through the class; see '_getTiedObject'.

    KeyError
      The signal has no form of those types.
    """
    sender = self._getTiedObject()
    form = types if isinstance(types, tuple) else (types,)
    methods = self._findMethods(sender)
    if not self._findFormMethods(form, methods, sender):
      infoSpec = """The signal '%s' has no form of (%s). Its forms: %s."""
      shown = ', '.join(getattr(t, '__name__', str(t)) for t in form)
      known = '; '.join(bytes(method.methodSignature()).decode()
                        for method in methods)
      info = infoSpec % (self.getFieldName(), shown, known)
      raise KeyError(' '.join(info.split()))
    return self._makeTied(sender, form)

  def _makeTied(self, instance: Any, chosen: Optional[Form]) -> Signal:
    """Gives a new 'Signal' tied to an object, of the declaration this
    is or was read from, in the form chosen, or None for all."""
    from ._called_signal import CalledSignal
    from ._tied_signal import TiedSignal
    tied = CalledSignal() if self.__is_called__ else TiedSignal()
    tied.__emit_function__ = self.__emit_function__
    tied.__signal_forms__ = self.__signal_forms__
    tied.__field_name__ = self.getFieldName()
    tied.__field_owner__ = self.getFieldOwner()
    tied.__tied_object__ = instance
    tied.__tied_declaration__ = self.__tied_declaration__ or self
    tied.__chosen_form__ = chosen
    tied.__found_by_name__ = self.__found_by_name__
    return tied

  @classmethod
  def foundOn(cls, sender: Any, name: str) -> Signal:
    """
    Gives the signal of an object no cute class declares, as one written
    in QML: 'item.told'. It is a Signal as any other, tied to the object.
    Its types are those Qt's meta-object says, handed over as Python has
    them, see 'NamedCall.typesOf', and it is emitted by its name, each
    argument made what the signal takes.

    Parameters
    ----------

    sender : Any
      The object, whose meta-object has the signal.

    name : str
      The name of the signal.
    """
    from ..QtCore import QObject
    declared = cls.__found_declarations__.get(name, None)
    if declared is None:
      def emitNamed(self: Any, *args: Any) -> None:
        """Emits the signal."""
        from ._named_call import NamedCall
        NamedCall.emitOn(self, name, args)

      made = Signal()
      made.__emit_function__ = emitNamed
      made.__field_name__ = name
      made.__field_owner__ = QObject
      made.__found_by_name__ = True
      declared = cls.__found_declarations__.setdefault(name, made)
    return declared.__instance_get__(sender, type(sender))

  def __repr__(self) -> str:
    """Says which signal it is, and of what."""
    owner = self.getFieldOwner()
    where = owner.__name__ if owner is not None else '?'
    if self.__tied_object__ is None:
      return '<Signal %s.%s>' % (where, self.getFieldName())
    return '<Signal %s.%s of %r>' % (
        where, self.getFieldName(), self.__tied_object__)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, *types: type,
               arguments: Optional[List[str]] = None) -> None:
    """
    A signal a class of a program declares, with the types it hands
    over, or bare: see the class.

    Parameters
    ----------

    types : type
      The types the signal hands over, in their order.

    arguments : Optional[List[str]]
      The names of the arguments, one for each type, for QML, which reads
      them by name in a handler, as 'onTurned: console.log(number)'.
      Written by hand on 2026-12-19 (the ledger's P130), on his word of
      that day; None names none.

    Raises
    ------

    TypeError
      One of the types is not a class, or 'arguments' is no list of
      texts.

    ValueError
      'arguments' names more or fewer arguments than there are types, or
      a name is none JavaScript takes, or names one twice.
    """
    super().__init__(*types)
    for given in types:
      if not isinstance(given, type) and CuteValue.findKind(given) is None:
        infoSpec = """A signal is declared with the types it hands over,
        as 'Signal(int, str)', not with '%r'."""
        raise TypeError(' '.join((infoSpec % (given,)).split()))
    self.__signal_forms__ = [(*types,)] if types else []
    self.__class_slots__ = []
    if arguments is None:
      return
    if not isinstance(arguments, (list, tuple)) or not all(
        isinstance(name, str) for name in arguments):
      infoSpec = """The names of the arguments of a signal are a list of
      texts, as 'arguments=['number']', not %r."""
      raise TypeError(' '.join((infoSpec % (arguments,)).split()))
    if len(arguments) != len(types):
      infoSpec = """A signal handing over %d arguments names %d: give
      one name for each type."""
      info = infoSpec % (len(types), len(arguments))
      raise ValueError(' '.join(info.split()))
    for name in arguments:
      if not name.isidentifier() or not name.isascii():
        infoSpec = """An argument of a signal is named as JavaScript
        names a parameter, of letters, digits and '_', not %r."""
        raise ValueError(' '.join((infoSpec % name).split()))
    if len(set(arguments)) != len(arguments):
      raise ValueError('An argument of a signal is named twice: %r.'
                       % (arguments,))
    self.__argument_names__ = (*arguments,)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _findMethods(self, sender: Any) -> List[Any]:
    """
    Gives the methods of the sender's meta-object that are the forms of
    this signal, in the order Qt declares them, each a QMetaMethod. A
    form Qt makes of a default argument is left out: its connections
    get the full form's arguments. A signal that a class declares although
    one it is built on has it, as QScatterSeries does 'colorChanged', is
    the one declared last, which is what C++ connects to and what 'emit'
    emits (2026-12-25, the ledger's P316). Where it takes other arguments
    there, both are forms, those of the nearest class first; see
    '_orderByClass'.

    Raises
    ------

    LookupError
      The sender's meta-object has no such signal.
    """
    meta = sender.metaObject()
    if not self.isDeclaredByQt():
      indexes = Signal._indexesOf(sender)
      found = [meta.method(indexes[key]) for key in sorted(indexes)
               if key[0] == self.getFieldName()]
    else:
      name = self.getFieldName().encode()
      found = [meta.method(index) for index in self._askIndexes(meta, name)]
      if len(found) > 1:
        last = {bytes(method.methodSignature()): at
                for at, method in enumerate(found)}
        found = [found[at] for at in sorted(last.values())]
        found = self._orderByClass(meta, found)
    if not found:
      infoSpec = """The meta-object of %r has no signal '%s'."""
      info = infoSpec % (sender, self.getFieldName())
      raise LookupError(' '.join(info.split()))
    return found

  @staticmethod
  def _orderByClass(meta: Any, methods: List[Any]) -> List[Any]:
    """
    Gives the signals of a name with those of the nearest class first, as
    'QDesignerIntegrationInterface::objectNameChanged' before that of
    QObject: in C++ it hides the other one, and is what a program that says
    no form connects to. By hand on 2026-12-26 (the ledger's P338).

    Parameters
    ----------

    meta : Any
      The cute QMetaObject of the sender.

    methods : List[Any]
      The signals, each a QMetaMethod.
    """
    out, left = [], methods  # type: List[Any], List[Any]
    while left:
      first = meta.methodOffset()
      out.extend(each for each in left if each.methodIndex() >= first)
      left = [each for each in left if each.methodIndex() < first]
      if left:
        meta = meta.superClass()
    return out

  @staticmethod
  def _askIndexes(meta: Any, name: bytes, room: int = 8) -> List[int]:
    """
    Gives the numbers of the signals of a name in a meta-object, in the
    order Qt declares them, without those Qt makes of a default argument.
    C++ goes over the methods: asked one by one from here, they took three
    quarters of the time of a 'connect' (the ledger's P124).

    Parameters
    ----------

    meta : Any
      The cute QMetaObject.

    name : bytes
      The name of the signal.

    room : int
      How many numbers C++ may write. Where there are more it is asked
      again with room for all.
    """
    numbers = (ctypes.c_int * room)()
    found = meta.uglySide.call(
        'ritual_cute_meta_object_signals_named', name,
        ctypes.addressof(numbers), room)
    if found > room:
      return Signal._askIndexes(meta, name, found)
    return numbers[:found]

  def _findTypes(self, method: Any, sender: Any) -> Form:
    """Gives the types of Python a form of the signal hands over: for a
    signal of Qt, those of the first form of its emitting function
    whose types the meta-types of the method may be, by
    '_typeFitsMeta', else of the first taking as many, else, when it
    names none, those its meta-types say; for a signal of a program,
    the form declared at the method's number. See '_findMethodForms'."""
    return self._findMethodForms(method, sender)[0]

  def _findMethodForms(self, method: Any, sender: Any) -> List[Form]:
    """Gives the forms of the signal a method of the sender's meta-object
    may be, each as its types of Python, the one '_findTypes' gives
    first: for a signal of Qt, those of its emitting function taking as
    many arguments whose types the meta-types of the method may be, by
    '_typeFitsMeta', else all those taking as many, else, when it names
    none, the one its meta-types say; for a signal of a program, the
    form declared at the method's number."""
    if self.__found_by_name__:
      from ._named_call import NamedCall
      return [NamedCall.typesOf(method)]
    count = method.parameterCount()
    emitting = self.__emit_function__
    owner = self.getFieldOwner() or type(sender)
    if emitting is None:
      forms = self.getForms()
      number = self._findNumber(method, sender)
      if number is not None and number < len(forms):
        forms = [forms[number]]
    elif isinstance(emitting, Dispatcher):
      forms = [(*sig.getRawTypes(),)
               for sig in BytesLike.getWrittenSigs(emitting)]
    else:
      forms = []
    taking = [(*(self._findTaken(each, owner, method, index)
                 for index, each in enumerate(form)),)
              for form in forms if len(form) == count]
    #  A form naming no object ('None') says the least of what is handed.
    taking.sort(key=lambda form: sum(each is type(None) for each in form))
    if len(taking) > 1:
      fitting = [form for form in taking if all(
          self._typeFitsMeta(given, method.parameterType(index))
          for index, given in enumerate(form))]
      if fitting:
        return fitting
    if taking:
      return taking
    return [(*(self._findArgumentType(method, index)
               for index in range(count)),)]

  @staticmethod
  def _findUntyped(method: Any, index: int, typeId: int) -> Optional[str]:
    """
    Gives how C++ writes an argument of a signal Qt has no meta-type of,
    whose number is 0: a plain reference, for the function connected to
    change or to answer, as the 'QSqlRecord&' of
    'QSqlTableModel.beforeInsert', or the address of an object of a class
    Qt's header only names, as the 'QAuthenticator*' of
    'QAbstractSocket.proxyAuthenticationRequired'. None for every other
    argument.

    Parameters
    ----------

    method : Any
      The QMetaMethod of the signal.

    index : int
      The place of the argument.

    typeId : int
      What 'method.parameterType(index)' gives.
    """
    if typeId:
      return None
    name = method.parameterTypeName(index).data().decode()
    if name.startswith('const '):
      name = name[len('const '):]
    name = name.replace(' ', '')
    if name[-1:] not in ('&', '*') or name[-2:] in ('&&', '**', '*&'):
      return None
    return name

  @staticmethod
  def _findArgumentType(method: Any, index: int) -> type:
    """Gives the type of Python an argument of a method is handed as, by what
    Qt says of it alone: the class it names where it has no meta-type, see
    '_findUntyped', else that of its meta-type, see '_findPythonType'."""
    typeId = method.parameterType(index)
    untyped = Signal._findUntyped(method, index, typeId)
    if untyped is None:
      return Signal._findPythonType(typeId)
    found = Signal._findNamedClass(untyped[:-1])
    if found is not None:
      return found
    infoSpec = """A signal cannot hand Python a '%s' yet."""
    raise TypeError(infoSpec % untyped)

  @staticmethod
  def _findTaken(each: Any, owner: type, method: Any, index: int) -> Any:
    """
    Gives the type a form of an emitting function names at one place, see
    '_findFormType', where Qt hands a plain reference too: a class the form
    still waits for is the one the method names there.

    Parameters
    ----------

    each : Any
      What the form names at the place.

    owner : type
      The class of the signal.

    method : Any
      The QMetaMethod of the signal.

    index : int
      The place.
    """
    typeId = method.parameterType(index)
    if Signal._findUntyped(method, index, typeId) is None:
      return Signal._findFormType(each, owner, typeId)
    from ._meta_cute import MetaCute
    if MetaCute.findPlaceholderName(each) is None:
      return owner if each is THIS else each
    return Signal._findArgumentType(method, index)

  @staticmethod
  def _findNamedClass(name: str) -> Optional[type]:
    """Gives the cute class of a name of C++, of the parts of Qt imported so
    far, or None. A cute class is made when it is first asked for: each part
    is asked for it. Where two parts have the name, as QtGui and Qt3DCore a
    'QTransform', it is the one C++ calls so without a namespace
    (2026-12-23, the ledger's P233)."""
    first = None
    for moduleName in sorted(sys.modules):
      if moduleName.startswith('cutienator.Qt') and (
          moduleName.count('.') == 1):
        found = getattr(sys.modules[moduleName], name, None)
        if isinstance(found, type):
          if found.__dict__.get('__qt_class__', None) == name:
            return found
          if first is None:
            first = found
    if first is None and '::' in name and '<' not in name:
      return Signal._findInnerClass(name)
    return first

  @staticmethod
  def _findInnerClass(name: str) -> Optional[type]:
    """Gives the cute class of a name of C++ with a class or a namespace
    before it, as 'QOpcUaMonitoringParameters::EventFilter', or None: a
    QVariant that held one could not be read (2026-12-26, the ledger's
    P372). A namespace with the name of its package is that package."""
    first, *rest = name.split('::')
    for moduleName in sorted(sys.modules):
      if not moduleName.startswith('cutienator.Qt') or (
          moduleName.count('.') != 1):
        continue
      module = sys.modules[moduleName]
      starts = [getattr(module, first, None)]
      if moduleName == 'cutienator.%s' % first:
        starts.insert(0, module)
      for found in starts:
        for each in rest:
          found = getattr(found, each, None)
        if isinstance(found, type):
          if found.__dict__.get('__qt_class__', None) == name:
            return found
    return None

  @staticmethod
  def _findFormType(each: Any, owner: type, typeId: int) -> Any:
    """
    Gives the type a form of an emitting function names at one place:
    the class of the signal for 'THIS', and anything else as it is, but
    a class the form still waits for. A program that never asked for
    QTime has no QTime yet, and the form of 'timeChanged' holds the
    placeholder of its 'WAIT'. For that, the type the meta-type says
    is given, which asks the part for the class and so makes it; see
    '_findPythonType'. Where the meta-type names no class Python has, the
    parts are asked for the name the form has: C++ calls a 'QMatrix3x3' a
    'QGenericMatrix<3,3,float>' (2026-12-24, the ledger's P256). The
    placeholder stays where none has it.

    Parameters
    ----------

    each : Any
      What the form names at the place.

    owner : type
      The class of the signal.

    typeId : int
      The meta-type of the method at the place.
    """
    if each is THIS:
      return owner
    from ._meta_cute import MetaCute
    if MetaCute.findPlaceholderName(each) is None:
      return each
    late = MetaCute.findLateClass(each)
    if late is not each:
      return late
    try:
      return Signal._findPythonType(typeId)
    except TypeError:
      from ._cute_space import CuteSpace
      CuteSpace._bringLateClass(MetaCute.findPlaceholderName(each))
      return MetaCute.findLateClass(each)

  def _findNumber(self, method: Any, sender: Any) -> Optional[int]:
    """Gives the number of the form of a signal of a program a method of
    the meta-object of the sender is, its place among the forms of the
    signal, or None for a method that is none of them."""
    index = method.methodIndex()
    for (name, number), found in Signal._indexesOf(sender).items():
      if name == self.getFieldName() and found == index:
        return number
    return None

  @staticmethod
  def _askMetaType(typeId: int) -> Tuple[int, str]:
    """
    Gives the flags and the name of a meta-type, the name empty where it
    has none. Those of a type built into Qt are asked of Qt once: their
    numbers, below 'USER_TYPE', stand for the same type in every program,
    for as long as it runs. A type registered while the program runs is
    asked anew each time.

    Parameters
    ----------

    typeId : int
      The number of the meta-type.
    """
    known = Signal.__known_types__.get(typeId, None)
    if known is not None:
      return known
    from ..QtCore import QMetaType
    metaType = QMetaType(typeId)
    found = (metaType.flags().value, metaType.name() or '')
    #  The types of QtGui and QtWidgets have no name until those are there.
    if found[1] and 0 < typeId < USER_TYPE:
      Signal.__known_types__[typeId] = found
    return found

  @staticmethod
  def _enumNumber(size: int, flags: int) -> Any:
    """
    Gives the type of 'ctypes' the number of a member of an enumerating class
    of Qt is read as: by the bytes it has and whether they hold a sign. None
    for a size no enum has.

    Parameters
    ----------

    size : int
      What 'QMetaType.sizeOf' gives.

    flags : int
      The number of what 'QMetaType.flags' gives.
    """
    if flags & UNSIGNED_ENUMERATION:
      return UNSIGNED_ENUMS.get(size, None)
    return ENUMS.get(size, None)

  @staticmethod
  def _typeFitsMeta(given: Any, typeId: int) -> bool:
    """
    Tells whether a type of Python a form of a signal names may be the
    type of C++ of a meta-type, by what each says plainly: text is text
    alone, a number a number alone, no object ('None') a pointer alone,
    and a class of Qt that class or one built on it. A list of members is
    none of numbers: 'QSortPolicy.sortTypesChanged' has a form for each (by
    hand on 2026-12-25, the ledger's P320). What cannot be told apart, as
    other lists or a type Python does not read yet, fits.
    """
    from ._cute_num import CuteNum
    from ._cute_flags import CuteFlags
    flags, name = Signal._askMetaType(typeId)
    pointer = bool(flags & (POINTER_TO_QOBJECT | IS_POINTER)) or (
        typeId in (QOBJECT_STAR, VOID_STAR))
    if given is type(None):
      return pointer
    if given is object or not isinstance(given, type):
      return True
    item = getattr(given, '__element_class__', None)
    inside = re.match(r'Q\w+<(.*)>$', name)
    if inside is not None and isinstance(item, type) and issubclass(
        item, (int, CuteNum, CuteFlags)) and issubclass(
            item, (CuteNum, CuteFlags)) is not ('::' in inside.group(1)):
      return False
    try:
      found = Signal._findPythonType(typeId)
    except TypeError:
      return True
    if str in (given, found):
      return given is found
    numbers = (int, float, CuteNum, CuteFlags)
    if issubclass(found, numbers):
      return issubclass(given, numbers)
    if issubclass(given, numbers):
      return False
    if CuteValue.findKind(given) is not None:
      return True
    return issubclass(given, found) or issubclass(found, given)

  @staticmethod
  def _nameFitsMeta(name: str, method: Any, index: int) -> bool:
    """Tells whether the name of a type of C++, as 'QString' or 'const
    QString &', is that of an argument of a method."""
    plain = name.replace(' ', '')
    if plain.startswith('const'):
      plain = plain[len('const'):]
    plain = plain.rstrip('&')
    typeId = method.parameterType(index)
    untyped = Signal._findUntyped(method, index, typeId)
    if untyped is not None:
      return plain == untyped.rstrip('&')
    return plain == Signal._askMetaType(typeId)[1].replace(' ', '')

  def _findFormMethods(
      self,
      form: Tuple[Any, ...],
      methods: List[Any],
      sender: Any,
  ) -> List[Any]:
    """Gives the methods of the sender's meta-object that are the form
    of the signal types in brackets name: those whose types are those
    named, else those whose meta-types the types named may be, by
    '_typeFitsMeta', or whose names they are."""
    exact = [method for method in methods
             if self._findTypes(method, sender) == form]
    if exact:
      return exact
    found = []
    for method in methods:
      if method.parameterCount() != len(form):
        continue
      if all(self._nameFitsMeta(given, method, index)
             if isinstance(given, str)
             else self._typeFitsMeta(given, method.parameterType(index))
             for index, given in enumerate(form)):
        found.append(method)
    return found

  @staticmethod
  def _findPythonType(typeId: int) -> type:
    """
    Gives the type of Python an argument of a meta-type is handed to a
    function as, for a signal of Qt whose emitting function names no
    types: a number, text, a QObject of the cute class it really is, or
    a value class of Qt whose cute class is made, or the cute class of an
    object handed by its address, as 'QListWidgetItem *'. A 'void *' is
    handed as its address, an int. QtRemoteObjects' pair
    QRemoteObjectSourceLocation is handed as a tuple (name, info).

    Raises
    ------

    TypeError
      Python cannot take an argument of that type from a signal yet.
    """
    from ..QtCore import QObject
    if typeId == 1:
      return bool
    if typeId in (6, 38):
      return float
    if typeId in NUMBERS or typeId == VOID_STAR:
      return int
    if typeId == QSTRING:
      return str
    flags, name = Signal._askMetaType(typeId)
    if flags & ENUMERATION:
      return int
    if flags & POINTER_TO_QOBJECT or typeId == QOBJECT_STAR:
      return QObject
    if name.replace(' ', '') in SOURCE_LOCATION:
      return tuple
    if flags & IS_POINTER:
      name = name.rstrip('*').strip()
      if name.startswith('const '):
        name = name[len('const '):]
    found = Signal._findNamedClass(name)
    if found is not None:
      return found
    infoSpec = """A signal cannot hand Python a '%s' yet (QMetaType
    %d)."""
    raise TypeError(' '.join((infoSpec % (name, typeId)).split()))

  def _readerFor(self, given: Any, typeId: int, dying: bool) -> Reader:
    """Gives the function reading an argument of this signal, as
    '_makeReader' does: of one found by its name, whatever its type says no
    more of than 'object' is read by 'NamedCall.makeReader'."""
    if self.__found_by_name__ and given is object:
      from ._named_call import NamedCall
      return NamedCall.makeReader(typeId)
    return self._makeReader(given, typeId, dying)

  @staticmethod
  def _makeReader(
      given: type,
      typeId: int,
      dying: bool = False,
      isOld: bool = False,
  ) -> Reader:
    """
    Gives the function reading an argument Qt hands over, by the type of
    Python a form of the signal names and the number QMetaType gives the
    type of C++. 'dying' for a QObject Qt is removing, as 'destroyed'
    hands it over: the cute object standing for it, or None, never a
    new one; see '_findStanding'. A 'void *', and a pointer a form names
    'object' for, as 'QWaylandDestroyListener.fired', is handed as its
    address, an int, 0 for none: no value is there to copy. So is a pointer
    to what no cute class stands for, where the form names an 'int', as the
    'QList<uchar> *' of 'QCustom3DVolume.textureDataChanged'. An empty
    QVariant a form names 'object' for, as 'emit(None)' of
    'Signal(object)' hands over, is None. QtRemoteObjects' pair
    QRemoteObjectSourceLocation is a tuple (name, info); see
    '_makeLocationReader'. 'isOld' where QML may have kept the argument for
    long, as an index whose row is gone; see 'IndexUgly' (by hand on
    2026-12-23, the ledger's P237).

    Raises
    ------

    TypeError
      Python cannot take an argument of that type from a signal yet.
    """
    from ..QtCore import QMetaType, QObject
    from ._cute_num import CuteNum
    from ._cute_flags import CuteFlags
    at = Signal._argumentAt
    flags, named = Signal._askMetaType(typeId)
    if named.replace(' ', '') in SOURCE_LOCATION:
      #  Before 'CuteValue.findKind', which takes a tuple for a
      #  QVariantList and would copy the pair as one.
      return Signal._makeLocationReader(given)
    kind = CuteValue.findKind(given)
    if CuteValue.isOfPython(CuteValue.baseOf(given)) and (
        kind[0] == 'QVariant' and typeId != QVARIANT):
      infoSpec = """A signal hands over a '%s', and no '%s' of Python."""
      raise TypeError(infoSpec % (named, given.__name__))
    if kind is not None and (
        flags & POINTER_TO_QOBJECT or typeId == QOBJECT_STAR):
      #  A form naming 'object' for a QObject handed by its address.
      kind, given = None, QObject
    if typeId == VOID_STAR or (
        (kind is not None or given is int) and flags & IS_POINTER):
      def readAddress(args: int, i: int) -> int:
        return ctypes.c_void_p.from_address(at(args, i)).value or 0

      return readAddress
    if kind is not None:
      #  A value Python takes as its own, as bytes or a list: read as its
      #  cute class, then turned.
      name, cuteClass, toPython = kind[0], kind[1], kind[2]

      def readKind(args: int, i: int) -> Any:
        address = Rituals.callFrom(
            'QtCore', 'ritual_cute_slot_copy', args, i, typeId)
        value = cuteClass._cuteOwning(address)
        if name == 'QVariant':
          inner = value.typeId()
          if not inner:
            return None
          if inner >= USER_TYPE and value.typeName() == 'QJSValue':
            #  A list or an object JavaScript made, as QML writes one into a
            #  property (2026-12-24, the ledger's P259).
            return CuteValue.fromScript(value)
        return toPython(value)

      return readKind
    if given is type(None):
      #  A form taking 'None' in the place of no object: the type the
      #  meta-type says.
      given = Signal._findPythonType(typeId)
    if given is bool:
      return lambda args, i: ctypes.c_bool.from_address(at(args, i)).value
    if given is str and typeId == QSTRING:
      return lambda args, i: Rituals.callFrom(
          'QtCore', 'ritual_cute_slot_text', args, i)
    if given in (int, float) or issubclass(
        given, (CuteNum, CuteFlags, CuteNumber)):
      number = NUMBERS.get(typeId, None)
      if number is None:
        number = Signal._enumNumber(QMetaType(typeId).sizeOf(), flags)
      if number is None:
        infoSpec = """A signal hands over a number of QMetaType %d, of a
        size Python does not read."""
        raise TypeError(' '.join((infoSpec % typeId).split()))
      if given in (int, float) or issubclass(given, CuteNumber):
        return lambda args, i: number.from_address(at(args, i)).value
      return lambda args, i: given(number.from_address(at(args, i)).value)
    if isinstance(given, type) and issubclass(given, QObject) and dying:
      def readDying(args: int, i: int) -> Any:
        address = ctypes.c_void_p.from_address(at(args, i)).value
        return Signal._findStanding(address)

      return readDying
    if isinstance(given, type) and issubclass(given, QObject):
      def readObject(args: int, i: int) -> Any:
        address = ctypes.c_void_p.from_address(at(args, i)).value
        return given._cuteAt(address)

      return readObject
    pointer = flags & IS_POINTER
    if pointer and getattr(given, '__qt_class__', None) is not None:
      #  An object Qt hands by its address, as the item of a list: the
      #  cute object standing for it, made around it, not a copy.
      def readPointer(args: int, i: int) -> Any:
        address = ctypes.c_void_p.from_address(at(args, i)).value
        return Signal._pointedAt(given, address)

      return readPointer
    if getattr(given, '__qt_class__', None) is not None:
      def readValue(args: int, i: int) -> Any:
        address = Rituals.callFrom(
            'QtCore', 'ritual_cute_slot_copy', args, i, typeId)
        if isOld and given.__qt_class__ == 'QModelIndex':
          IndexUgly.doubt(address)
        return given._cuteOwning(address)

      return readValue
    infoSpec = """A signal cannot hand Python a '%s' yet (QMetaType
    %d)."""
    info = infoSpec % (getattr(given, '__name__', given), typeId)
    raise TypeError(' '.join(info.split()))

  @staticmethod
  def _makeLocationReader(given: Any) -> Reader:
    """
    Gives the function reading QtRemoteObjects' pair
    QRemoteObjectSourceLocation, a 'QPair<QString,
    QRemoteObjectSourceLocationInfo>', which 'remoteObjectAdded' and
    'remoteObjectRemoved' of QRemoteObjectNode and QRemoteObjectRegistry
    hand over, as the tuple (name, info) their emitting functions take:
    the name read by the ritual 'ritual_cute_ro_source_location_name',
    the info a copy, Python's own, made by the ritual
    'ritual_cute_ro_source_location_info'. Both rituals are of
    QtRemoteObjects, written by hand in 'q_remote_object_node.cpp'.

    Raises
    ------

    TypeError
      The form of the signal names another type than a tuple, or
      'object', for the pair.
    """
    import typing
    if not (given is object or given is typing.Any
            or CuteValue.baseOf(given) is tuple):
      infoSpec = """A signal hands over a QRemoteObjectSourceLocation,
      which Python takes as a tuple (name, info), where the form names
      '%s'."""
      info = infoSpec % getattr(given, '__name__', given)
      raise TypeError(' '.join(info.split()))
    from ..QtRemoteObjects import QRemoteObjectSourceLocationInfo
    at = Signal._argumentAt

    def readLocation(args: int, i: int) -> Tuple[str, Any]:
      pair = at(args, i)
      name = Rituals.callFrom(
          'QtRemoteObjects', 'ritual_cute_ro_source_location_name', pair)
      address = Rituals.callFrom(
          'QtRemoteObjects', 'ritual_cute_ro_source_location_info', pair)
      return name, QRemoteObjectSourceLocationInfo._cuteOwning(address)

    return readLocation

  @staticmethod
  def _makeMemberReader(enum: type, read: Reader) -> Reader:
    """
    Gives the function reading a whole number a signal hands over as a
    member of an enum of Qt, which the form of the function connected
    takes: 'read' reads the number. The reader raises ValueError for a
    number no member of the enum has, where the enum itself would make
    a member of it, as 'Qt.TimerType(99)' does; '_callSlot' keeps it,
    and it is raised where Python was, as what the function raises is.
    """
    values = {member.value for member in enum}

    def readMember(args: int, i: int) -> Any:
      number = read(args, i)
      if number not in values:
        infoSpec = """A signal handed over %d, where the function connected
        takes a member of '%s': no member has that number. Its members
        have %s."""
        known = ', '.join(str(value) for value in sorted(values))
        info = infoSpec % (number, enum.__name__, known)
        raise ValueError(' '.join(info.split()))
      return enum(number)

    return readMember

  def _chooseMethods(
      self,
      methods: List[Any],
      slot: Any,
      sender: Any,
  ) -> List[Any]:
    """Gives the forms a function connects to: the form read in
    brackets, else each form one of its '@overload' records names by
    the same types, else the first form."""
    if self.__chosen_form__ is not None:
      return self._findFormMethods(self.__chosen_form__, methods, sender)
    wanted = self._readFormsOf(slot)
    chosen = [method for method in methods
              if self._findTypes(method, sender) in wanted]
    return chosen or methods[:1]

  def connect(self, slot: Any, type_: Any = None) -> Any:
    """
    Connects a function to the signal of the object, or, read through
    the class, a method for every object; see the class.

    Parameters
    ----------

    slot : Any
      The function, or the signal of an object, emitted with what the
      signal hands over, its object then deciding the thread and ending
      the connection, as the object of a method does. Through the
      class: a function or '@overload' record in the body of the class,
      which is given back as it is, so worktoy still makes the method of
      it.

    type_ : Qt.ConnectionType
      How Qt calls the function, or a join of those, as 'QueuedConnection
      | UniqueConnection'; Qt.ConnectionType.AutoConnection when left
      out.

    Returns
    -------

    QMetaObject.Connection
      The connection Qt made, of the first form connected now; an empty
      one, false, when 'UniqueConnection' found the function connected
      to every form already, as Qt gives. Through the class, the
      function given.

    Raises
    ------

    TypeException
      'type_' is no Qt.ConnectionType, nor a join of its members; see
      '_readConnectionType'.

    TypeError
      The slot cannot be called, or the signal hands over an argument
      Python cannot take yet. Nothing is connected then.

    ValueError
      'type_' joins two ways of calling; see '_readConnectionType'. Or it is
      'QueuedConnection', and the signal lends what it hands over for the
      call alone; see '_makeLender'.

    RuntimeError
      Qt refused the connection. Nothing is connected then.
    """
    if self.__tied_object__ is None:
      return self._connectInClass(slot)
    emitted = self._findEmitted(slot)
    if emitted is not None:
      slot = emitted
    if not callable(slot) and not isinstance(slot, Signal):
      infoSpec = """A signal connects to a function, not to '%r'."""
      raise TypeError(' '.join((infoSpec % (slot,)).split()))
    from ..QtCore import QObject, Qt
    sender = self._getTiedObject()
    if type_ is None:
      type_ = Qt.ConnectionType.AutoConnection
    self._readConnectionType(type_)
    if isinstance(slot, Signal):
      context = slot._getTiedObject()
    else:
      context = getattr(slot, '__self__', None)
    if not isinstance(context, QObject):
      context = sender
    methods = self._chooseMethods(self._findMethods(sender), slot, sender)
    made = []  # type: List[Any]
    try:
      for method in methods:
        made.append(
            self._connectMethod(sender, method, slot, context, type_))
    except BaseException:
      #  A form refused after another was connected: none stays.
      for connection in made:
        QObject.disconnect(connection)
      raise
    #  With 'UniqueConnection', a form connected already gives an empty
    #  connection: the one of a form connected now is given.
    for connection in made:
      if connection:
        return connection
    return made[0]

  def _connectMethod(
      self,
      sender: Any,
      method: Any,
      slot: Any,
      context: Any,
      type_: Any,
  ) -> Any:
    """Connects one form of the signal to a function; see 'connect'.
    Qt refuses 'UniqueConnection' for the functor every connection is
    made with, so Python looks for the function among the connections of
    the form itself, and hands Qt the rest of the type."""
    from ..QtCore import QMetaObject
    from ._cute_num import CuteNum
    from ._cute_flags import CuteFlags
    senderAddress = sender._addressAs('QObject')
    place = (senderAddress, self.getFieldName())
    identity = self._findLinkIdentity(slot)
    typeValue = self._readConnectionType(type_)
    if typeValue & UNIQUE_CONNECTION:
      typeValue &= ~UNIQUE_CONNECTION
      for found, _, index, __ in Signal.__sender_records__.get(
          place, {}).values():
        if found == identity and index == method.methodIndex():
          return QMetaObject.Connection()
    types = self._findTypes(method, sender)
    #  A form taking 'None' in the place of no object is chosen by the
    #  type the meta-type says, as '_makeReader' reads it.
    named = (*(Signal._findArgumentType(method, index)
               if given is type(None) else given
               for index, given in enumerate(types)),)
    form = self._chooseForm(slot, named)
    handed = types
    if form is None:
      count = self._countTaken(slot, len(types))
    else:
      count = len(form)
      #  A whole number a form takes as an enum or flags of Qt is read
      #  as that.
      types = (*(taken if given is int and isinstance(taken, type)
                 and issubclass(taken, (CuteNum, CuteFlags)) else given
                 for given, taken in itertools.zip_longest(
                     types, form[:len(types)])),)
    dying = self.isDeclaredByQt() and self.getFieldName() == 'destroyed'
    lenders = dict()  # type: Dict[Any, Any]
    typeIds = [method.parameterType(index) for index in range(len(types))]
    for index, given in enumerate(types):
      lender = self._makeLender(given, method, index, typeIds[index])
      if lender is not None:
        lenders[index] = lender
        lenders[None] = self.getFieldName()
    if lenders and typeValue == QUEUED_CONNECTION:
      infoSpec = """'%s' lends its function an object of Qt's own for the
      call alone, which Qt does not keep for a 'QueuedConnection': the
      function would never be called."""
      info = infoSpec % self.getFieldName()
      raise ValueError(' '.join(info.split()))
    readers = (*(None if index in lenders else self._readerFor(
        given, typeIds[index], dying)
                 for index, given in enumerate(types)),)
    #  A whole number read as a member of an enum: one no member has is
    #  refused, never made a member of it.
    readers = (*(self._makeMemberReader(given, read)
                 if first is int and isinstance(given, type)
                 and issubclass(given, CuteNum) else read
                 for first, given, read in zip(handed, types, readers)),)
    key = next(Signal.__next_keys__)
    held = self._holdReceiverSlot(slot, senderAddress)
    if Signal._holdsStrongly(slot):
      held = Signal._holdOnSender(sender, key, slot, held)
    link = [held, readers, count, None, lenders, None]
    if any(Signal._tellsByAddress(given, typeId)
           for given, typeId in zip(types, typeIds)):
      link.append((senderAddress, method.methodIndex()))
    Signal.__signal_links__[key] = link
    if self.getFieldName() in ('layoutAboutToBeChanged', 'layoutChanged'):
      Signal.__layout_keys__.add(key)
    watched = self._findWatched(method, types, readers, typeValue, dying)
    if watched:
      try:
        self._watchQueued(senderAddress, method, context, key, watched)
      except BaseException:
        Signal.__loose_keys__.get(senderAddress, set()).discard(key)
        Signal._dropLink(key)
        raise
      link[5] = ('takes', watched)
    call, drop = self._getCallFunctions()
    address = Rituals.callFrom(
        'QtCore', 'ritual_cute_connect_slot', senderAddress,
        method.methodIndex(), context._addressAs('QObject'),
        ctypes.cast(call, ctypes.c_void_p).value,
        ctypes.cast(drop, ctypes.c_void_p).value, key, typeValue)
    connection = QMetaObject.Connection._cuteOwning(address)
    if not Rituals.callFrom(
        'QtCore', 'ritual_cute_connection_made', address):
      Signal.__loose_keys__.get(senderAddress, set()).discard(key)
      Signal._endWatch(key)
      Signal._dropLink(key)
      infoSpec = """Qt refused to connect '%s' of %r to %r."""
      info = infoSpec % (self.getFieldName(), sender, slot)
      raise RuntimeError(' '.join(info.split()))
    link[3] = connection
    records = Signal.__sender_records__.setdefault(place, {})
    records[key] = (identity, connection, method.methodIndex(),
                    context._addressAs('QObject'))
    Signal.__record_places__[key] = place
    return connection

  def _connectForGood(self, slot: Any, *args: Any) -> Any:
    """
    Connects a function of cutienator itself, by 'connect'. 'disconnect' with
    nothing named, which a program means for what it connected, does not find
    this connection. Written by hand on 2026-12-24 (the ledger's P273).
    """
    connection = self.connect(slot, *args)
    address = self._getTiedObject()._addressAs('QObject')
    records = Signal.__sender_records__.get(
        (address, self.getFieldName()), {})
    for key, (_, found, *__) in list(records.items()):
      if found is connection:
        Signal._dropRecord(key)
    return connection

  @classmethod
  def endAll(cls, address: int, isMeant: Any = None) -> bool:
    """
    Ends every connection 'connect' made of any signal of the QObject at an
    address, and tells whether there was one; see 'QObject._endLinks'.
    Written by hand on 2026-12-24 (the ledger's P273 and P298).

    Parameters
    ----------

    address : int
      Where the sender is.

    isMeant : Any
      Tells whether a connection is one to end, from the method index of its
      signal and the address of its receiver. None ends them all.
    """
    from ..QtCore import QObject
    ended = False
    #  Copied first: another thread may connect at the same time.
    for place in [*cls.__sender_records__]:
      if place[0] != address:
        continue
      records = cls.__sender_records__.get(place, {})
      for key, (_, connection, index, receiver) in list(records.items()):
        if isMeant is not None and not isMeant(index, receiver):
          continue
        cls._dropRecord(key)
        ended = QObject.disconnect(connection) or ended
        cls._endWatch(key)
    return ended

  def _connectInClass(self, slot: Any) -> Any:
    """
    Notes a method as connected for every object: of the class the
    signal is declared in, connected in its body, or of the class it
    was read through and those built on it; and the forms its
    '@overload' records name as forms of a bare signal of a program.
    Gives the function back, as it is.

    Raises
    ------

    TypeError
      What is given has no name of a method.
    """
    name = getattr(slot, '__name__', None)
    if not isinstance(name, str):
      infoSpec = """'@%s.connect' in the body of a class takes a method
      of the class, not '%r'."""
      info = infoSpec % (self.getFieldName(), slot)
      raise TypeError(' '.join(info.split()))
    declaration = self.__tied_declaration__ or self
    entry = (self.__class_owner__, name)
    if entry not in declaration.__class_slots__:
      declaration.__class_slots__.append(entry)
    if not self.isDeclaredByQt():
      for form in self._readFormsOf(slot):
        if form not in declaration.__signal_forms__:
          declaration.__signal_forms__.append(form)
    return slot

  def disconnect(self, what: Any = None) -> bool:
    """
    Ends connections of the signal of the object: the one a connection
    names, every one of a function or of the signal of an object, or,
    with nothing, every one made through 'connect'; read with types in
    brackets, those of that form alone. Tells whether any was ended. The
    connections are those of the C++ sender, made through any cute
    object standing for it.

    Raises
    ------

    RuntimeError
      Qt has removed the C++ object of the signal.
    """
    from ..QtCore import QMetaObject, QObject
    sender = self._getTiedObject()
    place = (sender._addressAs('QObject'), self.getFieldName())
    records = Signal.__sender_records__.get(place, {})
    wanted = None
    if what is not None and not isinstance(what, QMetaObject.Connection):
      wanted = self._findLinkIdentity(what)
    forms = None
    if self.__chosen_form__ is not None:
      forms = {method.methodIndex() for method in self._findFormMethods(
          self.__chosen_form__, self._findMethods(sender), sender)}
    ended = False
    for key, (identity, connection, index, _) in list(records.items()):
      if forms is not None and index not in forms:
        hit = False
      elif what is None:
        hit = True
      elif wanted is None:
        hit = connection is what
      else:
        hit = identity == wanted
      if hit:
        Signal._dropRecord(key)
        ended = QObject.disconnect(connection) or ended
        Signal._endWatch(key)
    return ended

  def emit(self, *args: Any) -> Any:
    """
    Emits the signal of the object with the arguments: a signal Qt
    declares through its emitting function, which picks the form by the
    types of the arguments; a signal of a program through the form
    whose types the arguments are of. Read with types in brackets, the
    arguments must be of the form named there.

    Returns
    -------

    Any
      What Qt's emitting function gives: None, but where the signal lets
      its functions fill a text in, as 'QOpcUaKeyPair.passphraseNeeded',
      the text they left (the ledger's P383).

    Raises
    ------

    TypeError
      No form of the signal takes these arguments, or none of those
      named in brackets.

    OverflowError
      A number its type of C++ cannot hold.
    """
    sender = self._getTiedObject()
    if self.isDeclaredByQt():
      if self.__chosen_form__ is not None:
        args = (*(PlainValue.ofNumber(arg) for arg in args),)
        self._checkChosenArguments(sender, args)
      emitting = self.__emit_function__.__get__(sender, type(sender))
      return emitting(*args)
    self._emitDeclared(sender, args)

  def _checkChosenArguments(
      self,
      sender: Any,
      args: Tuple[Any, ...],
  ) -> None:
    """
    Refuses arguments of 'emit' of a signal Qt declares, read with types
    in brackets, that no form named there takes, by '_fitsArgument': the
    emitting function would pick another form by their types, as
    'activated[QModelIndex].emit("text")' would emit the QString form.

    Raises
    ------

    TypeError
      No form named in brackets takes the arguments.
    """
    methods = self._findFormMethods(
        self.__chosen_form__, self._findMethods(sender), sender)
    forms = [form for method in methods
             for form in self._findMethodForms(method, sender)]
    for form in forms:
      if len(form) == len(args) and all(
          self._fitsChosen(arg, given) for arg, given in zip(args, form)):
        return
    infoSpec = """The signal '%s' read as the form (%s) does not take %s.
    That form's types: %s."""
    chosen = ', '.join(getattr(t, '__name__', str(t))
                       for t in self.__chosen_form__)
    shown = ', '.join(type(arg).__name__ for arg in args) or 'nothing'
    known = '; '.join('(%s)' % ', '.join(
        getattr(t, '__name__', str(t)) for t in form) for form in forms)
    info = infoSpec % (self.getFieldName(), chosen, shown, known)
    raise TypeError(' '.join(info.split()))

  def _emitDeclared(self, sender: Any, args: Tuple[Any, ...]) -> None:
    """Emits a signal of a program: the arguments made into what Qt
    takes, by the form they fit."""
    forms = self.getForms()
    indexes = Signal._indexesOf(sender)
    allowed = None
    if self.__chosen_form__ is not None:
      allowed = {method.methodIndex() for method in self._findFormMethods(
          self.__chosen_form__, self._findMethods(sender), sender)}
    number, form = None, ()
    #  As they are, then with Python's bytes for a QByteArray, and then with
    #  the plain value of a number of numpy or of an array.
    for fitting in (
        lambda given, arg: arg, BytesLike.fit, Signal._fitPlainly):
      for number, form in enumerate(forms):
        if len(form) != len(args):
          continue
        if allowed is not None and indexes.get(
            (self.getFieldName(), number), None) not in allowed:
          continue
        handed = [fitting(given, arg) for arg, given in zip(args, form)]
        if all(self._fitsArgument(arg, given)
               for arg, given in zip(handed, form)):
          break
      else:
        continue
      args = (*handed,)
      break
    else:
      infoSpec = """No form of the signal '%s' takes %s. Its forms: %s."""
      shown = ', '.join(type(arg).__name__ for arg in args) or 'nothing'
      known = '; '.join('(%s)' % ', '.join(
          getattr(t, '__name__', str(t)) for t in form) for form in forms)
      info = infoSpec % (self.getFieldName(), shown, known)
      raise TypeError(' '.join(info.split()))
    index = indexes[(self.getFieldName(), number)]
    self._emitAt(sender, index, form, args)

  def _emitAt(
      self,
      sender: Any,
      index: int,
      form: Tuple[Any, ...],
      args: Tuple[Any, ...],
  ) -> None:
    """Emits the signal at a method index of the sender's meta-object,
    through Qt's meta-object, the arguments made into what Qt takes by
    the types of a form."""
    held, texts = [], []
    argv = (ctypes.c_void_p * (len(args) + 1))()
    try:
      for place, (arg, given) in enumerate(zip(args, form), 1):
        value = self._makeArgument(arg, given, texts)
        held.append(value)
        argv[place] = self._addressOfArgument(value)
      Rituals.callFrom(
          'QtCore', 'ritual_cute_emit', sender._addressAs('QObject'), index,
          ctypes.addressof(argv))
    finally:
      for text in texts:
        Rituals.releaseText(text)

  @staticmethod
  def emitThroughMeta(sender: Any, name: str, *args: Any) -> None:
    """
    Emits an eldritch signal of an object: a signal Qt alone can emit
    in C++, as 'QTimer.timeout', whose last parameter there is
    'QPrivateSignal', which only the class itself can make. No function
    of C++ outside the class can call it, so there is no ritual of it.
    Qt's meta-object can: it emits any signal by its number, as it does
    for a queued connection. That is the road taken here, the same as
    for a signal a program declares.

    The function standing at such a signal in its class file calls
    this, so 'timer.timeout.emit()' emits (his word of 2026-12-13:
    emitting is using, and an eldritch thing may be used).

    Parameters
    ----------

    sender : Any
      The object whose signal is emitted.

    name : str
      The name of the signal, as 'timeout'.

    *args : Any
      The arguments of the signal, without Qt's 'QPrivateSignal'.

    Raises
    ------

    LookupError
      The class of the sender has no signal of that name.

    TypeError
      No form of the signal takes these arguments.
    """
    for holder in type(sender).__mro__:
      signal = type.__getattribute__(holder, '__dict__').get(name, None)
      if isinstance(signal, Signal):
        break
    else:
      infoSpec = """'%s' has no signal '%s'."""
      raise LookupError(infoSpec % (type(sender).__name__, name))
    known = []
    for method in signal._findMethods(sender):
      for form in signal._findMethodForms(method, sender):
        known.append(form)
        if len(form) == len(args) and all(
            Signal._fitsArgument(arg, given)
            for arg, given in zip(args, form)):
          signal._emitAt(sender, method.methodIndex(), form, args)
          return
    infoSpec = """No form of the signal '%s' takes %s. Its forms: %s."""
    shown = ', '.join(type(arg).__name__ for arg in args) or 'nothing'
    said = '; '.join('(%s)' % ', '.join(
        getattr(t, '__name__', str(t)) for t in form) for form in known)
    info = infoSpec % (name, shown, said)
    raise TypeError(' '.join(info.split()))

  @staticmethod
  def _fitsChosen(arg: Any, given: Any) -> bool:
    """Says whether an argument of 'emit' is one of a type a form read in
    brackets names, by '_fitsArgument'; or one the class it names is
    made of as C++ would, by its '__implicit_from__', which the emitting
    function makes one of, as 'activated[QModelIndex].emit(persistent)'
    emits the QModelIndex of a QPersistentModelIndex; or a whole number
    a member of the enum or flags of Qt it names has, which the emitting
    function makes that member, as
    'orientationChanged[Qt.Orientation].emit(2)' emits 'Vertical'."""
    from ._cute_num import CuteNum
    from ._cute_flags import CuteFlags
    from ._cute_space import CuteSpace
    if Signal._fitsArgument(BytesLike.fit(given, arg), given):
      return True
    if isinstance(given, type) and CuteSpace._isImplicitSource(
        arg, given.__dict__.get('__implicit_from__', ())):
      return True
    if isinstance(arg, bool) or not isinstance(arg, int):
      return False
    if not (isinstance(given, type)
            and issubclass(given, (CuteNum, CuteFlags))):
      return False
    return arg in {member.value for member in given}

  @staticmethod
  def _fitPlainly(given: Any, arg: Any) -> Any:
    """Gives the plain value an argument of 'emit' stands for, a list where
    a form of the signal names a list; see 'PlainValue'."""
    plain = PlainValue.ofNumber(arg)
    if plain is arg and CuteValue.baseOf(given) is list:
      return PlainValue.ofList(arg)
    return plain

  @staticmethod
  def _fitsArgument(arg: Any, given: Any) -> bool:
    """Says whether an argument of 'emit' is one of a type a form of a
    signal of a program names, by 'CuteValue.fits'; None also for a
    QObject and for what else is handed by its address, as no object."""
    from ..QtCore import QObject
    if arg is None and isinstance(given, type) and (
        issubclass(given, QObject) or Signal._isByAddress(given)):
      return True
    return CuteValue.fits(arg, given)

  @staticmethod
  def _addressOfArgument(value: Any) -> int:
    """Gives the address Qt is handed for what '_makeArgument' gave:
    the address itself, that of a value of C, or that of the C++ object
    of a cute object, which the caller holds until Qt is done."""
    if isinstance(value, int):
      return value
    qtClass = getattr(type(value), '__qt_class__', None)
    if isinstance(qtClass, str):
      return value._addressAs(qtClass)
    return ctypes.addressof(value)

  @staticmethod
  def _checkRange(number: int, least: int, most: int, name: str) -> int:
    """
    Gives a whole number a type of C++ holds, as it is.

    Raises
    ------

    OverflowError
      The type, named by 'name', holds no such number: C would keep its
      lowest bits alone, and hand over another number.
    """
    if least <= number <= most:
      return number
    infoSpec = """A '%s' holds %d to %d, not %d: a signal does not hand
    it over."""
    info = infoSpec % (name, least, most, number)
    raise OverflowError(' '.join(info.split()))

  @staticmethod
  def _makeArgument(arg: Any, given: type, texts: List[int]) -> Any:
    """
    Gives what stands for one argument of a signal of a program: a
    value of C to take the address of, the address itself of a value in
    C++, or a cute object made of a value Python takes as its own, as a
    list; see '_addressOfArgument'. A QString made for text is noted in
    'texts', for 'Rituals.releaseText' after the emission. None is an
    empty QVariant for 'object', and no object for a QObject. An event is
    its address; see '_parameterNameOf'.

    Raises
    ------

    OverflowError
      A number its type of C++ cannot hold.
    """
    from ..QtCore import QObject, QVariant
    from ._cute_num import CuteNum
    from ._cute_flags import CuteFlags
    from ._cute_mixin import CuteMixin
    kind = CuteValue.findKind(given)
    if kind is not None:
      if arg is None and kind[1] is QVariant:
        return QVariant()
      if kind[0] in ('QVariantList', 'QVariantMap'):
        return CuteValue.carryInside(arg)
      return kind[3](arg)
    if isinstance(given, type) and issubclass(given, CuteNumber):
      return SIZED[given.__qt_type__](arg)
    if given is bool:
      return ctypes.c_bool(arg)
    if given is int:
      return ctypes.c_longlong(
          Signal._checkRange(arg, *LONG_RANGE, 'qlonglong'))
    if given is float:
      return ctypes.c_double(arg)
    if given is str:
      text = Rituals.holdText(arg)
      texts.append(text)
      return text
    if issubclass(given, (CuteNum, CuteFlags)):
      return ctypes.c_int(
          Signal._checkRange(arg.value, *ENUM_RANGE, given.__name__))
    if issubclass(given, QObject):
      if arg is None:
        return ctypes.c_void_p(None)
      return ctypes.c_void_p(arg._addressAs('QObject'))
    if CuteMixin._isEventClass(given) or Signal._isByAddress(given):
      #  Handed by its address: Qt copies no event (the ledger's P161).
      if arg is None:
        return ctypes.c_void_p(None)
      return ctypes.c_void_p(arg._addressAs(given.__qt_class__))
    if arg.__looks_at_value__:
      arg._lookBeforeHanding()
    return arg._addressAs(given.__qt_class__)

  @staticmethod
  def _typeNameOf(given: type) -> str:
    """
    Gives the name of the type of C++ a type of Python is handed over as
    by a signal of a program.

    Raises
    ------

    TypeError
      A signal of a program cannot hand over that type yet.
    """
    from ..QtCore import QObject
    from ._cute_num import CuteNum
    from ._cute_flags import CuteFlags
    kind = CuteValue.findKind(given)
    if kind is not None:
      return kind[0]
    names = {bool: 'bool', int: 'qlonglong', float: 'double',
             str: 'QString'}
    if given in names:
      return names[given]
    if isinstance(given, type) and issubclass(given, CuteNumber):
      return given.__qt_type__
    if not isinstance(given, type):
      infoSpec = """A signal, slot or property of a program cannot hand
      over a '%s'."""
      raise TypeError(' '.join((infoSpec % (given,)).split()))
    if issubclass(given, (CuteNum, CuteFlags)):
      return 'int'
    if issubclass(given, QObject):
      return 'QObject*'
    qtClass = getattr(given, '__qt_class__', None)
    if isinstance(qtClass, str):
      return Signal._registeredNameOf(given, qtClass)
    infoSpec = """A signal, slot or property of a program cannot hand
    over a '%s' yet. It takes bool, int, float, str, bytes, a list, a
    dict, an enum or flags of Qt, a QObject of any cute class and a value
    class of Qt."""
    raise TypeError(' '.join((infoSpec % given.__name__).split()))

  @classmethod
  def findObjectType(cls, given: type) -> Tuple[int, str]:
    """
    Gives the number and the name of the type of C++ of the address of an
    object of a class built on QObject, as a property that holds one tells
    Qt: 'QTimer*' for QTimer, and 'Shoe_1*' for a class of a program, the
    number parting two of one name. By it QML knows what 'shoe.size: 12'
    sets, and refuses an object of another class, as in C++. 'QObject*' where
    Qt offers no method list of the class, as of many private ones.

    Written by hand on 2026-12-23 (the ledger's P254).
    """
    from ..QtCore import QMetaType, QObject
    held = cls.__object_types__.get(given, None)
    if held is not None:
      return held
    own = '__qt_class__' not in vars(given)
    listed = cls.__class_lists__.get(given, None) if own else None
    try:
      if given is QObject:
        raise NotImplementedError
      #  A class whose list is not made yet, as one with a property that
      #  holds one of its own kind, tells that of its class of Qt until then.
      meta = listed[0] if isinstance(listed, tuple) else (
          cls._findQtMethodList(given))
    except NotImplementedError:
      return QOBJECT_STAR, 'QObject*'
    name = given.__name__ if own else '%s*' % vars(given)['__qt_class__']
    typeId = Rituals.callFrom(
        'QtCore', 'ritual_cute_object_type', name.encode(), meta, own)
    held = (typeId, QMetaType(typeId).name())
    cls.__object_types__[given] = held
    return held

  @staticmethod
  def _registeredNameOf(given: type, qtClass: str) -> str:
    """
    Gives the name Qt's meta-types have for a value class of Qt, as
    'QPainterPath' or 'QList<QGraphicsItem*>'. Qt finds a type by its name
    only once it is registered, which C++ does where the compiler meets it:
    a signal of a program with one that is not was never received, without a
    word where it was queued. So it is registered here. Written by hand on
    2026-12-23 (the ledger's P227).
    """
    from ..QtCore import QMetaType
    from ._cute_mixin import CuteMixin
    if not issubclass(given, CuteMixin) or Signal._isByAddress(given):
      return qtClass
    try:
      metaType = QMetaType.fromType(given)
    except (TypeError, NotImplementedError):
      return qtClass
    if not metaType.isValid() or not metaType.id():
      return qtClass
    return metaType.name() or qtClass

  @staticmethod
  def _parameterNameOf(given: type) -> str:
    """
    Gives the name of the type of C++ a signal or slot of a program
    declares a parameter as: an event of Qt by its address, as 'const
    QKeyEvent*', as Qt's own signals hand one, since Qt copies no event
    (the ledger's P161); an item by its address too, as 'QTreeWidgetItem*',
    see '_isByAddress'; every other type as '_typeNameOf' names it.

    Raises
    ------

    TypeError
      A signal of a program cannot hand over that type yet.
    """
    from ._cute_mixin import CuteMixin
    qtClass = getattr(given, '__qt_class__', None)
    if isinstance(given, type) and isinstance(qtClass, str) and (
        CuteMixin._isEventClass(given)):
      return 'const %s*' % qtClass
    if Signal._isByAddress(given):
      name = '%s*' % qtClass
      Rituals.callFrom('QtCore', 'ritual_cute_pointer_type', name.encode())
      return name
    return Signal._typeNameOf(given)

  @staticmethod
  def _isByAddress(given: Any) -> bool:
    """
    Says whether an object of a class of Qt is handed over by its address in
    a signal of a program, though it is no QObject and no event, which have
    ways of their own: where Qt copies none, as a QGraphicsItem or a
    QRunnable, or by 'clone' alone, as a QTreeWidgetItem, of which a class of
    the program may have been built. Looked up once for each class. Written
    by hand on 2026-12-23 (the ledger's P225).
    """
    from ..QtCore import QMetaType, QObject
    from ._cute_mixin import CuteMixin
    if not isinstance(given, type) or not issubclass(given, CuteMixin) or (
        issubclass(given, QObject) or CuteMixin._isEventClass(given)):
      return False
    known = vars(given).get('__by_address__', None)
    if known is None:
      main = given._mainClass()
      if hasattr(main, 'clone'):
        known = True
      else:
        try:
          known = not QMetaType.fromType(main).isCopyConstructible()
        except (TypeError, NotImplementedError):
          known = True
      type.__setattr__(given, '__by_address__', known)
    return known

  @classmethod
  def settleObject(cls, cuteObject: Any) -> None:
    """
    Gives a QObject just made what its class declares: the extra method
    list of its class, holding the signals of the classes of the program
    it is of, and the methods connected in their bodies, connected.
    'CuteMixin' calls this when the C++ object has just been made.

    Raises
    ------

    RuntimeError
      The C++ object is no Cute++ object, and cannot hold the list.
    """
    declared, connected = cls._findPlan(type(cuteObject))
    held = cls.__class_lists__.get(type(cuteObject), None)
    if isinstance(held, tuple) and type(cuteObject) in cls.__only_named__:
      cls._settleNamed(cuteObject, held)
    elif declared or held is not None:
      if isinstance(held, BaseException):
        #  Qt's library offers no method list of the class of Qt: the
        #  list is built on that of this object, its first.
        del cls.__class_lists__[type(cuteObject)]
        held = cls._findClassList(
            type(cuteObject), cuteObject._addressAs('QObject'))
      if held is None:
        infoSpec = """The class '%s' has no extra method list: MetaCute
        did not make it."""
        info = infoSpec % type(cuteObject).__name__
        raise RuntimeError(' '.join(info.split()))
      address = cuteObject._addressAs('QObject')
      held = cls._findObjectList(cuteObject, address, held)
      #  Of a class with properties or enumerating classes alone no
      #  method is ever called.
      taken = Rituals.callFrom(
          'QtCore', 'ritual_cute_set_class_meta', address, held[0])
      if not taken and (
          declared or Slot.findForms(type(cuteObject))
          or (cls._hasClassInfo(type(cuteObject))
              and not Property.isListed(held[0]))):
        infoSpec = """The signals and slots of '%s' cannot be given to its
        C++ object: it is no Cute++ object."""
        info = infoSpec % type(cuteObject).__name__
        raise RuntimeError(' '.join(info.split()))
      Property.settleObject(cuteObject, held[0])
      if not taken and not Property.isListed(held[0]):
        #  An object of no Cute++ class tells Qt of its enumerating
        #  classes the way it tells of properties.
        Rituals.callFrom('QtCore', 'ritual_cute_set_class_properties',
                         address, held[0])
    for name, slotName in connected:
      getattr(cuteObject, name).connect(getattr(cuteObject, slotName))

  @classmethod
  def _settleNamed(cls, cuteObject: Any,
                   held: Tuple[int, Dict[Tuple[str, int], int]]) -> None:
    """Gives an object the method list of its class, 'held', which holds
    nothing but the name of the class; see 'settleClass'. One that is no
    Cute++ object goes without. Qt draws the background a style sheet gives
    a QWidget where the class says it is none but QWidget, and asks for
    'WA_StyledBackground' in any other: such an object has it from here."""
    address = cuteObject._addressAs('QObject')
    held = cls._findObjectList(cuteObject, address, held)
    Rituals.callFrom(
        'QtCore', 'ritual_cute_set_class_meta', address, held[0])
    if cuteObject._mainClass().__qt_class__ == 'QWidget':
      Rituals.callFrom(
          'QtWidgets',
          'ritual_ZN7QWidget12setAttributeEN2Qt15WidgetAttributeEb',
          cuteObject._addressAs('QWidget'), STYLED_BACKGROUND, True)

  @classmethod
  def connectByName(cls, receiver: Any) -> bool:
    """
    Connects the slots of a class of a program named 'on_<object>_<signal>'
    to the signals of the children so named, for
    'QMetaObject.connectSlotsByName'. Qt compares the types by their text,
    and the int of Python, a 'qlonglong', is not the 'int' of
    'QSpinBox.valueChanged'; so they are compared here as Python has them,
    those of the slot with the first of the signal, by '_typeFits'. A slot
    nothing is found for is warned of in Qt's words. Written by hand on
    2026-12-23 (the ledger's P228).

    Parameters
    ----------

    receiver : Any
      The object with the slots.

    Returns
    -------

    bool
      Whether its class has slots so named; else Qt itself is to look.
    """
    from ..QtCore import QObject
    from ..QtCore import QObject, qWarning
    named = {name: forms for name, forms in Slot.findForms(
        type(receiver)).items() if name.startswith('on_')}
    if not named:
      return False
    senders = [(QObject.objectName(each), each) for each in (
        *QObject.findChildren(receiver, QObject), receiver)]
    for name, forms in named.items():
      for form in forms:
        for objectName, sender in senders:
          start = 'on_%s_' % objectName
          if not objectName or not name.startswith(start):
            continue
          tied = cls._findTakenBy(sender, name[len(start):], form)
          if tied is not None:
            tied.connect(getattr(receiver, name))
            break
        else:
          if name.rfind('_') > 3:
            qWarning('QMetaObject::connectSlotsByName: No matching signal '
                     'for %s(%s)' % (name, ','.join(
                         cls._parameterNameOf(each) for each in form)))
    return True

  @classmethod
  def _findTakenBy(cls, sender: Any, name: str,
                   form: Form) -> Optional[Signal]:
    """Gives the signal of an object by its name, in the form whose first
    types a slot of the types given takes, one of as many before a longer
    one; None where it has none. See 'connectByName'."""
    found = getattr(sender, name, None)
    if not isinstance(found, Signal) or found.__tied_object__ is None:
      return None
    handed = [found._findTypes(method, sender)
              for method in found._findMethods(sender)]
    for loose in (False, True):
      for types in sorted(handed, key=len):
        if len(types) >= len(form) and all(
            cls._typeFits(given, taken, loose)
            for given, taken in zip(types, form)):
          return found._makeTied(sender, types)
    return None

  @classmethod
  def _indexesOf(cls, sender: Any) -> Dict[Tuple[str, int], int]:
    """Gives the method index of each signal of a program an object
    has, by name and form: those of the extra method list of its
    class, or none."""
    held = getattr(sender, '__dict__', {}).get('__object_list__', None)
    if held is None:
      held = cls.__class_lists__.get(type(sender), None)
    return held[1] if isinstance(held, tuple) else {}

  @classmethod
  def _findObjectList(cls, cuteObject: Any, address: int,
                      held: Tuple[int, Dict[Tuple[str, int], int]]
                      ) -> Tuple[int, Dict[Tuple[str, int], int]]:
    """
    Gives the extra method list an object is given: that of its class,
    but where its class of Qt tells Qt itself what each object has
    ('Property.__telling_classes__', QDBusInterface: the methods,
    signals and properties of the other program), a list built on what
    the object tells, holding the same lines, so that Qt and QML find
    both. The object keeps it as '__object_list__'; see '_indexesOf'.
    The ledger's P131.
    """
    objectClass = type(cuteObject)
    if not Property.tellsItself(objectClass):
      return held
    told = Rituals.callFrom('QtCore', 'ritual_cute_meta_of', address)
    if told == cls._findQtMethodList(objectClass, address):
      return held
    held = cls._findClassList(objectClass, address, told)
    cuteObject.__dict__['__object_list__'] = held
    return held

  @classmethod
  def settleClass(cls, newClass: type) -> None:
    """
    Makes the extra method list of a class of a program as MetaCute
    makes the class: a QObject of a class Qt does not declare. It holds the
    signals, slots, properties and enumerating classes of the program, and
    the name of the class, by which a style sheet finds it, 'Card { ... }',
    so one with none of these gets one too, as PySide6 has it; by hand on
    2026-12-23 (the ledger's P228). Where Qt's library does not offer the
    method list it is built on, as for many private classes, the error is
    kept, and the list is built when the first object of the class is made,
    on the list that object tells Qt of; see 'settleObject'.

    Raises
    ------

    TypeError
      A slot has a parameter with no type, or one Qt cannot be told of,
      or a property does; or Qt cannot tell the changes of a property by
      the signal it names.

    ValueError
      A class info holds what its line cannot; see '_findInfoLines'.
    """
    if '__qt_class__' in vars(newClass):
      return
    if not cls._isQObjectClass(newClass):
      return
    if not cls._hasEntries(newClass):
      cls.__only_named__.add(newClass)
    #  A slot of a type Qt cannot be told of, and a class info its line
    #  cannot hold, are refused with the class, even where the list
    #  waits for the first object.
    for entries in Slot.findSlots(newClass).values():
      for form, giving in entries:
        for given in (*form, *(() if giving is None else (giving,))):
          cls._typeNameOf(given)
    for held in Property.findKnown(newClass).values():
      cls._typeNameOf(held.getPropertyType(newClass))
    cls._findInfoLines(newClass)
    try:
      cls._findClassList(newClass)
    except NotImplementedError as error:
      cls.__class_lists__[newClass] = error

  @staticmethod
  def _findInfoLines(objectClass: type) -> List[str]:
    """
    Gives the lines of the class infos a class gives itself, its own
    '__class_info__', as the extra method list is told of them; see
    'writeInfoLines'.

    Raises
    ------

    ValueError
      A class info its line cannot hold; see 'writeInfoLines'.
    """
    own = vars(objectClass).get('__class_info__', None) or {}
    return Signal.writeInfoLines(objectClass.__name__, own)

  @staticmethod
  def writeInfoLines(className: str, info: Dict[str, str]) -> List[str]:
    """
    Gives the lines of class infos, by name, as the extra method list of
    the class named is told of them: 'c', the name, a tab and the value,
    one line each. A value of many lines, as the XML of 'D-Bus
    Introspection', is written on one, each line break as '\\n' and each
    backslash as '\\\\', which the ritual making the list reads back (the
    ledger's P58). 'MetaCute.setClassInfo' calls this before the class
    holds them, so a class info refused leaves the class as it was.

    Raises
    ------

    ValueError
      A name holds a line break, a NUL or a tab, or a value a NUL: the
      ritual making the list reads the name up to the first tab and the
      text up to a NUL, so Qt would be told another class info, or a
      part of one.
    """
    lines = []  # type: List[str]
    for key, value in info.items():
      for text, refused in ((key, '\n\x00\t'), (value, '\x00')):
        found = [each for each in refused if each in text]
        if found:
          infoSpec = """The class info '%s' of '%s' holds %r, which the
          extra method list of the class cannot hold: Qt would be told a
          part of it, or another class info."""
          shown = infoSpec % (key, className, found[0])
          raise ValueError(' '.join(shown.split()))
      written = value.replace('\\', '\\\\').replace('\n', '\\n')
      lines.append('c%s\t%s' % (key, written))
    return lines

  @staticmethod
  def _findEnumerating(objectClass: type) -> Dict[str, type]:
    """
    Gives the enumerating classes of a program the objects of a class
    have, by name: each 'CuteNum' and 'CuteFlags' written in the body of
    a class of the program they are of. The extra method list holds them,
    as moc's holds those C++ marks 'Q_ENUM' and 'Q_FLAG', so QML reads
    'Item.Two' and 'Item.Kind.Two' (the ledger's P210).

    One only bound to a name there, as 'Policy = QSizePolicy.Policy', is
    written elsewhere and is left out, and so is one with no members, and
    one C++ could not have: with a member that is no whole number, or one
    no whole number of 64 bits holds. Those stay with Python.
    """
    from ._cute_flags import CuteFlags
    from ._cute_num import CuteNum
    found = {}  # type: Dict[str, type]
    for holder in reversed(objectClass.__mro__):
      if '__qt_class__' in vars(holder):
        continue
      for member in vars(holder).values():
        if not isinstance(member, type) or not issubclass(
            member, (CuteNum, CuteFlags)):
          continue
        if not member.isWrittenIn(holder):
          continue
        numbers = [each.value for each in member.getShortNames().values()]
        if not numbers or any(type(each) is not int for each in numbers):
          continue
        if min(numbers) < LONG_RANGE[0] or max(numbers) > ULONG_MOST or (
            min(numbers) < 0 and max(numbers) > LONG_RANGE[1]):
          continue
        found[member.__name__] = member
    return found

  @staticmethod
  def _writeEnumeratingLine(member: type) -> str:
    """
    Gives the line of an enumerating class for the extra method list: 'e'
    and its name, a letter for each thing said of it, 'f' for flags, 's'
    for one whose names C++ keeps inside it ('scoped=True') and 'w' for
    one of 64 bits, and each name with its number, as 'Two=2', parted by
    tabs. A number is written as C++ keeps its bits, with no sign.
    """
    from ._cute_flags import CuteFlags
    names = member.getShortNames()
    numbers = [each.value for each in names.values()]
    said = 'f' if issubclass(member, CuteFlags) else ''
    if member.isScoped():
      said += 's'
    if min(numbers) < INT_RANGE[0] or max(numbers) > INT_RANGE[1]:
      said += 'w'
    parts = ['e%s' % member.__name__, said]
    parts.extend('%s=%d' % (name, each.value & ULONG_MOST)
                 for name, each in names.items())
    return '\t'.join(parts)

  @staticmethod
  def findEnumeratingList(member: type) -> Optional[int]:
    """Gives the address of the extra method list that holds an
    enumerating class of a program: that of the class whose body it is
    written in, or the first made where that is no QObject; None for one no
    list holds, as one of Qt. 'QMetaEnum.fromType' asks this."""
    return vars(member).get('__enumerating_list__', None)

  @staticmethod
  def _hasClassInfo(objectClass: type) -> bool:
    """Says whether a class of a program has class infos, its own or
    those of a class it is built on; see 'ClassInfo'."""
    return any(vars(holder).get('__class_info__', None)
               for holder in objectClass.__mro__)

  @classmethod
  def _hasEntries(cls, objectClass: type) -> bool:
    """Says whether the objects of a class have signals, slots,
    properties, class infos or enumerating classes of a program, which its
    extra method list holds; see 'Slot', 'Property', 'ClassInfo' and
    '_findEnumerating'."""
    return bool(cls._findDeclared(objectClass)
                or Slot.findForms(objectClass)
                or Property.findKnown(objectClass)
                or cls._hasClassInfo(objectClass)
                or cls._findEnumerating(objectClass))

  @classmethod
  def _getSlotCallFunction(cls) -> Any:
    """Gives the function of C Qt's call of a slot of a program comes
    to, made and handed to the hand ritual file 'cute_slot_object' once,
    and held here, as C++ keeps only its address."""
    if cls.__slot_call_function__ is None:
      callType = ctypes.CFUNCTYPE(
          ctypes.c_int, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_int,
          ctypes.c_void_p)
      function = callType(cls._callClassSlot)
      type.__setattr__(cls, '__slot_call_function__', function)
      Rituals.callFrom(
          'QtCore', 'ritual_cute_set_slot_call',
          ctypes.cast(function, ctypes.c_void_p).value)
    return cls.__slot_call_function__

  @classmethod
  def endCalls(cls) -> None:
    """Python ends: Qt calls no slot and no function connected to a
    signal, asks for no property of a program, and lets go of no object
    of Python a QVariant held ('CuteValue.carryOf') any more. Set to run
    after everything else of Python's end; see
    'CuteMixin._createUglySide'."""
    for ritualName in ('ritual_cute_set_slot_call',
                       'ritual_cute_set_property_call',
                       'ritual_cute_set_checked_call',
                       'ritual_cute_set_python_drop',
                       'ritual_cute_set_python_equals'):
      Rituals.callFrom('QtCore', ritualName, None)
    Rituals.callFrom('QtCore', 'ritual_cute_end_connections')

  @classmethod
  def _callClassSlot(cls, address: int, meta: int, place: int,
                     args: int) -> int:
    """
    Calls a slot of a program Qt calls: the method of that name of the
    object, with the arguments Qt hands over, read by the types of the
    slot, an event lent for the call (see '_makeLender'), and puts what
    it gives where Qt asked for it, as another program calling the slot
    over D-Bus does. Gives 0, or 1 when the
    slot raised, or gave a value of another type than its return hint:
    what was raised is then kept by 'Rituals.keepException', which
    raises it where Python was, and the caller sees the call failed.
    While an exception is kept, the slot is not called and 1 is given:
    Qt asks no further Python function then; see '_callSlot'.
    """
    try:
      if Rituals.hasKeptException():
        return 1
      if ViewUgly.isTelling(address):
        #  As in '_callSlot'.
        return 0
      entry = cls.__slot_entries__.get((meta, place), None)
      if entry is None:
        infoSpec = """Qt called method %d of an extra method list that
        holds no slot of a program there."""
        raise RuntimeError(' '.join((infoSpec % place).split()))
      name, form, giving, readers = entry
      if readers is None:
        from ..QtCore import QMetaObject
        offset = Rituals.callFrom(
            'QtCore', 'ritual_cute_method_offset', meta)
        method = QMetaObject._cuteAt(meta).method(offset + place)
        typeIds = [method.parameterType(index)
                   for index in range(len(form))]
        lenders = dict()  # type: Dict[Any, Any]
        for index, given in enumerate(form):
          lender = cls._makeLender(given, method, index, typeIds[index])
          if lender is not None:
            lenders[index] = lender
            lenders[None] = name
        readers = [None if index in lenders else cls._makeReader(
            given, typeIds[index], False, True)
                   for index, given in enumerate(form)]
        returnId = method.returnType()
        entry[3] = readers = (readers, returnId, lenders)
      readers, returnId, lenders = readers
      from ..QtCore import QObject
      EMITTING.mark = None
      cuteObject = QObject._cuteAt(address)
      function = getattr(cuteObject, name, None)
      from ._named_call import NamedCall
      if not callable(function) or NamedCall.isNamed(function):
        #  One found by its name is this very slot: it would call itself.
        infoSpec = """Qt called the slot '%s' of %r, which has no method
        of that name."""
        raise RuntimeError(' '.join((infoSpec % (name, cuteObject)).split()))
      if lenders:
        given = cls._callLent(function, readers, args, lenders)
      else:
        given = function(*(read(args, index + 1)
                           for index, read in enumerate(readers)))
      if giving is not None:
        cls._giveBack(args, returnId, given, giving, name)
      return 0
    except BaseException as exception:
      Rituals.keepException(exception)
      return 1
    finally:
      if Rituals.__kept_orders__:
        Rituals.forgetOrders()

  @classmethod
  def _giveBack(cls, args: int, returnId: int, given: Any, giving: Any,
                name: str) -> None:
    """
    Puts what a slot gave where Qt asked for it, 'args[0]'; nothing
    when Qt asked for nothing, as a signal calling the slot does.

    Raises
    ------

    TypeError
      The slot gave a value of another type than its return hint.

    OverflowError
      The slot gave a number its type of C++ cannot hold.
    """
    if not ctypes.c_void_p.from_address(args).value:
      return
    if not cls._fitsArgument(given, giving):
      infoSpec = """The slot '%s' gave %r, and its return hint says
      '%s'."""
      info = infoSpec % (name, given, getattr(giving, '__name__', giving))
      raise TypeError(' '.join(info.split()))
    texts = []  # type: List[int]
    try:
      value = cls._makeArgument(given, giving, texts)
      Rituals.callFrom(
          'QtCore', 'ritual_cute_slot_give', args, returnId,
          cls._addressOfArgument(value))
    finally:
      for text in texts:
        Rituals.releaseText(text)

  @staticmethod
  def _isQObjectClass(objectClass: type) -> bool:
    """Says whether a class is built on Qt's QObject, read off the cute
    classes of its MRO, since QtCore is not made yet while MetaCute
    makes its classes."""
    return any(
        vars(holder).get('__qt_class__', None) == 'QObject'
        for holder in objectClass.__mro__)

  @classmethod
  def _findDeclared(cls, objectClass: type) -> Dict[str, Any]:
    """Gives the signals of a program the objects of a class have, by
    name: those declared in the bodies of its classes."""
    declared = {}  # type: Dict[str, Signal]
    for holder in reversed(objectClass.__mro__):
      for name, member in vars(holder).items():
        if isinstance(member, Signal) and not member.isDeclaredByQt():
          declared[name] = member
    return declared

  @classmethod
  def _findPlan(cls, objectClass: type) -> Tuple[Dict[str, Any], list]:
    """Gives what an object of a class needs when it is made: the
    signals of the program its classes declare, by name, and each
    method connected in a body, as the names of the signal and the
    method. Found once for each class."""
    plans = cls.__class_plans__
    plan = plans.get(objectClass, None)
    if plan is not None:
      return plan
    declared = {}  # type: Dict[str, Signal]
    connected = {}  # type: Dict[Tuple[str, str], None]
    for holder in reversed(objectClass.__mro__):
      for name, member in vars(holder).items():
        if not isinstance(member, Signal):
          continue
        if not member.isDeclaredByQt():
          declared[name] = member
        connected.update(
            ((name, slotName), None)
            for slotName in member.getClassSlots(objectClass))
    plan = (declared, [*connected])
    plans[objectClass] = plan
    return plan

  @classmethod
  def _findListParent(cls, objectClass: type) -> Optional[type]:
    """Gives the class whose extra method list the list of a class is
    built on, as moc builds the method list of a class on that of the
    class it is built on: the nearest class of the program after it that is
    a QObject, or None, when the list is built on the method list of its
    class of Qt."""
    for holder in objectClass.__mro__[1:]:
      if '__qt_class__' in vars(holder):
        continue
      if cls._isQObjectClass(holder):
        return holder
    return None

  @classmethod
  def _findQtMethodList(cls, objectClass: type,
                        address: Optional[int] = None) -> int:
    """Gives the address of the method list moc wrote for the class of
    Qt a class of a program is built on, the nearest cute class of its
    MRO, from the ritual RitualGenerator writes for each QObject. Where
    Qt's library does not offer it, as for many private classes, and an
    object of the class is given, from that object: the list it tells
    Qt of before it holds an extra one."""
    for holder in objectClass._mainOrder():
      qtClass = vars(holder).get('__qt_class__', None)
      if isinstance(qtClass, str):
        break
    else:
      raise TypeError('%s is no cute class' % objectClass.__name__)
    ritualName = 'ritual_method_list_%s' % qtClass.replace('::', '_')
    partName = objectClass._getPartName()
    try:
      return Rituals.callFrom(partName, ritualName)
    except NotImplementedError:
      if address is None:
        raise
      return Rituals.callFrom('QtCore', 'ritual_cute_meta_of', address)

  @classmethod
  def _findClassList(cls, objectClass: type,
                     address: Optional[int] = None,
                     base: Optional[int] = None) -> Tuple[
      int, Dict[Tuple[str, int], int]]:
    """
    Gives the extra method list of a class of a program, made as the
    class is made, as its address, with the method index of each signal
    of a program its objects have, by name and form. The list holds the
    signals its parent's list does not, as their own; a signal a class
    declares again at a name of its parent's hides the parent's. After
    them it holds the slots its parent's list does not, its own
    properties and its own enumerating classes; see 'Slot', 'Property' and
    '_findEnumerating'. With 'base', the list is built
    on that method list in the place of that of its class of Qt, as for
    an object telling Qt itself what it has; see '_findObjectList'.

    Raises
    ------

    TypeError
      A signal, slot or property takes a type Qt cannot be told of.
    """
    if base is not None:
      from ..QtCore import QMetaObject
      count = QMetaObject._cuteAt(base).methodCount()
      based = cls.__based_lists__.setdefault(objectClass, {})
      held = based.get((base, count), None)
      if held is not None:
        return held
    else:
      held = cls.__class_lists__.get(objectClass, None)
    if isinstance(held, BaseException):
      if address is None:
        raise held
      del cls.__class_lists__[objectClass]
    elif held is not None:
      return held
    declared = cls._findDeclared(objectClass)
    slots = Slot.findSlots(objectClass)
    parent = cls._findListParent(objectClass)
    if parent is None:
      superMeta = base
      if base is None:
        superMeta = cls._findQtMethodList(objectClass, address)
      indexes, inherited = {}, {}  # type: Dict, Dict
      inheritedSlots = {}  # type: Dict[str, List[Form]]
      inheritedProperties = {}  # type: Dict[str, Property]
      inheritedEnumerating = {}  # type: Dict[str, type]
    else:
      superMeta, indexes = cls._findClassList(parent, address, base)
      inherited = cls._findDeclared(parent)
      inheritedSlots = Slot.findForms(parent)
      inheritedProperties = Property.findKnown(parent)
      inheritedEnumerating = cls._findEnumerating(parent)
    lines, keys = [], []
    for name, signal in declared.items():
      if inherited.get(name, None) is signal:
        continue
      named = signal.__argument_names__
      for number, form in enumerate(signal.getForms()):
        line = '2%s(%s)' % (name, ','.join(
            cls._parameterNameOf(given) for given in form))
        #  The names, after a tab, of the form declared by its types.
        if named and number == 0 and len(named) == len(form):
          line += '\t' + ','.join(named)
        lines.append(line)
        keys.append((name, number))
    #  The slots after the signals, as moc orders them, each with the
    #  type it gives back after a tab.
    slotKeys = []  # type: List[Tuple[str, Form, Any]]
    for name, entries in slots.items():
      for form, giving in entries:
        if form in inheritedSlots.get(name, ()):
          continue
        line = '1%s(%s)' % (name, ','.join(
            cls._parameterNameOf(given) for given in form))
        if giving is not None:
          line = '%s\t%s' % (line, cls._typeNameOf(giving))
        lines.append(line)
        slotKeys.append((name, form, giving))
    places = {}  # type: Dict[str, int]
    for place, (name, _) in enumerate(keys):
      places.setdefault(name, place)
    properties = [
        one for name, one in Property.findKnown(objectClass).items()
        if inheritedProperties.get(name, None) is not one]
    typeNames = [one.findTypeName(objectClass, places) for one in properties]
    lines.extend(one.writeLine(objectClass, typeName, places)
                 for one, typeName in zip(properties, typeNames))
    lines.extend(cls._findInfoLines(objectClass))
    enumerating = [
        one for name, one in cls._findEnumerating(objectClass).items()
        if inheritedEnumerating.get(name, None) is not one]
    lines.extend(cls._writeEnumeratingLine(one) for one in enumerating)
    meta = Rituals.callFrom(
        'QtCore', 'ritual_cute_class_meta', superMeta,
        objectClass.__name__.encode(), '\n'.join(lines).encode())
    for one in enumerating:
      #  That of the class whose body it is written in goes before others,
      #  and one made anew for its class infos before the one it had.
      if '__enumerating_list__' not in vars(one) or (
          base is None and one.isWrittenIn(objectClass)):
        type.__setattr__(one, '__enumerating_list__', meta)
    Property.noteList(objectClass, meta, properties, typeNames)
    if slotKeys:
      cls._getSlotCallFunction()
    for place, (name, form, giving) in enumerate(slotKeys, len(keys)):
      cls.__slot_entries__[(meta, place)] = [name, form, giving, None]
    first = Rituals.callFrom('QtCore', 'ritual_cute_method_offset', meta)
    own = {name for name, _ in keys}
    indexes = {key: index for key, index in indexes.items()
               if key[0] not in own}
    indexes.update((key, first + place) for place, key in enumerate(keys))
    held = (meta, indexes)
    if base is None:
      cls.__class_lists__[objectClass] = held
      known = cls.__object_types__.get(objectClass, None)
      if known is not None:
        Rituals.callFrom(
            'QtCore', 'ritual_cute_object_type_meta', known[0], meta)
    else:
      cls.__based_lists__[objectClass][(base, count)] = held
    return held
