"""
QHttpServerRouterRule binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtHttpServer/qhttpserverrouterrule.h, Qt 6.12.0. Changes made here are
#  lost, save '_findMetaType', '_findViewTraits', '_isMember',
#  'bindCaptured', 'bindCapturedImpl', 'bind_front', 'createPathRegexp',
#  written by hand on 2026-12-06, and '__init__', written by hand on
#  2026-12-08, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QHttpServerRequest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Iterable, Never, Optional, Tuple

  from ..QtCore import QObject, QRegularExpressionMatch
  from . import QHttpServerRequest, QHttpServerResponder
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QHttpServerResponder = WAIT['QHttpServerResponder']
  QObject = WAIT['QObject']
  QRegularExpressionMatch = WAIT['QRegularExpressionMatch']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QHttpServerRouterRule(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QHttpServerRouterRule: a plain Python object standing
  in front of one C++ QHttpServerRouterRule.

  What exists
  -----------

  Every function of Qt's QHttpServerRouterRule that has a ritual and that
  Python can call so far, 6 names in all: 'd_func', 'contextObject', 'exec',
  'hasValidMethods', 'createPathRegexp', 'matches'. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QHttpServerRouterRulePrivate *QHttpServerRouterRule::d_func()
    const': takes in Python what 'QHttpServerRouterRulePrivate
    *QHttpServerRouterRule::d_func()' takes.
  - Qt's 'QHttpServerRouterRule::~QHttpServerRouterRule()': the destructor:
    Python never removes a C++ QHttpServerRouterRule.
  - Qt's 'bool
    QHttpServerRouterRule::createPathRegexp(std::initializer_list<QMetaType>
    metaTypes, const QHash<QMetaType, QString> &converters)': its ritual is
    not called: a std::initializer_list is made in C++ only of a list
    written out in the code, and 'createPathRegexp' is written by hand on a
    ritual written by hand, which holds one for each length.

  What has no ritual
  ------------------

  9 of the 19 functions Qt declares: 5 a template; 4 forbidden.

  What to expect
  --------------

  - The C++ QHttpServerRouterRule is created at the first use, not by
    'QHttpServerRouterRule(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QHttpServerRouterRule.
  - Qt's 'createPathRegexp', taking a list in braces of C++, is written by
    hand, on a ritual written by hand: the list is any iterable of
    QMetaType objects, at most 64 of them, and the converters a
    QHash[QMetaType, str] or a list of pairs one is made of, as
    'rule.createPathRegexp([QMetaType.fromType(int)],
    router.converters())'. Anything else is refused with 'TypeException'
    or 'TypeError', more than 64 types with 'ValueError', and never reaches
    C++.
  - Qt's templates taking a handler, 'bindCaptured' and its inner step
    'bindCapturedImpl', are written by hand, in Python on the cute
    functions of QRegularExpressionMatch and QVariant and on no ritual:
    any callable is taken, and the types C++ reads off the declaration of
    a functor are the classes its parameters are annotated with, as 'def
    page(number: int, request: QHttpServerRequest) -> str'. Each piece of
    the path Qt captured is converted to the class of its parameter, and
    what comes back takes the request and the responder that are left, as
    'bindCaptured(context, page, match)(request)'. The classes may be
    handed over as a tuple after the values, which is what C++ writes as
    'ViewTraits' in angle brackets. A parameter saying no class is refused
    with 'TypeError', as C++ refuses 'auto'.
  - Qt's template taking any number of arguments, 'bind_front', is written
    by hand, in Python alone: 'bind_front(f, 1, 2)(3)' is 'f(1, 2, 3)'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QHttpServerRouterRule'

  #  What C++ makes a QHttpServerRouterRule of, unasked, where a
  #  QHttpServerRouterRule is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QHttpServerRouterRule is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QHttpServerRouterRulePrivate',)

  #  A C++ QHttpServerRouterRule Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QHttpServerRouterRule'

  #  The functions Qt calls itself that QHttpServerRouterRule is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'matches': (
          ('_ZNK21QHttpServerRouterRule7matchesERK18QHttpServerRequestP23QR'
           'egularExpressionMatch',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtHttpServer:QHttpServerRequest'),
               ('address', 'address', 'QtCore:QRegularExpressionMatch'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def contextObject(self) -> Optional[QObject]:
    """
    Calls Qt's 'const QObject *QHttpServerRouterRule::contextObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverrouterrule.html#contextObject

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QObject *QHttpServerRouterRule::contextObject() const
    address = self.uglySide.call(
        'ritual_ZNK21QHttpServerRouterRule13contextObjectEv',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @overload(QHttpServerRequest, QHttpServerResponder)
  def exec(
      self,
      request: QHttpServerRequest,
      responder: QHttpServerResponder,
  ) -> bool:
    """
    Calls Qt's 'bool QHttpServerRouterRule::exec(const QHttpServerRequest
    &request, QHttpServerResponder &responder) const'.

    Qt's own words: https://doc.qt.io/qt-6/qhttpserverrouterrule.html#exec

    Parameters
    ----------

    request : QHttpServerRequest
      Passed on as a value: Qt reads the C++ QHttpServerRequest, which stays
      Python's own.

    responder : QHttpServerResponder
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool QHttpServerRouterRule::exec(const QHttpServerRequest &request,
    #      QHttpServerResponder &responder) const
    return self.uglySide.call(
        'ritual_ZNK21QHttpServerRouterRule4execERK18QHttpServerRequestR20QH'
        'ttpServerResponder',
        self._valueOf(request), self._addressOf(responder),
    )

  def hasValidMethods(self) -> bool:
    """
    Calls Qt's 'bool QHttpServerRouterRule::hasValidMethods() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverrouterrule.html#hasValidMethods
    """
    #  bool QHttpServerRouterRule::hasValidMethods() const
    return self.uglySide.call(
        'ritual_ZNK21QHttpServerRouterRule15hasValidMethodsEv',
    )

  @overload(QHttpServerRequest, QRegularExpressionMatch)
  @overload(QHttpServerRequest, NoneType)
  def matches(
      self,
      request: QHttpServerRequest,
      match: Optional[QRegularExpressionMatch],
  ) -> bool:
    """
    Calls Qt's 'bool QHttpServerRouterRule::matches(const QHttpServerRequest
    &request, QRegularExpressionMatch *match) const'.

    Qt's own words: https://doc.qt.io/qt-6/qhttpserverrouterrule.html#matches

    Parameters
    ----------

    request : QHttpServerRequest
      Passed on as a value: Qt reads the C++ QHttpServerRequest, which stays
      Python's own.

    match : Optional[QRegularExpressionMatch]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QHttpServerRouterRule::matches(const QHttpServerRequest &request,
    #      QRegularExpressionMatch *match) const
    ritual = (
        'ritual_ZNK21QHttpServerRouterRule7matchesERK18QHttpServerRequestP2'
        '3QRegularExpressionMatch')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK21QHttpServerRouterRule7matchesERK18QHttpServerReq'
          'uestP23QRegularExpressionMatch')
    return self.uglySide.call(
        ritual, self._valueOf(request), self._addressOf(match),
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

  @overload(str, QHttpServerRequest.Methods, QObject, object)
  @overload(str, QHttpServerRequest.Methods, NoneType, object)
  def __init__(
      self,
      pathPattern: str,
      methods: QHttpServerRequest.Methods,
      context: Optional[QObject],
      handler: Callable,
  ) -> None:
    """
    Makes a rule that has Qt call a handler of Python for each request it
    takes, as Qt's public template constructor
    'QHttpServerRouterRule::QHttpServerRouterRule(const QString
    &pathPattern, const QHttpServerRequest::Methods methods, const
    ContextType *context, Handler &&func)' does with a functor of C++:
    'QHttpServerRouterRule(r'/page/(\\d+)$', methods, server, handler)'.
    Written by hand on 2026-12-08 (his decision of the day: Qt's public
    API alone), on the hand ritual 'ritual_cute_http_rule_new', which hands
    Qt's constructor a functor of C++ calling the handler.

    Qt calls the handler with the QRegularExpressionMatch of the path, the
    QHttpServerRequest and the QHttpServerResponder, by which the handler
    answers; see 'QHttpServer._createFunctor' for what each is in Python.
    A handler taking fewer is handed the first of them. The C++ rule is
    made at once, as the handler goes with it: Python holds the handler as
    long as Qt keeps the rule, and Qt calls it while the context lives.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverrouterrule.html#QHttpServerRouterRule

    Parameters
    ----------

    pathPattern : str
      The regular expression of the paths the rule takes.

    methods : QHttpServerRequest.Methods
      The methods of the requests the rule takes.

    context : Optional[QObject]
      The object the handler goes with.

    handler : Callable
      Any callable of Python; a function of the class of the context is
      called on the context.

    Raises
    ------

    TypeException
      'handler' cannot be called.

    TypeError
      What the C++ compiler refuses: a handler that cannot be called with
      the match, the request and the responder, or with the first of
      them. Nothing reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    from . import QHttpServer
    call, drop, key = QHttpServer._createFunctor(
        context, handler, ('match', 'request', 'responder'))

    def create() -> int:
      """Makes the C++ rule, which holds the functor from here on."""
      try:
        return Rituals.callFrom(
            'QtHttpServer', 'ritual_cute_http_rule_new', pathPattern,
            methods.value, CuteMixin._addressOf(context, 'QObject'), call,
            ctypes.cast(drop, ctypes.c_void_p).value, key)
      except BaseException:
        #  No rule was made: Qt took no functor, and never lets go of it.
        drop(key)
        raise

    self._noteCreation(QHttpServerRouterRule, create)
    #  Made at once, so that the handler is held exactly as long as the
    #  rule, which Qt removes; see '_createFunctor'.
    self._getUglySide()

  @overload(str, QObject, object)
  @overload(str, NoneType, object)
  def __init__(
      self,
      pathPattern: str,
      context: Optional[QObject],
      handler: Callable,
  ) -> None:
    """
    Makes a rule of every method Qt knows, as Qt's public template
    constructor 'QHttpServerRouterRule::QHttpServerRouterRule(const QString
    &pathPattern, const ContextType *context, Handler &&func)' does: the
    form above with 'QHttpServerRequest.Method.AnyKnown'. Written by hand
    on 2026-12-08.
    """
    self.__init__(pathPattern, QHttpServerRequest.Method.AnyKnown, context,
                  handler)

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
  @overload(QObject, object, QRegularExpressionMatch)
  @overload(NoneType, object, QRegularExpressionMatch)
  @overload(QObject, object, QRegularExpressionMatch, tuple)
  @overload(NoneType, object, QRegularExpressionMatch, tuple)
  def bindCaptured(
      context: Optional[QObject],
      handler: Callable,
      match: QRegularExpressionMatch,
      viewTraits: Optional[Tuple[type, ...]] = None,
  ) -> Callable:
    """
    Binds a handler to the pieces of a path Qt captured, as Qt's template
    'ViewTraits::BindableType
    QHttpServerRouterRule::bindCaptured<ViewHandler, ViewTraits>(const
    ContextType *context, ViewHandler &&handler, const
    QRegularExpressionMatch &match)' does: each piece is converted to the
    class of the parameter of the handler in its place, and what comes
    back is called with what is left, the request and the responder where
    the handler takes them:

      def page(name: str, number: int, request: QHttpServerRequest) -> str:
        ...

      QHttpServerRouterRule.bindCaptured(None, page, match)(request)

    Written by hand, as Qt's: 'bindCapturedImpl' over the parameters that
    are no QHttpServerRequest and no QHttpServerResponder.

    C++ reads the types of the parameters off the declaration of the
    handler. Python reads their classes off its annotations, see
    '_findViewTraits', or takes them as 'viewTraits', which C++ writes in
    angle brackets and Python as an argument after the values.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverrouterrule.html#bindCaptured

    Parameters
    ----------

    context : Optional[QObject]
      The object a handler that is a function of its class is called on,
      as C++ calls '&Receiver::page' on the receiver. For any other
      handler Qt does not read it, and None does.

    handler : Callable
      Any callable of Python.

    match : QRegularExpressionMatch
      What the path matched: piece 1 goes to the first parameter, piece 2
      to the second, and so on.

    viewTraits : Optional[Tuple[type, ...]]
      The class of each parameter of the handler, in order. May be left
      out: they are then read off the handler.

    Returns
    -------

    Callable
      A function taking what the handler takes after the pieces of the
      path. It holds the handler and the values.

    Raises
    ------

    TypeError
      What the C++ compiler refuses: a handler with a parameter that says
      no class. Also a piece Qt cannot convert to the class of its
      parameter, where C++ hands the handler an empty value.

    OverflowError
      A piece is a number the class of its parameter cannot hold: a
      sized number, C++'s 'int' for int, 'double' for float. C++ cuts it
      short or hands the handler 0 there.
    """
    from . import QHttpServerResponder
    if viewTraits is None:
      viewTraits = QHttpServerRouterRule._findViewTraits(context, handler)
    #  Qt's 'ViewTraits::Arguments::CapturableIndexes': as many places as
    #  there are parameters that are neither request nor responder.
    specials = (QHttpServerRequest, QHttpServerResponder)
    count = len([cls for cls in viewTraits if cls not in specials])
    return QHttpServerRouterRule.bindCapturedImpl(
        context, handler, match, range(count), viewTraits)

  @staticmethod
  def _findViewTraits(
      context: Optional[QObject],
      handler: Callable,
  ) -> Tuple[type, ...]:
    """
    Gives the class of each parameter of a handler, in order, as Qt's
    'QHttpServerRouterViewTraits<ViewHandler>' reads the types off the
    declaration of a functor of C++. Written by hand, for 'bindCaptured',
    'QHttpServerRouter.addRule' and 'QHttpServer.route'.

    Each class is read off the annotation of its parameter, as 'page: int'.
    An annotation that is text, as every one is under 'from __future__
    import annotations', is read as Python where the handler was written:
    by the names of its module. A name the module does not know, as a
    class brought in inside a function, is the cute class C++ gives that
    name, as 'QUrl', or a sized number of cutienator.cute, as 'quint8';
    any other is refused. A cute function of one '@overload' record
    says its classes by the record. A function of the class of 'context',
    read through the class, is read as the method of the context, without
    the object it is called on. Parameters taken by name alone are not
    counted: Qt hands nothing over by name.

    Raises
    ------

    TypeException
      'handler' cannot be called.

    TypeError
      What the C++ compiler refuses: a parameter that says no class, as
      'auto' of C++, or takes any number of arguments ('*args'), or a
      function of several '@overload' records, which is several
      functions. Also an annotation Python cannot read as a class, and a
      parameter that must be given by name.
    """
    import functools
    import inspect
    import sys
    from collections.abc import Callable
    from worktoy.waitaminute import TypeException
    from ..cute import Signal
    if not callable(handler):
      raise TypeException('handler', handler, Callable)
    if QHttpServerRouterRule._isMember(context, handler):
      handler = getattr(context, handler.__name__)
    forms = Signal._readFormsOf(handler)
    if len(forms) == 1:
      return (*forms[0],)
    if forms:
      infoSpec = """Qt takes one function as a handler and reads the types
      of its parameters off it, and %r is %d functions of one name
      ('@overload')."""
      info = infoSpec % (handler, len(forms))
      raise TypeError(' '.join(info.split()))
    try:
      signature = inspect.signature(handler)
    except (TypeError, ValueError) as error:
      infoSpec = """Qt reads the types of the parameters of a handler off
      it, and Python cannot read the parameters of %r: %s."""
      info = infoSpec % (handler, error)
      raise TypeError(' '.join(info.split())) from error
    #  Where the handler was written: the names its module has, by which
    #  an annotation that is text is read.
    holder = handler
    while isinstance(holder, functools.partial):
      holder = holder.func
    if not hasattr(holder, '__globals__'):
      holder = getattr(type(holder), '__call__', holder)
    names = getattr(holder, '__globals__', None)
    if names is None:
      module = sys.modules.get(getattr(holder, '__module__', None), None)
      names = dict() if module is None else vars(module)
    found = []
    for parameter in signature.parameters.values():
      if parameter.kind == parameter.VAR_POSITIONAL:
        infoSpec = """Qt reads the type of each parameter off a handler,
        and %r takes any number of arguments ('*%s'), which says no
        types. C++ refuses such a functor."""
        info = infoSpec % (handler, parameter.name)
        raise TypeError(' '.join(info.split()))
      if parameter.kind == parameter.VAR_KEYWORD:
        continue
      if parameter.kind == parameter.KEYWORD_ONLY:
        if parameter.default is not parameter.empty:
          continue
        infoSpec = """Qt hands a handler nothing by name, and %r must be
        given '%s' by name."""
        info = infoSpec % (handler, parameter.name)
        raise TypeError(' '.join(info.split()))
      cls = parameter.annotation
      if cls is parameter.empty:
        infoSpec = """Qt reads the type of each parameter off a handler,
        and the parameter '%s' of %r says none: annotate it with its
        class, as '%s: int'. C++ refuses a parameter of no type
        ('auto')."""
        info = infoSpec % (parameter.name, handler, parameter.name)
        raise TypeError(' '.join(info.split()))
      if isinstance(cls, str):
        try:
          cls = eval(cls, names)
        except NameError as nameError:
          #  A class brought in inside a function, which the module of
          #  the handler does not know: a cute class by the name C++
          #  gives it, or a sized number of cutienator.cute.
          from .. import cute
          text = parameter.annotation
          cls = MetaCute._getMadeClasses().get(text, None)
          number = getattr(cute, text, None) if text.isidentifier() else 0
          if cls is None and isinstance(number, type) and issubclass(
              number, cute.CuteNumber):
            cls = number
          if not isinstance(cls, type):
            infoSpec = """The parameter '%s' of %r is annotated with the
            text '%s', which Python cannot read as a class by the names
            of the module the handler was written in, and which is the
            name of no cute class: %s."""
            info = infoSpec % (
                parameter.name, handler, text, nameError)
            raise TypeError(' '.join(info.split())) from nameError
        except Exception as error:
          infoSpec = """The parameter '%s' of %r is annotated with the
          text '%s', which Python cannot read as a class by the names of
          the module the handler was written in: %s: %s."""
          info = infoSpec % (
              parameter.name, handler, parameter.annotation,
              type(error).__name__, error)
          raise TypeError(' '.join(info.split())) from error
      if not isinstance(cls, type):
        infoSpec = """Qt reads the type of each parameter off a handler,
        and the parameter '%s' of %r is annotated with %r, which is no
        class."""
        info = infoSpec % (parameter.name, handler, cls)
        raise TypeError(' '.join(info.split()))
      found.append(cls)
    return (*found,)

  @staticmethod
  def _isMember(context: Any, handler: Any) -> bool:
    """Says whether a handler is a function of the class of 'context',
    read through the class as C++ writes '&Receiver::page', which Qt
    calls on the context: what 'std::is_member_function_pointer' says of
    a functor of C++. A static function of the class, which reads
    through the class as the very function, is none: C++ calls it
    without the object. Written by hand."""
    import inspect
    name = getattr(handler, '__name__', None)
    if context is None or not isinstance(name, str):
      return False
    if getattr(type(context), name, None) is not handler:
      return False
    found = inspect.getattr_static(type(context), name, None)
    return not isinstance(found, staticmethod)

  @staticmethod
  def _findMetaType(cls: type) -> Any:
    """
    Gives the QMetaType Qt reads the class of a parameter of a handler
    by, as Qt's 'ViewTraits::Arguments::metaType<Idx>()' gives it for a
    functor of C++: by its regular expression among the converters of a
    QHttpServerRouter a piece of a path is found. Written by hand, for
    'QHttpServerRouter.addRuleHelper' and 'QHttpServer.route'.

    A QHttpServerRequest and a QHttpServerResponder are no pieces of a
    path: 'void', as Qt has it. One of cutienator's sized numbers is the
    number of C++ of that width and sign, as 'uint' for 'quint32'. Any
    other class is what 'QMetaType.fromType' gives: 'int' for int,
    'double' for float, 'QString' for str, 'QByteArray' for bytes, and
    its own type for a cute class.

    Raises
    ------

    TypeError
      What the C++ compiler refuses: a type that is not copy
      constructible, as a QObject, and what has no QMetaType.
    """
    from ..cute import CuteNumber
    from ..QtCore import QMetaType
    from . import QHttpServerResponder
    if cls is QHttpServerRequest or cls is QHttpServerResponder:
      return QMetaType(QMetaType.Type.Void.value)
    if not isinstance(cls, type):
      infoSpec = """ViewHandler arguments error: Qt reads the type of a
      parameter by its class, and %r is none."""
      raise TypeError(' '.join((infoSpec % (cls,)).split()))
    if issubclass(cls, CuteNumber) and cls.__qt_type__ is not None:
      #  The number of C++ of that width and sign, by the name Qt's
      #  meta-types give it.
      metaType = QMetaType(Rituals.callFrom(
          'QtCore', 'ritual_cute_type_id', cls.__qt_type__.encode()))
    else:
      metaType = QMetaType.fromType(cls)
    if not metaType.isCopyConstructible():
      infoSpec = """ViewHandler arguments error: Type is not copy
      constructible: Qt hands a handler a value of each type it takes,
      and a '%s' cannot be copied."""
      raise TypeError(' '.join((infoSpec % cls.__name__).split()))
    return metaType

  @staticmethod
  @overload(QObject, object, QRegularExpressionMatch, object, tuple)
  @overload(NoneType, object, QRegularExpressionMatch, object, tuple)
  def bindCapturedImpl(
      context: Optional[QObject],
      handler: Callable,
      match: QRegularExpressionMatch,
      indexes: Any,
      viewTraits: Tuple[type, ...],
  ) -> Callable:
    """
    Binds a handler to the pieces of a path Qt captured for the parameters
    at the places given, as Qt's template 'ViewTraits::BindableType
    QHttpServerRouterRule::bindCapturedImpl<ViewHandler, ViewTraits,
    Cx...>(const ContextType *context, ViewHandler &&handler, const
    QRegularExpressionMatch &match, std::index_sequence<Cx...>)' does, the
    inner step of 'bindCaptured'. Written by hand, as Qt's lines: for each
    place 'Cx', 'QVariant(match.captured(Cx + 1)).value(cls)' with the
    class of that parameter, and 'bind_front' of the handler and the
    values, with the context first for a handler that is a function of its
    class.

    The places, which C++ writes as the type of an empty object, are any
    iterable of whole numbers, as 'range(2)' or '(0, 1)'. The classes of
    the parameters, which C++ writes as 'ViewTraits' in angle brackets,
    come after the values.

    A piece for one of cutienator's sized numbers is read as a whole
    number of 64 bits and then made that size, so one it cannot hold
    raises 'OverflowError', where C++ cuts it short. A piece for int is
    one for C++'s 'int', and one for float one for C++'s 'double': one
    they cannot hold raises 'OverflowError' too, where C++ hands the
    handler 0.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverrouterrule.html#bindCapturedImpl

    Parameters
    ----------

    context : Optional[QObject]
      The object a handler that is a function of its class is called on.
      For any other handler Qt does not read it, and None does.

    handler : Callable
      Any callable of Python.

    match : QRegularExpressionMatch
      What the path matched: piece 'Cx + 1' goes to the parameter at 'Cx'.

    indexes : Any
      The places of the parameters to bind, counted from 0.

    viewTraits : Tuple[type, ...]
      The class of each parameter of the handler, in order.

    Returns
    -------

    Callable
      A function taking what the handler takes after the values bound.

    Raises
    ------

    TypeException
      'indexes' is no iterable of whole numbers.

    IndexError
      A place is none of a parameter of the handler.

    TypeError
      A place is that of a QHttpServerRequest or a QHttpServerResponder,
      which no piece of a path is made into, or Qt cannot convert the
      piece to the class of the parameter, where C++ hands the handler an
      empty value.

    OverflowError
      A piece is a number the class of its parameter cannot hold: a
      sized number, C++'s 'int' for int, 'double' for float.
    """
    import re
    from collections.abc import Iterable
    from worktoy.waitaminute import TypeException
    from ..cute import CuteNumber
    from ..QtCore import QMetaType, QVariant
    from . import QHttpServerResponder
    try:
      places = [*iter(indexes)]
    except TypeError as typeError:
      raise TypeException('indexes', indexes, Iterable) from typeError
    #  The text of a whole number and of a decimal one, as the converters
    #  of Qt's router find them: what Qt fails to convert although it is
    #  written so is too large for the type, not of another kind.
    whole = re.compile(r'\s*[+-]?[0-9]+\s*')
    decimal = re.compile(r'\s*[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)\s*')
    values = []
    for place in places:
      if isinstance(place, bool) or not isinstance(place, int):
        raise TypeException('indexes', place, int)
      if not 0 <= place < len(viewTraits):
        infoSpec = """The handler has %d parameters, and none at the place
        %d."""
        info = infoSpec % (len(viewTraits), place)
        raise IndexError(' '.join(info.split()))
      cls = viewTraits[place]
      if cls is QHttpServerRequest or cls is QHttpServerResponder:
        infoSpec = """The parameter at the place %d is a %s, which Qt
        hands the handler itself: no piece of a path is made into one."""
        info = infoSpec % (place, cls.__name__)
        raise TypeError(' '.join(info.split()))
      text = match.captured(place + 1)
      box = QVariant(text)
      infoSpec = """Qt cannot convert the piece '%s' of the path to a
      '%s'."""
      refused = ' '.join((infoSpec % (text, cls.__name__)).split())
      if isinstance(cls, type) and issubclass(cls, CuteNumber):
        #  The whole number first, as wide as C++ has one, with a sign or
        #  without; then the size of the class, which refuses what it
        #  cannot hold.
        wide = 'qlonglong' if cls.__least__ < 0 else 'qulonglong'
        wideType = QMetaType(Rituals.callFrom(
            'QtCore', 'ritual_cute_type_id', wide.encode()))
        if box.convert(wideType):
          values.append(cls(box.value()))
          continue
        if whole.fullmatch(text) is None:
          raise TypeError(refused)
        infoSpec = """A '%s' holds %d to %d, not %s."""
        info = infoSpec % (cls.__name__, cls.__least__, cls.__most__, text)
        raise OverflowError(' '.join(info.split()))
      try:
        value = box.value(cls)
      except TypeError as typeError:
        if cls is int and whole.fullmatch(text) is not None:
          value = int(text)
        elif cls is float and decimal.fullmatch(text) is not None:
          infoSpec = """The piece '%s' of the path is for a parameter of
          C++'s 'double', which holds no number this large."""
          info = infoSpec % text
          raise OverflowError(' '.join(info.split())) from typeError
        else:
          raise TypeError(refused) from typeError
      if cls is int and not -2 ** 31 <= value < 2 ** 31:
        infoSpec = """The piece '%s' of the path is for a parameter of
        C++'s 'int', which holds whole numbers from %d to %d."""
        info = infoSpec % (text, -2 ** 31, 2 ** 31 - 1)
        raise OverflowError(' '.join(info.split()))
      values.append(value)
    if QHttpServerRouterRule._isMember(context, handler):
      return QHttpServerRouterRule.bind_front(handler, context, *values)
    return QHttpServerRouterRule.bind_front(handler, *values)

  @staticmethod
  def bind_front(f: Callable, *args: Any) -> Callable:
    """
    Gives a function that calls 'f' with 'args' before what it is called
    with itself, as Qt's template 'auto
    QHttpServerRouterRule::bind_front(F &&f, Args &&...args)' does, Qt's
    own 'std::bind_front' of C++20: 'bind_front(f, 1, 2)(3)' is 'f(1, 2,
    3)'. Written by hand, in Python alone: it is 'functools.partial(f,
    *args)', which holds 'f' and the arguments as long as it lives.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverrouterrule.html#bind_front

    Parameters
    ----------

    f : Callable
      Any callable of Python.

    *args : Any
      What 'f' is handed first, each as it is.

    Returns
    -------

    Callable
      The function, taking the arguments that are left.

    Raises
    ------

    TypeException
      'f' cannot be called, which the C++ compiler refuses.
    """
    import functools
    from collections.abc import Callable
    from worktoy.waitaminute import TypeException
    if not callable(f):
      raise TypeException('f', f, Callable)
    return functools.partial(f, *args)

  @overload(object, object)
  def createPathRegexp(
      self,
      metaTypes: Iterable[QMetaType],
      converters: QHash[QMetaType, str],
  ) -> bool:
    """
    Writes the regular expression requests are matched by, of the path
    pattern of the rule, the types of the pieces of the path and the
    converters of a router, as Qt's 'bool
    QHttpServerRouterRule::createPathRegexp(std::initializer_list<QMetaType>
    metaTypes, const QHash<QMetaType, QString> &converters)' does, which
    'QHttpServerRouter.addRuleImpl' calls. Written by hand: the list in
    braces of C++ is any iterable of QMetaType objects, and a ritual
    written by hand runs Qt's function with a list written out in C++:

      rule.createPathRegexp(
          [QMetaType.fromType(int)], router.converters())

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverrouterrule.html#createPathRegexp

    Parameters
    ----------

    metaTypes : Iterable[QMetaType]
      A list, a tuple, a generator or any other iterable of Python, holding
      QMetaType objects and nothing else, at most 64 of them: the type of
      each '<arg>' of the path, in order. A QMetaType of 'void' stands for
      no piece of a path.

    converters : QHash[QMetaType, str]
      The regular expression of each type, as 'QHttpServerRouter.converters'
      gives them: a QHash[QMetaType, str], or a list or a tuple of pairs, a
      QMetaType and its text, or a dict, of which one is made for the call
      (a QMetaType is no key of a dict of Python, so only an empty dict
      gets that far). Qt reads it, and it stays Python's own.

    Returns
    -------

    bool
      Qt's answer: True where it wrote the expression; False where a type
      has no converter, or the path has an '<arg>' no type fills, and the
      rule then keeps the expression it had.

    Raises
    ------

    TypeException
      'metaTypes' is no iterable, or holds something that is no QMetaType;
      or 'converters' is no map of QMetaType to text and nothing one can be
      made of.

    TypeError
      A pair of 'converters' is no QMetaType and text.

    ValueError
      More than 64 types are given: C++ makes the list Qt takes only of
      types written out in the code, and the ritual holds one written out
      for each length up to 64.

    Nothing reaches C++ when one of these is raised.
    """
    import ctypes
    from collections.abc import Iterable
    from worktoy.waitaminute import TypeException
    from ..QtCore import QHash, QMetaType
    try:
      iterator = iter(metaTypes)
    except TypeError as typeError:
      raise TypeException('metaTypes', metaTypes, Iterable) from typeError
    #  Read apart from 'iter': what the iterable raises itself is its own.
    types = [*iterator]
    for index, metaType in enumerate(types):
      if not isinstance(metaType, QMetaType):
        raise TypeException('metaTypes[%d]' % index, metaType, QMetaType)
    #  As many as the ritual has a list written out for:
    #  'cuteMostPathTypes' of its ritual file.
    if len(types) > 64:
      infoSpec = """Qt's 'createPathRegexp' takes the types as a list
      written out in C++, which the ritual has for up to 64 types, and %d
      are given."""
      raise ValueError(' '.join((infoSpec % len(types)).split()))
    converterMap = QHash[QMetaType, str]
    if not isinstance(converters, converterMap):
      if not isinstance(converters, (dict, list, tuple)):
        raise TypeException('converters', converters, converterMap)
      converters = converterMap(converters)
    #  The ritual takes the addresses of the QMetaType objects, as an
    #  array, and their count. 'types' holds the objects until it has run.
    addresses = [self._valueOf(metaType) for metaType in types]
    array = (ctypes.c_void_p * len(addresses))(*addresses)
    return self.uglySide.call(
        'ritual_cute_http_rule_create_path_regexp',
        ctypes.addressof(array), len(addresses), self._valueOf(converters),
    )
