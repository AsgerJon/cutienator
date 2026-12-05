"""
QV4::NumberLocale binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4numberobject_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::NumberLocale to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field

from ..occult import Rituals
from ..QtCore import QLocale

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class NumberLocale(QLocale):
  """
  The cute side of Qt's QV4::NumberLocale: a plain Python object standing in
  front of one C++ QV4::NumberLocale.

  It is built on the cute 'QLocale', as Qt's QV4::NumberLocale is built on
  Qt's QLocale, and has everything that class has.

  C++ hands a QV4::NumberLocale around as a copy, so every C++
  QV4::NumberLocale behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QV4::NumberLocale yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QV4::NumberLocale that
  Python can read are attributes, 1 in all: 'defaultDoublePrecision'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::NumberLocale::~NumberLocale()': the destructor: Python removes
    its C++ QV4::NumberLocale by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QV4::NumberLocale is created at the first use, not by
    'QV4::NumberLocale(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::NumberLocale back gives a copy the ritual made
    for Python, in a new cute QV4::NumberLocale.
  - Each name of Qt's QV4::NumberLocale that has no cute function yet,
    'instance', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::NumberLocale'

  #  Qt's '~QV4::NumberLocale()'. Naming it makes this a value class: Python
  #  owns every C++ QV4::NumberLocale behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN3QV412NumberLocaleD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::NumberLocale, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  defaultDoublePrecision = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @defaultDoublePrecision.GET
  def _getDefaultDoublePrecision(self) -> int:
    """
    Reads Qt's data member 'int QV4::NumberLocale::defaultDoublePrecision'.
    """
    #  reads the data member const int
    #      QV4::NumberLocale::defaultDoublePrecision
    return self.uglySide.call(
        'ritual_get_3QV412NumberLocale22defaultDoublePrecision',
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

  def __copy__(self) -> NumberLocale:
    """
    Gives a new QV4::NumberLocale made by Qt's copy constructor: a C++
    QV4::NumberLocale of its own, which Python owns, holding what this one
    holds.
    """
    return NumberLocale(self)

  def __deepcopy__(self, memo: dict) -> NumberLocale:
    """As '__copy__': C++ copies a QV4::NumberLocale whole."""
    return NumberLocale(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QV4::NumberLocale::NumberLocale()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-numberlocale.html#NumberLocale
    """
    #  QV4::NumberLocale::NumberLocale()
    self._noteCreation(NumberLocale, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV412NumberLocaleC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: NumberLocale) -> None:
    """
    Notes what was given, for Qt's 'QV4::NumberLocale::NumberLocale(const
    QV4::NumberLocale &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-numberlocale.html#NumberLocale

    Parameters
    ----------

    other : NumberLocale
      Passed on as a value: Qt reads the C++ QV4::NumberLocale, which stays
      Python's own.
    """
    #  QV4::NumberLocale::NumberLocale(const QV4::NumberLocale &other)
    self._noteCreation(NumberLocale, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV412NumberLocaleC1ERKS0_', self._valueOf(other),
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
  def instance(*__, **_) -> Never:
    """
    Qt's 'const NumberLocale *QV4::NumberLocale::instance()': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: use of undeclared identifier 'numberLocaleHolder'.
    """
    raise NotImplementedError(
        "'QV4.NumberLocale.instance' has no cute function yet. Qt's 'const "
        "NumberLocale *QV4::NumberLocale::instance()': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'numberLocaleHolder'.")
