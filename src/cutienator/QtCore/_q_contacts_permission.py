"""
QContactsPermission binding of the Qt C++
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


class QContactsPermission(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QContactsPermission: a plain Python object standing
  in front of one C++ QContactsPermission.

  C++ hands a QContactsPermission around as a copy, so every C++
  QContactsPermission behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QContactsPermission that has a ritual and that
  Python can call so far, 3 names in all: 'setAccessMode', 'accessMode',
  'swap'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QContactsPermission::QContactsPermission(QContactsPermission
    &&other)': takes a type Python has no way to hand over yet.
  - Qt's 'QContactsPermission::~QContactsPermission()': the destructor:
    Python removes its C++ QContactsPermission by it, and has no other use
    for it.
  - Qt's 'QContactsPermission &QContactsPermission::operator=(const
    QContactsPermission &other)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QContactsPermission
    &QContactsPermission::operator=(QContactsPermission &&other)':
    assignment: Python binds a name and has no operator for it.

  What has no ritual
  ------------------

  3 of the 12 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QContactsPermission is created at the first use, not by
    'QContactsPermission(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QContactsPermission back gives a copy the ritual made
    for Python, in a new cute QContactsPermission.
  """

  #  The enums Qt writes inside QContactsPermission, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class AccessMode(CuteNum):
    """
    The enum 'QContactsPermission::AccessMode' of Qt, with the 2 names Qt
    gives in it.
    """

    ReadOnly = Kee[int](0)
    ReadWrite = Kee[int](1)

  #  The classes Qt writes inside QContactsPermission, each a class in here
  #  as in C++.

  class ShortData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QContactsPermission::ShortData: a plain Python
    object standing in front of one C++ QContactsPermission::ShortData.

    C++ hands a QContactsPermission::ShortData around as a copy, so every C++
    QContactsPermission::ShortData behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QContactsPermission::ShortData yet. It can be made
    from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QContactsPermission::ShortData::~ShortData()': the destructor:
      Python removes its C++ QContactsPermission::ShortData by it, and has no
      other use for it.
    - Qt's 'reads the data member AccessMode
      QContactsPermission::ShortData::mode': gives the enum
      'QContactsPermission::AccessMode', whose class cannot be named here.

    What to expect
    --------------

    - The C++ QContactsPermission::ShortData is created at the first use, not
      by 'QContactsPermission::ShortData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QContactsPermission::ShortData back gives a copy
      the ritual made for Python, in a new cute
      QContactsPermission::ShortData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QContactsPermission::ShortData'

    #  Qt's '~QContactsPermission::ShortData()'. Naming it makes this a value
    #  class: Python owns every C++ QContactsPermission::ShortData behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN19QContactsPermission9ShortDataD1Ev'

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
      Gives a new QContactsPermission::ShortData made by Qt's copy
      constructor: a C++ QContactsPermission::ShortData of its own, which
      Python owns, holding what this one holds.
      """
      return QContactsPermission.ShortData(self)

    def __deepcopy__(self, memo: dict) -> ShortData:
      """As '__copy__': C++ copies a QContactsPermission::ShortData whole."""
      return QContactsPermission.ShortData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QContactsPermission::ShortData::ShortData()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcontactspermission-shortdata.html#ShortData
      """
      #  QContactsPermission::ShortData::ShortData()
      self._noteCreation(
          QContactsPermission.ShortData, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN19QContactsPermission9ShortDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QContactsPermission.ShortData) -> None:
      """
      Notes what was given, for Qt's
      'QContactsPermission::ShortData::ShortData(const
      QContactsPermission::ShortData &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcontactspermission-shortdata.html#ShortData

      Parameters
      ----------

      other : QContactsPermission.ShortData
        Passed on as a value: Qt reads the C++
        QContactsPermission::ShortData, which stays Python's own.
      """
      #  QContactsPermission::ShortData::ShortData(const
      #      QContactsPermission::ShortData &other)
      self._noteCreation(
          QContactsPermission.ShortData, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN19QContactsPermission9ShortDataC1ERKS0_',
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
    The cute side of Qt's QContactsPermission::U: a plain Python object
    standing in front of one C++ QContactsPermission::U.

    C++ hands a QContactsPermission::U around as a copy, so every C++
    QContactsPermission::U behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QContactsPermission::U yet. It can be made from
    Python, in 3 ways; see '__init__'. The data members of Qt's
    QContactsPermission::U that Python can read are attributes, 1 in all:
    'd'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QContactsPermission::U::U(ShortData _data)': names
      'QContactsPermission::ShortData', which stands beside this class inside
      'QContactsPermission' and cannot be named from here.
    - Qt's 'QContactsPermission::U::~U()': the destructor: Python removes its
      C++ QContactsPermission::U by it, and has no other use for it.
    - Qt's 'reads the data member ShortData QContactsPermission::U::data':
      names 'QContactsPermission::ShortData', which stands beside this class
      inside 'QContactsPermission' and cannot be named from here.
    - Qt's 'writes the data member QContactsPermissionPrivate *
      QContactsPermission::U::d': a data member of a type Python has no way
      to hand over yet.

    What to expect
    --------------

    - The C++ QContactsPermission::U is created at the first use, not by
      'QContactsPermission::U(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QContactsPermission::U back gives a copy the ritual
      made for Python, in a new cute QContactsPermission::U.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QContactsPermission::U'

    #  Qt's '~QContactsPermission::U()'. Naming it makes this a value class:
    #  Python owns every C++ QContactsPermission::U behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN19QContactsPermission1UD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QContactsPermission::U, each read and written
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
      Reads Qt's data member 'QContactsPermissionPrivate *
      QContactsPermission::U::d'.
      """
      #  reads the data member QContactsPermissionPrivate *
      #      QContactsPermission::U::d
      return self.uglySide.call('ritual_get_19QContactsPermission1U1d')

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
      Gives a new QContactsPermission::U made by Qt's copy constructor: a C++
      QContactsPermission::U of its own, which Python owns, holding what this
      one holds.
      """
      return QContactsPermission.U(self)

    def __deepcopy__(self, memo: dict) -> U:
      """As '__copy__': C++ copies a QContactsPermission::U whole."""
      return QContactsPermission.U(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QContactsPermission::U::U()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qcontactspermission-u.html#U
      """
      #  QContactsPermission::U::U()
      self._noteCreation(QContactsPermission.U, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN19QContactsPermission1UC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QContactsPermission.U) -> None:
      """
      Notes what was given, for Qt's 'QContactsPermission::U::U(const
      QContactsPermission::U &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qcontactspermission-u.html#U

      Parameters
      ----------

      other : QContactsPermission.U
        Passed on as a value: Qt reads the C++ QContactsPermission::U, which
        stays Python's own.
      """
      #  QContactsPermission::U::U(const QContactsPermission::U &other)
      self._noteCreation(QContactsPermission.U, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN19QContactsPermission1UC1ERKS0_',
          self._valueOf(other),
      ))

    @overload(int)
    @overload(NoneType)
    def __init__(self, _d: Optional[int]) -> None:
      """
      Notes what was given, for Qt's
      'QContactsPermission::U::U(QContactsPermissionPrivate *_d)', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qcontactspermission-u.html#U

      Parameters
      ----------

      _d : Optional[int]
        The address of a 'QContactsPermissionPrivate', which no cute class
        stands for, as a number: an int, passed on as it is. None is passed
        on as no address.
      """
      #  QContactsPermission::U::U(QContactsPermissionPrivate *_d)
      self._noteCreation(QContactsPermission.U, lambda: Rituals.callFrom(
          'QtCore',
          'ritual_ZN19QContactsPermission1UC1EP26QContactsPermissionPrivate',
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
  __qt_class__ = 'QContactsPermission'

  #  Qt's '~QContactsPermission()'. Naming it makes this a value class:
  #  Python owns every C++ QContactsPermission behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QContactsPermissionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def accessMode(self) -> AccessMode:
    """
    Calls Qt's 'AccessMode QContactsPermission::accessMode() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcontactspermission.html#accessMode

    Returns
    -------

    AccessMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'AccessMode(number)'
      gives.
    """
    #  AccessMode QContactsPermission::accessMode() const
    return QContactsPermission.AccessMode(self.uglySide.call(
        'ritual_ZNK19QContactsPermission10accessModeEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(AccessMode)
  def setAccessMode(self, mode: AccessMode) -> None:
    """
    Calls Qt's 'void QContactsPermission::setAccessMode(AccessMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcontactspermission.html#setAccessMode

    Parameters
    ----------

    mode : AccessMode
      Passed on as its number.
    """
    #  void QContactsPermission::setAccessMode(AccessMode mode)
    self.uglySide.call(
        'ritual_ZN19QContactsPermission13setAccessModeENS_10AccessModeE',
        mode.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QContactsPermission:
    """
    Gives a new QContactsPermission made by Qt's copy constructor: a C++
    QContactsPermission of its own, which Python owns, holding what this one
    holds.
    """
    return QContactsPermission(self)

  def __deepcopy__(self, memo: dict) -> QContactsPermission:
    """As '__copy__': C++ copies a QContactsPermission whole."""
    return QContactsPermission(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QContactsPermission::QContactsPermission()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcontactspermission.html#QContactsPermission
    """
    #  QContactsPermission::QContactsPermission()
    self._noteCreation(QContactsPermission, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN19QContactsPermissionC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QContactsPermission) -> None:
    """
    Notes what was given, for Qt's
    'QContactsPermission::QContactsPermission(const QContactsPermission
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcontactspermission.html#QContactsPermission

    Parameters
    ----------

    other : QContactsPermission
      Passed on as a value: Qt reads the C++ QContactsPermission, which stays
      Python's own.
    """
    #  QContactsPermission::QContactsPermission(const QContactsPermission
    #      &other)
    self._noteCreation(QContactsPermission, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN19QContactsPermissionC1ERKS_',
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
  def swap(self, other: QContactsPermission) -> None:
    """
    Calls Qt's 'void QContactsPermission::swap(QContactsPermission &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qcontactspermission.html#swap

    Parameters
    ----------

    other : QContactsPermission
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QContactsPermission::swap(QContactsPermission &other)
    self.uglySide.call(
        'ritual_ZN19QContactsPermission4swapERS_', self._addressOf(other),
    )
