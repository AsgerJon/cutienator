"""
QtGrpcPrivate::InterceptorCapabilityBinding binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGrpc/qgrpcinterceptor.h, Qt 6.12.0. Changes made here are lost, save
#  'extractFrom', '_getInterceptorClasses', '_getInterceptorCall',
#  '_findCppInterceptor', '_callInterceptor', written by hand on 2026-12-06
#  and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QtGrpc

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class InterceptorCapabilityBinding(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtGrpcPrivate::InterceptorCapabilityBinding: a plain
  Python object standing in front of one C++
  QtGrpcPrivate::InterceptorCapabilityBinding.

  C++ hands a QtGrpcPrivate::InterceptorCapabilityBinding around as a copy,
  so every C++ QtGrpcPrivate::InterceptorCapabilityBinding behind a cute one
  is Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QtGrpcPrivate::InterceptorCapabilityBinding that has
  a ritual and that Python can call so far, 1 name in all: 'extractFrom'. It
  can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QtGrpcPrivate::InterceptorCapabilityBinding that Python can read are
  attributes, 2 in all: 'capability', 'interface'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtGrpcPrivate::InterceptorCapabilityBinding::
    ~InterceptorCapabilityBinding()': the destructor: Python removes its C++
    QtGrpcPrivate::InterceptorCapabilityBinding by it, and has no other use
    for it.
  - Qt's 'writes the data member void *
    QtGrpcPrivate::InterceptorCapabilityBinding::interface': a data member of
    a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  None of the 4 functions Qt declares: its 1 template, 'extractFrom', has
  rituals written by hand.

  What to expect
  --------------

  - The C++ QtGrpcPrivate::InterceptorCapabilityBinding is created at the
    first use, not by 'QtGrpcPrivate::InterceptorCapabilityBinding(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtGrpcPrivate::InterceptorCapabilityBinding back
    gives a copy the ritual made for Python, in a new cute
    QtGrpcPrivate::InterceptorCapabilityBinding.
  - Qt's template taking its type from an argument, 'extractFrom', is
    written by hand: the type is that of the interceptor given, an object of
    a class of the program built on one or several of Qt's eight interceptor
    classes, as 'extractFrom(interceptor)', and what comes back is a tuple
    of bindings, one for each of those classes. Anything else is refused
    with 'TypeError' and never reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtGrpcPrivate::InterceptorCapabilityBinding'

  #  Qt's '~QtGrpcPrivate::InterceptorCapabilityBinding()'. Naming it makes
  #  this a value class: Python owns every C++
  #  QtGrpcPrivate::InterceptorCapabilityBinding behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN13QtGrpcPrivate28InterceptorCapabilityBindingD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtGrpcPrivate::InterceptorCapabilityBinding,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  capability = Field()
  interface = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @capability.GET
  def _getCapability(self) -> QtGrpc.InterceptorCapability:
    """
    Reads Qt's data member 'QtGrpc::InterceptorCapability
    QtGrpcPrivate::InterceptorCapabilityBinding::capability'.
    """
    #  reads the data member QtGrpc::InterceptorCapability
    #      QtGrpcPrivate::InterceptorCapabilityBinding::capability
    return QtGrpc.InterceptorCapability(self.uglySide.call(
        'ritual_get_13QtGrpcPrivate28InterceptorCapabilityBinding10capabili'
        'ty',
    ))

  @interface.GET
  def _getInterface(self) -> Optional[int]:
    """
    Reads Qt's data member 'void *
    QtGrpcPrivate::InterceptorCapabilityBinding::interface'.
    """
    #  reads the data member void *
    #      QtGrpcPrivate::InterceptorCapabilityBinding::interface
    return self.uglySide.call(
        'ritual_get_13QtGrpcPrivate28InterceptorCapabilityBinding9interface',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @capability.SET
  def _setCapability(self, value: QtGrpc.InterceptorCapability) -> None:
    """
    Writes Qt's data member 'QtGrpc::InterceptorCapability
    QtGrpcPrivate::InterceptorCapabilityBinding::capability'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QtGrpc.InterceptorCapability):
      raise TypeException('capability', value, QtGrpc.InterceptorCapability)
    #  writes the data member QtGrpc::InterceptorCapability
    #      QtGrpcPrivate::InterceptorCapabilityBinding::capability
    self.uglySide.call(
        'ritual_set_13QtGrpcPrivate28InterceptorCapabilityBinding10capabili'
        'ty',
        value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> InterceptorCapabilityBinding:
    """
    Gives a new QtGrpcPrivate::InterceptorCapabilityBinding made by Qt's copy
    constructor: a C++ QtGrpcPrivate::InterceptorCapabilityBinding of its
    own, which Python owns, holding what this one holds.
    """
    return InterceptorCapabilityBinding(self)

  def __deepcopy__(self, memo: dict) -> InterceptorCapabilityBinding:
    """As '__copy__': C++ copies a QtGrpcPrivate::InterceptorCapabilityBinding whole."""
    return InterceptorCapabilityBinding(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtGrpcPrivate::InterceptorCapabilityBinding::
    InterceptorCapabilityBinding()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtgrpcprivate-interceptorcapabilitybinding.html
    """
    #  QtGrpcPrivate::InterceptorCapabilityBinding::
    #      InterceptorCapabilityBinding()
    self._noteCreation(
        InterceptorCapabilityBinding, lambda: Rituals.callFrom(
            'QtGrpc',
            'ritual_ZN13QtGrpcPrivate28InterceptorCapabilityBindingC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: InterceptorCapabilityBinding) -> None:
    """
    Notes what was given, for Qt's
    'QtGrpcPrivate::InterceptorCapabilityBinding::
    InterceptorCapabilityBinding(const
    QtGrpcPrivate::InterceptorCapabilityBinding &other)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtgrpcprivate-interceptorcapabilitybinding.html

    Parameters
    ----------

    other : InterceptorCapabilityBinding
      Passed on as a value: Qt reads the C++
      QtGrpcPrivate::InterceptorCapabilityBinding, which stays Python's own.
    """
    #  QtGrpcPrivate::InterceptorCapabilityBinding::
    #      InterceptorCapabilityBinding(const
    #      QtGrpcPrivate::InterceptorCapabilityBinding &other)
    self._noteCreation(
        InterceptorCapabilityBinding, lambda: Rituals.callFrom(
            'QtGrpc',
            'ritual_ZN13QtGrpcPrivate28InterceptorCapabilityBindingC1ERKS0_',
            self._valueOf(other),
        ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def extractFrom(interceptor: object) -> tuple:
    """
    Gives the interfaces found in an interceptor, each bound to its
    capability, as Qt's template 'auto
    QtGrpcPrivate::InterceptorCapabilityBinding::extractFrom<T>(T
    *interceptor)': one binding for each of Qt's eight interceptor classes
    that the class of the interceptor is built on, in the order Qt has
    them. Written by hand: the type is that of the object given, as C++
    takes it from the argument, and the 'std::array' Qt gives, whose
    length C++ fixes while it compiles, is a tuple of that length.

    The 'interface' of each binding is the address Qt calls the function
    of that class through: that part of a C++ object standing for the
    interceptor, made at the first asking; see '_findCppInterceptor'. It
    is good for as long as the interceptor lives.

    Qt's own words:
    https://doc.qt.io/qt-6/qtgrpcprivate-interceptorcapabilitybinding.html

    Parameters
    ----------

    interceptor : object
      An object of a class of the program built on one or several of
      QGrpcStartInterceptor, QGrpcInitialMetadataInterceptor,
      QGrpcMessageReceivedInterceptor, QGrpcWriteMessageInterceptor,
      QGrpcWritesDoneInterceptor, QGrpcTrailingMetadataInterceptor,
      QGrpcFinishedInterceptor and QGrpcCancelInterceptor.

    Returns
    -------

    tuple
      The bindings, each a new cute InterceptorCapabilityBinding that
      Python owns.

    Raises
    ------

    TypeError
      'interceptor' is of a class built on none of the eight, as None is,
      or of one of the eight themselves.

    NotImplementedError
      Its class is built on an interceptor class whose function cannot be
      handed to Python yet; see '_findCppInterceptor'.
    """
    address = InterceptorCapabilityBinding._findCppInterceptor(interceptor)
    classes = InterceptorCapabilityBinding._getInterceptorClasses()
    found = []
    for place, cuteClass in enumerate(classes):
      if isinstance(interceptor, cuteClass):
        found.append(InterceptorCapabilityBinding._cuteOwning(
            Rituals.callFrom(
                'QtGrpc', 'ritual_cute_interceptor_binding', address,
                place)))
    return (*found,)

  @staticmethod
  def _getInterceptorClasses() -> tuple:
    """Gives the cute classes of Qt's eight interceptor classes, in the
    order Qt has them in 'QtGrpcPrivate::InterceptorTypes', which is the
    order of the bits of 'QtGrpc.InterceptorCapability' too. Written by
    hand, for 'extractFrom'."""
    from . import QGrpcCancelInterceptor, QGrpcFinishedInterceptor
    from . import QGrpcInitialMetadataInterceptor
    from . import QGrpcMessageReceivedInterceptor, QGrpcStartInterceptor
    from . import QGrpcTrailingMetadataInterceptor
    from . import QGrpcWriteMessageInterceptor, QGrpcWritesDoneInterceptor
    return (
        QGrpcStartInterceptor, QGrpcInitialMetadataInterceptor,
        QGrpcMessageReceivedInterceptor, QGrpcWriteMessageInterceptor,
        QGrpcWritesDoneInterceptor, QGrpcTrailingMetadataInterceptor,
        QGrpcFinishedInterceptor, QGrpcCancelInterceptor,
    )

  @staticmethod
  def _getInterceptorCall() -> object:
    """Gives the function of C that every C++ object standing for an
    interceptor of Python calls; see '_callInterceptor'. Made once and
    held on the class, with the table of those objects, as C++ keeps only
    its address. Written by hand, for '_findCppInterceptor'."""
    import ctypes
    import weakref
    cls = InterceptorCapabilityBinding
    held = vars(cls).get('__interceptor_call__', None)
    if held is None:
      shape = ctypes.CFUNCTYPE(
          ctypes.c_int, ctypes.c_void_p, ctypes.c_int, ctypes.c_void_p,
          ctypes.c_void_p, ctypes.c_void_p)
      held = shape(cls._callInterceptor)
      type.__setattr__(cls, '__interceptor_call__', held)
      #  Each interceptor of Python by the address of its C++ object,
      #  held weakly: the interceptor is the program's own.
      type.__setattr__(
          cls, '__cpp_interceptors__', weakref.WeakValueDictionary())
    return held

  @staticmethod
  def _findCppInterceptor(interceptor: object) -> int:
    """Gives the address of the C++ object standing for an interceptor of
    Python, making it at the first asking. Written by hand, for
    'extractFrom' and for 'QGrpcInterceptorChain.addHelper'.

    Why there is such an object
    ---------------------------

    Qt calls an interceptor through the address of each interceptor class
    its C++ object is built on. A class of Python built on several cute
    interceptor classes has no C++ object with such parts, a cute object
    standing in front of one C++ object of one class of Qt. So the ritual
    'ritual_cute_interceptor_make' makes one of a Cute++ class built on
    all eight, 'CuteQGrpcInterceptor', whose functions call
    '_callInterceptor'. It is made once for an interceptor, kept beside it
    ('__cpp_interceptor__'), and removed when the interceptor goes. The
    'uglySide' of the interceptor is not asked for: it would be of one of
    the eight classes alone, and the rituals the eight class files name
    for it, a constructor and a take ritual each, are in no ritual file
    yet.

    Raises
    ------

    TypeError
      'interceptor' is of a class built on none of Qt's eight interceptor
      classes, which Qt's templates refuse while C++ compiles.

    NotImplementedError
      Its class is built on an interceptor class whose function cannot be
      handed to Python yet, as its '__virtual_left_out__' says: Qt would
      call a function Python cannot be given the arguments of.
    """
    import ctypes
    import weakref
    classes = InterceptorCapabilityBinding._getInterceptorClasses()
    built = [one for one in classes if isinstance(interceptor, one)]
    if not built or type(interceptor) in classes:
      infoSpec = """Qt takes as an interceptor an object of a class built
      on at least one of %s; not a '%s'."""
      names = ', '.join(one.__name__ for one in classes)
      info = infoSpec % (names, type(interceptor).__name__)
      raise TypeError(' '.join(info.split()))
    for cuteClass in built:
      if vars(cuteClass).get('__virtual_functions__', None):
        continue
      leftOut = vars(cuteClass).get('__virtual_left_out__', None) or {}
      declared = '; '.join(
          one for several in leftOut.values() for one in several)
      infoSpec = """'%s' is built on %s, whose function Qt calls itself:
      %s. cutienator cannot hand that one to Python yet, so Qt could not
      call what '%s' wrote."""
      info = infoSpec % (
          type(interceptor).__name__, cuteClass.__name__, declared,
          type(interceptor).__name__)
      raise NotImplementedError(' '.join(info.split()))
    call = InterceptorCapabilityBinding._getInterceptorCall()
    table = vars(InterceptorCapabilityBinding)['__cpp_interceptors__']
    address = vars(interceptor).get('__cpp_interceptor__', None)
    #  The address a copy of an interceptor brought along is that of the
    #  C++ object of the one it was copied from, and not its own.
    if address is not None and table.get(address, None) is interceptor:
      return address
    address = Rituals.callFrom(
        'QtGrpc', 'ritual_cute_interceptor_make',
        ctypes.cast(call, ctypes.c_void_p).value)
    table[address] = interceptor
    interceptor.__cpp_interceptor__ = address
    #  Removed when the interceptor goes, and not as the program ends, as
    #  a C++ object Python owns is; see 'Ugly.setDeleteRitual'. A chain
    #  holding the interceptor keeps it from going; see
    #  'QGrpcInterceptorChain.addHelper'.
    dropping = weakref.finalize(
        interceptor, Rituals.callFrom, 'QtGrpc',
        'ritual_cute_interceptor_drop', address)
    dropping.atexit = False
    return address

  @staticmethod
  def _callInterceptor(
      address: int,
      place: int,
      first: int,
      second: int,
      third: int,
  ) -> int:
    """Called by Qt, through the C++ object standing for an interceptor of
    Python, for the one function of the interceptor class at 'place'
    among Qt's eight: finds the interceptor by the address of that object,
    turns the addresses Qt handed over into what the cute function of that
    name takes, by the '__virtual_functions__' of the cute class, calls
    the function the program wrote, and gives back the number of the
    Continuation for 'onStart', which alone gives one. Written by hand.

    What it raises never vanishes: it is kept by 'Rituals.keepException'
    and raised where Python was. 'onStart' then tells Qt to drop the
    call, and it does so too while an exception is kept, when no function
    of Python is run: a call does not go on past an interceptor that
    failed. An interceptor Python has let go of gives 'RuntimeError' that
    way."""
    #  The number of 'QGrpcStartInterceptor.Continuation.Drop'.
    drop = 1
    if Rituals.hasKeptException():
      return drop
    try:
      classes = InterceptorCapabilityBinding._getInterceptorClasses()
      table = vars(classes[place])['__virtual_functions__']
      (name, variants), = table.items()
      (_, gives, takes), = variants
      held = vars(InterceptorCapabilityBinding)['__cpp_interceptors__']
      interceptor = held.get(address, None)
      if interceptor is None:
        infoSpec = """Qt called '%s' of an interceptor that Python has
        let go of."""
        raise RuntimeError(' '.join((infoSpec % name).split()))
      handed = (first, second, third)[:len(takes)]
      turned = [
          CuteMixin._cuteOfHanded(how, where, one)
          for (_, how, where), one in zip(takes, handed)
      ]
      given = getattr(interceptor, name)(*turned)
      given = CuteMixin._writeReferences(name, gives, takes, handed, given)
      back = CuteMixin._handBack(name, gives, given)
    except BaseException as exception:
      Rituals.keepException(exception)
      return drop
    return 0 if back is None else back
