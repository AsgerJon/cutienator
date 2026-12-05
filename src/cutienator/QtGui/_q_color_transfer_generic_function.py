"""
QColorTransferGenericFunction binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qcolortransfergeneric_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QColorTransferGenericFunction to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QColorTransferGenericFunction(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QColorTransferGenericFunction: a plain Python object
  standing in front of one C++ QColorTransferGenericFunction.

  C++ hands a QColorTransferGenericFunction around as a copy, so every C++
  QColorTransferGenericFunction behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QColorTransferGenericFunction that has a ritual and
  that Python can call so far, 10 names in all: 'hlg', 'pq', 'apply',
  'applyInverse', '__eq__', '__ne__', 'hlgFromLinear', 'hlgToLinear',
  'pqToLinear', 'pqFromLinear'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QColorTransferGenericFunction that
  Python can read are attributes, 2 in all: 'm_toLinear', 'm_fromLinear'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QColorTransferGenericFunction::~QColorTransferGenericFunction()':
    the destructor: Python removes its C++ QColorTransferGenericFunction by
    it, and has no other use for it.
  - Qt's 'writes the data member ConverterPtr
    QColorTransferGenericFunction::m_toLinear': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member ConverterPtr
    QColorTransferGenericFunction::m_fromLinear': a data member of a type
    Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QColorTransferGenericFunction is created at the first use, not by
    'QColorTransferGenericFunction(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QColorTransferGenericFunction back gives a copy the
    ritual made for Python, in a new cute QColorTransferGenericFunction.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def hlg() -> QColorTransferGenericFunction:
    """
    Calls Qt's 'QColorTransferGenericFunction
    QColorTransferGenericFunction::hlg()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolortransfergenericfunction.html#hlg

    Returns
    -------

    QColorTransferGenericFunction
      A new cute QColorTransferGenericFunction around the copy Qt gave back.
      Python owns it.
    """
    #  QColorTransferGenericFunction QColorTransferGenericFunction::hlg()
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN29QColorTransferGenericFunction3hlgEv',
    )
    return QColorTransferGenericFunction._cuteOwning(address)

  @staticmethod
  def pq() -> QColorTransferGenericFunction:
    """
    Calls Qt's 'QColorTransferGenericFunction
    QColorTransferGenericFunction::pq()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolortransfergenericfunction.html#pq

    Returns
    -------

    QColorTransferGenericFunction
      A new cute QColorTransferGenericFunction around the copy Qt gave back.
      Python owns it.
    """
    #  QColorTransferGenericFunction QColorTransferGenericFunction::pq()
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN29QColorTransferGenericFunction2pqEv',
    )
    return QColorTransferGenericFunction._cuteOwning(address)

  @staticmethod
  @overload(float)
  def hlgFromLinear(x: float) -> float:
    """
    Calls Qt's 'float QColorTransferGenericFunction::hlgFromLinear(float x)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolortransfergenericfunction.html#hlgFromLinear

    Parameters
    ----------

    x : float
      Passed on as it is.
    """
    #  float QColorTransferGenericFunction::hlgFromLinear(float x)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN29QColorTransferGenericFunction13hlgFromLinearEf',
        x,
    )

  @staticmethod
  @overload(float)
  def hlgToLinear(x: float) -> float:
    """
    Calls Qt's 'float QColorTransferGenericFunction::hlgToLinear(float x)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolortransfergenericfunction.html#hlgToLinear

    Parameters
    ----------

    x : float
      Passed on as it is.
    """
    #  float QColorTransferGenericFunction::hlgToLinear(float x)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN29QColorTransferGenericFunction11hlgToLinearEf',
        x,
    )

  @staticmethod
  @overload(float)
  def pqToLinear(e: float) -> float:
    """
    Calls Qt's 'float QColorTransferGenericFunction::pqToLinear(float e)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolortransfergenericfunction.html#pqToLinear

    Parameters
    ----------

    e : float
      Passed on as it is.
    """
    #  float QColorTransferGenericFunction::pqToLinear(float e)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN29QColorTransferGenericFunction10pqToLinearEf', e,
    )

  @staticmethod
  @overload(float)
  def pqFromLinear(fd: float) -> float:
    """
    Calls Qt's 'float QColorTransferGenericFunction::pqFromLinear(float fd)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolortransfergenericfunction.html#pqFromLinear

    Parameters
    ----------

    fd : float
      Passed on as it is.
    """
    #  float QColorTransferGenericFunction::pqFromLinear(float fd)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN29QColorTransferGenericFunction12pqFromLinearEf',
        fd,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QColorTransferGenericFunction'

  #  Qt's '~QColorTransferGenericFunction()'. Naming it makes this a value
  #  class: Python owns every C++ QColorTransferGenericFunction behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN29QColorTransferGenericFunctionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QColorTransferGenericFunction, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_toLinear = Field()
  m_fromLinear = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_toLinear.GET
  def _getM_toLinear(self) -> Optional[int]:
    """
    Reads Qt's data member 'QColorTransferGenericFunction::ConverterPtr
    QColorTransferGenericFunction::m_toLinear'.
    """
    #  reads the data member ConverterPtr
    #      QColorTransferGenericFunction::m_toLinear
    return self.uglySide.call(
        'ritual_get_29QColorTransferGenericFunction10m_toLinear',
    )

  @m_fromLinear.GET
  def _getM_fromLinear(self) -> Optional[int]:
    """
    Reads Qt's data member 'QColorTransferGenericFunction::ConverterPtr
    QColorTransferGenericFunction::m_fromLinear'.
    """
    #  reads the data member ConverterPtr
    #      QColorTransferGenericFunction::m_fromLinear
    return self.uglySide.call(
        'ritual_get_29QColorTransferGenericFunction12m_fromLinear',
    )

  @overload(float)
  def apply(self, x: float) -> float:
    """
    Calls Qt's 'float QColorTransferGenericFunction::apply(float x) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolortransfergenericfunction.html#apply

    Parameters
    ----------

    x : float
      Passed on as it is.
    """
    #  float QColorTransferGenericFunction::apply(float x) const
    return self.uglySide.call(
        'ritual_ZNK29QColorTransferGenericFunction5applyEf', x,
    )

  @overload(float)
  def applyInverse(self, x: float) -> float:
    """
    Calls Qt's 'float QColorTransferGenericFunction::applyInverse(float x)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolortransfergenericfunction.html#applyInverse

    Parameters
    ----------

    x : float
      Passed on as it is.
    """
    #  float QColorTransferGenericFunction::applyInverse(float x) const
    return self.uglySide.call(
        'ritual_ZNK29QColorTransferGenericFunction12applyInverseEf', x,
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

  def __copy__(self) -> QColorTransferGenericFunction:
    """
    Gives a new QColorTransferGenericFunction made by Qt's copy constructor:
    a C++ QColorTransferGenericFunction of its own, which Python owns,
    holding what this one holds.
    """
    return QColorTransferGenericFunction(self)

  def __deepcopy__(self, memo: dict) -> QColorTransferGenericFunction:
    """As '__copy__': C++ copies a QColorTransferGenericFunction whole."""
    return QColorTransferGenericFunction(self)

  @overload(THIS)
  def __eq__(self, o: QColorTransferGenericFunction) -> bool:
    """
    Calls Qt's 'bool QColorTransferGenericFunction::operator==(const
    QColorTransferGenericFunction &o) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolortransfergenericfunction.html#operator==

    Parameters
    ----------

    o : QColorTransferGenericFunction
      Passed on as a value: Qt reads the C++ QColorTransferGenericFunction,
      which stays Python's own.
    """
    #  bool QColorTransferGenericFunction::operator==(const
    #      QColorTransferGenericFunction &o) const
    return self.uglySide.call(
        'ritual_ZNK29QColorTransferGenericFunctioneqERKS_', self._valueOf(o),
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
  def __ne__(self, o: QColorTransferGenericFunction) -> bool:
    """
    Calls Qt's 'bool QColorTransferGenericFunction::operator!=(const
    QColorTransferGenericFunction &o) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolortransfergenericfunction.html#operator!=

    Parameters
    ----------

    o : QColorTransferGenericFunction
      Passed on as a value: Qt reads the C++ QColorTransferGenericFunction,
      which stays Python's own.
    """
    #  bool QColorTransferGenericFunction::operator!=(const
    #      QColorTransferGenericFunction &o) const
    return self.uglySide.call(
        'ritual_ZNK29QColorTransferGenericFunctionneERKS_', self._valueOf(o),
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

  @overload(THIS)
  def __init__(self, other: QColorTransferGenericFunction) -> None:
    """
    Notes what was given, for Qt's
    'QColorTransferGenericFunction::QColorTransferGenericFunction(const
    QColorTransferGenericFunction &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolortransfergenericfunction.html

    Parameters
    ----------

    other : QColorTransferGenericFunction
      Passed on as a value: Qt reads the C++ QColorTransferGenericFunction,
      which stays Python's own.
    """
    #  QColorTransferGenericFunction::QColorTransferGenericFunction(const
    #      QColorTransferGenericFunction &other)
    self._noteCreation(
        QColorTransferGenericFunction, lambda: Rituals.callFrom(
            'QtGui', 'ritual_ZN29QColorTransferGenericFunctionC1ERKS_',
            self._valueOf(other),
        ))

  @overload()
  @overload(int)
  @overload(NoneType)
  @overload(int, int)
  @overload(int, NoneType)
  @overload(NoneType, int)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      toLinear: Optional[int] = None,
      fromLinear: Optional[int] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QColorTransferGenericFunction::QColorTransferGenericFunction(
    ConverterPtr toLinear, ConverterPtr fromLinear)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolortransfergenericfunction.html

    Parameters
    ----------

    toLinear : Optional[int]
      The address of a 'float (*)(float)', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.
      May be left out, as in Qt: it is then None.

    fromLinear : Optional[int]
      The address of a 'float (*)(float)', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.
      May be left out, as in Qt: it is then None.
    """
    #  QColorTransferGenericFunction::QColorTransferGenericFunction(
    #      ConverterPtr toLinear, ConverterPtr fromLinear)
    self._noteCreation(
        QColorTransferGenericFunction, lambda: Rituals.callFrom(
            'QtGui', 'ritual_ZN29QColorTransferGenericFunctionC1EPFffES1_',
            toLinear, fromLinear,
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
