"""
QColorTransferFunction binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qcolortransferfunction_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QColorTransferFunction to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, MetaCute
from ..occult import Rituals


class QColorTransferFunction(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QColorTransferFunction: a plain Python object
  standing in front of one C++ QColorTransferFunction.

  C++ hands a QColorTransferFunction around as a copy, so every C++
  QColorTransferFunction behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QColorTransferFunction that has a ritual and that
  Python can call so far, 14 names in all: 'isGamma', 'isIdentity', 'isSRgb',
  'apply', 'inverted', 'fromGamma', 'fromSRgb', 'fromProPhotoRgb',
  'fromBt2020', 'matches', '__eq__', '__ne__', 'paramCompare', 'updateHints'.
  It can be made from Python, in 4 ways; see '__init__'. The data members of
  Qt's QColorTransferFunction that Python can read are attributes, 8 in all:
  'm_a', 'm_b', 'm_c', 'm_d', 'm_e', 'm_f', 'm_g', 'm_flags'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QColorTransferFunction::~QColorTransferFunction()': the destructor:
    Python removes its C++ QColorTransferFunction by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QColorTransferFunction is created at the first use, not by
    'QColorTransferFunction(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QColorTransferFunction back gives a copy the ritual
    made for Python, in a new cute QColorTransferFunction.
  """

  #  The enums Qt writes inside QColorTransferFunction, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class Hint(CuteFlags, number='unsigned int', scoped=True):
    """
    The flags enum 'QColorTransferFunction::Hint' of Qt, with the 5 names Qt
    gives in it. Qt names the type of its combinations
    'QColorTransferFunction::Hints'. C++ keeps these names inside the enum,
    so the class that holds the enum does not have them.
    """

    NoHint = 0x0
    Calculated = 0x1
    IsGamma = 0x2
    IsIdentity = 0x4
    IsSRgb = 0x8

  Hints = Hint

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(float)
  def fromGamma(gamma: float) -> QColorTransferFunction:
    """
    Calls Qt's 'QColorTransferFunction
    QColorTransferFunction::fromGamma(float gamma)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolortransferfunction.html#fromGamma

    Parameters
    ----------

    gamma : float
      Passed on as it is.

    Returns
    -------

    QColorTransferFunction
      A new cute QColorTransferFunction around the copy Qt gave back. Python
      owns it.
    """
    #  QColorTransferFunction QColorTransferFunction::fromGamma(float gamma)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN22QColorTransferFunction9fromGammaEf', gamma,
    )
    return QColorTransferFunction._cuteOwning(address)

  @staticmethod
  def fromSRgb() -> QColorTransferFunction:
    """
    Calls Qt's 'QColorTransferFunction QColorTransferFunction::fromSRgb()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolortransferfunction.html#fromSRgb

    Returns
    -------

    QColorTransferFunction
      A new cute QColorTransferFunction around the copy Qt gave back. Python
      owns it.
    """
    #  QColorTransferFunction QColorTransferFunction::fromSRgb()
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN22QColorTransferFunction8fromSRgbEv',
    )
    return QColorTransferFunction._cuteOwning(address)

  @staticmethod
  def fromProPhotoRgb() -> QColorTransferFunction:
    """
    Calls Qt's 'QColorTransferFunction
    QColorTransferFunction::fromProPhotoRgb()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolortransferfunction.html#fromProPhotoRgb

    Returns
    -------

    QColorTransferFunction
      A new cute QColorTransferFunction around the copy Qt gave back. Python
      owns it.
    """
    #  QColorTransferFunction QColorTransferFunction::fromProPhotoRgb()
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN22QColorTransferFunction15fromProPhotoRgbEv',
    )
    return QColorTransferFunction._cuteOwning(address)

  @staticmethod
  def fromBt2020() -> QColorTransferFunction:
    """
    Calls Qt's 'QColorTransferFunction QColorTransferFunction::fromBt2020()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolortransferfunction.html#fromBt2020

    Returns
    -------

    QColorTransferFunction
      A new cute QColorTransferFunction around the copy Qt gave back. Python
      owns it.
    """
    #  QColorTransferFunction QColorTransferFunction::fromBt2020()
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN22QColorTransferFunction10fromBt2020Ev',
    )
    return QColorTransferFunction._cuteOwning(address)

  @staticmethod
  @overload(float, float)
  def paramCompare(p1: float, p2: float) -> bool:
    """
    Calls Qt's 'bool QColorTransferFunction::paramCompare(float p1, float
    p2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolortransferfunction.html#paramCompare

    Parameters
    ----------

    p1 : float
      Passed on as it is.

    p2 : float
      Passed on as it is.
    """
    #  bool QColorTransferFunction::paramCompare(float p1, float p2)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN22QColorTransferFunction12paramCompareEff',
        p1, p2,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QColorTransferFunction'

  #  Qt's '~QColorTransferFunction()'. Naming it makes this a value class:
  #  Python owns every C++ QColorTransferFunction behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QColorTransferFunctionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QColorTransferFunction, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_a = Field()
  m_b = Field()
  m_c = Field()
  m_d = Field()
  m_e = Field()
  m_f = Field()
  m_g = Field()
  m_flags = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_a.GET
  def _getM_a(self) -> float:
    """
    Reads Qt's data member 'float QColorTransferFunction::m_a'.
    """
    #  reads the data member float QColorTransferFunction::m_a
    return self.uglySide.call('ritual_get_22QColorTransferFunction3m_a')

  @m_b.GET
  def _getM_b(self) -> float:
    """
    Reads Qt's data member 'float QColorTransferFunction::m_b'.
    """
    #  reads the data member float QColorTransferFunction::m_b
    return self.uglySide.call('ritual_get_22QColorTransferFunction3m_b')

  @m_c.GET
  def _getM_c(self) -> float:
    """
    Reads Qt's data member 'float QColorTransferFunction::m_c'.
    """
    #  reads the data member float QColorTransferFunction::m_c
    return self.uglySide.call('ritual_get_22QColorTransferFunction3m_c')

  @m_d.GET
  def _getM_d(self) -> float:
    """
    Reads Qt's data member 'float QColorTransferFunction::m_d'.
    """
    #  reads the data member float QColorTransferFunction::m_d
    return self.uglySide.call('ritual_get_22QColorTransferFunction3m_d')

  @m_e.GET
  def _getM_e(self) -> float:
    """
    Reads Qt's data member 'float QColorTransferFunction::m_e'.
    """
    #  reads the data member float QColorTransferFunction::m_e
    return self.uglySide.call('ritual_get_22QColorTransferFunction3m_e')

  @m_f.GET
  def _getM_f(self) -> float:
    """
    Reads Qt's data member 'float QColorTransferFunction::m_f'.
    """
    #  reads the data member float QColorTransferFunction::m_f
    return self.uglySide.call('ritual_get_22QColorTransferFunction3m_f')

  @m_g.GET
  def _getM_g(self) -> float:
    """
    Reads Qt's data member 'float QColorTransferFunction::m_g'.
    """
    #  reads the data member float QColorTransferFunction::m_g
    return self.uglySide.call('ritual_get_22QColorTransferFunction3m_g')

  @m_flags.GET
  def _getM_flags(self) -> Hints:
    """
    Reads Qt's data member 'QColorTransferFunction::Hints
    QColorTransferFunction::m_flags'.
    """
    #  reads the data member Hints QColorTransferFunction::m_flags
    return QColorTransferFunction.Hints(self.uglySide.call(
        'ritual_get_22QColorTransferFunction7m_flags',
    ))

  def isGamma(self) -> bool:
    """
    Calls Qt's 'bool QColorTransferFunction::isGamma() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolortransferfunction.html#isGamma
    """
    #  bool QColorTransferFunction::isGamma() const
    return self.uglySide.call('ritual_ZNK22QColorTransferFunction7isGammaEv')

  def isIdentity(self) -> bool:
    """
    Calls Qt's 'bool QColorTransferFunction::isIdentity() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolortransferfunction.html#isIdentity
    """
    #  bool QColorTransferFunction::isIdentity() const
    return self.uglySide.call(
        'ritual_ZNK22QColorTransferFunction10isIdentityEv',
    )

  def isSRgb(self) -> bool:
    """
    Calls Qt's 'bool QColorTransferFunction::isSRgb() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolortransferfunction.html#isSRgb
    """
    #  bool QColorTransferFunction::isSRgb() const
    return self.uglySide.call('ritual_ZNK22QColorTransferFunction6isSRgbEv')

  @overload(float)
  def apply(self, x: float) -> float:
    """
    Calls Qt's 'float QColorTransferFunction::apply(float x) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolortransferfunction.html#apply

    Parameters
    ----------

    x : float
      Passed on as it is.
    """
    #  float QColorTransferFunction::apply(float x) const
    return self.uglySide.call(
        'ritual_ZNK22QColorTransferFunction5applyEf', x,
    )

  def inverted(self) -> QColorTransferFunction:
    """
    Calls Qt's 'QColorTransferFunction QColorTransferFunction::inverted()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolortransferfunction.html#inverted

    Returns
    -------

    QColorTransferFunction
      A new cute QColorTransferFunction around the copy Qt gave back. Python
      owns it.
    """
    #  QColorTransferFunction QColorTransferFunction::inverted() const
    address = self.uglySide.call(
        'ritual_ZNK22QColorTransferFunction8invertedEv',
    )
    return QColorTransferFunction._cuteOwning(address)

  @overload(THIS)
  def matches(self, o: QColorTransferFunction) -> bool:
    """
    Calls Qt's 'bool QColorTransferFunction::matches(const
    QColorTransferFunction &o) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolortransferfunction.html#matches

    Parameters
    ----------

    o : QColorTransferFunction
      Passed on as a value: Qt reads the C++ QColorTransferFunction, which
      stays Python's own.
    """
    #  bool QColorTransferFunction::matches(const QColorTransferFunction &o)
    #      const
    return self.uglySide.call(
        'ritual_ZNK22QColorTransferFunction7matchesERKS_', self._valueOf(o),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_a.SET
  def _setM_a(self, value: float) -> None:
    """
    Writes Qt's data member 'float QColorTransferFunction::m_a'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_a', value, int, float)
    #  writes the data member float QColorTransferFunction::m_a
    self.uglySide.call('ritual_set_22QColorTransferFunction3m_a', value)

  @m_b.SET
  def _setM_b(self, value: float) -> None:
    """
    Writes Qt's data member 'float QColorTransferFunction::m_b'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_b', value, int, float)
    #  writes the data member float QColorTransferFunction::m_b
    self.uglySide.call('ritual_set_22QColorTransferFunction3m_b', value)

  @m_c.SET
  def _setM_c(self, value: float) -> None:
    """
    Writes Qt's data member 'float QColorTransferFunction::m_c'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_c', value, int, float)
    #  writes the data member float QColorTransferFunction::m_c
    self.uglySide.call('ritual_set_22QColorTransferFunction3m_c', value)

  @m_d.SET
  def _setM_d(self, value: float) -> None:
    """
    Writes Qt's data member 'float QColorTransferFunction::m_d'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_d', value, int, float)
    #  writes the data member float QColorTransferFunction::m_d
    self.uglySide.call('ritual_set_22QColorTransferFunction3m_d', value)

  @m_e.SET
  def _setM_e(self, value: float) -> None:
    """
    Writes Qt's data member 'float QColorTransferFunction::m_e'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_e', value, int, float)
    #  writes the data member float QColorTransferFunction::m_e
    self.uglySide.call('ritual_set_22QColorTransferFunction3m_e', value)

  @m_f.SET
  def _setM_f(self, value: float) -> None:
    """
    Writes Qt's data member 'float QColorTransferFunction::m_f'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_f', value, int, float)
    #  writes the data member float QColorTransferFunction::m_f
    self.uglySide.call('ritual_set_22QColorTransferFunction3m_f', value)

  @m_g.SET
  def _setM_g(self, value: float) -> None:
    """
    Writes Qt's data member 'float QColorTransferFunction::m_g'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_g', value, int, float)
    #  writes the data member float QColorTransferFunction::m_g
    self.uglySide.call('ritual_set_22QColorTransferFunction3m_g', value)

  @m_flags.SET
  def _setM_flags(self, value: Hints) -> None:
    """
    Writes Qt's data member 'QColorTransferFunction::Hints
    QColorTransferFunction::m_flags'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QColorTransferFunction.Hints):
      raise TypeException('m_flags', value, QColorTransferFunction.Hints)
    #  writes the data member Hints QColorTransferFunction::m_flags
    self.uglySide.call(
        'ritual_set_22QColorTransferFunction7m_flags', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QColorTransferFunction:
    """
    Gives a new QColorTransferFunction made by Qt's copy constructor: a C++
    QColorTransferFunction of its own, which Python owns, holding what this
    one holds.
    """
    return QColorTransferFunction(self)

  def __deepcopy__(self, memo: dict) -> QColorTransferFunction:
    """As '__copy__': C++ copies a QColorTransferFunction whole."""
    return QColorTransferFunction(self)

  @overload(THIS)
  def __eq__(self, f2: QColorTransferFunction) -> bool:
    """
    Calls Qt's 'bool operator==(const QColorTransferFunction &f1, const
    QColorTransferFunction &f2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolortransferfunction.html#operator==

    Parameters
    ----------

    f2 : QColorTransferFunction
      Passed on as a value: Qt reads the C++ QColorTransferFunction, which
      stays Python's own.
    """
    #  bool operator==(const QColorTransferFunction &f1, const
    #      QColorTransferFunction &f2)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZeqRK22QColorTransferFunctionS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(f2),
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
  def __ne__(self, f2: QColorTransferFunction) -> bool:
    """
    Calls Qt's 'bool operator!=(const QColorTransferFunction &f1, const
    QColorTransferFunction &f2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolortransferfunction.html#operator!=

    Parameters
    ----------

    f2 : QColorTransferFunction
      Passed on as a value: Qt reads the C++ QColorTransferFunction, which
      stays Python's own.
    """
    #  bool operator!=(const QColorTransferFunction &f1, const
    #      QColorTransferFunction &f2)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZneRK22QColorTransferFunctionS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(f2),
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
    Notes what was given, for Qt's
    'QColorTransferFunction::QColorTransferFunction()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolortransferfunction.html#QColorTransferFunction
    """
    #  QColorTransferFunction::QColorTransferFunction()
    self._noteCreation(QColorTransferFunction, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN22QColorTransferFunctionC1Ev',
    ))

  @overload(float, float, float, float, float, float, float)
  def __init__(
      self,
      a: float,
      b: float,
      c: float,
      d: float,
      e: float,
      f: float,
      g: float,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QColorTransferFunction::QColorTransferFunction(float a, float b, float
    c, float d, float e, float f, float g)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolortransferfunction.html#QColorTransferFunction

    Parameters
    ----------

    a : float
      Passed on as it is.

    b : float
      Passed on as it is.

    c : float
      Passed on as it is.

    d : float
      Passed on as it is.

    e : float
      Passed on as it is.

    f : float
      Passed on as it is.

    g : float
      Passed on as it is.
    """
    #  QColorTransferFunction::QColorTransferFunction(float a, float b, float
    #      c, float d, float e, float f, float g)
    self._noteCreation(QColorTransferFunction, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN22QColorTransferFunctionC1Efffffff',
        a, b, c, d, e, f, g,
    ))

  @overload(float, float, float, float, float, float, float, Hints)
  def __init__(
      self,
      a: float,
      b: float,
      c: float,
      d: float,
      e: float,
      f: float,
      g: float,
      flags: Hints,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QColorTransferFunction::QColorTransferFunction(float a, float b, float
    c, float d, float e, float f, float g, Hints flags)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolortransferfunction.html#QColorTransferFunction

    Parameters
    ----------

    a : float
      Passed on as it is.

    b : float
      Passed on as it is.

    c : float
      Passed on as it is.

    d : float
      Passed on as it is.

    e : float
      Passed on as it is.

    f : float
      Passed on as it is.

    g : float
      Passed on as it is.

    flags : Hints
      Passed on as its number.
    """
    #  QColorTransferFunction::QColorTransferFunction(float a, float b, float
    #      c, float d, float e, float f, float g, Hints flags)
    self._noteCreation(QColorTransferFunction, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN22QColorTransferFunctionC1Efffffff6QFlagsINS_4HintEE',
        a, b, c, d, e, f, g, flags.value,
    ))

  @overload(THIS)
  def __init__(self, other: QColorTransferFunction) -> None:
    """
    Notes what was given, for Qt's
    'QColorTransferFunction::QColorTransferFunction(const
    QColorTransferFunction &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolortransferfunction.html#QColorTransferFunction

    Parameters
    ----------

    other : QColorTransferFunction
      Passed on as a value: Qt reads the C++ QColorTransferFunction, which
      stays Python's own.
    """
    #  QColorTransferFunction::QColorTransferFunction(const
    #      QColorTransferFunction &other)
    self._noteCreation(QColorTransferFunction, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN22QColorTransferFunctionC1ERKS_',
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

  def updateHints(self) -> None:
    """
    Calls Qt's 'void QColorTransferFunction::updateHints() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolortransferfunction.html#updateHints
    """
    #  void QColorTransferFunction::updateHints() const
    self.uglySide.call('ritual_ZNK22QColorTransferFunction11updateHintsEv')
