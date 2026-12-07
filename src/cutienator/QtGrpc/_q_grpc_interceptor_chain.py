"""
QGrpcInterceptorChain binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGrpc/qgrpcinterceptorchain.h, Qt 6.12.0. Changes made here are lost,
#  save 'add', 'addHelper', 'addImpl', 'capabilities', 'capabilitiesAt',
#  '_getImplLetGoCall', '_getLetGoCall', '_letGoForQt', '_letGoImplForQt',
#  'set', 'setHelper', written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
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

  from . import QGrpcInterceptorChainPrivate

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGrpcInterceptorChain(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGrpcInterceptorChain: a plain Python object standing
  in front of one C++ QGrpcInterceptorChain.

  What exists
  -----------

  Every function of Qt's QGrpcInterceptorChain that has a ritual and that
  Python can call so far, 15 names in all: 'swap', 'clear', 'size',
  'isEmpty', 'empty', 'hasHandlerFor', 'warnNullInterceptor', 'd_func',
  'add', 'addHelper', 'set', 'setHelper', 'addImpl', 'capabilities',
  'capabilitiesAt'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QGrpcInterceptorChain that
  Python can read are attributes, 1 in all: 'd_ptr'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGrpcInterceptorChain::~QGrpcInterceptorChain()': the destructor:
    Python never removes a C++ QGrpcInterceptorChain.
  - Qt's 'QGrpcInterceptorChain::QGrpcInterceptorChain(QGrpcInterceptorChain
    &&other)': takes a type Python has no way to hand over yet.
  - Qt's 'QGrpcInterceptorChain
    &QGrpcInterceptorChain::operator=(QGrpcInterceptorChain &&other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'const QGrpcInterceptorChainPrivate *QGrpcInterceptorChain::d_func()
    const': takes in Python what 'QGrpcInterceptorChainPrivate
    *QGrpcInterceptorChain::d_func()' takes.

  What has no ritual
  ------------------

  9 of the 29 functions Qt declares: 7 forbidden; 2 takes or gives a number
  that is not equally wide on every system, 'capabilities' and
  'capabilitiesAt', which are written by hand on rituals written by hand
  that give the flags as 64 bits. Its 6 templates, 'add' and 'set' twice
  each, 'addHelper' and 'setHelper', are written by hand on one ritual
  written by hand, as is 'addImpl'.

  What to expect
  --------------

  - The C++ QGrpcInterceptorChain is created at the first use, not by
    'QGrpcInterceptorChain(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGrpcInterceptorChain.
  - 'addImpl', 'capabilities' and 'capabilitiesAt' are written by hand.
    'chain.addImpl(interceptor, deleter, bindings)' takes the interceptor
    itself in the place of Qt's 'void *', a callable or None as the
    deleter, called with the interceptor when Qt lets go of it, and any
    iterable of the interceptor's own bindings; anything else
    is refused before C++. 'capabilitiesAt' refuses a place the chain does
    not have with 'IndexError', where Qt's behavior is undefined.
  - Qt's templates taking their types from the arguments, 'add' and 'set'
    with their inner steps 'addHelper' and 'setHelper', are written by hand:
    an interceptor is an object of a class of the program built on one or
    several of Qt's interceptor classes, as 'chain.add(interceptor)' and
    'chain.set(first, second)'. Qt's form for an address and its form for a
    'std::unique_ptr' are one: the chain keeps the interceptor for as long
    as Qt may call it, and lets go of it when Qt does. What an interceptor
    raises is raised where Python was. An object of another class is refused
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
  __qt_class__ = 'QGrpcInterceptorChain'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGrpcInterceptorChain, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  d_ptr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d_ptr.GET
  def _getD_ptr(self) -> Optional[QGrpcInterceptorChainPrivate]:
    """
    Reads Qt's data member 'QGrpcInterceptorChainPrivate *
    QGrpcInterceptorChain::d_ptr'.
    """
    #  reads the data member QGrpcInterceptorChainPrivate *
    #      QGrpcInterceptorChain::d_ptr
    address = self.uglySide.call('ritual_get_21QGrpcInterceptorChain5d_ptr')
    from . import QGrpcInterceptorChainPrivate
    return QGrpcInterceptorChainPrivate._cuteAt(address)

  def size(self) -> int:
    """
    Calls Qt's 'qsizetype QGrpcInterceptorChain::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcinterceptorchain.html#size
    """
    #  qsizetype QGrpcInterceptorChain::size() const
    return self.uglySide.call('ritual_ZNK21QGrpcInterceptorChain4sizeEv')

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QGrpcInterceptorChain::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcinterceptorchain.html#isEmpty
    """
    #  bool QGrpcInterceptorChain::isEmpty() const
    return self.uglySide.call('ritual_ZNK21QGrpcInterceptorChain7isEmptyEv')

  def empty(self) -> bool:
    """
    Calls Qt's 'bool QGrpcInterceptorChain::empty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcinterceptorchain.html#empty
    """
    #  bool QGrpcInterceptorChain::empty() const
    return self.uglySide.call('ritual_ZNK21QGrpcInterceptorChain5emptyEv')

  @overload(QtGrpc.InterceptorCapability)
  def hasHandlerFor(self, cap: QtGrpc.InterceptorCapability) -> bool:
    """
    Calls Qt's 'bool
    QGrpcInterceptorChain::hasHandlerFor(QtGrpc::InterceptorCapability cap)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcinterceptorchain.html#hasHandlerFor

    Parameters
    ----------

    cap : QtGrpc.InterceptorCapability
      Passed on as its number.
    """
    #  bool
    #      QGrpcInterceptorChain::hasHandlerFor(QtGrpc::InterceptorCapability
    #      cap) const
    return self.uglySide.call(
        'ritual_ZNK21QGrpcInterceptorChain13hasHandlerForEN6QtGrpc21Interce'
        'ptorCapabilityE',
        cap.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d_ptr.SET
  def _setD_ptr(self, value: QGrpcInterceptorChainPrivate) -> None:
    """
    Writes Qt's data member 'QGrpcInterceptorChainPrivate *
    QGrpcInterceptorChain::d_ptr'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QGrpcInterceptorChainPrivate
    if not isinstance(value, (QGrpcInterceptorChainPrivate, NoneType)):
      raise TypeException(
          'd_ptr', value, QGrpcInterceptorChainPrivate, NoneType)
    #  writes the data member QGrpcInterceptorChainPrivate *
    #      QGrpcInterceptorChain::d_ptr
    self.uglySide.call(
        'ritual_set_21QGrpcInterceptorChain5d_ptr', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QGrpcInterceptorChain::QGrpcInterceptorChain()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcinterceptorchain.html#QGrpcInterceptorChain
    """
    #  QGrpcInterceptorChain::QGrpcInterceptorChain()
    self._noteCreation(QGrpcInterceptorChain, lambda: Rituals.callFrom(
        'QtGrpc', 'ritual_ZN21QGrpcInterceptorChainC1Ev',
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

  @overload(THIS)
  def swap(self, other: QGrpcInterceptorChain) -> None:
    """
    Calls Qt's 'void QGrpcInterceptorChain::swap(QGrpcInterceptorChain
    &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcinterceptorchain.html#swap

    Parameters
    ----------

    other : QGrpcInterceptorChain
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QGrpcInterceptorChain::swap(QGrpcInterceptorChain &other)
    self.uglySide.call(
        'ritual_ZN21QGrpcInterceptorChain4swapERS_', self._addressOf(other),
    )

  def clear(self) -> None:
    """
    Calls Qt's 'void QGrpcInterceptorChain::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcinterceptorchain.html#clear
    """
    #  void QGrpcInterceptorChain::clear()
    self.uglySide.call('ritual_ZN21QGrpcInterceptorChain5clearEv')

  @overload()
  @overload(int)
  @overload(int, int)
  def warnNullInterceptor(self, index: int = -1, total: int = -1) -> None:
    """
    Calls Qt's 'void QGrpcInterceptorChain::warnNullInterceptor(qsizetype
    index, qsizetype total) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcinterceptorchain.html#warnNullInterceptor

    Parameters
    ----------

    index : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    total : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  void QGrpcInterceptorChain::warnNullInterceptor(qsizetype index,
    #      qsizetype total) const
    self.uglySide.call(
        'ritual_ZNK21QGrpcInterceptorChain19warnNullInterceptorExx',
        index, total,
    )

  def d_func(self) -> Optional[QGrpcInterceptorChainPrivate]:
    """
    Calls Qt's 'QGrpcInterceptorChainPrivate
    *QGrpcInterceptorChain::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcinterceptorchain.html#d_func

    Returns
    -------

    Optional[QGrpcInterceptorChainPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGrpcInterceptorChainPrivate *QGrpcInterceptorChain::d_func()
    address = self.uglySide.call('ritual_ZN21QGrpcInterceptorChain6d_funcEv')
    from . import QGrpcInterceptorChainPrivate
    return QGrpcInterceptorChainPrivate._cuteAt(address)

  def add(self, interceptor: object) -> bool:
    """
    Adds an interceptor at the end of the chain, as Qt's templates 'bool
    QGrpcInterceptorChain::add<T>(T *interceptor)' and 'bool
    QGrpcInterceptorChain::add<T>(std::unique_ptr<T> &&interceptor)'.
    Written by hand: the type is that of the object given, as C++ takes it
    from the argument, and both of Qt's forms are this one. The chain, and
    the channel that takes it, keep the interceptor of Python for as long
    as Qt may call it, and let go of it when Qt lets go: the program need
    not keep it, and nothing removes it under the program. A chain Python
    made is never removed, as the class says, so it lets go at 'clear' and
    at 'set' alone. This is Qt's 'addHelper', as in C++.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcinterceptorchain.html#add

    Parameters
    ----------

    interceptor : object
      An object of a class of the program built on one or several of Qt's
      interceptor classes, as QGrpcStartInterceptor and
      QGrpcFinishedInterceptor. Qt calls the functions that class wrote,
      as 'onStart'; what one raises is raised where Python was. None is
      taken as C++ takes no object: Qt warns and adds nothing.

    Returns
    -------

    bool
      True when the interceptor was added, False for None.

    Raises
    ------

    TypeError
      'interceptor' is of a class built on none of Qt's interceptor
      classes, which Qt's template refuses while C++ compiles.

    NotImplementedError
      Its class is built on an interceptor class whose function cannot be
      handed to Python yet; see
      'QtGrpcPrivate.InterceptorCapabilityBinding.extractFrom'.
    """
    return self.addHelper(interceptor)

  def addHelper(self, interceptor: object) -> bool:
    """
    Adds an interceptor at the end of the chain, as Qt's template 'bool
    QGrpcInterceptorChain::addHelper<T>(T &&interceptor)', the inner step
    of 'add' and of 'setHelper'. Written by hand, as Qt's own lines: for
    None, 'warnNullInterceptor' and False; else the bindings that
    'QtGrpcPrivate.InterceptorCapabilityBinding.extractFrom' gives for the
    interceptor, handed to Qt's 'addImpl' by a ritual written by hand,
    with the address of the C++ object standing for the interceptor.

    Qt takes, as the deleter of the interceptor, a function of Python
    that removes nothing: Qt calls it when the chain, or the channel that
    took the chain, lets go of the interceptor, and Python then lets go of
    the interceptor it kept for Qt until then; see '_letGoForQt'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcinterceptorchain.html

    Parameters
    ----------

    interceptor : object
      The interceptor, as 'add' takes it.

    Returns
    -------

    bool
      True when Qt added the interceptor, False for None.

    Raises
    ------

    TypeError
      'interceptor' is of a class built on none of Qt's interceptor
      classes.

    NotImplementedError
      Its class is built on an interceptor class whose function cannot be
      handed to Python yet.
    """
    import ctypes
    from . import QtGrpcPrivate
    binding = QtGrpcPrivate.InterceptorCapabilityBinding
    if interceptor is None:
      self.warnNullInterceptor()
      return False
    bindings = binding.extractFrom(interceptor)
    address = binding._findCppInterceptor(interceptor)
    letGo = QGrpcInterceptorChain._getLetGoCall()
    kept = vars(QGrpcInterceptorChain)['__kept_interceptors__']
    #  Kept before Qt has it, and counted once for each time a chain
    #  takes it, as Qt calls the deleter once for each.
    held = kept.setdefault(address, [interceptor, 0])
    held[1] += 1
    #  The ritual takes the addresses of the bindings, as an array, and
    #  their count. 'bindings' holds them until it has run.
    row = (ctypes.c_void_p * len(bindings))(
        *(self._valueOf(one) for one in bindings))
    try:
      #  bool QGrpcInterceptorChain::addImpl(void *interceptor, DeleterFn
      #      deleter, QSpan<const
      #      QtGrpcPrivate::InterceptorCapabilityBinding> bindings)
      added = self.uglySide.call(
          'ritual_cute_chain_add', address,
          ctypes.cast(letGo, ctypes.c_void_p).value,
          ctypes.addressof(row), len(bindings))
    except BaseException:
      QGrpcInterceptorChain._letGoForQt(address)
      raise
    if not added:
      #  Qt did not take it, and so will never call the deleter for it.
      QGrpcInterceptorChain._letGoForQt(address)
    return added

  @staticmethod
  def _getLetGoCall() -> object:
    """Gives the function of C that Qt is handed as the deleter of every
    interceptor of Python; see '_letGoForQt'. Made once and held on the
    class, with the table of the interceptors kept for Qt, as C++ keeps
    only its address. Written by hand, for 'addHelper'."""
    import ctypes
    cls = QGrpcInterceptorChain
    held = vars(cls).get('__let_go_call__', None)
    if held is None:
      held = ctypes.CFUNCTYPE(None, ctypes.c_void_p)(cls._letGoForQt)
      type.__setattr__(cls, '__let_go_call__', held)
      #  Each interceptor a chain of Qt holds, by the address of its C++
      #  object, with the number of times chains hold it.
      type.__setattr__(cls, '__kept_interceptors__', dict())
    return held

  @staticmethod
  def _letGoForQt(address: int) -> None:
    """Lets go of an interceptor of Python once, for one time a chain held
    it. Qt calls this, as the deleter it was handed, with the address of
    the C++ object standing for the interceptor, when a chain or the
    channel that took it lets go of the interceptor: at 'clear', at 'set',
    and when it is removed itself. Held by no chain any more, the
    interceptor is the program's alone again, and goes when the program
    lets go of it. Written by hand, for 'addHelper'."""
    try:
      kept = vars(QGrpcInterceptorChain).get('__kept_interceptors__', None)
      held = (kept or dict()).get(address, None)
      if held is None:
        return
      held[1] -= 1
      if held[1] < 1:
        del kept[address]
    except BaseException as exception:
      Rituals.keepException(exception)

  @overload(object, object, object)
  def addImpl(
      self,
      interceptor: object,
      deleter: object,
      bindings: object,
  ) -> bool:
    """
    Adds an interceptor at the end of the chain, with the bindings given,
    as Qt's 'bool QGrpcInterceptorChain::addImpl(void *interceptor,
    DeleterFn deleter, QSpan<const
    QtGrpcPrivate::InterceptorCapabilityBinding> bindings)', the inner
    step of Qt's 'addHelper':
    'chain.addImpl(interceptor, deleter, bindings)'. Written by hand, on
    the hand ritual 'ritual_cute_chain_add' of 'addHelper'.

    The three as Python has them
    ----------------------------

    - 'interceptor', Qt's 'void *': what the chain holds, and hands the
      deleter when it lets go of it. In Python the interceptor itself, as
      'add' takes it. The chain keeps it from going for as long as Qt
      holds it.
    - 'deleter', Qt's 'DeleterFn', a function Qt calls once when the
      chain, or the channel that took it, lets go of the interceptor: at
      'clear', at 'set', and when it is removed itself. Any callable of
      Python taking the interceptor, or None for none, as C++'s nullptr.
      Qt is handed a function of C of Python's in either case, which lets
      go of the interceptor Python kept for Qt and then calls 'deleter'
      with it; what that raises is raised where Python was, by
      'Rituals.keepException'.
    - 'bindings', Qt's 'QSpan' of bindings: any iterable of
      InterceptorCapabilityBinding, one at least, each a binding of the
      interceptor, as 'QtGrpcPrivate.InterceptorCapabilityBinding.
      extractFrom' gives them (all or some of them). Qt calls the
      interceptor through the address each holds, which only the
      interceptor keeps good. Qt copies them.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcinterceptorchain.html

    Returns
    -------

    bool
      True when Qt added the interceptor, as it always does here.

    Raises
    ------

    TypeError
      'interceptor' is of a class built on none of Qt's interceptor
      classes (None among them), 'deleter' is neither callable nor None,
      'bindings' is no iterable, or one of them is no
      InterceptorCapabilityBinding.

    ValueError
      No binding is given, or one is not a binding of the interceptor:
      Qt asserts the one, and would call through an address the chain
      does not keep good for the other.

    NotImplementedError
      The class of the interceptor is built on an interceptor class whose
      function cannot be handed to Python yet.
    """
    import ctypes
    from worktoy.waitaminute import TypeException
    from . import QtGrpcPrivate
    binding = QtGrpcPrivate.InterceptorCapabilityBinding
    if deleter is not None and not callable(deleter):
      infoSpec = """Qt's 'addImpl' takes as the deleter a callable taking
      the interceptor, or None; not a '%s'."""
      info = infoSpec % type(deleter).__name__
      raise TypeError(' '.join(info.split()))
    address = binding._findCppInterceptor(interceptor)
    if isinstance(bindings, (str, bytes)) or not hasattr(
        bindings, '__iter__'):
      raise TypeException('bindings', bindings, list)
    given = [*bindings]
    for one in given:
      if not isinstance(one, binding):
        raise TypeException('bindings', one, binding)
    if not given:
      infoSpec = """Qt's 'addImpl' takes one binding at least: an
      interceptor with none is never called."""
      raise ValueError(' '.join(infoSpec.split()))
    own = [(one.capability.value, one.interface)
           for one in binding.extractFrom(interceptor)]
    for one in given:
      if (one.capability.value, one.interface) not in own:
        infoSpec = """The binding of '%s' at %r is no binding of the '%s'
        given: Qt would call through an address the chain does not keep
        good."""
        info = infoSpec % (one.capability, one.interface,
                           type(interceptor).__name__)
        raise ValueError(' '.join(info.split()))
    letGo = QGrpcInterceptorChain._getImplLetGoCall()
    cls = vars(QGrpcInterceptorChain)
    #  Qt hands the deleter the 'void *' it was given, and does nothing
    #  else with it: a number of Python's own, never 0, which finds the
    #  interceptor and the deleter again. The C++ object standing for the
    #  interceptor is at 'address'; the bindings lead Qt there.
    ticket = next(cls['__impl_tickets__'])
    kept = cls['__impl_kept__']
    kept[ticket] = (interceptor, deleter, address)
    row = (ctypes.c_void_p * len(given))(
        *(self._valueOf(one) for one in given))
    try:
      #  bool QGrpcInterceptorChain::addImpl(void *interceptor, DeleterFn
      #      deleter, QSpan<const
      #      QtGrpcPrivate::InterceptorCapabilityBinding> bindings)
      added = self.uglySide.call(
          'ritual_cute_chain_add', ticket,
          ctypes.cast(letGo, ctypes.c_void_p).value,
          ctypes.addressof(row), len(given))
    except BaseException:
      kept.pop(ticket, None)
      raise
    if not added:
      #  Qt did not take it, and so will never call the deleter for it.
      kept.pop(ticket, None)
    return added

  @staticmethod
  def _getImplLetGoCall() -> object:
    """Gives the function of C that Qt is handed as the deleter of every
    interceptor 'addImpl' adds; see '_letGoImplForQt'. Made once and held
    on the class, with the table of what is kept for Qt and the counter
    of its numbers, as C++ keeps only its address. Written by hand, for
    'addImpl'."""
    import ctypes
    import itertools
    cls = QGrpcInterceptorChain
    held = vars(cls).get('__impl_let_go_call__', None)
    if held is None:
      held = ctypes.CFUNCTYPE(None, ctypes.c_void_p)(cls._letGoImplForQt)
      type.__setattr__(cls, '__impl_let_go_call__', held)
      #  For each number handed to Qt: the interceptor, the deleter of
      #  Python, and the address of the C++ object of the interceptor.
      type.__setattr__(cls, '__impl_kept__', dict())
      type.__setattr__(cls, '__impl_tickets__', itertools.count(1))
    return held

  @staticmethod
  def _letGoImplForQt(ticket: int) -> None:
    """Called by Qt, as the deleter 'addImpl' handed it, with the number
    it was handed in the place of the interceptor, when a chain or the
    channel that took it lets go of the interceptor: lets go of the
    interceptor Python kept for Qt, and calls the deleter of Python with
    it, if there was one. What that raises is kept by
    'Rituals.keepException'. Written by hand, for 'addImpl'."""
    try:
      kept = vars(QGrpcInterceptorChain).get('__impl_kept__', None)
      held = (kept or dict()).pop(ticket, None)
      if held is None:
        return
      interceptor, deleter, _ = held
      if deleter is not None:
        deleter(interceptor)
    except BaseException as exception:
      Rituals.keepException(exception)

  def capabilities(self) -> QtGrpc.InterceptorCapabilities:
    """
    Calls Qt's 'QtGrpc::InterceptorCapabilities
    QGrpcInterceptorChain::capabilities() const': what the interceptors of
    the chain do, all of them together. Written by hand, on the ritual
    written by hand on 2026-11-25, which gives the flags as a number of 64
    bits, as wide on every system: Qt's 'QtGrpc::InterceptorCapability' is
    an enum of 'quint64'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcinterceptorchain.html#capabilities

    Returns
    -------

    QtGrpc.InterceptorCapabilities
      The value standing for the combination Qt gave back.
    """
    #  QtGrpc::InterceptorCapabilities QGrpcInterceptorChain::capabilities()
    #      const
    return QtGrpc.InterceptorCapabilities(self.uglySide.call(
        'ritual_ZNK21QGrpcInterceptorChain12capabilitiesEv',
    ))

  @overload(int)
  def capabilitiesAt(self, index: int) -> QtGrpc.InterceptorCapabilities:
    """
    Calls Qt's 'QtGrpc::InterceptorCapabilities
    QGrpcInterceptorChain::capabilitiesAt(qsizetype index) const': what the
    interceptor at 'index' in the chain does. Written by hand, on the
    ritual written by hand on 2026-11-25, which gives the flags as a number
    of 64 bits, as wide on every system.

    Qt says a place the chain does not have is undefined behavior, and
    checks it with 'Q_PRE' alone: Python refuses it before C++.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcinterceptorchain.html#capabilitiesAt

    Parameters
    ----------

    index : int
      The place in the chain, from 0 to 'size() - 1', passed on as C's
      'qsizetype'. A negative place does not count from the end, as in
      Python: Qt has none, and it is refused.

    Returns
    -------

    QtGrpc.InterceptorCapabilities
      The value standing for the combination Qt gave back.

    Raises
    ------

    OverflowError
      'index' is too large for 'qsizetype'.

    IndexError
      The chain has no interceptor at 'index'.
    """
    if not -2 ** 63 <= index < 2 ** 63:
      infoSpec = """%d is too large for 'qsizetype', which Qt's
      'capabilitiesAt' takes."""
      raise OverflowError(' '.join((infoSpec % index).split()))
    size = self.size()
    if not 0 <= index < size:
      infoSpec = """The chain holds %d interceptors and has none at %d:
      Qt's 'capabilitiesAt' takes a place from 0 to 'size() - 1'."""
      raise IndexError(' '.join((infoSpec % (size, index)).split()))
    #  QtGrpc::InterceptorCapabilities
    #      QGrpcInterceptorChain::capabilitiesAt(qsizetype index) const
    return QtGrpc.InterceptorCapabilities(self.uglySide.call(
        'ritual_ZNK21QGrpcInterceptorChain14capabilitiesAtEx', index,
    ))

  def set(self, *interceptors: object) -> bool:
    """
    Puts the interceptors given in the place of what the chain holds, in
    the order given, as Qt's templates 'bool
    QGrpcInterceptorChain::set<Ts...>(Ts *...interceptors)' and 'bool
    QGrpcInterceptorChain::set<Ts...>(std::unique_ptr<Ts>
    &&...interceptors)'. Written by hand: any number of interceptors, one
    at least, each as 'add' takes it, of whatever classes. The chain lets
    go of the interceptors it held before. This is Qt's 'setHelper', as in
    C++.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcinterceptorchain.html#set

    Parameters
    ----------

    *interceptors : object
      The interceptors, each as 'add' takes it. With a None among them Qt
      warns, and the chain stays as it was.

    Returns
    -------

    bool
      True when the chain holds the interceptors given; False when it was
      left as it was, for a None among them.

    Raises
    ------

    TypeError
      No interceptor is given, or one of them is of a class built on none
      of Qt's interceptor classes; the chain stays as it was.

    NotImplementedError
      The class of one is built on an interceptor class whose function
      cannot be handed to Python yet; the chain stays as it was.
    """
    return self.setHelper(*interceptors)

  def setHelper(self, *interceptors: object) -> bool:
    """
    Puts the interceptors given in the place of what the chain holds, as
    Qt's template 'bool QGrpcInterceptorChain::setHelper<Ts...>(Ts
    &&...interceptors)', the inner step of 'set'. Written by hand, as Qt's
    own lines: for a None among them, 'warnNullInterceptor' with its place
    and the last place, and False; else each is added by 'addHelper' to a
    new chain, which is then moved into this one by Qt's 'operator='. The
    new chain is Python's own, and is removed with what it then holds:
    the interceptors this chain held before, or, when adding failed, the
    ones added until then.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcinterceptorchain.html

    Parameters
    ----------

    *interceptors : object
      The interceptors, as 'set' takes them.

    Returns
    -------

    bool
      True when the chain holds the interceptors given, else False.

    Raises
    ------

    TypeError
      No interceptor is given, or one of them is of a class built on none
      of Qt's interceptor classes: what the C++ compiler refuses is
      refused before anything is done, a None among them or not.

    NotImplementedError
      The class of one is built on an interceptor class whose function
      cannot be handed to Python yet.
    """
    from . import QtGrpcPrivate
    binding = QtGrpcPrivate.InterceptorCapabilityBinding
    if not interceptors:
      infoSpec = """Qt's 'QGrpcInterceptorChain::set' takes one interceptor
      at least; 'clear' empties the chain."""
      raise TypeError(' '.join(infoSpec.split()))
    for one in interceptors:
      if one is not None:
        binding._findCppInterceptor(one)
    for place, one in enumerate(interceptors):
      if one is None:
        self.warnNullInterceptor(place, len(interceptors) - 1)
        return False
    other = QGrpcInterceptorChain()
    other.uglySide.setDeleteRitual('ritual_ZN21QGrpcInterceptorChainD1Ev')
    for one in interceptors:
      if not other.addHelper(one):
        return False
    #  QGrpcInterceptorChain
    #      &QGrpcInterceptorChain::operator=(QGrpcInterceptorChain &&other)
    self.uglySide.call(
        'ritual_ZN21QGrpcInterceptorChainaSEOS_', self._valueOf(other))
    #  'other' now holds what this chain held, which C++ lets go of as
    #  the temporary chain goes. It is emptied here, in a ritual, and not
    #  when Python removes it: a deleter 'addImpl' was given is called
    #  then, and what it raises is raised here, not lost in the finalizer.
    other.clear()
    return True
