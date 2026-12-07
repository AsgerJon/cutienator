"""
QHttpServerRouter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtHttpServer/qhttpserverrouter.h, Qt 6.12.0. Changes made here are lost,
#  save 'addRule', 'addRuleHelper', 'addRuleImpl', '_refuseHandedRule',
#  written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Iterable, Never, Optional, Tuple

  from ..QtCore import QMetaType
  from . import QAbstractHttpServer, QHttpServerRequest, QHttpServerResponder
  from . import QHttpServerRouterPrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractHttpServer = WAIT['QAbstractHttpServer']
  QHttpServerRequest = WAIT['QHttpServerRequest']
  QHttpServerResponder = WAIT['QHttpServerResponder']
  QMetaType = WAIT['QMetaType']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QHttpServerRouter(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QHttpServerRouter: a plain Python object standing in
  front of one C++ QHttpServerRouter.

  What exists
  -----------

  Every function of Qt's QHttpServerRouter that has a ritual and that Python
  can call so far, 8 names in all: 'd_func', 'addConverter',
  'removeConverter', 'clearConverters', 'converters', 'handleRequest',
  'addRuleHelper', 'addRuleImpl'. It can be made from Python, in 1 way; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QHttpServerRouterPrivate *QHttpServerRouter::d_func() const':
    takes in Python what 'QHttpServerRouterPrivate
    *QHttpServerRouter::d_func()' takes.
  - Qt's 'QHttpServerRouter::~QHttpServerRouter()': the destructor: Python
    never removes a C++ QHttpServerRouter.
  - Qt's 'QHttpServerRouterRule
    *QHttpServerRouter::addRuleImpl(std::unique_ptr<QHttpServerRouterRule>
    rule, std::initializer_list<QMetaType> metaTypes)': its ritual is not
    called: a std::initializer_list is made in C++ only of a list written
    out in the code, and 'addRuleImpl' is written by hand on the ritual
    written by hand for 'addRuleHelper', which holds one for each length.

  What has no ritual
  ------------------

  7 of the 18 functions Qt declares: 4 forbidden; 2 a template; 1 not a gap.
  One more template, 'addRuleHelper', has a ritual written by hand.

  What to expect
  --------------

  - The C++ QHttpServerRouter is created at the first use, not by
    'QHttpServerRouter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QHttpServerRouter.
  - Qt's template 'addRule', which C++ is told the type of a handler in
    angle brackets, is written by hand, in Python on 'addRuleHelper': the
    handler itself comes after the rule, as 'router.addRule(rule, page)',
    and the types C++ reads off its declaration are the classes its
    parameters are annotated with, as 'def page(number: int) -> str'. They
    may be handed over as a tuple after it, which is what C++ writes as
    'ViewTraits'. Qt owns the rule from the call on, and removes one it
    refuses: None comes back then, and the rule handed over is gone. A
    rule handed over again is refused with 'RuntimeError'.
  - Qt's template 'addRuleHelper', the inner step of 'addRule', is written
    by hand, on a ritual written by hand: the places C++ writes as the type
    of an empty object are any iterable of whole numbers, and the classes
    of the parameters come after them, as 'router.addRuleHelper(rule,
    range(2), (int, str))'. Qt is handed the QMetaType of each, at most 64
    of them, by 'addRuleImpl'.
  - Qt's 'addRuleImpl', the step 'addRuleHelper' ends with, is written by
    hand, on the ritual written by hand for 'addRuleHelper': the rule is
    handed over as C++ hands over a std::unique_ptr, and the list in braces
    of C++ is any iterable of QMetaType objects, at most 64 of them, as
    'router.addRuleImpl(rule, [QMetaType.fromType(int)])'. A rule handed
    over before is refused with 'RuntimeError', anything else Qt does not
    take with 'TypeException', more than 64 types with 'ValueError'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QHttpServerRouter'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def converters(self) -> QHash[QMetaType, str]:
    """
    Calls Qt's 'const QHash<QMetaType, QString>
    &QHttpServerRouter::converters() const'.

    Qt's own words: https://doc.qt.io/qt-6/qhttpserverrouter.html#converters

    Returns
    -------

    QHash[QMetaType, str]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  const QHash<QMetaType, QString> &QHttpServerRouter::converters() const
    address = self.uglySide.call(
        'ritual_ZNKR17QHttpServerRouter10convertersEv',
    )
    from ..QtCore import QMetaType
    return QHash[QMetaType, str]._cuteOwning(address)

  @overload(QHttpServerRequest, QHttpServerResponder)
  def handleRequest(
      self,
      request: QHttpServerRequest,
      responder: QHttpServerResponder,
  ) -> bool:
    """
    Calls Qt's 'bool QHttpServerRouter::handleRequest(const
    QHttpServerRequest &request, QHttpServerResponder &responder) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverrouter.html#handleRequest

    Parameters
    ----------

    request : QHttpServerRequest
      Passed on as a value: Qt reads the C++ QHttpServerRequest, which stays
      Python's own.

    responder : QHttpServerResponder
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool QHttpServerRouter::handleRequest(const QHttpServerRequest
    #      &request, QHttpServerResponder &responder) const
    return self.uglySide.call(
        'ritual_ZNK17QHttpServerRouter13handleRequestERK18QHttpServerReques'
        'tR20QHttpServerResponder',
        self._valueOf(request), self._addressOf(responder),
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

  @overload(QAbstractHttpServer)
  @overload(NoneType)
  def __init__(self, server: Optional[QAbstractHttpServer]) -> None:
    """
    Notes what was given, for Qt's
    'QHttpServerRouter::QHttpServerRouter(QAbstractHttpServer *server)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverrouter.html#QHttpServerRouter

    Parameters
    ----------

    server : Optional[QAbstractHttpServer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QHttpServerRouter::QHttpServerRouter(QAbstractHttpServer *server)
    self._noteCreation(QHttpServerRouter, lambda: Rituals.callFrom(
        'QtHttpServer',
        'ritual_ZN17QHttpServerRouterC1EP19QAbstractHttpServer',
        self._addressOf(server),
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

  def d_func(self) -> Optional[QHttpServerRouterPrivate]:
    """
    Calls Qt's 'QHttpServerRouterPrivate *QHttpServerRouter::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qhttpserverrouter.html#d_func

    Returns
    -------

    Optional[QHttpServerRouterPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QHttpServerRouterPrivate *QHttpServerRouter::d_func()
    address = self.uglySide.call('ritual_ZN17QHttpServerRouter6d_funcEv')
    from . import QHttpServerRouterPrivate
    return QHttpServerRouterPrivate._cuteAt(address)

  @overload(QMetaType, str)
  def addConverter(self, metaType: QMetaType, regexp: str) -> None:
    """
    Calls Qt's 'void QHttpServerRouter::addConverter(QMetaType metaType,
    QAnyStringView regexp)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverrouter.html#addConverter

    Parameters
    ----------

    metaType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    regexp : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QHttpServerRouter::addConverter(QMetaType metaType,
    #      QAnyStringView regexp)
    self.uglySide.call(
        'ritual_ZN17QHttpServerRouter12addConverterE9QMetaType14QAnyStringV'
        'iew',
        self._valueOf(metaType), regexp,
    )

  @overload(QMetaType)
  def removeConverter(self, metaType: QMetaType) -> None:
    """
    Calls Qt's 'void QHttpServerRouter::removeConverter(QMetaType metaType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverrouter.html#removeConverter

    Parameters
    ----------

    metaType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.
    """
    #  void QHttpServerRouter::removeConverter(QMetaType metaType)
    self.uglySide.call(
        'ritual_ZN17QHttpServerRouter15removeConverterE9QMetaType',
        self._valueOf(metaType),
    )

  def clearConverters(self) -> None:
    """
    Calls Qt's 'void QHttpServerRouter::clearConverters()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverrouter.html#clearConverters
    """
    #  void QHttpServerRouter::clearConverters()
    self.uglySide.call('ritual_ZN17QHttpServerRouter15clearConvertersEv')

  @overload(WAIT['QHttpServerRouterRule'], object)
  @overload(WAIT['QHttpServerRouterRule'], object, tuple)
  def addRule(
      self,
      rule: Any,
      viewHandler: Callable,
      viewTraits: Optional[Tuple[type, ...]] = None,
  ) -> Any:
    """
    Adds a rule to the router, for a handler taking the pieces of the path
    of the rule, as Qt's template 'QHttpServerRouterRule
    *QHttpServerRouter::addRule<ViewHandler,
    ViewTraits>(std::unique_ptr<QHttpServerRouterRule> rule)' does. Written
    by hand, as Qt's: 'addRuleHelper' over every parameter of the handler.

    C++ is told the type of the handler in angle brackets, and reads the
    types of its parameters off it: by them Qt writes the regular
    expression each '<arg>' of the path of the rule is found by. Python is
    handed the handler itself, after the rule, and reads the classes of its
    parameters off its annotations, see
    'QHttpServerRouterRule._findViewTraits'; or takes them as 'viewTraits',
    after the handler, as C++ writes 'ViewTraits' after 'ViewHandler':

      def page(name: str, number: int) -> None:
        ...

      router.addRule(rule, page)
      router.addRule(rule, page, (str, int))

    Qt's own words: https://doc.qt.io/qt-6/qhttpserverrouter.html#addRule

    Parameters
    ----------

    rule : QHttpServerRouterRule
      Handed over to Qt, which owns the object from here on, as a
      std::unique_ptr<QHttpServerRouterRule> of C++; Python must have owned
      it alone.

    viewHandler : Callable
      The handler the rule calls, read for the classes of its parameters
      and not kept: the rule has the function Qt calls.

    viewTraits : Optional[Tuple[type, ...]]
      The class of each parameter of the handler, in order. May be left
      out: they are then read off the handler.

    Returns
    -------

    Optional[QHttpServerRouterRule]
      The rule, which the router now holds. None where Qt refuses the rule:
      its methods are none Qt knows, its path has an '<arg>' no parameter
      fills, a parameter is of a type the router has no converter for, or
      its context lives in another thread than the server. Qt has removed
      the rule then, as C++ removes what a std::unique_ptr held: the cute
      rule handed over stands for nothing, and must not be used again.

    Raises
    ------

    TypeError
      What the C++ compiler refuses: a handler with a parameter that says
      no class, or one of a type that cannot be copied. Nothing reaches
      C++ then, and the rule stays as it was.

    RuntimeError
      The rule was handed to Qt before, which owns it or has removed it;
      see 'addRuleHelper'.
    """
    from . import QHttpServerRouterRule
    #  Asked first: a rule Qt has removed must not be asked for its
    #  context.
    QHttpServerRouter._refuseHandedRule(rule)
    if viewTraits is None:
      viewTraits = QHttpServerRouterRule._findViewTraits(
          rule.contextObject(), viewHandler)
    #  Qt's 'ViewTraits::Arguments::Indexes': the place of every parameter.
    return self.addRuleHelper(rule, range(len(viewTraits)), viewTraits)

  @overload(WAIT['QHttpServerRouterRule'], object, tuple)
  def addRuleHelper(
      self,
      rule: Any,
      indexes: Any,
      viewTraits: Tuple[type, ...],
  ) -> Any:
    """
    Adds a rule to the router by the types of the parameters of a handler
    at the places given, as Qt's template 'QHttpServerRouterRule
    *QHttpServerRouter::addRuleHelper<ViewTraits,
    Idx...>(std::unique_ptr<QHttpServerRouterRule> rule,
    std::index_sequence<Idx...>)' does, the inner step of 'addRule'.
    Written by hand, as Qt's line: 'addRuleImpl' with the list of the
    QMetaType of each place. What Python refuses, it refuses before
    anything reaches C++: the rule then stays as it was.

    The places, which C++ writes as the type of an empty object, are any
    iterable of whole numbers, as 'range(2)' or '(0, 1)'. The classes of
    the parameters, which C++ writes as 'ViewTraits' in angle brackets,
    come after the values. For the QMetaType of a class see
    'QHttpServerRouterRule._findMetaType': a QHttpServerRequest and a
    QHttpServerResponder are 'void', which stands for no piece of a path.

    C++ makes the list Qt takes only of types written out in the code, so
    the ritual holds one written out for each length up to 64, and a longer
    one is refused by 'addRuleImpl'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverrouter.html#addRuleHelper

    Parameters
    ----------

    rule : QHttpServerRouterRule
      Handed over to Qt, which owns the object from here on, as a
      std::unique_ptr<QHttpServerRouterRule> of C++; Python must have owned
      it alone.

    indexes : Any
      The places of the parameters Qt is told the types of, counted from 0.

    viewTraits : Tuple[type, ...]
      The class of each parameter of the handler, in order.

    Returns
    -------

    Optional[QHttpServerRouterRule]
      The rule, which the router now holds. None where Qt refuses the rule,
      which it has removed then; see 'addRule'.

    Raises
    ------

    TypeException
      'indexes' is no iterable of whole numbers.

    IndexError
      A place is none of a parameter of the handler.

    TypeError
      What the C++ compiler refuses: a parameter of a type that cannot be
      copied, or of no type Qt knows.

    ValueError
      More than 64 places are given.

    RuntimeError
      The rule was handed to Qt before, by this function or another:
      Qt owns it, or removed it, and would remove it twice, where C++
      has no std::unique_ptr of it any more to hand over.
    """
    from collections.abc import Iterable
    from worktoy.waitaminute import TypeException
    from . import QHttpServerRouterRule
    try:
      places = [*iter(indexes)]
    except TypeError as typeError:
      raise TypeException('indexes', indexes, Iterable) from typeError
    metaTypes = []
    for place in places:
      if isinstance(place, bool) or not isinstance(place, int):
        raise TypeException('indexes', place, int)
      if not 0 <= place < len(viewTraits):
        infoSpec = """The handler has %d parameters, and none at the place
        %d."""
        info = infoSpec % (len(viewTraits), place)
        raise IndexError(' '.join(info.split()))
      metaTypes.append(
          QHttpServerRouterRule._findMetaType(viewTraits[place]))
    #  Qt's line: 'addRuleImpl' with the list of the types.
    return self.addRuleImpl(rule, metaTypes)

  @staticmethod
  def _refuseHandedRule(rule: Any) -> dict:
    """
    Refuses a rule handed to Qt before, which C++ cannot do, as Qt takes
    a rule as a std::unique_ptr the caller has no more after the call.
    Qt owns such a rule, or has removed it where it refused it: handed
    again, Qt would remove it twice, and a removed one must not even be
    asked for its context. Written by hand, for 'addRule',
    'addRuleHelper' and 'addRuleImpl'.

    Returns
    -------

    dict
      The notes of the rules handed to Qt: by the address of each, a
      weak reference to its cute object, which 'addRuleImpl' adds the
      rule to once Qt has it. A note goes with its cute object.

    Raises
    ------

    RuntimeError
      The rule was handed to Qt before.
    """
    handed = globals().setdefault('__handed_rules__', dict())
    address = rule.uglySide.getAddress()
    before = handed.get(address, None)
    if before is not None and before() is rule:
      infoSpec = """The rule at %s was handed to Qt before, which owns
      it from then on, or has removed it where it refused it. Make a
      new rule."""
      raise RuntimeError(' '.join((infoSpec % hex(address)).split()))
    return handed

  @overload(WAIT['QHttpServerRouterRule'], object)
  def addRuleImpl(self, rule: Any, metaTypes: Iterable[QMetaType]) -> Any:
    """
    Adds a rule to the router for a handler whose parameters are of the
    types given, as Qt's 'QHttpServerRouterRule
    *QHttpServerRouter::addRuleImpl(std::unique_ptr<QHttpServerRouterRule>
    rule, std::initializer_list<QMetaType> metaTypes)' does, the step
    'addRuleHelper' ends with. Written by hand: the rule is handed over as
    the std::unique_ptr of C++ hands it, and the list in braces is any
    iterable of QMetaType objects, on the ritual written by hand for
    'addRuleHelper', which runs Qt's 'addRuleImpl' with a list written out
    in C++:

      router.addRuleImpl(rule, [QMetaType.fromType(int)])

    By the types Qt writes the regular expression each '<arg>' of the path
    of the rule is found by, with the converters of the router. A
    QMetaType of 'void' stands for no piece of a path. What Python refuses,
    it refuses before anything reaches C++: the rule then stays as it was.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverrouter.html#addRuleImpl

    Parameters
    ----------

    rule : QHttpServerRouterRule
      Handed over to Qt, which owns the object from here on, as a
      std::unique_ptr<QHttpServerRouterRule> of C++; Python must have owned
      it alone. None is refused: Qt reads the rule it is handed.

    metaTypes : Iterable[QMetaType]
      A list, a tuple, a generator or any other iterable of Python, holding
      QMetaType objects and nothing else, at most 64 of them. Qt copies
      what it keeps.

    Returns
    -------

    Optional[QHttpServerRouterRule]
      The rule, which the router now holds. None where Qt refuses the rule,
      which it has removed then; see 'addRule'.

    Raises
    ------

    TypeException
      'metaTypes' is no iterable, or holds something that is no QMetaType.

    ValueError
      More than 64 types are given: C++ makes the list Qt takes only of
      types written out in the code, and the ritual holds one written out
      for each length up to 64.

    RuntimeError
      The rule was handed to Qt before, by this function or another:
      Qt owns it, or removed it, and would remove it twice, where C++
      has no std::unique_ptr of it any more to hand over.
    """
    import ctypes
    import weakref
    from collections.abc import Iterable
    from worktoy.waitaminute import TypeException
    from ..QtCore import QMetaType
    from . import QHttpServerRouterRule
    try:
      iterator = iter(metaTypes)
    except TypeError as typeError:
      raise TypeException('metaTypes', metaTypes, Iterable) from typeError
    #  Read apart from 'iter': what the iterable raises itself is its own.
    types = [*iterator]
    for index, metaType in enumerate(types):
      if not isinstance(metaType, QMetaType):
        raise TypeException('metaTypes[%d]' % index, metaType, QMetaType)
    #  As many as the ritual has a list written out for: 'cuteMostTypes' of
    #  its ritual file.
    if len(types) > 64:
      infoSpec = """Qt's 'addRuleImpl' takes the types as a list written
      out in C++, which the ritual has for up to 64 types, and %d are
      given."""
      raise ValueError(' '.join((infoSpec % len(types)).split()))
    handed = QHttpServerRouter._refuseHandedRule(rule)
    ruleAddress = self._addressOf(rule)
    #  The ritual takes the addresses of the QMetaType objects, as an
    #  array, and their count. 'types' holds the objects until it has run;
    #  Qt copies what it keeps.
    addresses = [self._valueOf(metaType) for metaType in types]
    array = (ctypes.c_void_p * len(addresses))(*addresses)
    address = self.uglySide.call(
        'ritual_cute_http_router_add_rule', ruleAddress,
        ctypes.addressof(array), len(addresses),
    )

    def forget(ref: Any, at: int = ruleAddress) -> None:
      """Lets go of the note of a rule whose cute object has gone."""
      if handed.get(at, None) is ref:
        del handed[at]

    handed[ruleAddress] = weakref.ref(rule, forget)
    if address is None:
      #  Qt refused the rule and removed it, so its address is free for
      #  the next object C++ makes: 'Ugly.at' must not give that one the
      #  cute rule, which stands for nothing any more.
      byAddress = type(rule.uglySide).__by_address__
      if byAddress.get(ruleAddress, None) is rule.uglySide:
        del byAddress[ruleAddress]
    return QHttpServerRouterRule._cuteAt(address)
