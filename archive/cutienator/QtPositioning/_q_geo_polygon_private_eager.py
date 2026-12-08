"""
QGeoPolygonPrivateEager binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtPositioning/6.12.0/QtPositioning/private/qgeopolygon_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QGeoPolygonPrivateEager to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QGeoPolygonPrivate, QGeoShapePrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QGeoCoordinate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGeoCoordinate = WAIT['QGeoCoordinate']


class QGeoPolygonPrivateEager(QGeoPolygonPrivate):
  """
  The cute side of Qt's QGeoPolygonPrivateEager: a plain Python object
  standing in front of one C++ QGeoPolygonPrivateEager.

  It is built on the cute 'QGeoPolygonPrivate', as Qt's
  QGeoPolygonPrivateEager is built on Qt's QGeoPolygonPrivate, and has
  everything that class has.

  C++ hands a QGeoPolygonPrivateEager around as a copy, so every C++
  QGeoPolygonPrivateEager behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QGeoPolygonPrivateEager that has a ritual and that
  Python can call so far, 5 names in all: 'clone', 'translate', 'markDirty',
  'addCoordinate', 'updateBoundingBox'. It can be made from Python, in 3
  ways; see '__init__'. The data members of Qt's QGeoPolygonPrivateEager that
  Python can read are attributes, 5 in all: 'm_deltaXs', 'm_minX', 'm_maxX',
  'm_minLati', 'm_maxLati'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGeoPolygonPrivateEager::~QGeoPolygonPrivateEager()': the
    destructor: Python removes its C++ QGeoPolygonPrivateEager by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ QGeoPolygonPrivateEager is created at the first use, not by
    'QGeoPolygonPrivateEager(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGeoPolygonPrivateEager back gives a copy the ritual
    made for Python, in a new cute QGeoPolygonPrivateEager.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoPolygonPrivateEager'

  #  Qt's '~QGeoPolygonPrivateEager()'. Naming it makes this a value class:
  #  Python owns every C++ QGeoPolygonPrivateEager behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QGeoPolygonPrivateEagerD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGeoPolygonPrivateEager, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_deltaXs = Field()
  m_minX = Field()
  m_maxX = Field()
  m_minLati = Field()
  m_maxLati = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_deltaXs.GET
  def _getM_deltaXs(self) -> QList[float]:
    """
    Reads Qt's data member 'QList<double> QGeoPolygonPrivateEager::m_deltaXs'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QGeoPolygonPrivateEager. It keeps this object
    alive while it is held.
    """
    #  reads the data member QList<double> QGeoPolygonPrivateEager::m_deltaXs
    address = self.uglySide.call(
        'ritual_get_23QGeoPolygonPrivateEager9m_deltaXs',
    )
    return QList[float]._cuteInside(address, self)

  @m_minX.GET
  def _getM_minX(self) -> float:
    """
    Reads Qt's data member 'double QGeoPolygonPrivateEager::m_minX'.
    """
    #  reads the data member double QGeoPolygonPrivateEager::m_minX
    return self.uglySide.call('ritual_get_23QGeoPolygonPrivateEager6m_minX')

  @m_maxX.GET
  def _getM_maxX(self) -> float:
    """
    Reads Qt's data member 'double QGeoPolygonPrivateEager::m_maxX'.
    """
    #  reads the data member double QGeoPolygonPrivateEager::m_maxX
    return self.uglySide.call('ritual_get_23QGeoPolygonPrivateEager6m_maxX')

  @m_minLati.GET
  def _getM_minLati(self) -> float:
    """
    Reads Qt's data member 'double QGeoPolygonPrivateEager::m_minLati'.
    """
    #  reads the data member double QGeoPolygonPrivateEager::m_minLati
    return self.uglySide.call(
        'ritual_get_23QGeoPolygonPrivateEager9m_minLati',
    )

  @m_maxLati.GET
  def _getM_maxLati(self) -> float:
    """
    Reads Qt's data member 'double QGeoPolygonPrivateEager::m_maxLati'.
    """
    #  reads the data member double QGeoPolygonPrivateEager::m_maxLati
    return self.uglySide.call(
        'ritual_get_23QGeoPolygonPrivateEager9m_maxLati',
    )

  def clone(self) -> Optional[QGeoShapePrivate]:
    """
    Calls Qt's 'QGeoShapePrivate *QGeoPolygonPrivateEager::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeopolygonprivateeager.html#clone

    Returns
    -------

    Optional[QGeoShapePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGeoShapePrivate *QGeoPolygonPrivateEager::clone() const
    address = self.uglySide.call(
        'ritual_ZNK23QGeoPolygonPrivateEager5cloneEv',
    )
    return QGeoShapePrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_deltaXs.SET
  def _setM_deltaXs(self, value: QList[float]) -> None:
    """
    Writes Qt's data member 'QList<double>
    QGeoPolygonPrivateEager::m_deltaXs'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[float](value)
    if not isinstance(value, QList[float]):
      raise TypeException('m_deltaXs', value, QList[float])
    #  writes the data member QList<double>
    #      QGeoPolygonPrivateEager::m_deltaXs
    self.uglySide.call(
        'ritual_set_23QGeoPolygonPrivateEager9m_deltaXs',
        self._valueOf(value),
    )

  @m_minX.SET
  def _setM_minX(self, value: float) -> None:
    """
    Writes Qt's data member 'double QGeoPolygonPrivateEager::m_minX'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_minX', value, int, float)
    #  writes the data member double QGeoPolygonPrivateEager::m_minX
    self.uglySide.call('ritual_set_23QGeoPolygonPrivateEager6m_minX', value)

  @m_maxX.SET
  def _setM_maxX(self, value: float) -> None:
    """
    Writes Qt's data member 'double QGeoPolygonPrivateEager::m_maxX'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_maxX', value, int, float)
    #  writes the data member double QGeoPolygonPrivateEager::m_maxX
    self.uglySide.call('ritual_set_23QGeoPolygonPrivateEager6m_maxX', value)

  @m_minLati.SET
  def _setM_minLati(self, value: float) -> None:
    """
    Writes Qt's data member 'double QGeoPolygonPrivateEager::m_minLati'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_minLati', value, int, float)
    #  writes the data member double QGeoPolygonPrivateEager::m_minLati
    self.uglySide.call(
        'ritual_set_23QGeoPolygonPrivateEager9m_minLati', value,
    )

  @m_maxLati.SET
  def _setM_maxLati(self, value: float) -> None:
    """
    Writes Qt's data member 'double QGeoPolygonPrivateEager::m_maxLati'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_maxLati', value, int, float)
    #  writes the data member double QGeoPolygonPrivateEager::m_maxLati
    self.uglySide.call(
        'ritual_set_23QGeoPolygonPrivateEager9m_maxLati', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGeoPolygonPrivateEager:
    """
    Gives a new QGeoPolygonPrivateEager made by Qt's copy constructor: a C++
    QGeoPolygonPrivateEager of its own, which Python owns, holding what this
    one holds.
    """
    return QGeoPolygonPrivateEager(self)

  def __deepcopy__(self, memo: dict) -> QGeoPolygonPrivateEager:
    """As '__copy__': C++ copies a QGeoPolygonPrivateEager whole."""
    return QGeoPolygonPrivateEager(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QGeoPolygonPrivateEager::QGeoPolygonPrivateEager()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopolygonprivateeager.html
    """
    #  QGeoPolygonPrivateEager::QGeoPolygonPrivateEager()
    self._noteCreation(QGeoPolygonPrivateEager, lambda: Rituals.callFrom(
        'QtPositioning', 'ritual_ZN23QGeoPolygonPrivateEagerC1Ev',
    ))

  @overload(QList[QGeoCoordinate])
  def __init__(self, path: QList[QGeoCoordinate]) -> None:
    """
    Notes what was given, for Qt's
    'QGeoPolygonPrivateEager::QGeoPolygonPrivateEager(const
    QList<QGeoCoordinate> &path)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopolygonprivateeager.html

    Parameters
    ----------

    path : QList[QGeoCoordinate]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  QGeoPolygonPrivateEager::QGeoPolygonPrivateEager(const
    #      QList<QGeoCoordinate> &path)
    self._noteCreation(QGeoPolygonPrivateEager, lambda: Rituals.callFrom(
        'QtPositioning',
        'ritual_ZN23QGeoPolygonPrivateEagerC1ERK5QListI14QGeoCoordinateE',
        self._valueOf(path),
    ))

  @overload(THIS)
  def __init__(self, other: QGeoPolygonPrivateEager) -> None:
    """
    Notes what was given, for Qt's
    'QGeoPolygonPrivateEager::QGeoPolygonPrivateEager(const
    QGeoPolygonPrivateEager &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopolygonprivateeager.html

    Parameters
    ----------

    other : QGeoPolygonPrivateEager
      Passed on as a value: Qt reads the C++ QGeoPolygonPrivateEager, which
      stays Python's own.
    """
    #  QGeoPolygonPrivateEager::QGeoPolygonPrivateEager(const
    #      QGeoPolygonPrivateEager &other)
    self._noteCreation(QGeoPolygonPrivateEager, lambda: Rituals.callFrom(
        'QtPositioning', 'ritual_ZN23QGeoPolygonPrivateEagerC1ERKS_',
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

  @overload(float, float)
  def translate(
      self,
      degreesLatitude: float,
      degreesLongitude: float,
  ) -> None:
    """
    Calls Qt's 'void QGeoPolygonPrivateEager::translate(double
    degreesLatitude, double degreesLongitude)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopolygonprivateeager.html#translate

    Parameters
    ----------

    degreesLatitude : float
      Passed on as it is.

    degreesLongitude : float
      Passed on as it is.
    """
    #  void QGeoPolygonPrivateEager::translate(double degreesLatitude, double
    #      degreesLongitude)
    self.uglySide.call(
        'ritual_ZN23QGeoPolygonPrivateEager9translateEdd',
        degreesLatitude, degreesLongitude,
    )

  def markDirty(self) -> None:
    """
    Calls Qt's 'void QGeoPolygonPrivateEager::markDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopolygonprivateeager.html#markDirty
    """
    #  void QGeoPolygonPrivateEager::markDirty()
    self.uglySide.call('ritual_ZN23QGeoPolygonPrivateEager9markDirtyEv')

  @overload(QGeoCoordinate)
  def addCoordinate(self, coordinate: QGeoCoordinate) -> None:
    """
    Calls Qt's 'void QGeoPolygonPrivateEager::addCoordinate(const
    QGeoCoordinate &coordinate)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopolygonprivateeager.html#addCoordinate

    Parameters
    ----------

    coordinate : QGeoCoordinate
      Passed on as a value: Qt reads the C++ QGeoCoordinate, which stays
      Python's own.
    """
    #  void QGeoPolygonPrivateEager::addCoordinate(const QGeoCoordinate
    #      &coordinate)
    self.uglySide.call(
        'ritual_ZN23QGeoPolygonPrivateEager13addCoordinateERK14QGeoCoordina'
        'te',
        self._valueOf(coordinate),
    )

  def updateBoundingBox(self) -> None:
    """
    Calls Qt's 'void QGeoPolygonPrivateEager::updateBoundingBox()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopolygonprivateeager.html#updateBoundingBox
    """
    #  void QGeoPolygonPrivateEager::updateBoundingBox()
    self.uglySide.call(
        'ritual_ZN23QGeoPolygonPrivateEager17updateBoundingBoxEv',
    )
