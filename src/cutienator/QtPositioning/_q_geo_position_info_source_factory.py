"""
QGeoPositionInfoSourceFactory binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtPositioning/qgeopositioninfosourcefactory.h, Qt 6.12.0. Changes made
#  here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QMap

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QObject, QVariant
  from . import QGeoAreaMonitorSource, QGeoPositionInfoSource
  from . import QGeoSatelliteInfoSource
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGeoPositionInfoSourceFactory(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGeoPositionInfoSourceFactory: a plain Python object
  standing in front of one C++ QGeoPositionInfoSourceFactory.

  What exists
  -----------

  Every function of Qt's QGeoPositionInfoSourceFactory that has a ritual and
  that Python can call so far, 3 names in all: 'positionInfoSource',
  'satelliteInfoSource', 'areaMonitor'. It can be made from Python, in 1 way;
  see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGeoPositionInfoSourceFactory::~QGeoPositionInfoSourceFactory()':
    the destructor: Python never removes a C++ QGeoPositionInfoSourceFactory.

  What to expect
  --------------

  - The C++ QGeoPositionInfoSourceFactory is created at the first use, not by
    'QGeoPositionInfoSourceFactory(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGeoPositionInfoSourceFactory.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoPositionInfoSourceFactory'

  #  A C++ QGeoPositionInfoSourceFactory Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGeoPositionInfoSourceFactory'

  #  The functions Qt calls itself that QGeoPositionInfoSourceFactory is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'positionInfoSource': (
          ('_ZN29QGeoPositionInfoSourceFactory18positionInfoSourceEP7QObjec'
           'tRK4QMapI7QString8QVariantE',
           ('address', 'address', 'QtPositioning:QGeoPositionInfoSource'),
           (
               ('address', 'address', 'QtCore:QObject'),
               ('address', 'map', 'QMap|text|QtCore:QVariant'),
           )),
      ),
      'satelliteInfoSource': (
          ('_ZN29QGeoPositionInfoSourceFactory19satelliteInfoSourceEP7QObje'
           'ctRK4QMapI7QString8QVariantE',
           ('address', 'address', 'QtPositioning:QGeoSatelliteInfoSource'),
           (
               ('address', 'address', 'QtCore:QObject'),
               ('address', 'map', 'QMap|text|QtCore:QVariant'),
           )),
      ),
      'areaMonitor': (
          ('_ZN29QGeoPositionInfoSourceFactory11areaMonitorEP7QObjectRK4QMa'
           'pI7QString8QVariantE',
           ('address', 'address', 'QtPositioning:QGeoAreaMonitorSource'),
           (
               ('address', 'address', 'QtCore:QObject'),
               ('address', 'map', 'QMap|text|QtCore:QVariant'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    Notes what was given, for Qt's
    'QGeoPositionInfoSourceFactory::QGeoPositionInfoSourceFactory()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopositioninfosourcefactory.html
    """
    #  QGeoPositionInfoSourceFactory::QGeoPositionInfoSourceFactory()
    self._noteCreation(
        QGeoPositionInfoSourceFactory, lambda: Rituals.callFrom(
            'QtPositioning', 'ritual_ZN29QGeoPositionInfoSourceFactoryC1Ev',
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

  @overload(QObject, QMap[str, QVariant])
  @overload(NoneType, QMap[str, QVariant])
  @AbstractCute
  def positionInfoSource(
      self,
      parent: Optional[QObject],
      parameters: QMap[str, QVariant],
  ) -> Optional[QGeoPositionInfoSource]:
    """
    Qt's 'QGeoPositionInfoSource
    *QGeoPositionInfoSourceFactory::positionInfoSource(QObject *parent, const
    QVariantMap &parameters)', an abstract method: a class built on
    QGeoPositionInfoSourceFactory writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopositioninfosourcefactory.html

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parameters : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.

    Returns
    -------

    Optional[QGeoPositionInfoSource]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QGeoPositionInfoSourceFactory, as 'super().positionInfoSource(parent,
      parameters)': Qt has no 'positionInfoSource' of its own to run.
    """
    #  QGeoPositionInfoSource
    #      *QGeoPositionInfoSourceFactory::positionInfoSource(QObject
    #      *parent, const QVariantMap &parameters)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QGeoPositionInfoSourceFactory has no
      'positionInfoSource' of its own: it is an abstract method, which
      '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZN29QGeoPositionInfoSourceFactory18positionInfoSourceEP7QOb'
        'jectRK4QMapI7QString8QVariantE',
        self._addressOf(parent), self._valueOf(parameters),
    )
    from . import QGeoPositionInfoSource
    return QGeoPositionInfoSource._cuteAt(address)

  @overload(QObject, QMap[str, QVariant])
  @overload(NoneType, QMap[str, QVariant])
  @AbstractCute
  def satelliteInfoSource(
      self,
      parent: Optional[QObject],
      parameters: QMap[str, QVariant],
  ) -> Optional[QGeoSatelliteInfoSource]:
    """
    Qt's 'QGeoSatelliteInfoSource
    *QGeoPositionInfoSourceFactory::satelliteInfoSource(QObject *parent,
    const QVariantMap &parameters)', an abstract method: a class built on
    QGeoPositionInfoSourceFactory writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopositioninfosourcefactory.html

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parameters : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.

    Returns
    -------

    Optional[QGeoSatelliteInfoSource]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QGeoPositionInfoSourceFactory, as 'super().satelliteInfoSource(parent,
      parameters)': Qt has no 'satelliteInfoSource' of its own to run.
    """
    #  QGeoSatelliteInfoSource
    #      *QGeoPositionInfoSourceFactory::satelliteInfoSource(QObject
    #      *parent, const QVariantMap &parameters)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QGeoPositionInfoSourceFactory has no
      'satelliteInfoSource' of its own: it is an abstract method, which
      '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZN29QGeoPositionInfoSourceFactory19satelliteInfoSourceEP7QO'
        'bjectRK4QMapI7QString8QVariantE',
        self._addressOf(parent), self._valueOf(parameters),
    )
    from . import QGeoSatelliteInfoSource
    return QGeoSatelliteInfoSource._cuteAt(address)

  @overload(QObject, QMap[str, QVariant])
  @overload(NoneType, QMap[str, QVariant])
  @AbstractCute
  def areaMonitor(
      self,
      parent: Optional[QObject],
      parameters: QMap[str, QVariant],
  ) -> Optional[QGeoAreaMonitorSource]:
    """
    Qt's 'QGeoAreaMonitorSource
    *QGeoPositionInfoSourceFactory::areaMonitor(QObject *parent, const
    QVariantMap &parameters)', an abstract method: a class built on
    QGeoPositionInfoSourceFactory writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeopositioninfosourcefactory.html#areaMonitor

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parameters : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.

    Returns
    -------

    Optional[QGeoAreaMonitorSource]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QGeoPositionInfoSourceFactory, as 'super().areaMonitor(parent,
      parameters)': Qt has no 'areaMonitor' of its own to run.
    """
    #  QGeoAreaMonitorSource
    #      *QGeoPositionInfoSourceFactory::areaMonitor(QObject *parent, const
    #      QVariantMap &parameters)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QGeoPositionInfoSourceFactory has no
      'areaMonitor' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZN29QGeoPositionInfoSourceFactory11areaMonitorEP7QObjectRK4'
        'QMapI7QString8QVariantE',
        self._addressOf(parent), self._valueOf(parameters),
    )
    from . import QGeoAreaMonitorSource
    return QGeoAreaMonitorSource._cuteAt(address)
