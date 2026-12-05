"""
QNmeaSatelliteInfoUpdate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtPositioning/6.12.0/QtPositioning/private/qnmeasatelliteinfosource_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QNmeaSatelliteInfoUpdate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList, QMap
from . import QGeoSatelliteInfo


class QNmeaSatelliteInfoUpdate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QNmeaSatelliteInfoUpdate: a plain Python object
  standing in front of one C++ QNmeaSatelliteInfoUpdate.

  C++ hands a QNmeaSatelliteInfoUpdate around as a copy, so every C++
  QNmeaSatelliteInfoUpdate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QNmeaSatelliteInfoUpdate that has a ritual and that
  Python can call so far, 10 names in all: 'allSatellitesInUse',
  'allSatellitesInView', 'setSatellitesInView', 'setSatellitesInUse',
  'consume', 'isFresh', 'clear', 'isValid', 'calculateValidInUse',
  'calculateValidInView'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QNmeaSatelliteInfoUpdate that Python
  can read are attributes, 7 in all: 'm_satellites',
  'm_satellitesInViewParsed', 'm_validInView', 'm_validInUse', 'm_fresh',
  'gsa', 'gsv'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QNmeaSatelliteInfoUpdate::~QNmeaSatelliteInfoUpdate()': the
    destructor: Python removes its C++ QNmeaSatelliteInfoUpdate by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QNmeaSatelliteInfoUpdate is created at the first use, not by
    'QNmeaSatelliteInfoUpdate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QNmeaSatelliteInfoUpdate back gives a copy the ritual
    made for Python, in a new cute QNmeaSatelliteInfoUpdate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNmeaSatelliteInfoUpdate'

  #  Qt's '~QNmeaSatelliteInfoUpdate()'. Naming it makes this a value class:
  #  Python owns every C++ QNmeaSatelliteInfoUpdate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QNmeaSatelliteInfoUpdateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QNmeaSatelliteInfoUpdate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_satellites = Field()
  m_satellitesInViewParsed = Field()
  m_validInView = Field()
  m_validInUse = Field()
  m_fresh = Field()
  gsa = Field()
  gsv = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_satellites.GET
  def _getM_satellites(
      self,
  ) -> QMap[QGeoSatelliteInfo.SatelliteSystem, SatelliteInfo]:
    """
    Reads Qt's data member 'QMap<QGeoSatelliteInfo::SatelliteSystem,
    SatelliteInfo> QNmeaSatelliteInfoUpdate::m_satellites' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QNmeaSatelliteInfoUpdate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QMap<QGeoSatelliteInfo::SatelliteSystem,
    #      SatelliteInfo> QNmeaSatelliteInfoUpdate::m_satellites
    address = self.uglySide.call(
        'ritual_get_24QNmeaSatelliteInfoUpdate12m_satellites',
    )
    from . import SatelliteInfo
    return QMap[QGeoSatelliteInfo.SatelliteSystem, SatelliteInfo]._cuteInside(address, self)

  @m_satellitesInViewParsed.GET
  def _getM_satellitesInViewParsed(self) -> QList[QGeoSatelliteInfo]:
    """
    Reads Qt's data member 'QList<QGeoSatelliteInfo>
    QNmeaSatelliteInfoUpdate::m_satellitesInViewParsed' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QNmeaSatelliteInfoUpdate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QGeoSatelliteInfo>
    #      QNmeaSatelliteInfoUpdate::m_satellitesInViewParsed
    address = self.uglySide.call(
        'ritual_get_24QNmeaSatelliteInfoUpdate24m_satellitesInViewParsed',
    )
    return QList[QGeoSatelliteInfo]._cuteInside(address, self)

  @m_validInView.GET
  def _getM_validInView(self) -> bool:
    """
    Reads Qt's data member 'bool QNmeaSatelliteInfoUpdate::m_validInView'.
    """
    #  reads the data member bool QNmeaSatelliteInfoUpdate::m_validInView
    return self.uglySide.call(
        'ritual_get_24QNmeaSatelliteInfoUpdate13m_validInView',
    )

  @m_validInUse.GET
  def _getM_validInUse(self) -> bool:
    """
    Reads Qt's data member 'bool QNmeaSatelliteInfoUpdate::m_validInUse'.
    """
    #  reads the data member bool QNmeaSatelliteInfoUpdate::m_validInUse
    return self.uglySide.call(
        'ritual_get_24QNmeaSatelliteInfoUpdate12m_validInUse',
    )

  @m_fresh.GET
  def _getM_fresh(self) -> bool:
    """
    Reads Qt's data member 'bool QNmeaSatelliteInfoUpdate::m_fresh'.
    """
    #  reads the data member bool QNmeaSatelliteInfoUpdate::m_fresh
    return self.uglySide.call(
        'ritual_get_24QNmeaSatelliteInfoUpdate7m_fresh',
    )

  @gsa.GET
  def _getGsa(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QNmeaSatelliteInfoUpdate::gsa' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QNmeaSatelliteInfoUpdate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QByteArray QNmeaSatelliteInfoUpdate::gsa
    address = self.uglySide.call('ritual_get_24QNmeaSatelliteInfoUpdate3gsa')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @gsv.GET
  def _getGsv(self) -> QList[QByteArray]:
    """
    Reads Qt's data member 'QList<QByteArray> QNmeaSatelliteInfoUpdate::gsv'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QNmeaSatelliteInfoUpdate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QList<QByteArray> QNmeaSatelliteInfoUpdate::gsv
    address = self.uglySide.call('ritual_get_24QNmeaSatelliteInfoUpdate3gsv')
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteInside(address, self)

  def allSatellitesInUse(self) -> QList[QGeoSatelliteInfo]:
    """
    Calls Qt's 'QList<QGeoSatelliteInfo>
    QNmeaSatelliteInfoUpdate::allSatellitesInUse() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeasatelliteinfoupdate.html#allSatellitesInUse

    Returns
    -------

    QList[QGeoSatelliteInfo]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QGeoSatelliteInfo>
    #      QNmeaSatelliteInfoUpdate::allSatellitesInUse() const
    address = self.uglySide.call(
        'ritual_ZNK24QNmeaSatelliteInfoUpdate18allSatellitesInUseEv',
    )
    return QList[QGeoSatelliteInfo]._cuteOwning(address)

  def allSatellitesInView(self) -> QList[QGeoSatelliteInfo]:
    """
    Calls Qt's 'QList<QGeoSatelliteInfo>
    QNmeaSatelliteInfoUpdate::allSatellitesInView() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeasatelliteinfoupdate.html#allSatellitesInView

    Returns
    -------

    QList[QGeoSatelliteInfo]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QGeoSatelliteInfo>
    #      QNmeaSatelliteInfoUpdate::allSatellitesInView() const
    address = self.uglySide.call(
        'ritual_ZNK24QNmeaSatelliteInfoUpdate19allSatellitesInViewEv',
    )
    return QList[QGeoSatelliteInfo]._cuteOwning(address)

  def isFresh(self) -> bool:
    """
    Calls Qt's 'bool QNmeaSatelliteInfoUpdate::isFresh() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeasatelliteinfoupdate.html#isFresh
    """
    #  bool QNmeaSatelliteInfoUpdate::isFresh() const
    return self.uglySide.call(
        'ritual_ZNK24QNmeaSatelliteInfoUpdate7isFreshEv',
    )

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QNmeaSatelliteInfoUpdate::isValid() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeasatelliteinfoupdate.html#isValid
    """
    #  bool QNmeaSatelliteInfoUpdate::isValid() const
    return self.uglySide.call(
        'ritual_ZNK24QNmeaSatelliteInfoUpdate7isValidEv',
    )

  def calculateValidInUse(self) -> bool:
    """
    Calls Qt's 'bool QNmeaSatelliteInfoUpdate::calculateValidInUse() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeasatelliteinfoupdate.html#calculateValidInUse
    """
    #  bool QNmeaSatelliteInfoUpdate::calculateValidInUse() const
    return self.uglySide.call(
        'ritual_ZNK24QNmeaSatelliteInfoUpdate19calculateValidInUseEv',
    )

  def calculateValidInView(self) -> bool:
    """
    Calls Qt's 'bool QNmeaSatelliteInfoUpdate::calculateValidInView() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeasatelliteinfoupdate.html#calculateValidInView
    """
    #  bool QNmeaSatelliteInfoUpdate::calculateValidInView() const
    return self.uglySide.call(
        'ritual_ZNK24QNmeaSatelliteInfoUpdate20calculateValidInViewEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_satellites.SET
  def _setM_satellites(
      self,
      value: QMap[QGeoSatelliteInfo.SatelliteSystem, SatelliteInfo],
  ) -> None:
    """
    Writes Qt's data member 'QMap<QGeoSatelliteInfo::SatelliteSystem,
    SatelliteInfo> QNmeaSatelliteInfoUpdate::m_satellites'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import SatelliteInfo
    if isinstance(value, (list, tuple)):
      value = QMap[QGeoSatelliteInfo.SatelliteSystem, SatelliteInfo](value)
    if not isinstance(value, QMap[QGeoSatelliteInfo.SatelliteSystem, SatelliteInfo]):
      raise TypeException(
          'm_satellites', value, QMap[QGeoSatelliteInfo.SatelliteSystem, SatelliteInfo])
    #  writes the data member QMap<QGeoSatelliteInfo::SatelliteSystem,
    #      SatelliteInfo> QNmeaSatelliteInfoUpdate::m_satellites
    self.uglySide.call(
        'ritual_set_24QNmeaSatelliteInfoUpdate12m_satellites',
        self._valueOf(value),
    )

  @m_satellitesInViewParsed.SET
  def _setM_satellitesInViewParsed(
      self,
      value: QList[QGeoSatelliteInfo],
  ) -> None:
    """
    Writes Qt's data member 'QList<QGeoSatelliteInfo>
    QNmeaSatelliteInfoUpdate::m_satellitesInViewParsed'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QGeoSatelliteInfo](value)
    if not isinstance(value, QList[QGeoSatelliteInfo]):
      raise TypeException(
          'm_satellitesInViewParsed', value, QList[QGeoSatelliteInfo])
    #  writes the data member QList<QGeoSatelliteInfo>
    #      QNmeaSatelliteInfoUpdate::m_satellitesInViewParsed
    self.uglySide.call(
        'ritual_set_24QNmeaSatelliteInfoUpdate24m_satellitesInViewParsed',
        self._valueOf(value),
    )

  @m_validInView.SET
  def _setM_validInView(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QNmeaSatelliteInfoUpdate::m_validInView'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_validInView', value, bool)
    #  writes the data member bool QNmeaSatelliteInfoUpdate::m_validInView
    self.uglySide.call(
        'ritual_set_24QNmeaSatelliteInfoUpdate13m_validInView', value,
    )

  @m_validInUse.SET
  def _setM_validInUse(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QNmeaSatelliteInfoUpdate::m_validInUse'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_validInUse', value, bool)
    #  writes the data member bool QNmeaSatelliteInfoUpdate::m_validInUse
    self.uglySide.call(
        'ritual_set_24QNmeaSatelliteInfoUpdate12m_validInUse', value,
    )

  @m_fresh.SET
  def _setM_fresh(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QNmeaSatelliteInfoUpdate::m_fresh'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_fresh', value, bool)
    #  writes the data member bool QNmeaSatelliteInfoUpdate::m_fresh
    self.uglySide.call(
        'ritual_set_24QNmeaSatelliteInfoUpdate7m_fresh', value,
    )

  @gsa.SET
  def _setGsa(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QNmeaSatelliteInfoUpdate::gsa'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('gsa', value, QByteArray)
    #  writes the data member QByteArray QNmeaSatelliteInfoUpdate::gsa
    self.uglySide.call(
        'ritual_set_24QNmeaSatelliteInfoUpdate3gsa', self._valueOf(value),
    )

  @gsv.SET
  def _setGsv(self, value: QList[QByteArray]) -> None:
    """
    Writes Qt's data member 'QList<QByteArray>
    QNmeaSatelliteInfoUpdate::gsv'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if isinstance(value, (list, tuple)):
      value = QList[QByteArray](value)
    if not isinstance(value, QList[QByteArray]):
      raise TypeException('gsv', value, QList[QByteArray])
    #  writes the data member QList<QByteArray> QNmeaSatelliteInfoUpdate::gsv
    self.uglySide.call(
        'ritual_set_24QNmeaSatelliteInfoUpdate3gsv', self._valueOf(value),
    )

  @overload(QGeoSatelliteInfo.SatelliteSystem, QList[QGeoSatelliteInfo])
  def setSatellitesInView(
      self,
      system: QGeoSatelliteInfo.SatelliteSystem,
      inView: QList[QGeoSatelliteInfo],
  ) -> None:
    """
    Calls Qt's 'void
    QNmeaSatelliteInfoUpdate::setSatellitesInView(QGeoSatelliteInfo::
    SatelliteSystem system, const QList<QGeoSatelliteInfo> &inView)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeasatelliteinfoupdate.html#setSatellitesInView

    Parameters
    ----------

    system : QGeoSatelliteInfo.SatelliteSystem
      Passed on as its number.

    inView : QList[QGeoSatelliteInfo]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QNmeaSatelliteInfoUpdate::setSatellitesInView(QGeoSatelliteInfo::
    #      SatelliteSystem system, const QList<QGeoSatelliteInfo> &inView)
    self.uglySide.call(
        'ritual_ZN24QNmeaSatelliteInfoUpdate19setSatellitesInViewEN17QGeoSa'
        'telliteInfo15SatelliteSystemERK5QListIS0_E',
        system.value, self._valueOf(inView),
    )

  @overload(QGeoSatelliteInfo.SatelliteSystem, QList[int])
  def setSatellitesInUse(
      self,
      system: QGeoSatelliteInfo.SatelliteSystem,
      inUse: QList[int],
  ) -> bool:
    """
    Calls Qt's 'bool
    QNmeaSatelliteInfoUpdate::setSatellitesInUse(QGeoSatelliteInfo::
    SatelliteSystem system, const QList<int> &inUse)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeasatelliteinfoupdate.html#setSatellitesInUse

    Parameters
    ----------

    system : QGeoSatelliteInfo.SatelliteSystem
      Passed on as its number.

    inUse : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  bool QNmeaSatelliteInfoUpdate::setSatellitesInUse(QGeoSatelliteInfo::
    #      SatelliteSystem system, const QList<int> &inUse)
    return self.uglySide.call(
        'ritual_ZN24QNmeaSatelliteInfoUpdate18setSatellitesInUseEN17QGeoSat'
        'elliteInfo15SatelliteSystemERK5QListIiE',
        system.value, self._valueOf(inUse),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QNmeaSatelliteInfoUpdate:
    """
    Gives a new QNmeaSatelliteInfoUpdate made by Qt's copy constructor: a C++
    QNmeaSatelliteInfoUpdate of its own, which Python owns, holding what this
    one holds.
    """
    return QNmeaSatelliteInfoUpdate(self)

  def __deepcopy__(self, memo: dict) -> QNmeaSatelliteInfoUpdate:
    """As '__copy__': C++ copies a QNmeaSatelliteInfoUpdate whole."""
    return QNmeaSatelliteInfoUpdate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QNmeaSatelliteInfoUpdate::QNmeaSatelliteInfoUpdate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeasatelliteinfoupdate.html
    """
    #  QNmeaSatelliteInfoUpdate::QNmeaSatelliteInfoUpdate()
    self._noteCreation(QNmeaSatelliteInfoUpdate, lambda: Rituals.callFrom(
        'QtPositioning', 'ritual_ZN24QNmeaSatelliteInfoUpdateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QNmeaSatelliteInfoUpdate) -> None:
    """
    Notes what was given, for Qt's
    'QNmeaSatelliteInfoUpdate::QNmeaSatelliteInfoUpdate(const
    QNmeaSatelliteInfoUpdate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeasatelliteinfoupdate.html

    Parameters
    ----------

    other : QNmeaSatelliteInfoUpdate
      Passed on as a value: Qt reads the C++ QNmeaSatelliteInfoUpdate, which
      stays Python's own.
    """
    #  QNmeaSatelliteInfoUpdate::QNmeaSatelliteInfoUpdate(const
    #      QNmeaSatelliteInfoUpdate &other)
    self._noteCreation(QNmeaSatelliteInfoUpdate, lambda: Rituals.callFrom(
        'QtPositioning', 'ritual_ZN24QNmeaSatelliteInfoUpdateC1ERKS_',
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

  def consume(self) -> None:
    """
    Calls Qt's 'void QNmeaSatelliteInfoUpdate::consume()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeasatelliteinfoupdate.html#consume
    """
    #  void QNmeaSatelliteInfoUpdate::consume()
    self.uglySide.call('ritual_ZN24QNmeaSatelliteInfoUpdate7consumeEv')

  def clear(self) -> None:
    """
    Calls Qt's 'void QNmeaSatelliteInfoUpdate::clear()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnmeasatelliteinfoupdate.html#clear
    """
    #  void QNmeaSatelliteInfoUpdate::clear()
    self.uglySide.call('ritual_ZN24QNmeaSatelliteInfoUpdate5clearEv')
