"""
QTimeZone binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qtimezone.h, Qt 6.12.0. Changes made here are lost, save
#  '_createOffsetDataList', 'transitions', written by hand on 2026-12-07 and
#  kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import Qt, QList, QLocale

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QByteArray, QByteArrayView, QDataStream, QDateTime, QDebug
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QByteArrayView = WAIT['QByteArrayView']
  QDataStream = WAIT['QDataStream']
  QDateTime = WAIT['QDateTime']
  QDebug = WAIT['QDebug']


class QTimeZone(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTimeZone: a plain Python object standing in front of
  one C++ QTimeZone.

  C++ hands a QTimeZone around as a copy, so every C++ QTimeZone behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QTimeZone that has a ritual and that Python can call
  so far, 36 names in all: 'swap', 'isValid', 'fromDurationAheadOfUtc',
  'fromSecondsAheadOfUtc', 'timeSpec', 'fixedSecondsAheadOfUtc',
  'isUtcOrFixedOffset', 'asBackendZone', 'hasAlternativeName', 'id',
  'territory', 'country', 'comment', 'displayName', 'abbreviation',
  'offsetFromUtc', 'standardTimeOffset', 'daylightTimeOffset',
  'hasDaylightTime', 'isDaylightTime', 'offsetData', 'hasTransitions',
  'nextTransition', 'previousTransition', 'systemTimeZoneId',
  'systemTimeZone', 'utc', 'isTimeZoneIdAvailable', 'availableTimeZoneIds',
  'ianaIdToWindowsId', 'windowsIdToDefaultIanaId', 'windowsIdToIanaIds',
  '__eq__', '__ne__', '__rlshift__', 'transitions'. It can be made from
  Python, in 6 ways; see '__init__'. The data members of Qt's QTimeZone that
  Python can read are attributes, 1 in all: 'd'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTimeZone::QTimeZone(const QByteArray &zoneId, int offsetSeconds,
    const QString &name, const QString &abbreviation, QLocale::Territory
    territory, const QString &comment)': takes a type Python has no way to
    hand over yet.
  - Qt's 'QTimeZone::QTimeZone(QTimeZone &&other)': takes a type Python has
    no way to hand over yet.
  - Qt's 'QTimeZone::~QTimeZone()': the destructor: Python removes its C++
    QTimeZone by it, and has no other use for it.
  - Qt's 'QTimeZone &QTimeZone::operator=(const QTimeZone &other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QTimeZone &QTimeZone::operator=(QTimeZone &&other)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'QList<QByteArray>
    QTimeZone::availableTimeZoneIds(QLocale::Territory territory)': takes a
    type Python has no way to hand over yet.
  - Qt's 'QByteArray QTimeZone::windowsIdToDefaultIanaId(const QByteArray
    &windowsId, QLocale::Territory territory)': takes a type Python has no
    way to hand over yet.
  - Qt's 'QList<QByteArray> QTimeZone::windowsIdToIanaIds(const QByteArray
    &windowsId, QLocale::Territory territory)': takes a type Python has no
    way to hand over yet.
  - Qt's 'QTimeZone::QTimeZone(QTimeZonePrivate &dd)': names
    'QTimeZonePrivate', which has no cute class yet.

  What has no ritual
  ------------------

  1 of the 56 functions Qt declares: 1 forbidden.

  What to expect
  --------------

  - The C++ QTimeZone is created at the first use, not by 'QTimeZone(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTimeZone back gives a copy the ritual made for
    Python, in a new cute QTimeZone.
  - Qt's 'transitions' is written by hand: Qt's 'OffsetDataList' is the
    cute 'QList[QTimeZone.OffsetData]', on rituals of that list written by
    hand in this class's ritual file; see '_createOffsetDataList'.
  """

  #  The enums Qt writes inside QTimeZone, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class Initialization(CuteNum):
    """
    The enum 'QTimeZone::Initialization' of Qt, with the 2 names Qt gives in
    it.
    """

    LocalTime = Kee[int](0)
    UTC = Kee[int](1)

  class NameType(CuteNum):
    """
    The enum 'QTimeZone::NameType' of Qt, with the 4 names Qt gives in it.
    """

    DefaultName = Kee[int](0)
    LongName = Kee[int](1)
    ShortName = Kee[int](2)
    OffsetName = Kee[int](3)

  class TimeType(CuteNum):
    """
    The enum 'QTimeZone::TimeType' of Qt, with the 3 names Qt gives in it.
    """

    StandardTime = Kee[int](0)
    DaylightTime = Kee[int](1)
    GenericTime = Kee[int](2)

  #  The classes Qt writes inside QTimeZone, each a class in here as in C++.

  class Data(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QTimeZone::Data: a plain Python object standing in
    front of one C++ QTimeZone::Data.

    What exists
    -----------

    Every function of Qt's QTimeZone::Data that has a ritual and that Python
    can call so far, 2 names in all: 'swap', 'isShort'. It can be made from
    Python, in 1 way; see '__init__'. The data members of Qt's
    QTimeZone::Data that Python can read are attributes, 1 in all: 'd'; see
    the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QTimeZone::Data::Data(ShortData sd)': names
      'QTimeZone::ShortData', which stands beside this class inside
      'QTimeZone' and cannot be named from here.
    - Qt's 'QTimeZone::Data::Data(Data &&other)': takes a type Python has no
      way to hand over yet.
    - Qt's 'Data &QTimeZone::Data::operator=(Data &&other)': assignment:
      Python binds a name and has no operator for it.
    - Qt's 'const QTimeZonePrivate *QTimeZone::Data::operator->() const': an
      operator Python has no name for.
    - Qt's 'QTimeZonePrivate *QTimeZone::Data::operator->()': an operator
      Python has no name for.
    - Qt's 'writes the data member QTimeZonePrivate * QTimeZone::Data::d': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'reads the data member ShortData QTimeZone::Data::s': names
      'QTimeZone::ShortData', which stands beside this class inside
      'QTimeZone' and cannot be named from here.

    What has no ritual
    ------------------

    6 of the 14 functions Qt declares: 5 Qt's library has no name for it, and
    its code in Qt's source does not compile apart from its file; 1 a
    template.

    What to expect
    --------------

    - The C++ QTimeZone::Data is created at the first use, not by
      'QTimeZone::Data(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QTimeZone::Data.
    - Each name of Qt's QTimeZone::Data that has no cute function yet,
      'serialize', holds a function that raises 'NotImplementedError', and
      its docstring says why.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QTimeZone::Data'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QTimeZone::Data, each read and written by
    #  rituals of its own. A member that is a value of a class is read in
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
      Reads Qt's data member 'QTimeZonePrivate * QTimeZone::Data::d'.
      """
      #  reads the data member QTimeZonePrivate * QTimeZone::Data::d
      return self.uglySide.call('ritual_get_9QTimeZone4Data1d')

    def isShort(self) -> bool:
      """
      Calls Qt's 'bool QTimeZone::Data::isShort() const'.

      Qt's own words: https://doc.qt.io/qt-6/qtimezone-data.html#isShort
      """
      #  bool QTimeZone::Data::isShort() const
      return self.uglySide.call('ritual_ZNK9QTimeZone4Data7isShortEv')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QTimeZone::Data::Data()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qtimezone-data.html#Data
      """
      #  QTimeZone::Data::Data()
      self._noteCreation(QTimeZone.Data, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN9QTimeZone4DataC1Ev',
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

    @overload(THIS)
    def swap(self, other: QTimeZone.Data) -> None:
      """
      Calls Qt's 'void QTimeZone::Data::swap(Data &other)'.

      Qt's own words: https://doc.qt.io/qt-6/qtimezone-data.html#swap

      Parameters
      ----------

      other : QTimeZone.Data
        Passed on as the address of its C++ object, which Qt reads and may
        change: the change is seen in the object.
      """
      #  void QTimeZone::Data::swap(Data &other)
      self.uglySide.call(
          'ritual_ZN9QTimeZone4Data4swapERS0_', self._addressOf(other),
      )

    @staticmethod
    def serialize(*__, **_) -> Never:
      """
      Qt's 'QTimeZone::Data::serialize': a template: a pattern and no single
      function.
      """
      raise NotImplementedError(
          "'QTimeZone.Data.serialize' has no cute function yet. Qt's "
          "'QTimeZone::Data::serialize': a template: a pattern and no "
          "single function.")

  class OffsetData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QTimeZone::OffsetData: a plain Python object
    standing in front of one C++ QTimeZone::OffsetData.

    C++ hands a QTimeZone::OffsetData around as a copy, so every C++
    QTimeZone::OffsetData behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QTimeZone::OffsetData yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QTimeZone::OffsetData that Python can read are attributes, 5 in all:
    'abbreviation', 'atUtc', 'offsetFromUtc', 'standardTimeOffset',
    'daylightTimeOffset'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QTimeZone::OffsetData::~OffsetData()': the destructor: Python
      removes its C++ QTimeZone::OffsetData by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QTimeZone::OffsetData is created at the first use, not by
      'QTimeZone::OffsetData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QTimeZone::OffsetData back gives a copy the ritual
      made for Python, in a new cute QTimeZone::OffsetData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QTimeZone::OffsetData'

    #  Qt's '~QTimeZone::OffsetData()'. Naming it makes this a value class:
    #  Python owns every C++ QTimeZone::OffsetData behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN9QTimeZone10OffsetDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QTimeZone::OffsetData, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    abbreviation = Field()
    atUtc = Field()
    offsetFromUtc = Field()
    standardTimeOffset = Field()
    daylightTimeOffset = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @abbreviation.GET
    def _getAbbreviation(self) -> str:
      """
      Reads Qt's data member 'QString QTimeZone::OffsetData::abbreviation'.
      """
      #  reads the data member QString QTimeZone::OffsetData::abbreviation
      return self.uglySide.call(
          'ritual_get_9QTimeZone10OffsetData12abbreviation',
      )

    @atUtc.GET
    def _getAtUtc(self) -> QDateTime:
      """
      Reads Qt's data member 'QDateTime QTimeZone::OffsetData::atUtc' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QTimeZone::OffsetData. It keeps this object
      alive while it is held.
      """
      #  reads the data member QDateTime QTimeZone::OffsetData::atUtc
      address = self.uglySide.call('ritual_get_9QTimeZone10OffsetData5atUtc')
      from . import QDateTime
      return QDateTime._cuteInside(address, self)

    @offsetFromUtc.GET
    def _getOffsetFromUtc(self) -> int:
      """
      Reads Qt's data member 'int QTimeZone::OffsetData::offsetFromUtc'.
      """
      #  reads the data member int QTimeZone::OffsetData::offsetFromUtc
      return self.uglySide.call(
          'ritual_get_9QTimeZone10OffsetData13offsetFromUtc',
      )

    @standardTimeOffset.GET
    def _getStandardTimeOffset(self) -> int:
      """
      Reads Qt's data member 'int QTimeZone::OffsetData::standardTimeOffset'.
      """
      #  reads the data member int QTimeZone::OffsetData::standardTimeOffset
      return self.uglySide.call(
          'ritual_get_9QTimeZone10OffsetData18standardTimeOffset',
      )

    @daylightTimeOffset.GET
    def _getDaylightTimeOffset(self) -> int:
      """
      Reads Qt's data member 'int QTimeZone::OffsetData::daylightTimeOffset'.
      """
      #  reads the data member int QTimeZone::OffsetData::daylightTimeOffset
      return self.uglySide.call(
          'ritual_get_9QTimeZone10OffsetData18daylightTimeOffset',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @abbreviation.SET
    def _setAbbreviation(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QTimeZone::OffsetData::abbreviation'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('abbreviation', value, str)
      #  writes the data member QString QTimeZone::OffsetData::abbreviation
      self.uglySide.call(
          'ritual_set_9QTimeZone10OffsetData12abbreviation', value,
      )

    @atUtc.SET
    def _setAtUtc(self, value: QDateTime) -> None:
      """
      Writes Qt's data member 'QDateTime QTimeZone::OffsetData::atUtc'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QDateTime
      if not isinstance(value, QDateTime):
        raise TypeException('atUtc', value, QDateTime)
      #  writes the data member QDateTime QTimeZone::OffsetData::atUtc
      self.uglySide.call(
          'ritual_set_9QTimeZone10OffsetData5atUtc', self._valueOf(value),
      )

    @offsetFromUtc.SET
    def _setOffsetFromUtc(self, value: int) -> None:
      """
      Writes Qt's data member 'int QTimeZone::OffsetData::offsetFromUtc'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('offsetFromUtc', value, int)
      #  writes the data member int QTimeZone::OffsetData::offsetFromUtc
      self.uglySide.call(
          'ritual_set_9QTimeZone10OffsetData13offsetFromUtc', value,
      )

    @standardTimeOffset.SET
    def _setStandardTimeOffset(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QTimeZone::OffsetData::standardTimeOffset'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('standardTimeOffset', value, int)
      #  writes the data member int QTimeZone::OffsetData::standardTimeOffset
      self.uglySide.call(
          'ritual_set_9QTimeZone10OffsetData18standardTimeOffset', value,
      )

    @daylightTimeOffset.SET
    def _setDaylightTimeOffset(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QTimeZone::OffsetData::daylightTimeOffset'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('daylightTimeOffset', value, int)
      #  writes the data member int QTimeZone::OffsetData::daylightTimeOffset
      self.uglySide.call(
          'ritual_set_9QTimeZone10OffsetData18daylightTimeOffset', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> OffsetData:
      """
      Gives a new QTimeZone::OffsetData made by Qt's copy constructor: a C++
      QTimeZone::OffsetData of its own, which Python owns, holding what this
      one holds.
      """
      return QTimeZone.OffsetData(self)

    def __deepcopy__(self, memo: dict) -> OffsetData:
      """As '__copy__': C++ copies a QTimeZone::OffsetData whole."""
      return QTimeZone.OffsetData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QTimeZone::OffsetData::OffsetData()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtimezone-offsetdata.html#OffsetData
      """
      #  QTimeZone::OffsetData::OffsetData()
      self._noteCreation(QTimeZone.OffsetData, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN9QTimeZone10OffsetDataC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QTimeZone.OffsetData) -> None:
      """
      Notes what was given, for Qt's 'QTimeZone::OffsetData::OffsetData(const
      QTimeZone::OffsetData &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtimezone-offsetdata.html#OffsetData

      Parameters
      ----------

      other : QTimeZone.OffsetData
        Passed on as a value: Qt reads the C++ QTimeZone::OffsetData, which
        stays Python's own.
      """
      #  QTimeZone::OffsetData::OffsetData(const QTimeZone::OffsetData
      #      &other)
      self._noteCreation(QTimeZone.OffsetData, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN9QTimeZone10OffsetDataC1ERKS0_',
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

  class ShortData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QTimeZone::ShortData: a plain Python object
    standing in front of one C++ QTimeZone::ShortData.

    C++ hands a QTimeZone::ShortData around as a copy, so every C++
    QTimeZone::ShortData behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QTimeZone::ShortData that has a ritual and that
    Python can call so far, 2 names in all: '__eq__', 'spec'. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QTimeZone::ShortData that Python can read are attributes, 2 in all:
    'mode', 'offset'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QTimeZone::ShortData::~ShortData()': the destructor: Python
      removes its C++ QTimeZone::ShortData by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QTimeZone::ShortData is created at the first use, not by
      'QTimeZone::ShortData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QTimeZone::ShortData back gives a copy the ritual
      made for Python, in a new cute QTimeZone::ShortData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QTimeZone::ShortData'

    #  What C++ makes a QTimeZone::ShortData of, unasked, where a
    #  QTimeZone::ShortData is taken: the one argument of each constructor Qt
    #  does not declare 'explicit'. A call given one of these where a
    #  QTimeZone::ShortData is taken makes one of it; see 'CuteSpace'.
    __implicit_from__ = ('Qt.TimeSpec',)

    #  Qt's '~QTimeZone::ShortData()'. Naming it makes this a value class:
    #  Python owns every C++ QTimeZone::ShortData behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN9QTimeZone9ShortDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QTimeZone::ShortData, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    mode = Field()
    offset = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @mode.GET
    def _getMode(self) -> int:
      """
      Reads Qt's data member 'quintptr QTimeZone::ShortData::mode'.
      """
      #  reads the data member quintptr QTimeZone::ShortData::mode
      return self.uglySide.call('ritual_get_9QTimeZone9ShortData4mode')

    @offset.GET
    def _getOffset(self) -> int:
      """
      Reads Qt's data member 'qintptr QTimeZone::ShortData::offset'.
      """
      #  reads the data member qintptr QTimeZone::ShortData::offset
      return self.uglySide.call('ritual_get_9QTimeZone9ShortData6offset')

    def spec(self) -> Qt.TimeSpec:
      """
      Calls Qt's 'Qt::TimeSpec QTimeZone::ShortData::spec() const'.

      Qt's own words: https://doc.qt.io/qt-6/qtimezone-shortdata.html#spec

      Returns
      -------

      Qt.TimeSpec
        The member standing for the number Qt gave back. For a number Qt
        gives no name it is the member without a name that
        'Qt.TimeSpec(number)' gives.
      """
      #  Qt::TimeSpec QTimeZone::ShortData::spec() const
      return Qt.TimeSpec(self.uglySide.call(
          'ritual_ZNK9QTimeZone9ShortData4specEv',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @mode.SET
    def _setMode(self, value: int) -> None:
      """
      Writes Qt's data member 'quintptr QTimeZone::ShortData::mode'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('mode', value, int)
      #  writes the data member quintptr QTimeZone::ShortData::mode
      self.uglySide.call('ritual_set_9QTimeZone9ShortData4mode', value)

    @offset.SET
    def _setOffset(self, value: int) -> None:
      """
      Writes Qt's data member 'qintptr QTimeZone::ShortData::offset'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('offset', value, int)
      #  writes the data member qintptr QTimeZone::ShortData::offset
      self.uglySide.call('ritual_set_9QTimeZone9ShortData6offset', value)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ShortData:
      """
      Gives a new QTimeZone::ShortData made by Qt's copy constructor: a C++
      QTimeZone::ShortData of its own, which Python owns, holding what this
      one holds.
      """
      return QTimeZone.ShortData(self)

    def __deepcopy__(self, memo: dict) -> ShortData:
      """As '__copy__': C++ copies a QTimeZone::ShortData whole."""
      return QTimeZone.ShortData(self)

    @overload(THIS)
    def __eq__(self, rhs: QTimeZone.ShortData) -> bool:
      """
      Calls Qt's 'bool operator==(ShortData lhs, ShortData rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qtimezone-shortdata.html#operator==

      Parameters
      ----------

      rhs : QTimeZone.ShortData
        Passed on as a value: Qt reads the C++ QTimeZone::ShortData, which
        stays Python's own.
      """
      #  bool operator==(ShortData lhs, ShortData rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZeqN9QTimeZone9ShortDataES0_',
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

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(Qt.TimeSpec)
    @overload(Qt.TimeSpec, int)
    def __init__(self, spec: Qt.TimeSpec, secondsAhead: int = 0) -> None:
      """
      Notes what was given, for Qt's
      'QTimeZone::ShortData::ShortData(Qt::TimeSpec spec, int secondsAhead)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtimezone-shortdata.html#ShortData

      Parameters
      ----------

      spec : Qt.TimeSpec
        Passed on as its number.

      secondsAhead : int
        Passed on as it is. May be left out, as in Qt: it is then 0.
      """
      #  QTimeZone::ShortData::ShortData(Qt::TimeSpec spec, int secondsAhead)
      self._noteCreation(QTimeZone.ShortData, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN9QTimeZone9ShortDataC1EN2Qt8TimeSpecEi',
          spec.value, secondsAhead,
      ))

    @overload(THIS)
    def __init__(self, other: QTimeZone.ShortData) -> None:
      """
      Notes what was given, for Qt's 'QTimeZone::ShortData::ShortData(const
      QTimeZone::ShortData &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtimezone-shortdata.html#ShortData

      Parameters
      ----------

      other : QTimeZone.ShortData
        Passed on as a value: Qt reads the C++ QTimeZone::ShortData, which
        stays Python's own.
      """
      #  QTimeZone::ShortData::ShortData(const QTimeZone::ShortData &other)
      self._noteCreation(QTimeZone.ShortData, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN9QTimeZone9ShortDataC1ERKS0_',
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

  @staticmethod
  @overload(int)
  def fromDurationAheadOfUtc(offset: int) -> QTimeZone:
    """
    Calls Qt's 'QTimeZone
    QTimeZone::fromDurationAheadOfUtc(std::chrono::seconds offset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtimezone.html#fromDurationAheadOfUtc

    Parameters
    ----------

    offset : int
      A span of time, as the number of its steps, each step as long as Qt's
      'std::chrono::seconds' says. Passed on as it is.

    Returns
    -------

    QTimeZone
      A new cute QTimeZone around the copy Qt gave back. Python owns it.
    """
    #  QTimeZone QTimeZone::fromDurationAheadOfUtc(std::chrono::seconds
    #      offset)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN9QTimeZone22fromDurationAheadOfUtcENSt6chrono8durationIlS'
        't5ratioILl1ELl1EEEE',
        offset,
    )
    return QTimeZone._cuteOwning(address)

  @staticmethod
  @overload(int)
  def fromSecondsAheadOfUtc(offset: int) -> QTimeZone:
    """
    Calls Qt's 'QTimeZone QTimeZone::fromSecondsAheadOfUtc(int offset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtimezone.html#fromSecondsAheadOfUtc

    Parameters
    ----------

    offset : int
      Passed on as it is.

    Returns
    -------

    QTimeZone
      A new cute QTimeZone around the copy Qt gave back. Python owns it.
    """
    #  QTimeZone QTimeZone::fromSecondsAheadOfUtc(int offset)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN9QTimeZone21fromSecondsAheadOfUtcEi', offset,
    )
    return QTimeZone._cuteOwning(address)

  @staticmethod
  @overload(Qt.TimeSpec)
  def isUtcOrFixedOffset(spec: Qt.TimeSpec) -> bool:
    """
    Calls Qt's 'bool QTimeZone::isUtcOrFixedOffset(Qt::TimeSpec spec)'.

    Qt's own words: https://doc.qt.io/qt-6/qtimezone.html#isUtcOrFixedOffset

    Parameters
    ----------

    spec : Qt.TimeSpec
      Passed on as its number.
    """
    #  bool QTimeZone::isUtcOrFixedOffset(Qt::TimeSpec spec)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QTimeZone18isUtcOrFixedOffsetEN2Qt8TimeSpecE',
        spec.value,
    )

  @overload()
  def isUtcOrFixedOffset(self) -> bool:
    """
    Calls Qt's 'bool QTimeZone::isUtcOrFixedOffset() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtimezone.html#isUtcOrFixedOffset
    """
    #  bool QTimeZone::isUtcOrFixedOffset() const
    return self.uglySide.call('ritual_ZNK9QTimeZone18isUtcOrFixedOffsetEv')

  @overload(Qt.TimeSpec)
  def isUtcOrFixedOffset(self, *args: object, **kwargs: object) -> bool:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QTimeZone.isUtcOrFixedOffset(...)',
    which calls Qt's 'static bool QTimeZone::isUtcOrFixedOffset(Qt::TimeSpec
    spec)'.
    """
    return QTimeZone.isUtcOrFixedOffset(*args, **kwargs)

  @staticmethod
  def systemTimeZoneId() -> QByteArray:
    """
    Calls Qt's 'QByteArray QTimeZone::systemTimeZoneId()'.

    Qt's own words: https://doc.qt.io/qt-6/qtimezone.html#systemTimeZoneId

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QTimeZone::systemTimeZoneId()
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN9QTimeZone16systemTimeZoneIdEv',
    )
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  @staticmethod
  def systemTimeZone() -> QTimeZone:
    """
    Calls Qt's 'QTimeZone QTimeZone::systemTimeZone()'.

    Qt's own words: https://doc.qt.io/qt-6/qtimezone.html#systemTimeZone

    Returns
    -------

    QTimeZone
      A new cute QTimeZone around the copy Qt gave back. Python owns it.
    """
    #  QTimeZone QTimeZone::systemTimeZone()
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN9QTimeZone14systemTimeZoneEv',
    )
    return QTimeZone._cuteOwning(address)

  @staticmethod
  def utc() -> QTimeZone:
    """
    Calls Qt's 'QTimeZone QTimeZone::utc()'.

    Qt's own words: https://doc.qt.io/qt-6/qtimezone.html#utc

    Returns
    -------

    QTimeZone
      A new cute QTimeZone around the copy Qt gave back. Python owns it.
    """
    #  QTimeZone QTimeZone::utc()
    address = Rituals.callFrom('QtCore', 'ritual_ZN9QTimeZone3utcEv')
    return QTimeZone._cuteOwning(address)

  @staticmethod
  @overload(QByteArrayView)
  def isTimeZoneIdAvailable(ianaId: QByteArrayView) -> bool:
    """
    Calls Qt's 'bool QTimeZone::isTimeZoneIdAvailable(QByteArrayView
    ianaId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtimezone.html#isTimeZoneIdAvailable

    Parameters
    ----------

    ianaId : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  bool QTimeZone::isTimeZoneIdAvailable(QByteArrayView ianaId)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN9QTimeZone21isTimeZoneIdAvailableE14QByteArrayView',
        CuteMixin._valueOf(ianaId),
    )

  @staticmethod
  @overload()
  def availableTimeZoneIds() -> QList[QByteArray]:
    """
    Calls Qt's 'QList<QByteArray> QTimeZone::availableTimeZoneIds()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtimezone.html#availableTimeZoneIds

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QByteArray> QTimeZone::availableTimeZoneIds()
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN9QTimeZone20availableTimeZoneIdsEv',
    )
    from . import QByteArray
    return QList[QByteArray]._cuteOwning(address)

  @staticmethod
  @overload(int)
  def availableTimeZoneIds(offsetSeconds: int) -> QList[QByteArray]:
    """
    Calls Qt's 'QList<QByteArray> QTimeZone::availableTimeZoneIds(int
    offsetSeconds)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtimezone.html#availableTimeZoneIds

    Parameters
    ----------

    offsetSeconds : int
      Passed on as it is.

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QByteArray> QTimeZone::availableTimeZoneIds(int offsetSeconds)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN9QTimeZone20availableTimeZoneIdsEi',
        offsetSeconds,
    )
    from . import QByteArray
    return QList[QByteArray]._cuteOwning(address)

  @staticmethod
  @overload(QByteArray)
  def ianaIdToWindowsId(ianaId: QByteArray) -> QByteArray:
    """
    Calls Qt's 'QByteArray QTimeZone::ianaIdToWindowsId(const QByteArray
    &ianaId)'.

    Qt's own words: https://doc.qt.io/qt-6/qtimezone.html#ianaIdToWindowsId

    Parameters
    ----------

    ianaId : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QTimeZone::ianaIdToWindowsId(const QByteArray &ianaId)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN9QTimeZone17ianaIdToWindowsIdERK10QByteArray',
        CuteMixin._valueOf(ianaId),
    )
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  @staticmethod
  @overload(QByteArray)
  def windowsIdToDefaultIanaId(windowsId: QByteArray) -> QByteArray:
    """
    Calls Qt's 'QByteArray QTimeZone::windowsIdToDefaultIanaId(const
    QByteArray &windowsId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtimezone.html#windowsIdToDefaultIanaId

    Parameters
    ----------

    windowsId : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QTimeZone::windowsIdToDefaultIanaId(const QByteArray
    #      &windowsId)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN9QTimeZone24windowsIdToDefaultIanaIdERK10QByteArray',
        CuteMixin._valueOf(windowsId),
    )
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  @staticmethod
  @overload(QByteArray)
  def windowsIdToIanaIds(windowsId: QByteArray) -> QList[QByteArray]:
    """
    Calls Qt's 'QList<QByteArray> QTimeZone::windowsIdToIanaIds(const
    QByteArray &windowsId)'.

    Qt's own words: https://doc.qt.io/qt-6/qtimezone.html#windowsIdToIanaIds

    Parameters
    ----------

    windowsId : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QByteArray> QTimeZone::windowsIdToIanaIds(const QByteArray
    #      &windowsId)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN9QTimeZone18windowsIdToIanaIdsERK10QByteArray',
        CuteMixin._valueOf(windowsId),
    )
    from . import QByteArray
    return QList[QByteArray]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTimeZone'

  #  What C++ makes a QTimeZone of, unasked, where a QTimeZone is taken: the
  #  one argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a QTimeZone is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QTimeZone.ShortData', 'QTimeZone.Initialization',)

  #  Qt's '~QTimeZone()'. Naming it makes this a value class: Python owns
  #  every C++ QTimeZone behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QTimeZoneD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTimeZone, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Data:
    """
    Reads Qt's data member 'QTimeZone::Data QTimeZone::d' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QTimeZone. It keeps this object alive while it is held.
    """
    #  reads the data member Data QTimeZone::d
    address = self.uglySide.call('ritual_get_9QTimeZone1d')
    return QTimeZone.Data._cuteInside(address, self)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QTimeZone::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtimezone.html#isValid
    """
    #  bool QTimeZone::isValid() const
    return self.uglySide.call('ritual_ZNK9QTimeZone7isValidEv')

  def timeSpec(self) -> Qt.TimeSpec:
    """
    Calls Qt's 'Qt::TimeSpec QTimeZone::timeSpec() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtimezone.html#timeSpec

    Returns
    -------

    Qt.TimeSpec
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.TimeSpec(number)'
      gives.
    """
    #  Qt::TimeSpec QTimeZone::timeSpec() const
    return Qt.TimeSpec(self.uglySide.call('ritual_ZNK9QTimeZone8timeSpecEv'))

  def fixedSecondsAheadOfUtc(self) -> int:
    """
    Calls Qt's 'int QTimeZone::fixedSecondsAheadOfUtc() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtimezone.html#fixedSecondsAheadOfUtc
    """
    #  int QTimeZone::fixedSecondsAheadOfUtc() const
    return self.uglySide.call(
        'ritual_ZNK9QTimeZone22fixedSecondsAheadOfUtcEv',
    )

  def asBackendZone(self) -> QTimeZone:
    """
    Calls Qt's 'QTimeZone QTimeZone::asBackendZone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtimezone.html#asBackendZone

    Returns
    -------

    QTimeZone
      A new cute QTimeZone around the copy Qt gave back. Python owns it.
    """
    #  QTimeZone QTimeZone::asBackendZone() const
    address = self.uglySide.call('ritual_ZNK9QTimeZone13asBackendZoneEv')
    return QTimeZone._cuteOwning(address)

  @overload(QByteArrayView)
  def hasAlternativeName(self, alias: QByteArrayView) -> bool:
    """
    Calls Qt's 'bool QTimeZone::hasAlternativeName(QByteArrayView alias)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qtimezone.html#hasAlternativeName

    Parameters
    ----------

    alias : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  bool QTimeZone::hasAlternativeName(QByteArrayView alias) const
    return self.uglySide.call(
        'ritual_ZNK9QTimeZone18hasAlternativeNameE14QByteArrayView',
        self._valueOf(alias),
    )

  def id(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QTimeZone::id() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtimezone.html#id

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QTimeZone::id() const
    address = self.uglySide.call('ritual_ZNK9QTimeZone2idEv')
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  def territory(self) -> QLocale.Country:
    """
    Calls Qt's 'QLocale::Territory QTimeZone::territory() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtimezone.html#territory

    Returns
    -------

    QLocale.Country
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QLocale.Country(number)'
      gives.
    """
    #  QLocale::Territory QTimeZone::territory() const
    return QLocale.Country(self.uglySide.call(
        'ritual_ZNK9QTimeZone9territoryEv',
    ))

  def country(self) -> QLocale.Country:
    """
    Calls Qt's 'QLocale::Country QTimeZone::country() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtimezone.html#country

    Returns
    -------

    QLocale.Country
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QLocale.Country(number)'
      gives.
    """
    #  QLocale::Country QTimeZone::country() const
    return QLocale.Country(self.uglySide.call(
        'ritual_ZNK9QTimeZone7countryEv',
    ))

  def comment(self) -> str:
    """
    Calls Qt's 'QString QTimeZone::comment() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtimezone.html#comment

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QTimeZone::comment() const
    return self.uglySide.call('ritual_ZNK9QTimeZone7commentEv')

  @overload(QDateTime)
  @overload(QDateTime, NameType)
  @overload(QDateTime, NameType, QLocale)
  def displayName(
      self,
      atDateTime: QDateTime,
      nameType: NameType = NameType.DefaultName,
      locale: Optional[QLocale] = None,
  ) -> str:
    """
    Calls Qt's 'QString QTimeZone::displayName(const QDateTime &atDateTime,
    NameType nameType, const QLocale &locale) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtimezone.html#displayName

    Parameters
    ----------

    atDateTime : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.

    nameType : NameType
      Passed on as its number. May be left out, as in Qt: it is then
      NameType.DefaultName.

    locale : Optional[QLocale]
      Passed on as a value: Qt reads the C++ QLocale, which stays Python's
      own. May be left out, as in Qt: a new 'QLocale()' is then passed on.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QTimeZone::displayName(const QDateTime &atDateTime, NameType
    #      nameType, const QLocale &locale) const
    if locale is None:
      locale = QLocale()
    return self.uglySide.call(
        'ritual_ZNK9QTimeZone11displayNameERK9QDateTimeNS_8NameTypeERK7QLoc'
        'ale',
        self._valueOf(atDateTime), nameType.value, self._valueOf(locale),
    )

  @overload(TimeType)
  @overload(TimeType, NameType)
  @overload(TimeType, NameType, QLocale)
  def displayName(
      self,
      timeType: TimeType,
      nameType: NameType = NameType.DefaultName,
      locale: Optional[QLocale] = None,
  ) -> str:
    """
    Calls Qt's 'QString QTimeZone::displayName(TimeType timeType, NameType
    nameType, const QLocale &locale) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtimezone.html#displayName

    Parameters
    ----------

    timeType : TimeType
      Passed on as its number.

    nameType : NameType
      Passed on as its number. May be left out, as in Qt: it is then
      NameType.DefaultName.

    locale : Optional[QLocale]
      Passed on as a value: Qt reads the C++ QLocale, which stays Python's
      own. May be left out, as in Qt: a new 'QLocale()' is then passed on.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QTimeZone::displayName(TimeType timeType, NameType nameType,
    #      const QLocale &locale) const
    if locale is None:
      locale = QLocale()
    return self.uglySide.call(
        'ritual_ZNK9QTimeZone11displayNameENS_8TimeTypeENS_8NameTypeERK7QLo'
        'cale',
        timeType.value, nameType.value, self._valueOf(locale),
    )

  @overload(QDateTime)
  def abbreviation(self, atDateTime: QDateTime) -> str:
    """
    Calls Qt's 'QString QTimeZone::abbreviation(const QDateTime &atDateTime)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qtimezone.html#abbreviation

    Parameters
    ----------

    atDateTime : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QTimeZone::abbreviation(const QDateTime &atDateTime) const
    return self.uglySide.call(
        'ritual_ZNK9QTimeZone12abbreviationERK9QDateTime',
        self._valueOf(atDateTime),
    )

  @overload(QDateTime)
  def offsetFromUtc(self, atDateTime: QDateTime) -> int:
    """
    Calls Qt's 'int QTimeZone::offsetFromUtc(const QDateTime &atDateTime)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qtimezone.html#offsetFromUtc

    Parameters
    ----------

    atDateTime : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.
    """
    #  int QTimeZone::offsetFromUtc(const QDateTime &atDateTime) const
    return self.uglySide.call(
        'ritual_ZNK9QTimeZone13offsetFromUtcERK9QDateTime',
        self._valueOf(atDateTime),
    )

  @overload(QDateTime)
  def standardTimeOffset(self, atDateTime: QDateTime) -> int:
    """
    Calls Qt's 'int QTimeZone::standardTimeOffset(const QDateTime
    &atDateTime) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtimezone.html#standardTimeOffset

    Parameters
    ----------

    atDateTime : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.
    """
    #  int QTimeZone::standardTimeOffset(const QDateTime &atDateTime) const
    return self.uglySide.call(
        'ritual_ZNK9QTimeZone18standardTimeOffsetERK9QDateTime',
        self._valueOf(atDateTime),
    )

  @overload(QDateTime)
  def daylightTimeOffset(self, atDateTime: QDateTime) -> int:
    """
    Calls Qt's 'int QTimeZone::daylightTimeOffset(const QDateTime
    &atDateTime) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtimezone.html#daylightTimeOffset

    Parameters
    ----------

    atDateTime : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.
    """
    #  int QTimeZone::daylightTimeOffset(const QDateTime &atDateTime) const
    return self.uglySide.call(
        'ritual_ZNK9QTimeZone18daylightTimeOffsetERK9QDateTime',
        self._valueOf(atDateTime),
    )

  def hasDaylightTime(self) -> bool:
    """
    Calls Qt's 'bool QTimeZone::hasDaylightTime() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtimezone.html#hasDaylightTime
    """
    #  bool QTimeZone::hasDaylightTime() const
    return self.uglySide.call('ritual_ZNK9QTimeZone15hasDaylightTimeEv')

  @overload(QDateTime)
  def isDaylightTime(self, atDateTime: QDateTime) -> bool:
    """
    Calls Qt's 'bool QTimeZone::isDaylightTime(const QDateTime &atDateTime)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qtimezone.html#isDaylightTime

    Parameters
    ----------

    atDateTime : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.
    """
    #  bool QTimeZone::isDaylightTime(const QDateTime &atDateTime) const
    return self.uglySide.call(
        'ritual_ZNK9QTimeZone14isDaylightTimeERK9QDateTime',
        self._valueOf(atDateTime),
    )

  @overload(QDateTime)
  def offsetData(self, forDateTime: QDateTime) -> OffsetData:
    """
    Calls Qt's 'OffsetData QTimeZone::offsetData(const QDateTime
    &forDateTime) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtimezone.html#offsetData

    Parameters
    ----------

    forDateTime : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.

    Returns
    -------

    OffsetData
      A new cute QTimeZone::OffsetData around the copy Qt gave back. Python
      owns it.
    """
    #  OffsetData QTimeZone::offsetData(const QDateTime &forDateTime) const
    address = self.uglySide.call(
        'ritual_ZNK9QTimeZone10offsetDataERK9QDateTime',
        self._valueOf(forDateTime),
    )
    return QTimeZone.OffsetData._cuteOwning(address)

  def hasTransitions(self) -> bool:
    """
    Calls Qt's 'bool QTimeZone::hasTransitions() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtimezone.html#hasTransitions
    """
    #  bool QTimeZone::hasTransitions() const
    return self.uglySide.call('ritual_ZNK9QTimeZone14hasTransitionsEv')

  @overload(QDateTime)
  def nextTransition(self, afterDateTime: QDateTime) -> OffsetData:
    """
    Calls Qt's 'OffsetData QTimeZone::nextTransition(const QDateTime
    &afterDateTime) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtimezone.html#nextTransition

    Parameters
    ----------

    afterDateTime : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.

    Returns
    -------

    OffsetData
      A new cute QTimeZone::OffsetData around the copy Qt gave back. Python
      owns it.
    """
    #  OffsetData QTimeZone::nextTransition(const QDateTime &afterDateTime)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK9QTimeZone14nextTransitionERK9QDateTime',
        self._valueOf(afterDateTime),
    )
    return QTimeZone.OffsetData._cuteOwning(address)

  @overload(QDateTime)
  def previousTransition(self, beforeDateTime: QDateTime) -> OffsetData:
    """
    Calls Qt's 'OffsetData QTimeZone::previousTransition(const QDateTime
    &beforeDateTime) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtimezone.html#previousTransition

    Parameters
    ----------

    beforeDateTime : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.

    Returns
    -------

    OffsetData
      A new cute QTimeZone::OffsetData around the copy Qt gave back. Python
      owns it.
    """
    #  OffsetData QTimeZone::previousTransition(const QDateTime
    #      &beforeDateTime) const
    address = self.uglySide.call(
        'ritual_ZNK9QTimeZone18previousTransitionERK9QDateTime',
        self._valueOf(beforeDateTime),
    )
    return QTimeZone.OffsetData._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTimeZone:
    """
    Gives a new QTimeZone made by Qt's copy constructor: a C++ QTimeZone of
    its own, which Python owns, holding what this one holds.
    """
    return QTimeZone(self)

  def __deepcopy__(self, memo: dict) -> QTimeZone:
    """As '__copy__': C++ copies a QTimeZone whole."""
    return QTimeZone(self)

  @overload(THIS)
  def __eq__(self, rhs: QTimeZone) -> bool:
    """
    Calls Qt's 'bool operator==(const QTimeZone &lhs, const QTimeZone &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qtimezone.html#operator==

    Parameters
    ----------

    rhs : QTimeZone
      Passed on as a value: Qt reads the C++ QTimeZone, which stays Python's
      own.
    """
    #  bool operator==(const QTimeZone &lhs, const QTimeZone &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK9QTimeZoneS1_',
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
  def __ne__(self, rhs: QTimeZone) -> bool:
    """
    Calls Qt's 'bool operator!=(const QTimeZone &lhs, const QTimeZone &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qtimezone.html#operator!=

    Parameters
    ----------

    rhs : QTimeZone
      Passed on as a value: Qt reads the C++ QTimeZone, which stays Python's
      own.
    """
    #  bool operator!=(const QTimeZone &lhs, const QTimeZone &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK9QTimeZoneS1_',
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

  @overload(QDataStream)
  def __rlshift__(self, ds: QDataStream) -> Optional[QDataStream]:
    """
    Calls Qt's 'QDataStream &operator<<(QDataStream &ds, const QTimeZone
    &tz)'.

    Qt's own words: https://doc.qt.io/qt-6/qtimezone.html#operator<<

    Parameters
    ----------

    ds : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QDataStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDataStream &operator<<(QDataStream &ds, const QTimeZone &tz)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZlsR11QDataStreamRK9QTimeZone',
        CuteMixin._addressOf(ds), CuteMixin._valueOf(self),
    )
    from . import QDataStream
    return QDataStream._cuteAt(address)

  @overload(QDebug)
  def __rlshift__(self, dbg: QDebug) -> QDebug:
    """
    Calls Qt's 'QDebug operator<<(QDebug dbg, const QTimeZone &tz)'.

    Qt's own words: https://doc.qt.io/qt-6/qtimezone.html#operator<<

    Parameters
    ----------

    dbg : QDebug
      Passed on as a value: Qt reads the C++ QDebug, which stays Python's
      own.

    Returns
    -------

    QDebug
      A new cute QDebug around the copy Qt gave back. Python owns it.
    """
    #  QDebug operator<<(QDebug dbg, const QTimeZone &tz)
    address = Rituals.callFrom(
        'QtCore', 'ritual_Zls6QDebugRK9QTimeZone',
        CuteMixin._valueOf(dbg), CuteMixin._valueOf(self),
    )
    from . import QDebug
    return QDebug._cuteOwning(address)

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

  @overload(ShortData)
  def __init__(self, sd: ShortData) -> None:
    """
    Notes what was given, for Qt's 'QTimeZone::QTimeZone(ShortData sd)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtimezone.html#QTimeZone

    Parameters
    ----------

    sd : ShortData
      Passed on as a value: Qt reads the C++ QTimeZone::ShortData, which
      stays Python's own.
    """
    #  QTimeZone::QTimeZone(ShortData sd)
    self._noteCreation(QTimeZone, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QTimeZoneC1ENS_9ShortDataE', self._valueOf(sd),
    ))

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QTimeZone::QTimeZone()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtimezone.html#QTimeZone
    """
    #  QTimeZone::QTimeZone()
    self._noteCreation(QTimeZone, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QTimeZoneC1Ev',
    ))

  @overload(Initialization)
  def __init__(self, spec: Initialization) -> None:
    """
    Notes what was given, for Qt's 'QTimeZone::QTimeZone(Initialization
    spec)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtimezone.html#QTimeZone

    Parameters
    ----------

    spec : Initialization
      Passed on as its number.
    """
    #  QTimeZone::QTimeZone(Initialization spec)
    self._noteCreation(QTimeZone, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QTimeZoneC1ENS_14InitializationE', spec.value,
    ))

  @overload(int)
  def __init__(self, offsetSeconds: int) -> None:
    """
    Notes what was given, for Qt's 'QTimeZone::QTimeZone(int offsetSeconds)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtimezone.html#QTimeZone

    Parameters
    ----------

    offsetSeconds : int
      Passed on as it is.
    """
    #  QTimeZone::QTimeZone(int offsetSeconds)
    self._noteCreation(QTimeZone, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QTimeZoneC1Ei', offsetSeconds,
    ))

  @overload(QByteArray)
  def __init__(self, ianaId: QByteArray) -> None:
    """
    Notes what was given, for Qt's 'QTimeZone::QTimeZone(const QByteArray
    &ianaId)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtimezone.html#QTimeZone

    Parameters
    ----------

    ianaId : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  QTimeZone::QTimeZone(const QByteArray &ianaId)
    self._noteCreation(QTimeZone, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QTimeZoneC1ERK10QByteArray',
        self._valueOf(ianaId),
    ))

  @overload(THIS)
  def __init__(self, other: QTimeZone) -> None:
    """
    Notes what was given, for Qt's 'QTimeZone::QTimeZone(const QTimeZone
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtimezone.html#QTimeZone

    Parameters
    ----------

    other : QTimeZone
      Passed on as a value: Qt reads the C++ QTimeZone, which stays Python's
      own.
    """
    #  QTimeZone::QTimeZone(const QTimeZone &other)
    self._noteCreation(QTimeZone, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QTimeZoneC1ERKS_', self._valueOf(other),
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
  def swap(self, other: QTimeZone) -> None:
    """
    Calls Qt's 'void QTimeZone::swap(QTimeZone &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qtimezone.html#swap

    Parameters
    ----------

    other : QTimeZone
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QTimeZone::swap(QTimeZone &other)
    self.uglySide.call(
        'ritual_ZN9QTimeZone4swapERS_', self._addressOf(other),
    )

  @staticmethod
  def _createOffsetDataList() -> type:
    """
    Completes and gives the class of Qt's 'QList<QTimeZone::OffsetData>',
    which Qt names 'QTimeZone::OffsetDataList' and 'QList[OffsetData]'
    gives, on the rituals written by hand on 2026-12-07 in this class's
    ritual file. RitualGenerator's ListExpert writes no rituals of this
    list, as it knows the list by Qt's second name only. Called at the end
    of this file, and by 'transitions', which needs it; completing it again
    changes nothing.
    """
    return QList.createSpecialization(
        QTimeZone.OffsetData, 'value',
        make='ritual_cute_offset_data_list_make',
        add='ritual_cute_offset_data_list_add',
        size='ritual_cute_offset_data_list_size',
        at='ritual_cute_offset_data_list_at',
        drop='ritual_cute_offset_data_list_drop',
    )

  @overload(QDateTime, QDateTime)
  def transitions(
      self,
      fromDateTime: QDateTime,
      toDateTime: QDateTime,
  ) -> QList[QTimeZone.OffsetData]:
    """
    Calls Qt's 'OffsetDataList QTimeZone::transitions(const QDateTime
    &fromDateTime, const QDateTime &toDateTime) const': the transitions of
    this zone from the one time to the other, both included, each an
    'OffsetData'. Written by hand: Qt's 'OffsetDataList' is the cute
    'QList[QTimeZone.OffsetData]', on rituals of that list written by hand;
    see '_createOffsetDataList'.

    Qt's own words: https://doc.qt.io/qt-6/qtimezone.html#transitions

    Parameters
    ----------

    fromDateTime : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.

    toDateTime : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.

    Returns
    -------

    QList[QTimeZone.OffsetData]
      A new cute list around the copy Qt gave back. Python owns it. Each
      element read from it is a new cute QTimeZone::OffsetData around a
      copy, which Python owns. Empty where the zone has no transitions.
    """
    kind = QTimeZone._createOffsetDataList()
    #  OffsetDataList QTimeZone::transitions(const QDateTime &fromDateTime,
    #      const QDateTime &toDateTime) const
    address = self.uglySide.call(
        'ritual_ZNK9QTimeZone11transitionsERK9QDateTimeS2_',
        self._valueOf(fromDateTime), self._valueOf(toDateTime),
    )
    return kind._cuteOwning(address)


#  Qt's 'QTimeZone::OffsetDataList', 'QList<QTimeZone::OffsetData>', which
#  'QList[QTimeZone.OffsetData]' gives, completed here (by hand, 2026-12-07).
QTimeZone._createOffsetDataList()
