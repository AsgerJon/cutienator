"""
QNmeaSatelliteInfoSourcePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtPositioning/6.12.0/QtPositioning/private/qnmeasatelliteinfosource_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QNmeaSatelliteInfoSourcePrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QObject
from . import QGeoSatelliteInfoSource, QNmeaSatelliteInfoSource

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject, QTimerEvent
  from . import QNmeaSatelliteInfoUpdate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QNmeaSatelliteInfoUpdate = WAIT['QNmeaSatelliteInfoUpdate']
  QTimerEvent = WAIT['QTimerEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QNmeaSatelliteInfoSourcePrivate(QObject):
  """
  The cute side of Qt's QNmeaSatelliteInfoSourcePrivate: a plain Python
  object standing in front of one C++ QNmeaSatelliteInfoSourcePrivate.

  It is built on the cute 'QObject', as Qt's QNmeaSatelliteInfoSourcePrivate
  is built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QNmeaSatelliteInfoSourcePrivate that has a ritual
  and that Python can call so far, 15 names in all: 'metaObject',
  'startUpdates', 'stopUpdates', 'requestUpdate', 'notifyNewUpdate',
  'processNmeaData', 'readyRead', 'emitPendingUpdate', 'sourceDataClosed',
  'updateRequestTimeout', 'openSourceDevice', 'initialize',
  'prepareSourceDevice', 'emitUpdated', 'timerEvent'. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's QNmeaSatelliteInfoSourcePrivate that Python can
  read are attributes, 13 in all: 'm_source', 'm_satelliteError', 'm_device',
  'm_pendingUpdate', 'm_lastUpdate', 'm_invokedStart',
  'm_noUpdateLastInterval', 'm_updateTimeoutSent', 'm_connectedReadyRead',
  'm_updateTimer', 'm_requestTimer', 'm_updateMode',
  'm_simulationUpdateInterval'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QNmeaSatelliteInfoSourcePrivate::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int QNmeaSatelliteInfoSourcePrivate::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's
    'QNmeaSatelliteInfoSourcePrivate::~QNmeaSatelliteInfoSourcePrivate()':
    the destructor: Python never removes a C++
    QNmeaSatelliteInfoSourcePrivate.
  - Qt's 'writes the data member QPointer<QIODevice>
    QNmeaSatelliteInfoSourcePrivate::m_device': a data member of a type
    Python has no way to hand over yet.

  What has no ritual
  ------------------

  4 of the 22 functions Qt declares: 2 not a gap; 2 leans on
  'QNmeaSatelliteInfoSourcePrivate.

  What to expect
  --------------

  - The C++ QNmeaSatelliteInfoSourcePrivate is created at the first use, not
    by 'QNmeaSatelliteInfoSourcePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QNmeaSatelliteInfoSourcePrivate.
  - Qt tells when it has removed the C++ QNmeaSatelliteInfoSourcePrivate.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QNmeaSatelliteInfoSourcePrivate that has no cute
    function yet, '__init__', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNmeaSatelliteInfoSourcePrivate'

  #  A C++ QNmeaSatelliteInfoSourcePrivate Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QNmeaSatelliteInfoSourcePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QNmeaSatelliteInfoSourcePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_source = Field()
  m_satelliteError = Field()
  m_device = Field()
  m_pendingUpdate = Field()
  m_lastUpdate = Field()
  m_invokedStart = Field()
  m_noUpdateLastInterval = Field()
  m_updateTimeoutSent = Field()
  m_connectedReadyRead = Field()
  m_updateTimer = Field()
  m_requestTimer = Field()
  m_updateMode = Field()
  m_simulationUpdateInterval = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_source.GET
  def _getM_source(self) -> Optional[QNmeaSatelliteInfoSource]:
    """
    Reads Qt's data member 'QNmeaSatelliteInfoSource *
    QNmeaSatelliteInfoSourcePrivate::m_source'.
    """
    #  reads the data member QNmeaSatelliteInfoSource *
    #      QNmeaSatelliteInfoSourcePrivate::m_source
    address = self.uglySide.call(
        'ritual_get_31QNmeaSatelliteInfoSourcePrivate8m_source',
    )
    return QNmeaSatelliteInfoSource._cuteAt(address)

  @m_satelliteError.GET
  def _getM_satelliteError(self) -> QGeoSatelliteInfoSource.Error:
    """
    Reads Qt's data member 'QGeoSatelliteInfoSource::Error
    QNmeaSatelliteInfoSourcePrivate::m_satelliteError'.
    """
    #  reads the data member QGeoSatelliteInfoSource::Error
    #      QNmeaSatelliteInfoSourcePrivate::m_satelliteError
    return QGeoSatelliteInfoSource.Error(self.uglySide.call(
        'ritual_get_31QNmeaSatelliteInfoSourcePrivate16m_satelliteError',
    ))

  @m_device.GET
  def _getM_device(self) -> Optional[QIODevice]:
    """
    Reads Qt's data member 'QPointer<QIODevice>
    QNmeaSatelliteInfoSourcePrivate::m_device'.
    """
    #  reads the data member QPointer<QIODevice>
    #      QNmeaSatelliteInfoSourcePrivate::m_device
    address = self.uglySide.call(
        'ritual_get_31QNmeaSatelliteInfoSourcePrivate8m_device',
    )
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

  @m_pendingUpdate.GET
  def _getM_pendingUpdate(self) -> QNmeaSatelliteInfoUpdate:
    """
    Reads Qt's data member 'QNmeaSatelliteInfoUpdate
    QNmeaSatelliteInfoSourcePrivate::m_pendingUpdate' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QNmeaSatelliteInfoSourcePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QNmeaSatelliteInfoUpdate
    #      QNmeaSatelliteInfoSourcePrivate::m_pendingUpdate
    address = self.uglySide.call(
        'ritual_get_31QNmeaSatelliteInfoSourcePrivate15m_pendingUpdate',
    )
    from . import QNmeaSatelliteInfoUpdate
    return QNmeaSatelliteInfoUpdate._cuteInside(address, self)

  @m_lastUpdate.GET
  def _getM_lastUpdate(self) -> QNmeaSatelliteInfoUpdate:
    """
    Reads Qt's data member 'QNmeaSatelliteInfoUpdate
    QNmeaSatelliteInfoSourcePrivate::m_lastUpdate' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QNmeaSatelliteInfoSourcePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QNmeaSatelliteInfoUpdate
    #      QNmeaSatelliteInfoSourcePrivate::m_lastUpdate
    address = self.uglySide.call(
        'ritual_get_31QNmeaSatelliteInfoSourcePrivate12m_lastUpdate',
    )
    from . import QNmeaSatelliteInfoUpdate
    return QNmeaSatelliteInfoUpdate._cuteInside(address, self)

  @m_invokedStart.GET
  def _getM_invokedStart(self) -> bool:
    """
    Reads Qt's data member 'bool
    QNmeaSatelliteInfoSourcePrivate::m_invokedStart'.
    """
    #  reads the data member bool
    #      QNmeaSatelliteInfoSourcePrivate::m_invokedStart
    return self.uglySide.call(
        'ritual_get_31QNmeaSatelliteInfoSourcePrivate14m_invokedStart',
    )

  @m_noUpdateLastInterval.GET
  def _getM_noUpdateLastInterval(self) -> bool:
    """
    Reads Qt's data member 'bool
    QNmeaSatelliteInfoSourcePrivate::m_noUpdateLastInterval'.
    """
    #  reads the data member bool
    #      QNmeaSatelliteInfoSourcePrivate::m_noUpdateLastInterval
    return self.uglySide.call(
        'ritual_get_31QNmeaSatelliteInfoSourcePrivate22m_noUpdateLastInterv'
        'al',
    )

  @m_updateTimeoutSent.GET
  def _getM_updateTimeoutSent(self) -> bool:
    """
    Reads Qt's data member 'bool
    QNmeaSatelliteInfoSourcePrivate::m_updateTimeoutSent'.
    """
    #  reads the data member bool
    #      QNmeaSatelliteInfoSourcePrivate::m_updateTimeoutSent
    return self.uglySide.call(
        'ritual_get_31QNmeaSatelliteInfoSourcePrivate19m_updateTimeoutSent',
    )

  @m_connectedReadyRead.GET
  def _getM_connectedReadyRead(self) -> bool:
    """
    Reads Qt's data member 'bool
    QNmeaSatelliteInfoSourcePrivate::m_connectedReadyRead'.
    """
    #  reads the data member bool
    #      QNmeaSatelliteInfoSourcePrivate::m_connectedReadyRead
    return self.uglySide.call(
        'ritual_get_31QNmeaSatelliteInfoSourcePrivate20m_connectedReadyRead',
    )

  @m_updateTimer.GET
  def _getM_updateTimer(self) -> Optional[QBasicTimer]:
    """
    Reads Qt's data member 'QBasicTimer *
    QNmeaSatelliteInfoSourcePrivate::m_updateTimer'.
    """
    #  reads the data member QBasicTimer *
    #      QNmeaSatelliteInfoSourcePrivate::m_updateTimer
    address = self.uglySide.call(
        'ritual_get_31QNmeaSatelliteInfoSourcePrivate13m_updateTimer',
    )
    from ..QtCore import QBasicTimer
    return QBasicTimer._cuteAt(address)

  @m_requestTimer.GET
  def _getM_requestTimer(self) -> Optional[QTimer]:
    """
    Reads Qt's data member 'QTimer *
    QNmeaSatelliteInfoSourcePrivate::m_requestTimer'.
    """
    #  reads the data member QTimer *
    #      QNmeaSatelliteInfoSourcePrivate::m_requestTimer
    address = self.uglySide.call(
        'ritual_get_31QNmeaSatelliteInfoSourcePrivate14m_requestTimer',
    )
    from ..QtCore import QTimer
    return QTimer._cuteAt(address)

  @m_updateMode.GET
  def _getM_updateMode(self) -> QNmeaSatelliteInfoSource.UpdateMode:
    """
    Reads Qt's data member 'QNmeaSatelliteInfoSource::UpdateMode
    QNmeaSatelliteInfoSourcePrivate::m_updateMode'.
    """
    #  reads the data member QNmeaSatelliteInfoSource::UpdateMode
    #      QNmeaSatelliteInfoSourcePrivate::m_updateMode
    return QNmeaSatelliteInfoSource.UpdateMode(self.uglySide.call(
        'ritual_get_31QNmeaSatelliteInfoSourcePrivate12m_updateMode',
    ))

  @m_simulationUpdateInterval.GET
  def _getM_simulationUpdateInterval(self) -> int:
    """
    Reads Qt's data member 'int
    QNmeaSatelliteInfoSourcePrivate::m_simulationUpdateInterval'.
    """
    #  reads the data member int
    #      QNmeaSatelliteInfoSourcePrivate::m_simulationUpdateInterval
    return self.uglySide.call(
        'ritual_get_31QNmeaSatelliteInfoSourcePrivate26m_simulationUpdateIn'
        'terval',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QNmeaSatelliteInfoSourcePrivate::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeasatelliteinfosourceprivate.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QNmeaSatelliteInfoSourcePrivate::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK31QNmeaSatelliteInfoSourcePrivate10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_source.SET
  def _setM_source(self, value: QNmeaSatelliteInfoSource) -> None:
    """
    Writes Qt's data member 'QNmeaSatelliteInfoSource *
    QNmeaSatelliteInfoSourcePrivate::m_source'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QNmeaSatelliteInfoSource, NoneType)):
      raise TypeException(
          'm_source', value, QNmeaSatelliteInfoSource, NoneType)
    #  writes the data member QNmeaSatelliteInfoSource *
    #      QNmeaSatelliteInfoSourcePrivate::m_source
    self.uglySide.call(
        'ritual_set_31QNmeaSatelliteInfoSourcePrivate8m_source',
        self._addressOf(value),
    )

  @m_satelliteError.SET
  def _setM_satelliteError(
      self,
      value: QGeoSatelliteInfoSource.Error,
  ) -> None:
    """
    Writes Qt's data member 'QGeoSatelliteInfoSource::Error
    QNmeaSatelliteInfoSourcePrivate::m_satelliteError'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QGeoSatelliteInfoSource.Error):
      raise TypeException(
          'm_satelliteError', value, QGeoSatelliteInfoSource.Error)
    #  writes the data member QGeoSatelliteInfoSource::Error
    #      QNmeaSatelliteInfoSourcePrivate::m_satelliteError
    self.uglySide.call(
        'ritual_set_31QNmeaSatelliteInfoSourcePrivate16m_satelliteError',
        value.value,
    )

  @m_pendingUpdate.SET
  def _setM_pendingUpdate(self, value: QNmeaSatelliteInfoUpdate) -> None:
    """
    Writes Qt's data member 'QNmeaSatelliteInfoUpdate
    QNmeaSatelliteInfoSourcePrivate::m_pendingUpdate'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QNmeaSatelliteInfoUpdate
    if not isinstance(value, QNmeaSatelliteInfoUpdate):
      raise TypeException('m_pendingUpdate', value, QNmeaSatelliteInfoUpdate)
    #  writes the data member QNmeaSatelliteInfoUpdate
    #      QNmeaSatelliteInfoSourcePrivate::m_pendingUpdate
    self.uglySide.call(
        'ritual_set_31QNmeaSatelliteInfoSourcePrivate15m_pendingUpdate',
        self._valueOf(value),
    )

  @m_lastUpdate.SET
  def _setM_lastUpdate(self, value: QNmeaSatelliteInfoUpdate) -> None:
    """
    Writes Qt's data member 'QNmeaSatelliteInfoUpdate
    QNmeaSatelliteInfoSourcePrivate::m_lastUpdate'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QNmeaSatelliteInfoUpdate
    if not isinstance(value, QNmeaSatelliteInfoUpdate):
      raise TypeException('m_lastUpdate', value, QNmeaSatelliteInfoUpdate)
    #  writes the data member QNmeaSatelliteInfoUpdate
    #      QNmeaSatelliteInfoSourcePrivate::m_lastUpdate
    self.uglySide.call(
        'ritual_set_31QNmeaSatelliteInfoSourcePrivate12m_lastUpdate',
        self._valueOf(value),
    )

  @m_invokedStart.SET
  def _setM_invokedStart(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QNmeaSatelliteInfoSourcePrivate::m_invokedStart'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_invokedStart', value, bool)
    #  writes the data member bool
    #      QNmeaSatelliteInfoSourcePrivate::m_invokedStart
    self.uglySide.call(
        'ritual_set_31QNmeaSatelliteInfoSourcePrivate14m_invokedStart',
        value,
    )

  @m_noUpdateLastInterval.SET
  def _setM_noUpdateLastInterval(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QNmeaSatelliteInfoSourcePrivate::m_noUpdateLastInterval'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_noUpdateLastInterval', value, bool)
    #  writes the data member bool
    #      QNmeaSatelliteInfoSourcePrivate::m_noUpdateLastInterval
    self.uglySide.call(
        'ritual_set_31QNmeaSatelliteInfoSourcePrivate22m_noUpdateLastInterv'
        'al',
        value,
    )

  @m_updateTimeoutSent.SET
  def _setM_updateTimeoutSent(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QNmeaSatelliteInfoSourcePrivate::m_updateTimeoutSent'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_updateTimeoutSent', value, bool)
    #  writes the data member bool
    #      QNmeaSatelliteInfoSourcePrivate::m_updateTimeoutSent
    self.uglySide.call(
        'ritual_set_31QNmeaSatelliteInfoSourcePrivate19m_updateTimeoutSent',
        value,
    )

  @m_connectedReadyRead.SET
  def _setM_connectedReadyRead(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QNmeaSatelliteInfoSourcePrivate::m_connectedReadyRead'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_connectedReadyRead', value, bool)
    #  writes the data member bool
    #      QNmeaSatelliteInfoSourcePrivate::m_connectedReadyRead
    self.uglySide.call(
        'ritual_set_31QNmeaSatelliteInfoSourcePrivate20m_connectedReadyRead',
        value,
    )

  @m_updateTimer.SET
  def _setM_updateTimer(self, value: QBasicTimer) -> None:
    """
    Writes Qt's data member 'QBasicTimer *
    QNmeaSatelliteInfoSourcePrivate::m_updateTimer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QBasicTimer
    if not isinstance(value, (QBasicTimer, NoneType)):
      raise TypeException('m_updateTimer', value, QBasicTimer, NoneType)
    #  writes the data member QBasicTimer *
    #      QNmeaSatelliteInfoSourcePrivate::m_updateTimer
    self.uglySide.call(
        'ritual_set_31QNmeaSatelliteInfoSourcePrivate13m_updateTimer',
        self._addressOf(value),
    )

  @m_requestTimer.SET
  def _setM_requestTimer(self, value: QTimer) -> None:
    """
    Writes Qt's data member 'QTimer *
    QNmeaSatelliteInfoSourcePrivate::m_requestTimer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QTimer
    if not isinstance(value, (QTimer, NoneType)):
      raise TypeException('m_requestTimer', value, QTimer, NoneType)
    #  writes the data member QTimer *
    #      QNmeaSatelliteInfoSourcePrivate::m_requestTimer
    self.uglySide.call(
        'ritual_set_31QNmeaSatelliteInfoSourcePrivate14m_requestTimer',
        self._addressOf(value),
    )

  @m_updateMode.SET
  def _setM_updateMode(
      self,
      value: QNmeaSatelliteInfoSource.UpdateMode,
  ) -> None:
    """
    Writes Qt's data member 'QNmeaSatelliteInfoSource::UpdateMode
    QNmeaSatelliteInfoSourcePrivate::m_updateMode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QNmeaSatelliteInfoSource.UpdateMode):
      raise TypeException(
          'm_updateMode', value, QNmeaSatelliteInfoSource.UpdateMode)
    #  writes the data member QNmeaSatelliteInfoSource::UpdateMode
    #      QNmeaSatelliteInfoSourcePrivate::m_updateMode
    self.uglySide.call(
        'ritual_set_31QNmeaSatelliteInfoSourcePrivate12m_updateMode',
        value.value,
    )

  @m_simulationUpdateInterval.SET
  def _setM_simulationUpdateInterval(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QNmeaSatelliteInfoSourcePrivate::m_simulationUpdateInterval'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_simulationUpdateInterval', value, int)
    #  writes the data member int
    #      QNmeaSatelliteInfoSourcePrivate::m_simulationUpdateInterval
    self.uglySide.call(
        'ritual_set_31QNmeaSatelliteInfoSourcePrivate26m_simulationUpdateIn'
        'terval',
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
    Qt's 'QNmeaSatelliteInfoSourcePrivate::QNmeaSatelliteInfoSourcePrivate(
    QNmeaSatelliteInfoSource *parent, QNmeaSatelliteInfoSource::UpdateMode
    updateMode)': leans on
    'QNmeaSatelliteInfoSourcePrivate::qt_metacall(QMetaObject::Call, int,
    void**)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QNmeaSatelliteInfoSourcePrivate.__init__' has no cute function "
        "yet. Qt's "
        "'QNmeaSatelliteInfoSourcePrivate::QNmeaSatelliteInfoSourcePrivate(Q"
        "NmeaSatelliteInfoSource *parent, "
        "QNmeaSatelliteInfoSource::UpdateMode updateMode)': leans on "
        "'QNmeaSatelliteInfoSourcePrivate::qt_metacall(QMetaObject::Call, "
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

  def startUpdates(self) -> None:
    """
    Calls Qt's 'void QNmeaSatelliteInfoSourcePrivate::startUpdates()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeasatelliteinfosourceprivate.html#startUpdates
    """
    #  void QNmeaSatelliteInfoSourcePrivate::startUpdates()
    self.uglySide.call(
        'ritual_ZN31QNmeaSatelliteInfoSourcePrivate12startUpdatesEv',
    )

  def stopUpdates(self) -> None:
    """
    Calls Qt's 'void QNmeaSatelliteInfoSourcePrivate::stopUpdates()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeasatelliteinfosourceprivate.html#stopUpdates
    """
    #  void QNmeaSatelliteInfoSourcePrivate::stopUpdates()
    self.uglySide.call(
        'ritual_ZN31QNmeaSatelliteInfoSourcePrivate11stopUpdatesEv',
    )

  @overload(int)
  def requestUpdate(self, msec: int) -> None:
    """
    Calls Qt's 'void QNmeaSatelliteInfoSourcePrivate::requestUpdate(int
    msec)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeasatelliteinfosourceprivate.html#requestUpdate

    Parameters
    ----------

    msec : int
      Passed on as it is.
    """
    #  void QNmeaSatelliteInfoSourcePrivate::requestUpdate(int msec)
    self.uglySide.call(
        'ritual_ZN31QNmeaSatelliteInfoSourcePrivate13requestUpdateEi', msec,
    )

  def notifyNewUpdate(self) -> None:
    """
    Calls Qt's 'void QNmeaSatelliteInfoSourcePrivate::notifyNewUpdate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeasatelliteinfosourceprivate.html
    """
    #  void QNmeaSatelliteInfoSourcePrivate::notifyNewUpdate()
    self.uglySide.call(
        'ritual_ZN31QNmeaSatelliteInfoSourcePrivate15notifyNewUpdateEv',
    )

  @overload(QNmeaSatelliteInfoUpdate)
  def processNmeaData(self, updateInfo: QNmeaSatelliteInfoUpdate) -> None:
    """
    Calls Qt's 'void
    QNmeaSatelliteInfoSourcePrivate::processNmeaData(QNmeaSatelliteInfoUpdate
    &updateInfo)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeasatelliteinfosourceprivate.html

    Parameters
    ----------

    updateInfo : QNmeaSatelliteInfoUpdate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QNmeaSatelliteInfoSourcePrivate::processNmeaData(
    #      QNmeaSatelliteInfoUpdate &updateInfo)
    self.uglySide.call(
        'ritual_ZN31QNmeaSatelliteInfoSourcePrivate15processNmeaDataER24QNm'
        'eaSatelliteInfoUpdate',
        self._addressOf(updateInfo),
    )

  def readyRead(self) -> None:
    """
    Calls Qt's 'void QNmeaSatelliteInfoSourcePrivate::readyRead()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeasatelliteinfosourceprivate.html#readyRead
    """
    #  void QNmeaSatelliteInfoSourcePrivate::readyRead()
    self.uglySide.call(
        'ritual_ZN31QNmeaSatelliteInfoSourcePrivate9readyReadEv',
    )

  def emitPendingUpdate(self) -> None:
    """
    Calls Qt's 'void QNmeaSatelliteInfoSourcePrivate::emitPendingUpdate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeasatelliteinfosourceprivate.html
    """
    #  void QNmeaSatelliteInfoSourcePrivate::emitPendingUpdate()
    self.uglySide.call(
        'ritual_ZN31QNmeaSatelliteInfoSourcePrivate17emitPendingUpdateEv',
    )

  def sourceDataClosed(self) -> None:
    """
    Calls Qt's 'void QNmeaSatelliteInfoSourcePrivate::sourceDataClosed()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeasatelliteinfosourceprivate.html
    """
    #  void QNmeaSatelliteInfoSourcePrivate::sourceDataClosed()
    self.uglySide.call(
        'ritual_ZN31QNmeaSatelliteInfoSourcePrivate16sourceDataClosedEv',
    )

  def updateRequestTimeout(self) -> None:
    """
    Calls Qt's 'void
    QNmeaSatelliteInfoSourcePrivate::updateRequestTimeout()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeasatelliteinfosourceprivate.html
    """
    #  void QNmeaSatelliteInfoSourcePrivate::updateRequestTimeout()
    self.uglySide.call(
        'ritual_ZN31QNmeaSatelliteInfoSourcePrivate20updateRequestTimeoutEv',
    )

  def openSourceDevice(self) -> bool:
    """
    Calls Qt's 'bool QNmeaSatelliteInfoSourcePrivate::openSourceDevice()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeasatelliteinfosourceprivate.html
    """
    #  bool QNmeaSatelliteInfoSourcePrivate::openSourceDevice()
    return self.uglySide.call(
        'ritual_ZN31QNmeaSatelliteInfoSourcePrivate16openSourceDeviceEv',
    )

  def initialize(self) -> bool:
    """
    Calls Qt's 'bool QNmeaSatelliteInfoSourcePrivate::initialize()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeasatelliteinfosourceprivate.html#initialize
    """
    #  bool QNmeaSatelliteInfoSourcePrivate::initialize()
    return self.uglySide.call(
        'ritual_ZN31QNmeaSatelliteInfoSourcePrivate10initializeEv',
    )

  def prepareSourceDevice(self) -> None:
    """
    Calls Qt's 'void QNmeaSatelliteInfoSourcePrivate::prepareSourceDevice()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeasatelliteinfosourceprivate.html
    """
    #  void QNmeaSatelliteInfoSourcePrivate::prepareSourceDevice()
    self.uglySide.call(
        'ritual_ZN31QNmeaSatelliteInfoSourcePrivate19prepareSourceDeviceEv',
    )

  @overload(QNmeaSatelliteInfoUpdate, bool)
  def emitUpdated(
      self,
      update: QNmeaSatelliteInfoUpdate,
      fromRequestUpdate: bool,
  ) -> bool:
    """
    Calls Qt's 'bool
    QNmeaSatelliteInfoSourcePrivate::emitUpdated(QNmeaSatelliteInfoUpdate
    &update, bool fromRequestUpdate)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeasatelliteinfosourceprivate.html#emitUpdated

    Parameters
    ----------

    update : QNmeaSatelliteInfoUpdate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    fromRequestUpdate : bool
      Passed on as it is.
    """
    #  bool QNmeaSatelliteInfoSourcePrivate::emitUpdated(
    #      QNmeaSatelliteInfoUpdate &update, bool fromRequestUpdate)
    return self.uglySide.call(
        'ritual_ZN31QNmeaSatelliteInfoSourcePrivate11emitUpdatedER24QNmeaSa'
        'telliteInfoUpdateb',
        self._addressOf(update), fromRequestUpdate,
    )

  @overload(QTimerEvent)
  @overload(NoneType)
  def timerEvent(self, event: Optional[QTimerEvent]) -> None:
    """
    Calls Qt's 'void QNmeaSatelliteInfoSourcePrivate::timerEvent(QTimerEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeasatelliteinfosourceprivate.html#timerEvent

    Parameters
    ----------

    event : Optional[QTimerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QNmeaSatelliteInfoSourcePrivate::timerEvent(QTimerEvent *event)
    ritual = (
        'ritual_ZN31QNmeaSatelliteInfoSourcePrivate10timerEventEP11QTimerEv'
        'ent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN31QNmeaSatelliteInfoSourcePrivate10timerEventEP11QT'
          'imerEvent')
    self.uglySide.call(ritual, self._addressOf(event))
