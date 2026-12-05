"""
QColorTrc binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qcolortrc_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QColorTrc to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QColorTransferFunction, QColorTransferGenericFunction
  from . import QColorTransferTable
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QColorTransferFunction = WAIT['QColorTransferFunction']
  QColorTransferGenericFunction = WAIT['QColorTransferGenericFunction']
  QColorTransferTable = WAIT['QColorTransferTable']


class QColorTrc(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QColorTrc: a plain Python object standing in front of
  one C++ QColorTrc.

  C++ hands a QColorTrc around as a copy, so every C++ QColorTrc behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QColorTrc that has a ritual and that Python can call
  so far, 12 names in all: 'isIdentity', 'isValid', 'apply', 'applyExtended',
  'applyInverse', 'applyInverseExtended', 'table', 'fun', 'hdr', 'type',
  '__eq__', '__ne__'. It can be made from Python, in 5 ways; see '__init__'.
  The data members of Qt's QColorTrc that Python can read are attributes, 4
  in all: 'm_type', 'm_fun', 'm_table', 'm_hdr'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QColorTrc::QColorTrc(QColorTransferFunction &&fun)': takes a type
    Python has no way to hand over yet.
  - Qt's 'QColorTrc::QColorTrc(QColorTransferTable &&table)': takes a type
    Python has no way to hand over yet.
  - Qt's 'QColorTrc::QColorTrc(QColorTransferGenericFunction &&hdr)': takes a
    type Python has no way to hand over yet.
  - Qt's 'QColorTrc::~QColorTrc()': the destructor: Python removes its C++
    QColorTrc by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QColorTrc is created at the first use, not by 'QColorTrc(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QColorTrc back gives a copy the ritual made for
    Python, in a new cute QColorTrc.
  """

  #  The enums Qt writes inside QColorTrc, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class Type(CuteNum, scoped=True):
    """
    The enum 'QColorTrc::Type' of Qt, with the 4 names Qt gives in it. C++
    keeps these names inside the enum, so the class that holds the enum does
    not have them.
    """

    Uninitialized = Kee[int](0)
    ParameterizedFunction = Kee[int](1)
    GenericFunction = Kee[int](2)
    Table = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QColorTrc'

  #  What C++ makes a QColorTrc of, unasked, where a QColorTrc is taken: the
  #  one argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a QColorTrc is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = (
      'QColorTransferFunction', 'QColorTransferTable',
      'QColorTransferGenericFunction',
  )

  #  Qt's '~QColorTrc()'. Naming it makes this a value class: Python owns
  #  every C++ QColorTrc behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QColorTrcD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QColorTrc, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_type = Field()
  m_fun = Field()
  m_table = Field()
  m_hdr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_type.GET
  def _getM_type(self) -> Type:
    """
    Reads Qt's data member 'QColorTrc::Type QColorTrc::m_type'.
    """
    #  reads the data member Type QColorTrc::m_type
    return QColorTrc.Type(self.uglySide.call('ritual_get_9QColorTrc6m_type'))

  @m_fun.GET
  def _getM_fun(self) -> QColorTransferFunction:
    """
    Reads Qt's data member 'QColorTransferFunction QColorTrc::m_fun' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QColorTrc. It keeps this object alive while it is
    held.
    """
    #  reads the data member QColorTransferFunction QColorTrc::m_fun
    address = self.uglySide.call('ritual_get_9QColorTrc5m_fun')
    from . import QColorTransferFunction
    return QColorTransferFunction._cuteInside(address, self)

  @m_table.GET
  def _getM_table(self) -> QColorTransferTable:
    """
    Reads Qt's data member 'QColorTransferTable QColorTrc::m_table' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QColorTrc. It keeps this object alive while it is held.
    """
    #  reads the data member QColorTransferTable QColorTrc::m_table
    address = self.uglySide.call('ritual_get_9QColorTrc7m_table')
    from . import QColorTransferTable
    return QColorTransferTable._cuteInside(address, self)

  @m_hdr.GET
  def _getM_hdr(self) -> QColorTransferGenericFunction:
    """
    Reads Qt's data member 'QColorTransferGenericFunction QColorTrc::m_hdr'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QColorTrc. It keeps this object alive while it is
    held.
    """
    #  reads the data member QColorTransferGenericFunction QColorTrc::m_hdr
    address = self.uglySide.call('ritual_get_9QColorTrc5m_hdr')
    from . import QColorTransferGenericFunction
    return QColorTransferGenericFunction._cuteInside(address, self)

  def isIdentity(self) -> bool:
    """
    Calls Qt's 'bool QColorTrc::isIdentity() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolortrc.html#isIdentity
    """
    #  bool QColorTrc::isIdentity() const
    return self.uglySide.call('ritual_ZNK9QColorTrc10isIdentityEv')

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QColorTrc::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolortrc.html#isValid
    """
    #  bool QColorTrc::isValid() const
    return self.uglySide.call('ritual_ZNK9QColorTrc7isValidEv')

  @overload(float)
  def apply(self, x: float) -> float:
    """
    Calls Qt's 'float QColorTrc::apply(float x) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolortrc.html#apply

    Parameters
    ----------

    x : float
      Passed on as it is.
    """
    #  float QColorTrc::apply(float x) const
    return self.uglySide.call('ritual_ZNK9QColorTrc5applyEf', x)

  @overload(float)
  def applyExtended(self, x: float) -> float:
    """
    Calls Qt's 'float QColorTrc::applyExtended(float x) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolortrc.html#applyExtended

    Parameters
    ----------

    x : float
      Passed on as it is.
    """
    #  float QColorTrc::applyExtended(float x) const
    return self.uglySide.call('ritual_ZNK9QColorTrc13applyExtendedEf', x)

  @overload(float)
  def applyInverse(self, x: float) -> float:
    """
    Calls Qt's 'float QColorTrc::applyInverse(float x) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolortrc.html#applyInverse

    Parameters
    ----------

    x : float
      Passed on as it is.
    """
    #  float QColorTrc::applyInverse(float x) const
    return self.uglySide.call('ritual_ZNK9QColorTrc12applyInverseEf', x)

  @overload(float)
  def applyInverseExtended(self, x: float) -> float:
    """
    Calls Qt's 'float QColorTrc::applyInverseExtended(float x) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolortrc.html#applyInverseExtended

    Parameters
    ----------

    x : float
      Passed on as it is.
    """
    #  float QColorTrc::applyInverseExtended(float x) const
    return self.uglySide.call(
        'ritual_ZNK9QColorTrc20applyInverseExtendedEf', x,
    )

  def table(self) -> QColorTransferTable:
    """
    Calls Qt's 'const QColorTransferTable &QColorTrc::table() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolortrc.html#table

    Returns
    -------

    QColorTransferTable
      A new cute QColorTransferTable around the copy Qt gave back. Python
      owns it.
    """
    #  const QColorTransferTable &QColorTrc::table() const
    address = self.uglySide.call('ritual_ZNK9QColorTrc5tableEv')
    from . import QColorTransferTable
    return QColorTransferTable._cuteOwning(address)

  def fun(self) -> QColorTransferFunction:
    """
    Calls Qt's 'const QColorTransferFunction &QColorTrc::fun() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolortrc.html#fun

    Returns
    -------

    QColorTransferFunction
      A new cute QColorTransferFunction around the copy Qt gave back. Python
      owns it.
    """
    #  const QColorTransferFunction &QColorTrc::fun() const
    address = self.uglySide.call('ritual_ZNK9QColorTrc3funEv')
    from . import QColorTransferFunction
    return QColorTransferFunction._cuteOwning(address)

  def hdr(self) -> QColorTransferGenericFunction:
    """
    Calls Qt's 'const QColorTransferGenericFunction &QColorTrc::hdr() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolortrc.html#hdr

    Returns
    -------

    QColorTransferGenericFunction
      A new cute QColorTransferGenericFunction around the copy Qt gave back.
      Python owns it.
    """
    #  const QColorTransferGenericFunction &QColorTrc::hdr() const
    address = self.uglySide.call('ritual_ZNK9QColorTrc3hdrEv')
    from . import QColorTransferGenericFunction
    return QColorTransferGenericFunction._cuteOwning(address)

  def type(self) -> Type:
    """
    Calls Qt's 'Type QColorTrc::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolortrc.html#type

    Returns
    -------

    Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Type(number)' gives.
    """
    #  Type QColorTrc::type() const
    return QColorTrc.Type(self.uglySide.call('ritual_ZNK9QColorTrc4typeEv'))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_type.SET
  def _setM_type(self, value: Type) -> None:
    """
    Writes Qt's data member 'QColorTrc::Type QColorTrc::m_type'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QColorTrc.Type):
      raise TypeException('m_type', value, QColorTrc.Type)
    #  writes the data member Type QColorTrc::m_type
    self.uglySide.call('ritual_set_9QColorTrc6m_type', value.value)

  @m_fun.SET
  def _setM_fun(self, value: QColorTransferFunction) -> None:
    """
    Writes Qt's data member 'QColorTransferFunction QColorTrc::m_fun'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QColorTransferFunction
    if not isinstance(value, QColorTransferFunction):
      raise TypeException('m_fun', value, QColorTransferFunction)
    #  writes the data member QColorTransferFunction QColorTrc::m_fun
    self.uglySide.call('ritual_set_9QColorTrc5m_fun', self._valueOf(value))

  @m_table.SET
  def _setM_table(self, value: QColorTransferTable) -> None:
    """
    Writes Qt's data member 'QColorTransferTable QColorTrc::m_table'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QColorTransferTable
    if not isinstance(value, QColorTransferTable):
      raise TypeException('m_table', value, QColorTransferTable)
    #  writes the data member QColorTransferTable QColorTrc::m_table
    self.uglySide.call('ritual_set_9QColorTrc7m_table', self._valueOf(value))

  @m_hdr.SET
  def _setM_hdr(self, value: QColorTransferGenericFunction) -> None:
    """
    Writes Qt's data member 'QColorTransferGenericFunction QColorTrc::m_hdr'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QColorTransferGenericFunction
    if not isinstance(value, QColorTransferGenericFunction):
      raise TypeException('m_hdr', value, QColorTransferGenericFunction)
    #  writes the data member QColorTransferGenericFunction QColorTrc::m_hdr
    self.uglySide.call('ritual_set_9QColorTrc5m_hdr', self._valueOf(value))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QColorTrc:
    """
    Gives a new QColorTrc made by Qt's copy constructor: a C++ QColorTrc of
    its own, which Python owns, holding what this one holds.
    """
    return QColorTrc(self)

  def __deepcopy__(self, memo: dict) -> QColorTrc:
    """As '__copy__': C++ copies a QColorTrc whole."""
    return QColorTrc(self)

  @overload(THIS)
  def __eq__(self, rhs: QColorTrc) -> bool:
    """
    Calls Qt's 'bool operator==(const QColorTrc &lhs, const QColorTrc &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolortrc.html#operator==

    Parameters
    ----------

    rhs : QColorTrc
      Passed on as a value: Qt reads the C++ QColorTrc, which stays Python's
      own.
    """
    #  bool operator==(const QColorTrc &lhs, const QColorTrc &rhs)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZeqRK9QColorTrcS1_',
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
  def __ne__(self, rhs: QColorTrc) -> bool:
    """
    Calls Qt's 'bool operator!=(const QColorTrc &lhs, const QColorTrc &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolortrc.html#operator!=

    Parameters
    ----------

    rhs : QColorTrc
      Passed on as a value: Qt reads the C++ QColorTrc, which stays Python's
      own.
    """
    #  bool operator!=(const QColorTrc &lhs, const QColorTrc &rhs)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZneRK9QColorTrcS1_',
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
    Notes what was given, for Qt's 'QColorTrc::QColorTrc()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcolortrc.html#QColorTrc
    """
    #  QColorTrc::QColorTrc()
    self._noteCreation(QColorTrc, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN9QColorTrcC1Ev',
    ))

  @overload(QColorTransferFunction)
  def __init__(self, fun: QColorTransferFunction) -> None:
    """
    Notes what was given, for Qt's 'QColorTrc::QColorTrc(const
    QColorTransferFunction &fun)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcolortrc.html#QColorTrc

    Parameters
    ----------

    fun : QColorTransferFunction
      Passed on as a value: Qt reads the C++ QColorTransferFunction, which
      stays Python's own.
    """
    #  QColorTrc::QColorTrc(const QColorTransferFunction &fun)
    self._noteCreation(QColorTrc, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN9QColorTrcC1ERK22QColorTransferFunction',
        self._valueOf(fun),
    ))

  @overload(QColorTransferTable)
  def __init__(self, table: QColorTransferTable) -> None:
    """
    Notes what was given, for Qt's 'QColorTrc::QColorTrc(const
    QColorTransferTable &table)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcolortrc.html#QColorTrc

    Parameters
    ----------

    table : QColorTransferTable
      Passed on as a value: Qt reads the C++ QColorTransferTable, which stays
      Python's own.
    """
    #  QColorTrc::QColorTrc(const QColorTransferTable &table)
    self._noteCreation(QColorTrc, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN9QColorTrcC1ERK19QColorTransferTable',
        self._valueOf(table),
    ))

  @overload(QColorTransferGenericFunction)
  def __init__(self, hdr: QColorTransferGenericFunction) -> None:
    """
    Notes what was given, for Qt's 'QColorTrc::QColorTrc(const
    QColorTransferGenericFunction &hdr)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcolortrc.html#QColorTrc

    Parameters
    ----------

    hdr : QColorTransferGenericFunction
      Passed on as a value: Qt reads the C++ QColorTransferGenericFunction,
      which stays Python's own.
    """
    #  QColorTrc::QColorTrc(const QColorTransferGenericFunction &hdr)
    self._noteCreation(QColorTrc, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN9QColorTrcC1ERK29QColorTransferGenericFunction',
        self._valueOf(hdr),
    ))

  @overload(THIS)
  def __init__(self, other: QColorTrc) -> None:
    """
    Notes what was given, for Qt's 'QColorTrc::QColorTrc(const QColorTrc
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcolortrc.html#QColorTrc

    Parameters
    ----------

    other : QColorTrc
      Passed on as a value: Qt reads the C++ QColorTrc, which stays Python's
      own.
    """
    #  QColorTrc::QColorTrc(const QColorTrc &other)
    self._noteCreation(QColorTrc, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN9QColorTrcC1ERKS_', self._valueOf(other),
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
