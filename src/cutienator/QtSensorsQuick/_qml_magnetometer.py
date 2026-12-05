"""
QmlMagnetometer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSensorsQuick/6.12.0/QtSensorsQuick/private/qmlmagnetometer_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QmlMagnetometer to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin
from ..occult import Rituals
from ..QtCore import QObject
from . import QmlSensor

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtSensors import QSensor
  from . import QmlSensorReading

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QmlMagnetometer(QmlSensor):
  """
  The cute side of Qt's QmlMagnetometer: a plain Python object standing in
  front of one C++ QmlMagnetometer.

  It is built on the cute 'QmlSensor', as Qt's QmlMagnetometer is built on
  Qt's QmlSensor, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QmlMagnetometer that has a ritual and that Python
  can call so far, 7 names in all: 'metaObject', 'tr', 'returnGeoValues',
  'setReturnGeoValues', 'sensor', 'returnGeoValuesChanged', 'createReading'.
  It can be made from Python, in 1 way; see '__init__'. The data members of
  Qt's QmlMagnetometer that Python can read are attributes, 1 in all:
  'm_sensor'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QmlMagnetometer::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QmlMagnetometer::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QmlMagnetometer::~QmlMagnetometer()': the destructor: Python never
    removes a C++ QmlMagnetometer.

  What has no ritual
  ------------------

  2 of the 13 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QmlMagnetometer is created at the first use, not by
    'QmlMagnetometer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QmlMagnetometer.
  - Qt tells when it has removed the C++ QmlMagnetometer. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QmlMagnetometer::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qmlmagnetometer.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QmlMagnetometer::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtSensorsQuick', 'ritual_ZN15QmlMagnetometer2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QmlMagnetometer'
  #  The signals Qt declares in QmlMagnetometer, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = ('returnGeoValuesChanged',)

  #  A C++ QmlMagnetometer Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QmlMagnetometer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QmlMagnetometer, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_sensor = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sensor.GET
  def _getM_sensor(self) -> Optional[QMagnetometer]:
    """
    Reads Qt's data member 'QMagnetometer * QmlMagnetometer::m_sensor'.
    """
    #  reads the data member QMagnetometer * QmlMagnetometer::m_sensor
    address = self.uglySide.call('ritual_get_15QmlMagnetometer8m_sensor')
    from ..QtSensors import QMagnetometer
    return QMagnetometer._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QmlMagnetometer::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmlmagnetometer.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QmlMagnetometer::metaObject() const
    address = self.uglySide.call('ritual_ZNK15QmlMagnetometer10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def returnGeoValues(self) -> bool:
    """
    Calls Qt's 'bool QmlMagnetometer::returnGeoValues() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlmagnetometer.html#returnGeoValues
    """
    #  bool QmlMagnetometer::returnGeoValues() const
    return self.uglySide.call(
        'ritual_ZNK15QmlMagnetometer15returnGeoValuesEv',
    )

  def sensor(self) -> Optional[QSensor]:
    """
    Calls Qt's 'QSensor *QmlMagnetometer::sensor() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmlmagnetometer.html#sensor

    Returns
    -------

    Optional[QSensor]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSensor *QmlMagnetometer::sensor() const
    ritual = 'ritual_ZNK15QmlMagnetometer6sensorEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QmlMagnetometer6sensorEv'
    address = self.uglySide.call(ritual)
    from ..QtSensors import QSensor
    return QSensor._cuteAt(address)

  def createReading(self) -> Optional[QmlSensorReading]:
    """
    Calls Qt's 'QmlSensorReading *QmlMagnetometer::createReading() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmlmagnetometer.html#createReading

    Returns
    -------

    Optional[QmlSensorReading]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QmlSensorReading *QmlMagnetometer::createReading() const
    ritual = 'ritual_ZNK15QmlMagnetometer13createReadingEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QmlMagnetometer13createReadingEv'
    address = self.uglySide.call(ritual)
    from . import QmlSensorReading
    return QmlSensorReading._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sensor.SET
  def _setM_sensor(self, value: QMagnetometer) -> None:
    """
    Writes Qt's data member 'QMagnetometer * QmlMagnetometer::m_sensor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtSensors import QMagnetometer
    if not isinstance(value, (QMagnetometer, NoneType)):
      raise TypeException('m_sensor', value, QMagnetometer, NoneType)
    #  writes the data member QMagnetometer * QmlMagnetometer::m_sensor
    self.uglySide.call(
        'ritual_set_15QmlMagnetometer8m_sensor', self._addressOf(value),
    )

  @overload(bool)
  def setReturnGeoValues(self, geo: bool) -> None:
    """
    Calls Qt's 'void QmlMagnetometer::setReturnGeoValues(bool geo)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlmagnetometer.html#setReturnGeoValues

    Parameters
    ----------

    geo : bool
      Passed on as it is.
    """
    #  void QmlMagnetometer::setReturnGeoValues(bool geo)
    self.uglySide.call(
        'ritual_ZN15QmlMagnetometer18setReturnGeoValuesEb', geo,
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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's 'QmlMagnetometer::QmlMagnetometer(QObject
    *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlmagnetometer.html#QmlMagnetometer

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QmlMagnetometer::QmlMagnetometer(QObject *parent)
    self._noteCreation(QmlMagnetometer, lambda: Rituals.callFrom(
        'QtSensorsQuick', 'ritual_ZN15QmlMagnetometerC1EP7QObject',
        self._addressOf(parent, 'QObject'),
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

  @overload(bool)
  def returnGeoValuesChanged(self, returnGeoValues: bool) -> None:
    """
    Calls Qt's 'void QmlMagnetometer::returnGeoValuesChanged(bool
    returnGeoValues)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlmagnetometer.html#returnGeoValuesChanged

    Parameters
    ----------

    returnGeoValues : bool
      Passed on as it is.
    """
    #  void QmlMagnetometer::returnGeoValuesChanged(bool returnGeoValues)
    self.uglySide.call(
        'ritual_ZN15QmlMagnetometer22returnGeoValuesChangedEb',
        returnGeoValues,
    )
