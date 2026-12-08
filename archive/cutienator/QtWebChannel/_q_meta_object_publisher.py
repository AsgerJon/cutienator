"""
QMetaObjectPublisher binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebChannel/6.12.0/QtWebChannel/private/qmetaobjectpublisher_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QMetaObjectPublisher to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QList, QMap, QMultiHash, QObject, QSet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QJsonArray, QJsonObject, QJsonValue
  from ..QtCore import QMetaMethod, QMetaObject, QTimerEvent, QVariant
  from . import QWebChannel, QWebChannelAbstractTransport
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QJsonArray = WAIT['QJsonArray']
  QJsonObject = WAIT['QJsonObject']
  QJsonValue = WAIT['QJsonValue']
  QMetaMethod = WAIT['QMetaMethod']
  QTimerEvent = WAIT['QTimerEvent']
  QVariant = WAIT['QVariant']
  QWebChannel = WAIT['QWebChannel']
  QWebChannelAbstractTransport = WAIT['QWebChannelAbstractTransport']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QMetaObjectPublisher(QObject):
  """
  The cute side of Qt's QMetaObjectPublisher: a plain Python object standing
  in front of one C++ QMetaObjectPublisher.

  It is built on the cute 'QObject', as Qt's QMetaObjectPublisher is built on
  Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QMetaObjectPublisher that has a ritual and that
  Python can call so far, 43 names in all: 'metaObject', 'tr',
  'registerObject', 'broadcastMessage', 'enqueueBroadcastMessage',
  'enqueueMessage', 'sendEnqueuedPropertyUpdates', 'classInfoForObject',
  'setClientIsIdle', 'isClientIdle', 'initializeClient',
  'initializePropertyUpdates', 'sendPendingPropertyUpdates',
  'invokeMethod_helper', 'invokeMethod', 'setProperty', 'signalEmitted',
  'propertyValueChanged', 'startPropertyUpdateTimer', 'objectDestroyed',
  'unwrapObject', 'unwrapMap', 'unwrapList', 'unwrapVariant', 'toVariant',
  'conversionScore', 'methodOverloadBadness', 'transportRemoved',
  'wrapResult', 'wrapList', 'wrapMap', 'deleteWrappedObject',
  'propertyUpdateInterval', 'setPropertyUpdateInterval', 'setBlockUpdates',
  'blockUpdates', 'blockUpdatesChanged', 'handleMessage', 'timerEvent',
  'onBlockUpdatesChanged', 'signalHandlerFor',
  '_qt_property_blockUpdatesStatus_offset',
  '_qt_property_propertyUpdateIntervalTime_offset'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QMetaObjectPublisher that Python can read are attributes, 4 in all:
  'webChannel', 'propertyUpdatesInitialized', 'registeredObjects',
  'transportedWrappedObjects'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QMetaObjectPublisher::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QMetaObjectPublisher::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QMetaObjectPublisher::~QMetaObjectPublisher()': the destructor:
    Python never removes a C++ QMetaObjectPublisher.

  What has no ritual
  ------------------

  2 of the 51 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QMetaObjectPublisher is created at the first use, not by
    'QMetaObjectPublisher(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QMetaObjectPublisher.
  - Qt tells when it has removed the C++ QMetaObjectPublisher. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The classes Qt writes inside QMetaObjectPublisher, each a class in here
  #  as in C++.

  class ObjectInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QMetaObjectPublisher::ObjectInfo: a plain Python
    object standing in front of one C++ QMetaObjectPublisher::ObjectInfo.

    C++ hands a QMetaObjectPublisher::ObjectInfo around as a copy, so every
    C++ QMetaObjectPublisher::ObjectInfo behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QMetaObjectPublisher::ObjectInfo yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QMetaObjectPublisher::ObjectInfo that Python can read are attributes, 3
    in all: 'object', 'transports', 'isBeingWrapped'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QMetaObjectPublisher::ObjectInfo::~ObjectInfo()': the destructor:
      Python removes its C++ QMetaObjectPublisher::ObjectInfo by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ QMetaObjectPublisher::ObjectInfo is created at the first use,
      not by 'QMetaObjectPublisher::ObjectInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QMetaObjectPublisher::ObjectInfo back gives a copy
      the ritual made for Python, in a new cute
      QMetaObjectPublisher::ObjectInfo.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QObject = WAIT['QObject']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QMetaObjectPublisher::ObjectInfo'

    #  What C++ makes a QMetaObjectPublisher::ObjectInfo of, unasked, where a
    #  QMetaObjectPublisher::ObjectInfo is taken: the one argument of each
    #  constructor Qt does not declare 'explicit'. A call given one of these
    #  where a QMetaObjectPublisher::ObjectInfo is taken makes one of it; see
    #  'CuteSpace'.
    __implicit_from__ = ('QObject',)

    #  Qt's '~QMetaObjectPublisher::ObjectInfo()'. Naming it makes this a
    #  value class: Python owns every C++ QMetaObjectPublisher::ObjectInfo
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN20QMetaObjectPublisher10ObjectInfoD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QMetaObjectPublisher::ObjectInfo, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    object = Field()
    transports = Field()
    isBeingWrapped = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @object.GET
    def _getObject(self) -> Optional[QObject]:
      """
      Reads Qt's data member 'QObject *
      QMetaObjectPublisher::ObjectInfo::object'.
      """
      #  reads the data member QObject *
      #      QMetaObjectPublisher::ObjectInfo::object
      address = self.uglySide.call(
          'ritual_get_20QMetaObjectPublisher10ObjectInfo6object',
      )
      from ..QtCore import QObject
      return QObject._cuteAt(address)

    @transports.GET
    def _getTransports(self) -> QList[QWebChannelAbstractTransport]:
      """
      Reads Qt's data member 'QList<QWebChannelAbstractTransport *>
      QMetaObjectPublisher::ObjectInfo::transports' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QMetaObjectPublisher::ObjectInfo. It keeps this object alive while it
      is held.
      """
      #  reads the data member QList<QWebChannelAbstractTransport *>
      #      QMetaObjectPublisher::ObjectInfo::transports
      address = self.uglySide.call(
          'ritual_get_20QMetaObjectPublisher10ObjectInfo10transports',
      )
      from . import QWebChannelAbstractTransport
      return QList[QWebChannelAbstractTransport]._cuteInside(address, self)

    @isBeingWrapped.GET
    def _getIsBeingWrapped(self) -> bool:
      """
      Reads Qt's data member 'bool
      QMetaObjectPublisher::ObjectInfo::isBeingWrapped'.
      """
      #  reads the data member bool
      #      QMetaObjectPublisher::ObjectInfo::isBeingWrapped
      return self.uglySide.call(
          'ritual_get_20QMetaObjectPublisher10ObjectInfo14isBeingWrapped',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @object.SET
    def _setObject(self, value: QObject) -> None:
      """
      Writes Qt's data member 'QObject *
      QMetaObjectPublisher::ObjectInfo::object'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtCore import QObject
      if not isinstance(value, (QObject, NoneType)):
        raise TypeException('object', value, QObject, NoneType)
      #  writes the data member QObject *
      #      QMetaObjectPublisher::ObjectInfo::object
      self.uglySide.call(
          'ritual_set_20QMetaObjectPublisher10ObjectInfo6object',
          self._addressOf(value, 'QObject'),
      )

    @transports.SET
    def _setTransports(
        self,
        value: QList[QWebChannelAbstractTransport],
    ) -> None:
      """
      Writes Qt's data member 'QList<QWebChannelAbstractTransport *>
      QMetaObjectPublisher::ObjectInfo::transports'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QWebChannelAbstractTransport
      if isinstance(value, (list, tuple)):
        value = QList[QWebChannelAbstractTransport](value)
      if not isinstance(value, QList[QWebChannelAbstractTransport]):
        raise TypeException(
            'transports', value, QList[QWebChannelAbstractTransport])
      #  writes the data member QList<QWebChannelAbstractTransport *>
      #      QMetaObjectPublisher::ObjectInfo::transports
      self.uglySide.call(
          'ritual_set_20QMetaObjectPublisher10ObjectInfo10transports',
          self._valueOf(value),
      )

    @isBeingWrapped.SET
    def _setIsBeingWrapped(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QMetaObjectPublisher::ObjectInfo::isBeingWrapped'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('isBeingWrapped', value, bool)
      #  writes the data member bool
      #      QMetaObjectPublisher::ObjectInfo::isBeingWrapped
      self.uglySide.call(
          'ritual_set_20QMetaObjectPublisher10ObjectInfo14isBeingWrapped',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ObjectInfo:
      """
      Gives a new QMetaObjectPublisher::ObjectInfo made by Qt's copy
      constructor: a C++ QMetaObjectPublisher::ObjectInfo of its own, which
      Python owns, holding what this one holds.
      """
      return QMetaObjectPublisher.ObjectInfo(self)

    def __deepcopy__(self, memo: dict) -> ObjectInfo:
      """As '__copy__': C++ copies a QMetaObjectPublisher::ObjectInfo whole."""
      return QMetaObjectPublisher.ObjectInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    @overload(QObject)
    @overload(NoneType)
    def __init__(self, o: Optional[QObject] = None) -> None:
      """
      Notes what was given, for Qt's
      'QMetaObjectPublisher::ObjectInfo::ObjectInfo(QObject *o)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qmetaobjectpublisher-objectinfo.html#ObjectInfo

      Parameters
      ----------

      o : Optional[QObject]
        Passed on as the address of its C++ object. None is passed on as no
        object. May be left out, as in Qt: it is then None.
      """
      #  QMetaObjectPublisher::ObjectInfo::ObjectInfo(QObject *o)
      self._noteCreation(
          QMetaObjectPublisher.ObjectInfo, lambda: Rituals.callFrom(
              'QtWebChannel',
              'ritual_ZN20QMetaObjectPublisher10ObjectInfoC1EP7QObject',
              self._addressOf(o, 'QObject'),
          ))

    @overload(THIS)
    def __init__(self, other: QMetaObjectPublisher.ObjectInfo) -> None:
      """
      Notes what was given, for Qt's
      'QMetaObjectPublisher::ObjectInfo::ObjectInfo(const
      QMetaObjectPublisher::ObjectInfo &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qmetaobjectpublisher-objectinfo.html#ObjectInfo

      Parameters
      ----------

      other : QMetaObjectPublisher.ObjectInfo
        Passed on as a value: Qt reads the C++
        QMetaObjectPublisher::ObjectInfo, which stays Python's own.
      """
      #  QMetaObjectPublisher::ObjectInfo::ObjectInfo(const
      #      QMetaObjectPublisher::ObjectInfo &other)
      self._noteCreation(
          QMetaObjectPublisher.ObjectInfo, lambda: Rituals.callFrom(
              'QtWebChannel',
              'ritual_ZN20QMetaObjectPublisher10ObjectInfoC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  class PropertyUpdate(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QMetaObjectPublisher::PropertyUpdate: a plain
    Python object standing in front of one C++
    QMetaObjectPublisher::PropertyUpdate.

    C++ hands a QMetaObjectPublisher::PropertyUpdate around as a copy, so
    every C++ QMetaObjectPublisher::PropertyUpdate behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QMetaObjectPublisher::PropertyUpdate yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QMetaObjectPublisher::PropertyUpdate that Python can read are attributes,
    1 in all: 'plainProperties'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSet<int>
      QMetaObjectPublisher::PropertyUpdate::propertyIndices(const
      SignalToPropertyNameMap &map) const': names
      'QMetaObjectPublisher::SignalToPropertyNameMap', which has no cute
      class yet.
    - Qt's 'QMetaObjectPublisher::PropertyUpdate::~PropertyUpdate()': the
      destructor: Python removes its C++ QMetaObjectPublisher::PropertyUpdate
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QMetaObjectPublisher::PropertyUpdate is created at the first
      use, not by 'QMetaObjectPublisher::PropertyUpdate(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QMetaObjectPublisher::PropertyUpdate back gives a
      copy the ritual made for Python, in a new cute
      QMetaObjectPublisher::PropertyUpdate.
    - Each name of Qt's QMetaObjectPublisher::PropertyUpdate that has no cute
      function yet, 'propertyIndices', holds a function that raises
      'NotImplementedError', and its docstring says why.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QMetaObjectPublisher::PropertyUpdate'

    #  Qt's '~QMetaObjectPublisher::PropertyUpdate()'. Naming it makes this a
    #  value class: Python owns every C++
    #  QMetaObjectPublisher::PropertyUpdate behind a cute one, and removes it
    #  by this ritual.
    __delete_ritual__ = 'ritual_ZN20QMetaObjectPublisher14PropertyUpdateD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QMetaObjectPublisher::PropertyUpdate, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    plainProperties = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @plainProperties.GET
    def _getPlainProperties(self) -> QSet[int]:
      """
      Reads Qt's data member 'QSet<int>
      QMetaObjectPublisher::PropertyUpdate::plainProperties' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QMetaObjectPublisher::PropertyUpdate. It keeps this object
      alive while it is held.
      """
      #  reads the data member QSet<int>
      #      QMetaObjectPublisher::PropertyUpdate::plainProperties
      address = self.uglySide.call(
          'ritual_get_20QMetaObjectPublisher14PropertyUpdate15plainProperti'
          'es',
      )
      return QSet[int]._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @plainProperties.SET
    def _setPlainProperties(self, value: QSet[int]) -> None:
      """
      Writes Qt's data member 'QSet<int>
      QMetaObjectPublisher::PropertyUpdate::plainProperties'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QSet[int](value)
      if not isinstance(value, QSet[int]):
        raise TypeException('plainProperties', value, QSet[int])
      #  writes the data member QSet<int>
      #      QMetaObjectPublisher::PropertyUpdate::plainProperties
      self.uglySide.call(
          'ritual_set_20QMetaObjectPublisher14PropertyUpdate15plainProperti'
          'es',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> PropertyUpdate:
      """
      Gives a new QMetaObjectPublisher::PropertyUpdate made by Qt's copy
      constructor: a C++ QMetaObjectPublisher::PropertyUpdate of its own,
      which Python owns, holding what this one holds.
      """
      return QMetaObjectPublisher.PropertyUpdate(self)

    def __deepcopy__(self, memo: dict) -> PropertyUpdate:
      """As '__copy__': C++ copies a QMetaObjectPublisher::PropertyUpdate whole."""
      return QMetaObjectPublisher.PropertyUpdate(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QMetaObjectPublisher::PropertyUpdate::PropertyUpdate()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qmetaobjectpublisher-propertyupdate.html
      """
      #  QMetaObjectPublisher::PropertyUpdate::PropertyUpdate()
      self._noteCreation(
          QMetaObjectPublisher.PropertyUpdate, lambda: Rituals.callFrom(
              'QtWebChannel',
              'ritual_ZN20QMetaObjectPublisher14PropertyUpdateC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QMetaObjectPublisher.PropertyUpdate) -> None:
      """
      Notes what was given, for Qt's
      'QMetaObjectPublisher::PropertyUpdate::PropertyUpdate(const
      QMetaObjectPublisher::PropertyUpdate &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qmetaobjectpublisher-propertyupdate.html

      Parameters
      ----------

      other : QMetaObjectPublisher.PropertyUpdate
        Passed on as a value: Qt reads the C++
        QMetaObjectPublisher::PropertyUpdate, which stays Python's own.
      """
      #  QMetaObjectPublisher::PropertyUpdate::PropertyUpdate(const
      #      QMetaObjectPublisher::PropertyUpdate &other)
      self._noteCreation(
          QMetaObjectPublisher.PropertyUpdate, lambda: Rituals.callFrom(
              'QtWebChannel',
              'ritual_ZN20QMetaObjectPublisher14PropertyUpdateC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    def propertyIndices(*__, **_) -> Never:
      """
      Qt's 'QSet<int>
      QMetaObjectPublisher::PropertyUpdate::propertyIndices(const
      SignalToPropertyNameMap &map) const': names
      'QMetaObjectPublisher::SignalToPropertyNameMap', which has no cute
      class yet.
      """
      raise NotImplementedError(
          "'QMetaObjectPublisher.PropertyUpdate.propertyIndices' has no "
          "cute function yet. Qt's 'QSet<int> "
          "QMetaObjectPublisher::PropertyUpdate::propertyIndices(const "
          "SignalToPropertyNameMap &map) const': names "
          "'QMetaObjectPublisher::SignalToPropertyNameMap', which has no "
          "cute class yet.")

  class TransportState(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QMetaObjectPublisher::TransportState: a plain
    Python object standing in front of one C++
    QMetaObjectPublisher::TransportState.

    C++ hands a QMetaObjectPublisher::TransportState around as a copy, so
    every C++ QMetaObjectPublisher::TransportState behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QMetaObjectPublisher::TransportState yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QMetaObjectPublisher::TransportState that Python can read are attributes,
    1 in all: 'clientIsIdle'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QMetaObjectPublisher::TransportState::~TransportState()': the
      destructor: Python removes its C++ QMetaObjectPublisher::TransportState
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QMetaObjectPublisher::TransportState is created at the first
      use, not by 'QMetaObjectPublisher::TransportState(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QMetaObjectPublisher::TransportState back gives a
      copy the ritual made for Python, in a new cute
      QMetaObjectPublisher::TransportState.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QMetaObjectPublisher::TransportState'

    #  Qt's '~QMetaObjectPublisher::TransportState()'. Naming it makes this a
    #  value class: Python owns every C++
    #  QMetaObjectPublisher::TransportState behind a cute one, and removes it
    #  by this ritual.
    __delete_ritual__ = 'ritual_ZN20QMetaObjectPublisher14TransportStateD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QMetaObjectPublisher::TransportState, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    clientIsIdle = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @clientIsIdle.GET
    def _getClientIsIdle(self) -> bool:
      """
      Reads Qt's data member 'bool
      QMetaObjectPublisher::TransportState::clientIsIdle'.
      """
      #  reads the data member bool
      #      QMetaObjectPublisher::TransportState::clientIsIdle
      return self.uglySide.call(
          'ritual_get_20QMetaObjectPublisher14TransportState12clientIsIdle',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @clientIsIdle.SET
    def _setClientIsIdle(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QMetaObjectPublisher::TransportState::clientIsIdle'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('clientIsIdle', value, bool)
      #  writes the data member bool
      #      QMetaObjectPublisher::TransportState::clientIsIdle
      self.uglySide.call(
          'ritual_set_20QMetaObjectPublisher14TransportState12clientIsIdle',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TransportState:
      """
      Gives a new QMetaObjectPublisher::TransportState made by Qt's copy
      constructor: a C++ QMetaObjectPublisher::TransportState of its own,
      which Python owns, holding what this one holds.
      """
      return QMetaObjectPublisher.TransportState(self)

    def __deepcopy__(self, memo: dict) -> TransportState:
      """As '__copy__': C++ copies a QMetaObjectPublisher::TransportState whole."""
      return QMetaObjectPublisher.TransportState(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QMetaObjectPublisher::TransportState::TransportState()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qmetaobjectpublisher-transportstate.html
      """
      #  QMetaObjectPublisher::TransportState::TransportState()
      self._noteCreation(
          QMetaObjectPublisher.TransportState, lambda: Rituals.callFrom(
              'QtWebChannel',
              'ritual_ZN20QMetaObjectPublisher14TransportStateC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QMetaObjectPublisher.TransportState) -> None:
      """
      Notes what was given, for Qt's
      'QMetaObjectPublisher::TransportState::TransportState(const
      QMetaObjectPublisher::TransportState &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qmetaobjectpublisher-transportstate.html

      Parameters
      ----------

      other : QMetaObjectPublisher.TransportState
        Passed on as a value: Qt reads the C++
        QMetaObjectPublisher::TransportState, which stays Python's own.
      """
      #  QMetaObjectPublisher::TransportState::TransportState(const
      #      QMetaObjectPublisher::TransportState &other)
      self._noteCreation(
          QMetaObjectPublisher.TransportState, lambda: Rituals.callFrom(
              'QtWebChannel',
              'ritual_ZN20QMetaObjectPublisher14TransportStateC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    Calls Qt's 'QString QMetaObjectPublisher::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobjectpublisher.html#tr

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
    #  QString QMetaObjectPublisher::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtWebChannel', 'ritual_ZN20QMetaObjectPublisher2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  def _qt_property_blockUpdatesStatus_offset() -> int:
    """
    Calls Qt's 'size_t
    QMetaObjectPublisher::_qt_property_blockUpdatesStatus_offset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html
    """
    #  size_t QMetaObjectPublisher::_qt_property_blockUpdatesStatus_offset()
    return Rituals.callFrom(
        'QtWebChannel',
        'ritual_ZN20QMetaObjectPublisher38_qt_property_blockUpdatesStatus_o'
        'ffsetEv',
    )

  @staticmethod
  def _qt_property_propertyUpdateIntervalTime_offset() -> int:
    """
    Calls Qt's 'size_t
    QMetaObjectPublisher::_qt_property_propertyUpdateIntervalTime_offset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html
    """
    #  size_t QMetaObjectPublisher::
    #      _qt_property_propertyUpdateIntervalTime_offset()
    return Rituals.callFrom(
        'QtWebChannel',
        'ritual_ZN20QMetaObjectPublisher46_qt_property_propertyUpdateInterv'
        'alTime_offsetEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMetaObjectPublisher'
  #  The signals Qt declares in QMetaObjectPublisher, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('blockUpdatesChanged',)

  #  A C++ QMetaObjectPublisher Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QMetaObjectPublisher'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMetaObjectPublisher, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  webChannel = Field()
  propertyUpdatesInitialized = Field()
  registeredObjects = Field()
  transportedWrappedObjects = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @webChannel.GET
  def _getWebChannel(self) -> Optional[QWebChannel]:
    """
    Reads Qt's data member 'QWebChannel * QMetaObjectPublisher::webChannel'.
    """
    #  reads the data member QWebChannel * QMetaObjectPublisher::webChannel
    address = self.uglySide.call(
        'ritual_get_20QMetaObjectPublisher10webChannel',
    )
    from . import QWebChannel
    return QWebChannel._cuteAt(address)

  @propertyUpdatesInitialized.GET
  def _getPropertyUpdatesInitialized(self) -> bool:
    """
    Reads Qt's data member 'bool
    QMetaObjectPublisher::propertyUpdatesInitialized'.
    """
    #  reads the data member bool
    #      QMetaObjectPublisher::propertyUpdatesInitialized
    return self.uglySide.call(
        'ritual_get_20QMetaObjectPublisher26propertyUpdatesInitialized',
    )

  @registeredObjects.GET
  def _getRegisteredObjects(self) -> QHash[str, QObject]:
    """
    Reads Qt's data member 'QHash<QString, QObject *>
    QMetaObjectPublisher::registeredObjects' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QMetaObjectPublisher. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<QString, QObject *>
    #      QMetaObjectPublisher::registeredObjects
    address = self.uglySide.call(
        'ritual_get_20QMetaObjectPublisher17registeredObjects',
    )
    return QHash[str, QObject]._cuteInside(address, self)

  @transportedWrappedObjects.GET
  def _getTransportedWrappedObjects(
      self,
  ) -> QMultiHash[QWebChannelAbstractTransport, str]:
    """
    Reads Qt's data member 'QMultiHash<QWebChannelAbstractTransport *,
    QString> QMetaObjectPublisher::transportedWrappedObjects' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QMetaObjectPublisher. It keeps this object alive while it is
    held.
    """
    #  reads the data member QMultiHash<QWebChannelAbstractTransport *,
    #      QString> QMetaObjectPublisher::transportedWrappedObjects
    address = self.uglySide.call(
        'ritual_get_20QMetaObjectPublisher25transportedWrappedObjects',
    )
    from . import QWebChannelAbstractTransport
    return QMultiHash[QWebChannelAbstractTransport, str]._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QMetaObjectPublisher::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QMetaObjectPublisher::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK20QMetaObjectPublisher10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(str)
  def unwrapObject(self, objectId: str) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QMetaObjectPublisher::unwrapObject(const QString
    &objectId) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html#unwrapObject

    Parameters
    ----------

    objectId : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QMetaObjectPublisher::unwrapObject(const QString &objectId)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK20QMetaObjectPublisher12unwrapObjectERK7QString',
        objectId,
    )
    return QObject._cuteAt(address)

  @overload(QMap[str, QVariant])
  def unwrapMap(self, map: QMap[str, QVariant]) -> QVariant:
    """
    Calls Qt's 'QVariant QMetaObjectPublisher::unwrapMap(QVariantMap map)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html#unwrapMap

    Parameters
    ----------

    map : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QMetaObjectPublisher::unwrapMap(QVariantMap map) const
    address = self.uglySide.call(
        'ritual_ZNK20QMetaObjectPublisher9unwrapMapE4QMapI7QString8QVariant'
        'E',
        self._valueOf(map),
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(QList[QVariant])
  def unwrapList(self, list: QList[QVariant]) -> QVariant:
    """
    Calls Qt's 'QVariant QMetaObjectPublisher::unwrapList(QVariantList list)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html#unwrapList

    Parameters
    ----------

    list : QList[QVariant]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QMetaObjectPublisher::unwrapList(QVariantList list) const
    address = self.uglySide.call(
        'ritual_ZNK20QMetaObjectPublisher10unwrapListE5QListI8QVariantE',
        self._valueOf(list),
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(QVariant)
  def unwrapVariant(self, value: QVariant) -> QVariant:
    """
    Calls Qt's 'QVariant QMetaObjectPublisher::unwrapVariant(const QVariant
    &value) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html#unwrapVariant

    Parameters
    ----------

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QMetaObjectPublisher::unwrapVariant(const QVariant &value)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK20QMetaObjectPublisher13unwrapVariantERK8QVariant',
        self._valueOf(value),
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(QJsonValue, int)
  def toVariant(self, value: QJsonValue, targetType: int) -> QVariant:
    """
    Calls Qt's 'QVariant QMetaObjectPublisher::toVariant(const QJsonValue
    &value, int targetType) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html#toVariant

    Parameters
    ----------

    value : QJsonValue
      Passed on as a value: Qt reads the C++ QJsonValue, which stays Python's
      own.

    targetType : int
      Passed on as it is.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QMetaObjectPublisher::toVariant(const QJsonValue &value, int
    #      targetType) const
    address = self.uglySide.call(
        'ritual_ZNK20QMetaObjectPublisher9toVariantERK10QJsonValuei',
        self._valueOf(value), targetType,
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(QJsonValue, int)
  def conversionScore(self, value: QJsonValue, targetType: int) -> int:
    """
    Calls Qt's 'int QMetaObjectPublisher::conversionScore(const QJsonValue
    &value, int targetType) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html#conversionScore

    Parameters
    ----------

    value : QJsonValue
      Passed on as a value: Qt reads the C++ QJsonValue, which stays Python's
      own.

    targetType : int
      Passed on as it is.
    """
    #  int QMetaObjectPublisher::conversionScore(const QJsonValue &value, int
    #      targetType) const
    return self.uglySide.call(
        'ritual_ZNK20QMetaObjectPublisher15conversionScoreERK10QJsonValuei',
        self._valueOf(value), targetType,
    )

  @overload(QMetaMethod, QJsonArray)
  def methodOverloadBadness(
      self,
      method: QMetaMethod,
      args: QJsonArray,
  ) -> int:
    """
    Calls Qt's 'int QMetaObjectPublisher::methodOverloadBadness(const
    QMetaMethod &method, const QJsonArray &args) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html#methodOverloadBadness

    Parameters
    ----------

    method : QMetaMethod
      Passed on as a value: Qt reads the C++ QMetaMethod, which stays
      Python's own.

    args : QJsonArray
      Passed on as a value: Qt reads the C++ QJsonArray, which stays Python's
      own.
    """
    #  int QMetaObjectPublisher::methodOverloadBadness(const QMetaMethod
    #      &method, const QJsonArray &args) const
    return self.uglySide.call(
        'ritual_ZNK20QMetaObjectPublisher21methodOverloadBadnessERK11QMetaM'
        'ethodRK10QJsonArray',
        self._valueOf(method), self._valueOf(args),
    )

  def blockUpdates(self) -> bool:
    """
    Calls Qt's 'bool QMetaObjectPublisher::blockUpdates() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html#blockUpdates
    """
    #  bool QMetaObjectPublisher::blockUpdates() const
    return self.uglySide.call(
        'ritual_ZNK20QMetaObjectPublisher12blockUpdatesEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @webChannel.SET
  def _setWebChannel(self, value: QWebChannel) -> None:
    """
    Writes Qt's data member 'QWebChannel * QMetaObjectPublisher::webChannel'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QWebChannel
    if not isinstance(value, (QWebChannel, NoneType)):
      raise TypeException('webChannel', value, QWebChannel, NoneType)
    #  writes the data member QWebChannel * QMetaObjectPublisher::webChannel
    self.uglySide.call(
        'ritual_set_20QMetaObjectPublisher10webChannel',
        self._addressOf(value),
    )

  @propertyUpdatesInitialized.SET
  def _setPropertyUpdatesInitialized(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QMetaObjectPublisher::propertyUpdatesInitialized'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('propertyUpdatesInitialized', value, bool)
    #  writes the data member bool
    #      QMetaObjectPublisher::propertyUpdatesInitialized
    self.uglySide.call(
        'ritual_set_20QMetaObjectPublisher26propertyUpdatesInitialized',
        value,
    )

  @registeredObjects.SET
  def _setRegisteredObjects(self, value: QHash[str, QObject]) -> None:
    """
    Writes Qt's data member 'QHash<QString, QObject *>
    QMetaObjectPublisher::registeredObjects'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QHash[str, QObject](value)
    if not isinstance(value, QHash[str, QObject]):
      raise TypeException('registeredObjects', value, QHash[str, QObject])
    #  writes the data member QHash<QString, QObject *>
    #      QMetaObjectPublisher::registeredObjects
    self.uglySide.call(
        'ritual_set_20QMetaObjectPublisher17registeredObjects',
        self._valueOf(value),
    )

  @transportedWrappedObjects.SET
  def _setTransportedWrappedObjects(
      self,
      value: QMultiHash[QWebChannelAbstractTransport, str],
  ) -> None:
    """
    Writes Qt's data member 'QMultiHash<QWebChannelAbstractTransport *,
    QString> QMetaObjectPublisher::transportedWrappedObjects'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QWebChannelAbstractTransport
    if isinstance(value, (list, tuple)):
      value = QMultiHash[QWebChannelAbstractTransport, str](value)
    if not isinstance(value, QMultiHash[QWebChannelAbstractTransport, str]):
      raise TypeException(
          'transportedWrappedObjects', value, QMultiHash[QWebChannelAbstractTransport, str])
    #  writes the data member QMultiHash<QWebChannelAbstractTransport *,
    #      QString> QMetaObjectPublisher::transportedWrappedObjects
    self.uglySide.call(
        'ritual_set_20QMetaObjectPublisher25transportedWrappedObjects',
        self._valueOf(value),
    )

  @overload(bool, QWebChannelAbstractTransport)
  @overload(bool, NoneType)
  def setClientIsIdle(
      self,
      isIdle: bool,
      transport: Optional[QWebChannelAbstractTransport],
  ) -> None:
    """
    Calls Qt's 'void QMetaObjectPublisher::setClientIsIdle(bool isIdle,
    QWebChannelAbstractTransport *transport)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html#setClientIsIdle

    Parameters
    ----------

    isIdle : bool
      Passed on as it is.

    transport : Optional[QWebChannelAbstractTransport]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMetaObjectPublisher::setClientIsIdle(bool isIdle,
    #      QWebChannelAbstractTransport *transport)
    self.uglySide.call(
        'ritual_ZN20QMetaObjectPublisher15setClientIsIdleEbP28QWebChannelAb'
        'stractTransport',
        isIdle, self._addressOf(transport),
    )

  @overload(QObject, int, QJsonValue)
  @overload(NoneType, int, QJsonValue)
  def setProperty(
      self,
      object: Optional[QObject],
      propertyIndex: int,
      value: QJsonValue,
  ) -> None:
    """
    Calls Qt's 'void QMetaObjectPublisher::setProperty(QObject *object, const
    int propertyIndex, const QJsonValue &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html#setProperty

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    propertyIndex : int
      Passed on as it is.

    value : QJsonValue
      Passed on as a value: Qt reads the C++ QJsonValue, which stays Python's
      own.
    """
    #  void QMetaObjectPublisher::setProperty(QObject *object, const int
    #      propertyIndex, const QJsonValue &value)
    self.uglySide.call(
        'ritual_ZN20QMetaObjectPublisher11setPropertyEP7QObjectiRK10QJsonVa'
        'lue',
        self._addressOf(object, 'QObject'), propertyIndex,
        self._valueOf(value),
    )

  @overload(int)
  def setPropertyUpdateInterval(self, ms: int) -> None:
    """
    Calls Qt's 'void QMetaObjectPublisher::setPropertyUpdateInterval(int
    ms)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html

    Parameters
    ----------

    ms : int
      Passed on as it is.
    """
    #  void QMetaObjectPublisher::setPropertyUpdateInterval(int ms)
    self.uglySide.call(
        'ritual_ZN20QMetaObjectPublisher25setPropertyUpdateIntervalEi', ms,
    )

  @overload(bool)
  def setBlockUpdates(self, block: bool) -> None:
    """
    Calls Qt's 'void QMetaObjectPublisher::setBlockUpdates(bool block)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html#setBlockUpdates

    Parameters
    ----------

    block : bool
      Passed on as it is.
    """
    #  void QMetaObjectPublisher::setBlockUpdates(bool block)
    self.uglySide.call(
        'ritual_ZN20QMetaObjectPublisher15setBlockUpdatesEb', block,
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

  @overload(QWebChannel)
  @overload(NoneType)
  def __init__(self, webChannel: Optional[QWebChannel]) -> None:
    """
    Notes what was given, for Qt's
    'QMetaObjectPublisher::QMetaObjectPublisher(QWebChannel *webChannel)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html#QMetaObjectPublisher

    Parameters
    ----------

    webChannel : Optional[QWebChannel]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QMetaObjectPublisher::QMetaObjectPublisher(QWebChannel *webChannel)
    self._noteCreation(QMetaObjectPublisher, lambda: Rituals.callFrom(
        'QtWebChannel', 'ritual_ZN20QMetaObjectPublisherC1EP11QWebChannel',
        self._addressOf(webChannel),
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

  @overload(str, QObject)
  @overload(str, NoneType)
  def registerObject(self, id: str, object: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QMetaObjectPublisher::registerObject(const QString &id,
    QObject *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html#registerObject

    Parameters
    ----------

    id : str
      Passed on as it is: a QString is made of it for the call.

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMetaObjectPublisher::registerObject(const QString &id, QObject
    #      *object)
    self.uglySide.call(
        'ritual_ZN20QMetaObjectPublisher14registerObjectERK7QStringP7QObjec'
        't',
        id, self._addressOf(object, 'QObject'),
    )

  @overload(QJsonObject)
  def broadcastMessage(self, message: QJsonObject) -> None:
    """
    Calls Qt's 'void QMetaObjectPublisher::broadcastMessage(const QJsonObject
    &message) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html#broadcastMessage

    Parameters
    ----------

    message : QJsonObject
      Passed on as a value: Qt reads the C++ QJsonObject, which stays
      Python's own.
    """
    #  void QMetaObjectPublisher::broadcastMessage(const QJsonObject
    #      &message) const
    self.uglySide.call(
        'ritual_ZNK20QMetaObjectPublisher16broadcastMessageERK11QJsonObject',
        self._valueOf(message),
    )

  @overload(QJsonObject)
  def enqueueBroadcastMessage(self, message: QJsonObject) -> None:
    """
    Calls Qt's 'void QMetaObjectPublisher::enqueueBroadcastMessage(const
    QJsonObject &message)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html#enqueueBroadcastMessage

    Parameters
    ----------

    message : QJsonObject
      Passed on as a value: Qt reads the C++ QJsonObject, which stays
      Python's own.
    """
    #  void QMetaObjectPublisher::enqueueBroadcastMessage(const QJsonObject
    #      &message)
    self.uglySide.call(
        'ritual_ZN20QMetaObjectPublisher23enqueueBroadcastMessageERK11QJson'
        'Object',
        self._valueOf(message),
    )

  @overload(QJsonObject, QWebChannelAbstractTransport)
  @overload(QJsonObject, NoneType)
  def enqueueMessage(
      self,
      message: QJsonObject,
      transport: Optional[QWebChannelAbstractTransport],
  ) -> None:
    """
    Calls Qt's 'void QMetaObjectPublisher::enqueueMessage(const QJsonObject
    &message, QWebChannelAbstractTransport *transport)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html#enqueueMessage

    Parameters
    ----------

    message : QJsonObject
      Passed on as a value: Qt reads the C++ QJsonObject, which stays
      Python's own.

    transport : Optional[QWebChannelAbstractTransport]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMetaObjectPublisher::enqueueMessage(const QJsonObject &message,
    #      QWebChannelAbstractTransport *transport)
    self.uglySide.call(
        'ritual_ZN20QMetaObjectPublisher14enqueueMessageERK11QJsonObjectP28'
        'QWebChannelAbstractTransport',
        self._valueOf(message), self._addressOf(transport),
    )

  @overload(QWebChannelAbstractTransport)
  @overload(NoneType)
  def sendEnqueuedPropertyUpdates(
      self,
      transport: Optional[QWebChannelAbstractTransport],
  ) -> None:
    """
    Calls Qt's 'void QMetaObjectPublisher::sendEnqueuedPropertyUpdates(
    QWebChannelAbstractTransport *transport)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html

    Parameters
    ----------

    transport : Optional[QWebChannelAbstractTransport]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMetaObjectPublisher::sendEnqueuedPropertyUpdates(
    #      QWebChannelAbstractTransport *transport)
    self.uglySide.call(
        'ritual_ZN20QMetaObjectPublisher27sendEnqueuedPropertyUpdatesEP28QW'
        'ebChannelAbstractTransport',
        self._addressOf(transport),
    )

  @overload(QObject, QWebChannelAbstractTransport)
  @overload(QObject, NoneType)
  @overload(NoneType, QWebChannelAbstractTransport)
  @overload(NoneType, NoneType)
  def classInfoForObject(
      self,
      object: Optional[QObject],
      transport: Optional[QWebChannelAbstractTransport],
  ) -> QJsonObject:
    """
    Calls Qt's 'QJsonObject QMetaObjectPublisher::classInfoForObject(const
    QObject *object, QWebChannelAbstractTransport *transport)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html#classInfoForObject

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    transport : Optional[QWebChannelAbstractTransport]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QJsonObject
      A new cute QJsonObject around the copy Qt gave back. Python owns it.
    """
    #  QJsonObject QMetaObjectPublisher::classInfoForObject(const QObject
    #      *object, QWebChannelAbstractTransport *transport)
    address = self.uglySide.call(
        'ritual_ZN20QMetaObjectPublisher18classInfoForObjectEPK7QObjectP28Q'
        'WebChannelAbstractTransport',
        self._addressOf(object, 'QObject'), self._addressOf(transport),
    )
    from ..QtCore import QJsonObject
    return QJsonObject._cuteOwning(address)

  @overload(QWebChannelAbstractTransport)
  @overload(NoneType)
  def isClientIdle(
      self,
      transport: Optional[QWebChannelAbstractTransport],
  ) -> bool:
    """
    Calls Qt's 'bool
    QMetaObjectPublisher::isClientIdle(QWebChannelAbstractTransport
    *transport)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html#isClientIdle

    Parameters
    ----------

    transport : Optional[QWebChannelAbstractTransport]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QMetaObjectPublisher::isClientIdle(QWebChannelAbstractTransport
    #      *transport)
    return self.uglySide.call(
        'ritual_ZN20QMetaObjectPublisher12isClientIdleEP28QWebChannelAbstra'
        'ctTransport',
        self._addressOf(transport),
    )

  @overload(QWebChannelAbstractTransport)
  @overload(NoneType)
  def initializeClient(
      self,
      transport: Optional[QWebChannelAbstractTransport],
  ) -> QJsonObject:
    """
    Calls Qt's 'QJsonObject
    QMetaObjectPublisher::initializeClient(QWebChannelAbstractTransport
    *transport)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html#initializeClient

    Parameters
    ----------

    transport : Optional[QWebChannelAbstractTransport]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QJsonObject
      A new cute QJsonObject around the copy Qt gave back. Python owns it.
    """
    #  QJsonObject QMetaObjectPublisher::initializeClient(
    #      QWebChannelAbstractTransport *transport)
    address = self.uglySide.call(
        'ritual_ZN20QMetaObjectPublisher16initializeClientEP28QWebChannelAb'
        'stractTransport',
        self._addressOf(transport),
    )
    from ..QtCore import QJsonObject
    return QJsonObject._cuteOwning(address)

  @overload(QObject, QJsonObject)
  @overload(NoneType, QJsonObject)
  def initializePropertyUpdates(
      self,
      object: Optional[QObject],
      objectInfo: QJsonObject,
  ) -> None:
    """
    Calls Qt's 'void QMetaObjectPublisher::initializePropertyUpdates(QObject
    *const object, const QJsonObject &objectInfo)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    objectInfo : QJsonObject
      Passed on as a value: Qt reads the C++ QJsonObject, which stays
      Python's own.
    """
    #  void QMetaObjectPublisher::initializePropertyUpdates(QObject *const
    #      object, const QJsonObject &objectInfo)
    self.uglySide.call(
        'ritual_ZN20QMetaObjectPublisher25initializePropertyUpdatesEP7QObje'
        'ctRK11QJsonObject',
        self._addressOf(object, 'QObject'), self._valueOf(objectInfo),
    )

  def sendPendingPropertyUpdates(self) -> None:
    """
    Calls Qt's 'void QMetaObjectPublisher::sendPendingPropertyUpdates()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html
    """
    #  void QMetaObjectPublisher::sendPendingPropertyUpdates()
    self.uglySide.call(
        'ritual_ZN20QMetaObjectPublisher26sendPendingPropertyUpdatesEv',
    )

  @overload(QObject, QMetaMethod, QJsonArray)
  @overload(NoneType, QMetaMethod, QJsonArray)
  def invokeMethod_helper(
      self,
      object: Optional[QObject],
      method: QMetaMethod,
      args: QJsonArray,
  ) -> QVariant:
    """
    Calls Qt's 'QVariant QMetaObjectPublisher::invokeMethod_helper(QObject
    *const object, const QMetaMethod &method, const QJsonArray &args)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html#invokeMethod_helper

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    method : QMetaMethod
      Passed on as a value: Qt reads the C++ QMetaMethod, which stays
      Python's own.

    args : QJsonArray
      Passed on as a value: Qt reads the C++ QJsonArray, which stays Python's
      own.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QMetaObjectPublisher::invokeMethod_helper(QObject *const
    #      object, const QMetaMethod &method, const QJsonArray &args)
    address = self.uglySide.call(
        'ritual_ZN20QMetaObjectPublisher19invokeMethod_helperEP7QObjectRK11'
        'QMetaMethodRK10QJsonArray',
        self._addressOf(object, 'QObject'), self._valueOf(method),
        self._valueOf(args),
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(QObject, QMetaMethod, QJsonArray)
  @overload(NoneType, QMetaMethod, QJsonArray)
  def invokeMethod(
      self,
      object: Optional[QObject],
      method: QMetaMethod,
      args: QJsonArray,
  ) -> QVariant:
    """
    Calls Qt's 'QVariant QMetaObjectPublisher::invokeMethod(QObject *const
    object, const QMetaMethod &method, const QJsonArray &args)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html#invokeMethod

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    method : QMetaMethod
      Passed on as a value: Qt reads the C++ QMetaMethod, which stays
      Python's own.

    args : QJsonArray
      Passed on as a value: Qt reads the C++ QJsonArray, which stays Python's
      own.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QMetaObjectPublisher::invokeMethod(QObject *const object,
    #      const QMetaMethod &method, const QJsonArray &args)
    address = self.uglySide.call(
        'ritual_ZN20QMetaObjectPublisher12invokeMethodEP7QObjectRK11QMetaMe'
        'thodRK10QJsonArray',
        self._addressOf(object, 'QObject'), self._valueOf(method),
        self._valueOf(args),
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(QObject, int, QJsonArray)
  @overload(NoneType, int, QJsonArray)
  def invokeMethod(
      self,
      object: Optional[QObject],
      methodIndex: int,
      args: QJsonArray,
  ) -> QVariant:
    """
    Calls Qt's 'QVariant QMetaObjectPublisher::invokeMethod(QObject *const
    object, const int methodIndex, const QJsonArray &args)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html#invokeMethod

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    methodIndex : int
      Passed on as it is.

    args : QJsonArray
      Passed on as a value: Qt reads the C++ QJsonArray, which stays Python's
      own.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QMetaObjectPublisher::invokeMethod(QObject *const object,
    #      const int methodIndex, const QJsonArray &args)
    address = self.uglySide.call(
        'ritual_ZN20QMetaObjectPublisher12invokeMethodEP7QObjectiRK10QJsonA'
        'rray',
        self._addressOf(object, 'QObject'), methodIndex, self._valueOf(args),
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(QObject, QByteArray, QJsonArray)
  @overload(NoneType, QByteArray, QJsonArray)
  def invokeMethod(
      self,
      object: Optional[QObject],
      methodName: QByteArray,
      args: QJsonArray,
  ) -> QVariant:
    """
    Calls Qt's 'QVariant QMetaObjectPublisher::invokeMethod(QObject *const
    object, const QByteArray &methodName, const QJsonArray &args)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html#invokeMethod

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    methodName : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    args : QJsonArray
      Passed on as a value: Qt reads the C++ QJsonArray, which stays Python's
      own.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QMetaObjectPublisher::invokeMethod(QObject *const object,
    #      const QByteArray &methodName, const QJsonArray &args)
    address = self.uglySide.call(
        'ritual_ZN20QMetaObjectPublisher12invokeMethodEP7QObjectRK10QByteAr'
        'rayRK10QJsonArray',
        self._addressOf(object, 'QObject'), self._valueOf(methodName),
        self._valueOf(args),
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(QObject, int, QList[QVariant])
  @overload(NoneType, int, QList[QVariant])
  def signalEmitted(
      self,
      object: Optional[QObject],
      signalIndex: int,
      arguments: QList[QVariant],
  ) -> None:
    """
    Calls Qt's 'void QMetaObjectPublisher::signalEmitted(const QObject
    *object, const int signalIndex, const QVariantList &arguments)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html#signalEmitted

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    signalIndex : int
      Passed on as it is.

    arguments : QList[QVariant]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QMetaObjectPublisher::signalEmitted(const QObject *object, const
    #      int signalIndex, const QVariantList &arguments)
    self.uglySide.call(
        'ritual_ZN20QMetaObjectPublisher13signalEmittedEPK7QObjectiRK5QList'
        'I8QVariantE',
        self._addressOf(object, 'QObject'), signalIndex,
        self._valueOf(arguments),
    )

  @overload(QObject, int)
  @overload(NoneType, int)
  def propertyValueChanged(
      self,
      object: Optional[QObject],
      propertyIndex: int,
  ) -> None:
    """
    Calls Qt's 'void QMetaObjectPublisher::propertyValueChanged(const QObject
    *object, const int propertyIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html#propertyValueChanged

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    propertyIndex : int
      Passed on as it is.
    """
    #  void QMetaObjectPublisher::propertyValueChanged(const QObject *object,
    #      const int propertyIndex)
    self.uglySide.call(
        'ritual_ZN20QMetaObjectPublisher20propertyValueChangedEPK7QObjecti',
        self._addressOf(object, 'QObject'), propertyIndex,
    )

  @overload()
  @overload(bool)
  def startPropertyUpdateTimer(self, forceRestart: bool = False) -> None:
    """
    Calls Qt's 'void QMetaObjectPublisher::startPropertyUpdateTimer(bool
    forceRestart)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html#startPropertyUpdateTimer

    Parameters
    ----------

    forceRestart : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QMetaObjectPublisher::startPropertyUpdateTimer(bool forceRestart)
    self.uglySide.call(
        'ritual_ZN20QMetaObjectPublisher24startPropertyUpdateTimerEb',
        forceRestart,
    )

  @overload(QObject)
  @overload(NoneType)
  def objectDestroyed(self, object: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QMetaObjectPublisher::objectDestroyed(const QObject
    *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html#objectDestroyed

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMetaObjectPublisher::objectDestroyed(const QObject *object)
    self.uglySide.call(
        'ritual_ZN20QMetaObjectPublisher15objectDestroyedEPK7QObject',
        self._addressOf(object, 'QObject'),
    )

  @overload(QWebChannelAbstractTransport)
  @overload(NoneType)
  def transportRemoved(
      self,
      transport: Optional[QWebChannelAbstractTransport],
  ) -> None:
    """
    Calls Qt's 'void
    QMetaObjectPublisher::transportRemoved(QWebChannelAbstractTransport
    *transport)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html#transportRemoved

    Parameters
    ----------

    transport : Optional[QWebChannelAbstractTransport]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMetaObjectPublisher::transportRemoved(
    #      QWebChannelAbstractTransport *transport)
    self.uglySide.call(
        'ritual_ZN20QMetaObjectPublisher16transportRemovedEP28QWebChannelAb'
        'stractTransport',
        self._addressOf(transport),
    )

  @overload(QVariant, QWebChannelAbstractTransport)
  @overload(QVariant, NoneType)
  @overload(QVariant, QWebChannelAbstractTransport, str)
  @overload(QVariant, NoneType, str)
  def wrapResult(
      self,
      result: QVariant,
      transport: Optional[QWebChannelAbstractTransport],
      parentObjectId: str = '',
  ) -> QJsonValue:
    """
    Calls Qt's 'QJsonValue QMetaObjectPublisher::wrapResult(const QVariant
    &result, QWebChannelAbstractTransport *transport, const QString
    &parentObjectId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html#wrapResult

    Parameters
    ----------

    result : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    transport : Optional[QWebChannelAbstractTransport]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parentObjectId : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    Returns
    -------

    QJsonValue
      A new cute QJsonValue around the copy Qt gave back. Python owns it.
    """
    #  QJsonValue QMetaObjectPublisher::wrapResult(const QVariant &result,
    #      QWebChannelAbstractTransport *transport, const QString
    #      &parentObjectId)
    address = self.uglySide.call(
        'ritual_ZN20QMetaObjectPublisher10wrapResultERK8QVariantP28QWebChan'
        'nelAbstractTransportRK7QString',
        self._valueOf(result), self._addressOf(transport), parentObjectId,
    )
    from ..QtCore import QJsonValue
    return QJsonValue._cuteOwning(address)

  @overload(QList[QVariant], QWebChannelAbstractTransport)
  @overload(QList[QVariant], NoneType)
  @overload(QList[QVariant], QWebChannelAbstractTransport, str)
  @overload(QList[QVariant], NoneType, str)
  def wrapList(
      self,
      list: QList[QVariant],
      transport: Optional[QWebChannelAbstractTransport],
      parentObjectId: str = '',
  ) -> QJsonArray:
    """
    Calls Qt's 'QJsonArray QMetaObjectPublisher::wrapList(const QVariantList
    &list, QWebChannelAbstractTransport *transport, const QString
    &parentObjectId)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobjectpublisher.html#wrapList

    Parameters
    ----------

    list : QList[QVariant]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    transport : Optional[QWebChannelAbstractTransport]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parentObjectId : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    Returns
    -------

    QJsonArray
      A new cute QJsonArray around the copy Qt gave back. Python owns it.
    """
    #  QJsonArray QMetaObjectPublisher::wrapList(const QVariantList &list,
    #      QWebChannelAbstractTransport *transport, const QString
    #      &parentObjectId)
    address = self.uglySide.call(
        'ritual_ZN20QMetaObjectPublisher8wrapListERK5QListI8QVariantEP28QWe'
        'bChannelAbstractTransportRK7QString',
        self._valueOf(list), self._addressOf(transport), parentObjectId,
    )
    from ..QtCore import QJsonArray
    return QJsonArray._cuteOwning(address)

  @overload(QMap[str, QVariant], QWebChannelAbstractTransport)
  @overload(QMap[str, QVariant], NoneType)
  @overload(QMap[str, QVariant], QWebChannelAbstractTransport, str)
  @overload(QMap[str, QVariant], NoneType, str)
  def wrapMap(
      self,
      map: QMap[str, QVariant],
      transport: Optional[QWebChannelAbstractTransport],
      parentObjectId: str = '',
  ) -> QJsonObject:
    """
    Calls Qt's 'QJsonObject QMetaObjectPublisher::wrapMap(const QVariantMap
    &map, QWebChannelAbstractTransport *transport, const QString
    &parentObjectId)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaobjectpublisher.html#wrapMap

    Parameters
    ----------

    map : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.

    transport : Optional[QWebChannelAbstractTransport]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parentObjectId : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    Returns
    -------

    QJsonObject
      A new cute QJsonObject around the copy Qt gave back. Python owns it.
    """
    #  QJsonObject QMetaObjectPublisher::wrapMap(const QVariantMap &map,
    #      QWebChannelAbstractTransport *transport, const QString
    #      &parentObjectId)
    address = self.uglySide.call(
        'ritual_ZN20QMetaObjectPublisher7wrapMapERK4QMapI7QString8QVariantE'
        'P28QWebChannelAbstractTransportRKS1_',
        self._valueOf(map), self._addressOf(transport), parentObjectId,
    )
    from ..QtCore import QJsonObject
    return QJsonObject._cuteOwning(address)

  @overload(QObject)
  @overload(NoneType)
  def deleteWrappedObject(self, object: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QMetaObjectPublisher::deleteWrappedObject(QObject
    *object) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html#deleteWrappedObject

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMetaObjectPublisher::deleteWrappedObject(QObject *object) const
    self.uglySide.call(
        'ritual_ZNK20QMetaObjectPublisher19deleteWrappedObjectEP7QObject',
        self._addressOf(object, 'QObject'),
    )

  def propertyUpdateInterval(self) -> int:
    """
    Calls Qt's 'int QMetaObjectPublisher::propertyUpdateInterval()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html#propertyUpdateInterval
    """
    #  int QMetaObjectPublisher::propertyUpdateInterval()
    return self.uglySide.call(
        'ritual_ZN20QMetaObjectPublisher22propertyUpdateIntervalEv',
    )

  @overload(bool)
  def blockUpdatesChanged(self, block: bool) -> None:
    """
    Calls Qt's 'void QMetaObjectPublisher::blockUpdatesChanged(bool block)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html#blockUpdatesChanged

    Parameters
    ----------

    block : bool
      Passed on as it is.
    """
    #  void QMetaObjectPublisher::blockUpdatesChanged(bool block)
    self.uglySide.call(
        'ritual_ZN20QMetaObjectPublisher19blockUpdatesChangedEb', block,
    )

  @overload(QJsonObject, QWebChannelAbstractTransport)
  @overload(QJsonObject, NoneType)
  def handleMessage(
      self,
      message: QJsonObject,
      transport: Optional[QWebChannelAbstractTransport],
  ) -> None:
    """
    Calls Qt's 'void QMetaObjectPublisher::handleMessage(const QJsonObject
    &message, QWebChannelAbstractTransport *transport)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html#handleMessage

    Parameters
    ----------

    message : QJsonObject
      Passed on as a value: Qt reads the C++ QJsonObject, which stays
      Python's own.

    transport : Optional[QWebChannelAbstractTransport]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMetaObjectPublisher::handleMessage(const QJsonObject &message,
    #      QWebChannelAbstractTransport *transport)
    self.uglySide.call(
        'ritual_ZN20QMetaObjectPublisher13handleMessageERK11QJsonObjectP28Q'
        'WebChannelAbstractTransport',
        self._valueOf(message), self._addressOf(transport),
    )

  @overload(QTimerEvent)
  @overload(NoneType)
  def timerEvent(self, event: Optional[QTimerEvent]) -> None:
    """
    Calls Qt's 'void QMetaObjectPublisher::timerEvent(QTimerEvent *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html#timerEvent

    Parameters
    ----------

    event : Optional[QTimerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMetaObjectPublisher::timerEvent(QTimerEvent *a0)
    ritual = 'ritual_ZN20QMetaObjectPublisher10timerEventEP11QTimerEvent'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QMetaObjectPublisher10timerEventEP11QTimerEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  def onBlockUpdatesChanged(self) -> None:
    """
    Calls Qt's 'void QMetaObjectPublisher::onBlockUpdatesChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html#onBlockUpdatesChanged
    """
    #  void QMetaObjectPublisher::onBlockUpdatesChanged()
    self.uglySide.call(
        'ritual_ZN20QMetaObjectPublisher21onBlockUpdatesChangedEv',
    )

  @overload(QObject)
  @overload(NoneType)
  def signalHandlerFor(self, object: Optional[QObject]) -> Optional[int]:
    """
    Calls Qt's 'SignalHandler<QMetaObjectPublisher>
    *QMetaObjectPublisher::signalHandlerFor(const QObject *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaobjectpublisher.html#signalHandlerFor

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'SignalHandler<QMetaObjectPublisher> *', as
      a number; None when Qt gave back no address.
    """
    #  SignalHandler<QMetaObjectPublisher>
    #      *QMetaObjectPublisher::signalHandlerFor(const QObject *object)
    return self.uglySide.call(
        'ritual_ZN20QMetaObjectPublisher16signalHandlerForEPK7QObject',
        self._addressOf(object, 'QObject'),
    )
