"""
QQmlSA::Method binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlCompiler/qqmlsa.h, Qt 6.12.0. Changes made here are lost, save
#  'Methods.__iter__', 'Methods.begin', 'Methods.constBegin',
#  'Methods.constEnd', 'Methods.end', 'Methods._walkFrom', 'Methods.__doc__',
#  written by hand on 2026-12-12 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ...cute import CuteMixin, MetaCute, WAIT
from ...occult import Rituals
from .. import QQmlSA

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Iterator, List


class Method(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlSA::Method: a plain Python object standing in
  front of one C++ QQmlSA::Method.

  C++ hands a QQmlSA::Method around as a copy, so every C++ QQmlSA::Method
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlSA::Method that has a ritual and that Python can
  call so far, 5 names in all: 'methodName', 'sourceLocation', 'methodType',
  '__eq__', '__ne__'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlSA::Method::Method(Method &&a0)': takes a type Python has no
    way to hand over yet.
  - Qt's 'Method &QQmlSA::Method::operator=(const Method &a0)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'Method &QQmlSA::Method::operator=(Method &&a0)': assignment: Python
    binds a name and has no operator for it.
  - Qt's 'QQmlSA::Method::~Method()': the destructor: Python removes its C++
    QQmlSA::Method by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 14 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QQmlSA::Method is created at the first use, not by
    'QQmlSA::Method(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlSA::Method back gives a copy the ritual made for
    Python, in a new cute QQmlSA::Method.
  """

  #  The classes Qt writes inside QQmlSA::Method, each a class in here as in
  #  C++.

  class Methods(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlSA::Method::Methods: a plain Python object
    standing in front of one C++ QQmlSA::Method::Methods.

    C++ hands a QQmlSA::Method::Methods around as a copy, so every C++
    QQmlSA::Method::Methods behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QQmlSA::Method::Methods that has a ritual and that
    Python can call so far, 5 names in all: 'begin', 'constBegin',
    'constEnd', 'end', '__iter__', written by hand. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlSA::Method::Methods::~Methods()': the destructor: Python
      removes its C++ QQmlSA::Method::Methods by it, and has no other use for
      it.

    What has no ritual
    ------------------

    2 of the 9 functions Qt declares: 2 not a gap.

    What to expect
    --------------

    - The C++ QQmlSA::Method::Methods is created at the first use, not by
      'QQmlSA::Method::Methods(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlSA::Method::Methods back gives a copy the
      ritual made for Python, in a new cute QQmlSA::Method::Methods.
    - 'for method in methods' goes through the methods Qt holds, as C++
      writes 'for (const auto &method : methods)', each a copy Python owns:
      Python's way of Qt's iterators of C++, which have no cute class.
      'begin()', 'constBegin()', 'end()' and 'constEnd()' call Qt's and give
      an iterator of Python going from where Qt's stands to the end. Written
      by hand, on rituals written by hand of Qt's public 'value()',
      'operator++()' and 'operator==' of the iterator; see 'constBegin'.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlSA::Method::Methods'

    #  Qt's '~QQmlSA::Method::Methods()'. Naming it makes this a value class:
    #  Python owns every C++ QQmlSA::Method::Methods behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN6QQmlSA6Method7MethodsD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Methods:
      """
      Gives a new QQmlSA::Method::Methods made by Qt's copy constructor: a
      C++ QQmlSA::Method::Methods of its own, which Python owns, holding what
      this one holds.
      """
      return Method.Methods(self)

    def __deepcopy__(self, memo: dict) -> Methods:
      """As '__copy__': C++ copies a QQmlSA::Method::Methods whole."""
      return Method.Methods(self)

    def __iter__(self) -> Iterator[Method]:
      """
      Gives each method, as C++ goes through them with 'for (const auto
      &method : methods)', from Qt's 'constBegin()' to its 'constEnd()'; see
      'constBegin'. Written by hand.
      """
      return self.constBegin()

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QQmlSA::Method::Methods::Methods()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlsa-method-methods.html#Methods
      """
      #  QQmlSA::Method::Methods::Methods()
      self._noteCreation(Method.Methods, lambda: Rituals.callFrom(
          'QtQmlCompiler', 'ritual_ZN6QQmlSA6Method7MethodsC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Method.Methods) -> None:
      """
      Calls Qt's 'QQmlSA::Method::Methods::Methods(const Methods &a0)' at
      once, as C++ does: Qt reads what it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlsa-method-methods.html#Methods

      Parameters
      ----------

      other : Method.Methods
        Passed on as a value: Qt reads the C++ QQmlSA::Method::Methods, which
        stays Python's own.
      """
      #  QQmlSA::Method::Methods::Methods(const Methods &a0)
      self._noteCreation(Method.Methods, lambda: Rituals.callFrom(
          'QtQmlCompiler', 'ritual_ZN6QQmlSA6Method7MethodsC1ERKS1_',
          self._valueOf(other),
      ))
      self._getUglySide()

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def begin(self) -> Iterator[Method]:
      """
      Calls Qt's 'QMultiHash<QString, Method>::const_iterator
      QQmlSA::Method::Methods::begin() const', the same as Qt's
      'constBegin()', and gives the methods from where its iterator stands
      to the end, as 'constBegin' does. Written by hand.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlsa-method-methods.html#begin

      Returns
      -------

      Iterator[Method]
        Each method, a copy Python owns.
      """
      #  QMultiHash<QString, Method>::const_iterator
      #      QQmlSA::Method::Methods::begin() const
      return self._walkFrom('ritual_ZNK6QQmlSA6Method7Methods5beginEv')

    def constBegin(self) -> Iterator[Method]:
      """
      Calls Qt's 'QMultiHash<QString, Method>::const_iterator
      QQmlSA::Method::Methods::constBegin() const', and gives the
      methods from where its iterator stands, the first, to Qt's
      'constEnd()', in Qt's order. Written by hand.

      Qt's iterator of C++, 'QMultiHash<QString,
      QQmlSA::Method>::const_iterator', has no cute class, so Python is given
      an iterator of its own in its place, as 'for method in methods' uses:
      each method is read by the iterator's 'value()', a copy made for Python
      to own, and the iterator is stepped by its 'operator++()' until its
      'operator==' says it stands where 'constEnd()' does, by rituals written
      by hand of those public functions of Qt. The whole walk is done at the
      call, and Qt's two iterators are removed after it, so what is given
      holds nothing of Qt's. Qt keys each method by the name of the method,
      which 'methodName()' of the method gives.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlsa-method-methods.html#constBegin

      Returns
      -------

      Iterator[Method]
        Each method, a copy Python owns.
      """
      #  QMultiHash<QString, Method>::const_iterator
      #      QQmlSA::Method::Methods::constBegin() const
      return self._walkFrom(
          'ritual_ZNK6QQmlSA6Method7Methods10constBeginEv')

    def constEnd(self) -> Iterator[Method]:
      """
      Calls Qt's 'QMultiHash<QString, Method>::const_iterator
      QQmlSA::Method::Methods::constEnd() const', and gives the
      methods from where its iterator stands, past the last, to the end:
      none. An iterator of Python knows its end, so a program has no use
      for it beside 'constBegin'; it is here for a program written as C++
      is. Written by hand; see 'constBegin'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlsa-method-methods.html#constEnd

      Returns
      -------

      Iterator[Method]
        An iterator giving nothing.
      """
      #  QMultiHash<QString, Method>::const_iterator
      #      QQmlSA::Method::Methods::constEnd() const
      return self._walkFrom('ritual_ZNK6QQmlSA6Method7Methods8constEndEv')

    def end(self) -> Iterator[Method]:
      """
      Calls Qt's 'QMultiHash<QString, Method>::const_iterator
      QQmlSA::Method::Methods::end() const', the same as Qt's
      'constEnd()', and gives the methods from where its iterator stands
      to the end: none, as 'constEnd' does. Written by hand.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlsa-method-methods.html#end

      Returns
      -------

      Iterator[Method]
        An iterator giving nothing.
      """
      #  QMultiHash<QString, Method>::const_iterator
      #      QQmlSA::Method::Methods::end() const
      return self._walkFrom('ritual_ZNK6QQmlSA6Method7Methods3endEv')

    def _walkFrom(self, ritualName: str) -> Iterator[Method]:
      """
      Gives the methods from where the iterator of C++ a ritual of
      'begin', 'constBegin', 'end' or 'constEnd' gives stands to where the
      one of 'constEnd' stands, each a copy Python owns, by the rituals
      written by hand on 2026-12-12 of the iterator's public 'operator==',
      'value()' and 'operator++()'. Both iterators are Python's for the
      walk alone, and removed after it, as it ends or raises. Written by
      hand.
      """
      drop = (
          'ritual_drop_QQmlSA_Method_Methods__QMultiHash_'
          'QString_QQmlSA_Method_const_iterator')
      equal = 'ritual_cute_qml_sa_methods_iterator_equal'
      value = 'ritual_cute_qml_sa_methods_iterator_value'
      step = 'ritual_cute_qml_sa_methods_iterator_step'
      found = []  # type: List[Method]
      #  QMultiHash<QString, Method>::const_iterator
      #      QQmlSA::Method::Methods::constEnd() const
      end = self.uglySide.call(
          'ritual_ZNK6QQmlSA6Method7Methods8constEndEv')
      try:
        at = self.uglySide.call(ritualName)
        try:
          while not Rituals.callFrom('QtQmlCompiler', equal, at, end):
            found.append(Method._cuteOwning(
                Rituals.callFrom('QtQmlCompiler', value, at)))
            Rituals.callFrom('QtQmlCompiler', step, at)
        finally:
          Rituals.callFrom('QtQmlCompiler', drop, at)
      finally:
        Rituals.callFrom('QtQmlCompiler', drop, end)
      return iter(found)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlSA::Method'

  #  Qt's '~QQmlSA::Method()'. Naming it makes this a value class: Python
  #  owns every C++ QQmlSA::Method behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN6QQmlSA6MethodD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def methodName(self) -> str:
    """
    Calls Qt's 'QString QQmlSA::Method::methodName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsa-method.html#methodName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlSA::Method::methodName() const
    return self.uglySide.call('ritual_ZNK6QQmlSA6Method10methodNameEv')

  def sourceLocation(self) -> QQmlSA.SourceLocation:
    """
    Calls Qt's 'QQmlSA::SourceLocation QQmlSA::Method::sourceLocation()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsa-method.html#sourceLocation

    Returns
    -------

    QQmlSA.SourceLocation
      A new cute QQmlSA::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  QQmlSA::SourceLocation QQmlSA::Method::sourceLocation() const
    address = self.uglySide.call(
        'ritual_ZNK6QQmlSA6Method14sourceLocationEv',
    )
    return QQmlSA.SourceLocation._cuteOwning(address)

  def methodType(self) -> QQmlSA.MethodType:
    """
    Calls Qt's 'MethodType QQmlSA::Method::methodType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsa-method.html#methodType

    Returns
    -------

    QQmlSA.MethodType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QQmlSA.MethodType(number)' gives.
    """
    #  MethodType QQmlSA::Method::methodType() const
    return QQmlSA.MethodType(self.uglySide.call(
        'ritual_ZNK6QQmlSA6Method10methodTypeEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Method:
    """
    Gives a new QQmlSA::Method made by Qt's copy constructor: a C++
    QQmlSA::Method of its own, which Python owns, holding what this one
    holds.
    """
    return Method(self)

  def __deepcopy__(self, memo: dict) -> Method:
    """As '__copy__': C++ copies a QQmlSA::Method whole."""
    return Method(self)

  @overload(THIS)
  def __eq__(self, rhs: Method) -> bool:
    """
    Calls Qt's 'bool operator==(const Method &lhs, const Method &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsa-method.html#operator==

    Parameters
    ----------

    rhs : Method
      Passed on as a value: Qt reads the C++ QQmlSA::Method, which stays
      Python's own.
    """
    #  bool operator==(const Method &lhs, const Method &rhs)
    return Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN6QQmlSAeqERKNS_6MethodES2_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, rhs: Method) -> bool:
    """
    Calls Qt's 'bool operator!=(const Method &lhs, const Method &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsa-method.html#operator!=

    Parameters
    ----------

    rhs : Method
      Passed on as a value: Qt reads the C++ QQmlSA::Method, which stays
      Python's own.
    """
    #  bool operator!=(const Method &lhs, const Method &rhs)
    return Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN6QQmlSAneERKNS_6MethodES2_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQmlSA::Method::Method()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsa-method.html#Method
    """
    #  QQmlSA::Method::Method()
    self._noteCreation(Method, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN6QQmlSA6MethodC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Method) -> None:
    """
    Calls Qt's 'QQmlSA::Method::Method(const Method &a0)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsa-method.html#Method

    Parameters
    ----------

    other : Method
      Passed on as a value: Qt reads the C++ QQmlSA::Method, which stays
      Python's own.
    """
    #  QQmlSA::Method::Method(const Method &a0)
    self._noteCreation(Method, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN6QQmlSA6MethodC1ERKS0_',
        self._valueOf(other),
    ))
    self._getUglySide()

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
