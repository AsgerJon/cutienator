"""
QMicrophonePermission binding of the Qt C++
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

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QMicrophonePermission(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QMicrophonePermission: a plain Python object standing
  in front of one C++ QMicrophonePermission.

  C++ hands a QMicrophonePermission around as a copy, so every C++
  QMicrophonePermission behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QMicrophonePermission that has a ritual and that
  Python can call so far, 1 name in all: 'swap'. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMicrophonePermission::QMicrophonePermission(QMicrophonePermission
    &&other)': takes a type Python has no way to hand over yet.
  - Qt's 'QMicrophonePermission::~QMicrophonePermission()': the destructor:
    Python removes its C++ QMicrophonePermission by it, and has no other use
    for it.
  - Qt's 'QMicrophonePermission &QMicrophonePermission::operator=(const
    QMicrophonePermission &other)': assignment: Python binds a name and has
    no operator for it.
  - Qt's 'QMicrophonePermission
    &QMicrophonePermission::operator=(QMicrophonePermission &&other)':
    assignment: Python binds a name and has no operator for it.

  What to expect
  --------------

  - The C++ QMicrophonePermission is created at the first use, not by
    'QMicrophonePermission(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMicrophonePermission back gives a copy the ritual
    made for Python, in a new cute QMicrophonePermission.
  """

  #  The classes Qt writes inside QMicrophonePermission, each a class in here
  #  as in C++.

  class ShortData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QMicrophonePermission::ShortData: a plain Python
    object standing in front of one C++ QMicrophonePermission::ShortData.

    C++ hands a QMicrophonePermission::ShortData around as a copy, so every
    C++ QMicrophonePermission::ShortData behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QMicrophonePermission::ShortData yet. It can be made
    from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QMicrophonePermission::ShortData::~ShortData()': the destructor:
      Python removes its C++ QMicrophonePermission::ShortData by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ QMicrophonePermission::ShortData is created at the first use,
      not by 'QMicrophonePermission::ShortData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QMicrophonePermission::ShortData back gives a copy
      the ritual made for Python, in a new cute
      QMicrophonePermission::ShortData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QMicrophonePermission::ShortData'

    #  Qt's '~QMicrophonePermission::ShortData()'. Naming it makes this a
    #  value class: Python owns every C++ QMicrophonePermission::ShortData
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN21QMicrophonePermission9ShortDataD1Ev'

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
      Gives a new QMicrophonePermission::ShortData made by Qt's copy
      constructor: a C++ QMicrophonePermission::ShortData of its own, which
      Python owns, holding what this one holds.
      """
      return QMicrophonePermission.ShortData(self)

    def __deepcopy__(self, memo: dict) -> ShortData:
      """As '__copy__': C++ copies a QMicrophonePermission::ShortData whole."""
      return QMicrophonePermission.ShortData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QMicrophonePermission::ShortData::ShortData()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qmicrophonepermission-shortdata.html#ShortData
      """
      #  QMicrophonePermission::ShortData::ShortData()
      self._noteCreation(
          QMicrophonePermission.ShortData, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN21QMicrophonePermission9ShortDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QMicrophonePermission.ShortData) -> None:
      """
      Notes what was given, for Qt's
      'QMicrophonePermission::ShortData::ShortData(const
      QMicrophonePermission::ShortData &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qmicrophonepermission-shortdata.html#ShortData

      Parameters
      ----------

      other : QMicrophonePermission.ShortData
        Passed on as a value: Qt reads the C++
        QMicrophonePermission::ShortData, which stays Python's own.
      """
      #  QMicrophonePermission::ShortData::ShortData(const
      #      QMicrophonePermission::ShortData &other)
      self._noteCreation(
          QMicrophonePermission.ShortData, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN21QMicrophonePermission9ShortDataC1ERKS0_',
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
    The cute side of Qt's QMicrophonePermission::U: a plain Python object
    standing in front of one C++ QMicrophonePermission::U.

    C++ hands a QMicrophonePermission::U around as a copy, so every C++
    QMicrophonePermission::U behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QMicrophonePermission::U yet. It can be made from
    Python, in 3 ways; see '__init__'. The data members of Qt's
    QMicrophonePermission::U that Python can read are attributes, 1 in all:
    'd'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QMicrophonePermission::U::U(ShortData _data)': names
      'QMicrophonePermission::ShortData', which stands beside this class
      inside 'QMicrophonePermission' and cannot be named from here.
    - Qt's 'QMicrophonePermission::U::~U()': the destructor: Python removes
      its C++ QMicrophonePermission::U by it, and has no other use for it.
    - Qt's 'reads the data member ShortData QMicrophonePermission::U::data':
      names 'QMicrophonePermission::ShortData', which stands beside this
      class inside 'QMicrophonePermission' and cannot be named from here.
    - Qt's 'writes the data member QMicrophonePermissionPrivate *
      QMicrophonePermission::U::d': a data member of a type Python has no way
      to hand over yet.

    What to expect
    --------------

    - The C++ QMicrophonePermission::U is created at the first use, not by
      'QMicrophonePermission::U(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QMicrophonePermission::U back gives a copy the
      ritual made for Python, in a new cute QMicrophonePermission::U.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QMicrophonePermission::U'

    #  Qt's '~QMicrophonePermission::U()'. Naming it makes this a value
    #  class: Python owns every C++ QMicrophonePermission::U behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN21QMicrophonePermission1UD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QMicrophonePermission::U, each read and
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
      Reads Qt's data member 'QMicrophonePermissionPrivate *
      QMicrophonePermission::U::d'.
      """
      #  reads the data member QMicrophonePermissionPrivate *
      #      QMicrophonePermission::U::d
      return self.uglySide.call('ritual_get_21QMicrophonePermission1U1d')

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
      Gives a new QMicrophonePermission::U made by Qt's copy constructor: a
      C++ QMicrophonePermission::U of its own, which Python owns, holding
      what this one holds.
      """
      return QMicrophonePermission.U(self)

    def __deepcopy__(self, memo: dict) -> U:
      """As '__copy__': C++ copies a QMicrophonePermission::U whole."""
      return QMicrophonePermission.U(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QMicrophonePermission::U::U()', which
      is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qmicrophonepermission-u.html#U
      """
      #  QMicrophonePermission::U::U()
      self._noteCreation(QMicrophonePermission.U, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN21QMicrophonePermission1UC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QMicrophonePermission.U) -> None:
      """
      Notes what was given, for Qt's 'QMicrophonePermission::U::U(const
      QMicrophonePermission::U &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qmicrophonepermission-u.html#U

      Parameters
      ----------

      other : QMicrophonePermission.U
        Passed on as a value: Qt reads the C++ QMicrophonePermission::U,
        which stays Python's own.
      """
      #  QMicrophonePermission::U::U(const QMicrophonePermission::U &other)
      self._noteCreation(QMicrophonePermission.U, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN21QMicrophonePermission1UC1ERKS0_',
          self._valueOf(other),
      ))

    @overload(int)
    @overload(NoneType)
    def __init__(self, _d: Optional[int]) -> None:
      """
      Notes what was given, for Qt's
      'QMicrophonePermission::U::U(QMicrophonePermissionPrivate *_d)', which
      is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qmicrophonepermission-u.html#U

      Parameters
      ----------

      _d : Optional[int]
        The address of a 'QMicrophonePermissionPrivate', which no cute class
        stands for, as a number: an int, passed on as it is. None is passed
        on as no address.
      """
      #  QMicrophonePermission::U::U(QMicrophonePermissionPrivate *_d)
      self._noteCreation(QMicrophonePermission.U, lambda: Rituals.callFrom(
          'QtCore',
          'ritual_ZN21QMicrophonePermission1UC1EP28QMicrophonePermissionPri'
          'vate',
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
  __qt_class__ = 'QMicrophonePermission'

  #  Qt's '~QMicrophonePermission()'. Naming it makes this a value class:
  #  Python owns every C++ QMicrophonePermission behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QMicrophonePermissionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMicrophonePermission:
    """
    Gives a new QMicrophonePermission made by Qt's copy constructor: a C++
    QMicrophonePermission of its own, which Python owns, holding what this
    one holds.
    """
    return QMicrophonePermission(self)

  def __deepcopy__(self, memo: dict) -> QMicrophonePermission:
    """As '__copy__': C++ copies a QMicrophonePermission whole."""
    return QMicrophonePermission(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QMicrophonePermission::QMicrophonePermission()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmicrophonepermission.html#QMicrophonePermission
    """
    #  QMicrophonePermission::QMicrophonePermission()
    self._noteCreation(QMicrophonePermission, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN21QMicrophonePermissionC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QMicrophonePermission) -> None:
    """
    Notes what was given, for Qt's
    'QMicrophonePermission::QMicrophonePermission(const QMicrophonePermission
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmicrophonepermission.html#QMicrophonePermission

    Parameters
    ----------

    other : QMicrophonePermission
      Passed on as a value: Qt reads the C++ QMicrophonePermission, which
      stays Python's own.
    """
    #  QMicrophonePermission::QMicrophonePermission(const
    #      QMicrophonePermission &other)
    self._noteCreation(QMicrophonePermission, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN21QMicrophonePermissionC1ERKS_',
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
  def swap(self, other: QMicrophonePermission) -> None:
    """
    Calls Qt's 'void QMicrophonePermission::swap(QMicrophonePermission
    &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qmicrophonepermission.html#swap

    Parameters
    ----------

    other : QMicrophonePermission
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QMicrophonePermission::swap(QMicrophonePermission &other)
    self.uglySide.call(
        'ritual_ZN21QMicrophonePermission4swapERS_', self._addressOf(other),
    )
