"""
QQmlContextPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlcontext_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QQmlContextPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QObject, QVariant
  from . import QQmlContext, QQmlContextData
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QQmlContext = WAIT['QQmlContext']
  QQmlContextData = WAIT['QQmlContextData']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlContextPrivate(QObjectPrivate):
  """
  The cute side of Qt's QQmlContextPrivate: a plain Python object standing in
  front of one C++ QQmlContextPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QQmlContextPrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlContextPrivate that has a ritual and that Python
  can call so far, 14 names in all: 'q_func', 'get', 'context_count',
  'context_at', 'dropDestroyedQObject', 'notifyIndex', 'setNotifyIndex',
  'numPropertyValues', 'appendPropertyValue', 'setPropertyValue',
  'propertyValue', 'appendInstance', 'cleanInstances', 'emitDestruction'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQmlContextPrivate that Python can read are attributes, 3 in all: 'm_data',
  'm_propertyValues', 'm_notifyIndex'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQmlContext *QQmlContextPrivate::q_func() const': takes in
    Python what 'QQmlContext *QQmlContextPrivate::q_func()' takes.
  - Qt's 'QList<QPointer<QObject>> QQmlContextPrivate::instances() const':
    gives a type Python has no way to take yet.
  - Qt's 'QQmlContextPrivate::QQmlContextPrivate(QQmlContext *publicContext,
    const QQmlRefPointer<QQmlContextData> &parent, QQmlEngine *engine)':
    names 'QQmlRefPointer<QQmlContextData>', which has no cute class yet.

  What to expect
  --------------

  - The C++ QQmlContextPrivate is created at the first use, not by
    'QQmlContextPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlContextPrivate.
  - Each name of Qt's QQmlContextPrivate that has no cute function yet,
    'instances', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQmlContext)
  @overload(NoneType)
  def get(context: Optional[QQmlContext]) -> Optional[QQmlContextPrivate]:
    """
    Calls Qt's 'QQmlContextPrivate *QQmlContextPrivate::get(QQmlContext
    *context)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontextprivate.html#get

    Parameters
    ----------

    context : Optional[QQmlContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQmlContextPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlContextPrivate *QQmlContextPrivate::get(QQmlContext *context)
    address = Rituals.callFrom(
        'QtQml', 'ritual_ZN18QQmlContextPrivate3getEP11QQmlContext',
        CuteMixin._addressOf(context),
    )
    return QQmlContextPrivate._cuteAt(address)

  @staticmethod
  @overload(THIS)
  def get(context: Optional[QQmlContextPrivate]) -> Optional[QQmlContext]:
    """
    Calls Qt's 'QQmlContext *QQmlContextPrivate::get(QQmlContextPrivate
    *context)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontextprivate.html#get

    Parameters
    ----------

    context : Optional[QQmlContextPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQmlContext]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlContext *QQmlContextPrivate::get(QQmlContextPrivate *context)
    address = Rituals.callFrom(
        'QtQml', 'ritual_ZN18QQmlContextPrivate3getEPS_',
        CuteMixin._addressOf(context),
    )
    from . import QQmlContext
    return QQmlContext._cuteAt(address)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def context_count(prop: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype
    QQmlContextPrivate::context_count(QQmlListProperty<QObject> *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextprivate.html#context_count

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  qsizetype QQmlContextPrivate::context_count(QQmlListProperty<QObject>
    #      *a0)
    return Rituals.callFrom(
        'QtQml',
        'ritual_ZN18QQmlContextPrivate13context_countEP16QQmlListPropertyI7'
        'QObjectE',
        prop,
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def context_at(prop: Optional[int], index: int) -> Optional[QObject]:
    """
    Calls Qt's 'QObject
    *QQmlContextPrivate::context_at(QQmlListProperty<QObject> *a0, qsizetype
    a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontextprivate.html#context_at

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QQmlContextPrivate::context_at(QQmlListProperty<QObject> *a0,
    #      qsizetype a1)
    address = Rituals.callFrom(
        'QtQml',
        'ritual_ZN18QQmlContextPrivate10context_atEP16QQmlListPropertyI7QOb'
        'jectEx',
        prop, index,
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlContextPrivate'

  #  What C++ makes a QQmlContextPrivate of, unasked, where a
  #  QQmlContextPrivate is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QQmlContextPrivate is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QQmlContextData',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlContextPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_data = Field()
  m_propertyValues = Field()
  m_notifyIndex = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_data.GET
  def _getM_data(self) -> Optional[QQmlContextData]:
    """
    Reads Qt's data member 'QQmlContextData * QQmlContextPrivate::m_data'.
    """
    #  reads the data member QQmlContextData * QQmlContextPrivate::m_data
    address = self.uglySide.call('ritual_get_18QQmlContextPrivate6m_data')
    from . import QQmlContextData
    return QQmlContextData._cuteAt(address)

  @m_propertyValues.GET
  def _getM_propertyValues(self) -> QList[QVariant]:
    """
    Reads Qt's data member 'QList<QVariant>
    QQmlContextPrivate::m_propertyValues' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQmlContextPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QVariant>
    #      QQmlContextPrivate::m_propertyValues
    address = self.uglySide.call(
        'ritual_get_18QQmlContextPrivate16m_propertyValues',
    )
    from ..QtCore import QVariant
    return QList[QVariant]._cuteInside(address, self)

  @m_notifyIndex.GET
  def _getM_notifyIndex(self) -> int:
    """
    Reads Qt's data member 'int QQmlContextPrivate::m_notifyIndex'.
    """
    #  reads the data member int QQmlContextPrivate::m_notifyIndex
    return self.uglySide.call(
        'ritual_get_18QQmlContextPrivate13m_notifyIndex',
    )

  def notifyIndex(self) -> int:
    """
    Calls Qt's 'int QQmlContextPrivate::notifyIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextprivate.html#notifyIndex
    """
    #  int QQmlContextPrivate::notifyIndex() const
    return self.uglySide.call(
        'ritual_ZNK18QQmlContextPrivate11notifyIndexEv',
    )

  def numPropertyValues(self) -> int:
    """
    Calls Qt's 'int QQmlContextPrivate::numPropertyValues() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextprivate.html#numPropertyValues
    """
    #  int QQmlContextPrivate::numPropertyValues() const
    return self.uglySide.call(
        'ritual_ZNK18QQmlContextPrivate17numPropertyValuesEv',
    )

  @overload(int)
  def propertyValue(self, index: int) -> QVariant:
    """
    Calls Qt's 'QVariant QQmlContextPrivate::propertyValue(int index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextprivate.html#propertyValue

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QQmlContextPrivate::propertyValue(int index) const
    address = self.uglySide.call(
        'ritual_ZNK18QQmlContextPrivate13propertyValueEi', index,
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_data.SET
  def _setM_data(self, value: QQmlContextData) -> None:
    """
    Writes Qt's data member 'QQmlContextData * QQmlContextPrivate::m_data'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQmlContextData
    if not isinstance(value, (QQmlContextData, NoneType)):
      raise TypeException('m_data', value, QQmlContextData, NoneType)
    #  writes the data member QQmlContextData * QQmlContextPrivate::m_data
    self.uglySide.call(
        'ritual_set_18QQmlContextPrivate6m_data', self._addressOf(value),
    )

  @m_propertyValues.SET
  def _setM_propertyValues(self, value: QList[QVariant]) -> None:
    """
    Writes Qt's data member 'QList<QVariant>
    QQmlContextPrivate::m_propertyValues'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if isinstance(value, (list, tuple)):
      value = QList[QVariant](value)
    if not isinstance(value, QList[QVariant]):
      raise TypeException('m_propertyValues', value, QList[QVariant])
    #  writes the data member QList<QVariant>
    #      QQmlContextPrivate::m_propertyValues
    self.uglySide.call(
        'ritual_set_18QQmlContextPrivate16m_propertyValues',
        self._valueOf(value),
    )

  @m_notifyIndex.SET
  def _setM_notifyIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlContextPrivate::m_notifyIndex'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_notifyIndex', value, int)
    #  writes the data member int QQmlContextPrivate::m_notifyIndex
    self.uglySide.call(
        'ritual_set_18QQmlContextPrivate13m_notifyIndex', value,
    )

  @overload(int)
  def setNotifyIndex(self, notifyIndex: int) -> None:
    """
    Calls Qt's 'void QQmlContextPrivate::setNotifyIndex(int notifyIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextprivate.html#setNotifyIndex

    Parameters
    ----------

    notifyIndex : int
      Passed on as it is.
    """
    #  void QQmlContextPrivate::setNotifyIndex(int notifyIndex)
    self.uglySide.call(
        'ritual_ZN18QQmlContextPrivate14setNotifyIndexEi', notifyIndex,
    )

  @overload(int, QVariant)
  def setPropertyValue(self, index: int, value: QVariant) -> None:
    """
    Calls Qt's 'void QQmlContextPrivate::setPropertyValue(int index, const
    QVariant &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextprivate.html#setPropertyValue

    Parameters
    ----------

    index : int
      Passed on as it is.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QQmlContextPrivate::setPropertyValue(int index, const QVariant
    #      &value)
    self.uglySide.call(
        'ritual_ZN18QQmlContextPrivate16setPropertyValueEiRK8QVariant',
        index, self._valueOf(value),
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

  @overload(QQmlContextData)
  @overload(NoneType)
  def __init__(self, data: Optional[QQmlContextData]) -> None:
    """
    Notes what was given, for Qt's
    'QQmlContextPrivate::QQmlContextPrivate(QQmlContextData *data)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextprivate.html#QQmlContextPrivate

    Parameters
    ----------

    data : Optional[QQmlContextData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlContextPrivate::QQmlContextPrivate(QQmlContextData *data)
    self._noteCreation(QQmlContextPrivate, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN18QQmlContextPrivateC1EP15QQmlContextData',
        self._addressOf(data),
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

  def q_func(self) -> Optional[QQmlContext]:
    """
    Calls Qt's 'QQmlContext *QQmlContextPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontextprivate.html#q_func

    Returns
    -------

    Optional[QQmlContext]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlContext *QQmlContextPrivate::q_func()
    address = self.uglySide.call('ritual_ZN18QQmlContextPrivate6q_funcEv')
    from . import QQmlContext
    return QQmlContext._cuteAt(address)

  @overload(str, QObject)
  @overload(str, NoneType)
  def dropDestroyedQObject(
      self,
      name: str,
      destroyed: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void QQmlContextPrivate::dropDestroyedQObject(const QString
    &name, QObject *destroyed)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextprivate.html#dropDestroyedQObject

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    destroyed : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlContextPrivate::dropDestroyedQObject(const QString &name,
    #      QObject *destroyed)
    self.uglySide.call(
        'ritual_ZN18QQmlContextPrivate20dropDestroyedQObjectERK7QStringP7QO'
        'bject',
        name, self._addressOf(destroyed, 'QObject'),
    )

  @overload(QVariant)
  def appendPropertyValue(self, value: QVariant) -> None:
    """
    Calls Qt's 'void QQmlContextPrivate::appendPropertyValue(const QVariant
    &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextprivate.html#appendPropertyValue

    Parameters
    ----------

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QQmlContextPrivate::appendPropertyValue(const QVariant &value)
    self.uglySide.call(
        'ritual_ZN18QQmlContextPrivate19appendPropertyValueERK8QVariant',
        self._valueOf(value),
    )

  @overload(QObject)
  @overload(NoneType)
  def appendInstance(self, instance: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QQmlContextPrivate::appendInstance(QObject *instance)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextprivate.html#appendInstance

    Parameters
    ----------

    instance : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlContextPrivate::appendInstance(QObject *instance)
    self.uglySide.call(
        'ritual_ZN18QQmlContextPrivate14appendInstanceEP7QObject',
        self._addressOf(instance, 'QObject'),
    )

  def cleanInstances(self) -> None:
    """
    Calls Qt's 'void QQmlContextPrivate::cleanInstances()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextprivate.html#cleanInstances
    """
    #  void QQmlContextPrivate::cleanInstances()
    self.uglySide.call('ritual_ZN18QQmlContextPrivate14cleanInstancesEv')

  def emitDestruction(self) -> None:
    """
    Calls Qt's 'void QQmlContextPrivate::emitDestruction()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextprivate.html#emitDestruction
    """
    #  void QQmlContextPrivate::emitDestruction()
    self.uglySide.call('ritual_ZN18QQmlContextPrivate15emitDestructionEv')

  @staticmethod
  def instances(*__, **_) -> Never:
    """
    Qt's 'QList<QPointer<QObject>> QQmlContextPrivate::instances() const':
    gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlContextPrivate.instances' has no cute function yet. Qt's "
        "'QList<QPointer<QObject>> QQmlContextPrivate::instances() const': "
        "gives a type Python has no way to take yet.")
