"""
QDateTimePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qdatetime_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QDateTimePrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute
from ..occult import Rituals
from . import QSharedData

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QDateTimePrivate(QSharedData):
  """
  The cute side of Qt's QDateTimePrivate: a plain Python object standing in
  front of one C++ QDateTimePrivate.

  It is built on the cute 'QSharedData', as Qt's QDateTimePrivate is built on
  Qt's QSharedData, and has everything that class has.

  C++ hands a QDateTimePrivate around as a copy, so every C++
  QDateTimePrivate behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QDateTimePrivate yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QDateTimePrivate that Python
  can read are attributes, 4 in all: 'm_status', 'm_msecs',
  'm_offsetFromUtc', 'm_timeZone'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDateTimePrivate::~QDateTimePrivate()': the destructor: Python
    removes its C++ QDateTimePrivate by it, and has no other use for it.

  What has no ritual
  ------------------

  5 of the 8 functions Qt declares: 5 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QDateTimePrivate is created at the first use, not by
    'QDateTimePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDateTimePrivate back gives a copy the ritual made
    for Python, in a new cute QDateTimePrivate.
  - Each name of Qt's QDateTimePrivate that has no cute function yet,
    'create', 'expressUtcAsLocal', 'localNameAtMillis', 'localStateAtMillis',
    'zoneStateAtMillis', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  #  The enums Qt writes inside QDateTimePrivate, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class DaylightStatus(CuteNum):
    """
    The enum 'QDateTimePrivate::DaylightStatus' of Qt, with the 3 names Qt
    gives in it.
    """

    UnknownDaylightTime = Kee[int](-1)
    StandardTime = Kee[int](0)
    DaylightTime = Kee[int](1)

  class Spec(CuteNum):
    """
    The enum 'QDateTimePrivate::Spec' of Qt, with the 6 names Qt gives in it.
    """

    LocalUnknown = Kee[int](-1)
    LocalStandard = Kee[int](0)
    LocalDST = Kee[int](1)
    UTC = Kee[int](2)
    OffsetFromUTC = Kee[int](3)
    TimeZone = Kee[int](4)

  class StatusFlag(CuteFlags):
    """
    The flags enum 'QDateTimePrivate::StatusFlag' of Qt, with the 9 names Qt
    gives in it. Qt names the type of its combinations
    'QDateTimePrivate::StatusFlags'.
    """

    ShortData = 0x1
    ValidDate = 0x2
    ValidTime = 0x4
    ValidDateTime = 0x8
    TimeSpecMask = 0x30
    SetToStandardTime = 0x40
    SetToDaylightTime = 0x80
    ValidityMask = 0xe
    DaylightMask = 0xc0

  StatusFlags = StatusFlag

  class TransitionOption(CuteFlags):
    """
    The flags enum 'QDateTimePrivate::TransitionOption' of Qt, with the 7
    names Qt gives in it. Qt names the type of its combinations
    'QDateTimePrivate::TransitionOptions'.
    """

    GapUseBefore = 0x2
    GapUseAfter = 0x4
    FoldUseBefore = 0x20
    FoldUseAfter = 0x40
    FlipForReverseDst = 0x400
    GapMask = 0x6
    FoldMask = 0x60

  TransitionOptions = TransitionOption

  #  The classes Qt writes inside QDateTimePrivate, each a class in here as
  #  in C++.

  class ZoneState(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QDateTimePrivate::ZoneState: a plain Python object
    standing in front of one C++ QDateTimePrivate::ZoneState.

    C++ hands a QDateTimePrivate::ZoneState around as a copy, so every C++
    QDateTimePrivate::ZoneState behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QDateTimePrivate::ZoneState yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QDateTimePrivate::ZoneState that Python can read are attributes, 3 in
    all: 'when', 'offset', 'valid'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QDateTimePrivate::ZoneState::ZoneState(qint64 w, int o,
      DaylightStatus d, bool v)': names the enum
      'QDateTimePrivate::DaylightStatus', whose class cannot be named here.
    - Qt's 'QDateTimePrivate::ZoneState::~ZoneState()': the destructor:
      Python removes its C++ QDateTimePrivate::ZoneState by it, and has no
      other use for it.
    - Qt's 'reads the data member DaylightStatus
      QDateTimePrivate::ZoneState::dst': gives the enum
      'QDateTimePrivate::DaylightStatus', whose class cannot be named here.

    What to expect
    --------------

    - The C++ QDateTimePrivate::ZoneState is created at the first use, not by
      'QDateTimePrivate::ZoneState(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QDateTimePrivate::ZoneState back gives a copy the
      ritual made for Python, in a new cute QDateTimePrivate::ZoneState.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QDateTimePrivate::ZoneState'

    #  What C++ makes a QDateTimePrivate::ZoneState of, unasked, where a
    #  QDateTimePrivate::ZoneState is taken: the one argument of each
    #  constructor Qt does not declare 'explicit'. A call given one of these
    #  where a QDateTimePrivate::ZoneState is taken makes one of it; see
    #  'CuteSpace'.
    __implicit_from__ = ('int',)

    #  Qt's '~QDateTimePrivate::ZoneState()'. Naming it makes this a value
    #  class: Python owns every C++ QDateTimePrivate::ZoneState behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN16QDateTimePrivate9ZoneStateD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QDateTimePrivate::ZoneState, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    when = Field()
    offset = Field()
    valid = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @when.GET
    def _getWhen(self) -> int:
      """
      Reads Qt's data member 'qint64 QDateTimePrivate::ZoneState::when'.
      """
      #  reads the data member qint64 QDateTimePrivate::ZoneState::when
      return self.uglySide.call(
          'ritual_get_16QDateTimePrivate9ZoneState4when',
      )

    @offset.GET
    def _getOffset(self) -> int:
      """
      Reads Qt's data member 'int QDateTimePrivate::ZoneState::offset'.
      """
      #  reads the data member int QDateTimePrivate::ZoneState::offset
      return self.uglySide.call(
          'ritual_get_16QDateTimePrivate9ZoneState6offset',
      )

    @valid.GET
    def _getValid(self) -> bool:
      """
      Reads Qt's data member 'bool QDateTimePrivate::ZoneState::valid'.
      """
      #  reads the data member bool QDateTimePrivate::ZoneState::valid
      return self.uglySide.call(
          'ritual_get_16QDateTimePrivate9ZoneState5valid',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @when.SET
    def _setWhen(self, value: int) -> None:
      """
      Writes Qt's data member 'qint64 QDateTimePrivate::ZoneState::when'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('when', value, int)
      #  writes the data member qint64 QDateTimePrivate::ZoneState::when
      self.uglySide.call(
          'ritual_set_16QDateTimePrivate9ZoneState4when', value,
      )

    @offset.SET
    def _setOffset(self, value: int) -> None:
      """
      Writes Qt's data member 'int QDateTimePrivate::ZoneState::offset'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('offset', value, int)
      #  writes the data member int QDateTimePrivate::ZoneState::offset
      self.uglySide.call(
          'ritual_set_16QDateTimePrivate9ZoneState6offset', value,
      )

    @valid.SET
    def _setValid(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool QDateTimePrivate::ZoneState::valid'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('valid', value, bool)
      #  writes the data member bool QDateTimePrivate::ZoneState::valid
      self.uglySide.call(
          'ritual_set_16QDateTimePrivate9ZoneState5valid', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ZoneState:
      """
      Gives a new QDateTimePrivate::ZoneState made by Qt's copy constructor:
      a C++ QDateTimePrivate::ZoneState of its own, which Python owns,
      holding what this one holds.
      """
      return QDateTimePrivate.ZoneState(self)

    def __deepcopy__(self, memo: dict) -> ZoneState:
      """As '__copy__': C++ copies a QDateTimePrivate::ZoneState whole."""
      return QDateTimePrivate.ZoneState(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(int)
    def __init__(self, local: int) -> None:
      """
      Notes what was given, for Qt's
      'QDateTimePrivate::ZoneState::ZoneState(qint64 local)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdatetimeprivate-zonestate.html#ZoneState

      Parameters
      ----------

      local : int
        Passed on as it is.
      """
      #  QDateTimePrivate::ZoneState::ZoneState(qint64 local)
      self._noteCreation(
          QDateTimePrivate.ZoneState, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN16QDateTimePrivate9ZoneStateC1Ex', local,
          ))

    @overload(THIS)
    def __init__(self, other: QDateTimePrivate.ZoneState) -> None:
      """
      Notes what was given, for Qt's
      'QDateTimePrivate::ZoneState::ZoneState(const
      QDateTimePrivate::ZoneState &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdatetimeprivate-zonestate.html#ZoneState

      Parameters
      ----------

      other : QDateTimePrivate.ZoneState
        Passed on as a value: Qt reads the C++ QDateTimePrivate::ZoneState,
        which stays Python's own.
      """
      #  QDateTimePrivate::ZoneState::ZoneState(const
      #      QDateTimePrivate::ZoneState &other)
      self._noteCreation(
          QDateTimePrivate.ZoneState, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN16QDateTimePrivate9ZoneStateC1ERKS0_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDateTimePrivate'

  #  Qt's '~QDateTimePrivate()'. Naming it makes this a value class: Python
  #  owns every C++ QDateTimePrivate behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QDateTimePrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDateTimePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_status = Field()
  m_msecs = Field()
  m_offsetFromUtc = Field()
  m_timeZone = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_status.GET
  def _getM_status(self) -> StatusFlags:
    """
    Reads Qt's data member 'QDateTimePrivate::StatusFlags
    QDateTimePrivate::m_status'.
    """
    #  reads the data member StatusFlags QDateTimePrivate::m_status
    return QDateTimePrivate.StatusFlags(self.uglySide.call(
        'ritual_get_16QDateTimePrivate8m_status',
    ))

  @m_msecs.GET
  def _getM_msecs(self) -> int:
    """
    Reads Qt's data member 'qint64 QDateTimePrivate::m_msecs'.
    """
    #  reads the data member qint64 QDateTimePrivate::m_msecs
    return self.uglySide.call('ritual_get_16QDateTimePrivate7m_msecs')

  @m_offsetFromUtc.GET
  def _getM_offsetFromUtc(self) -> int:
    """
    Reads Qt's data member 'int QDateTimePrivate::m_offsetFromUtc'.
    """
    #  reads the data member int QDateTimePrivate::m_offsetFromUtc
    return self.uglySide.call(
        'ritual_get_16QDateTimePrivate15m_offsetFromUtc',
    )

  @m_timeZone.GET
  def _getM_timeZone(self) -> QTimeZone:
    """
    Reads Qt's data member 'QTimeZone QDateTimePrivate::m_timeZone' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QDateTimePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QTimeZone QDateTimePrivate::m_timeZone
    address = self.uglySide.call('ritual_get_16QDateTimePrivate10m_timeZone')
    from . import QTimeZone
    return QTimeZone._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_status.SET
  def _setM_status(self, value: StatusFlags) -> None:
    """
    Writes Qt's data member 'QDateTimePrivate::StatusFlags
    QDateTimePrivate::m_status'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QDateTimePrivate.StatusFlags):
      raise TypeException('m_status', value, QDateTimePrivate.StatusFlags)
    #  writes the data member StatusFlags QDateTimePrivate::m_status
    self.uglySide.call('ritual_set_16QDateTimePrivate8m_status', value.value)

  @m_msecs.SET
  def _setM_msecs(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QDateTimePrivate::m_msecs'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_msecs', value, int)
    #  writes the data member qint64 QDateTimePrivate::m_msecs
    self.uglySide.call('ritual_set_16QDateTimePrivate7m_msecs', value)

  @m_offsetFromUtc.SET
  def _setM_offsetFromUtc(self, value: int) -> None:
    """
    Writes Qt's data member 'int QDateTimePrivate::m_offsetFromUtc'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_offsetFromUtc', value, int)
    #  writes the data member int QDateTimePrivate::m_offsetFromUtc
    self.uglySide.call(
        'ritual_set_16QDateTimePrivate15m_offsetFromUtc', value,
    )

  @m_timeZone.SET
  def _setM_timeZone(self, value: QTimeZone) -> None:
    """
    Writes Qt's data member 'QTimeZone QDateTimePrivate::m_timeZone'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QTimeZone
    if not isinstance(value, QTimeZone):
      raise TypeException('m_timeZone', value, QTimeZone)
    #  writes the data member QTimeZone QDateTimePrivate::m_timeZone
    self.uglySide.call(
        'ritual_set_16QDateTimePrivate10m_timeZone', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDateTimePrivate:
    """
    Gives a new QDateTimePrivate made by Qt's copy constructor: a C++
    QDateTimePrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QDateTimePrivate(self)

  def __deepcopy__(self, memo: dict) -> QDateTimePrivate:
    """As '__copy__': C++ copies a QDateTimePrivate whole."""
    return QDateTimePrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QDateTimePrivate::QDateTimePrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdatetimeprivate.html#QDateTimePrivate
    """
    #  QDateTimePrivate::QDateTimePrivate()
    self._noteCreation(QDateTimePrivate, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QDateTimePrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QDateTimePrivate) -> None:
    """
    Notes what was given, for Qt's 'QDateTimePrivate::QDateTimePrivate(const
    QDateTimePrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdatetimeprivate.html#QDateTimePrivate

    Parameters
    ----------

    other : QDateTimePrivate
      Passed on as a value: Qt reads the C++ QDateTimePrivate, which stays
      Python's own.
    """
    #  QDateTimePrivate::QDateTimePrivate(const QDateTimePrivate &other)
    self._noteCreation(QDateTimePrivate, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QDateTimePrivateC1ERKS_', self._valueOf(other),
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
  def create(*__, **_) -> Never:
    """
    Qt's 'QDateTime::Data QDateTimePrivate::create(QDate toDate, QTime
    toTime, const QTimeZone &timeZone, QDateTime::TransitionResolution
    resolve)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: no matching function for call to
    'setDateTime'.
    """
    raise NotImplementedError(
        "'QDateTimePrivate.create' has no cute function yet. Qt's "
        "'QDateTime::Data QDateTimePrivate::create(QDate toDate, QTime "
        "toTime, const QTimeZone &timeZone, QDateTime::TransitionResolution "
        "resolve)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: no matching function "
        "for call to 'setDateTime'.")

  @staticmethod
  def expressUtcAsLocal(*__, **_) -> Never:
    """
    Qt's 'ZoneState QDateTimePrivate::expressUtcAsLocal(qint64 utcMSecs)':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: member access into incomplete type 'const
    QTimeZonePrivate'.
    """
    raise NotImplementedError(
        "'QDateTimePrivate.expressUtcAsLocal' has no cute function yet. "
        "Qt's 'ZoneState QDateTimePrivate::expressUtcAsLocal(qint64 "
        "utcMSecs)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: member access into "
        "incomplete type 'const QTimeZonePrivate'.")

  @staticmethod
  def localNameAtMillis(*__, **_) -> Never:
    """
    Qt's 'QString QDateTimePrivate::localNameAtMillis(qint64 millis,
    DaylightStatus dst)': Qt's library has no name for it, and its code in
    Qt's source does not compile apart from its file: use of undeclared
    identifier 'MSECS_PER_DAY'; did you mean
    'QtPrivate::DateTimeConstants::MSECS_PER_DAY'?.
    """
    raise NotImplementedError(
        "'QDateTimePrivate.localNameAtMillis' has no cute function yet. "
        "Qt's 'QString QDateTimePrivate::localNameAtMillis(qint64 millis, "
        "DaylightStatus dst)': Qt's library has no name for it, and its "
        "code in Qt's source does not compile apart from its file: use of "
        "undeclared identifier 'MSECS_PER_DAY'; did you mean "
        "'QtPrivate::DateTimeConstants::MSECS_PER_DAY'?.")

  @staticmethod
  def localStateAtMillis(*__, **_) -> Never:
    """
    Qt's 'ZoneState QDateTimePrivate::localStateAtMillis(qint64 millis,
    TransitionOptions resolve)': Qt's library has no name for it, and its
    code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'MSECS_PER_DAY'; did you mean
    'QtPrivate::DateTimeConstants::MSECS_PER_DAY'?.
    """
    raise NotImplementedError(
        "'QDateTimePrivate.localStateAtMillis' has no cute function yet. "
        "Qt's 'ZoneState QDateTimePrivate::localStateAtMillis(qint64 "
        "millis, TransitionOptions resolve)': Qt's library has no name for "
        "it, and its code in Qt's source does not compile apart from its "
        "file: use of undeclared identifier 'MSECS_PER_DAY'; did you mean "
        "'QtPrivate::DateTimeConstants::MSECS_PER_DAY'?.")

  @staticmethod
  def zoneStateAtMillis(*__, **_) -> Never:
    """
    Qt's 'ZoneState QDateTimePrivate::zoneStateAtMillis(const QTimeZone
    &zone, qint64 millis, TransitionOptions resolve)': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: member access into incomplete type 'const QTimeZonePrivate'.
    """
    raise NotImplementedError(
        "'QDateTimePrivate.zoneStateAtMillis' has no cute function yet. "
        "Qt's 'ZoneState QDateTimePrivate::zoneStateAtMillis(const "
        "QTimeZone &zone, qint64 millis, TransitionOptions resolve)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: member access into incomplete type "
        "'const QTimeZonePrivate'.")
