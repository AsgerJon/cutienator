"""
QLocationPermission binding of the Qt C++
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


class QLocationPermission(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QLocationPermission: a plain Python object standing
  in front of one C++ QLocationPermission.

  C++ hands a QLocationPermission around as a copy, so every C++
  QLocationPermission behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QLocationPermission that has a ritual and that
  Python can call so far, 5 names in all: 'setAccuracy', 'accuracy',
  'setAvailability', 'availability', 'swap'. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QLocationPermission::QLocationPermission(QLocationPermission
    &&other)': takes a type Python has no way to hand over yet.
  - Qt's 'QLocationPermission::~QLocationPermission()': the destructor:
    Python removes its C++ QLocationPermission by it, and has no other use
    for it.
  - Qt's 'QLocationPermission &QLocationPermission::operator=(const
    QLocationPermission &other)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QLocationPermission
    &QLocationPermission::operator=(QLocationPermission &&other)':
    assignment: Python binds a name and has no operator for it.

  What has no ritual
  ------------------

  3 of the 14 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QLocationPermission is created at the first use, not by
    'QLocationPermission(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QLocationPermission back gives a copy the ritual made
    for Python, in a new cute QLocationPermission.
  """

  #  The enums Qt writes inside QLocationPermission, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class Accuracy(CuteNum):
    """
    The enum 'QLocationPermission::Accuracy' of Qt, with the 2 names Qt gives
    in it.
    """

    Approximate = Kee[int](0)
    Precise = Kee[int](1)

  class Availability(CuteNum):
    """
    The enum 'QLocationPermission::Availability' of Qt, with the 2 names Qt
    gives in it.
    """

    WhenInUse = Kee[int](0)
    Always = Kee[int](1)

  #  The classes Qt writes inside QLocationPermission, each a class in here
  #  as in C++.

  class ShortData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QLocationPermission::ShortData: a plain Python
    object standing in front of one C++ QLocationPermission::ShortData.

    C++ hands a QLocationPermission::ShortData around as a copy, so every C++
    QLocationPermission::ShortData behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QLocationPermission::ShortData yet. It can be made
    from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QLocationPermission::ShortData::~ShortData()': the destructor:
      Python removes its C++ QLocationPermission::ShortData by it, and has no
      other use for it.
    - Qt's 'reads the data member Accuracy
      QLocationPermission::ShortData::accuracy': gives the enum
      'QLocationPermission::Accuracy', whose class cannot be named here.
    - Qt's 'reads the data member Availability
      QLocationPermission::ShortData::availability': gives the enum
      'QLocationPermission::Availability', whose class cannot be named here.

    What to expect
    --------------

    - The C++ QLocationPermission::ShortData is created at the first use, not
      by 'QLocationPermission::ShortData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QLocationPermission::ShortData back gives a copy
      the ritual made for Python, in a new cute
      QLocationPermission::ShortData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QLocationPermission::ShortData'

    #  Qt's '~QLocationPermission::ShortData()'. Naming it makes this a value
    #  class: Python owns every C++ QLocationPermission::ShortData behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN19QLocationPermission9ShortDataD1Ev'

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
      Gives a new QLocationPermission::ShortData made by Qt's copy
      constructor: a C++ QLocationPermission::ShortData of its own, which
      Python owns, holding what this one holds.
      """
      return QLocationPermission.ShortData(self)

    def __deepcopy__(self, memo: dict) -> ShortData:
      """As '__copy__': C++ copies a QLocationPermission::ShortData whole."""
      return QLocationPermission.ShortData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QLocationPermission::ShortData::ShortData()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qlocationpermission-shortdata.html#ShortData
      """
      #  QLocationPermission::ShortData::ShortData()
      self._noteCreation(
          QLocationPermission.ShortData, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN19QLocationPermission9ShortDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QLocationPermission.ShortData) -> None:
      """
      Notes what was given, for Qt's
      'QLocationPermission::ShortData::ShortData(const
      QLocationPermission::ShortData &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qlocationpermission-shortdata.html#ShortData

      Parameters
      ----------

      other : QLocationPermission.ShortData
        Passed on as a value: Qt reads the C++
        QLocationPermission::ShortData, which stays Python's own.
      """
      #  QLocationPermission::ShortData::ShortData(const
      #      QLocationPermission::ShortData &other)
      self._noteCreation(
          QLocationPermission.ShortData, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN19QLocationPermission9ShortDataC1ERKS0_',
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
    The cute side of Qt's QLocationPermission::U: a plain Python object
    standing in front of one C++ QLocationPermission::U.

    C++ hands a QLocationPermission::U around as a copy, so every C++
    QLocationPermission::U behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QLocationPermission::U yet. It can be made from
    Python, in 3 ways; see '__init__'. The data members of Qt's
    QLocationPermission::U that Python can read are attributes, 1 in all:
    'd'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QLocationPermission::U::U(ShortData _data)': names
      'QLocationPermission::ShortData', which stands beside this class inside
      'QLocationPermission' and cannot be named from here.
    - Qt's 'QLocationPermission::U::~U()': the destructor: Python removes its
      C++ QLocationPermission::U by it, and has no other use for it.
    - Qt's 'reads the data member ShortData QLocationPermission::U::data':
      names 'QLocationPermission::ShortData', which stands beside this class
      inside 'QLocationPermission' and cannot be named from here.
    - Qt's 'writes the data member QLocationPermissionPrivate *
      QLocationPermission::U::d': a data member of a type Python has no way
      to hand over yet.

    What to expect
    --------------

    - The C++ QLocationPermission::U is created at the first use, not by
      'QLocationPermission::U(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QLocationPermission::U back gives a copy the ritual
      made for Python, in a new cute QLocationPermission::U.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QLocationPermission::U'

    #  Qt's '~QLocationPermission::U()'. Naming it makes this a value class:
    #  Python owns every C++ QLocationPermission::U behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN19QLocationPermission1UD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QLocationPermission::U, each read and written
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
      Reads Qt's data member 'QLocationPermissionPrivate *
      QLocationPermission::U::d'.
      """
      #  reads the data member QLocationPermissionPrivate *
      #      QLocationPermission::U::d
      return self.uglySide.call('ritual_get_19QLocationPermission1U1d')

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
      Gives a new QLocationPermission::U made by Qt's copy constructor: a C++
      QLocationPermission::U of its own, which Python owns, holding what this
      one holds.
      """
      return QLocationPermission.U(self)

    def __deepcopy__(self, memo: dict) -> U:
      """As '__copy__': C++ copies a QLocationPermission::U whole."""
      return QLocationPermission.U(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QLocationPermission::U::U()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qlocationpermission-u.html#U
      """
      #  QLocationPermission::U::U()
      self._noteCreation(QLocationPermission.U, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN19QLocationPermission1UC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QLocationPermission.U) -> None:
      """
      Notes what was given, for Qt's 'QLocationPermission::U::U(const
      QLocationPermission::U &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qlocationpermission-u.html#U

      Parameters
      ----------

      other : QLocationPermission.U
        Passed on as a value: Qt reads the C++ QLocationPermission::U, which
        stays Python's own.
      """
      #  QLocationPermission::U::U(const QLocationPermission::U &other)
      self._noteCreation(QLocationPermission.U, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN19QLocationPermission1UC1ERKS0_',
          self._valueOf(other),
      ))

    @overload(int)
    @overload(NoneType)
    def __init__(self, _d: Optional[int]) -> None:
      """
      Notes what was given, for Qt's
      'QLocationPermission::U::U(QLocationPermissionPrivate *_d)', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qlocationpermission-u.html#U

      Parameters
      ----------

      _d : Optional[int]
        The address of a 'QLocationPermissionPrivate', which no cute class
        stands for, as a number: an int, passed on as it is. None is passed
        on as no address.
      """
      #  QLocationPermission::U::U(QLocationPermissionPrivate *_d)
      self._noteCreation(QLocationPermission.U, lambda: Rituals.callFrom(
          'QtCore',
          'ritual_ZN19QLocationPermission1UC1EP26QLocationPermissionPrivate',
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
  __qt_class__ = 'QLocationPermission'

  #  Qt's '~QLocationPermission()'. Naming it makes this a value class:
  #  Python owns every C++ QLocationPermission behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QLocationPermissionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def accuracy(self) -> Accuracy:
    """
    Calls Qt's 'Accuracy QLocationPermission::accuracy() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlocationpermission.html#accuracy

    Returns
    -------

    Accuracy
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Accuracy(number)' gives.
    """
    #  Accuracy QLocationPermission::accuracy() const
    return QLocationPermission.Accuracy(self.uglySide.call(
        'ritual_ZNK19QLocationPermission8accuracyEv',
    ))

  def availability(self) -> Availability:
    """
    Calls Qt's 'Availability QLocationPermission::availability() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlocationpermission.html#availability

    Returns
    -------

    Availability
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Availability(number)'
      gives.
    """
    #  Availability QLocationPermission::availability() const
    return QLocationPermission.Availability(self.uglySide.call(
        'ritual_ZNK19QLocationPermission12availabilityEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Accuracy)
  def setAccuracy(self, accuracy: Accuracy) -> None:
    """
    Calls Qt's 'void QLocationPermission::setAccuracy(Accuracy accuracy)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlocationpermission.html#setAccuracy

    Parameters
    ----------

    accuracy : Accuracy
      Passed on as its number.
    """
    #  void QLocationPermission::setAccuracy(Accuracy accuracy)
    self.uglySide.call(
        'ritual_ZN19QLocationPermission11setAccuracyENS_8AccuracyE',
        accuracy.value,
    )

  @overload(Availability)
  def setAvailability(self, availability: Availability) -> None:
    """
    Calls Qt's 'void QLocationPermission::setAvailability(Availability
    availability)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlocationpermission.html#setAvailability

    Parameters
    ----------

    availability : Availability
      Passed on as its number.
    """
    #  void QLocationPermission::setAvailability(Availability availability)
    self.uglySide.call(
        'ritual_ZN19QLocationPermission15setAvailabilityENS_12AvailabilityE',
        availability.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QLocationPermission:
    """
    Gives a new QLocationPermission made by Qt's copy constructor: a C++
    QLocationPermission of its own, which Python owns, holding what this one
    holds.
    """
    return QLocationPermission(self)

  def __deepcopy__(self, memo: dict) -> QLocationPermission:
    """As '__copy__': C++ copies a QLocationPermission whole."""
    return QLocationPermission(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QLocationPermission::QLocationPermission()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qlocationpermission.html#QLocationPermission
    """
    #  QLocationPermission::QLocationPermission()
    self._noteCreation(QLocationPermission, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN19QLocationPermissionC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QLocationPermission) -> None:
    """
    Notes what was given, for Qt's
    'QLocationPermission::QLocationPermission(const QLocationPermission
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qlocationpermission.html#QLocationPermission

    Parameters
    ----------

    other : QLocationPermission
      Passed on as a value: Qt reads the C++ QLocationPermission, which stays
      Python's own.
    """
    #  QLocationPermission::QLocationPermission(const QLocationPermission
    #      &other)
    self._noteCreation(QLocationPermission, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN19QLocationPermissionC1ERKS_',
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
  def swap(self, other: QLocationPermission) -> None:
    """
    Calls Qt's 'void QLocationPermission::swap(QLocationPermission &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qlocationpermission.html#swap

    Parameters
    ----------

    other : QLocationPermission
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QLocationPermission::swap(QLocationPermission &other)
    self.uglySide.call(
        'ritual_ZN19QLocationPermission4swapERS_', self._addressOf(other),
    )
