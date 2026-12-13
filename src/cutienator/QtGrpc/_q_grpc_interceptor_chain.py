"""
QGrpcInterceptorChain binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGrpc/qgrpcinterceptorchain.h, Qt 6.12.0. Changes made here are lost,
#  save 'add', 'capabilities', 'capabilitiesAt', 'set', written by hand on
#  2026-12-06, and '_getInterceptorClasses', '_findInterceptorMask',
#  '_getInterceptorState', '_callInterceptor', written by hand on
#  2026-12-08, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from .. import QtGrpc
#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class QGrpcInterceptorChain(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGrpcInterceptorChain: a plain Python object standing
  in front of one C++ QGrpcInterceptorChain.

  What exists
  -----------

  Every function of Qt's QGrpcInterceptorChain that has a ritual and that
  Python can call so far, 15 names in all: 'swap', 'clear', 'size',
  'isEmpty', 'empty', 'hasHandlerFor', 'add', 'set', 'capabilities',
  'capabilitiesAt'. It can be made from Python, in 1 way; see '__init__'.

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
  that give the flags as 64 bits. Its public templates, 'add' and 'set'
  twice each, are written by hand on a ritual written by hand.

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
  - 'capabilities' and 'capabilitiesAt' are written by hand.
    'capabilitiesAt' refuses a place the chain does not have with
    'IndexError', where Qt's behavior is undefined.
  - Qt's public templates taking their types from the arguments, 'add'
    and 'set', are written by hand:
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

  #  Qt's '~QGrpcInterceptorChain()'. C++ cannot copy the class, and nothing
  #  of Qt takes one over, so Python owns the C++ QGrpcInterceptorChain
  #  behind a cute one a program made, and removes it by this ritual when the
  #  cute object goes.
  __delete_ritual__ = 'ritual_ZN21QGrpcInterceptorChainD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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

  def add(self, interceptor: object) -> bool:
    """
    Adds an interceptor at the end of the chain, as Qt's public templates
    'bool QGrpcInterceptorChain::add<T>(T *interceptor)' and 'bool
    QGrpcInterceptorChain::add<T>(std::unique_ptr<T> &&interceptor)'.
    Written by hand on 2026-12-06, and on 2026-12-08 on Qt's public
    template (his decision of the day: Qt's public API alone), on the hand
    ritual 'ritual_cute_chain_add_interceptor'. The type is that of the
    object given, as C++ takes it from the argument: Qt is handed a C++
    object of a Cute++ class built on just the interceptor classes the
    class of the interceptor is built on, so Qt reads the same
    capabilities off it as off a class of C++, and owns it as it owns one
    given by 'std::unique_ptr'. Its functions call those the class of the
    program wrote. The chain, and the channel that takes it, keep the
    interceptor of Python for as long as Qt keeps that C++ object, and let
    go of it when Qt removes it: the program need not keep it, and nothing
    removes it under the program. A chain Python made is never removed,
    as the class says, so it lets go at 'clear' and at 'set' alone.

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
      handed to Python yet.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    if interceptor is None:
      #  Qt's own template with no object, which warns and gives False.
      return self.uglySide.call('ritual_cute_chain_add_none')
    mask = QGrpcInterceptorChain._findInterceptorMask(interceptor)
    held, callForQt, dropForQt, keys = (
        QGrpcInterceptorChain._getInterceptorState())
    key = next(keys)
    held[key] = interceptor
    try:
      return self.uglySide.call(
          'ritual_cute_chain_add_interceptor', mask,
          ctypes.cast(callForQt, ctypes.c_void_p).value,
          ctypes.cast(dropForQt, ctypes.c_void_p).value, key)
    except NotImplementedError:
      #  No ritual here: Qt took nothing, and never lets go of it.
      held.pop(key, None)
      raise

  @staticmethod
  def _getInterceptorClasses() -> tuple:
    """Gives the cute classes of Qt's eight interceptor classes, in the
    order Qt has them, which is the order of the bits of
    'QtGrpc.InterceptorCapability' and of the place 'ritual_cute_chain_
    add_interceptor' reads off the bits of its mask. Written by hand, on
    2026-12-06 for QtGrpcPrivate.InterceptorCapabilityBinding, here on
    2026-12-08."""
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
  def _findInterceptorMask(interceptor: object) -> int:
    """
    Gives the interceptor classes the class of an interceptor of Python
    is built on, as bits in the order of '_getInterceptorClasses': the
    Cute++ class Qt is handed is built on just those, and Qt reads its
    capabilities off them. Written by hand on 2026-12-08, of the checks
    'QtGrpcPrivate.InterceptorCapabilityBinding' made before.

    Raises
    ------

    TypeError
      'interceptor' is of a class built on none of Qt's interceptor
      classes, or is of one of them itself, which Qt's templates refuse
      while C++ compiles.

    NotImplementedError
      Its class is built on an interceptor class whose function cannot be
      handed to Python yet, as its '__virtual_left_out__' says: Qt would
      call a function Python cannot be given the arguments of.
    """
    classes = QGrpcInterceptorChain._getInterceptorClasses()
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
    return sum(
        1 << place for place, one in enumerate(classes) if one in built)

  @staticmethod
  def _getInterceptorState() -> tuple:
    """Gives what is held for the C++ objects Qt is handed for the
    interceptors of Python, made at the first call and kept by the module
    as long as the program runs, as C++ keeps only the addresses of the
    two functions of C: the interceptor of each C++ object, by its key;
    the function of C its functions call, '_callInterceptor'; the one
    called with the key when Qt removes it; and the counter the keys come
    from. Written by hand on 2026-12-08."""
    import ctypes
    import itertools
    state = globals().get('__chain_interceptors__', None)
    if state is not None:
      return state
    held = dict()

    def callForQt(key: int, place: int, first: int, second: int,
                  third: int) -> int:
      """Calls for Qt the function at 'place' of the interceptor of
      'key'; see '_callInterceptor'."""
      return QGrpcInterceptorChain._callInterceptor(
          held.get(key, None), place, first, second, third)

    def dropForQt(key: int) -> None:
      """Lets go of the interceptor of 'key', when Qt removes the C++
      object it was handed for it."""
      held.pop(key, None)

    callShape = ctypes.CFUNCTYPE(
        ctypes.c_int, ctypes.c_void_p, ctypes.c_int, ctypes.c_void_p,
        ctypes.c_void_p, ctypes.c_void_p)
    dropShape = ctypes.CFUNCTYPE(None, ctypes.c_void_p)
    #  Of two threads asking at once, the second takes what the first
    #  made: no function of C goes while Qt may hold its address.
    return globals().setdefault('__chain_interceptors__', (
        held, callShape(callForQt), dropShape(dropForQt),
        itertools.count(1)))

  @staticmethod
  def _callInterceptor(
      interceptor: object,
      place: int,
      first: int,
      second: int,
      third: int,
  ) -> int:
    """Called by Qt, through the C++ object it was handed for an
    interceptor of Python, for the one function of the interceptor class
    at 'place' among Qt's eight: turns the addresses Qt handed over into
    what the cute function of that name takes, by the
    '__virtual_functions__' of the cute class, calls the function the
    program wrote, and gives back the number of the Continuation for
    'onStart', which alone gives one. Written by hand on 2026-12-06 for
    QtGrpcPrivate.InterceptorCapabilityBinding, here on 2026-12-08.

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
      classes = QGrpcInterceptorChain._getInterceptorClasses()
      table = vars(classes[place])['__virtual_functions__']
      (name, variants), = table.items()
      (_, gives, takes), = variants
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

  @staticmethod
  def addHelper(*__, **_) -> Never:
    """
    Qt's 'QGrpcInterceptorChain::addHelper': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QGrpcInterceptorChain.addHelper' has no cute function yet. Qt's "
        "'QGrpcInterceptorChain::addHelper': a template: a pattern and no "
        "single function.")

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
    go of the interceptors it held before. As Qt's own lines: each added
    to a new chain, which takes the place of this one by Qt's public move
    assignment (on 2026-12-08, his decision of the day: Qt's public API
    alone).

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
    if not interceptors:
      infoSpec = """Qt's 'QGrpcInterceptorChain::set' takes one interceptor
      at least; 'clear' empties the chain."""
      raise TypeError(' '.join(infoSpec.split()))
    for one in interceptors:
      if one is not None:
        QGrpcInterceptorChain._findInterceptorMask(one)
    if any(one is None for one in interceptors):
      #  Qt warns of no interceptor, and leaves the chain as it was.
      self.uglySide.call('ritual_cute_chain_add_none')
      return False
    #  As Qt's own lines: each added to a new chain, which then takes the
    #  place of this one, by Qt's public move assignment.
    other = QGrpcInterceptorChain()
    #  Made at once; Python's own by the '__delete_ritual__' of its class.
    other._getUglySide()
    for one in interceptors:
      if not other.add(one):
        return False
    #  QGrpcInterceptorChain
    #      &QGrpcInterceptorChain::operator=(QGrpcInterceptorChain &&other)
    self.uglySide.call(
        'ritual_ZN21QGrpcInterceptorChainaSEOS_', self._valueOf(other))
    #  'other' now holds what this chain held, which goes with it; emptied
    #  here, so that this chain lets go of it now.
    other.clear()
    return True

  @staticmethod
  def setHelper(*__, **_) -> Never:
    """
    Qt's 'QGrpcInterceptorChain::setHelper': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QGrpcInterceptorChain.setHelper' has no cute function yet. Qt's "
        "'QGrpcInterceptorChain::setHelper': a template: a pattern and no "
        "single function.")
