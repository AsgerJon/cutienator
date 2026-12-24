"""Property is a Field of worktoy with a type, which Qt, QML and D-Bus
know."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import inspect
import weakref
from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.utilities import maybe
from worktoy.waitaminute import TypeException
from worktoy.waitaminute.desc import ProtectedError, ReadOnlyError

from ..occult import Rituals
from ._bytes_like import BytesLike
from ._slot import Slot

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, List, Optional, Set, Tuple


class Property(Field):
  """
  A 'Field' of worktoy with a type: a property of Qt, as 'Q_PROPERTY' of
  C++ declares one. QML reads and writes it, and an object put on D-Bus
  offers it to other programs.

  It is written as a Field is, the getter and the setter found by their
  names in the class of the object:

    class Dial(QWidget):
      angleChanged = Signal()
      angle = Property(float, notify=angleChanged)

      @angle.GET
      def _getAngle(self) -> float:
        return self.__angle_value__

      @angle.SET
      def _setAngle(self, angle: float) -> None:
        self.__angle_value__ = angle
        self.angleChanged.emit()

  and has what a Field has: 'preGet', 'onGet', 'preSet', 'onSet',
  'DELETE' and the others, run whoever reads or sets it, Qt and QML too.
  A class built on 'Dial' that writes '_getAngle' anew has its own asked.

  Or it is written as PySide6 has it:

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

  or 'Volume = Property(float, getVolume, setVolume)'. The functions
  given so are called themselves, whatever a class built on 'Player'
  has by their names. '@Property' bare takes the type of the getter's
  return hint, and 'Property()' that of the one 'GET' marks. In Python
  each is read and set as any attribute: 'player.Volume'.

  In QML, where the object is handed over by 'setContextProperty' or its
  class is a type of QML by 'qmlRegisterType':

    Text { text: player.PlaybackStatus }

  A property names the signal its class emits as it changes, as Qt's
  'NOTIFY' and PySide6's 'notify'. By it alone QML learns of a change:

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
    only, as D-Bus says, and setting it raises worktoy's ReadOnlyError,
    an AttributeError.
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
  - One that holds an object names its class, '@Property(Shoe)', and QML
    reaches into it: 'Host { shoe.size: 12 }'. An object of another class is
    refused there, and by 'setProperty'.
  - Qt knows the property in every class built on QObject, and whatever
    goes by the name of a property finds it: 'QObject.property' and
    'setProperty', 'QPropertyAnimation(dial, b'angle')', a style sheet's
    'qproperty-angle', 'QState.assignProperty'. Each comes to the getter
    and the setter.
  - Only in a class built on QDBusInterface does it stay with Python and
    D-Bus: each object of it tells Qt itself what the other program
    offers. A class built on QQmlPropertyMap has it beside what is put
    into the map, as a class moc wrote has.
  - The types Qt is told of are those of a signal or slot of a program;
    see 'Slot'. Another, or none, raises TypeError with the class.
  - What the getter or setter raises while QML asks is raised where
    Python was, as for a slot; QML reads an empty value then.
  - 'constant=True' says it never changes, so QML does not warn that it
    names no signal. 'freset' is a function setting it back, which QML
    calls for 'player.Volume = undefined'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Private Variables
  #  The type, and what watches each object, by the identity of the
  #  object, let go of when the object goes.
  __property_type__ = None
  __property_watchers__ = None
  #  The functions given as PySide6 has them, '@angle.setter' and its
  #  like: they bear the name of the property itself, at which the class
  #  has the property, so they are held and never looked up.
  fget = None  # type: Optional[Callable]
  fset = None  # type: Optional[Callable]
  fdel = None  # type: Optional[Callable]
  #  The text 'doc' was given; without one it is that of the getter.
  __written_doc__ = None  # type: Optional[str]
  #  The getter 'GET' marked, for its return hint and its text alone.
  __marked_getter__ = None  # type: Optional[Callable]
  #  The signal telling of each change, or None; and the connection made
  #  to it for each object watched, by its identity.
  __property_notify__ = None
  __notify_links__ = None
  #  The function setting it back, or None, and what else is said of it:
  #  a letter each, as 'cuteAddProperty' of the ritual file
  #  'cute_slot_object' reads them.
  __property_reset__ = None
  __property_words__ = ''
  #  The properties of the extra method lists of the classes of programs,
  #  by the address of the list and the place in it: the name, the
  #  property, its type in Python, the number QMetaType gives its type,
  #  and the function reading a value of it, once one was set.
  __property_entries__ = dict()  # type: Dict[Tuple[int, int], List[Any]]
  #  The lists of classes with a property, their own or of a class they are
  #  built on.
  __property_lists__ = set()  # type: Set[int]
  #  The classes of Qt whose objects each tell Qt themselves what they
  #  have, as what another program offers: a method list of a class of a
  #  program would hide that. (A QQmlPropertyMap of a class of a program
  #  is made on the list of its class, the ledger's P131.)
  __telling_classes__ = ('QDBusInterface',)
  #  What C++ calls for a property, made as the first one is known.
  __property_function__ = None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, type_: Any = None, fget: Optional[Callable] = None,
               fset: Optional[Callable] = None,
               fdel: Optional[Callable] = None,
               doc: Optional[str] = None, notify: Any = None, *,
               freset: Optional[Callable] = None, constant: bool = False,
               final: bool = False, user: bool = False,
               designable: bool = True, scriptable: bool = True,
               stored: bool = True) -> None:
    """
    The type and the functions, as PySide6's 'Property' takes them;
    '@Property' bare over the getter takes its return hint. The words
    after 'notify' are those of Qt's 'Q_PROPERTY': 'constant' for one that
    never changes, 'final' for one no class built on this one may declare
    again, 'user' for the one a user edits, 'designable', 'scriptable' and
    'stored' to take it out of Qt Designer, of QML and of what is saved.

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
    Field.__init__(self)
    self.fget, self.fset, self.fdel = fget, fset, fdel
    self.__written_doc__ = doc
    self.__doc__ = doc
    if doc is None and fget is not None:
      self.__doc__ = fget.__doc__
    self.__property_type__ = type_
    self.__property_notify__ = notify
    self.__property_reset__ = freset
    self.__property_words__ = ''.join(letter for letter, said in (
        ('c', constant), ('f', final), ('u', user), ('d', designable),
        ('s', scriptable), ('t', stored)) if said)
    self.__property_watchers__ = dict()  # type: Dict[int, List[Callable]]
    self.__notify_links__ = dict()  # type: Dict[int, Any]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __call__(self, fget: Callable) -> Property:
    """'@Property(str)' over the getter: a property of that type."""
    return self._again(fget, self.fset, self.fdel)

  def GET(self, callMeMaybe: Callable) -> Callable:
    """'@angle.GET' over the getter, as of every Field; its return hint
    is the type of the property where none is written."""
    _, getter = self._peelCallback(callMeMaybe)
    self.__marked_getter__ = getter
    if self.__doc__ is None:
      self.__doc__ = getter.__doc__
    return Field.GET(self, callMeMaybe)

  def __instance_get__(self, instance: Any, owner: type,
                       **kwargs: Any) -> Any:
    """The value: what the getter held gives, else what the one 'GET'
    marked does."""
    if self.fget is None:
      return Field.__instance_get__(self, instance, owner, **kwargs)
    if not kwargs.get('_deleting', False):
      return self.fget(instance)
    #  Looked at before the value is deleted; none is no fault there.
    try:
      return self.fget(instance)
    except Exception:
      return None

  def __instance_set__(self, instance: Any, value: Any,
                       **kwargs: Any) -> None:
    """Sets the value through the setter held, and each 'SET' marked.

    Raises
    ------

    ReadOnlyError
      There is neither.
    """
    if not self.isWritable():
      raise ReadOnlyError(instance, self, value)
    if self.fset is not None:
      self.fset(instance, value)
    if self._getSetterKeys():
      Field.__instance_set__(self, instance, value, **kwargs)

  def __instance_delete__(self, instance: Any, old: Any = None,
                          **kwargs: Any) -> None:
    """Deletes the value through the deleter held, and each 'DELETE'
    marked.

    Raises
    ------

    ProtectedError
      There is neither.
    """
    if self.fdel is None and not self._getDeleterKeys():
      raise ProtectedError(instance, self, old)
    if self.fdel is not None:
      self.fdel(instance)
    if self._getDeleterKeys():
      Field.__instance_delete__(self, instance, old, **kwargs)

  def hookOnSet(self, instance: Any, value: Any, **kwargs: Any) -> None:
    """After each setting: what 'onSet' marked, then what watches the
    object, when no signal tells of its changes."""
    Field.hookOnSet(self, instance, value, **kwargs)
    if self.__property_notify__ is None:
      self._tellWatchers(instance)

  def clone(self) -> Property:
    """A copy to stand in another class, as of every Field; nothing
    watches it yet."""
    made = Field.clone(self)
    made.__property_watchers__ = dict()
    made.__notify_links__ = dict()
    return made

  def getter(self, fget: Callable) -> Property:
    """A copy with another getter, the type kept."""
    return self._again(fget, self.fset, self.fdel)

  def setter(self, fset: Callable) -> Property:
    """A copy with a setter, the type kept."""
    return self._again(self.fget, fset, self.fdel)

  def deleter(self, fdel: Callable) -> Property:
    """A copy with a deleter, the type kept."""
    return self._again(self.fget, self.fset, fdel)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getPropertyName(self) -> str:
    """Gives the name the property is set at in its class, or that of
    its getter."""
    if self.__field_name__ is not None:
      return self.__field_name__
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
    getter = maybe(self.fget, self.__marked_getter__)
    hint = Slot.readSignature(getter).return_annotation \
        if getter is not None else inspect.Signature.empty
    if hint is inspect.Signature.empty:
      infoSpec = """The property '%s' has no type: write it,
      '@Property(str)', or hint what its getter gives back."""
      raise TypeError(' '.join((infoSpec % self.getPropertyName()).split()))
    space = dict(getattr(getter, '__globals__', {}))
    if owner is not None:
      space.setdefault(owner.__name__, owner)
    #  Twice, as 'Slot._evalHint' does, for one in quotes.
    for _ in range(2):
      text = Slot.hintText(hint)
      if text is None:
        break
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

  def isReadable(self) -> bool:
    """Says whether the property has a getter."""
    return self.fget is not None or self.__get_key__ is not None

  def isWritable(self) -> bool:
    """Says whether the property has a setter."""
    return self.fset is not None or bool(self._getSetterKeys())

  def getReset(self) -> Optional[Callable]:
    """Gives the function setting the property back, or None."""
    return self.__property_reset__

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

  def _again(self, fget: Optional[Callable], fset: Optional[Callable],
             fdel: Optional[Callable]) -> Property:
    """A copy with these functions and all else that is said of it, what
    'GET', 'SET' and the hooks marked too."""
    made = self.clone()
    made.fget, made.fset, made.fdel = fget, fset, fdel
    if fget is not None:
      made.__doc__ = maybe(made.__written_doc__, fget.__doc__)
    return made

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
    signal = getattr(instance, name)
    self.__notify_links__[id(instance)] = signal._connectForGood(changed)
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def findKnown(objectClass: type) -> Dict[str, Property]:
    """Gives the properties of a class Qt is told of, by name: all of
    them, and none in a class built on one of '__telling_classes__'."""
    found = Property.findProperties(objectClass)
    if found and Property.tellsItself(objectClass):
      return {}
    return found

  @staticmethod
  def tellsItself(objectClass: type) -> bool:
    """Says whether each object of a class tells Qt itself what it has,
    as a QDBusInterface tells what the other program offers: a class
    built on one of '__telling_classes__'."""
    for holder in objectClass.__mro__:
      if vars(holder).get(
          '__qt_class__', None) in Property.__telling_classes__:
        return True
    return False

  def findTypeName(self, objectClass: type, signals: Dict[str, int]) -> str:
    """
    Gives the name of the type of C++ Qt is told the property is of, in the
    extra method list of a class. One that holds an object names the class of
    it, as '@Property(Shoe)' is of 'Shoe_1*': QML asks that for what
    'shoe.size: 12' sets, and refuses another object there; see
    'Signal.findObjectType' (by hand on 2026-12-23, the ledger's P254).
    'signals' as 'writeLine' takes them.

    A property told by a signal another list holds, which hands over the
    object, stays 'QObject*': Qt looks that signal up by its argument, which
    is one.

    Raises
    ------

    TypeError
      The property has no type, or one Qt cannot be told of.
    """
    from ..QtCore import QObject
    from ._signal import Signal
    kind = self.getPropertyType(objectClass)
    typeName = Signal._typeNameOf(kind)
    if typeName != 'QObject*' or not (
        isinstance(kind, type) and issubclass(kind, QObject)):
      return typeName
    notify = self.__property_notify__
    if notify is not None and notify.getFieldName() not in signals and any(
        len(form) == 1 for form in notify.getForms()):
      return typeName
    return Signal.findObjectType(kind)[1]

  def writeLine(self, objectClass: type, typeName: str,
                signals: Dict[str, int]) -> str:
    """
    Gives the line of the property for the extra method list of a class;
    see 'cuteAddProperty' of the ritual file 'cute_slot_object'. 'typeName'
    is what 'findTypeName' gives for the class, 'signals' has the place of
    each signal of a program the list itself holds.
    """
    name = self.getPropertyName()
    kind = self.getPropertyType(objectClass)
    #  QML changes a list of objects through its struct alone, as a list
    #  property of C++ has no WRITE ('QQmlListProperty[Page]').
    writable = self.isWritable() and getattr(
        kind, '__give_qml_list__', None) is None
    words = ''.join(letter for letter, there in (
        ('r', self.isReadable()), ('w', writable),
        ('e', self.__property_reset__ is not None)) if there)
    notify = ''
    if self.__property_notify__ is not None:
      notify = self.__property_notify__.getFieldName()
      notify = signals.get(notify, notify)
    return 'p%s\t%s\t%s%s\t%s' % (
        name, typeName, words, self.__property_words__, notify)

  @classmethod
  def noteList(cls, objectClass: type, meta: int, own: List[Property],
               typeNames: List[str]) -> None:
    """
    Notes the properties an extra method list just made holds, in their
    order, with the type of C++ each has there, see 'findTypeName', and has
    C++ come here for them.

    Raises
    ------

    TypeError
      The signal a property names is not one Qt can tell its changes by:
      neither the class has it nor one it is built on, or it hands over
      something other than nothing or the value.
    """
    if cls.findKnown(objectClass):
      cls.__property_lists__.add(meta)
    if not own:
      return
    lost = Rituals.callFrom(
        'QtCore', 'ritual_cute_unnotified_property', meta)
    if lost >= 0:
      infoSpec = """Qt cannot tell the changes of the property '%s' of '%s'
      by the signal '%s': it is no signal of the class, or a class it is
      built on has it with other arguments than none or the value."""
      info = infoSpec % (
          own[lost].getPropertyName(), objectClass.__name__,
          own[lost].getNotify().getFieldName())
      raise TypeError(' '.join(info.split()))
    if cls.__property_function__ is None:
      callType = ctypes.CFUNCTYPE(
          None, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_int,
          ctypes.c_int, ctypes.c_void_p)
      function = callType(cls._callProperty)
      type.__setattr__(cls, '__property_function__', function)
      Rituals.callFrom(
          'QtCore', 'ritual_cute_set_property_call',
          ctypes.cast(function, ctypes.c_void_p).value)
    for place, (held, typeName) in enumerate(zip(own, typeNames)):
      given = held.getPropertyType(objectClass)
      typeId = Rituals.callFrom(
          'QtCore', 'ritual_cute_type_id', typeName.encode())
      if not typeId:
        infoSpec = """The property '%s' of '%s' is of the type '%s' of C++,
        which Qt does not know by its name."""
        info = infoSpec % (
            held.getPropertyName(), objectClass.__name__, typeName)
        raise TypeError(' '.join(info.split()))
      cls.__property_entries__[(meta, place)] = [
          held.getPropertyName(), held, given, typeId, None]

  @classmethod
  def isListed(cls, meta: int) -> bool:
    """Says whether an extra method list has properties, its own or of
    one it is built on."""
    return meta in cls.__property_lists__

  @classmethod
  def settleObject(cls, cuteObject: Any, meta: int) -> None:
    """
    Has the C++ object of a QObject answer for the properties of its
    extra method list, where it has any.

    Raises
    ------

    RuntimeError
      Qt tells what that very object has itself, so it has no place for
      properties of a program.
    """
    if not cls.isListed(meta):
      return
    if not Rituals.callFrom(
        'QtCore', 'ritual_cute_set_class_properties',
        cuteObject._addressAs('QObject'), meta):
      infoSpec = """The properties of '%s' cannot be given to its C++
      object: Qt tells itself which properties that object has."""
      info = infoSpec % type(cuteObject).__name__
      raise RuntimeError(' '.join(info.split()))

  @classmethod
  def _callProperty(cls, address: int, meta: int, place: int, asked: int,
                    args: int) -> None:
    """
    Reads, sets or resets a property of a program for Qt, by the property
    of that name of the object: a class built on it that declares it again
    has its own asked. 'asked' is 0 to read it into the place Qt gives, 1
    to set it to the value there, 2 to reset it. What is raised is kept by
    'Rituals.keepException', which raises it where Python was. While an
    exception is kept nothing is asked, as for a slot.
    """
    from ..QtCore import QObject
    from ._signal import Signal
    try:
      if Rituals.hasKeptException():
        return
      entry = cls.__property_entries__[(meta, place)]
      name, held, given, typeId, reader = entry
      cuteObject = QObject._cuteAt(address)
      if asked == 2:
        held.getReset()(cuteObject)
        return
      if asked == 1:
        if reader is None:
          entry[4] = reader = Signal._makeReader(
              given, typeId, False, True)
        setattr(cuteObject, name, reader(args, 0))
        return
      giving = getattr(given, '__give_qml_list__', None)
      if giving is not None:
        #  A list QML fills, 'QQmlListProperty[Page]': Qt is given the
        #  struct that reaches the list of Python.
        giving(args, address, cuteObject, name)
        return
      value = BytesLike.fit(given, getattr(cuteObject, name))
      if not Signal._fitsArgument(value, given):
        infoSpec = """The property '%s' of '%s' gave %r, and its type says
        '%s'."""
        info = infoSpec % (name, type(cuteObject).__name__, value,
                           getattr(given, '__name__', given))
        raise TypeError(' '.join(info.split()))
      Signal._giveBack(args, typeId, value, given, name)
    except BaseException as exception:
      Rituals.keepException(exception)
