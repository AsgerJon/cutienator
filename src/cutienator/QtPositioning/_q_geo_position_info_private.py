"""
QGeoPositionInfoPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtPositioning/6.12.0/QtPositioning/private/qgeopositioninfo_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QGeoPositionInfoPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin
from ..occult import Rituals
from ..QtCore import QHash, QSharedData
from . import QGeoPositionInfo

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QGeoPositionInfoPrivate(QSharedData):
  """
  The cute side of Qt's QGeoPositionInfoPrivate: a plain Python object
  standing in front of one C++ QGeoPositionInfoPrivate.

  It is built on the cute 'QSharedData', as Qt's QGeoPositionInfoPrivate is
  built on Qt's QSharedData, and has everything that class has.

  C++ hands a QGeoPositionInfoPrivate around as a copy, so every C++
  QGeoPositionInfoPrivate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QGeoPositionInfoPrivate that has a ritual and that
  Python can call so far, 2 names in all: '__eq__', 'get'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QGeoPositionInfoPrivate that Python can read are attributes, 3 in all:
  'timestamp', 'coord', 'doubleAttribs'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGeoPositionInfoPrivate::~QGeoPositionInfoPrivate()': the
    destructor: Python removes its C++ QGeoPositionInfoPrivate by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ QGeoPositionInfoPrivate is created at the first use, not by
    'QGeoPositionInfoPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGeoPositionInfoPrivate back gives a copy the ritual
    made for Python, in a new cute QGeoPositionInfoPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QGeoPositionInfo)
  def get(info: QGeoPositionInfo) -> Optional[QGeoPositionInfoPrivate]:
    """
    Calls Qt's 'QGeoPositionInfoPrivate *QGeoPositionInfoPrivate::get(const
    QGeoPositionInfo &info)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopositioninfoprivate.html#get

    Parameters
    ----------

    info : QGeoPositionInfo
      Passed on as a value: Qt reads the C++ QGeoPositionInfo, which stays
      Python's own.

    Returns
    -------

    Optional[QGeoPositionInfoPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGeoPositionInfoPrivate *QGeoPositionInfoPrivate::get(const
    #      QGeoPositionInfo &info)
    address = Rituals.callFrom(
        'QtPositioning',
        'ritual_ZN23QGeoPositionInfoPrivate3getERK16QGeoPositionInfo',
        CuteMixin._valueOf(info),
    )
    return QGeoPositionInfoPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoPositionInfoPrivate'

  #  Qt's '~QGeoPositionInfoPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QGeoPositionInfoPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QGeoPositionInfoPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGeoPositionInfoPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  timestamp = Field()
  coord = Field()
  doubleAttribs = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @timestamp.GET
  def _getTimestamp(self) -> QDateTime:
    """
    Reads Qt's data member 'QDateTime QGeoPositionInfoPrivate::timestamp' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGeoPositionInfoPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QDateTime QGeoPositionInfoPrivate::timestamp
    address = self.uglySide.call(
        'ritual_get_23QGeoPositionInfoPrivate9timestamp',
    )
    from ..QtCore import QDateTime
    return QDateTime._cuteInside(address, self)

  @coord.GET
  def _getCoord(self) -> QGeoCoordinate:
    """
    Reads Qt's data member 'QGeoCoordinate QGeoPositionInfoPrivate::coord' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGeoPositionInfoPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QGeoCoordinate QGeoPositionInfoPrivate::coord
    address = self.uglySide.call(
        'ritual_get_23QGeoPositionInfoPrivate5coord',
    )
    from . import QGeoCoordinate
    return QGeoCoordinate._cuteInside(address, self)

  @doubleAttribs.GET
  def _getDoubleAttribs(self) -> QHash[QGeoPositionInfo.Attribute, float]:
    """
    Reads Qt's data member 'QHash<QGeoPositionInfo::Attribute, qreal>
    QGeoPositionInfoPrivate::doubleAttribs' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QGeoPositionInfoPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<QGeoPositionInfo::Attribute, qreal>
    #      QGeoPositionInfoPrivate::doubleAttribs
    address = self.uglySide.call(
        'ritual_get_23QGeoPositionInfoPrivate13doubleAttribs',
    )
    return QHash[QGeoPositionInfo.Attribute, float]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @timestamp.SET
  def _setTimestamp(self, value: QDateTime) -> None:
    """
    Writes Qt's data member 'QDateTime QGeoPositionInfoPrivate::timestamp'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QDateTime
    if not isinstance(value, QDateTime):
      raise TypeException('timestamp', value, QDateTime)
    #  writes the data member QDateTime QGeoPositionInfoPrivate::timestamp
    self.uglySide.call(
        'ritual_set_23QGeoPositionInfoPrivate9timestamp',
        self._valueOf(value),
    )

  @coord.SET
  def _setCoord(self, value: QGeoCoordinate) -> None:
    """
    Writes Qt's data member 'QGeoCoordinate QGeoPositionInfoPrivate::coord'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QGeoCoordinate
    if not isinstance(value, QGeoCoordinate):
      raise TypeException('coord', value, QGeoCoordinate)
    #  writes the data member QGeoCoordinate QGeoPositionInfoPrivate::coord
    self.uglySide.call(
        'ritual_set_23QGeoPositionInfoPrivate5coord', self._valueOf(value),
    )

  @doubleAttribs.SET
  def _setDoubleAttribs(
      self,
      value: QHash[QGeoPositionInfo.Attribute, float],
  ) -> None:
    """
    Writes Qt's data member 'QHash<QGeoPositionInfo::Attribute, qreal>
    QGeoPositionInfoPrivate::doubleAttribs'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QHash[QGeoPositionInfo.Attribute, float](value)
    if not isinstance(value, QHash[QGeoPositionInfo.Attribute, float]):
      raise TypeException(
          'doubleAttribs', value, QHash[QGeoPositionInfo.Attribute, float])
    #  writes the data member QHash<QGeoPositionInfo::Attribute, qreal>
    #      QGeoPositionInfoPrivate::doubleAttribs
    self.uglySide.call(
        'ritual_set_23QGeoPositionInfoPrivate13doubleAttribs',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGeoPositionInfoPrivate:
    """
    Gives a new QGeoPositionInfoPrivate made by Qt's copy constructor: a C++
    QGeoPositionInfoPrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QGeoPositionInfoPrivate(self)

  def __deepcopy__(self, memo: dict) -> QGeoPositionInfoPrivate:
    """As '__copy__': C++ copies a QGeoPositionInfoPrivate whole."""
    return QGeoPositionInfoPrivate(self)

  @overload(THIS)
  def __eq__(self, other: QGeoPositionInfoPrivate) -> bool:
    """
    Calls Qt's 'bool QGeoPositionInfoPrivate::operator==(const
    QGeoPositionInfoPrivate &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopositioninfoprivate.html#operator==

    Parameters
    ----------

    other : QGeoPositionInfoPrivate
      Passed on as a value: Qt reads the C++ QGeoPositionInfoPrivate, which
      stays Python's own.
    """
    #  bool QGeoPositionInfoPrivate::operator==(const QGeoPositionInfoPrivate
    #      &other) const
    return self.uglySide.call(
        'ritual_ZNK23QGeoPositionInfoPrivateeqERKS_', self._valueOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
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
    Notes what was given, for Qt's
    'QGeoPositionInfoPrivate::QGeoPositionInfoPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopositioninfoprivate.html
    """
    #  QGeoPositionInfoPrivate::QGeoPositionInfoPrivate()
    self._noteCreation(QGeoPositionInfoPrivate, lambda: Rituals.callFrom(
        'QtPositioning', 'ritual_ZN23QGeoPositionInfoPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QGeoPositionInfoPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QGeoPositionInfoPrivate::QGeoPositionInfoPrivate(const
    QGeoPositionInfoPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopositioninfoprivate.html

    Parameters
    ----------

    other : QGeoPositionInfoPrivate
      Passed on as a value: Qt reads the C++ QGeoPositionInfoPrivate, which
      stays Python's own.
    """
    #  QGeoPositionInfoPrivate::QGeoPositionInfoPrivate(const
    #      QGeoPositionInfoPrivate &other)
    self._noteCreation(QGeoPositionInfoPrivate, lambda: Rituals.callFrom(
        'QtPositioning', 'ritual_ZN23QGeoPositionInfoPrivateC1ERKS_',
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
