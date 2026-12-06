"""
QNmeaPositionInfoSourcePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtPositioning/6.12.0/QtPositioning/private/qnmeapositioninfosource_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QNmeaPositionInfoSourcePrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QObject
from . import QGeoPositionInfoSource, QNmeaPositionInfoSource

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QByteArrayView, QMetaObject, QTimerEvent
  from . import QGeoPositionInfo
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArrayView = WAIT['QByteArrayView']
  QGeoPositionInfo = WAIT['QGeoPositionInfo']
  QTimerEvent = WAIT['QTimerEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QNmeaPositionInfoSourcePrivate(QObject):
  """
  The cute side of Qt's QNmeaPositionInfoSourcePrivate: a plain Python object
  standing in front of one C++ QNmeaPositionInfoSourcePrivate.

  It is built on the cute 'QObject', as Qt's QNmeaPositionInfoSourcePrivate
  is built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QNmeaPositionInfoSourcePrivate that has a ritual and
  that Python can call so far, 12 names in all: 'metaObject', 'stopUpdates',
  'parsePosInfoFromNmeaData', 'notifyNewUpdate', 'readyRead', 'timerEvent',
  'emitPendingUpdate', 'sourceDataClosed', 'updateRequestTimeout',
  'openSourceDevice', 'prepareSourceDevice', 'emitUpdated'. None can be made
  from Python: one comes out of a function of another class that gives one
  back. The data members of Qt's QNmeaPositionInfoSourcePrivate that Python
  can read are attributes, 17 in all: 'm_updateMode', 'm_device',
  'm_lastUpdate', 'm_invokedStart', 'm_positionError',
  'm_userEquivalentRangeError', 'm_source', 'm_nmeaReader',
  'm_pendingUpdate', 'm_currentDate', 'm_updateTimer', 'm_requestTimer',
  'm_horizontalAccuracy', 'm_verticalAccuracy', 'm_noUpdateLastInterval',
  'm_updateTimeoutSent', 'm_connectedReadyRead'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QNmeaPositionInfoSourcePrivate::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int QNmeaPositionInfoSourcePrivate::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QNmeaPositionInfoSourcePrivate::~QNmeaPositionInfoSourcePrivate()':
    the destructor: Python never removes a C++
    QNmeaPositionInfoSourcePrivate.
  - Qt's 'writes the data member QPointer<QIODevice>
    QNmeaPositionInfoSourcePrivate::m_device': a data member of a type Python
    has no way to hand over yet.

  What has no ritual
  ------------------

  7 of the 22 functions Qt declares: 3 leans on 'QNmeaRealTimeReader; 2 not a
  gap; 2 leans on 'QNmeaPositionInfoSourcePrivate.

  What to expect
  --------------

  - The C++ QNmeaPositionInfoSourcePrivate is created at the first use, not
    by 'QNmeaPositionInfoSourcePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QNmeaPositionInfoSourcePrivate.
  - Qt tells when it has removed the C++ QNmeaPositionInfoSourcePrivate.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QNmeaPositionInfoSourcePrivate that has no cute
    function yet, '__init__', 'initialize', 'requestUpdate', 'startUpdates',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNmeaPositionInfoSourcePrivate'

  #  A C++ QNmeaPositionInfoSourcePrivate Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QNmeaPositionInfoSourcePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QNmeaPositionInfoSourcePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_updateMode = Field()
  m_device = Field()
  m_lastUpdate = Field()
  m_invokedStart = Field()
  m_positionError = Field()
  m_userEquivalentRangeError = Field()
  m_source = Field()
  m_nmeaReader = Field()
  m_pendingUpdate = Field()
  m_currentDate = Field()
  m_updateTimer = Field()
  m_requestTimer = Field()
  m_horizontalAccuracy = Field()
  m_verticalAccuracy = Field()
  m_noUpdateLastInterval = Field()
  m_updateTimeoutSent = Field()
  m_connectedReadyRead = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_updateMode.GET
  def _getM_updateMode(self) -> QNmeaPositionInfoSource.UpdateMode:
    """
    Reads Qt's data member 'QNmeaPositionInfoSource::UpdateMode
    QNmeaPositionInfoSourcePrivate::m_updateMode'.
    """
    #  reads the data member QNmeaPositionInfoSource::UpdateMode
    #      QNmeaPositionInfoSourcePrivate::m_updateMode
    return QNmeaPositionInfoSource.UpdateMode(self.uglySide.call(
        'ritual_get_30QNmeaPositionInfoSourcePrivate12m_updateMode',
    ))

  @m_device.GET
  def _getM_device(self) -> Optional[QIODevice]:
    """
    Reads Qt's data member 'QPointer<QIODevice>
    QNmeaPositionInfoSourcePrivate::m_device'.
    """
    #  reads the data member QPointer<QIODevice>
    #      QNmeaPositionInfoSourcePrivate::m_device
    address = self.uglySide.call(
        'ritual_get_30QNmeaPositionInfoSourcePrivate8m_device',
    )
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

  @m_lastUpdate.GET
  def _getM_lastUpdate(self) -> QGeoPositionInfo:
    """
    Reads Qt's data member 'QGeoPositionInfo
    QNmeaPositionInfoSourcePrivate::m_lastUpdate' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QNmeaPositionInfoSourcePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QGeoPositionInfo
    #      QNmeaPositionInfoSourcePrivate::m_lastUpdate
    address = self.uglySide.call(
        'ritual_get_30QNmeaPositionInfoSourcePrivate12m_lastUpdate',
    )
    from . import QGeoPositionInfo
    return QGeoPositionInfo._cuteInside(address, self)

  @m_invokedStart.GET
  def _getM_invokedStart(self) -> bool:
    """
    Reads Qt's data member 'bool
    QNmeaPositionInfoSourcePrivate::m_invokedStart'.
    """
    #  reads the data member bool
    #      QNmeaPositionInfoSourcePrivate::m_invokedStart
    return self.uglySide.call(
        'ritual_get_30QNmeaPositionInfoSourcePrivate14m_invokedStart',
    )

  @m_positionError.GET
  def _getM_positionError(self) -> QGeoPositionInfoSource.Error:
    """
    Reads Qt's data member 'QGeoPositionInfoSource::Error
    QNmeaPositionInfoSourcePrivate::m_positionError'.
    """
    #  reads the data member QGeoPositionInfoSource::Error
    #      QNmeaPositionInfoSourcePrivate::m_positionError
    return QGeoPositionInfoSource.Error(self.uglySide.call(
        'ritual_get_30QNmeaPositionInfoSourcePrivate15m_positionError',
    ))

  @m_userEquivalentRangeError.GET
  def _getM_userEquivalentRangeError(self) -> float:
    """
    Reads Qt's data member 'double
    QNmeaPositionInfoSourcePrivate::m_userEquivalentRangeError'.
    """
    #  reads the data member double
    #      QNmeaPositionInfoSourcePrivate::m_userEquivalentRangeError
    return self.uglySide.call(
        'ritual_get_30QNmeaPositionInfoSourcePrivate26m_userEquivalentRange'
        'Error',
    )

  @m_source.GET
  def _getM_source(self) -> Optional[QNmeaPositionInfoSource]:
    """
    Reads Qt's data member 'QNmeaPositionInfoSource *
    QNmeaPositionInfoSourcePrivate::m_source'.
    """
    #  reads the data member QNmeaPositionInfoSource *
    #      QNmeaPositionInfoSourcePrivate::m_source
    address = self.uglySide.call(
        'ritual_get_30QNmeaPositionInfoSourcePrivate8m_source',
    )
    return QNmeaPositionInfoSource._cuteAt(address)

  @m_nmeaReader.GET
  def _getM_nmeaReader(self) -> Optional[QNmeaReader]:
    """
    Reads Qt's data member 'QNmeaReader *
    QNmeaPositionInfoSourcePrivate::m_nmeaReader'.
    """
    #  reads the data member QNmeaReader *
    #      QNmeaPositionInfoSourcePrivate::m_nmeaReader
    address = self.uglySide.call(
        'ritual_get_30QNmeaPositionInfoSourcePrivate12m_nmeaReader',
    )
    from . import QNmeaReader
    return QNmeaReader._cuteAt(address)

  @m_pendingUpdate.GET
  def _getM_pendingUpdate(self) -> QGeoPositionInfo:
    """
    Reads Qt's data member 'QGeoPositionInfo
    QNmeaPositionInfoSourcePrivate::m_pendingUpdate' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QNmeaPositionInfoSourcePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QGeoPositionInfo
    #      QNmeaPositionInfoSourcePrivate::m_pendingUpdate
    address = self.uglySide.call(
        'ritual_get_30QNmeaPositionInfoSourcePrivate15m_pendingUpdate',
    )
    from . import QGeoPositionInfo
    return QGeoPositionInfo._cuteInside(address, self)

  @m_currentDate.GET
  def _getM_currentDate(self) -> QDate:
    """
    Reads Qt's data member 'QDate
    QNmeaPositionInfoSourcePrivate::m_currentDate' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QNmeaPositionInfoSourcePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QDate
    #      QNmeaPositionInfoSourcePrivate::m_currentDate
    address = self.uglySide.call(
        'ritual_get_30QNmeaPositionInfoSourcePrivate13m_currentDate',
    )
    from ..QtCore import QDate
    return QDate._cuteInside(address, self)

  @m_updateTimer.GET
  def _getM_updateTimer(self) -> Optional[QBasicTimer]:
    """
    Reads Qt's data member 'QBasicTimer *
    QNmeaPositionInfoSourcePrivate::m_updateTimer'.
    """
    #  reads the data member QBasicTimer *
    #      QNmeaPositionInfoSourcePrivate::m_updateTimer
    address = self.uglySide.call(
        'ritual_get_30QNmeaPositionInfoSourcePrivate13m_updateTimer',
    )
    from ..QtCore import QBasicTimer
    return QBasicTimer._cuteAt(address)

  @m_requestTimer.GET
  def _getM_requestTimer(self) -> Optional[QTimer]:
    """
    Reads Qt's data member 'QTimer *
    QNmeaPositionInfoSourcePrivate::m_requestTimer'.
    """
    #  reads the data member QTimer *
    #      QNmeaPositionInfoSourcePrivate::m_requestTimer
    address = self.uglySide.call(
        'ritual_get_30QNmeaPositionInfoSourcePrivate14m_requestTimer',
    )
    from ..QtCore import QTimer
    return QTimer._cuteAt(address)

  @m_horizontalAccuracy.GET
  def _getM_horizontalAccuracy(self) -> float:
    """
    Reads Qt's data member 'qreal
    QNmeaPositionInfoSourcePrivate::m_horizontalAccuracy'.
    """
    #  reads the data member qreal
    #      QNmeaPositionInfoSourcePrivate::m_horizontalAccuracy
    return self.uglySide.call(
        'ritual_get_30QNmeaPositionInfoSourcePrivate20m_horizontalAccuracy',
    )

  @m_verticalAccuracy.GET
  def _getM_verticalAccuracy(self) -> float:
    """
    Reads Qt's data member 'qreal
    QNmeaPositionInfoSourcePrivate::m_verticalAccuracy'.
    """
    #  reads the data member qreal
    #      QNmeaPositionInfoSourcePrivate::m_verticalAccuracy
    return self.uglySide.call(
        'ritual_get_30QNmeaPositionInfoSourcePrivate18m_verticalAccuracy',
    )

  @m_noUpdateLastInterval.GET
  def _getM_noUpdateLastInterval(self) -> bool:
    """
    Reads Qt's data member 'bool
    QNmeaPositionInfoSourcePrivate::m_noUpdateLastInterval'.
    """
    #  reads the data member bool
    #      QNmeaPositionInfoSourcePrivate::m_noUpdateLastInterval
    return self.uglySide.call(
        'ritual_get_30QNmeaPositionInfoSourcePrivate22m_noUpdateLastInterva'
        'l',
    )

  @m_updateTimeoutSent.GET
  def _getM_updateTimeoutSent(self) -> bool:
    """
    Reads Qt's data member 'bool
    QNmeaPositionInfoSourcePrivate::m_updateTimeoutSent'.
    """
    #  reads the data member bool
    #      QNmeaPositionInfoSourcePrivate::m_updateTimeoutSent
    return self.uglySide.call(
        'ritual_get_30QNmeaPositionInfoSourcePrivate19m_updateTimeoutSent',
    )

  @m_connectedReadyRead.GET
  def _getM_connectedReadyRead(self) -> bool:
    """
    Reads Qt's data member 'bool
    QNmeaPositionInfoSourcePrivate::m_connectedReadyRead'.
    """
    #  reads the data member bool
    #      QNmeaPositionInfoSourcePrivate::m_connectedReadyRead
    return self.uglySide.call(
        'ritual_get_30QNmeaPositionInfoSourcePrivate20m_connectedReadyRead',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QNmeaPositionInfoSourcePrivate::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeapositioninfosourceprivate.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QNmeaPositionInfoSourcePrivate::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK30QNmeaPositionInfoSourcePrivate10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_updateMode.SET
  def _setM_updateMode(
      self,
      value: QNmeaPositionInfoSource.UpdateMode,
  ) -> None:
    """
    Writes Qt's data member 'QNmeaPositionInfoSource::UpdateMode
    QNmeaPositionInfoSourcePrivate::m_updateMode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QNmeaPositionInfoSource.UpdateMode):
      raise TypeException(
          'm_updateMode', value, QNmeaPositionInfoSource.UpdateMode)
    #  writes the data member QNmeaPositionInfoSource::UpdateMode
    #      QNmeaPositionInfoSourcePrivate::m_updateMode
    self.uglySide.call(
        'ritual_set_30QNmeaPositionInfoSourcePrivate12m_updateMode',
        value.value,
    )

  @m_lastUpdate.SET
  def _setM_lastUpdate(self, value: QGeoPositionInfo) -> None:
    """
    Writes Qt's data member 'QGeoPositionInfo
    QNmeaPositionInfoSourcePrivate::m_lastUpdate'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QGeoPositionInfo
    if not isinstance(value, QGeoPositionInfo):
      raise TypeException('m_lastUpdate', value, QGeoPositionInfo)
    #  writes the data member QGeoPositionInfo
    #      QNmeaPositionInfoSourcePrivate::m_lastUpdate
    self.uglySide.call(
        'ritual_set_30QNmeaPositionInfoSourcePrivate12m_lastUpdate',
        self._valueOf(value),
    )

  @m_invokedStart.SET
  def _setM_invokedStart(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QNmeaPositionInfoSourcePrivate::m_invokedStart'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_invokedStart', value, bool)
    #  writes the data member bool
    #      QNmeaPositionInfoSourcePrivate::m_invokedStart
    self.uglySide.call(
        'ritual_set_30QNmeaPositionInfoSourcePrivate14m_invokedStart', value,
    )

  @m_positionError.SET
  def _setM_positionError(self, value: QGeoPositionInfoSource.Error) -> None:
    """
    Writes Qt's data member 'QGeoPositionInfoSource::Error
    QNmeaPositionInfoSourcePrivate::m_positionError'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QGeoPositionInfoSource.Error):
      raise TypeException(
          'm_positionError', value, QGeoPositionInfoSource.Error)
    #  writes the data member QGeoPositionInfoSource::Error
    #      QNmeaPositionInfoSourcePrivate::m_positionError
    self.uglySide.call(
        'ritual_set_30QNmeaPositionInfoSourcePrivate15m_positionError',
        value.value,
    )

  @m_userEquivalentRangeError.SET
  def _setM_userEquivalentRangeError(self, value: float) -> None:
    """
    Writes Qt's data member 'double
    QNmeaPositionInfoSourcePrivate::m_userEquivalentRangeError'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_userEquivalentRangeError', value, int, float)
    #  writes the data member double
    #      QNmeaPositionInfoSourcePrivate::m_userEquivalentRangeError
    self.uglySide.call(
        'ritual_set_30QNmeaPositionInfoSourcePrivate26m_userEquivalentRange'
        'Error',
        value,
    )

  @m_source.SET
  def _setM_source(self, value: QNmeaPositionInfoSource) -> None:
    """
    Writes Qt's data member 'QNmeaPositionInfoSource *
    QNmeaPositionInfoSourcePrivate::m_source'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QNmeaPositionInfoSource, NoneType)):
      raise TypeException(
          'm_source', value, QNmeaPositionInfoSource, NoneType)
    #  writes the data member QNmeaPositionInfoSource *
    #      QNmeaPositionInfoSourcePrivate::m_source
    self.uglySide.call(
        'ritual_set_30QNmeaPositionInfoSourcePrivate8m_source',
        self._addressOf(value),
    )

  @m_nmeaReader.SET
  def _setM_nmeaReader(self, value: QNmeaReader) -> None:
    """
    Writes Qt's data member 'QNmeaReader *
    QNmeaPositionInfoSourcePrivate::m_nmeaReader'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QNmeaReader
    if not isinstance(value, (QNmeaReader, NoneType)):
      raise TypeException('m_nmeaReader', value, QNmeaReader, NoneType)
    #  writes the data member QNmeaReader *
    #      QNmeaPositionInfoSourcePrivate::m_nmeaReader
    self.uglySide.call(
        'ritual_set_30QNmeaPositionInfoSourcePrivate12m_nmeaReader',
        self._addressOf(value, 'QNmeaReader'),
    )

  @m_pendingUpdate.SET
  def _setM_pendingUpdate(self, value: QGeoPositionInfo) -> None:
    """
    Writes Qt's data member 'QGeoPositionInfo
    QNmeaPositionInfoSourcePrivate::m_pendingUpdate'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QGeoPositionInfo
    if not isinstance(value, QGeoPositionInfo):
      raise TypeException('m_pendingUpdate', value, QGeoPositionInfo)
    #  writes the data member QGeoPositionInfo
    #      QNmeaPositionInfoSourcePrivate::m_pendingUpdate
    self.uglySide.call(
        'ritual_set_30QNmeaPositionInfoSourcePrivate15m_pendingUpdate',
        self._valueOf(value),
    )

  @m_currentDate.SET
  def _setM_currentDate(self, value: QDate) -> None:
    """
    Writes Qt's data member 'QDate
    QNmeaPositionInfoSourcePrivate::m_currentDate'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QDate
    if not isinstance(value, QDate):
      raise TypeException('m_currentDate', value, QDate)
    #  writes the data member QDate
    #      QNmeaPositionInfoSourcePrivate::m_currentDate
    self.uglySide.call(
        'ritual_set_30QNmeaPositionInfoSourcePrivate13m_currentDate',
        self._valueOf(value),
    )

  @m_updateTimer.SET
  def _setM_updateTimer(self, value: QBasicTimer) -> None:
    """
    Writes Qt's data member 'QBasicTimer *
    QNmeaPositionInfoSourcePrivate::m_updateTimer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QBasicTimer
    if not isinstance(value, (QBasicTimer, NoneType)):
      raise TypeException('m_updateTimer', value, QBasicTimer, NoneType)
    #  writes the data member QBasicTimer *
    #      QNmeaPositionInfoSourcePrivate::m_updateTimer
    self.uglySide.call(
        'ritual_set_30QNmeaPositionInfoSourcePrivate13m_updateTimer',
        self._addressOf(value),
    )

  @m_requestTimer.SET
  def _setM_requestTimer(self, value: QTimer) -> None:
    """
    Writes Qt's data member 'QTimer *
    QNmeaPositionInfoSourcePrivate::m_requestTimer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QTimer
    if not isinstance(value, (QTimer, NoneType)):
      raise TypeException('m_requestTimer', value, QTimer, NoneType)
    #  writes the data member QTimer *
    #      QNmeaPositionInfoSourcePrivate::m_requestTimer
    self.uglySide.call(
        'ritual_set_30QNmeaPositionInfoSourcePrivate14m_requestTimer',
        self._addressOf(value),
    )

  @m_horizontalAccuracy.SET
  def _setM_horizontalAccuracy(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QNmeaPositionInfoSourcePrivate::m_horizontalAccuracy'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_horizontalAccuracy', value, int, float)
    #  writes the data member qreal
    #      QNmeaPositionInfoSourcePrivate::m_horizontalAccuracy
    self.uglySide.call(
        'ritual_set_30QNmeaPositionInfoSourcePrivate20m_horizontalAccuracy',
        value,
    )

  @m_verticalAccuracy.SET
  def _setM_verticalAccuracy(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QNmeaPositionInfoSourcePrivate::m_verticalAccuracy'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_verticalAccuracy', value, int, float)
    #  writes the data member qreal
    #      QNmeaPositionInfoSourcePrivate::m_verticalAccuracy
    self.uglySide.call(
        'ritual_set_30QNmeaPositionInfoSourcePrivate18m_verticalAccuracy',
        value,
    )

  @m_noUpdateLastInterval.SET
  def _setM_noUpdateLastInterval(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QNmeaPositionInfoSourcePrivate::m_noUpdateLastInterval'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_noUpdateLastInterval', value, bool)
    #  writes the data member bool
    #      QNmeaPositionInfoSourcePrivate::m_noUpdateLastInterval
    self.uglySide.call(
        'ritual_set_30QNmeaPositionInfoSourcePrivate22m_noUpdateLastInterva'
        'l',
        value,
    )

  @m_updateTimeoutSent.SET
  def _setM_updateTimeoutSent(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QNmeaPositionInfoSourcePrivate::m_updateTimeoutSent'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_updateTimeoutSent', value, bool)
    #  writes the data member bool
    #      QNmeaPositionInfoSourcePrivate::m_updateTimeoutSent
    self.uglySide.call(
        'ritual_set_30QNmeaPositionInfoSourcePrivate19m_updateTimeoutSent',
        value,
    )

  @m_connectedReadyRead.SET
  def _setM_connectedReadyRead(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QNmeaPositionInfoSourcePrivate::m_connectedReadyRead'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_connectedReadyRead', value, bool)
    #  writes the data member bool
    #      QNmeaPositionInfoSourcePrivate::m_connectedReadyRead
    self.uglySide.call(
        'ritual_set_30QNmeaPositionInfoSourcePrivate20m_connectedReadyRead',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QNmeaPositionInfoSourcePrivate::QNmeaPositionInfoSourcePrivate(
    QNmeaPositionInfoSource *parent, QNmeaPositionInfoSource::UpdateMode
    updateMode)': leans on
    'QNmeaPositionInfoSourcePrivate::qt_metacall(QMetaObject::Call, int,
    void**)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QNmeaPositionInfoSourcePrivate.__init__' has no cute function "
        "yet. Qt's "
        "'QNmeaPositionInfoSourcePrivate::QNmeaPositionInfoSourcePrivate(QNm"
        "eaPositionInfoSource *parent, QNmeaPositionInfoSource::UpdateMode "
        "updateMode)': leans on "
        "'QNmeaPositionInfoSourcePrivate::qt_metacall(QMetaObject::Call, "
        "int, void**)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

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

  def stopUpdates(self) -> None:
    """
    Calls Qt's 'void QNmeaPositionInfoSourcePrivate::stopUpdates()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeapositioninfosourceprivate.html#stopUpdates
    """
    #  void QNmeaPositionInfoSourcePrivate::stopUpdates()
    self.uglySide.call(
        'ritual_ZN30QNmeaPositionInfoSourcePrivate11stopUpdatesEv',
    )

  @overload(QByteArrayView, QGeoPositionInfo)
  @overload(QByteArrayView, NoneType)
  def parsePosInfoFromNmeaData(
      self,
      data: QByteArrayView,
      posInfo: Optional[QGeoPositionInfo],
  ) -> Tuple[bool, bool]:
    """
    Calls Qt's 'bool
    QNmeaPositionInfoSourcePrivate::parsePosInfoFromNmeaData(QByteArrayView
    data, QGeoPositionInfo *posInfo, bool *hasFix)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeapositioninfosourceprivate.html

    Parameters
    ----------

    data : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    posInfo : Optional[QGeoPositionInfo]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Tuple[bool, bool]
      What Qt gave back. Then what Qt left in 'hasFix'.
    """
    #  bool QNmeaPositionInfoSourcePrivate::parsePosInfoFromNmeaData(
    #      QByteArrayView data, QGeoPositionInfo *posInfo, bool *hasFix)
    hasFix = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZN30QNmeaPositionInfoSourcePrivate24parsePosInfoFromNmeaDat'
        'aE14QByteArrayViewP16QGeoPositionInfoPb',
        self._valueOf(data), self._addressOf(posInfo),
        ctypes.addressof(hasFix),
    )
    return given, hasFix.value

  @overload(QGeoPositionInfo, bool)
  @overload(NoneType, bool)
  def notifyNewUpdate(
      self,
      update: Optional[QGeoPositionInfo],
      fixStatus: bool,
  ) -> None:
    """
    Calls Qt's 'void
    QNmeaPositionInfoSourcePrivate::notifyNewUpdate(QGeoPositionInfo *update,
    bool fixStatus)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeapositioninfosourceprivate.html

    Parameters
    ----------

    update : Optional[QGeoPositionInfo]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    fixStatus : bool
      Passed on as it is.
    """
    #  void QNmeaPositionInfoSourcePrivate::notifyNewUpdate(QGeoPositionInfo
    #      *update, bool fixStatus)
    self.uglySide.call(
        'ritual_ZN30QNmeaPositionInfoSourcePrivate15notifyNewUpdateEP16QGeo'
        'PositionInfob',
        self._addressOf(update), fixStatus,
    )

  def readyRead(self) -> None:
    """
    Calls Qt's 'void QNmeaPositionInfoSourcePrivate::readyRead()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeapositioninfosourceprivate.html#readyRead
    """
    #  void QNmeaPositionInfoSourcePrivate::readyRead()
    self.uglySide.call(
        'ritual_ZN30QNmeaPositionInfoSourcePrivate9readyReadEv',
    )

  @overload(QTimerEvent)
  @overload(NoneType)
  def timerEvent(self, event: Optional[QTimerEvent]) -> None:
    """
    Calls Qt's 'void QNmeaPositionInfoSourcePrivate::timerEvent(QTimerEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeapositioninfosourceprivate.html#timerEvent

    Parameters
    ----------

    event : Optional[QTimerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QNmeaPositionInfoSourcePrivate::timerEvent(QTimerEvent *event)
    ritual = (
        'ritual_ZN30QNmeaPositionInfoSourcePrivate10timerEventEP11QTimerEve'
        'nt')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN30QNmeaPositionInfoSourcePrivate10timerEventEP11QTi'
          'merEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  def emitPendingUpdate(self) -> None:
    """
    Calls Qt's 'void QNmeaPositionInfoSourcePrivate::emitPendingUpdate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeapositioninfosourceprivate.html
    """
    #  void QNmeaPositionInfoSourcePrivate::emitPendingUpdate()
    self.uglySide.call(
        'ritual_ZN30QNmeaPositionInfoSourcePrivate17emitPendingUpdateEv',
    )

  def sourceDataClosed(self) -> None:
    """
    Calls Qt's 'void QNmeaPositionInfoSourcePrivate::sourceDataClosed()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeapositioninfosourceprivate.html
    """
    #  void QNmeaPositionInfoSourcePrivate::sourceDataClosed()
    self.uglySide.call(
        'ritual_ZN30QNmeaPositionInfoSourcePrivate16sourceDataClosedEv',
    )

  def updateRequestTimeout(self) -> None:
    """
    Calls Qt's 'void QNmeaPositionInfoSourcePrivate::updateRequestTimeout()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeapositioninfosourceprivate.html
    """
    #  void QNmeaPositionInfoSourcePrivate::updateRequestTimeout()
    self.uglySide.call(
        'ritual_ZN30QNmeaPositionInfoSourcePrivate20updateRequestTimeoutEv',
    )

  def openSourceDevice(self) -> bool:
    """
    Calls Qt's 'bool QNmeaPositionInfoSourcePrivate::openSourceDevice()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeapositioninfosourceprivate.html
    """
    #  bool QNmeaPositionInfoSourcePrivate::openSourceDevice()
    return self.uglySide.call(
        'ritual_ZN30QNmeaPositionInfoSourcePrivate16openSourceDeviceEv',
    )

  def prepareSourceDevice(self) -> None:
    """
    Calls Qt's 'void QNmeaPositionInfoSourcePrivate::prepareSourceDevice()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeapositioninfosourceprivate.html
    """
    #  void QNmeaPositionInfoSourcePrivate::prepareSourceDevice()
    self.uglySide.call(
        'ritual_ZN30QNmeaPositionInfoSourcePrivate19prepareSourceDeviceEv',
    )

  @overload(QGeoPositionInfo)
  def emitUpdated(self, update: QGeoPositionInfo) -> None:
    """
    Calls Qt's 'void QNmeaPositionInfoSourcePrivate::emitUpdated(const
    QGeoPositionInfo &update)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeapositioninfosourceprivate.html#emitUpdated

    Parameters
    ----------

    update : QGeoPositionInfo
      Passed on as a value: Qt reads the C++ QGeoPositionInfo, which stays
      Python's own.
    """
    #  void QNmeaPositionInfoSourcePrivate::emitUpdated(const
    #      QGeoPositionInfo &update)
    self.uglySide.call(
        'ritual_ZN30QNmeaPositionInfoSourcePrivate11emitUpdatedERK16QGeoPos'
        'itionInfo',
        self._valueOf(update),
    )

  @staticmethod
  def initialize(*__, **_) -> Never:
    """
    Qt's 'bool QNmeaPositionInfoSourcePrivate::initialize()': leans on
    'QNmeaRealTimeReader::QNmeaRealTimeReader(
    QNmeaPositionInfoSourcePrivate*)', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QNmeaPositionInfoSourcePrivate.initialize' has no cute function "
        "yet. Qt's 'bool QNmeaPositionInfoSourcePrivate::initialize()': "
        "leans on "
        "'QNmeaRealTimeReader::QNmeaRealTimeReader(QNmeaPositionInfoSourcePr"
        "ivate*)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def requestUpdate(*__, **_) -> Never:
    """
    Qt's 'void QNmeaPositionInfoSourcePrivate::requestUpdate(int msec)':
    leans on 'QNmeaRealTimeReader::QNmeaRealTimeReader(
    QNmeaPositionInfoSourcePrivate*)', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QNmeaPositionInfoSourcePrivate.requestUpdate' has no cute "
        "function yet. Qt's 'void "
        "QNmeaPositionInfoSourcePrivate::requestUpdate(int msec)': leans on "
        "'QNmeaRealTimeReader::QNmeaRealTimeReader(QNmeaPositionInfoSourcePr"
        "ivate*)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def startUpdates(*__, **_) -> Never:
    """
    Qt's 'void QNmeaPositionInfoSourcePrivate::startUpdates()': leans on
    'QNmeaRealTimeReader::QNmeaRealTimeReader(
    QNmeaPositionInfoSourcePrivate*)', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QNmeaPositionInfoSourcePrivate.startUpdates' has no cute function "
        "yet. Qt's 'void QNmeaPositionInfoSourcePrivate::startUpdates()': "
        "leans on "
        "'QNmeaRealTimeReader::QNmeaRealTimeReader(QNmeaPositionInfoSourcePr"
        "ivate*)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")
