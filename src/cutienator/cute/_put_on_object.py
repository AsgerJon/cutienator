"""PutOnObject is what a program puts on one object at a name of Qt."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from types import FunctionType
from typing import TYPE_CHECKING

from worktoy.dispatch import Dispatcher

from . import CuteHalves, YieldingDispatcher

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional, Set

#  What stands in a class at the name of a function.
FUNCTIONS = (Dispatcher, FunctionType, staticmethod, classmethod)


class PutOnObject:
  """
  What a program puts on one object at a name its class of Qt has a function
  at, as in Python:

    label = QLabel('Press me')
    label.mousePressEvent = self.onPress    # Qt calls 'self.onPress(event)'
    thread.run = work                       # and 'work()', in the thread
    del label.mousePressEvent               # Qt's own again

  It is for that object alone. Written by hand on 2026-12-23 (the ledger's
  P232, his word "press"). 'CuteMixin.__setattr__' and '__delattr__' ask
  this.

  What it does
  ------------

  - A function at a name Qt calls itself, one that is virtual in C++, is
    handed to Qt for the object, as one a class of a program writes is; see
    'CuteMixin._handToQt'. It is called with what Qt's own is, and without
    the object, as Python calls what is put on an object.
  - 'QLabel.mousePressEvent(label, event)' runs Qt's own, inside the function
    as well, and so does 'super().mousePressEvent(event)' in a class.
  - A function at any other name of Qt is what Python calls by that name on
    the object. Qt never calls those by name.
  - On an object of a class of a program anything else may be put there too:
    'self.parent = parent' and 'self.event = Switched()' are attributes of
    the program, and hide Qt's function on that object. Qt goes on calling
    its own.

  - On an object of a class of Qt itself a QObject may be put too, as in
    'window.layout = QVBoxLayout()': the program keeps it there.

  What is refused
  ---------------

  - Text, a number, None or a value of Qt on an object of a class of Qt
    itself, as in 'label.text = 'Hello'': it would hide 'text()' and change
    nothing Qt shows.
  - A function for an object Qt made itself, as 'tree.viewport()' gives it,
    at a name Qt calls itself: its C++ object can call no Python.
  - A signal, as 'button.clicked = f': connect to it.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def isFunction(value: Any) -> bool:
    """Says whether a value put at a name of Qt is a function: all that can
    be called but a class, which is an attribute as any other."""
    return callable(value) and not isinstance(value, type)

  @staticmethod
  def settleClass(cls: type) -> None:
    """Gives a class of a program just made its '__free_names__', empty; see
    'CuteMixin.__setattr__'. A class of Qt has none."""
    if '__qt_class__' not in vars(cls):
      type.__setattr__(cls, '__free_names__', set())

  @staticmethod
  def _isOfQt(cls: type, name: str) -> bool:
    """Says whether a class of cutienator that a class is, or is built on,
    has a function at a name; or whether Qt calls the name itself and Python
    cannot be handed it, as 'setupChildProcess' of a QProcess: a function put
    there is refused as one a class writes (by hand on 2026-12-25)."""
    return any(
        isinstance(vars(one).get(name, None), FUNCTIONS)
        or name in (vars(one).get('__virtual_left_out__', None) or ())
        for one in cls.__mro__ if CuteHalves.isOurs(one))

  @staticmethod
  def _findHeld(cls: type, name: str) -> Any:
    """Gives what Python finds at a name in a class, as it stands there, or
    None."""
    return next(
        (vars(one)[name] for one in cls.__mro__ if name in vars(one)), None)

  @staticmethod
  def findPut(target: Any, name: str) -> Optional[Any]:
    """Gives the function a program put on an object at a name, or None."""
    value = vars(target).get(name, None)
    return value if PutOnObject.isFunction(value) else None

  @staticmethod
  def namesOn(target: Any) -> Set[str]:
    """Gives the names a function was put at on an object, those of Qt and
    any other."""
    return {name for name, value in list(vars(target).items())
            if not name.startswith('_') and PutOnObject.isFunction(value)}

  @staticmethod
  def prepare(target: Any, name: str, value: Any) -> None:
    """
    Gets an object ready for a value about to be set at a name: a function at
    a name of Qt is handed to Qt, or the one that was there taken back, and
    Python is to find there what is on the object. Any other name needs
    nothing. Which names of a class are Qt's is asked once and kept on the
    class. A name at which no object of a class of a program has a function
    goes among its '__free_names__', and this is not asked of it again until
    one is put there.

    Parameters
    ----------

    target : Any
      The cute object.

    name : str
      The name.

    value : Any
      What is to be put there.

    Raises
    ------

    AttributeError
      It is no function and no QObject, and the object is of a class of Qt
      itself.

    RuntimeError
      It is a function at a name Qt calls itself, and Qt made the object. Or
      Qt has removed the C++ object.

    NotImplementedError
      Qt calls the name itself, and cutienator cannot hand it to Python.
    """
    cls = type(target)
    ofQt = '__qt_class__' in vars(cls)
    free = vars(cls).get('__free_names__', None)
    known = vars(cls).get('__names_of_qt__', None)
    if known is None:
      known = dict()
      type.__setattr__(cls, '__names_of_qt__', known)
    try:
      isOfQt = known[name]
    except KeyError:
      isOfQt = known[name] = PutOnObject._isOfQt(cls, name)
    if isOfQt is False:
      if free is not None:
        free.add(name)
      return
    held = PutOnObject._findHeld(cls, name)
    if not isinstance(held, FUNCTIONS) and hasattr(type(held), '__set__'):
      #  A property of a class of the program, which sets itself.
      return
    isFunction = PutOnObject.isFunction(value)
    wasFunction = PutOnObject.findPut(target, name) is not None
    if isFunction:
      if free is not None:
        #  From here on each value put there takes this road: it may stand in
        #  the place of a function Qt has.
        free.discard(name)
        known[name] = None
      target._handToQt(name)
    elif ofQt and not getattr(type(value), '__watched_by_qt__', False):
      PutOnObject._refuse(target, name, value)
    if type(held) is Dispatcher:
      held.__class__ = YieldingDispatcher
    if wasFunction and not isFunction:
      target._takeFromQt(name)
    elif free is not None and known[name] is not None:
      free.add(name)

  @staticmethod
  def _refuse(target: Any, name: str, value: Any) -> None:
    """
    Refuses a value that is no function at a name of Qt, on an object of a
    class of Qt.

    Raises
    ------

    AttributeError
      Always.
    """
    cls = type(target)
    setter = 'set%s%s' % (name[:1].upper(), name[1:])
    hint = 'Call it'
    if name in vars(target):
      hint = "'del' takes off what was put there"
    elif any(setter in vars(one) for one in cls.__mro__):
      hint = "'%s(...)' sets what it gives" % setter
    infoSpec = """'%s' is a function of Qt's %s. Put there, this '%s' would
    hide it from Python on this one object, and change nothing in Qt. %s."""
    info = infoSpec % (name, cls.__name__, type(value).__name__, hint)
    raise AttributeError(' '.join(info.split()))
