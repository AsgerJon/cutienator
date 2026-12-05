"""
QCameraPermission binding of the Qt C++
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


class QCameraPermission(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCameraPermission: a plain Python object standing in
  front of one C++ QCameraPermission.

  C++ hands a QCameraPermission around as a copy, so every C++
  QCameraPermission behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QCameraPermission that has a ritual and that Python
  can call so far, 1 name in all: 'swap'. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCameraPermission::QCameraPermission(QCameraPermission &&other)':
    takes a type Python has no way to hand over yet.
  - Qt's 'QCameraPermission::~QCameraPermission()': the destructor: Python
    removes its C++ QCameraPermission by it, and has no other use for it.
  - Qt's 'QCameraPermission &QCameraPermission::operator=(const
    QCameraPermission &other)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QCameraPermission &QCameraPermission::operator=(QCameraPermission
    &&other)': assignment: Python binds a name and has no operator for it.

  What to expect
  --------------

  - The C++ QCameraPermission is created at the first use, not by
    'QCameraPermission(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCameraPermission back gives a copy the ritual made
    for Python, in a new cute QCameraPermission.
  """

  #  The classes Qt writes inside QCameraPermission, each a class in here as
  #  in C++.

  class ShortData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QCameraPermission::ShortData: a plain Python object
    standing in front of one C++ QCameraPermission::ShortData.

    C++ hands a QCameraPermission::ShortData around as a copy, so every C++
    QCameraPermission::ShortData behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QCameraPermission::ShortData yet. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QCameraPermission::ShortData::~ShortData()': the destructor:
      Python removes its C++ QCameraPermission::ShortData by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QCameraPermission::ShortData is created at the first use, not
      by 'QCameraPermission::ShortData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QCameraPermission::ShortData back gives a copy the
      ritual made for Python, in a new cute QCameraPermission::ShortData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QCameraPermission::ShortData'

    #  Qt's '~QCameraPermission::ShortData()'. Naming it makes this a value
    #  class: Python owns every C++ QCameraPermission::ShortData behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN17QCameraPermission9ShortDataD1Ev'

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
      Gives a new QCameraPermission::ShortData made by Qt's copy constructor:
      a C++ QCameraPermission::ShortData of its own, which Python owns,
      holding what this one holds.
      """
      return QCameraPermission.ShortData(self)

    def __deepcopy__(self, memo: dict) -> ShortData:
      """As '__copy__': C++ copies a QCameraPermission::ShortData whole."""
      return QCameraPermission.ShortData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QCameraPermission::ShortData::ShortData()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcamerapermission-shortdata.html#ShortData
      """
      #  QCameraPermission::ShortData::ShortData()
      self._noteCreation(
          QCameraPermission.ShortData, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN17QCameraPermission9ShortDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QCameraPermission.ShortData) -> None:
      """
      Notes what was given, for Qt's
      'QCameraPermission::ShortData::ShortData(const
      QCameraPermission::ShortData &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcamerapermission-shortdata.html#ShortData

      Parameters
      ----------

      other : QCameraPermission.ShortData
        Passed on as a value: Qt reads the C++ QCameraPermission::ShortData,
        which stays Python's own.
      """
      #  QCameraPermission::ShortData::ShortData(const
      #      QCameraPermission::ShortData &other)
      self._noteCreation(
          QCameraPermission.ShortData, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN17QCameraPermission9ShortDataC1ERKS0_',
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
    The cute side of Qt's QCameraPermission::U: a plain Python object
    standing in front of one C++ QCameraPermission::U.

    C++ hands a QCameraPermission::U around as a copy, so every C++
    QCameraPermission::U behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QCameraPermission::U yet. It can be made from Python,
    in 3 ways; see '__init__'. The data members of Qt's QCameraPermission::U
    that Python can read are attributes, 1 in all: 'd'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QCameraPermission::U::U(ShortData _data)': names
      'QCameraPermission::ShortData', which stands beside this class inside
      'QCameraPermission' and cannot be named from here.
    - Qt's 'QCameraPermission::U::~U()': the destructor: Python removes its
      C++ QCameraPermission::U by it, and has no other use for it.
    - Qt's 'reads the data member ShortData QCameraPermission::U::data':
      names 'QCameraPermission::ShortData', which stands beside this class
      inside 'QCameraPermission' and cannot be named from here.
    - Qt's 'writes the data member QCameraPermissionPrivate *
      QCameraPermission::U::d': a data member of a type Python has no way to
      hand over yet.

    What to expect
    --------------

    - The C++ QCameraPermission::U is created at the first use, not by
      'QCameraPermission::U(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QCameraPermission::U back gives a copy the ritual
      made for Python, in a new cute QCameraPermission::U.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QCameraPermission::U'

    #  Qt's '~QCameraPermission::U()'. Naming it makes this a value class:
    #  Python owns every C++ QCameraPermission::U behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN17QCameraPermission1UD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QCameraPermission::U, each read and written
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
      Reads Qt's data member 'QCameraPermissionPrivate *
      QCameraPermission::U::d'.
      """
      #  reads the data member QCameraPermissionPrivate *
      #      QCameraPermission::U::d
      return self.uglySide.call('ritual_get_17QCameraPermission1U1d')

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
      Gives a new QCameraPermission::U made by Qt's copy constructor: a C++
      QCameraPermission::U of its own, which Python owns, holding what this
      one holds.
      """
      return QCameraPermission.U(self)

    def __deepcopy__(self, memo: dict) -> U:
      """As '__copy__': C++ copies a QCameraPermission::U whole."""
      return QCameraPermission.U(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QCameraPermission::U::U()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qcamerapermission-u.html#U
      """
      #  QCameraPermission::U::U()
      self._noteCreation(QCameraPermission.U, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN17QCameraPermission1UC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QCameraPermission.U) -> None:
      """
      Notes what was given, for Qt's 'QCameraPermission::U::U(const
      QCameraPermission::U &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qcamerapermission-u.html#U

      Parameters
      ----------

      other : QCameraPermission.U
        Passed on as a value: Qt reads the C++ QCameraPermission::U, which
        stays Python's own.
      """
      #  QCameraPermission::U::U(const QCameraPermission::U &other)
      self._noteCreation(QCameraPermission.U, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN17QCameraPermission1UC1ERKS0_',
          self._valueOf(other),
      ))

    @overload(int)
    @overload(NoneType)
    def __init__(self, _d: Optional[int]) -> None:
      """
      Notes what was given, for Qt's
      'QCameraPermission::U::U(QCameraPermissionPrivate *_d)', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qcamerapermission-u.html#U

      Parameters
      ----------

      _d : Optional[int]
        The address of a 'QCameraPermissionPrivate', which no cute class
        stands for, as a number: an int, passed on as it is. None is passed
        on as no address.
      """
      #  QCameraPermission::U::U(QCameraPermissionPrivate *_d)
      self._noteCreation(QCameraPermission.U, lambda: Rituals.callFrom(
          'QtCore',
          'ritual_ZN17QCameraPermission1UC1EP24QCameraPermissionPrivate',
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
  __qt_class__ = 'QCameraPermission'

  #  Qt's '~QCameraPermission()'. Naming it makes this a value class: Python
  #  owns every C++ QCameraPermission behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QCameraPermissionD1Ev'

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

  def __copy__(self) -> QCameraPermission:
    """
    Gives a new QCameraPermission made by Qt's copy constructor: a C++
    QCameraPermission of its own, which Python owns, holding what this one
    holds.
    """
    return QCameraPermission(self)

  def __deepcopy__(self, memo: dict) -> QCameraPermission:
    """As '__copy__': C++ copies a QCameraPermission whole."""
    return QCameraPermission(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QCameraPermission::QCameraPermission()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcamerapermission.html#QCameraPermission
    """
    #  QCameraPermission::QCameraPermission()
    self._noteCreation(QCameraPermission, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN17QCameraPermissionC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QCameraPermission) -> None:
    """
    Notes what was given, for Qt's
    'QCameraPermission::QCameraPermission(const QCameraPermission &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcamerapermission.html#QCameraPermission

    Parameters
    ----------

    other : QCameraPermission
      Passed on as a value: Qt reads the C++ QCameraPermission, which stays
      Python's own.
    """
    #  QCameraPermission::QCameraPermission(const QCameraPermission &other)
    self._noteCreation(QCameraPermission, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN17QCameraPermissionC1ERKS_',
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
  def swap(self, other: QCameraPermission) -> None:
    """
    Calls Qt's 'void QCameraPermission::swap(QCameraPermission &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qcamerapermission.html#swap

    Parameters
    ----------

    other : QCameraPermission
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QCameraPermission::swap(QCameraPermission &other)
    self.uglySide.call(
        'ritual_ZN17QCameraPermission4swapERS_', self._addressOf(other),
    )
