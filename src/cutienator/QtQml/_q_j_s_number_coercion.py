"""
QJSNumberCoercion binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/qjsnumbercoercion.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QJSNumberCoercion(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QJSNumberCoercion: a plain Python object standing in
  front of one C++ QJSNumberCoercion.

  C++ hands a QJSNumberCoercion around as a copy, so every C++
  QJSNumberCoercion behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QJSNumberCoercion that has a ritual and that Python
  can call so far, 9 names in all: 'isInteger', 'isArrayIndex', 'toInteger',
  'equals', 'roundTowards0', 'sign', 'isDenormal', 'exponent', 'significant'.
  It can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QJSNumberCoercion that Python can read are attributes, 1 in all: 'd';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'bool QJSNumberCoercion::isArrayIndex(quint64 i)': takes in Python
    what 'bool QJSNumberCoercion::isArrayIndex(qint64 i)' takes.
  - Qt's 'QJSNumberCoercion::~QJSNumberCoercion()': the destructor: Python
    removes its C++ QJSNumberCoercion by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QJSNumberCoercion is created at the first use, not by
    'QJSNumberCoercion(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QJSNumberCoercion back gives a copy the ritual made
    for Python, in a new cute QJSNumberCoercion.
  - Qt's QJSNumberCoercion has static functions beside functions of the
    object at 'toInteger'. Through an object, as in C++, a call only a static
    function takes is handed to it, through the class.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(float)
  def isInteger(d: float) -> bool:
    """
    Calls Qt's 'bool QJSNumberCoercion::isInteger(double d)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsnumbercoercion.html#isInteger

    Parameters
    ----------

    d : float
      Passed on as it is.
    """
    #  bool QJSNumberCoercion::isInteger(double d)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN17QJSNumberCoercion9isIntegerEd', d,
    )

  @staticmethod
  @overload(float)
  def isArrayIndex(d: float) -> bool:
    """
    Calls Qt's 'bool QJSNumberCoercion::isArrayIndex(double d)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qjsnumbercoercion.html#isArrayIndex

    Parameters
    ----------

    d : float
      Passed on as it is.
    """
    #  bool QJSNumberCoercion::isArrayIndex(double d)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN17QJSNumberCoercion12isArrayIndexEd', d,
    )

  @staticmethod
  @overload(int)
  def isArrayIndex(i: int) -> bool:
    """
    Calls Qt's 'bool QJSNumberCoercion::isArrayIndex(qint64 i)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qjsnumbercoercion.html#isArrayIndex

    Parameters
    ----------

    i : int
      Passed on as it is.
    """
    #  bool QJSNumberCoercion::isArrayIndex(qint64 i)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN17QJSNumberCoercion12isArrayIndexEx', i,
    )

  @staticmethod
  @overload(float)
  def toInteger(d: float) -> int:
    """
    Calls Qt's 'int QJSNumberCoercion::toInteger(double d)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsnumbercoercion.html#toInteger

    Parameters
    ----------

    d : float
      Passed on as it is.
    """
    #  int QJSNumberCoercion::toInteger(double d)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN17QJSNumberCoercion9toIntegerEd', d,
    )

  @overload()
  def toInteger(self) -> int:
    """
    Calls Qt's 'int QJSNumberCoercion::toInteger()'.

    Qt's own words: https://doc.qt.io/qt-6/qjsnumbercoercion.html#toInteger
    """
    #  int QJSNumberCoercion::toInteger()
    return self.uglySide.call('ritual_ZN17QJSNumberCoercion9toIntegerEv')

  @overload(float)
  def toInteger(self, *args: object, **kwargs: object) -> int:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QJSNumberCoercion.toInteger(...)',
    which calls Qt's 'static int QJSNumberCoercion::toInteger(double d)'.
    """
    return QJSNumberCoercion.toInteger(*args, **kwargs)

  @staticmethod
  @overload(float, float)
  def equals(lhs: float, rhs: float) -> bool:
    """
    Calls Qt's 'bool QJSNumberCoercion::equals(double lhs, double rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsnumbercoercion.html#equals

    Parameters
    ----------

    lhs : float
      Passed on as it is.

    rhs : float
      Passed on as it is.
    """
    #  bool QJSNumberCoercion::equals(double lhs, double rhs)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN17QJSNumberCoercion6equalsEdd', lhs, rhs,
    )

  @staticmethod
  @overload(float)
  def roundTowards0(d: float) -> float:
    """
    Calls Qt's 'double QJSNumberCoercion::roundTowards0(double d)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qjsnumbercoercion.html#roundTowards0

    Parameters
    ----------

    d : float
      Passed on as it is.
    """
    #  double QJSNumberCoercion::roundTowards0(double d)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN17QJSNumberCoercion13roundTowards0Ed', d,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QJSNumberCoercion'

  #  What C++ makes a QJSNumberCoercion of, unasked, where a
  #  QJSNumberCoercion is taken: the one argument of each constructor Qt does
  #  not declare 'explicit'. A call given one of these where a
  #  QJSNumberCoercion is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('float',)

  #  Qt's '~QJSNumberCoercion()'. Naming it makes this a value class: Python
  #  owns every C++ QJSNumberCoercion behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QJSNumberCoercionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QJSNumberCoercion, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> int:
    """
    Reads Qt's data member 'quint64 QJSNumberCoercion::d'.
    """
    #  reads the data member quint64 QJSNumberCoercion::d
    return self.uglySide.call('ritual_get_17QJSNumberCoercion1d')

  def sign(self) -> int:
    """
    Calls Qt's 'int QJSNumberCoercion::sign() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsnumbercoercion.html#sign
    """
    #  int QJSNumberCoercion::sign() const
    return self.uglySide.call('ritual_ZNK17QJSNumberCoercion4signEv')

  def isDenormal(self) -> bool:
    """
    Calls Qt's 'bool QJSNumberCoercion::isDenormal() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsnumbercoercion.html#isDenormal
    """
    #  bool QJSNumberCoercion::isDenormal() const
    return self.uglySide.call('ritual_ZNK17QJSNumberCoercion10isDenormalEv')

  def exponent(self) -> int:
    """
    Calls Qt's 'int QJSNumberCoercion::exponent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsnumbercoercion.html#exponent
    """
    #  int QJSNumberCoercion::exponent() const
    return self.uglySide.call('ritual_ZNK17QJSNumberCoercion8exponentEv')

  def significant(self) -> int:
    """
    Calls Qt's 'quint64 QJSNumberCoercion::significant() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsnumbercoercion.html#significant
    """
    #  quint64 QJSNumberCoercion::significant() const
    return self.uglySide.call('ritual_ZNK17QJSNumberCoercion11significantEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.SET
  def _setD(self, value: int) -> None:
    """
    Writes Qt's data member 'quint64 QJSNumberCoercion::d'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('d', value, int)
    #  writes the data member quint64 QJSNumberCoercion::d
    self.uglySide.call('ritual_set_17QJSNumberCoercion1d', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QJSNumberCoercion:
    """
    Gives a new QJSNumberCoercion made by Qt's copy constructor: a C++
    QJSNumberCoercion of its own, which Python owns, holding what this one
    holds.
    """
    return QJSNumberCoercion(self)

  def __deepcopy__(self, memo: dict) -> QJSNumberCoercion:
    """As '__copy__': C++ copies a QJSNumberCoercion whole."""
    return QJSNumberCoercion(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(float)
  def __init__(self, dbl: float) -> None:
    """
    Notes what was given, for Qt's
    'QJSNumberCoercion::QJSNumberCoercion(double dbl)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qjsnumbercoercion.html#QJSNumberCoercion

    Parameters
    ----------

    dbl : float
      Passed on as it is.
    """
    #  QJSNumberCoercion::QJSNumberCoercion(double dbl)
    self._noteCreation(QJSNumberCoercion, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN17QJSNumberCoercionC1Ed', dbl,
    ))

  @overload(THIS)
  def __init__(self, other: QJSNumberCoercion) -> None:
    """
    Notes what was given, for Qt's
    'QJSNumberCoercion::QJSNumberCoercion(const QJSNumberCoercion &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qjsnumbercoercion.html#QJSNumberCoercion

    Parameters
    ----------

    other : QJSNumberCoercion
      Passed on as a value: Qt reads the C++ QJSNumberCoercion, which stays
      Python's own.
    """
    #  QJSNumberCoercion::QJSNumberCoercion(const QJSNumberCoercion &other)
    self._noteCreation(QJSNumberCoercion, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN17QJSNumberCoercionC1ERKS_', self._valueOf(other),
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
