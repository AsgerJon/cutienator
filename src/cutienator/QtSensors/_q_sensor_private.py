"""
QSensorPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSensors/6.12.0/QtSensors/private/qsensor_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QSensorPrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList, QObjectPrivate
from . import QSensor

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSensorPrivate(QObjectPrivate):
  """
  The cute side of Qt's QSensorPrivate: a plain Python object standing in
  front of one C++ QSensorPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QSensorPrivate is built
  on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSensorPrivate that has a ritual and that Python can
  call so far, 2 names in all: 'q_func', 'init'. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's QSensorPrivate that
  Python can read are attributes, 22 in all: 'identifier', 'type',
  'description', 'outputRanges', 'outputRange', 'dataRate', 'backend',
  'filters', 'active', 'busy', 'device_reading', 'filter_reading',
  'cache_reading', 'error', 'alwaysOn', 'skipDuplicates',
  'axesOrientationMode', 'currentOrientation', 'userOrientation',
  'bufferSize', 'maxBufferSize', 'efficientBufferSize'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QSensor *QSensorPrivate::q_func() const': takes in Python
    what 'QSensor *QSensorPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QSensorPrivate is created at the first use, not by
    'QSensorPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSensorPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSensorPrivate'

  #  A C++ QSensorPrivate Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSensorPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSensorPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  identifier = Field()
  type = Field()
  description = Field()
  outputRanges = Field()
  outputRange = Field()
  dataRate = Field()
  backend = Field()
  filters = Field()
  active = Field()
  busy = Field()
  device_reading = Field()
  filter_reading = Field()
  cache_reading = Field()
  error = Field()
  alwaysOn = Field()
  skipDuplicates = Field()
  axesOrientationMode = Field()
  currentOrientation = Field()
  userOrientation = Field()
  bufferSize = Field()
  maxBufferSize = Field()
  efficientBufferSize = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @identifier.GET
  def _getIdentifier(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QSensorPrivate::identifier' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSensorPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray QSensorPrivate::identifier
    address = self.uglySide.call('ritual_get_14QSensorPrivate10identifier')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @type.GET
  def _getType(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QSensorPrivate::type' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QSensorPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray QSensorPrivate::type
    address = self.uglySide.call('ritual_get_14QSensorPrivate4type')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @description.GET
  def _getDescription(self) -> str:
    """
    Reads Qt's data member 'QString QSensorPrivate::description'.
    """
    #  reads the data member QString QSensorPrivate::description
    return self.uglySide.call('ritual_get_14QSensorPrivate11description')

  @outputRanges.GET
  def _getOutputRanges(self) -> QList[qoutputrange]:
    """
    Reads Qt's data member 'qoutputrangelist QSensorPrivate::outputRanges' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSensorPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member qoutputrangelist QSensorPrivate::outputRanges
    address = self.uglySide.call('ritual_get_14QSensorPrivate12outputRanges')
    from . import qoutputrange
    return QList[qoutputrange]._cuteInside(address, self)

  @outputRange.GET
  def _getOutputRange(self) -> int:
    """
    Reads Qt's data member 'int QSensorPrivate::outputRange'.
    """
    #  reads the data member int QSensorPrivate::outputRange
    return self.uglySide.call('ritual_get_14QSensorPrivate11outputRange')

  @dataRate.GET
  def _getDataRate(self) -> int:
    """
    Reads Qt's data member 'int QSensorPrivate::dataRate'.
    """
    #  reads the data member int QSensorPrivate::dataRate
    return self.uglySide.call('ritual_get_14QSensorPrivate8dataRate')

  @backend.GET
  def _getBackend(self) -> Optional[QSensorBackend]:
    """
    Reads Qt's data member 'QSensorBackend * QSensorPrivate::backend'.
    """
    #  reads the data member QSensorBackend * QSensorPrivate::backend
    address = self.uglySide.call('ritual_get_14QSensorPrivate7backend')
    from . import QSensorBackend
    return QSensorBackend._cuteAt(address)

  @filters.GET
  def _getFilters(self) -> QList[QSensorFilter]:
    """
    Reads Qt's data member 'QFilterList QSensorPrivate::filters' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSensorPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QFilterList QSensorPrivate::filters
    address = self.uglySide.call('ritual_get_14QSensorPrivate7filters')
    from . import QSensorFilter
    return QList[QSensorFilter]._cuteInside(address, self)

  @active.GET
  def _getActive(self) -> bool:
    """
    Reads Qt's data member 'bool QSensorPrivate::active'.
    """
    #  reads the data member bool QSensorPrivate::active
    return self.uglySide.call('ritual_get_14QSensorPrivate6active')

  @busy.GET
  def _getBusy(self) -> bool:
    """
    Reads Qt's data member 'bool QSensorPrivate::busy'.
    """
    #  reads the data member bool QSensorPrivate::busy
    return self.uglySide.call('ritual_get_14QSensorPrivate4busy')

  @device_reading.GET
  def _getDevice_reading(self) -> Optional[QSensorReading]:
    """
    Reads Qt's data member 'QSensorReading * QSensorPrivate::device_reading'.
    """
    #  reads the data member QSensorReading * QSensorPrivate::device_reading
    address = self.uglySide.call(
        'ritual_get_14QSensorPrivate14device_reading',
    )
    from . import QSensorReading
    return QSensorReading._cuteAt(address)

  @filter_reading.GET
  def _getFilter_reading(self) -> Optional[QSensorReading]:
    """
    Reads Qt's data member 'QSensorReading * QSensorPrivate::filter_reading'.
    """
    #  reads the data member QSensorReading * QSensorPrivate::filter_reading
    address = self.uglySide.call(
        'ritual_get_14QSensorPrivate14filter_reading',
    )
    from . import QSensorReading
    return QSensorReading._cuteAt(address)

  @cache_reading.GET
  def _getCache_reading(self) -> Optional[QSensorReading]:
    """
    Reads Qt's data member 'QSensorReading * QSensorPrivate::cache_reading'.
    """
    #  reads the data member QSensorReading * QSensorPrivate::cache_reading
    address = self.uglySide.call(
        'ritual_get_14QSensorPrivate13cache_reading',
    )
    from . import QSensorReading
    return QSensorReading._cuteAt(address)

  @error.GET
  def _getError(self) -> int:
    """
    Reads Qt's data member 'int QSensorPrivate::error'.
    """
    #  reads the data member int QSensorPrivate::error
    return self.uglySide.call('ritual_get_14QSensorPrivate5error')

  @alwaysOn.GET
  def _getAlwaysOn(self) -> bool:
    """
    Reads Qt's data member 'bool QSensorPrivate::alwaysOn'.
    """
    #  reads the data member bool QSensorPrivate::alwaysOn
    return self.uglySide.call('ritual_get_14QSensorPrivate8alwaysOn')

  @skipDuplicates.GET
  def _getSkipDuplicates(self) -> bool:
    """
    Reads Qt's data member 'bool QSensorPrivate::skipDuplicates'.
    """
    #  reads the data member bool QSensorPrivate::skipDuplicates
    return self.uglySide.call('ritual_get_14QSensorPrivate14skipDuplicates')

  @axesOrientationMode.GET
  def _getAxesOrientationMode(self) -> QSensor.AxesOrientationMode:
    """
    Reads Qt's data member 'QSensor::AxesOrientationMode
    QSensorPrivate::axesOrientationMode'.
    """
    #  reads the data member QSensor::AxesOrientationMode
    #      QSensorPrivate::axesOrientationMode
    return QSensor.AxesOrientationMode(self.uglySide.call(
        'ritual_get_14QSensorPrivate19axesOrientationMode',
    ))

  @currentOrientation.GET
  def _getCurrentOrientation(self) -> int:
    """
    Reads Qt's data member 'int QSensorPrivate::currentOrientation'.
    """
    #  reads the data member int QSensorPrivate::currentOrientation
    return self.uglySide.call(
        'ritual_get_14QSensorPrivate18currentOrientation',
    )

  @userOrientation.GET
  def _getUserOrientation(self) -> int:
    """
    Reads Qt's data member 'int QSensorPrivate::userOrientation'.
    """
    #  reads the data member int QSensorPrivate::userOrientation
    return self.uglySide.call('ritual_get_14QSensorPrivate15userOrientation')

  @bufferSize.GET
  def _getBufferSize(self) -> int:
    """
    Reads Qt's data member 'int QSensorPrivate::bufferSize'.
    """
    #  reads the data member int QSensorPrivate::bufferSize
    return self.uglySide.call('ritual_get_14QSensorPrivate10bufferSize')

  @maxBufferSize.GET
  def _getMaxBufferSize(self) -> int:
    """
    Reads Qt's data member 'int QSensorPrivate::maxBufferSize'.
    """
    #  reads the data member int QSensorPrivate::maxBufferSize
    return self.uglySide.call('ritual_get_14QSensorPrivate13maxBufferSize')

  @efficientBufferSize.GET
  def _getEfficientBufferSize(self) -> int:
    """
    Reads Qt's data member 'int QSensorPrivate::efficientBufferSize'.
    """
    #  reads the data member int QSensorPrivate::efficientBufferSize
    return self.uglySide.call(
        'ritual_get_14QSensorPrivate19efficientBufferSize',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @identifier.SET
  def _setIdentifier(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QSensorPrivate::identifier'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('identifier', value, QByteArray)
    #  writes the data member QByteArray QSensorPrivate::identifier
    self.uglySide.call(
        'ritual_set_14QSensorPrivate10identifier', self._valueOf(value),
    )

  @type.SET
  def _setType(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QSensorPrivate::type'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('type', value, QByteArray)
    #  writes the data member QByteArray QSensorPrivate::type
    self.uglySide.call(
        'ritual_set_14QSensorPrivate4type', self._valueOf(value),
    )

  @description.SET
  def _setDescription(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSensorPrivate::description'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('description', value, str)
    #  writes the data member QString QSensorPrivate::description
    self.uglySide.call('ritual_set_14QSensorPrivate11description', value)

  @outputRanges.SET
  def _setOutputRanges(self, value: QList[qoutputrange]) -> None:
    """
    Writes Qt's data member 'qoutputrangelist QSensorPrivate::outputRanges'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import qoutputrange
    if isinstance(value, (list, tuple)):
      value = QList[qoutputrange](value)
    if not isinstance(value, QList[qoutputrange]):
      raise TypeException('outputRanges', value, QList[qoutputrange])
    #  writes the data member qoutputrangelist QSensorPrivate::outputRanges
    self.uglySide.call(
        'ritual_set_14QSensorPrivate12outputRanges', self._valueOf(value),
    )

  @outputRange.SET
  def _setOutputRange(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSensorPrivate::outputRange'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('outputRange', value, int)
    #  writes the data member int QSensorPrivate::outputRange
    self.uglySide.call('ritual_set_14QSensorPrivate11outputRange', value)

  @dataRate.SET
  def _setDataRate(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSensorPrivate::dataRate'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('dataRate', value, int)
    #  writes the data member int QSensorPrivate::dataRate
    self.uglySide.call('ritual_set_14QSensorPrivate8dataRate', value)

  @backend.SET
  def _setBackend(self, value: QSensorBackend) -> None:
    """
    Writes Qt's data member 'QSensorBackend * QSensorPrivate::backend'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSensorBackend
    if not isinstance(value, (QSensorBackend, NoneType)):
      raise TypeException('backend', value, QSensorBackend, NoneType)
    #  writes the data member QSensorBackend * QSensorPrivate::backend
    self.uglySide.call(
        'ritual_set_14QSensorPrivate7backend', self._addressOf(value),
    )

  @filters.SET
  def _setFilters(self, value: QList[QSensorFilter]) -> None:
    """
    Writes Qt's data member 'QFilterList QSensorPrivate::filters'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QSensorFilter
    if isinstance(value, (list, tuple)):
      value = QList[QSensorFilter](value)
    if not isinstance(value, QList[QSensorFilter]):
      raise TypeException('filters', value, QList[QSensorFilter])
    #  writes the data member QFilterList QSensorPrivate::filters
    self.uglySide.call(
        'ritual_set_14QSensorPrivate7filters', self._valueOf(value),
    )

  @active.SET
  def _setActive(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSensorPrivate::active'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('active', value, bool)
    #  writes the data member bool QSensorPrivate::active
    self.uglySide.call('ritual_set_14QSensorPrivate6active', value)

  @busy.SET
  def _setBusy(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSensorPrivate::busy'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('busy', value, bool)
    #  writes the data member bool QSensorPrivate::busy
    self.uglySide.call('ritual_set_14QSensorPrivate4busy', value)

  @device_reading.SET
  def _setDevice_reading(self, value: QSensorReading) -> None:
    """
    Writes Qt's data member 'QSensorReading *
    QSensorPrivate::device_reading'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSensorReading
    if not isinstance(value, (QSensorReading, NoneType)):
      raise TypeException('device_reading', value, QSensorReading, NoneType)
    #  writes the data member QSensorReading * QSensorPrivate::device_reading
    self.uglySide.call(
        'ritual_set_14QSensorPrivate14device_reading',
        self._addressOf(value),
    )

  @filter_reading.SET
  def _setFilter_reading(self, value: QSensorReading) -> None:
    """
    Writes Qt's data member 'QSensorReading *
    QSensorPrivate::filter_reading'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSensorReading
    if not isinstance(value, (QSensorReading, NoneType)):
      raise TypeException('filter_reading', value, QSensorReading, NoneType)
    #  writes the data member QSensorReading * QSensorPrivate::filter_reading
    self.uglySide.call(
        'ritual_set_14QSensorPrivate14filter_reading',
        self._addressOf(value),
    )

  @cache_reading.SET
  def _setCache_reading(self, value: QSensorReading) -> None:
    """
    Writes Qt's data member 'QSensorReading * QSensorPrivate::cache_reading'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSensorReading
    if not isinstance(value, (QSensorReading, NoneType)):
      raise TypeException('cache_reading', value, QSensorReading, NoneType)
    #  writes the data member QSensorReading * QSensorPrivate::cache_reading
    self.uglySide.call(
        'ritual_set_14QSensorPrivate13cache_reading', self._addressOf(value),
    )

  @error.SET
  def _setError(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSensorPrivate::error'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('error', value, int)
    #  writes the data member int QSensorPrivate::error
    self.uglySide.call('ritual_set_14QSensorPrivate5error', value)

  @alwaysOn.SET
  def _setAlwaysOn(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSensorPrivate::alwaysOn'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('alwaysOn', value, bool)
    #  writes the data member bool QSensorPrivate::alwaysOn
    self.uglySide.call('ritual_set_14QSensorPrivate8alwaysOn', value)

  @skipDuplicates.SET
  def _setSkipDuplicates(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSensorPrivate::skipDuplicates'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('skipDuplicates', value, bool)
    #  writes the data member bool QSensorPrivate::skipDuplicates
    self.uglySide.call('ritual_set_14QSensorPrivate14skipDuplicates', value)

  @axesOrientationMode.SET
  def _setAxesOrientationMode(
      self,
      value: QSensor.AxesOrientationMode,
  ) -> None:
    """
    Writes Qt's data member 'QSensor::AxesOrientationMode
    QSensorPrivate::axesOrientationMode'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QSensor.AxesOrientationMode):
      raise TypeException(
          'axesOrientationMode', value, QSensor.AxesOrientationMode)
    #  writes the data member QSensor::AxesOrientationMode
    #      QSensorPrivate::axesOrientationMode
    self.uglySide.call(
        'ritual_set_14QSensorPrivate19axesOrientationMode', value.value,
    )

  @currentOrientation.SET
  def _setCurrentOrientation(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSensorPrivate::currentOrientation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentOrientation', value, int)
    #  writes the data member int QSensorPrivate::currentOrientation
    self.uglySide.call(
        'ritual_set_14QSensorPrivate18currentOrientation', value,
    )

  @userOrientation.SET
  def _setUserOrientation(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSensorPrivate::userOrientation'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('userOrientation', value, int)
    #  writes the data member int QSensorPrivate::userOrientation
    self.uglySide.call('ritual_set_14QSensorPrivate15userOrientation', value)

  @bufferSize.SET
  def _setBufferSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSensorPrivate::bufferSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bufferSize', value, int)
    #  writes the data member int QSensorPrivate::bufferSize
    self.uglySide.call('ritual_set_14QSensorPrivate10bufferSize', value)

  @maxBufferSize.SET
  def _setMaxBufferSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSensorPrivate::maxBufferSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maxBufferSize', value, int)
    #  writes the data member int QSensorPrivate::maxBufferSize
    self.uglySide.call('ritual_set_14QSensorPrivate13maxBufferSize', value)

  @efficientBufferSize.SET
  def _setEfficientBufferSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSensorPrivate::efficientBufferSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('efficientBufferSize', value, int)
    #  writes the data member int QSensorPrivate::efficientBufferSize
    self.uglySide.call(
        'ritual_set_14QSensorPrivate19efficientBufferSize', value,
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSensorPrivate::QSensorPrivate()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsensorprivate.html#QSensorPrivate
    """
    #  QSensorPrivate::QSensorPrivate()
    self._noteCreation(QSensorPrivate, lambda: Rituals.callFrom(
        'QtSensors', 'ritual_ZN14QSensorPrivateC1Ev',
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

  def q_func(self) -> Optional[QSensor]:
    """
    Calls Qt's 'QSensor *QSensorPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qsensorprivate.html#q_func

    Returns
    -------

    Optional[QSensor]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSensor *QSensorPrivate::q_func()
    address = self.uglySide.call('ritual_ZN14QSensorPrivate6q_funcEv')
    return QSensor._cuteAt(address)

  @overload(QByteArray)
  def init(self, sensorType: QByteArray) -> None:
    """
    Calls Qt's 'void QSensorPrivate::init(const QByteArray &sensorType)'.

    Qt's own words: https://doc.qt.io/qt-6/qsensorprivate.html#init

    Parameters
    ----------

    sensorType : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QSensorPrivate::init(const QByteArray &sensorType)
    self.uglySide.call(
        'ritual_ZN14QSensorPrivate4initERK10QByteArray',
        self._valueOf(sensorType),
    )
