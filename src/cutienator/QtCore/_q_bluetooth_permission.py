"""
QBluetoothPermission binding of the Qt C++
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

from ..cute import CuteMixin, CuteFlags, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QBluetoothPermission(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QBluetoothPermission: a plain Python object standing
  in front of one C++ QBluetoothPermission.

  C++ hands a QBluetoothPermission around as a copy, so every C++
  QBluetoothPermission behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QBluetoothPermission that has a ritual and that
  Python can call so far, 3 names in all: 'setCommunicationModes',
  'communicationModes', 'swap'. It can be made from Python, in 2 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QBluetoothPermission::QBluetoothPermission(QBluetoothPermission
    &&other)': takes a type Python has no way to hand over yet.
  - Qt's 'QBluetoothPermission::~QBluetoothPermission()': the destructor:
    Python removes its C++ QBluetoothPermission by it, and has no other use
    for it.
  - Qt's 'QBluetoothPermission &QBluetoothPermission::operator=(const
    QBluetoothPermission &other)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QBluetoothPermission
    &QBluetoothPermission::operator=(QBluetoothPermission &&other)':
    assignment: Python binds a name and has no operator for it.

  What has no ritual
  ------------------

  3 of the 12 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QBluetoothPermission is created at the first use, not by
    'QBluetoothPermission(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QBluetoothPermission back gives a copy the ritual
    made for Python, in a new cute QBluetoothPermission.
  """

  #  The enums Qt writes inside QBluetoothPermission, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class CommunicationMode(CuteFlags, number='unsigned char'):
    """
    The flags enum 'QBluetoothPermission::CommunicationMode' of Qt, with the
    3 names Qt gives in it. Qt names the type of its combinations
    'QBluetoothPermission::CommunicationModes'.
    """

    Access = 0x1
    Advertise = 0x2
    Default = 0x3

  CommunicationModes = CommunicationMode

  #  The classes Qt writes inside QBluetoothPermission, each a class in here
  #  as in C++.

  class ShortData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QBluetoothPermission::ShortData: a plain Python
    object standing in front of one C++ QBluetoothPermission::ShortData.

    C++ hands a QBluetoothPermission::ShortData around as a copy, so every
    C++ QBluetoothPermission::ShortData behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QBluetoothPermission::ShortData yet. It can be made
    from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QBluetoothPermission::ShortData::~ShortData()': the destructor:
      Python removes its C++ QBluetoothPermission::ShortData by it, and has
      no other use for it.
    - Qt's 'reads the data member CommunicationMode
      QBluetoothPermission::ShortData::mode': gives the enum
      'QBluetoothPermission::CommunicationMode', whose class cannot be named
      here.

    What to expect
    --------------

    - The C++ QBluetoothPermission::ShortData is created at the first use,
      not by 'QBluetoothPermission::ShortData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QBluetoothPermission::ShortData back gives a copy
      the ritual made for Python, in a new cute
      QBluetoothPermission::ShortData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QBluetoothPermission::ShortData'

    #  Qt's '~QBluetoothPermission::ShortData()'. Naming it makes this a
    #  value class: Python owns every C++ QBluetoothPermission::ShortData
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN20QBluetoothPermission9ShortDataD1Ev'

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
      Gives a new QBluetoothPermission::ShortData made by Qt's copy
      constructor: a C++ QBluetoothPermission::ShortData of its own, which
      Python owns, holding what this one holds.
      """
      return QBluetoothPermission.ShortData(self)

    def __deepcopy__(self, memo: dict) -> ShortData:
      """As '__copy__': C++ copies a QBluetoothPermission::ShortData whole."""
      return QBluetoothPermission.ShortData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QBluetoothPermission::ShortData::ShortData()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qbluetoothpermission-shortdata.html#ShortData
      """
      #  QBluetoothPermission::ShortData::ShortData()
      self._noteCreation(
          QBluetoothPermission.ShortData, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN20QBluetoothPermission9ShortDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QBluetoothPermission.ShortData) -> None:
      """
      Notes what was given, for Qt's
      'QBluetoothPermission::ShortData::ShortData(const
      QBluetoothPermission::ShortData &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qbluetoothpermission-shortdata.html#ShortData

      Parameters
      ----------

      other : QBluetoothPermission.ShortData
        Passed on as a value: Qt reads the C++
        QBluetoothPermission::ShortData, which stays Python's own.
      """
      #  QBluetoothPermission::ShortData::ShortData(const
      #      QBluetoothPermission::ShortData &other)
      self._noteCreation(
          QBluetoothPermission.ShortData, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN20QBluetoothPermission9ShortDataC1ERKS0_',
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
    The cute side of Qt's QBluetoothPermission::U: a plain Python object
    standing in front of one C++ QBluetoothPermission::U.

    C++ hands a QBluetoothPermission::U around as a copy, so every C++
    QBluetoothPermission::U behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QBluetoothPermission::U yet. It can be made from
    Python, in 3 ways; see '__init__'. The data members of Qt's
    QBluetoothPermission::U that Python can read are attributes, 1 in all:
    'd'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QBluetoothPermission::U::U(ShortData _data)': names
      'QBluetoothPermission::ShortData', which stands beside this class
      inside 'QBluetoothPermission' and cannot be named from here.
    - Qt's 'QBluetoothPermission::U::~U()': the destructor: Python removes
      its C++ QBluetoothPermission::U by it, and has no other use for it.
    - Qt's 'reads the data member ShortData QBluetoothPermission::U::data':
      names 'QBluetoothPermission::ShortData', which stands beside this class
      inside 'QBluetoothPermission' and cannot be named from here.
    - Qt's 'writes the data member QBluetoothPermissionPrivate *
      QBluetoothPermission::U::d': a data member of a type Python has no way
      to hand over yet.

    What to expect
    --------------

    - The C++ QBluetoothPermission::U is created at the first use, not by
      'QBluetoothPermission::U(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QBluetoothPermission::U back gives a copy the
      ritual made for Python, in a new cute QBluetoothPermission::U.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QBluetoothPermission::U'

    #  Qt's '~QBluetoothPermission::U()'. Naming it makes this a value class:
    #  Python owns every C++ QBluetoothPermission::U behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN20QBluetoothPermission1UD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QBluetoothPermission::U, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    d = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @d.GET
    def _getD(self) -> Optional[int]:
      """
      Reads Qt's data member 'QBluetoothPermissionPrivate *
      QBluetoothPermission::U::d'.
      """
      #  reads the data member QBluetoothPermissionPrivate *
      #      QBluetoothPermission::U::d
      return self.uglySide.call('ritual_get_20QBluetoothPermission1U1d')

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
      Gives a new QBluetoothPermission::U made by Qt's copy constructor: a
      C++ QBluetoothPermission::U of its own, which Python owns, holding what
      this one holds.
      """
      return QBluetoothPermission.U(self)

    def __deepcopy__(self, memo: dict) -> U:
      """As '__copy__': C++ copies a QBluetoothPermission::U whole."""
      return QBluetoothPermission.U(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QBluetoothPermission::U::U()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qbluetoothpermission-u.html#U
      """
      #  QBluetoothPermission::U::U()
      self._noteCreation(QBluetoothPermission.U, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN20QBluetoothPermission1UC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QBluetoothPermission.U) -> None:
      """
      Notes what was given, for Qt's 'QBluetoothPermission::U::U(const
      QBluetoothPermission::U &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qbluetoothpermission-u.html#U

      Parameters
      ----------

      other : QBluetoothPermission.U
        Passed on as a value: Qt reads the C++ QBluetoothPermission::U, which
        stays Python's own.
      """
      #  QBluetoothPermission::U::U(const QBluetoothPermission::U &other)
      self._noteCreation(QBluetoothPermission.U, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN20QBluetoothPermission1UC1ERKS0_',
          self._valueOf(other),
      ))

    @overload(int)
    @overload(NoneType)
    def __init__(self, _d: Optional[int]) -> None:
      """
      Notes what was given, for Qt's
      'QBluetoothPermission::U::U(QBluetoothPermissionPrivate *_d)', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qbluetoothpermission-u.html#U

      Parameters
      ----------

      _d : Optional[int]
        The address of a 'QBluetoothPermissionPrivate', which no cute class
        stands for, as a number: an int, passed on as it is. None is passed
        on as no address.
      """
      #  QBluetoothPermission::U::U(QBluetoothPermissionPrivate *_d)
      self._noteCreation(QBluetoothPermission.U, lambda: Rituals.callFrom(
          'QtCore',
          'ritual_ZN20QBluetoothPermission1UC1EP27QBluetoothPermissionPriva'
          'te',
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
  __qt_class__ = 'QBluetoothPermission'

  #  Qt's '~QBluetoothPermission()'. Naming it makes this a value class:
  #  Python owns every C++ QBluetoothPermission behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QBluetoothPermissionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def communicationModes(self) -> CommunicationModes:
    """
    Calls Qt's 'CommunicationModes QBluetoothPermission::communicationModes()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbluetoothpermission.html#communicationModes

    Returns
    -------

    CommunicationModes
      The value standing for the combination Qt gave back.
    """
    #  CommunicationModes QBluetoothPermission::communicationModes() const
    return QBluetoothPermission.CommunicationModes(self.uglySide.call(
        'ritual_ZNK20QBluetoothPermission18communicationModesEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(CommunicationModes)
  def setCommunicationModes(self, modes: CommunicationModes) -> None:
    """
    Calls Qt's 'void
    QBluetoothPermission::setCommunicationModes(CommunicationModes modes)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbluetoothpermission.html#setCommunicationModes

    Parameters
    ----------

    modes : CommunicationModes
      Passed on as its number.
    """
    #  void QBluetoothPermission::setCommunicationModes(CommunicationModes
    #      modes)
    self.uglySide.call(
        'ritual_ZN20QBluetoothPermission21setCommunicationModesE6QFlagsINS_'
        '17CommunicationModeEE',
        modes.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QBluetoothPermission:
    """
    Gives a new QBluetoothPermission made by Qt's copy constructor: a C++
    QBluetoothPermission of its own, which Python owns, holding what this one
    holds.
    """
    return QBluetoothPermission(self)

  def __deepcopy__(self, memo: dict) -> QBluetoothPermission:
    """As '__copy__': C++ copies a QBluetoothPermission whole."""
    return QBluetoothPermission(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QBluetoothPermission::QBluetoothPermission()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qbluetoothpermission.html#QBluetoothPermission
    """
    #  QBluetoothPermission::QBluetoothPermission()
    self._noteCreation(QBluetoothPermission, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN20QBluetoothPermissionC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QBluetoothPermission) -> None:
    """
    Notes what was given, for Qt's
    'QBluetoothPermission::QBluetoothPermission(const QBluetoothPermission
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qbluetoothpermission.html#QBluetoothPermission

    Parameters
    ----------

    other : QBluetoothPermission
      Passed on as a value: Qt reads the C++ QBluetoothPermission, which
      stays Python's own.
    """
    #  QBluetoothPermission::QBluetoothPermission(const QBluetoothPermission
    #      &other)
    self._noteCreation(QBluetoothPermission, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN20QBluetoothPermissionC1ERKS_',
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
  def swap(self, other: QBluetoothPermission) -> None:
    """
    Calls Qt's 'void QBluetoothPermission::swap(QBluetoothPermission
    &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qbluetoothpermission.html#swap

    Parameters
    ----------

    other : QBluetoothPermission
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QBluetoothPermission::swap(QBluetoothPermission &other)
    self.uglySide.call(
        'ritual_ZN20QBluetoothPermission4swapERS_', self._addressOf(other),
    )
