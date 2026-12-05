"""
QNmeaSatelliteSimulationReader binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtPositioning/6.12.0/QtPositioning/private/qnmeasatelliteinfosource_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QNmeaSatelliteSimulationReader to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QNmeaSatelliteReader

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QNmeaSatelliteInfoSourcePrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QNmeaSatelliteInfoSourcePrivate = WAIT['QNmeaSatelliteInfoSourcePrivate']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QNmeaSatelliteSimulationReader(QNmeaSatelliteReader):
  """
  The cute side of Qt's QNmeaSatelliteSimulationReader: a plain Python object
  standing in front of one C++ QNmeaSatelliteSimulationReader.

  It is built on the cute 'QNmeaSatelliteReader', as Qt's
  QNmeaSatelliteSimulationReader is built on Qt's QNmeaSatelliteReader, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QNmeaSatelliteSimulationReader that has a ritual and
  that Python can call so far, 3 names in all: 'readAvailableData',
  'setUpdateInterval', 'updateInterval'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's
  QNmeaSatelliteSimulationReader that Python can read are attributes, 1 in
  all: 'm_updateInterval'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QNmeaSatelliteSimulationReader is created at the first use, not
    by 'QNmeaSatelliteSimulationReader(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QNmeaSatelliteSimulationReader.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNmeaSatelliteSimulationReader'

  #  What C++ makes a QNmeaSatelliteSimulationReader of, unasked, where a
  #  QNmeaSatelliteSimulationReader is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QNmeaSatelliteSimulationReader is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QNmeaSatelliteInfoSourcePrivate',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QNmeaSatelliteSimulationReader, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_updateInterval = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_updateInterval.GET
  def _getM_updateInterval(self) -> int:
    """
    Reads Qt's data member 'int
    QNmeaSatelliteSimulationReader::m_updateInterval'.
    """
    #  reads the data member int
    #      QNmeaSatelliteSimulationReader::m_updateInterval
    return self.uglySide.call(
        'ritual_get_30QNmeaSatelliteSimulationReader16m_updateInterval',
    )

  def updateInterval(self) -> int:
    """
    Calls Qt's 'int QNmeaSatelliteSimulationReader::updateInterval() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeasatellitesimulationreader.html#updateInterval
    """
    #  int QNmeaSatelliteSimulationReader::updateInterval() const
    return self.uglySide.call(
        'ritual_ZNK30QNmeaSatelliteSimulationReader14updateIntervalEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_updateInterval.SET
  def _setM_updateInterval(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QNmeaSatelliteSimulationReader::m_updateInterval'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_updateInterval', value, int)
    #  writes the data member int
    #      QNmeaSatelliteSimulationReader::m_updateInterval
    self.uglySide.call(
        'ritual_set_30QNmeaSatelliteSimulationReader16m_updateInterval',
        value,
    )

  @overload(int)
  def setUpdateInterval(self, msec: int) -> None:
    """
    Calls Qt's 'void QNmeaSatelliteSimulationReader::setUpdateInterval(int
    msec)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeasatellitesimulationreader.html

    Parameters
    ----------

    msec : int
      Passed on as it is.
    """
    #  void QNmeaSatelliteSimulationReader::setUpdateInterval(int msec)
    self.uglySide.call(
        'ritual_ZN30QNmeaSatelliteSimulationReader17setUpdateIntervalEi',
        msec,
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

  @overload(QNmeaSatelliteInfoSourcePrivate)
  @overload(NoneType)
  def __init__(
      self,
      sourcePrivate: Optional[QNmeaSatelliteInfoSourcePrivate],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QNmeaSatelliteSimulationReader::QNmeaSatelliteSimulationReader(
    QNmeaSatelliteInfoSourcePrivate *sourcePrivate)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeasatellitesimulationreader.html

    Parameters
    ----------

    sourcePrivate : Optional[QNmeaSatelliteInfoSourcePrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QNmeaSatelliteSimulationReader::QNmeaSatelliteSimulationReader(
    #      QNmeaSatelliteInfoSourcePrivate *sourcePrivate)
    self._noteCreation(
        QNmeaSatelliteSimulationReader, lambda: Rituals.callFrom(
            'QtPositioning',
            'ritual_ZN30QNmeaSatelliteSimulationReaderC1EP31QNmeaSatelliteI'
            'nfoSourcePrivate',
            self._addressOf(sourcePrivate),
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

  def readAvailableData(self) -> None:
    """
    Calls Qt's 'void QNmeaSatelliteSimulationReader::readAvailableData()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeasatellitesimulationreader.html
    """
    #  void QNmeaSatelliteSimulationReader::readAvailableData()
    ritual = 'ritual_ZN30QNmeaSatelliteSimulationReader17readAvailableDataEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN30QNmeaSatelliteSimulationReader17readAvailableData'
          'Ev')
    self.uglySide.call(ritual)
