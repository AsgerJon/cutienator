"""DBusTranslator is what every translator of a service has in common."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from ._d_bus_fault import DBusFault
from ._d_bus_typed import DBusTyped

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, List, Tuple

#  The interface of D-Bus every object offers its properties by, and the
#  errors a translator answers with.
PROPERTIES = 'org.freedesktop.DBus.Properties'
UNKNOWN_METHOD = 'org.freedesktop.DBus.Error.UnknownMethod'
UNKNOWN_PROPERTY = 'org.freedesktop.DBus.Error.UnknownProperty'
READ_ONLY = 'org.freedesktop.DBus.Error.PropertyReadOnly'


class DBusTranslator:
  """
  What every translator of 'DBusTranslators' has in common: it speaks
  for a service of D-Bus where no D-Bus runs, with the system's own
  means; see the translators of cutienator, as 'LoginTranslator'.

  A translator writes what it offers in three tables of its class, each
  member with its interface and signatures, as a description of D-Bus
  gives them:

    __offered_methods__ = {'Lock': [(SCREEN_SAVER, [], [])]}
    __offered_signals__ = {'ActiveChanged': (SCREEN_SAVER, ['b'])}
    __offered_properties__ = {'Volume': (PLAYER, 'd', True)}

  and writes 'callMethod' for its methods, 'readProperty' and
  'writeProperty' for its properties. What it gives here:

  - 'describe' and 'call', as 'DBusRemote' asks a translator; a call of
    'org.freedesktop.DBus.Properties' ('Get', 'Set', 'GetAll') is served
    from the table of properties.
  - 'subscribe' and 'unsubscribe', as 'QDBusConnection.connect' and
    'disconnect' of a connection that is not connected listen to a
    signal of the service; 'emitSignal' hands a signal to each function
    listening, and 'emitChanged' sends 'PropertiesChanged'.

  This file is written by hand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  What the service offers; see the class.
  __offered_methods__ = dict()  # type: Dict[str, List[tuple]]
  __offered_signals__ = dict()  # type: Dict[str, tuple]
  __offered_properties__ = dict()  # type: Dict[str, tuple]

  #  Private Variables
  #  The functions listening for signals, each with the path, interface
  #  and member it listens for, empty for any.
  __signal_listeners__ = None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _getListeners(self) -> List[Tuple[str, str, str, Callable]]:
    """Gives the functions listening for signals, made at the first
    ask."""
    if self.__signal_listeners__ is None:
      self.__signal_listeners__ = []
    return self.__signal_listeners__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def describe(self, interface: str) -> Dict[str, Dict[str, Any]]:
    """Gives what the service offers, as 'DBusRemote' reads it, of the
    interface, or of every interface for none."""

    def wanted(name: str) -> bool:
      return not interface or name == interface

    methods = {}  # type: Dict[str, List[tuple]]
    for name, forms in self.__offered_methods__.items():
      kept = [form for form in forms if wanted(form[0])]
      if kept:
        methods[name] = kept
    signals = {name: entry
               for name, entry in self.__offered_signals__.items()
               if wanted(entry[0])}
    properties = {name: entry
                  for name, entry in self.__offered_properties__.items()
                  if wanted(entry[0])}
    if wanted(PROPERTIES) and self.__offered_properties__:
      signals.setdefault('PropertiesChanged',
                         (PROPERTIES, ['s', 'a{sv}', 'as']))
    return dict(methods=methods, properties=properties, signals=signals)

  def call(self, interface: str, member: str,
           values: List[Any]) -> List[Any]:
    """
    Does a call of the service and gives the values of its answer: one
    of 'org.freedesktop.DBus.Properties' from the table of properties,
    else through 'callMethod'.

    Raises
    ------

    DBusFault
      No method or property of the name, a property read only, or the
      system could not do it.
    """
    if interface == PROPERTIES:
      return self._callProperties(member, values)
    forms = self.__offered_methods__.get(member, None)
    if forms is None or (interface and all(
        form[0] != interface for form in forms)):
      raise DBusFault(UNKNOWN_METHOD, 'No method %r of %s.' % (
          member, interface or type(self).__name__))
    return self.callMethod(member, values)

  def callMethod(self, member: str, values: List[Any]) -> List[Any]:
    """
    Does a call of a method the service offers and gives the values of
    its answer; written by each translator with methods.

    Raises
    ------

    DBusFault
      The translator offers no method of the name.
    """
    raise DBusFault(UNKNOWN_METHOD, 'No method %r of %s.' % (
        member, type(self).__name__))

  def readProperty(self, name: str) -> Any:
    """
    Gives the value of a property the service offers; written by each
    translator with properties.

    Raises
    ------

    DBusFault
      The translator offers no property of the name.
    """
    raise DBusFault(UNKNOWN_PROPERTY, 'No property %r.' % (name,))

  def writeProperty(self, name: str, value: Any) -> None:
    """
    Sets a property the service offers as written to; written by each
    translator with such a property.

    Raises
    ------

    DBusFault
      The property is read only.
    """
    raise DBusFault(READ_ONLY, 'The property %r is read only.' % (name,))

  def subscribe(self, path: str, interface: str, member: str,
                handler: Callable) -> bool:
    """Listens for a signal of the service: 'handler' gets its values,
    as a list, each time it comes. An empty path, interface or member
    listens for any."""
    self._getListeners().append((path, interface, member, handler))
    self.listenersChanged()
    return True

  def unsubscribe(self, handler: Callable) -> bool:
    """Stops a function listening; False when it did not."""
    listeners = self._getListeners()
    kept = [entry for entry in listeners if entry[3] is not handler]
    self.__signal_listeners__ = kept
    self.listenersChanged()
    return len(kept) != len(listeners)

  def hasListeners(self) -> bool:
    """Says whether any function listens for a signal of the service."""
    return bool(self._getListeners())

  def listenersChanged(self) -> None:
    """Called when a function starts or stops listening, for a
    translator that watches the system only while one listens."""

  def emitSignal(self, path: str, interface: str, member: str,
                 values: List[Any]) -> None:
    """Hands a signal of the service to each function listening for
    it; what one raises is raised where Python is, as for any signal."""
    for wantPath, wantInterface, wantMember, handler in [
        *self._getListeners()]:
      if wantPath and wantPath != path:
        continue
      if wantInterface and wantInterface != interface:
        continue
      if wantMember and wantMember != member:
        continue
      handler([*values])

  def emitChanged(self, path: str, interface: str,
                  names: List[str]) -> None:
    """Sends 'PropertiesChanged' for properties of an interface, with
    their values now."""
    changed = {name: self.readProperty(name) for name in names}
    self.emitSignal(path, PROPERTIES, 'PropertiesChanged',
                    [interface, changed, []])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PRIVATE METHODS  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _callProperties(self, member: str, values: List[Any]) -> List[Any]:
    """
    Serves 'Get', 'Set' and 'GetAll' of 'org.freedesktop.DBus.
    Properties' from the table of properties.

    Raises
    ------

    DBusFault
      No such method or property, or a property read only.
    """
    offered = self.__offered_properties__
    if member == 'GetAll' and len(values) == 1:
      return [{name: self.readProperty(name)
               for name, entry in offered.items()
               if not values[0] or entry[0] == values[0]}]
    if member not in ('Get', 'Set') or len(values) != (
        2 if member == 'Get' else 3):
      raise DBusFault(UNKNOWN_METHOD,
                      'No method %r of %s.' % (member, PROPERTIES))
    entry = offered.get(values[1], None)
    if entry is None or (values[0] and entry[0] != values[0]):
      raise DBusFault(UNKNOWN_PROPERTY, 'No property %r of %r.' % (
          values[1], values[0]))
    if member == 'Get':
      return [self.readProperty(values[1])]
    if not entry[2]:
      raise DBusFault(READ_ONLY,
                      'The property %r is read only.' % (values[1],))
    value = values[2]
    if isinstance(value, DBusTyped):
      value = value.getValue()
    self.writeProperty(values[1], value)
    return []
