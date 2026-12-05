"""
QCanBusFrame binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSerialBus/qcanbusframe.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QDataStream
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QDataStream = WAIT['QDataStream']


class QCanBusFrame(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCanBusFrame: a plain Python object standing in front
  of one C++ QCanBusFrame.

  C++ hands a QCanBusFrame around as a copy, so every C++ QCanBusFrame behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QCanBusFrame that has a ritual and that Python can
  call so far, 23 names in all: 'isValid', 'frameType', 'setFrameType',
  'hasExtendedFrameFormat', 'setExtendedFrameFormat', 'frameId',
  'setFrameId', 'setPayload', 'setTimeStamp', 'payload', 'timeStamp',
  'error', 'setError', 'toString', 'hasFlexibleDataRateFormat',
  'setFlexibleDataRateFormat', 'hasBitrateSwitch', 'setBitrateSwitch',
  'hasErrorStateIndicator', 'setErrorStateIndicator', 'hasLocalEcho',
  'setLocalEcho', '__rlshift__'. It can be made from Python, in 3 ways; see
  '__init__'. The data members of Qt's QCanBusFrame that Python can read are
  attributes, 12 in all: 'canId', 'format', 'isExtendedFrame', 'version',
  'isValidFrameId', 'isFlexibleDataRate', 'isBitrateSwitch',
  'isErrorStateIndicator', 'isLocalEcho', 'reserved0', 'load', 'stamp'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDataStream &operator>>(QDataStream &a0, QCanBusFrame &a1)': an
    operator between other classes, written inside this one.
  - Qt's 'QCanBusFrame::~QCanBusFrame()': the destructor: Python removes its
    C++ QCanBusFrame by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 31 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QCanBusFrame is created at the first use, not by
    'QCanBusFrame(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCanBusFrame back gives a copy the ritual made for
    Python, in a new cute QCanBusFrame.
  """

  #  The enums Qt writes inside QCanBusFrame, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class FrameError(CuteFlags):
    """
    The flags enum 'QCanBusFrame::FrameError' of Qt, with the 12 names Qt
    gives in it. Qt names the type of its combinations
    'QCanBusFrame::FrameErrors'.
    """

    NoError = 0x0
    TransmissionTimeoutError = 0x1
    LostArbitrationError = 0x2
    ControllerError = 0x4
    ProtocolViolationError = 0x8
    TransceiverError = 0x10
    MissingAcknowledgmentError = 0x20
    BusOffError = 0x40
    BusError = 0x80
    ControllerRestartError = 0x100
    UnknownError = 0x200
    AnyError = 0x1fffffff

  FrameErrors = FrameError

  class FrameType(CuteNum):
    """
    The enum 'QCanBusFrame::FrameType' of Qt, with the 5 names Qt gives in
    it.
    """

    UnknownFrame = Kee[int](0)
    DataFrame = Kee[int](1)
    ErrorFrame = Kee[int](2)
    RemoteRequestFrame = Kee[int](3)
    InvalidFrame = Kee[int](4)

  class Version(CuteNum):
    """
    The enum 'QCanBusFrame::Version' of Qt, with the 3 names Qt gives in it.
    """

    Qt_5_8 = Kee[int](0)
    Qt_5_9 = Kee[int](1)
    Qt_5_10 = Kee[int](2)

  #  The classes Qt writes inside QCanBusFrame, each a class in here as in
  #  C++.

  class TimeStamp(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QCanBusFrame::TimeStamp: a plain Python object
    standing in front of one C++ QCanBusFrame::TimeStamp.

    C++ hands a QCanBusFrame::TimeStamp around as a copy, so every C++
    QCanBusFrame::TimeStamp behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QCanBusFrame::TimeStamp that has a ritual and that
    Python can call so far, 3 names in all: 'fromMicroSeconds', 'seconds',
    'microSeconds'. It can be made from Python, in 2 ways; see '__init__'.
    The data members of Qt's QCanBusFrame::TimeStamp that Python can read are
    attributes, 2 in all: 'secs', 'usecs'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QCanBusFrame::TimeStamp::~TimeStamp()': the destructor: Python
      removes its C++ QCanBusFrame::TimeStamp by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QCanBusFrame::TimeStamp is created at the first use, not by
      'QCanBusFrame::TimeStamp(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QCanBusFrame::TimeStamp back gives a copy the
      ritual made for Python, in a new cute QCanBusFrame::TimeStamp.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(int)
    def fromMicroSeconds(usec: int) -> QCanBusFrame.TimeStamp:
      """
      Calls Qt's 'TimeStamp QCanBusFrame::TimeStamp::fromMicroSeconds(qint64
      usec)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcanbusframe-timestamp.html#fromMicroSeconds

      Parameters
      ----------

      usec : int
        Passed on as it is.

      Returns
      -------

      QCanBusFrame.TimeStamp
        A new cute QCanBusFrame::TimeStamp around the copy Qt gave back.
        Python owns it.
      """
      #  TimeStamp QCanBusFrame::TimeStamp::fromMicroSeconds(qint64 usec)
      address = Rituals.callFrom(
          'QtSerialBus',
          'ritual_ZN12QCanBusFrame9TimeStamp16fromMicroSecondsEx',
          usec,
      )
      return QCanBusFrame.TimeStamp._cuteOwning(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QCanBusFrame::TimeStamp'

    #  What C++ makes a QCanBusFrame::TimeStamp of, unasked, where a
    #  QCanBusFrame::TimeStamp is taken: the one argument of each constructor
    #  Qt does not declare 'explicit'. A call given one of these where a
    #  QCanBusFrame::TimeStamp is taken makes one of it; see 'CuteSpace'.
    __implicit_from__ = ('int',)

    #  Qt's '~QCanBusFrame::TimeStamp()'. Naming it makes this a value class:
    #  Python owns every C++ QCanBusFrame::TimeStamp behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN12QCanBusFrame9TimeStampD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QCanBusFrame::TimeStamp, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    secs = Field()
    usecs = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @secs.GET
    def _getSecs(self) -> int:
      """
      Reads Qt's data member 'qint64 QCanBusFrame::TimeStamp::secs'.
      """
      #  reads the data member qint64 QCanBusFrame::TimeStamp::secs
      return self.uglySide.call('ritual_get_12QCanBusFrame9TimeStamp4secs')

    @usecs.GET
    def _getUsecs(self) -> int:
      """
      Reads Qt's data member 'qint64 QCanBusFrame::TimeStamp::usecs'.
      """
      #  reads the data member qint64 QCanBusFrame::TimeStamp::usecs
      return self.uglySide.call('ritual_get_12QCanBusFrame9TimeStamp5usecs')

    def seconds(self) -> int:
      """
      Calls Qt's 'qint64 QCanBusFrame::TimeStamp::seconds() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcanbusframe-timestamp.html#seconds
      """
      #  qint64 QCanBusFrame::TimeStamp::seconds() const
      return self.uglySide.call(
          'ritual_ZNK12QCanBusFrame9TimeStamp7secondsEv',
      )

    def microSeconds(self) -> int:
      """
      Calls Qt's 'qint64 QCanBusFrame::TimeStamp::microSeconds() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcanbusframe-timestamp.html#microSeconds
      """
      #  qint64 QCanBusFrame::TimeStamp::microSeconds() const
      return self.uglySide.call(
          'ritual_ZNK12QCanBusFrame9TimeStamp12microSecondsEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @secs.SET
    def _setSecs(self, value: int) -> None:
      """
      Writes Qt's data member 'qint64 QCanBusFrame::TimeStamp::secs'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('secs', value, int)
      #  writes the data member qint64 QCanBusFrame::TimeStamp::secs
      self.uglySide.call('ritual_set_12QCanBusFrame9TimeStamp4secs', value)

    @usecs.SET
    def _setUsecs(self, value: int) -> None:
      """
      Writes Qt's data member 'qint64 QCanBusFrame::TimeStamp::usecs'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('usecs', value, int)
      #  writes the data member qint64 QCanBusFrame::TimeStamp::usecs
      self.uglySide.call('ritual_set_12QCanBusFrame9TimeStamp5usecs', value)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TimeStamp:
      """
      Gives a new QCanBusFrame::TimeStamp made by Qt's copy constructor: a
      C++ QCanBusFrame::TimeStamp of its own, which Python owns, holding what
      this one holds.
      """
      return QCanBusFrame.TimeStamp(self)

    def __deepcopy__(self, memo: dict) -> TimeStamp:
      """As '__copy__': C++ copies a QCanBusFrame::TimeStamp whole."""
      return QCanBusFrame.TimeStamp(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    @overload(int)
    @overload(int, int)
    def __init__(self, s: int = 0, usec: int = 0) -> None:
      """
      Notes what was given, for Qt's
      'QCanBusFrame::TimeStamp::TimeStamp(qint64 s, qint64 usec)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcanbusframe-timestamp.html#TimeStamp

      Parameters
      ----------

      s : int
        Passed on as it is. May be left out, as in Qt: it is then 0.

      usec : int
        Passed on as it is. May be left out, as in Qt: it is then 0.
      """
      #  QCanBusFrame::TimeStamp::TimeStamp(qint64 s, qint64 usec)
      self._noteCreation(QCanBusFrame.TimeStamp, lambda: Rituals.callFrom(
          'QtSerialBus', 'ritual_ZN12QCanBusFrame9TimeStampC1Exx', s, usec,
      ))

    @overload(THIS)
    def __init__(self, other: QCanBusFrame.TimeStamp) -> None:
      """
      Notes what was given, for Qt's
      'QCanBusFrame::TimeStamp::TimeStamp(const QCanBusFrame::TimeStamp
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcanbusframe-timestamp.html#TimeStamp

      Parameters
      ----------

      other : QCanBusFrame.TimeStamp
        Passed on as a value: Qt reads the C++ QCanBusFrame::TimeStamp, which
        stays Python's own.
      """
      #  QCanBusFrame::TimeStamp::TimeStamp(const QCanBusFrame::TimeStamp
      #      &other)
      self._noteCreation(QCanBusFrame.TimeStamp, lambda: Rituals.callFrom(
          'QtSerialBus', 'ritual_ZN12QCanBusFrame9TimeStampC1ERKS0_',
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
  __qt_class__ = 'QCanBusFrame'

  #  Qt's '~QCanBusFrame()'. Naming it makes this a value class: Python owns
  #  every C++ QCanBusFrame behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QCanBusFrameD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCanBusFrame, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  canId = Field()
  format = Field()
  isExtendedFrame = Field()
  version = Field()
  isValidFrameId = Field()
  isFlexibleDataRate = Field()
  isBitrateSwitch = Field()
  isErrorStateIndicator = Field()
  isLocalEcho = Field()
  reserved0 = Field()
  load = Field()
  stamp = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @canId.GET
  def _getCanId(self) -> int:
    """
    Reads Qt's data member 'quint32 QCanBusFrame::canId'.
    """
    #  reads the data member quint32 QCanBusFrame::canId
    return self.uglySide.call('ritual_get_12QCanBusFrame5canId')

  @format.GET
  def _getFormat(self) -> int:
    """
    Reads Qt's data member 'quint8 QCanBusFrame::format'.
    """
    #  reads the data member quint8 QCanBusFrame::format
    return self.uglySide.call('ritual_get_12QCanBusFrame6format')

  @isExtendedFrame.GET
  def _getIsExtendedFrame(self) -> int:
    """
    Reads Qt's data member 'quint8 QCanBusFrame::isExtendedFrame'.
    """
    #  reads the data member quint8 QCanBusFrame::isExtendedFrame
    return self.uglySide.call('ritual_get_12QCanBusFrame15isExtendedFrame')

  @version.GET
  def _getVersion(self) -> int:
    """
    Reads Qt's data member 'quint8 QCanBusFrame::version'.
    """
    #  reads the data member quint8 QCanBusFrame::version
    return self.uglySide.call('ritual_get_12QCanBusFrame7version')

  @isValidFrameId.GET
  def _getIsValidFrameId(self) -> int:
    """
    Reads Qt's data member 'quint8 QCanBusFrame::isValidFrameId'.
    """
    #  reads the data member quint8 QCanBusFrame::isValidFrameId
    return self.uglySide.call('ritual_get_12QCanBusFrame14isValidFrameId')

  @isFlexibleDataRate.GET
  def _getIsFlexibleDataRate(self) -> int:
    """
    Reads Qt's data member 'quint8 QCanBusFrame::isFlexibleDataRate'.
    """
    #  reads the data member quint8 QCanBusFrame::isFlexibleDataRate
    return self.uglySide.call(
        'ritual_get_12QCanBusFrame18isFlexibleDataRate',
    )

  @isBitrateSwitch.GET
  def _getIsBitrateSwitch(self) -> int:
    """
    Reads Qt's data member 'quint8 QCanBusFrame::isBitrateSwitch'.
    """
    #  reads the data member quint8 QCanBusFrame::isBitrateSwitch
    return self.uglySide.call('ritual_get_12QCanBusFrame15isBitrateSwitch')

  @isErrorStateIndicator.GET
  def _getIsErrorStateIndicator(self) -> int:
    """
    Reads Qt's data member 'quint8 QCanBusFrame::isErrorStateIndicator'.
    """
    #  reads the data member quint8 QCanBusFrame::isErrorStateIndicator
    return self.uglySide.call(
        'ritual_get_12QCanBusFrame21isErrorStateIndicator',
    )

  @isLocalEcho.GET
  def _getIsLocalEcho(self) -> int:
    """
    Reads Qt's data member 'quint8 QCanBusFrame::isLocalEcho'.
    """
    #  reads the data member quint8 QCanBusFrame::isLocalEcho
    return self.uglySide.call('ritual_get_12QCanBusFrame11isLocalEcho')

  @reserved0.GET
  def _getReserved0(self) -> int:
    """
    Reads Qt's data member 'quint8 QCanBusFrame::reserved0'.
    """
    #  reads the data member quint8 QCanBusFrame::reserved0
    return self.uglySide.call('ritual_get_12QCanBusFrame9reserved0')

  @load.GET
  def _getLoad(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QCanBusFrame::load' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QCanBusFrame. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray QCanBusFrame::load
    address = self.uglySide.call('ritual_get_12QCanBusFrame4load')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @stamp.GET
  def _getStamp(self) -> TimeStamp:
    """
    Reads Qt's data member 'QCanBusFrame::TimeStamp QCanBusFrame::stamp' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QCanBusFrame. It keeps this object alive while it
    is held.
    """
    #  reads the data member TimeStamp QCanBusFrame::stamp
    address = self.uglySide.call('ritual_get_12QCanBusFrame5stamp')
    return QCanBusFrame.TimeStamp._cuteInside(address, self)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QCanBusFrame::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcanbusframe.html#isValid
    """
    #  bool QCanBusFrame::isValid() const
    return self.uglySide.call('ritual_ZNK12QCanBusFrame7isValidEv')

  def frameType(self) -> FrameType:
    """
    Calls Qt's 'FrameType QCanBusFrame::frameType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcanbusframe.html#frameType

    Returns
    -------

    FrameType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'FrameType(number)' gives.
    """
    #  FrameType QCanBusFrame::frameType() const
    return QCanBusFrame.FrameType(self.uglySide.call(
        'ritual_ZNK12QCanBusFrame9frameTypeEv',
    ))

  def hasExtendedFrameFormat(self) -> bool:
    """
    Calls Qt's 'bool QCanBusFrame::hasExtendedFrameFormat() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanbusframe.html#hasExtendedFrameFormat
    """
    #  bool QCanBusFrame::hasExtendedFrameFormat() const
    return self.uglySide.call(
        'ritual_ZNK12QCanBusFrame22hasExtendedFrameFormatEv',
    )

  def frameId(self) -> int:
    """
    Calls Qt's 'QCanBusFrame::FrameId QCanBusFrame::frameId() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcanbusframe.html#frameId
    """
    #  QCanBusFrame::FrameId QCanBusFrame::frameId() const
    return self.uglySide.call('ritual_ZNK12QCanBusFrame7frameIdEv')

  def payload(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QCanBusFrame::payload() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcanbusframe.html#payload

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QCanBusFrame::payload() const
    address = self.uglySide.call('ritual_ZNK12QCanBusFrame7payloadEv')
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def timeStamp(self) -> TimeStamp:
    """
    Calls Qt's 'TimeStamp QCanBusFrame::timeStamp() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcanbusframe.html#timeStamp

    Returns
    -------

    TimeStamp
      A new cute QCanBusFrame::TimeStamp around the copy Qt gave back. Python
      owns it.
    """
    #  TimeStamp QCanBusFrame::timeStamp() const
    address = self.uglySide.call('ritual_ZNK12QCanBusFrame9timeStampEv')
    return QCanBusFrame.TimeStamp._cuteOwning(address)

  def error(self) -> FrameErrors:
    """
    Calls Qt's 'FrameErrors QCanBusFrame::error() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcanbusframe.html#error

    Returns
    -------

    FrameErrors
      The value standing for the combination Qt gave back.
    """
    #  FrameErrors QCanBusFrame::error() const
    return QCanBusFrame.FrameErrors(self.uglySide.call(
        'ritual_ZNK12QCanBusFrame5errorEv',
    ))

  def toString(self) -> str:
    """
    Calls Qt's 'QString QCanBusFrame::toString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcanbusframe.html#toString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QCanBusFrame::toString() const
    return self.uglySide.call('ritual_ZNK12QCanBusFrame8toStringEv')

  def hasFlexibleDataRateFormat(self) -> bool:
    """
    Calls Qt's 'bool QCanBusFrame::hasFlexibleDataRateFormat() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanbusframe.html#hasFlexibleDataRateFormat
    """
    #  bool QCanBusFrame::hasFlexibleDataRateFormat() const
    return self.uglySide.call(
        'ritual_ZNK12QCanBusFrame25hasFlexibleDataRateFormatEv',
    )

  def hasBitrateSwitch(self) -> bool:
    """
    Calls Qt's 'bool QCanBusFrame::hasBitrateSwitch() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcanbusframe.html#hasBitrateSwitch
    """
    #  bool QCanBusFrame::hasBitrateSwitch() const
    return self.uglySide.call('ritual_ZNK12QCanBusFrame16hasBitrateSwitchEv')

  def hasErrorStateIndicator(self) -> bool:
    """
    Calls Qt's 'bool QCanBusFrame::hasErrorStateIndicator() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanbusframe.html#hasErrorStateIndicator
    """
    #  bool QCanBusFrame::hasErrorStateIndicator() const
    return self.uglySide.call(
        'ritual_ZNK12QCanBusFrame22hasErrorStateIndicatorEv',
    )

  def hasLocalEcho(self) -> bool:
    """
    Calls Qt's 'bool QCanBusFrame::hasLocalEcho() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcanbusframe.html#hasLocalEcho
    """
    #  bool QCanBusFrame::hasLocalEcho() const
    return self.uglySide.call('ritual_ZNK12QCanBusFrame12hasLocalEchoEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @canId.SET
  def _setCanId(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QCanBusFrame::canId'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('canId', value, int)
    #  writes the data member quint32 QCanBusFrame::canId
    self.uglySide.call('ritual_set_12QCanBusFrame5canId', value)

  @format.SET
  def _setFormat(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QCanBusFrame::format'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('format', value, int)
    #  writes the data member quint8 QCanBusFrame::format
    self.uglySide.call('ritual_set_12QCanBusFrame6format', value)

  @isExtendedFrame.SET
  def _setIsExtendedFrame(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QCanBusFrame::isExtendedFrame'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isExtendedFrame', value, int)
    #  writes the data member quint8 QCanBusFrame::isExtendedFrame
    self.uglySide.call('ritual_set_12QCanBusFrame15isExtendedFrame', value)

  @version.SET
  def _setVersion(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QCanBusFrame::version'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('version', value, int)
    #  writes the data member quint8 QCanBusFrame::version
    self.uglySide.call('ritual_set_12QCanBusFrame7version', value)

  @isValidFrameId.SET
  def _setIsValidFrameId(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QCanBusFrame::isValidFrameId'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isValidFrameId', value, int)
    #  writes the data member quint8 QCanBusFrame::isValidFrameId
    self.uglySide.call('ritual_set_12QCanBusFrame14isValidFrameId', value)

  @isFlexibleDataRate.SET
  def _setIsFlexibleDataRate(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QCanBusFrame::isFlexibleDataRate'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isFlexibleDataRate', value, int)
    #  writes the data member quint8 QCanBusFrame::isFlexibleDataRate
    self.uglySide.call(
        'ritual_set_12QCanBusFrame18isFlexibleDataRate', value,
    )

  @isBitrateSwitch.SET
  def _setIsBitrateSwitch(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QCanBusFrame::isBitrateSwitch'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isBitrateSwitch', value, int)
    #  writes the data member quint8 QCanBusFrame::isBitrateSwitch
    self.uglySide.call('ritual_set_12QCanBusFrame15isBitrateSwitch', value)

  @isErrorStateIndicator.SET
  def _setIsErrorStateIndicator(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QCanBusFrame::isErrorStateIndicator'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isErrorStateIndicator', value, int)
    #  writes the data member quint8 QCanBusFrame::isErrorStateIndicator
    self.uglySide.call(
        'ritual_set_12QCanBusFrame21isErrorStateIndicator', value,
    )

  @isLocalEcho.SET
  def _setIsLocalEcho(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QCanBusFrame::isLocalEcho'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isLocalEcho', value, int)
    #  writes the data member quint8 QCanBusFrame::isLocalEcho
    self.uglySide.call('ritual_set_12QCanBusFrame11isLocalEcho', value)

  @reserved0.SET
  def _setReserved0(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QCanBusFrame::reserved0'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('reserved0', value, int)
    #  writes the data member quint8 QCanBusFrame::reserved0
    self.uglySide.call('ritual_set_12QCanBusFrame9reserved0', value)

  @load.SET
  def _setLoad(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QCanBusFrame::load'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('load', value, QByteArray)
    #  writes the data member QByteArray QCanBusFrame::load
    self.uglySide.call(
        'ritual_set_12QCanBusFrame4load', self._valueOf(value),
    )

  @stamp.SET
  def _setStamp(self, value: TimeStamp) -> None:
    """
    Writes Qt's data member 'QCanBusFrame::TimeStamp QCanBusFrame::stamp'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QCanBusFrame.TimeStamp):
      raise TypeException('stamp', value, QCanBusFrame.TimeStamp)
    #  writes the data member TimeStamp QCanBusFrame::stamp
    self.uglySide.call(
        'ritual_set_12QCanBusFrame5stamp', self._valueOf(value),
    )

  @overload(FrameType)
  def setFrameType(self, newFormat: FrameType) -> None:
    """
    Calls Qt's 'void QCanBusFrame::setFrameType(FrameType newFormat)'.

    Qt's own words: https://doc.qt.io/qt-6/qcanbusframe.html#setFrameType

    Parameters
    ----------

    newFormat : FrameType
      Passed on as its number.
    """
    #  void QCanBusFrame::setFrameType(FrameType newFormat)
    self.uglySide.call(
        'ritual_ZN12QCanBusFrame12setFrameTypeENS_9FrameTypeE',
        newFormat.value,
    )

  @overload(bool)
  def setExtendedFrameFormat(self, isExtended: bool) -> None:
    """
    Calls Qt's 'void QCanBusFrame::setExtendedFrameFormat(bool isExtended)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanbusframe.html#setExtendedFrameFormat

    Parameters
    ----------

    isExtended : bool
      Passed on as it is.
    """
    #  void QCanBusFrame::setExtendedFrameFormat(bool isExtended)
    self.uglySide.call(
        'ritual_ZN12QCanBusFrame22setExtendedFrameFormatEb', isExtended,
    )

  @overload(int)
  def setFrameId(self, newFrameId: int) -> None:
    """
    Calls Qt's 'void QCanBusFrame::setFrameId(QCanBusFrame::FrameId
    newFrameId)'.

    Qt's own words: https://doc.qt.io/qt-6/qcanbusframe.html#setFrameId

    Parameters
    ----------

    newFrameId : int
      Passed on as it is.
    """
    #  void QCanBusFrame::setFrameId(QCanBusFrame::FrameId newFrameId)
    self.uglySide.call('ritual_ZN12QCanBusFrame10setFrameIdEj', newFrameId)

  @overload(QByteArray)
  def setPayload(self, data: QByteArray) -> None:
    """
    Calls Qt's 'void QCanBusFrame::setPayload(const QByteArray &data)'.

    Qt's own words: https://doc.qt.io/qt-6/qcanbusframe.html#setPayload

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QCanBusFrame::setPayload(const QByteArray &data)
    self.uglySide.call(
        'ritual_ZN12QCanBusFrame10setPayloadERK10QByteArray',
        self._valueOf(data),
    )

  @overload(TimeStamp)
  def setTimeStamp(self, ts: TimeStamp) -> None:
    """
    Calls Qt's 'void QCanBusFrame::setTimeStamp(TimeStamp ts)'.

    Qt's own words: https://doc.qt.io/qt-6/qcanbusframe.html#setTimeStamp

    Parameters
    ----------

    ts : TimeStamp
      Passed on as a value: Qt reads the C++ QCanBusFrame::TimeStamp, which
      stays Python's own.
    """
    #  void QCanBusFrame::setTimeStamp(TimeStamp ts)
    self.uglySide.call(
        'ritual_ZN12QCanBusFrame12setTimeStampENS_9TimeStampE',
        self._valueOf(ts),
    )

  @overload(FrameErrors)
  def setError(self, e: FrameErrors) -> None:
    """
    Calls Qt's 'void QCanBusFrame::setError(FrameErrors e)'.

    Qt's own words: https://doc.qt.io/qt-6/qcanbusframe.html#setError

    Parameters
    ----------

    e : FrameErrors
      Passed on as its number.
    """
    #  void QCanBusFrame::setError(FrameErrors e)
    self.uglySide.call(
        'ritual_ZN12QCanBusFrame8setErrorE6QFlagsINS_10FrameErrorEE',
        e.value,
    )

  @overload(bool)
  def setFlexibleDataRateFormat(self, isFlexibleData: bool) -> None:
    """
    Calls Qt's 'void QCanBusFrame::setFlexibleDataRateFormat(bool
    isFlexibleData)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanbusframe.html#setFlexibleDataRateFormat

    Parameters
    ----------

    isFlexibleData : bool
      Passed on as it is.
    """
    #  void QCanBusFrame::setFlexibleDataRateFormat(bool isFlexibleData)
    self.uglySide.call(
        'ritual_ZN12QCanBusFrame25setFlexibleDataRateFormatEb',
        isFlexibleData,
    )

  @overload(bool)
  def setBitrateSwitch(self, bitrateSwitch: bool) -> None:
    """
    Calls Qt's 'void QCanBusFrame::setBitrateSwitch(bool bitrateSwitch)'.

    Qt's own words: https://doc.qt.io/qt-6/qcanbusframe.html#setBitrateSwitch

    Parameters
    ----------

    bitrateSwitch : bool
      Passed on as it is.
    """
    #  void QCanBusFrame::setBitrateSwitch(bool bitrateSwitch)
    self.uglySide.call(
        'ritual_ZN12QCanBusFrame16setBitrateSwitchEb', bitrateSwitch,
    )

  @overload(bool)
  def setErrorStateIndicator(self, errorStateIndicator: bool) -> None:
    """
    Calls Qt's 'void QCanBusFrame::setErrorStateIndicator(bool
    errorStateIndicator)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanbusframe.html#setErrorStateIndicator

    Parameters
    ----------

    errorStateIndicator : bool
      Passed on as it is.
    """
    #  void QCanBusFrame::setErrorStateIndicator(bool errorStateIndicator)
    self.uglySide.call(
        'ritual_ZN12QCanBusFrame22setErrorStateIndicatorEb',
        errorStateIndicator,
    )

  @overload(bool)
  def setLocalEcho(self, localEcho: bool) -> None:
    """
    Calls Qt's 'void QCanBusFrame::setLocalEcho(bool localEcho)'.

    Qt's own words: https://doc.qt.io/qt-6/qcanbusframe.html#setLocalEcho

    Parameters
    ----------

    localEcho : bool
      Passed on as it is.
    """
    #  void QCanBusFrame::setLocalEcho(bool localEcho)
    self.uglySide.call('ritual_ZN12QCanBusFrame12setLocalEchoEb', localEcho)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCanBusFrame:
    """
    Gives a new QCanBusFrame made by Qt's copy constructor: a C++
    QCanBusFrame of its own, which Python owns, holding what this one holds.
    """
    return QCanBusFrame(self)

  def __deepcopy__(self, memo: dict) -> QCanBusFrame:
    """As '__copy__': C++ copies a QCanBusFrame whole."""
    return QCanBusFrame(self)

  @overload(QDataStream)
  def __rlshift__(self, dbg: QDataStream) -> Optional[QDataStream]:
    """
    Calls Qt's 'QDataStream &operator<<(QDataStream &a0, const QCanBusFrame
    &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qcanbusframe.html#operator<<

    Parameters
    ----------

    dbg : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QDataStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDataStream &operator<<(QDataStream &a0, const QCanBusFrame &a1)
    address = Rituals.callFrom(
        'QtSerialBus', 'ritual_ZlsR11QDataStreamRK12QCanBusFrame',
        CuteMixin._addressOf(dbg), CuteMixin._valueOf(self),
    )
    from ..QtCore import QDataStream
    return QDataStream._cuteAt(address)

  @overload.fallback
  def __rlshift__(self, *args: object) -> object:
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
  @overload(FrameType)
  def __init__(self, type: FrameType = FrameType.DataFrame) -> None:
    """
    Notes what was given, for Qt's 'QCanBusFrame::QCanBusFrame(FrameType
    type)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcanbusframe.html#QCanBusFrame

    Parameters
    ----------

    type : FrameType
      Passed on as its number. May be left out, as in Qt: it is then
      FrameType.DataFrame.
    """
    #  QCanBusFrame::QCanBusFrame(FrameType type)
    self._noteCreation(QCanBusFrame, lambda: Rituals.callFrom(
        'QtSerialBus', 'ritual_ZN12QCanBusFrameC1ENS_9FrameTypeE',
        type.value,
    ))

  @overload(int, QByteArray)
  def __init__(self, identifier: int, data: QByteArray) -> None:
    """
    Notes what was given, for Qt's
    'QCanBusFrame::QCanBusFrame(QCanBusFrame::FrameId identifier, const
    QByteArray &data)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcanbusframe.html#QCanBusFrame

    Parameters
    ----------

    identifier : int
      Passed on as it is.

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  QCanBusFrame::QCanBusFrame(QCanBusFrame::FrameId identifier, const
    #      QByteArray &data)
    self._noteCreation(QCanBusFrame, lambda: Rituals.callFrom(
        'QtSerialBus', 'ritual_ZN12QCanBusFrameC1EjRK10QByteArray',
        identifier, self._valueOf(data),
    ))

  @overload(THIS)
  def __init__(self, other: QCanBusFrame) -> None:
    """
    Notes what was given, for Qt's 'QCanBusFrame::QCanBusFrame(const
    QCanBusFrame &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcanbusframe.html#QCanBusFrame

    Parameters
    ----------

    other : QCanBusFrame
      Passed on as a value: Qt reads the C++ QCanBusFrame, which stays
      Python's own.
    """
    #  QCanBusFrame::QCanBusFrame(const QCanBusFrame &other)
    self._noteCreation(QCanBusFrame, lambda: Rituals.callFrom(
        'QtSerialBus', 'ritual_ZN12QCanBusFrameC1ERKS_',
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


#  Qt's 'QList<QCanBusFrame>': the list of QCanBusFrame, which
#  'QList[QCanBusFrame]' gives. It is made here, so that there is one as soon
#  as there can be a QCanBusFrame.
QList.createSpecialization(
    QCanBusFrame, 'value',
    make='ritual_list_make_QCanBusFrame',
    add='ritual_list_add_QCanBusFrame',
    size='ritual_list_size_QCanBusFrame',
    at='ritual_list_at_QCanBusFrame',
    drop='ritual_list_drop_QCanBusFrame',
)
