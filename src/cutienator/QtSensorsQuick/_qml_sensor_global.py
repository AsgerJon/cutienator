"""
QmlSensorGlobal binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSensorsQuick/6.12.0/QtSensorsQuick/private/qmlsensorglobal_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QmlSensorGlobal to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum
from ..occult import Rituals
from ..QtCore import QObject, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QmlSensorGlobal(QObject):
  """
  The cute side of Qt's QmlSensorGlobal: a plain Python object standing in
  front of one C++ QmlSensorGlobal.

  It is built on the cute 'QObject', as Qt's QmlSensorGlobal is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QmlSensorGlobal that has a ritual and that Python
  can call so far, 6 names in all: 'metaObject', 'tr', 'sensorTypes',
  'sensorsForType', 'defaultSensorForType', 'availableSensorsChanged'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QmlSensorGlobal that Python can read are attributes, 1 in all: 'm_sensor';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QmlSensorGlobal::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QmlSensorGlobal::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QmlSensorGlobal::~QmlSensorGlobal()': the destructor: Python never
    removes a C++ QmlSensorGlobal.
  - Qt's 'void QmlSensorGlobal::qt_qmlMarker_singleton()': one of Qt's own
    inner workings.

  What has no ritual
  ------------------

  2 of the 13 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QmlSensorGlobal is created at the first use, not by
    'QmlSensorGlobal(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QmlSensorGlobal.
  - Qt tells when it has removed the C++ QmlSensorGlobal. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside QmlSensorGlobal, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class QmlIsSingleton(CuteNum, scoped=True):
    """
    The enum 'QmlSensorGlobal::QmlIsSingleton' of Qt, with the 1 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    yes = Kee[int](1)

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
    Calls Qt's 'QString QmlSensorGlobal::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qmlsensorglobal.html#tr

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
    #  QString QmlSensorGlobal::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtSensorsQuick', 'ritual_ZN15QmlSensorGlobal2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QmlSensorGlobal'
  #  The signals Qt declares in QmlSensorGlobal, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = ('availableSensorsChanged',)

  #  A C++ QmlSensorGlobal Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QmlSensorGlobal'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QmlSensorGlobal, each read and written by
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
  def _getM_sensor(self) -> Optional[QSensor]:
    """
    Reads Qt's data member 'QSensor * QmlSensorGlobal::m_sensor'.
    """
    #  reads the data member QSensor * QmlSensorGlobal::m_sensor
    address = self.uglySide.call('ritual_get_15QmlSensorGlobal8m_sensor')
    from ..QtSensors import QSensor
    return QSensor._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QmlSensorGlobal::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmlsensorglobal.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QmlSensorGlobal::metaObject() const
    address = self.uglySide.call('ritual_ZNK15QmlSensorGlobal10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def sensorTypes(self) -> QStringList:
    """
    Calls Qt's 'QStringList QmlSensorGlobal::sensorTypes() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmlsensorglobal.html#sensorTypes

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QmlSensorGlobal::sensorTypes() const
    address = self.uglySide.call(
        'ritual_ZNK15QmlSensorGlobal11sensorTypesEv',
    )
    return QStringList._cuteOwning(address)

  @overload(str)
  def sensorsForType(self, type: str) -> QStringList:
    """
    Calls Qt's 'QStringList QmlSensorGlobal::sensorsForType(const QString
    &type) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlsensorglobal.html#sensorsForType

    Parameters
    ----------

    type : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QmlSensorGlobal::sensorsForType(const QString &type) const
    address = self.uglySide.call(
        'ritual_ZNK15QmlSensorGlobal14sensorsForTypeERK7QString', type,
    )
    return QStringList._cuteOwning(address)

  @overload(str)
  def defaultSensorForType(self, type: str) -> str:
    """
    Calls Qt's 'QString QmlSensorGlobal::defaultSensorForType(const QString
    &type) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlsensorglobal.html#defaultSensorForType

    Parameters
    ----------

    type : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QmlSensorGlobal::defaultSensorForType(const QString &type)
    #      const
    return self.uglySide.call(
        'ritual_ZNK15QmlSensorGlobal20defaultSensorForTypeERK7QString', type,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sensor.SET
  def _setM_sensor(self, value: QSensor) -> None:
    """
    Writes Qt's data member 'QSensor * QmlSensorGlobal::m_sensor'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtSensors import QSensor
    if not isinstance(value, (QSensor, NoneType)):
      raise TypeException('m_sensor', value, QSensor, NoneType)
    #  writes the data member QSensor * QmlSensorGlobal::m_sensor
    self.uglySide.call(
        'ritual_set_15QmlSensorGlobal8m_sensor', self._addressOf(value),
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
    Notes what was given, for Qt's 'QmlSensorGlobal::QmlSensorGlobal(QObject
    *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlsensorglobal.html#QmlSensorGlobal

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QmlSensorGlobal::QmlSensorGlobal(QObject *parent)
    self._noteCreation(QmlSensorGlobal, lambda: Rituals.callFrom(
        'QtSensorsQuick', 'ritual_ZN15QmlSensorGlobalC1EP7QObject',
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

  def availableSensorsChanged(self) -> None:
    """
    Calls Qt's 'void QmlSensorGlobal::availableSensorsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlsensorglobal.html#availableSensorsChanged
    """
    #  void QmlSensorGlobal::availableSensorsChanged()
    self.uglySide.call(
        'ritual_ZN15QmlSensorGlobal23availableSensorsChangedEv',
    )
