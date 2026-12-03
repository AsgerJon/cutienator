"""Property is a property of Python that Qt and D-Bus know the type of."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import inspect
import weakref
from typing import TYPE_CHECKING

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

  What to expect
  --------------

  - With a setter, other programs may set it; without, it is read
    only, as D-Bus says.
  - Each time it is set, through its setter, the objects watching are
    told, so an object on D-Bus sends 'PropertiesChanged', as D-Bus
    standards as MPRIS ask: clients see the new value at once.
  - A type no property takes raises TypeError where the object is put
    on D-Bus; see 'DBusTypes'.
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, type_: Any = None, fget: Optional[Callable] = None,
               fset: Optional[Callable] = None,
               fdel: Optional[Callable] = None,
               doc: Optional[str] = None) -> None:
    """
    The type and the functions, as PySide6's 'Property' takes them;
    '@Property' bare over the getter takes its return hint.

    Raises
    ------

    TypeError
      Neither a type is given nor a getter with a return hint.
    """
    if fget is None and callable(type_) and not isinstance(type_, type) \
        and getattr(type_, '__origin__', None) is None:
      #  '@Property' bare over the getter.
      type_, fget = None, type_
    property.__init__(self, fget, fset, fdel, doc)
    self.__property_type__ = type_
    self.__property_watchers__ = dict()  # type: Dict[int, List[Callable]]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __call__(self, fget: Callable) -> Property:
    """'@Property(str)' over the getter: a property of that type."""
    return Property(self.__property_type__, fget, self.fset, self.fdel,
                    self.__doc__)

  def __set_name__(self, owner: type, name: str) -> None:
    """Notes the name the property is set at."""
    self.__property_name__ = name

  def __set__(self, instance: Any, value: Any) -> None:
    """Sets the value through the setter, then tells what watches the
    object."""
    property.__set__(self, instance, value)
    for watcher in [*self.__property_watchers__.get(id(instance), ())]:
      watcher(self.getPropertyName(), instance)

  def getter(self, fget: Callable) -> Property:
    """A copy with another getter, the type kept."""
    return Property(self.__property_type__, fget, self.fset, self.fdel,
                    self.__doc__)

  def setter(self, fset: Callable) -> Property:
    """A copy with a setter, the type kept."""
    return Property(self.__property_type__, self.fget, fset, self.fdel,
                    self.__doc__)

  def deleter(self, fdel: Callable) -> Property:
    """A copy with a deleter, the type kept."""
    return Property(self.__property_type__, self.fget, self.fset, fdel,
                    self.__doc__)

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
    hint = inspect.signature(self.fget).return_annotation \
        if self.fget is not None else inspect.Signature.empty
    if hint is inspect.Signature.empty:
      infoSpec = """The property '%s' has no type: write it,
      '@Property(str)', or hint what its getter gives back."""
      raise TypeError(' '.join((infoSpec % self.getPropertyName()).split()))
    if isinstance(hint, str):
      space = dict(getattr(self.fget, '__globals__', {}))
      if owner is not None:
        space.setdefault(owner.__name__, owner)
      try:
        hint = eval(hint, space)
      except Exception as exception:
        infoSpec = """The return hint '%s' of the property '%s' cannot be
        read: %s"""
        info = infoSpec % (hint, self.getPropertyName(), exception)
        raise TypeError(' '.join(info.split())) from exception
    return hint

  def isWritable(self) -> bool:
    """Says whether the property has a setter."""
    return self.fset is not None

  def watch(self, instance: Any, watcher: Callable) -> None:
    """Calls 'watcher' with the name of the property and the object each
    time the property of the object is set."""
    key = id(instance)
    if key not in self.__property_watchers__:
      self.__property_watchers__[key] = []
      weakref.finalize(instance, self.__property_watchers__.pop, key, None)
    watchers = self.__property_watchers__[key]
    if watcher not in watchers:
      watchers.append(watcher)

  def unwatch(self, instance: Any, watcher: Callable) -> None:
    """Stops calling 'watcher' for the object."""
    watchers = self.__property_watchers__.get(id(instance), [])
    if watcher in watchers:
      watchers.remove(watcher)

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
