"""
QNmeaRealTimeReader binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtPositioning/6.12.0/QtPositioning/private/qnmeapositioninfosource_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QNmeaRealTimeReader to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from . import QNmeaReader

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QNmeaRealTimeReader(QNmeaReader):
  """
  The cute side of Qt's QNmeaRealTimeReader: a plain Python object standing
  in front of one C++ QNmeaRealTimeReader.

  It is built on the cute 'QNmeaReader', as Qt's QNmeaRealTimeReader is built
  on Qt's QNmeaReader, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QNmeaRealTimeReader that has a ritual and that
  Python can call so far, 2 names in all: 'readAvailableData',
  'notifyNewUpdate'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  QNmeaRealTimeReader that Python can read are attributes, 5 in all:
  'm_update', 'm_lastPushedTS', 'm_updateParsed', 'm_hasFix', 'm_pushDelay';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QNmeaRealTimeReader::~QNmeaRealTimeReader()': the destructor:
    Python never removes a C++ QNmeaRealTimeReader.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QNmeaRealTimeReader is created at the first use, not by
    'QNmeaRealTimeReader(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QNmeaRealTimeReader.
  - Each name of Qt's QNmeaRealTimeReader that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNmeaRealTimeReader'

  #  A C++ QNmeaRealTimeReader Python makes is of a C++ class of ours, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QNmeaRealTimeReader'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QNmeaRealTimeReader, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_update = Field()
  m_lastPushedTS = Field()
  m_updateParsed = Field()
  m_hasFix = Field()
  m_pushDelay = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_update.GET
  def _getM_update(self) -> QGeoPositionInfo:
    """
    Reads Qt's data member 'QGeoPositionInfo QNmeaRealTimeReader::m_update'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QNmeaRealTimeReader. It keeps this object alive
    while it is held.
    """
    #  reads the data member QGeoPositionInfo QNmeaRealTimeReader::m_update
    address = self.uglySide.call('ritual_get_19QNmeaRealTimeReader8m_update')
    from . import QGeoPositionInfo
    return QGeoPositionInfo._cuteInside(address, self)

  @m_lastPushedTS.GET
  def _getM_lastPushedTS(self) -> QDateTime:
    """
    Reads Qt's data member 'QDateTime QNmeaRealTimeReader::m_lastPushedTS' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QNmeaRealTimeReader. It keeps this object alive
    while it is held.
    """
    #  reads the data member QDateTime QNmeaRealTimeReader::m_lastPushedTS
    address = self.uglySide.call(
        'ritual_get_19QNmeaRealTimeReader14m_lastPushedTS',
    )
    from ..QtCore import QDateTime
    return QDateTime._cuteInside(address, self)

  @m_updateParsed.GET
  def _getM_updateParsed(self) -> bool:
    """
    Reads Qt's data member 'bool QNmeaRealTimeReader::m_updateParsed'.
    """
    #  reads the data member bool QNmeaRealTimeReader::m_updateParsed
    return self.uglySide.call(
        'ritual_get_19QNmeaRealTimeReader14m_updateParsed',
    )

  @m_hasFix.GET
  def _getM_hasFix(self) -> bool:
    """
    Reads Qt's data member 'bool QNmeaRealTimeReader::m_hasFix'.
    """
    #  reads the data member bool QNmeaRealTimeReader::m_hasFix
    return self.uglySide.call('ritual_get_19QNmeaRealTimeReader8m_hasFix')

  @m_pushDelay.GET
  def _getM_pushDelay(self) -> int:
    """
    Reads Qt's data member 'int QNmeaRealTimeReader::m_pushDelay'.
    """
    #  reads the data member int QNmeaRealTimeReader::m_pushDelay
    return self.uglySide.call(
        'ritual_get_19QNmeaRealTimeReader11m_pushDelay',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_update.SET
  def _setM_update(self, value: QGeoPositionInfo) -> None:
    """
    Writes Qt's data member 'QGeoPositionInfo QNmeaRealTimeReader::m_update'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QGeoPositionInfo
    if not isinstance(value, QGeoPositionInfo):
      raise TypeException('m_update', value, QGeoPositionInfo)
    #  writes the data member QGeoPositionInfo QNmeaRealTimeReader::m_update
    self.uglySide.call(
        'ritual_set_19QNmeaRealTimeReader8m_update', self._valueOf(value),
    )

  @m_lastPushedTS.SET
  def _setM_lastPushedTS(self, value: QDateTime) -> None:
    """
    Writes Qt's data member 'QDateTime QNmeaRealTimeReader::m_lastPushedTS'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QDateTime
    if not isinstance(value, QDateTime):
      raise TypeException('m_lastPushedTS', value, QDateTime)
    #  writes the data member QDateTime QNmeaRealTimeReader::m_lastPushedTS
    self.uglySide.call(
        'ritual_set_19QNmeaRealTimeReader14m_lastPushedTS',
        self._valueOf(value),
    )

  @m_updateParsed.SET
  def _setM_updateParsed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QNmeaRealTimeReader::m_updateParsed'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_updateParsed', value, bool)
    #  writes the data member bool QNmeaRealTimeReader::m_updateParsed
    self.uglySide.call(
        'ritual_set_19QNmeaRealTimeReader14m_updateParsed', value,
    )

  @m_hasFix.SET
  def _setM_hasFix(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QNmeaRealTimeReader::m_hasFix'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasFix', value, bool)
    #  writes the data member bool QNmeaRealTimeReader::m_hasFix
    self.uglySide.call('ritual_set_19QNmeaRealTimeReader8m_hasFix', value)

  @m_pushDelay.SET
  def _setM_pushDelay(self, value: int) -> None:
    """
    Writes Qt's data member 'int QNmeaRealTimeReader::m_pushDelay'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_pushDelay', value, int)
    #  writes the data member int QNmeaRealTimeReader::m_pushDelay
    self.uglySide.call(
        'ritual_set_19QNmeaRealTimeReader11m_pushDelay', value,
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
    Qt's
    'QNmeaRealTimeReader::QNmeaRealTimeReader(QNmeaPositionInfoSourcePrivate
    *sourcePrivate)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: unknown type name
    'QGeoPositionInfoPrivateNmea'; did you mean 'QGeoPositionInfoPrivate'?.
    """
    raise NotImplementedError(
        "'QNmeaRealTimeReader.__init__' has no cute function yet. Qt's "
        "'QNmeaRealTimeReader::QNmeaRealTimeReader(QNmeaPositionInfoSourcePr"
        "ivate *sourcePrivate)': Qt's library has no name for it, and its "
        "code in Qt's source does not compile apart from its file: unknown "
        "type name 'QGeoPositionInfoPrivateNmea'; did you mean "
        "'QGeoPositionInfoPrivate'?.")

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

  def readAvailableData(self) -> None:
    """
    Calls Qt's 'void QNmeaRealTimeReader::readAvailableData()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmearealtimereader.html#readAvailableData
    """
    #  void QNmeaRealTimeReader::readAvailableData()
    self.uglySide.call('ritual_ZN19QNmeaRealTimeReader17readAvailableDataEv')

  def notifyNewUpdate(self) -> None:
    """
    Calls Qt's 'void QNmeaRealTimeReader::notifyNewUpdate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmearealtimereader.html#notifyNewUpdate
    """
    #  void QNmeaRealTimeReader::notifyNewUpdate()
    self.uglySide.call('ritual_ZN19QNmeaRealTimeReader15notifyNewUpdateEv')
