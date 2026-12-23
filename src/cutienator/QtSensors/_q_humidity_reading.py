"""
QHumidityReading binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSensors/qhumiditysensor.h, Qt 6.12.0. Changes made here are lost, save
#  'copyValuesFrom', written by hand on 2026-12-23, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin
from ..occult import Rituals
from ..QtCore import QObject
from . import QSensorReading

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QHumidityReading(QSensorReading):
  """
  The cute side of Qt's QHumidityReading: a plain Python object standing in
  front of one C++ QHumidityReading.

  It is built on the cute 'QSensorReading', as Qt's QHumidityReading is built
  on Qt's QSensorReading, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QHumidityReading that has a ritual and that Python
  can call so far, 7 names in all: 'metaObject', 'tr', 'copyValuesFrom',
  'relativeHumidity', 'setRelativeHumidity', 'absoluteHumidity',
  'setAbsoluteHumidity'. It can be made from Python, in 1 way; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QHumidityReading::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QHumidityReading::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QHumidityReading::~QHumidityReading()': the destructor: Python
    never removes a C++ QHumidityReading.

  What has no ritual
  ------------------

  2 of the 13 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QHumidityReading is created by 'QHumidityReading(...)' at once,
    as Qt watches it from then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - Python never removes the C++ QHumidityReading.
  - Qt tells when it has removed the C++ QHumidityReading. Every call on the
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
    Calls Qt's 'QString QHumidityReading::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qhumidityreading.html#tr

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
    #  QString QHumidityReading::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtSensors', 'ritual_ZN16QHumidityReading2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QHumidityReading'

  #  A C++ QHumidityReading Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QHumidityReading'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QHumidityReading::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qhumidityreading.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QHumidityReading::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK16QHumidityReading10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def relativeHumidity(self) -> float:
    """
    Calls Qt's 'qreal QHumidityReading::relativeHumidity() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhumidityreading.html#relativeHumidity
    """
    #  qreal QHumidityReading::relativeHumidity() const
    return self.uglySide.call(
        'ritual_ZNK16QHumidityReading16relativeHumidityEv',
    )

  def absoluteHumidity(self) -> float:
    """
    Calls Qt's 'qreal QHumidityReading::absoluteHumidity() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhumidityreading.html#absoluteHumidity
    """
    #  qreal QHumidityReading::absoluteHumidity() const
    return self.uglySide.call(
        'ritual_ZNK16QHumidityReading16absoluteHumidityEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(float)
  def setRelativeHumidity(self, percent: float) -> None:
    """
    Calls Qt's 'void QHumidityReading::setRelativeHumidity(qreal percent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhumidityreading.html#setRelativeHumidity

    Parameters
    ----------

    percent : float
      Passed on as it is.
    """
    #  void QHumidityReading::setRelativeHumidity(qreal percent)
    self.uglySide.call(
        'ritual_ZN16QHumidityReading19setRelativeHumidityEd', percent,
    )

  @overload(float)
  def setAbsoluteHumidity(self, value: float) -> None:
    """
    Calls Qt's 'void QHumidityReading::setAbsoluteHumidity(qreal value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhumidityreading.html#setAbsoluteHumidity

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QHumidityReading::setAbsoluteHumidity(qreal value)
    self.uglySide.call(
        'ritual_ZN16QHumidityReading19setAbsoluteHumidityEd', value,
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
    Calls Qt's 'QHumidityReading::QHumidityReading(QObject *parent)' at once:
    Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qhumidityreading.html#QHumidityReading

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QHumidityReading::QHumidityReading(QObject *parent)
    self._noteCreation(QHumidityReading, lambda: Rituals.callFrom(
        'QtSensors', 'ritual_ZN16QHumidityReadingC1EP7QObject',
        self._addressOf(parent),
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

  @overload(QSensorReading)
  def copyValuesFrom(self, other: QSensorReading) -> None:
    """
    Calls Qt's 'void QHumidityReading::copyValuesFrom(QSensorReading
    *other)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhumidityreading.html#copyValuesFrom

    Parameters
    ----------

    other : QSensorReading
      Passed on as the address of its C++ object. It is one of this class.

    Raises
    ------

    TypeException
      It is a reading of another sensor: Qt reads it as a reading of this
      one, beside what it has.
    """
    #  void QHumidityReading::copyValuesFrom(QSensorReading *other)
    if not isinstance(other, QHumidityReading):
      #  By hand on 2026-12-23 (the ledger's P247).
      raise TypeException('other', other, QHumidityReading)
    ritual = 'ritual_ZN16QHumidityReading14copyValuesFromEP14QSensorReading'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QHumidityReading14copyValuesFromEP14QSensorReadin'
          'g')
    self.uglySide.call(ritual, self._addressOf(other))
