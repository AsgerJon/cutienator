"""
QGeoPositionInfo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtPositioning/qgeopositioninfo.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QDataStream, QDateTime, QDebug
  from . import QGeoCoordinate, QGeoPositionInfoPrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDataStream = WAIT['QDataStream']
  QDateTime = WAIT['QDateTime']
  QDebug = WAIT['QDebug']
  QGeoCoordinate = WAIT['QGeoCoordinate']
  QGeoPositionInfoPrivate = WAIT['QGeoPositionInfoPrivate']


class QGeoPositionInfo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGeoPositionInfo: a plain Python object standing in
  front of one C++ QGeoPositionInfo.

  C++ hands a QGeoPositionInfo around as a copy, so every C++
  QGeoPositionInfo behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QGeoPositionInfo that has a ritual and that Python
  can call so far, 18 names in all: 'swap', '__eq__', '__ne__', 'isValid',
  'setTimestamp', 'timestamp', 'setCoordinate', 'coordinate', 'setAttribute',
  'attribute', 'removeAttribute', 'hasAttribute', 'detach', 'equals',
  '__rlshift__', 'debugStreaming', 'dataStreamOut', 'dataStreamIn'. It can be
  made from Python, in 4 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGeoPositionInfo::QGeoPositionInfo(QGeoPositionInfo &&other)':
    takes a type Python has no way to hand over yet.
  - Qt's 'QGeoPositionInfo::~QGeoPositionInfo()': the destructor: Python
    removes its C++ QGeoPositionInfo by it, and has no other use for it.
  - Qt's 'QGeoPositionInfo &QGeoPositionInfo::operator=(const
    QGeoPositionInfo &other)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QGeoPositionInfo &QGeoPositionInfo::operator=(QGeoPositionInfo
    &&other)': assignment: Python binds a name and has no operator for it.
  - Qt's 'QDataStream &operator>>(QDataStream &stream, QGeoPositionInfo
    &info)': an operator between other classes, written inside this one.
  - Qt's 'QDataStream &operator<<(QDataStream &stream,
    QGeoPositionInfo::Attribute attr)': an operator between other classes,
    written inside this one.
  - Qt's 'QDataStream &operator>>(QDataStream &stream,
    QGeoPositionInfo::Attribute &attr)': an operator between other classes,
    written inside this one.
  - Qt's 'QDataStream &QGeoPositionInfo::dataStreamIn(QDataStream &stream,
    QGeoPositionInfo::Attribute &attr)': names 'QGeoPositionInfo::Attribute',
    which has no cute class yet.

  What to expect
  --------------

  - The C++ QGeoPositionInfo is created at the first use, not by
    'QGeoPositionInfo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGeoPositionInfo back gives a copy the ritual made
    for Python, in a new cute QGeoPositionInfo.
  """

  #  The enums Qt writes inside QGeoPositionInfo, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Attribute(CuteNum):
    """
    The enum 'QGeoPositionInfo::Attribute' of Qt, with the 7 names Qt gives
    in it.
    """

    Direction = Kee[int](0)
    GroundSpeed = Kee[int](1)
    VerticalSpeed = Kee[int](2)
    MagneticVariation = Kee[int](3)
    HorizontalAccuracy = Kee[int](4)
    VerticalAccuracy = Kee[int](5)
    DirectionAccuracy = Kee[int](6)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(THIS, THIS)
  def equals(lhs: QGeoPositionInfo, rhs: QGeoPositionInfo) -> bool:
    """
    Calls Qt's 'bool QGeoPositionInfo::equals(const QGeoPositionInfo &lhs,
    const QGeoPositionInfo &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopositioninfo.html#equals

    Parameters
    ----------

    lhs : QGeoPositionInfo
      Passed on as a value: Qt reads the C++ QGeoPositionInfo, which stays
      Python's own.

    rhs : QGeoPositionInfo
      Passed on as a value: Qt reads the C++ QGeoPositionInfo, which stays
      Python's own.
    """
    #  bool QGeoPositionInfo::equals(const QGeoPositionInfo &lhs, const
    #      QGeoPositionInfo &rhs)
    return Rituals.callFrom(
        'QtPositioning', 'ritual_ZN16QGeoPositionInfo6equalsERKS_S1_',
        CuteMixin._valueOf(lhs), CuteMixin._valueOf(rhs),
    )

  @staticmethod
  @overload(QDebug, THIS)
  def debugStreaming(dbg: QDebug, info: QGeoPositionInfo) -> QDebug:
    """
    Calls Qt's 'QDebug QGeoPositionInfo::debugStreaming(QDebug dbg, const
    QGeoPositionInfo &info)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopositioninfo.html#debugStreaming

    Parameters
    ----------

    dbg : QDebug
      Passed on as a value: Qt reads the C++ QDebug, which stays Python's
      own.

    info : QGeoPositionInfo
      Passed on as a value: Qt reads the C++ QGeoPositionInfo, which stays
      Python's own.

    Returns
    -------

    QDebug
      A new cute QDebug around the copy Qt gave back. Python owns it.
    """
    #  QDebug QGeoPositionInfo::debugStreaming(QDebug dbg, const
    #      QGeoPositionInfo &info)
    address = Rituals.callFrom(
        'QtPositioning',
        'ritual_ZN16QGeoPositionInfo14debugStreamingE6QDebugRKS_',
        CuteMixin._valueOf(dbg), CuteMixin._valueOf(info),
    )
    from ..QtCore import QDebug
    return QDebug._cuteOwning(address)

  @staticmethod
  @overload(QDataStream, THIS)
  def dataStreamOut(
      stream: QDataStream,
      info: QGeoPositionInfo,
  ) -> Optional[QDataStream]:
    """
    Calls Qt's 'QDataStream &QGeoPositionInfo::dataStreamOut(QDataStream
    &stream, const QGeoPositionInfo &info)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopositioninfo.html#dataStreamOut

    Parameters
    ----------

    stream : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    info : QGeoPositionInfo
      Passed on as a value: Qt reads the C++ QGeoPositionInfo, which stays
      Python's own.

    Returns
    -------

    Optional[QDataStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDataStream &QGeoPositionInfo::dataStreamOut(QDataStream &stream,
    #      const QGeoPositionInfo &info)
    address = Rituals.callFrom(
        'QtPositioning',
        'ritual_ZN16QGeoPositionInfo13dataStreamOutER11QDataStreamRKS_',
        CuteMixin._addressOf(stream), CuteMixin._valueOf(info),
    )
    from ..QtCore import QDataStream
    return QDataStream._cuteAt(address)

  @staticmethod
  @overload(QDataStream, Attribute)
  def dataStreamOut(
      stream: QDataStream,
      attr: Attribute,
  ) -> Optional[QDataStream]:
    """
    Calls Qt's 'QDataStream &QGeoPositionInfo::dataStreamOut(QDataStream
    &stream, QGeoPositionInfo::Attribute attr)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopositioninfo.html#dataStreamOut

    Parameters
    ----------

    stream : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    attr : Attribute
      Passed on as its number.

    Returns
    -------

    Optional[QDataStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDataStream &QGeoPositionInfo::dataStreamOut(QDataStream &stream,
    #      QGeoPositionInfo::Attribute attr)
    address = Rituals.callFrom(
        'QtPositioning',
        'ritual_ZN16QGeoPositionInfo13dataStreamOutER11QDataStreamNS_9Attri'
        'buteE',
        CuteMixin._addressOf(stream), attr.value,
    )
    from ..QtCore import QDataStream
    return QDataStream._cuteAt(address)

  @staticmethod
  @overload(QDataStream, THIS)
  def dataStreamIn(
      stream: QDataStream,
      info: QGeoPositionInfo,
  ) -> Optional[QDataStream]:
    """
    Calls Qt's 'QDataStream &QGeoPositionInfo::dataStreamIn(QDataStream
    &stream, QGeoPositionInfo &info)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopositioninfo.html#dataStreamIn

    Parameters
    ----------

    stream : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    info : QGeoPositionInfo
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QDataStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDataStream &QGeoPositionInfo::dataStreamIn(QDataStream &stream,
    #      QGeoPositionInfo &info)
    address = Rituals.callFrom(
        'QtPositioning',
        'ritual_ZN16QGeoPositionInfo12dataStreamInER11QDataStreamRS_',
        CuteMixin._addressOf(stream), CuteMixin._addressOf(info),
    )
    from ..QtCore import QDataStream
    return QDataStream._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoPositionInfo'

  #  What C++ makes a QGeoPositionInfo of, unasked, where a QGeoPositionInfo
  #  is taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QGeoPositionInfo is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QGeoPositionInfoPrivate',)

  #  Qt's '~QGeoPositionInfo()'. Naming it makes this a value class: Python
  #  owns every C++ QGeoPositionInfo behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QGeoPositionInfoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QGeoPositionInfo::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopositioninfo.html#isValid
    """
    #  bool QGeoPositionInfo::isValid() const
    return self.uglySide.call('ritual_ZNK16QGeoPositionInfo7isValidEv')

  def timestamp(self) -> QDateTime:
    """
    Calls Qt's 'QDateTime QGeoPositionInfo::timestamp() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopositioninfo.html#timestamp

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QGeoPositionInfo::timestamp() const
    address = self.uglySide.call('ritual_ZNK16QGeoPositionInfo9timestampEv')
    from ..QtCore import QDateTime
    return QDateTime._cuteOwning(address)

  def coordinate(self) -> QGeoCoordinate:
    """
    Calls Qt's 'QGeoCoordinate QGeoPositionInfo::coordinate() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopositioninfo.html#coordinate

    Returns
    -------

    QGeoCoordinate
      A new cute QGeoCoordinate around the copy Qt gave back. Python owns it.
    """
    #  QGeoCoordinate QGeoPositionInfo::coordinate() const
    address = self.uglySide.call(
        'ritual_ZNK16QGeoPositionInfo10coordinateEv',
    )
    from . import QGeoCoordinate
    return QGeoCoordinate._cuteOwning(address)

  @overload(Attribute)
  def attribute(self, attribute: Attribute) -> float:
    """
    Calls Qt's 'qreal QGeoPositionInfo::attribute(Attribute attribute)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopositioninfo.html#attribute

    Parameters
    ----------

    attribute : Attribute
      Passed on as its number.
    """
    #  qreal QGeoPositionInfo::attribute(Attribute attribute) const
    return self.uglySide.call(
        'ritual_ZNK16QGeoPositionInfo9attributeENS_9AttributeE',
        attribute.value,
    )

  @overload(Attribute)
  def hasAttribute(self, attribute: Attribute) -> bool:
    """
    Calls Qt's 'bool QGeoPositionInfo::hasAttribute(Attribute attribute)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopositioninfo.html#hasAttribute

    Parameters
    ----------

    attribute : Attribute
      Passed on as its number.
    """
    #  bool QGeoPositionInfo::hasAttribute(Attribute attribute) const
    return self.uglySide.call(
        'ritual_ZNK16QGeoPositionInfo12hasAttributeENS_9AttributeE',
        attribute.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QDateTime)
  def setTimestamp(self, timestamp: QDateTime) -> None:
    """
    Calls Qt's 'void QGeoPositionInfo::setTimestamp(const QDateTime
    &timestamp)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopositioninfo.html#setTimestamp

    Parameters
    ----------

    timestamp : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.
    """
    #  void QGeoPositionInfo::setTimestamp(const QDateTime &timestamp)
    self.uglySide.call(
        'ritual_ZN16QGeoPositionInfo12setTimestampERK9QDateTime',
        self._valueOf(timestamp),
    )

  @overload(QGeoCoordinate)
  def setCoordinate(self, coordinate: QGeoCoordinate) -> None:
    """
    Calls Qt's 'void QGeoPositionInfo::setCoordinate(const QGeoCoordinate
    &coordinate)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopositioninfo.html#setCoordinate

    Parameters
    ----------

    coordinate : QGeoCoordinate
      Passed on as a value: Qt reads the C++ QGeoCoordinate, which stays
      Python's own.
    """
    #  void QGeoPositionInfo::setCoordinate(const QGeoCoordinate &coordinate)
    self.uglySide.call(
        'ritual_ZN16QGeoPositionInfo13setCoordinateERK14QGeoCoordinate',
        self._valueOf(coordinate),
    )

  @overload(Attribute, float)
  def setAttribute(self, attribute: Attribute, value: float) -> None:
    """
    Calls Qt's 'void QGeoPositionInfo::setAttribute(Attribute attribute,
    qreal value)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopositioninfo.html#setAttribute

    Parameters
    ----------

    attribute : Attribute
      Passed on as its number.

    value : float
      Passed on as it is.
    """
    #  void QGeoPositionInfo::setAttribute(Attribute attribute, qreal value)
    self.uglySide.call(
        'ritual_ZN16QGeoPositionInfo12setAttributeENS_9AttributeEd',
        attribute.value, value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGeoPositionInfo:
    """
    Gives a new QGeoPositionInfo made by Qt's copy constructor: a C++
    QGeoPositionInfo of its own, which Python owns, holding what this one
    holds.
    """
    return QGeoPositionInfo(self)

  def __deepcopy__(self, memo: dict) -> QGeoPositionInfo:
    """As '__copy__': C++ copies a QGeoPositionInfo whole."""
    return QGeoPositionInfo(self)

  @overload(THIS)
  def __eq__(self, rhs: QGeoPositionInfo) -> bool:
    """
    Calls Qt's 'bool operator==(const QGeoPositionInfo &lhs, const
    QGeoPositionInfo &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopositioninfo.html#operator==

    Parameters
    ----------

    rhs : QGeoPositionInfo
      Passed on as a value: Qt reads the C++ QGeoPositionInfo, which stays
      Python's own.
    """
    #  bool operator==(const QGeoPositionInfo &lhs, const QGeoPositionInfo
    #      &rhs)
    return Rituals.callFrom(
        'QtPositioning', 'ritual_ZeqRK16QGeoPositionInfoS1_',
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
  def __ne__(self, rhs: QGeoPositionInfo) -> bool:
    """
    Calls Qt's 'bool operator!=(const QGeoPositionInfo &lhs, const
    QGeoPositionInfo &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopositioninfo.html#operator!=

    Parameters
    ----------

    rhs : QGeoPositionInfo
      Passed on as a value: Qt reads the C++ QGeoPositionInfo, which stays
      Python's own.
    """
    #  bool operator!=(const QGeoPositionInfo &lhs, const QGeoPositionInfo
    #      &rhs)
    return Rituals.callFrom(
        'QtPositioning', 'ritual_ZneRK16QGeoPositionInfoS1_',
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

  @overload(QDebug)
  def __rlshift__(self, dbg: QDebug) -> QDebug:
    """
    Calls Qt's 'QDebug operator<<(QDebug dbg, const QGeoPositionInfo &info)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopositioninfo.html#operator<<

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
    #  QDebug operator<<(QDebug dbg, const QGeoPositionInfo &info)
    address = Rituals.callFrom(
        'QtPositioning', 'ritual_Zls6QDebugRK16QGeoPositionInfo',
        CuteMixin._valueOf(dbg), CuteMixin._valueOf(self),
    )
    from ..QtCore import QDebug
    return QDebug._cuteOwning(address)

  @overload(QDataStream)
  def __rlshift__(self, stream: QDataStream) -> Optional[QDataStream]:
    """
    Calls Qt's 'QDataStream &operator<<(QDataStream &stream, const
    QGeoPositionInfo &info)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopositioninfo.html#operator<<

    Parameters
    ----------

    stream : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QDataStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDataStream &operator<<(QDataStream &stream, const QGeoPositionInfo
    #      &info)
    address = Rituals.callFrom(
        'QtPositioning', 'ritual_ZlsR11QDataStreamRK16QGeoPositionInfo',
        CuteMixin._addressOf(stream), CuteMixin._valueOf(self),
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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QGeoPositionInfo::QGeoPositionInfo()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopositioninfo.html#QGeoPositionInfo
    """
    #  QGeoPositionInfo::QGeoPositionInfo()
    self._noteCreation(QGeoPositionInfo, lambda: Rituals.callFrom(
        'QtPositioning', 'ritual_ZN16QGeoPositionInfoC1Ev',
    ))

  @overload(QGeoCoordinate, QDateTime)
  def __init__(
      self,
      coordinate: QGeoCoordinate,
      updateTime: QDateTime,
  ) -> None:
    """
    Notes what was given, for Qt's 'QGeoPositionInfo::QGeoPositionInfo(const
    QGeoCoordinate &coordinate, const QDateTime &updateTime)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopositioninfo.html#QGeoPositionInfo

    Parameters
    ----------

    coordinate : QGeoCoordinate
      Passed on as a value: Qt reads the C++ QGeoCoordinate, which stays
      Python's own.

    updateTime : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.
    """
    #  QGeoPositionInfo::QGeoPositionInfo(const QGeoCoordinate &coordinate,
    #      const QDateTime &updateTime)
    self._noteCreation(QGeoPositionInfo, lambda: Rituals.callFrom(
        'QtPositioning',
        'ritual_ZN16QGeoPositionInfoC1ERK14QGeoCoordinateRK9QDateTime',
        self._valueOf(coordinate), self._valueOf(updateTime),
    ))

  @overload(THIS)
  def __init__(self, other: QGeoPositionInfo) -> None:
    """
    Notes what was given, for Qt's 'QGeoPositionInfo::QGeoPositionInfo(const
    QGeoPositionInfo &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopositioninfo.html#QGeoPositionInfo

    Parameters
    ----------

    other : QGeoPositionInfo
      Passed on as a value: Qt reads the C++ QGeoPositionInfo, which stays
      Python's own.
    """
    #  QGeoPositionInfo::QGeoPositionInfo(const QGeoPositionInfo &other)
    self._noteCreation(QGeoPositionInfo, lambda: Rituals.callFrom(
        'QtPositioning', 'ritual_ZN16QGeoPositionInfoC1ERKS_',
        self._valueOf(other),
    ))

  @overload(QGeoPositionInfoPrivate)
  def __init__(self, dd: QGeoPositionInfoPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QGeoPositionInfo::QGeoPositionInfo(QGeoPositionInfoPrivate &dd)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopositioninfo.html#QGeoPositionInfo

    Parameters
    ----------

    dd : QGeoPositionInfoPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  QGeoPositionInfo::QGeoPositionInfo(QGeoPositionInfoPrivate &dd)
    self._noteCreation(QGeoPositionInfo, lambda: Rituals.callFrom(
        'QtPositioning',
        'ritual_ZN16QGeoPositionInfoC1ER23QGeoPositionInfoPrivate',
        self._addressOf(dd),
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
  def swap(self, other: QGeoPositionInfo) -> None:
    """
    Calls Qt's 'void QGeoPositionInfo::swap(QGeoPositionInfo &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopositioninfo.html#swap

    Parameters
    ----------

    other : QGeoPositionInfo
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QGeoPositionInfo::swap(QGeoPositionInfo &other)
    self.uglySide.call(
        'ritual_ZN16QGeoPositionInfo4swapERS_', self._addressOf(other),
    )

  @overload(Attribute)
  def removeAttribute(self, attribute: Attribute) -> None:
    """
    Calls Qt's 'void QGeoPositionInfo::removeAttribute(Attribute attribute)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopositioninfo.html#removeAttribute

    Parameters
    ----------

    attribute : Attribute
      Passed on as its number.
    """
    #  void QGeoPositionInfo::removeAttribute(Attribute attribute)
    self.uglySide.call(
        'ritual_ZN16QGeoPositionInfo15removeAttributeENS_9AttributeE',
        attribute.value,
    )

  def detach(self) -> None:
    """
    Calls Qt's 'void QGeoPositionInfo::detach()'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopositioninfo.html#detach
    """
    #  void QGeoPositionInfo::detach()
    self.uglySide.call('ritual_ZN16QGeoPositionInfo6detachEv')


#  Qt's 'QHash<QGeoPositionInfo::Attribute, qreal>', which
#  'QHash[QGeoPositionInfo.Attribute, float]' gives. It is completed here, in
#  the file of the class whose rituals it has.
QHash.createSpecialization(
    QGeoPositionInfo.Attribute, float, 'number',
    keyCrossing='enum',
    make='ritual_map_make_QHash_QGeoPositionInfo__Attribute_qreal',
    put='ritual_map_put_QHash_QGeoPositionInfo__Attribute_qreal',
    size='ritual_map_size_QHash_QGeoPositionInfo__Attribute_qreal',
    key='ritual_map_key_QHash_QGeoPositionInfo__Attribute_qreal',
    value='ritual_map_value_QHash_QGeoPositionInfo__Attribute_qreal',
    has='ritual_map_has_QHash_QGeoPositionInfo__Attribute_qreal',
    get='ritual_map_get_QHash_QGeoPositionInfo__Attribute_qreal',
    drop='ritual_map_drop_QHash_QGeoPositionInfo__Attribute_qreal',
)
