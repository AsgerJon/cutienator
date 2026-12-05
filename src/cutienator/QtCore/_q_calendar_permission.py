"""
QCalendarPermission binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qpermissions.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCalendarPermission(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCalendarPermission: a plain Python object standing
  in front of one C++ QCalendarPermission.

  C++ hands a QCalendarPermission around as a copy, so every C++
  QCalendarPermission behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QCalendarPermission that has a ritual and that
  Python can call so far, 3 names in all: 'setAccessMode', 'accessMode',
  'swap'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCalendarPermission::QCalendarPermission(QCalendarPermission
    &&other)': takes a type Python has no way to hand over yet.
  - Qt's 'QCalendarPermission::~QCalendarPermission()': the destructor:
    Python removes its C++ QCalendarPermission by it, and has no other use
    for it.
  - Qt's 'QCalendarPermission &QCalendarPermission::operator=(const
    QCalendarPermission &other)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QCalendarPermission
    &QCalendarPermission::operator=(QCalendarPermission &&other)':
    assignment: Python binds a name and has no operator for it.

  What has no ritual
  ------------------

  3 of the 12 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QCalendarPermission is created at the first use, not by
    'QCalendarPermission(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCalendarPermission back gives a copy the ritual made
    for Python, in a new cute QCalendarPermission.
  """

  #  The enums Qt writes inside QCalendarPermission, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class AccessMode(CuteNum):
    """
    The enum 'QCalendarPermission::AccessMode' of Qt, with the 3 names Qt
    gives in it.
    """

    ReadOnly = Kee[int](0)
    ReadWrite = Kee[int](1)
    WriteOnly = Kee[int](2)

  #  The classes Qt writes inside QCalendarPermission, each a class in here
  #  as in C++.

  class ShortData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QCalendarPermission::ShortData: a plain Python
    object standing in front of one C++ QCalendarPermission::ShortData.

    C++ hands a QCalendarPermission::ShortData around as a copy, so every C++
    QCalendarPermission::ShortData behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QCalendarPermission::ShortData yet. It can be made
    from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QCalendarPermission::ShortData::~ShortData()': the destructor:
      Python removes its C++ QCalendarPermission::ShortData by it, and has no
      other use for it.
    - Qt's 'reads the data member AccessMode
      QCalendarPermission::ShortData::mode': gives the enum
      'QCalendarPermission::AccessMode', whose class cannot be named here.

    What to expect
    --------------

    - The C++ QCalendarPermission::ShortData is created at the first use, not
      by 'QCalendarPermission::ShortData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QCalendarPermission::ShortData back gives a copy
      the ritual made for Python, in a new cute
      QCalendarPermission::ShortData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QCalendarPermission::ShortData'

    #  Qt's '~QCalendarPermission::ShortData()'. Naming it makes this a value
    #  class: Python owns every C++ QCalendarPermission::ShortData behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN19QCalendarPermission9ShortDataD1Ev'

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

    def __copy__(self) -> ShortData:
      """
      Gives a new QCalendarPermission::ShortData made by Qt's copy
      constructor: a C++ QCalendarPermission::ShortData of its own, which
      Python owns, holding what this one holds.
      """
      return QCalendarPermission.ShortData(self)

    def __deepcopy__(self, memo: dict) -> ShortData:
      """As '__copy__': C++ copies a QCalendarPermission::ShortData whole."""
      return QCalendarPermission.ShortData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QCalendarPermission::ShortData::ShortData()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcalendarpermission-shortdata.html#ShortData
      """
      #  QCalendarPermission::ShortData::ShortData()
      self._noteCreation(
          QCalendarPermission.ShortData, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN19QCalendarPermission9ShortDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QCalendarPermission.ShortData) -> None:
      """
      Notes what was given, for Qt's
      'QCalendarPermission::ShortData::ShortData(const
      QCalendarPermission::ShortData &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcalendarpermission-shortdata.html#ShortData

      Parameters
      ----------

      other : QCalendarPermission.ShortData
        Passed on as a value: Qt reads the C++
        QCalendarPermission::ShortData, which stays Python's own.
      """
      #  QCalendarPermission::ShortData::ShortData(const
      #      QCalendarPermission::ShortData &other)
      self._noteCreation(
          QCalendarPermission.ShortData, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN19QCalendarPermission9ShortDataC1ERKS0_',
              self._valueOf(other),
          ))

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

  class U(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QCalendarPermission::U: a plain Python object
    standing in front of one C++ QCalendarPermission::U.

    C++ hands a QCalendarPermission::U around as a copy, so every C++
    QCalendarPermission::U behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QCalendarPermission::U yet. It can be made from
    Python, in 3 ways; see '__init__'. The data members of Qt's
    QCalendarPermission::U that Python can read are attributes, 1 in all:
    'd'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QCalendarPermission::U::U(ShortData _data)': names
      'QCalendarPermission::ShortData', which stands beside this class inside
      'QCalendarPermission' and cannot be named from here.
    - Qt's 'QCalendarPermission::U::~U()': the destructor: Python removes its
      C++ QCalendarPermission::U by it, and has no other use for it.
    - Qt's 'reads the data member ShortData QCalendarPermission::U::data':
      names 'QCalendarPermission::ShortData', which stands beside this class
      inside 'QCalendarPermission' and cannot be named from here.
    - Qt's 'writes the data member QCalendarPermissionPrivate *
      QCalendarPermission::U::d': a data member of a type Python has no way
      to hand over yet.

    What to expect
    --------------

    - The C++ QCalendarPermission::U is created at the first use, not by
      'QCalendarPermission::U(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QCalendarPermission::U back gives a copy the ritual
      made for Python, in a new cute QCalendarPermission::U.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QCalendarPermission::U'

    #  Qt's '~QCalendarPermission::U()'. Naming it makes this a value class:
    #  Python owns every C++ QCalendarPermission::U behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN19QCalendarPermission1UD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QCalendarPermission::U, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    d = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @d.GET
    def _getD(self) -> Optional[int]:
      """
      Reads Qt's data member 'QCalendarPermissionPrivate *
      QCalendarPermission::U::d'.
      """
      #  reads the data member QCalendarPermissionPrivate *
      #      QCalendarPermission::U::d
      return self.uglySide.call('ritual_get_19QCalendarPermission1U1d')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> U:
      """
      Gives a new QCalendarPermission::U made by Qt's copy constructor: a C++
      QCalendarPermission::U of its own, which Python owns, holding what this
      one holds.
      """
      return QCalendarPermission.U(self)

    def __deepcopy__(self, memo: dict) -> U:
      """As '__copy__': C++ copies a QCalendarPermission::U whole."""
      return QCalendarPermission.U(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QCalendarPermission::U::U()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qcalendarpermission-u.html#U
      """
      #  QCalendarPermission::U::U()
      self._noteCreation(QCalendarPermission.U, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN19QCalendarPermission1UC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QCalendarPermission.U) -> None:
      """
      Notes what was given, for Qt's 'QCalendarPermission::U::U(const
      QCalendarPermission::U &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qcalendarpermission-u.html#U

      Parameters
      ----------

      other : QCalendarPermission.U
        Passed on as a value: Qt reads the C++ QCalendarPermission::U, which
        stays Python's own.
      """
      #  QCalendarPermission::U::U(const QCalendarPermission::U &other)
      self._noteCreation(QCalendarPermission.U, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN19QCalendarPermission1UC1ERKS0_',
          self._valueOf(other),
      ))

    @overload(int)
    @overload(NoneType)
    def __init__(self, _d: Optional[int]) -> None:
      """
      Notes what was given, for Qt's
      'QCalendarPermission::U::U(QCalendarPermissionPrivate *_d)', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qcalendarpermission-u.html#U

      Parameters
      ----------

      _d : Optional[int]
        The address of a 'QCalendarPermissionPrivate', which no cute class
        stands for, as a number: an int, passed on as it is. None is passed
        on as no address.
      """
      #  QCalendarPermission::U::U(QCalendarPermissionPrivate *_d)
      self._noteCreation(QCalendarPermission.U, lambda: Rituals.callFrom(
          'QtCore',
          'ritual_ZN19QCalendarPermission1UC1EP26QCalendarPermissionPrivate',
          _d,
      ))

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCalendarPermission'

  #  Qt's '~QCalendarPermission()'. Naming it makes this a value class:
  #  Python owns every C++ QCalendarPermission behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QCalendarPermissionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def accessMode(self) -> AccessMode:
    """
    Calls Qt's 'AccessMode QCalendarPermission::accessMode() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcalendarpermission.html#accessMode

    Returns
    -------

    AccessMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'AccessMode(number)'
      gives.
    """
    #  AccessMode QCalendarPermission::accessMode() const
    return QCalendarPermission.AccessMode(self.uglySide.call(
        'ritual_ZNK19QCalendarPermission10accessModeEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(AccessMode)
  def setAccessMode(self, mode: AccessMode) -> None:
    """
    Calls Qt's 'void QCalendarPermission::setAccessMode(AccessMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcalendarpermission.html#setAccessMode

    Parameters
    ----------

    mode : AccessMode
      Passed on as its number.
    """
    #  void QCalendarPermission::setAccessMode(AccessMode mode)
    self.uglySide.call(
        'ritual_ZN19QCalendarPermission13setAccessModeENS_10AccessModeE',
        mode.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCalendarPermission:
    """
    Gives a new QCalendarPermission made by Qt's copy constructor: a C++
    QCalendarPermission of its own, which Python owns, holding what this one
    holds.
    """
    return QCalendarPermission(self)

  def __deepcopy__(self, memo: dict) -> QCalendarPermission:
    """As '__copy__': C++ copies a QCalendarPermission whole."""
    return QCalendarPermission(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QCalendarPermission::QCalendarPermission()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcalendarpermission.html#QCalendarPermission
    """
    #  QCalendarPermission::QCalendarPermission()
    self._noteCreation(QCalendarPermission, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN19QCalendarPermissionC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QCalendarPermission) -> None:
    """
    Notes what was given, for Qt's
    'QCalendarPermission::QCalendarPermission(const QCalendarPermission
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcalendarpermission.html#QCalendarPermission

    Parameters
    ----------

    other : QCalendarPermission
      Passed on as a value: Qt reads the C++ QCalendarPermission, which stays
      Python's own.
    """
    #  QCalendarPermission::QCalendarPermission(const QCalendarPermission
    #      &other)
    self._noteCreation(QCalendarPermission, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN19QCalendarPermissionC1ERKS_',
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

  @overload(THIS)
  def swap(self, other: QCalendarPermission) -> None:
    """
    Calls Qt's 'void QCalendarPermission::swap(QCalendarPermission &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qcalendarpermission.html#swap

    Parameters
    ----------

    other : QCalendarPermission
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QCalendarPermission::swap(QCalendarPermission &other)
    self.uglySide.call(
        'ritual_ZN19QCalendarPermission4swapERS_', self._addressOf(other),
    )
