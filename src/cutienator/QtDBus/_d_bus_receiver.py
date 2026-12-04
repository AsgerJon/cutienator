"""
DBusReceiver hands a D-Bus signal to a function of Python.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import inspect
import re
from typing import TYPE_CHECKING

from ..cute import CuteValue, Signal
from ._signal_emitter import SignalEmitter
from ..QtCore import QObject, QVariant
from . import QDBusError, QDBusMessage

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, List, Optional, Tuple

  from . import QDBusConnection

  Types = Tuple[Optional[type], ...]
  Match = Tuple[Any, ...]

#  The text Qt is given for the one signal of every receiver.
DELIVERED = '2delivered(QDBusMessage)'

#  The types of C++ a slot named as text may take, by the name Qt
#  writes, each with the type of Python its value comes as.
TEXT_TYPES = {
    'bool': bool,
    'char': int,
    'signed char': int,
    'uchar': int,
    'unsigned char': int,
    'short': int,
    'ushort': int,
    'unsigned short': int,
    'int': int,
    'uint': int,
    'unsigned int': int,
    'unsigned': int,
    'long': int,
    'ulong': int,
    'unsigned long': int,
    'long long': int,
    'unsigned long long': int,
    'qlonglong': int,
    'qulonglong': int,
    'qint8': int,
    'qint16': int,
    'qint32': int,
    'qint64': int,
    'quint8': int,
    'quint16': int,
    'quint32': int,
    'quint64': int,
    'float': float,
    'double': float,
    'qreal': float,
    'QString': str,
    'QStringList': list,
    'QByteArray': bytes,
    'QVariantList': list,
    'QVariantMap': dict,
    'QVariant': QVariant,
    'QDBusMessage': QDBusMessage,
    #  Only the error method of 'callWithCallback' takes one.
    'QDBusError': QDBusError,
}

class DBusReceiver(QObject):
  """
  The QObject Qt hands a D-Bus signal to, for a function of Python:
  'QDBusConnection.connect' makes one for each connection to a function,
  whether named by a function or, as C++ writes it, by an object and the
  text of a slot:

    bus.connect('', '/sender', 'org.example.Signals', 'Changed',
                receiver.onChanged)
    bus.connect('', '/sender', 'org.example.Signals', 'Changed',
                receiver, '1onChanged(QString)')

  Qt finds a slot named as text by its name and types in the method list
  of the object, which holds no method of Python. So Qt is given this
  receiver instead, by its one signal 'delivered(QDBusMessage)': QtDBus
  hands any D-Bus signal whole to a slot or signal taking a QDBusMessage
  alone. The receiver hands the values of the message to the function.

  This file is written by hand.

  Types
  -----

  The types of the arguments come from the text of the slot, as
  'QString' in '1onChanged(QString)', else from the type hints of the
  function. They are checked when connecting and again for each D-Bus
  signal. 'connect' raises TypeError when the text names a type Python
  cannot take from D-Bus, when the text and the hints disagree, or when
  the object has no method of the name. A D-Bus signal whose values do
  not fit raises TypeError where Python was; Qt would drop it, and run
  nothing. An argument named by neither takes what the signal carries.

  The types: bool; int, from every whole number of C++; float; str, from
  'QString'; bytes, from 'QByteArray'; a list, from 'QStringList' or
  'QVariantList', or written as 'List[str]'; a dict, from
  'QVariantMap'; 'QVariant', handed as Qt has it, unread; and
  'QDBusMessage', the whole message, as the last argument only, as in
  Qt. What D-Bus packs, as a dict or a struct, comes plain; see
  'CuteValue'.

  What to expect
  --------------

  - A method of an object is held weakly, as by 'Signal.connect': when
    the object goes, the connection ends at the next D-Bus signal.
  - Connecting the same function again for the same D-Bus signal makes
    no second connection, and gives True.
  - A slot of Qt named as text, as '1deleteLater()', is called through
    its cute method of that name.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  The signal Qt is given in the place of the slot.
  delivered = Signal(QDBusMessage)

  #  The receivers connected, kept alive here, by what tells one
  #  connection from another: the bus, the D-Bus signal and the function.
  __live_receivers__ = {}  # type: Dict[tuple, DBusReceiver]

  #  Private Variables
  #  What gives the function back, the types of its arguments, whether
  #  the last is the message, and where the receiver is connected.
  __receiver_target__ = None
  __receiver_types__ = ()
  __receiver_takes_message__ = False
  __receiver_key__ = None
  __receiver_bus__ = None
  __receiver_match__ = ()
  #  Where no D-Bus runs, the function the carrier hands each signal to;
  #  see 'DBusCarrier.subscribe'.
  __carrier_handler__ = None
  #  Where no D-Bus runs and a translator speaks for the service: the
  #  translator, and the function handed to it.
  __translator_handler__ = None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def readSlotText(slot: str) -> Tuple[str, List[type]]:
    """
    Gives the name and the types of Python of a slot named as text, as
    'onChanged' and [str] of '1onChanged(QString)'.

    Raises
    ------

    TypeError
      The text is no slot as Qt writes one, or names a type Python
      cannot take from a D-Bus signal.
    """
    found = re.fullmatch(r'[12]\s*(\w+)\s*\((.*)\)\s*', slot)
    if found is None:
      infoSpec = """'%s' names no slot as Qt writes one: '1', the name,
      and the types in parentheses, as '1onChanged(QString)'."""
      raise TypeError(' '.join((infoSpec % slot).split()))
    name, inside = found.groups()
    types = []  # type: List[type]
    for written in [part for part in inside.split(',') if part.strip()]:
      typeName = ' '.join(written.replace('&', ' ').split())
      if typeName.startswith('const '):
        typeName = typeName[len('const '):]
      given = TEXT_TYPES.get(typeName, None)
      if given is None:
        infoSpec = """The slot '%s' takes a '%s', which Python cannot
        take from a D-Bus signal yet. It takes %s."""
        info = infoSpec % (slot, typeName, ', '.join(TEXT_TYPES))
        raise TypeError(' '.join(info.split()))
      types.append(given)
    return name, types

  @staticmethod
  def readHints(function: Callable) -> List[Optional[type]]:
    """
    Gives the type each positional parameter of a function is hinted
    as, None for one with no hint, up to one taking any number.

    Raises
    ------

    TypeError
      A hint cannot be read, or is no type Python takes from a D-Bus
      signal.
    """
    try:
      parameters = inspect.signature(function).parameters.values()
    except (TypeError, ValueError):
      return []
    #  Each hint is read on its own, in the module of the function: the
    #  hint of what it gives back plays no part.
    space = getattr(getattr(function, '__func__', function),
                    '__globals__', {})
    found = []  # type: List[Optional[type]]
    for parameter in parameters:
      if parameter.kind not in (parameter.POSITIONAL_ONLY,
                                parameter.POSITIONAL_OR_KEYWORD):
        break
      hint = parameter.annotation
      if hint is parameter.empty:
        hint = None
      elif isinstance(hint, str):
        try:
          hint = eval(hint, dict(space))
        except Exception as exception:
          infoSpec = """The hint '%s' of the parameter '%s' of %r cannot
          be read: %s"""
          info = infoSpec % (parameter.annotation, parameter.name,
                             function, exception)
          raise TypeError(' '.join(info.split())) from exception
      if hint is not None and CuteValue.baseOf(hint) not in (
          TEXT_TYPES.values()):
        infoSpec = """The parameter '%s' of %r is hinted as %r, which
        Python cannot take from a D-Bus signal yet. It takes bool, int,
        float, str, bytes, a list, a dict, QVariant and
        QDBusMessage."""
        info = infoSpec % (parameter.name, function, hint)
        raise TypeError(' '.join(info.split()))
      found.append(hint)
    return found

  @staticmethod
  def keyOf(bus: QDBusConnection, match: Match, identity: Any) -> tuple:
    """Gives what tells one connection from another: the name of the
    bus, what names the D-Bus signal, the texts of a list of arguments
    to match among it, and the function."""
    named = [part if isinstance(part, str) else (*(str(item)
                                                   for item in part),)
             for part in match]
    return (bus.name(), *named, identity)

  @staticmethod
  def readValue(variant: QVariant, wanted: Optional[type]) -> Any:
    """Gives the value of Python of one value of a D-Bus signal: the
    QVariant itself for a slot taking one, else what it holds, as
    'CuteValue.fromVariant' gives it."""
    if wanted is QVariant:
      return variant
    return CuteValue.fromVariant(variant)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CLASS METHODS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _agreeTypes(
      cls,
      function: Callable,
      textTypes: Optional[List[type]],
  ) -> Tuple[Types, bool]:
    """
    Gives the types of the arguments a function takes from a D-Bus
    signal, from the text of its slot, else its hints, and whether its
    last takes the message.

    Raises
    ------

    TypeError
      The text and the hints disagree, or a QDBusMessage is taken
      before the last argument.
    """
    hints = cls.readHints(function)
    if textTypes is None:
      types = [*hints]  # type: List[Optional[type]]
    else:
      for index, (said, hint) in enumerate(zip(textTypes, hints)):
        if hint is not None and CuteValue.baseOf(hint) is not said:
          infoSpec = """Argument %d of %r is hinted as '%s', and the
          text of its slot says '%s'."""
          info = infoSpec % (index, function,
                             getattr(hint, '__name__', hint), said.__name__)
          raise TypeError(' '.join(info.split()))
      types = [*textTypes]
    takesMessage = bool(types) and types[-1] is QDBusMessage
    if takesMessage:
      types.pop()
    if QDBusMessage in types:
      infoSpec = """%r takes a QDBusMessage before its last argument:
      Qt hands the message only as the last."""
      raise TypeError(' '.join((infoSpec % (function,)).split()))
    return (*types,), takesMessage

  @classmethod
  def _connectFunction(
      cls,
      bus: QDBusConnection,
      match: Match,
      function: Callable,
      identity: Any,
      textTypes: Optional[List[type]],
  ) -> bool:
    """Connects a D-Bus signal to a function through a new receiver;
    see the class."""
    if not callable(function):
      infoSpec = """A D-Bus signal connects to a function, not to
      '%r'."""
      raise TypeError(' '.join((infoSpec % (function,)).split()))
    types, takesMessage = cls._agreeTypes(function, textTypes)
    key = cls.keyOf(bus, match, identity)
    if key in cls.__live_receivers__:
      return True
    receiver = cls()
    receiver.__receiver_target__ = Signal._holdSlot(function)
    receiver.__receiver_types__ = types
    receiver.__receiver_takes_message__ = takesMessage
    receiver.__receiver_key__ = key
    receiver.__receiver_bus__ = bus
    receiver.__receiver_match__ = match
    if not bus.isConnected():
      return cls._connectCarrier(bus, match, receiver, key, takesMessage)
    receiver.delivered.connect(receiver._deliverMessage)
    if not bus.connect(*match, receiver, DELIVERED):
      return False
    cls.__live_receivers__[key] = receiver
    return True

  @classmethod
  def _connectCarrier(cls, bus: QDBusConnection, match: Match,
                      receiver: DBusReceiver, key: tuple,
                      takesMessage: bool) -> bool:
    """
    Listens for a signal over the carrier, where no D-Bus runs: the
    service named runs in another program of cutienator. Gives False
    when no program runs it, as nothing can be listened to then.

    Raises
    ------

    TypeError
      The function takes the QDBusMessage, which only D-Bus hands over.
    """
    from ._d_bus_carrier import DBusCarrier
    from ._d_bus_fault import DBusFault
    if takesMessage:
      infoSpec = """A function taking the QDBusMessage listens on D-Bus
      only: over the carrier the values of the signal come alone."""
      raise TypeError(' '.join(infoSpec.split()))
    from ._d_bus_translators import DBusTranslators
    service, path, interface, name = match[:4]
    handler = receiver._deliverPlain
    translator = DBusTranslators.find(service) if service else None
    if translator is not None:
      #  A service of the system a translator speaks for, as the
      #  screen lock of 'org.freedesktop.ScreenSaver'.
      translator.subscribe(path, interface, name, handler)
      receiver.__translator_handler__ = (translator, handler)
      cls.__live_receivers__[key] = receiver
      return True
    receiver.__carrier_handler__ = handler
    try:
      DBusCarrier.of(bus).subscribe(service, path, interface, name,
                                    handler)
    except DBusFault:
      return False
    cls.__live_receivers__[key] = receiver
    return True

  @classmethod
  def agreeTypes(cls, function: Callable,
                 textTypes: Optional[List[type]]) -> Tuple[Types, bool]:
    """Gives the types a function takes and whether it takes the
    message last; see '_agreeTypes'."""
    return cls._agreeTypes(function, textTypes)

  @classmethod
  def findCallback(cls, receiver: Optional[QObject],
                   slot: Any) -> Tuple[Callable, Optional[List[type]]]:
    """
    Gives the function an answer is handed to, and the types of the
    text naming it: a function as it is, or the method of the object a
    slot named as text names, as Qt's 'callWithCallback' takes it.

    Raises
    ------

    TypeError
      The text names no method of the object, or no object is given for
      it.
    """
    if callable(slot):
      return slot, None
    if receiver is None:
      infoSpec = """The slot '%s' is named as text, and no object is
      given to find it on."""
      raise TypeError(' '.join((infoSpec % (slot,)).split()))
    return cls._findSlot(receiver, slot)

  @classmethod
  def deliverOnce(cls, function: Any, member: str, given: List[Any],
                  message: Optional[QDBusMessage]) -> None:
    """
    Hands values to a function once, as a D-Bus signal's are handed:
    as many as it takes, each read as the type it names, the message
    last when it takes one. 'function' is a function, or a function and
    the types of the text naming it, as 'findCallback' gives.

    Raises
    ------

    TypeError
      Fewer values than the function names, or one of another type.
    """
    target, textTypes = function if isinstance(function, tuple) else (
        function, None)
    types, takesMessage = cls._agreeTypes(target, textTypes)
    receiver = cls()
    receiver.__receiver_target__ = Signal._holdSlot(target)
    receiver.__receiver_types__ = types
    receiver.__receiver_takes_message__ = takesMessage
    receiver._deliverValues(member, given, message)

  @classmethod
  def _findSlot(cls, receiver: QObject, slot: str) -> Tuple[Any, list]:
    """
    Gives the method of an object a slot named as text names, and the
    types of the text.

    Raises
    ------

    TypeError
      The text names no slot, or the object has no method of the name.
    """
    name, textTypes = cls.readSlotText(slot)
    if slot.startswith('2'):
      #  A signal of the object, which the D-Bus signal emits, where no
      #  D-Bus runs; on D-Bus, Qt connects one itself.
      tied = getattr(receiver, name, None)
      if not callable(getattr(tied, 'emit', None)):
        infoSpec = """%r has no signal '%s', which '%s' names."""
        info = infoSpec % (receiver, name, slot)
        raise TypeError(' '.join(info.split()))
      return SignalEmitter(receiver, name), textTypes
    method = getattr(receiver, name, None)
    if not callable(method):
      infoSpec = """%r has no method '%s', which the slot '%s'
      names."""
      raise TypeError(' '.join((infoSpec % (receiver, name, slot)).split()))
    return method, textTypes

  @classmethod
  def connectSlot(
      cls,
      bus: QDBusConnection,
      match: Match,
      receiver: QObject,
      slot: str,
  ) -> bool:
    """
    Connects a D-Bus signal to the method of an object a slot named as
    text names, as '1onChanged(QString)'; see the class. 'match' is
    what names the D-Bus signal, as 'QDBusConnection.connect' takes it
    before the object.

    Raises
    ------

    TypeError
      The text names no slot, a type Python cannot take, or a method the
      object does not have; or the text and the hints of the method
      disagree.
    """
    method, textTypes = cls._findSlot(receiver, slot)
    identity = Signal._findIdentity(method)
    return cls._connectFunction(bus, match, method, identity, textTypes)

  @classmethod
  def connectFunction(
      cls,
      bus: QDBusConnection,
      match: Match,
      function: Callable,
  ) -> bool:
    """
    Connects a D-Bus signal to a function, typed by its hints; see the
    class.

    Raises
    ------

    TypeError
      A hint is no type Python takes from a D-Bus signal.
    """
    identity = Signal._findIdentity(function)
    return cls._connectFunction(bus, match, function, identity, None)

  @classmethod
  def disconnectSlot(
      cls,
      bus: QDBusConnection,
      match: Match,
      receiver: QObject,
      slot: str,
  ) -> bool:
    """Ends the connection 'connectSlot' made with the same arguments;
    False when there is none."""
    method, _ = cls._findSlot(receiver, slot)
    return cls._disconnectKey(
        cls.keyOf(bus, match, Signal._findIdentity(method)))

  @classmethod
  def disconnectFunction(
      cls,
      bus: QDBusConnection,
      match: Match,
      function: Callable,
  ) -> bool:
    """Ends the connection 'connectFunction' made with the same
    arguments; False when there is none."""
    return cls._disconnectKey(
        cls.keyOf(bus, match, Signal._findIdentity(function)))

  @classmethod
  def _disconnectKey(cls, key: tuple) -> bool:
    """Ends the connection of a receiver, and lets go of it."""
    from ._d_bus_carrier import DBusCarrier
    receiver = cls.__live_receivers__.pop(key, None)
    if receiver is None:
      return False
    bus = receiver.__receiver_bus__
    if receiver.__translator_handler__ is not None:
      translator, handler = receiver.__translator_handler__
      return translator.unsubscribe(handler)
    if receiver.__carrier_handler__ is not None:
      return DBusCarrier.of(bus).unsubscribe(receiver.__carrier_handler__)
    return bus.disconnect(*receiver.__receiver_match__, receiver, DELIVERED)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _deliverMessage(self, message: QDBusMessage) -> None:
    """Hands the values of a D-Bus signal to the function; see
    '_deliverValues'."""
    variants = message.arguments()
    given = [variants[index] for index in range(len(variants))]
    self._deliverValues(message.member(), given, message)

  def _deliverPlain(self, values: List[Any]) -> None:
    """Hands the values of a signal the carrier brought to the function;
    see '_deliverValues'."""
    self._deliverValues(self.__receiver_match__[3], values, None)

  def _deliverValues(self, member: str, given: List[Any],
                     message: Optional[QDBusMessage]) -> None:
    """
    Hands the values of a signal to the function, as many as it takes,
    and the message last when it takes it. When the object of a method
    has gone, the connection ends instead.

    Raises
    ------

    TypeError
      The signal carries fewer values than the types of the function
      name, or a value of another type.
    """
    function = self.__receiver_target__()
    if function is None:
      self._disconnectKey(self.__receiver_key__)
      return
    types = self.__receiver_types__
    if len(given) < len(types):
      infoSpec = """The D-Bus signal '%s' carries %d values, and %r takes
      %d."""
      info = infoSpec % (member, len(given), function, len(types))
      raise TypeError(' '.join(info.split()))
    values = []  # type: List[Any]
    for index, each in enumerate(given):
      wanted = types[index] if index < len(types) else None
      if wanted is QVariant and not isinstance(each, QVariant):
        value = CuteValue.toVariant(each)
      else:
        value = self.readValue(each, wanted)
      if wanted is not None and not CuteValue.fits(value, wanted):
        infoSpec = """Value %d of the D-Bus signal '%s' is %r, and %r
        takes a '%s' there."""
        info = infoSpec % (index, member, value, function,
                           getattr(wanted, '__name__', wanted))
        raise TypeError(' '.join(info.split()))
      values.append(value)
    if self.__receiver_takes_message__:
      function(*values[:len(types)], message)
      return
    function(*values[:Signal._countTaken(function, len(values))])
