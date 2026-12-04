"""
QPropertyChangeHandler calls a function of Python as a property changes.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import threading
import weakref
from collections.abc import Callable
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ._q_untyped_bindable import QUntypedBindable

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Optional

#  Qt's 'QPropertyObserver::QPropertyObserver(ChangeHandler)', its
#  destructor, and 'void QUntypedBindable::observe(QPropertyObserver *)
#  const'.
OBSERVER_NEW = ('ritual_ZN17QPropertyObserverC1EPFvPS_P20QUntypedPropertyD'
                'ataE')
OBSERVER_DELETE = 'ritual_ZN17QPropertyObserverD1Ev'
OBSERVE = 'ritual_ZNK16QUntypedBindable7observeEP17QPropertyObserver'
#  The function of C Qt calls as an observed property changes: the
#  observer and the data of the property.
HANDLER_TYPE = ctypes.CFUNCTYPE(None, ctypes.c_void_p, ctypes.c_void_p)


class QPropertyChangeHandler(BaseObject):
  """
  Calls a function of Python each time a bindable property changes, for
  as long as it is held, as Qt's 'QPropertyChangeHandler<Functor>' does
  with a function of C++. Qt's is a pattern for one class for each kind
  of function, and so no class the dev tooling reads; this one class
  stands for all of them. What 'onValueChanged', 'subscribe' and
  'addNotifier' of a 'QUntypedBindable' or 'QBindable' give is one:

    handler = timer.bindableInterval().onValueChanged(
        lambda: print(timer.interval()))
    timer.setInterval(250)             # prints 250
    del handler                        # no more

  This file is written by hand.

  What to expect
  --------------

  - The function is called with nothing, as Qt calls its functor, after
    the property changed, by its setter or as its binding found a new
    value. It reads the property itself.
  - It is called for as long as the handler is held: when nothing holds
    it any more, the C++ observer behind it is removed and the function
    is called no more, as in C++ when it goes out of scope.
  - What the function raises is raised where Python was when Qt called
    it, by 'Rituals.keepException', as for every function Qt calls.
  - Qt's 'addNotifier' gives a 'QPropertyNotifier', which differs from a
    'QPropertyChangeHandler' only in holding its functor as a
    'std::function'; for a function of Python it is this class too.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The function of C every observer calls, made once and held here, as
  #  C++ keeps only its address; the function of Python of each observer,
  #  by the address of the observer.
  __handler_function__ = None
  __observed_functions__ = dict()  # type: Dict[int, Callable]
  __observed_lock__ = threading.Lock()

  #  Private Variables
  #  The address of the C++ observer; what removes it.
  __observer_address__ = None
  __observer_release__ = None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Callable)
  def __init__(self, function: Callable) -> None:
    """
    A handler of the function, observing nothing until 'setSource', as
    Qt's 'QPropertyChangeHandler(Functor handler)'.
    """
    BaseObject.__init__(self)
    self._observeWith(function)

  @overload(QUntypedBindable, Callable)
  def __init__(self, bindable: QUntypedBindable, function: Callable) -> None:
    """
    A handler of the function observing the property of the bindable, as
    Qt's 'QPropertyChangeHandler(const Property &property, Functor
    handler)'.
    """
    BaseObject.__init__(self)
    self._observeWith(function)
    self.setSource(bindable)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setSource(self, bindable: QUntypedBindable) -> None:
    """
    Observes the property of the bindable in place of what was observed
    before, as Qt's 'void QPropertyChangeHandler::setSource(const Property
    &property)'.

    Raises
    ------

    TypeException
      What is given is no 'QUntypedBindable'.

    ValueError
      The bindable is not valid: no property is behind it.
    """
    if not isinstance(bindable, QUntypedBindable):
      raise TypeException('bindable', bindable, QUntypedBindable)
    if not bindable.isValid():
      raise ValueError('The bindable is not valid: no property is behind '
                       'it to observe.')
    bindable.uglySide.call(OBSERVE, self.__observer_address__)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PRIVATE METHODS  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _getHandlerFunction(cls) -> Any:
    """Gives the function of C every observer calls, made once."""
    if cls.__handler_function__ is None:
      type.__setattr__(cls, '__handler_function__',
                       HANDLER_TYPE(cls._changed))
    return cls.__handler_function__

  def _observeWith(self, function: Callable) -> None:
    """Makes the C++ observer calling the function, and has it removed
    when this handler goes."""
    cls = type(self)
    handler = ctypes.cast(cls._getHandlerFunction(), ctypes.c_void_p)
    address = Rituals.callFrom('QtCore', OBSERVER_NEW, handler.value)
    with cls.__observed_lock__:
      cls.__observed_functions__[address] = function
    self.__observer_address__ = address
    self.__observer_release__ = weakref.finalize(
        self, cls._release, address)

  @classmethod
  def _release(cls, address: int) -> None:
    """Removes a C++ observer, which leaves the property it observed,
    and lets go of its function."""
    with cls.__observed_lock__:
      cls.__observed_functions__.pop(address, None)
    Rituals.callFrom('QtCore', OBSERVER_DELETE, address)

  @classmethod
  def _changed(cls, observer: Optional[int], _: Optional[int]) -> None:
    """Calls the function of an observer whose property changed. What it
    raises is kept by 'Rituals.keepException'."""
    try:
      with cls.__observed_lock__:
        function = cls.__observed_functions__.get(observer, None)
      if function is not None:
        function()
    except BaseException as exception:
      Rituals.keepException(exception)
