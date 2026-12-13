"""Property is a property of Python with a type, which D-Bus offers."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import inspect
import weakref
from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException

from ._slot import Slot

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, List, Optional


class Property(property):
  """
  A property of Python with a type, as PySide6 writes one, for an
  object of a program put on D-Bus, which offers it to other programs
  as a property of its interface:

    class Player(QObject):

      @Property(str)
      def PlaybackStatus(self) -> str:
        return self.status

      @Property(float)
      def Volume(self) -> float:
        return self.volume

      @Volume.setter
      def Volume(self, value: float) -> None:
        self.volume = value

  or 'Volume = Property(float, getVolume, setVolume)'. '@Property' bare
  takes the type of the getter's return hint. In Python it is a plain
  property: 'player.Volume'.

  A property that changes with no setter called, as the status of a
  player, names the signal its class emits as it changes, as Qt's
  'NOTIFY' and PySide6's 'notify':

    class Player(QObject):
      statusChanged = Signal()

      @Property(str, notify=statusChanged)
      def PlaybackStatus(self) -> str:
        return self.status

      def play(self) -> None:
        self.status = 'Playing'
        self.statusChanged.emit()

  What to expect
  --------------

  - With a setter, other programs may set it; without, it is read
    only, as D-Bus says.
  - Each time it changes, the objects watching are told, so an object
    on D-Bus sends 'PropertiesChanged', as D-Bus standards as MPRIS
    ask: clients see the new value at once. With 'notify', a change is
    each emission of the signal, as in Qt, and setting the property
    tells nothing more, so a setter that emits it is not told twice;
    without, a change is each setting.
  - 'notify' is a signal of the class, declared before the property;
    anything else raises worktoy's TypeException.
  - A type no property takes raises TypeError where the object is put
    on D-Bus; see 'DBusTypes'.
  - Qt's own system of properties does not know it: the meta-object of
    the object has no such property ('indexOfProperty' gives -1), and
    'QObject.property' and 'setProperty' of its name read and set a
    dynamic property of Qt, apart from it. Read and set it in Python.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Private Variables
  #  The type, the name the property is set at in its class, and what
  #  watches each object, by the identity of the object, let go of when
  #  the object goes.
  __property_type__ = None
  __property_name__ = None
  __property_watchers__ = None
  #  The signal telling of each change, or None; and the connection made
  #  to it for each object watched, by its identity.
  __property_notify__ = None
  __notify_links__ = None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, type_: Any = None, fget: Optional[Callable] = None,
               fset: Optional[Callable] = None,
               fdel: Optional[Callable] = None,
               doc: Optional[str] = None, notify: Any = None) -> None:
    """
    The type and the functions, as PySide6's 'Property' takes them;
    '@Property' bare over the getter takes its return hint.

    Raises
    ------

    TypeError
      Neither a type is given nor a getter with a return hint.

    TypeException
      'notify' is not a signal.
    """
    from ._signal import Signal
    if notify is not None and not isinstance(notify, Signal):
      raise TypeException('notify', notify, Signal)
    if fget is None and callable(type_) and not isinstance(type_, type) \
        and getattr(type_, '__origin__', None) is None:
      #  '@Property' bare over the getter.
      type_, fget = None, type_
    property.__init__(self, fget, fset, fdel, doc)
    self.__property_type__ = type_
    self.__property_notify__ = notify
    self.__property_watchers__ = dict()  # type: Dict[int, List[Callable]]
    self.__notify_links__ = dict()  # type: Dict[int, Any]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __call__(self, fget: Callable) -> Property:
    """'@Property(str)' over the getter: a property of that type."""
    return Property(self.__property_type__, fget, self.fset, self.fdel,
                    self.__doc__, self.__property_notify__)

  def __set_name__(self, owner: type, name: str) -> None:
    """Notes the name the property is set at."""
    self.__property_name__ = name

  def __set__(self, instance: Any, value: Any) -> None:
    """Sets the value through the setter, then tells what watches the
    object, when no signal tells of its changes."""
    property.__set__(self, instance, value)
    if self.__property_notify__ is None:
      self._tellWatchers(instance)

  def getter(self, fget: Callable) -> Property:
    """A copy with another getter, the type kept."""
    return Property(self.__property_type__, fget, self.fset, self.fdel,
                    self.__doc__, self.__property_notify__)

  def setter(self, fset: Callable) -> Property:
    """A copy with a setter, the type kept."""
    return Property(self.__property_type__, self.fget, fset, self.fdel,
                    self.__doc__, self.__property_notify__)

  def deleter(self, fdel: Callable) -> Property:
    """A copy with a deleter, the type kept."""
    return Property(self.__property_type__, self.fget, self.fset, fdel,
                    self.__doc__, self.__property_notify__)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getPropertyName(self) -> str:
    """Gives the name the property is set at in its class, or that of
    its getter."""
    if self.__property_name__ is not None:
      return self.__property_name__
    return getattr(self.fget, '__name__', '')

  def getPropertyType(self, owner: Optional[type] = None) -> Any:
    """
    Gives the type of the property: the one given, else the return hint
    of the getter, read in its module.

    Raises
    ------

    TypeError
      Neither is there, or the hint cannot be read.
    """
    if self.__property_type__ is not None:
      return self.__property_type__
    hint = Slot.readSignature(self.fget).return_annotation \
        if self.fget is not None else inspect.Signature.empty
    if hint is inspect.Signature.empty:
      infoSpec = """The property '%s' has no type: write it,
      '@Property(str)', or hint what its getter gives back."""
      raise TypeError(' '.join((infoSpec % self.getPropertyName()).split()))
    text = Slot.hintText(hint)
    if text is not None:
      space = dict(getattr(self.fget, '__globals__', {}))
      if owner is not None:
        space.setdefault(owner.__name__, owner)
      try:
        hint = eval(text, space)
      except Exception as exception:
        infoSpec = """The return hint '%s' of the property '%s' cannot be
        read: %s"""
        info = infoSpec % (text, self.getPropertyName(), exception)
        raise TypeError(' '.join(info.split())) from exception
    return hint

  def getNotify(self) -> Any:
    """Gives the signal telling of each change, or None."""
    return self.__property_notify__

  def isWritable(self) -> bool:
    """Says whether the property has a setter."""
    return self.fset is not None

  def watch(self, instance: Any, watcher: Callable) -> None:
    """Calls 'watcher' with the name of the property and the object each
    time the property of the object changes: each emission of its
    'notify' signal, else each setting."""
    key = id(instance)
    if key not in self.__property_watchers__:
      self.__property_watchers__[key] = []
      weakref.finalize(instance, self.__property_watchers__.pop, key, None)
    watchers = self.__property_watchers__[key]
    if watcher not in watchers:
      watchers.append(watcher)
    if self.__property_notify__ is not None and (
        key not in self.__notify_links__):
      self._linkNotify(instance)

  def unwatch(self, instance: Any, watcher: Callable) -> None:
    """Stops calling 'watcher' for the object."""
    key = id(instance)
    watchers = self.__property_watchers__.get(key, [])
    if watcher in watchers:
      watchers.remove(watcher)
    if not watchers and key in self.__notify_links__:
      connection = self.__notify_links__.pop(key)
      name = self.__property_notify__.getFieldName()
      getattr(instance, name).disconnect(connection)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PRIVATE METHODS  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _tellWatchers(self, instance: Any) -> None:
    """Tells each watcher of the object the property changed."""
    for watcher in [*self.__property_watchers__.get(id(instance), ())]:
      watcher(self.getPropertyName(), instance)

  def _linkNotify(self, instance: Any) -> None:
    """Connects the 'notify' signal of the object to the watchers, the
    object held weakly, so the connection keeps it from going."""
    held = weakref.ref(instance)
    name = self.__property_notify__.getFieldName()

    def changed(*_: Any) -> None:
      found = held()
      if found is not None:
        self._tellWatchers(found)

    #  Only the connection is kept: the signal of the object holds the
    #  object, which would never go.
    self.__notify_links__[id(instance)] = getattr(instance, name).connect(
        changed)
    weakref.finalize(instance, self.__notify_links__.pop, id(instance),
                     None)

  @staticmethod
  def findProperties(objectClass: type) -> Dict[str, Property]:
    """Gives the properties of a class, by name, those of the classes
    it is built on first."""
    found = {}  # type: Dict[str, Property]
    for holder in reversed(objectClass.__mro__):
      for name, member in vars(holder).items():
        if isinstance(member, Property):
          found[name] = member
    return found
