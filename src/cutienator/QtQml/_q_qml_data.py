"""
QQmlData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmldata_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlData to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QAbstractDeclarativeData, QList
from . import QQmlPropertyCache

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QObject, QObjectPrivate
  from . import QQmlEngine, QQmlNotifierEndpoint
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QObjectPrivate = WAIT['QObjectPrivate']
  QQmlEngine = WAIT['QQmlEngine']
  QQmlNotifierEndpoint = WAIT['QQmlNotifierEndpoint']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlData(QAbstractDeclarativeData):
  """
  The cute side of Qt's QQmlData: a plain Python object standing in front of
  one C++ QQmlData.

  It is built on the cute 'QAbstractDeclarativeData', as Qt's QQmlData is
  built on Qt's QAbstractDeclarativeData, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlData that has a ritual and that Python can call
  so far, 39 names in all: 'init', 'destroyed', 'signalEmitted', 'receivers',
  'isSignalConnected', 'setImplicitDestructible', 'notify', 'addNotify',
  'endpointCount', 'signalHasEndpoint', 'connectEndpoint',
  'disconnectNotifiers', 'hasBindingBit', 'setBindingBit', 'clearBindingBit',
  'hasPendingBindingBit', 'setPendingBindingBit', 'clearPendingBindingBit',
  'releaseDeferredData', 'get', 'keepAliveDuringGarbageCollection',
  'hasExtendedData', 'attachedProperties', 'wasDeleted', 'markAsDeleted',
  'setQueuedForDeletion', 'flushPendingBinding', 'ensurePropertyCache',
  'offsetForBit', 'bitFlagForBit', 'clear', 'createQQmlData',
  'createPropertyCache', 'removeFromContext', 'clearBindings',
  'clearSignalHandlers', 'hasBitSet', 'clearBit', 'setBit'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's QQmlData
  that Python can read are attributes, 26 in all: 'ownMemory',
  'indestructible', 'explicitIndestructibleSet', 'hasTaintedV4Object',
  'isQueuedForDeletion', 'rootObjectInCreation', 'hasInterceptorMetaObject',
  'hasVMEMetaObject', 'hasConstWrapper', 'dummy', 'bindingBitsArraySize',
  'context', 'outerContext', 'bindings', 'signalHandlers',
  'nextContextObject', 'prevContextObject', 'lineNumber', 'columnNumber',
  'jsEngineId', 'deferredData', 'cuObjectIndex', 'jsWrapper',
  'propertyCache', 'guards', 'extendedData'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlData::~QQmlData()': the destructor: Python never removes a C++
    QQmlData.
  - Qt's 'void QQmlData::deferData(int objectIndex, const
    QQmlRefPointer<QV4::ExecutableCompilationUnit> &a1, const
    QQmlRefPointer<QQmlContextData> &a2, const QString
    &inlineComponentName)': names
    'QQmlRefPointer<QV4::ExecutableCompilationUnit>', which has no cute class
    yet.
  - Qt's 'writes the data member QQmlData ** QQmlData::prevContextObject': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member QQmlDataExtended * QQmlData::extendedData':
    a data member of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  5 of the 53 functions Qt declares: 4 forbidden; 1 takes or gives a type
  that cannot be passed yet.

  What to expect
  --------------

  - The C++ QQmlData is created at the first use, not by 'QQmlData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlData.
  - Each name of Qt's QQmlData that has no cute function yet, 'deferData',
    'growBits', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  - Qt's QQmlData has static functions beside functions of the object at
    'destroyed', 'flushPendingBinding'. Through an object, as in C++, a call
    only a static function takes is handed to it, through the class.
  """

  #  The enums Qt writes inside QQmlData, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class DeleteNotifyList(CuteNum, scoped=True):
    """
    The enum 'QQmlData::DeleteNotifyList' of Qt, with the 2 names Qt gives in
    it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    Yes = Kee[int](0)
    No = Kee[int](1)

  class Ownership(CuteNum):
    """
    The enum 'QQmlData::Ownership' of Qt, with the 2 names Qt gives in it.
    """

    DoesNotOwnMemory = Kee[int](0)
    OwnsMemory = Kee[int](1)

  #  The classes Qt writes inside QQmlData, each a class in here as in C++.

  class DeferredData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlData::DeferredData: a plain Python object
    standing in front of one C++ QQmlData::DeferredData.

    What exists
    -----------

    No function of Qt's QQmlData::DeferredData yet. It can be made from
    Python, in 1 way; see '__init__'. The data members of Qt's
    QQmlData::DeferredData that Python can read are attributes, 2 in all:
    'deferredIdx', 'inlineComponentName'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlData::DeferredData::~DeferredData()': the destructor: Python
      never removes a C++ QQmlData::DeferredData.

    What has no ritual
    ------------------

    2 of the 4 functions Qt declares: 2 forbidden.

    What to expect
    --------------

    - The C++ QQmlData::DeferredData is created at the first use, not by
      'QQmlData::DeferredData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QQmlData::DeferredData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlData::DeferredData'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlData::DeferredData, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    deferredIdx = Field()
    inlineComponentName = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @deferredIdx.GET
    def _getDeferredIdx(self) -> int:
      """
      Reads Qt's data member 'unsigned int
      QQmlData::DeferredData::deferredIdx'.
      """
      #  reads the data member unsigned int
      #      QQmlData::DeferredData::deferredIdx
      return self.uglySide.call(
          'ritual_get_8QQmlData12DeferredData11deferredIdx',
      )

    @inlineComponentName.GET
    def _getInlineComponentName(self) -> str:
      """
      Reads Qt's data member 'QString
      QQmlData::DeferredData::inlineComponentName'.
      """
      #  reads the data member QString
      #      QQmlData::DeferredData::inlineComponentName
      return self.uglySide.call(
          'ritual_get_8QQmlData12DeferredData19inlineComponentName',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @deferredIdx.SET
    def _setDeferredIdx(self, value: int) -> None:
      """
      Writes Qt's data member 'unsigned int
      QQmlData::DeferredData::deferredIdx'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('deferredIdx', value, int)
      #  writes the data member unsigned int
      #      QQmlData::DeferredData::deferredIdx
      self.uglySide.call(
          'ritual_set_8QQmlData12DeferredData11deferredIdx', value,
      )

    @inlineComponentName.SET
    def _setInlineComponentName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QQmlData::DeferredData::inlineComponentName'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('inlineComponentName', value, str)
      #  writes the data member QString
      #      QQmlData::DeferredData::inlineComponentName
      self.uglySide.call(
          'ritual_set_8QQmlData12DeferredData19inlineComponentName', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlData::DeferredData::DeferredData()', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmldata-deferreddata.html#DeferredData
      """
      #  QQmlData::DeferredData::DeferredData()
      self._noteCreation(QQmlData.DeferredData, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN8QQmlData12DeferredDataC1Ev',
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

  #  Qt's 'QList<QQmlData::DeferredData *>': the list of
  #  QQmlData::DeferredData, which 'QList[DeferredData]' gives. It is made
  #  here, so that there is one as soon as there can be a
  #  QQmlData::DeferredData.
  QList.createSpecialization(
      DeferredData, 'address',
      make='ritual_list_make_QQmlData__DeferredData_ptr',
      add='ritual_list_add_QQmlData__DeferredData_ptr',
      size='ritual_list_size_QQmlData__DeferredData_ptr',
      at='ritual_list_at_QQmlData__DeferredData_ptr',
      drop='ritual_list_drop_QQmlData__DeferredData_ptr',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def init() -> None:
    """
    Calls Qt's 'void QQmlData::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#init
    """
    #  void QQmlData::init()
    Rituals.callFrom('QtQml', 'ritual_ZN8QQmlData4initEv')

  @staticmethod
  @overload(QAbstractDeclarativeData, QObject)
  @overload(QAbstractDeclarativeData, NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  def destroyed(
      d: Optional[QAbstractDeclarativeData],
      o: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void QQmlData::destroyed(QAbstractDeclarativeData *a0,
    QObject *a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#destroyed

    Parameters
    ----------

    d : Optional[QAbstractDeclarativeData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlData::destroyed(QAbstractDeclarativeData *a0, QObject *a1)
    Rituals.callFrom(
        'QtQml',
        'ritual_ZN8QQmlData9destroyedEP24QAbstractDeclarativeDataP7QObject',
        CuteMixin._addressOf(d), CuteMixin._addressOf(o, 'QObject'),
    )

  @overload(QObject)
  @overload(NoneType)
  def destroyed(self, object: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QQmlData::destroyed(QObject *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#destroyed

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlData::destroyed(QObject *a0)
    self.uglySide.call(
        'ritual_ZN8QQmlData9destroyedEP7QObject',
        self._addressOf(object, 'QObject'),
    )

  @overload(QAbstractDeclarativeData, QObject)
  @overload(QAbstractDeclarativeData, NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  def destroyed(self, *args: object, **kwargs: object) -> None:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QQmlData.destroyed(...)', which
    calls Qt's 'static void QQmlData::destroyed(QAbstractDeclarativeData *a0,
    QObject *a1)'.
    """
    return QQmlData.destroyed(*args, **kwargs)

  @staticmethod
  @overload(QAbstractDeclarativeData, QObject, int, object)
  @overload(QAbstractDeclarativeData, NoneType, int, object)
  @overload(NoneType, QObject, int, object)
  @overload(NoneType, NoneType, int, object)
  def signalEmitted(
      a0: Optional[QAbstractDeclarativeData],
      object: Optional[QObject],
      index: int,
      a: object,
  ) -> None:
    """
    Calls Qt's 'void QQmlData::signalEmitted(QAbstractDeclarativeData *a0,
    QObject *a1, int a2, void **a3)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#signalEmitted

    Parameters
    ----------

    a0 : Optional[QAbstractDeclarativeData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    index : int
      Passed on as it is.

    a : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QQmlData::signalEmitted(QAbstractDeclarativeData *a0, QObject
    #      *a1, int a2, void **a3)
    a = CuteMixin._memoryOf(a, ctypes.c_void_p, True)
    Rituals.callFrom(
        'QtQml',
        'ritual_ZN8QQmlData13signalEmittedEP24QAbstractDeclarativeDataP7QOb'
        'jectiPPv',
        CuteMixin._addressOf(a0), CuteMixin._addressOf(object, 'QObject'),
        index, a[0],
    )

  @staticmethod
  @overload(QAbstractDeclarativeData, QObject, int)
  @overload(QAbstractDeclarativeData, NoneType, int)
  @overload(NoneType, QObject, int)
  @overload(NoneType, NoneType, int)
  def receivers(
      d: Optional[QAbstractDeclarativeData],
      a1: Optional[QObject],
      index: int,
  ) -> int:
    """
    Calls Qt's 'int QQmlData::receivers(QAbstractDeclarativeData *a0, const
    QObject *a1, int a2)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#receivers

    Parameters
    ----------

    d : Optional[QAbstractDeclarativeData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    a1 : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    index : int
      Passed on as it is.
    """
    #  int QQmlData::receivers(QAbstractDeclarativeData *a0, const QObject
    #      *a1, int a2)
    return Rituals.callFrom(
        'QtQml',
        'ritual_ZN8QQmlData9receiversEP24QAbstractDeclarativeDataPK7QObject'
        'i',
        CuteMixin._addressOf(d), CuteMixin._addressOf(a1, 'QObject'), index,
    )

  @staticmethod
  @overload(QAbstractDeclarativeData, QObject, int)
  @overload(QAbstractDeclarativeData, NoneType, int)
  @overload(NoneType, QObject, int)
  @overload(NoneType, NoneType, int)
  def isSignalConnected(
      d: Optional[QAbstractDeclarativeData],
      a1: Optional[QObject],
      index: int,
  ) -> bool:
    """
    Calls Qt's 'bool QQmlData::isSignalConnected(QAbstractDeclarativeData
    *a0, const QObject *a1, int a2)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#isSignalConnected

    Parameters
    ----------

    d : Optional[QAbstractDeclarativeData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    a1 : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    index : int
      Passed on as it is.
    """
    #  bool QQmlData::isSignalConnected(QAbstractDeclarativeData *a0, const
    #      QObject *a1, int a2)
    return Rituals.callFrom(
        'QtQml',
        'ritual_ZN8QQmlData17isSignalConnectedEP24QAbstractDeclarativeDataP'
        'K7QObjecti',
        CuteMixin._addressOf(d), CuteMixin._addressOf(a1, 'QObject'), index,
    )

  @staticmethod
  @overload(QQmlNotifierEndpoint, QObject, int, QQmlEngine)
  @overload(QQmlNotifierEndpoint, QObject, int, NoneType)
  @overload(QQmlNotifierEndpoint, NoneType, int, QQmlEngine)
  @overload(QQmlNotifierEndpoint, NoneType, int, NoneType)
  @overload(NoneType, QObject, int, QQmlEngine)
  @overload(NoneType, QObject, int, NoneType)
  @overload(NoneType, NoneType, int, QQmlEngine)
  @overload(NoneType, NoneType, int, NoneType)
  @overload(QQmlNotifierEndpoint, QObject, int, QQmlEngine, bool)
  @overload(QQmlNotifierEndpoint, QObject, int, NoneType, bool)
  @overload(QQmlNotifierEndpoint, NoneType, int, QQmlEngine, bool)
  @overload(QQmlNotifierEndpoint, NoneType, int, NoneType, bool)
  @overload(NoneType, QObject, int, QQmlEngine, bool)
  @overload(NoneType, QObject, int, NoneType, bool)
  @overload(NoneType, NoneType, int, QQmlEngine, bool)
  @overload(NoneType, NoneType, int, NoneType, bool)
  def connectEndpoint(
      endPoint: Optional[QQmlNotifierEndpoint],
      source: Optional[QObject],
      sourceSignal: int,
      engine: Optional[QQmlEngine],
      doNotify: bool = True,
  ) -> None:
    """
    Calls Qt's 'void QQmlData::connectEndpoint(QQmlNotifierEndpoint
    *endPoint, QObject *source, int sourceSignal, QQmlEngine *engine, bool
    doNotify)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#connectEndpoint

    Parameters
    ----------

    endPoint : Optional[QQmlNotifierEndpoint]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    source : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    sourceSignal : int
      Passed on as it is.

    engine : Optional[QQmlEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    doNotify : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QQmlData::connectEndpoint(QQmlNotifierEndpoint *endPoint, QObject
    #      *source, int sourceSignal, QQmlEngine *engine, bool doNotify)
    Rituals.callFrom(
        'QtQml',
        'ritual_ZN8QQmlData15connectEndpointEP20QQmlNotifierEndpointP7QObje'
        'ctiP10QQmlEngineb',
        CuteMixin._addressOf(endPoint, 'QQmlNotifierEndpoint'),
        CuteMixin._addressOf(source, 'QObject'), sourceSignal,
        CuteMixin._addressOf(engine), doNotify,
    )

  @staticmethod
  @overload(QObjectPrivate, bool)
  @overload(NoneType, bool)
  def get(
      priv: Optional[QObjectPrivate],
      create: bool,
  ) -> Optional[QQmlData]:
    """
    Calls Qt's 'QQmlData *QQmlData::get(QObjectPrivate *priv, bool create)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#get

    Parameters
    ----------

    priv : Optional[QObjectPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    create : bool
      Passed on as it is.

    Returns
    -------

    Optional[QQmlData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlData *QQmlData::get(QObjectPrivate *priv, bool create)
    address = Rituals.callFrom(
        'QtQml', 'ritual_ZN8QQmlData3getEP14QObjectPrivateb',
        CuteMixin._addressOf(priv, 'QObjectPrivate'), create,
    )
    return QQmlData._cuteAt(address)

  @staticmethod
  @overload(QObjectPrivate)
  @overload(NoneType)
  def get(priv: Optional[QObjectPrivate]) -> Optional[QQmlData]:
    """
    Calls Qt's 'QQmlData *QQmlData::get(const QObjectPrivate *priv)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#get

    Parameters
    ----------

    priv : Optional[QObjectPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQmlData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlData *QQmlData::get(const QObjectPrivate *priv)
    address = Rituals.callFrom(
        'QtQml', 'ritual_ZN8QQmlData3getEPK14QObjectPrivate',
        CuteMixin._addressOf(priv, 'QObjectPrivate'),
    )
    return QQmlData._cuteAt(address)

  @staticmethod
  @overload(QObject, bool)
  def get(object: Optional[QObject], create: bool) -> Optional[QQmlData]:
    """
    Calls Qt's 'QQmlData *QQmlData::get(QObject *object, bool create)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#get

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    create : bool
      Passed on as it is.

    Returns
    -------

    Optional[QQmlData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlData *QQmlData::get(QObject *object, bool create)
    address = Rituals.callFrom(
        'QtQml', 'ritual_ZN8QQmlData3getEP7QObjectb',
        CuteMixin._addressOf(object, 'QObject'), create,
    )
    return QQmlData._cuteAt(address)

  @staticmethod
  @overload(QObject)
  def get(object: Optional[QObject]) -> Optional[QQmlData]:
    """
    Calls Qt's 'QQmlData *QQmlData::get(const QObject *object)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#get

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQmlData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlData *QQmlData::get(const QObject *object)
    address = Rituals.callFrom(
        'QtQml', 'ritual_ZN8QQmlData3getEPK7QObject',
        CuteMixin._addressOf(object, 'QObject'),
    )
    return QQmlData._cuteAt(address)

  @staticmethod
  @overload(QObject)
  @overload(NoneType)
  def keepAliveDuringGarbageCollection(object: Optional[QObject]) -> bool:
    """
    Calls Qt's 'bool QQmlData::keepAliveDuringGarbageCollection(const QObject
    *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldata.html#keepAliveDuringGarbageCollection

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlData::keepAliveDuringGarbageCollection(const QObject *object)
    return Rituals.callFrom(
        'QtQml',
        'ritual_ZN8QQmlData32keepAliveDuringGarbageCollectionEPK7QObject',
        CuteMixin._addressOf(object, 'QObject'),
    )

  @staticmethod
  @overload(QObject)
  @overload(NoneType)
  def wasDeleted(a0: Optional[QObject]) -> bool:
    """
    Calls Qt's 'bool QQmlData::wasDeleted(const QObject *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#wasDeleted

    Parameters
    ----------

    a0 : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlData::wasDeleted(const QObject *a0)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN8QQmlData10wasDeletedEPK7QObject',
        CuteMixin._addressOf(a0, 'QObject'),
    )

  @staticmethod
  @overload(QObjectPrivate)
  def wasDeleted(a0: Optional[QObjectPrivate]) -> bool:
    """
    Calls Qt's 'bool QQmlData::wasDeleted(const QObjectPrivate *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#wasDeleted

    Parameters
    ----------

    a0 : Optional[QObjectPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlData::wasDeleted(const QObjectPrivate *a0)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN8QQmlData10wasDeletedEPK14QObjectPrivate',
        CuteMixin._addressOf(a0, 'QObjectPrivate'),
    )

  @staticmethod
  @overload(QObject)
  @overload(NoneType)
  def markAsDeleted(o: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QQmlData::markAsDeleted(QObject *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#markAsDeleted

    Parameters
    ----------

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlData::markAsDeleted(QObject *a0)
    Rituals.callFrom(
        'QtQml', 'ritual_ZN8QQmlData13markAsDeletedEP7QObject',
        CuteMixin._addressOf(o, 'QObject'),
    )

  @staticmethod
  @overload(QObject)
  @overload(NoneType)
  def setQueuedForDeletion(object: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QQmlData::setQueuedForDeletion(QObject *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#setQueuedForDeletion

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlData::setQueuedForDeletion(QObject *a0)
    Rituals.callFrom(
        'QtQml', 'ritual_ZN8QQmlData20setQueuedForDeletionEP7QObject',
        CuteMixin._addressOf(object, 'QObject'),
    )

  @staticmethod
  @overload(QObject, int)
  @overload(NoneType, int)
  def flushPendingBinding(object: Optional[QObject], coreIndex: int) -> None:
    """
    Calls Qt's 'void QQmlData::flushPendingBinding(QObject *object, int
    coreIndex)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#flushPendingBinding

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    coreIndex : int
      Passed on as it is.
    """
    #  void QQmlData::flushPendingBinding(QObject *object, int coreIndex)
    Rituals.callFrom(
        'QtQml', 'ritual_ZN8QQmlData19flushPendingBindingEP7QObjecti',
        CuteMixin._addressOf(object, 'QObject'), coreIndex,
    )

  @overload(int)
  def flushPendingBinding(self, coreIndex: int) -> None:
    """
    Calls Qt's 'void QQmlData::flushPendingBinding(int coreIndex)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#flushPendingBinding

    Parameters
    ----------

    coreIndex : int
      Passed on as it is.
    """
    #  void QQmlData::flushPendingBinding(int coreIndex)
    self.uglySide.call(
        'ritual_ZN8QQmlData19flushPendingBindingEi', coreIndex,
    )

  @overload(QObject, int)
  @overload(NoneType, int)
  def flushPendingBinding(self, *args: object, **kwargs: object) -> None:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QQmlData.flushPendingBinding(...)',
    which calls Qt's 'static void QQmlData::flushPendingBinding(QObject
    *object, int coreIndex)'.
    """
    return QQmlData.flushPendingBinding(*args, **kwargs)

  @staticmethod
  @overload(QObject)
  @overload(NoneType)
  def ensurePropertyCache(
      object: Optional[QObject],
  ) -> QQmlPropertyCache.ConstPtr:
    """
    Calls Qt's 'QQmlPropertyCache::ConstPtr
    QQmlData::ensurePropertyCache(QObject *object)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#ensurePropertyCache

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QQmlPropertyCache.ConstPtr
      A new cute QQmlPropertyCache::ConstPtr around the copy Qt gave back.
      Python owns it.
    """
    #  QQmlPropertyCache::ConstPtr QQmlData::ensurePropertyCache(QObject
    #      *object)
    address = Rituals.callFrom(
        'QtQml', 'ritual_ZN8QQmlData19ensurePropertyCacheEP7QObject',
        CuteMixin._addressOf(object, 'QObject'),
    )
    return QQmlPropertyCache.ConstPtr._cuteOwning(address)

  @staticmethod
  @overload(int)
  def offsetForBit(bit: int) -> int:
    """
    Calls Qt's 'uint QQmlData::offsetForBit(int bit)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#offsetForBit

    Parameters
    ----------

    bit : int
      Passed on as it is.
    """
    #  uint QQmlData::offsetForBit(int bit)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN8QQmlData12offsetForBitEi', bit,
    )

  @staticmethod
  @overload(int)
  def bitFlagForBit(bit: int) -> int:
    """
    Calls Qt's 'BindingBitsType QQmlData::bitFlagForBit(int bit)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#bitFlagForBit

    Parameters
    ----------

    bit : int
      Passed on as it is.
    """
    #  BindingBitsType QQmlData::bitFlagForBit(int bit)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN8QQmlData13bitFlagForBitEi', bit,
    )

  @staticmethod
  @overload(QObjectPrivate)
  @overload(NoneType)
  def createQQmlData(priv: Optional[QObjectPrivate]) -> Optional[QQmlData]:
    """
    Calls Qt's 'QQmlData *QQmlData::createQQmlData(QObjectPrivate *priv)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#createQQmlData

    Parameters
    ----------

    priv : Optional[QObjectPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQmlData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlData *QQmlData::createQQmlData(QObjectPrivate *priv)
    address = Rituals.callFrom(
        'QtQml', 'ritual_ZN8QQmlData14createQQmlDataEP14QObjectPrivate',
        CuteMixin._addressOf(priv, 'QObjectPrivate'),
    )
    return QQmlData._cuteAt(address)

  @staticmethod
  @overload(QObject)
  @overload(NoneType)
  def createPropertyCache(
      object: Optional[QObject],
  ) -> QQmlPropertyCache.ConstPtr:
    """
    Calls Qt's 'QQmlPropertyCache::ConstPtr
    QQmlData::createPropertyCache(QObject *object)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#createPropertyCache

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QQmlPropertyCache.ConstPtr
      A new cute QQmlPropertyCache::ConstPtr around the copy Qt gave back.
      Python owns it.
    """
    #  QQmlPropertyCache::ConstPtr QQmlData::createPropertyCache(QObject
    #      *object)
    address = Rituals.callFrom(
        'QtQml', 'ritual_ZN8QQmlData19createPropertyCacheEP7QObject',
        CuteMixin._addressOf(object, 'QObject'),
    )
    return QQmlPropertyCache.ConstPtr._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlData'

  #  What C++ makes a QQmlData of, unasked, where a QQmlData is taken: the
  #  one argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a QQmlData is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QQmlData.Ownership',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlData, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  ownMemory = Field()
  indestructible = Field()
  explicitIndestructibleSet = Field()
  hasTaintedV4Object = Field()
  isQueuedForDeletion = Field()
  rootObjectInCreation = Field()
  hasInterceptorMetaObject = Field()
  hasVMEMetaObject = Field()
  hasConstWrapper = Field()
  dummy = Field()
  bindingBitsArraySize = Field()
  context = Field()
  outerContext = Field()
  bindings = Field()
  signalHandlers = Field()
  nextContextObject = Field()
  prevContextObject = Field()
  lineNumber = Field()
  columnNumber = Field()
  jsEngineId = Field()
  deferredData = Field()
  cuObjectIndex = Field()
  jsWrapper = Field()
  propertyCache = Field()
  guards = Field()
  extendedData = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ownMemory.GET
  def _getOwnMemory(self) -> int:
    """
    Reads Qt's data member 'quint32 QQmlData::ownMemory'.
    """
    #  reads the data member quint32 QQmlData::ownMemory
    return self.uglySide.call('ritual_get_8QQmlData9ownMemory')

  @indestructible.GET
  def _getIndestructible(self) -> int:
    """
    Reads Qt's data member 'quint32 QQmlData::indestructible'.
    """
    #  reads the data member quint32 QQmlData::indestructible
    return self.uglySide.call('ritual_get_8QQmlData14indestructible')

  @explicitIndestructibleSet.GET
  def _getExplicitIndestructibleSet(self) -> int:
    """
    Reads Qt's data member 'quint32 QQmlData::explicitIndestructibleSet'.
    """
    #  reads the data member quint32 QQmlData::explicitIndestructibleSet
    return self.uglySide.call(
        'ritual_get_8QQmlData25explicitIndestructibleSet',
    )

  @hasTaintedV4Object.GET
  def _getHasTaintedV4Object(self) -> int:
    """
    Reads Qt's data member 'quint32 QQmlData::hasTaintedV4Object'.
    """
    #  reads the data member quint32 QQmlData::hasTaintedV4Object
    return self.uglySide.call('ritual_get_8QQmlData18hasTaintedV4Object')

  @isQueuedForDeletion.GET
  def _getIsQueuedForDeletion(self) -> int:
    """
    Reads Qt's data member 'quint32 QQmlData::isQueuedForDeletion'.
    """
    #  reads the data member quint32 QQmlData::isQueuedForDeletion
    return self.uglySide.call('ritual_get_8QQmlData19isQueuedForDeletion')

  @rootObjectInCreation.GET
  def _getRootObjectInCreation(self) -> int:
    """
    Reads Qt's data member 'quint32 QQmlData::rootObjectInCreation'.
    """
    #  reads the data member quint32 QQmlData::rootObjectInCreation
    return self.uglySide.call('ritual_get_8QQmlData20rootObjectInCreation')

  @hasInterceptorMetaObject.GET
  def _getHasInterceptorMetaObject(self) -> int:
    """
    Reads Qt's data member 'quint32 QQmlData::hasInterceptorMetaObject'.
    """
    #  reads the data member quint32 QQmlData::hasInterceptorMetaObject
    return self.uglySide.call(
        'ritual_get_8QQmlData24hasInterceptorMetaObject',
    )

  @hasVMEMetaObject.GET
  def _getHasVMEMetaObject(self) -> int:
    """
    Reads Qt's data member 'quint32 QQmlData::hasVMEMetaObject'.
    """
    #  reads the data member quint32 QQmlData::hasVMEMetaObject
    return self.uglySide.call('ritual_get_8QQmlData16hasVMEMetaObject')

  @hasConstWrapper.GET
  def _getHasConstWrapper(self) -> int:
    """
    Reads Qt's data member 'quint32 QQmlData::hasConstWrapper'.
    """
    #  reads the data member quint32 QQmlData::hasConstWrapper
    return self.uglySide.call('ritual_get_8QQmlData15hasConstWrapper')

  @dummy.GET
  def _getDummy(self) -> int:
    """
    Reads Qt's data member 'quint32 QQmlData::dummy'.
    """
    #  reads the data member quint32 QQmlData::dummy
    return self.uglySide.call('ritual_get_8QQmlData5dummy')

  @bindingBitsArraySize.GET
  def _getBindingBitsArraySize(self) -> int:
    """
    Reads Qt's data member 'quint32 QQmlData::bindingBitsArraySize'.
    """
    #  reads the data member quint32 QQmlData::bindingBitsArraySize
    return self.uglySide.call('ritual_get_8QQmlData20bindingBitsArraySize')

  @context.GET
  def _getContext(self) -> Optional[QQmlContextData]:
    """
    Reads Qt's data member 'QQmlContextData * QQmlData::context'.
    """
    #  reads the data member QQmlContextData * QQmlData::context
    address = self.uglySide.call('ritual_get_8QQmlData7context')
    from . import QQmlContextData
    return QQmlContextData._cuteAt(address)

  @outerContext.GET
  def _getOuterContext(self) -> Optional[QQmlContextData]:
    """
    Reads Qt's data member 'QQmlContextData * QQmlData::outerContext'.
    """
    #  reads the data member QQmlContextData * QQmlData::outerContext
    address = self.uglySide.call('ritual_get_8QQmlData12outerContext')
    from . import QQmlContextData
    return QQmlContextData._cuteAt(address)

  @bindings.GET
  def _getBindings(self) -> Optional[QQmlAbstractBinding]:
    """
    Reads Qt's data member 'QQmlAbstractBinding * QQmlData::bindings'.
    """
    #  reads the data member QQmlAbstractBinding * QQmlData::bindings
    address = self.uglySide.call('ritual_get_8QQmlData8bindings')
    from . import QQmlAbstractBinding
    return QQmlAbstractBinding._cuteAt(address)

  @signalHandlers.GET
  def _getSignalHandlers(self) -> Optional[QQmlBoundSignal]:
    """
    Reads Qt's data member 'QQmlBoundSignal * QQmlData::signalHandlers'.
    """
    #  reads the data member QQmlBoundSignal * QQmlData::signalHandlers
    address = self.uglySide.call('ritual_get_8QQmlData14signalHandlers')
    from . import QQmlBoundSignal
    return QQmlBoundSignal._cuteAt(address)

  @nextContextObject.GET
  def _getNextContextObject(self) -> Optional[QQmlData]:
    """
    Reads Qt's data member 'QQmlData * QQmlData::nextContextObject'.
    """
    #  reads the data member QQmlData * QQmlData::nextContextObject
    address = self.uglySide.call('ritual_get_8QQmlData17nextContextObject')
    return QQmlData._cuteAt(address)

  @prevContextObject.GET
  def _getPrevContextObject(self) -> Optional[int]:
    """
    Reads Qt's data member 'QQmlData ** QQmlData::prevContextObject'.
    """
    #  reads the data member QQmlData ** QQmlData::prevContextObject
    return self.uglySide.call('ritual_get_8QQmlData17prevContextObject')

  @lineNumber.GET
  def _getLineNumber(self) -> int:
    """
    Reads Qt's data member 'quint16 QQmlData::lineNumber'.
    """
    #  reads the data member quint16 QQmlData::lineNumber
    return self.uglySide.call('ritual_get_8QQmlData10lineNumber')

  @columnNumber.GET
  def _getColumnNumber(self) -> int:
    """
    Reads Qt's data member 'quint16 QQmlData::columnNumber'.
    """
    #  reads the data member quint16 QQmlData::columnNumber
    return self.uglySide.call('ritual_get_8QQmlData12columnNumber')

  @jsEngineId.GET
  def _getJsEngineId(self) -> int:
    """
    Reads Qt's data member 'quint32 QQmlData::jsEngineId'.
    """
    #  reads the data member quint32 QQmlData::jsEngineId
    return self.uglySide.call('ritual_get_8QQmlData10jsEngineId')

  @deferredData.GET
  def _getDeferredData(self) -> QList[DeferredData]:
    """
    Reads Qt's data member 'QList<QQmlData::DeferredData *>
    QQmlData::deferredData' in place: what it gives stands for the member
    itself, and a change made through it changes this QQmlData. It keeps this
    object alive while it is held.
    """
    #  reads the data member QList<DeferredData *> QQmlData::deferredData
    address = self.uglySide.call('ritual_get_8QQmlData12deferredData')
    return QList[QQmlData.DeferredData]._cuteInside(address, self)

  @cuObjectIndex.GET
  def _getCuObjectIndex(self) -> int:
    """
    Reads Qt's data member 'int QQmlData::cuObjectIndex'.
    """
    #  reads the data member int QQmlData::cuObjectIndex
    return self.uglySide.call('ritual_get_8QQmlData13cuObjectIndex')

  @jsWrapper.GET
  def _getJsWrapper(self) -> QV4.WeakValue:
    """
    Reads Qt's data member 'QV4::WeakValue QQmlData::jsWrapper' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQmlData. It keeps this object alive while it is held.
    """
    #  reads the data member QV4::WeakValue QQmlData::jsWrapper
    address = self.uglySide.call('ritual_get_8QQmlData9jsWrapper')
    return QV4.WeakValue._cuteInside(address, self)

  @propertyCache.GET
  def _getPropertyCache(self) -> QQmlPropertyCache.ConstPtr:
    """
    Reads Qt's data member 'QQmlPropertyCache::ConstPtr
    QQmlData::propertyCache' in place: what it gives stands for the member
    itself, and a change made through it changes this QQmlData. It keeps this
    object alive while it is held.
    """
    #  reads the data member QQmlPropertyCache::ConstPtr
    #      QQmlData::propertyCache
    address = self.uglySide.call('ritual_get_8QQmlData13propertyCache')
    return QQmlPropertyCache.ConstPtr._cuteInside(address, self)

  @guards.GET
  def _getGuards(self) -> Optional[QQmlGuardImpl]:
    """
    Reads Qt's data member 'QQmlGuardImpl * QQmlData::guards'.
    """
    #  reads the data member QQmlGuardImpl * QQmlData::guards
    address = self.uglySide.call('ritual_get_8QQmlData6guards')
    from . import QQmlGuardImpl
    return QQmlGuardImpl._cuteAt(address)

  @extendedData.GET
  def _getExtendedData(self) -> Optional[int]:
    """
    Reads Qt's data member 'QQmlDataExtended * QQmlData::extendedData'.
    """
    #  reads the data member QQmlDataExtended * QQmlData::extendedData
    return self.uglySide.call('ritual_get_8QQmlData12extendedData')

  @overload(int)
  def notify(self, index: int) -> Optional[QQmlNotifierEndpoint]:
    """
    Calls Qt's 'QQmlNotifierEndpoint *QQmlData::notify(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#notify

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QQmlNotifierEndpoint]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlNotifierEndpoint *QQmlData::notify(int index) const
    address = self.uglySide.call('ritual_ZNK8QQmlData6notifyEi', index)
    from . import QQmlNotifierEndpoint
    return QQmlNotifierEndpoint._cuteAt(address)

  @overload(int)
  def signalHasEndpoint(self, index: int) -> bool:
    """
    Calls Qt's 'bool QQmlData::signalHasEndpoint(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#signalHasEndpoint

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  bool QQmlData::signalHasEndpoint(int index) const
    return self.uglySide.call(
        'ritual_ZNK8QQmlData17signalHasEndpointEi', index,
    )

  @overload(int)
  def hasBindingBit(self, a0: int) -> bool:
    """
    Calls Qt's 'bool QQmlData::hasBindingBit(int a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#hasBindingBit

    Parameters
    ----------

    a0 : int
      Passed on as it is.
    """
    #  bool QQmlData::hasBindingBit(int a0) const
    return self.uglySide.call('ritual_ZNK8QQmlData13hasBindingBitEi', a0)

  @overload(int)
  def hasPendingBindingBit(self, index: int) -> bool:
    """
    Calls Qt's 'bool QQmlData::hasPendingBindingBit(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#hasPendingBindingBit

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  bool QQmlData::hasPendingBindingBit(int index) const
    return self.uglySide.call(
        'ritual_ZNK8QQmlData20hasPendingBindingBitEi', index,
    )

  def hasExtendedData(self) -> bool:
    """
    Calls Qt's 'bool QQmlData::hasExtendedData() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#hasExtendedData
    """
    #  bool QQmlData::hasExtendedData() const
    return self.uglySide.call('ritual_ZNK8QQmlData15hasExtendedDataEv')

  def attachedProperties(self) -> Optional[int]:
    """
    Calls Qt's 'QHash<QQmlAttachedPropertiesFunc, QObject *>
    *QQmlData::attachedProperties() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#attachedProperties

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QHash<QQmlAttachedPropertiesFunc, QObject
      *> *', as a number; None when Qt gave back no address.
    """
    #  QHash<QQmlAttachedPropertiesFunc, QObject *>
    #      *QQmlData::attachedProperties() const
    return self.uglySide.call('ritual_ZNK8QQmlData18attachedPropertiesEv')

  @overload(int)
  def hasBitSet(self, bit: int) -> bool:
    """
    Calls Qt's 'bool QQmlData::hasBitSet(int bit) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#hasBitSet

    Parameters
    ----------

    bit : int
      Passed on as it is.
    """
    #  bool QQmlData::hasBitSet(int bit) const
    return self.uglySide.call('ritual_ZNK8QQmlData9hasBitSetEi', bit)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ownMemory.SET
  def _setOwnMemory(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQmlData::ownMemory'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('ownMemory', value, int)
    #  writes the data member quint32 QQmlData::ownMemory
    self.uglySide.call('ritual_set_8QQmlData9ownMemory', value)

  @indestructible.SET
  def _setIndestructible(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQmlData::indestructible'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('indestructible', value, int)
    #  writes the data member quint32 QQmlData::indestructible
    self.uglySide.call('ritual_set_8QQmlData14indestructible', value)

  @explicitIndestructibleSet.SET
  def _setExplicitIndestructibleSet(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQmlData::explicitIndestructibleSet'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('explicitIndestructibleSet', value, int)
    #  writes the data member quint32 QQmlData::explicitIndestructibleSet
    self.uglySide.call(
        'ritual_set_8QQmlData25explicitIndestructibleSet', value,
    )

  @hasTaintedV4Object.SET
  def _setHasTaintedV4Object(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQmlData::hasTaintedV4Object'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hasTaintedV4Object', value, int)
    #  writes the data member quint32 QQmlData::hasTaintedV4Object
    self.uglySide.call('ritual_set_8QQmlData18hasTaintedV4Object', value)

  @isQueuedForDeletion.SET
  def _setIsQueuedForDeletion(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQmlData::isQueuedForDeletion'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isQueuedForDeletion', value, int)
    #  writes the data member quint32 QQmlData::isQueuedForDeletion
    self.uglySide.call('ritual_set_8QQmlData19isQueuedForDeletion', value)

  @rootObjectInCreation.SET
  def _setRootObjectInCreation(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQmlData::rootObjectInCreation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('rootObjectInCreation', value, int)
    #  writes the data member quint32 QQmlData::rootObjectInCreation
    self.uglySide.call('ritual_set_8QQmlData20rootObjectInCreation', value)

  @hasInterceptorMetaObject.SET
  def _setHasInterceptorMetaObject(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQmlData::hasInterceptorMetaObject'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hasInterceptorMetaObject', value, int)
    #  writes the data member quint32 QQmlData::hasInterceptorMetaObject
    self.uglySide.call(
        'ritual_set_8QQmlData24hasInterceptorMetaObject', value,
    )

  @hasVMEMetaObject.SET
  def _setHasVMEMetaObject(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQmlData::hasVMEMetaObject'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hasVMEMetaObject', value, int)
    #  writes the data member quint32 QQmlData::hasVMEMetaObject
    self.uglySide.call('ritual_set_8QQmlData16hasVMEMetaObject', value)

  @hasConstWrapper.SET
  def _setHasConstWrapper(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQmlData::hasConstWrapper'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hasConstWrapper', value, int)
    #  writes the data member quint32 QQmlData::hasConstWrapper
    self.uglySide.call('ritual_set_8QQmlData15hasConstWrapper', value)

  @dummy.SET
  def _setDummy(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQmlData::dummy'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('dummy', value, int)
    #  writes the data member quint32 QQmlData::dummy
    self.uglySide.call('ritual_set_8QQmlData5dummy', value)

  @bindingBitsArraySize.SET
  def _setBindingBitsArraySize(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQmlData::bindingBitsArraySize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bindingBitsArraySize', value, int)
    #  writes the data member quint32 QQmlData::bindingBitsArraySize
    self.uglySide.call('ritual_set_8QQmlData20bindingBitsArraySize', value)

  @context.SET
  def _setContext(self, value: QQmlContextData) -> None:
    """
    Writes Qt's data member 'QQmlContextData * QQmlData::context'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QQmlContextData
    if not isinstance(value, (QQmlContextData, NoneType)):
      raise TypeException('context', value, QQmlContextData, NoneType)
    #  writes the data member QQmlContextData * QQmlData::context
    self.uglySide.call(
        'ritual_set_8QQmlData7context', self._addressOf(value),
    )

  @outerContext.SET
  def _setOuterContext(self, value: QQmlContextData) -> None:
    """
    Writes Qt's data member 'QQmlContextData * QQmlData::outerContext'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQmlContextData
    if not isinstance(value, (QQmlContextData, NoneType)):
      raise TypeException('outerContext', value, QQmlContextData, NoneType)
    #  writes the data member QQmlContextData * QQmlData::outerContext
    self.uglySide.call(
        'ritual_set_8QQmlData12outerContext', self._addressOf(value),
    )

  @bindings.SET
  def _setBindings(self, value: QQmlAbstractBinding) -> None:
    """
    Writes Qt's data member 'QQmlAbstractBinding * QQmlData::bindings'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQmlAbstractBinding
    if not isinstance(value, (QQmlAbstractBinding, NoneType)):
      raise TypeException('bindings', value, QQmlAbstractBinding, NoneType)
    #  writes the data member QQmlAbstractBinding * QQmlData::bindings
    self.uglySide.call(
        'ritual_set_8QQmlData8bindings',
        self._addressOf(value, 'QQmlAbstractBinding'),
    )

  @signalHandlers.SET
  def _setSignalHandlers(self, value: QQmlBoundSignal) -> None:
    """
    Writes Qt's data member 'QQmlBoundSignal * QQmlData::signalHandlers'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQmlBoundSignal
    if not isinstance(value, (QQmlBoundSignal, NoneType)):
      raise TypeException('signalHandlers', value, QQmlBoundSignal, NoneType)
    #  writes the data member QQmlBoundSignal * QQmlData::signalHandlers
    self.uglySide.call(
        'ritual_set_8QQmlData14signalHandlers', self._addressOf(value),
    )

  @nextContextObject.SET
  def _setNextContextObject(self, value: QQmlData) -> None:
    """
    Writes Qt's data member 'QQmlData * QQmlData::nextContextObject'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlData, NoneType)):
      raise TypeException('nextContextObject', value, QQmlData, NoneType)
    #  writes the data member QQmlData * QQmlData::nextContextObject
    self.uglySide.call(
        'ritual_set_8QQmlData17nextContextObject', self._addressOf(value),
    )

  @lineNumber.SET
  def _setLineNumber(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QQmlData::lineNumber'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lineNumber', value, int)
    #  writes the data member quint16 QQmlData::lineNumber
    self.uglySide.call('ritual_set_8QQmlData10lineNumber', value)

  @columnNumber.SET
  def _setColumnNumber(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QQmlData::columnNumber'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('columnNumber', value, int)
    #  writes the data member quint16 QQmlData::columnNumber
    self.uglySide.call('ritual_set_8QQmlData12columnNumber', value)

  @jsEngineId.SET
  def _setJsEngineId(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQmlData::jsEngineId'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('jsEngineId', value, int)
    #  writes the data member quint32 QQmlData::jsEngineId
    self.uglySide.call('ritual_set_8QQmlData10jsEngineId', value)

  @deferredData.SET
  def _setDeferredData(self, value: QList[DeferredData]) -> None:
    """
    Writes Qt's data member 'QList<QQmlData::DeferredData *>
    QQmlData::deferredData'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQmlData.DeferredData](value)
    if not isinstance(value, QList[QQmlData.DeferredData]):
      raise TypeException(
          'deferredData', value, QList[QQmlData.DeferredData])
    #  writes the data member QList<DeferredData *> QQmlData::deferredData
    self.uglySide.call(
        'ritual_set_8QQmlData12deferredData', self._valueOf(value),
    )

  @cuObjectIndex.SET
  def _setCuObjectIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlData::cuObjectIndex'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('cuObjectIndex', value, int)
    #  writes the data member int QQmlData::cuObjectIndex
    self.uglySide.call('ritual_set_8QQmlData13cuObjectIndex', value)

  @jsWrapper.SET
  def _setJsWrapper(self, value: QV4.WeakValue) -> None:
    """
    Writes Qt's data member 'QV4::WeakValue QQmlData::jsWrapper'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.WeakValue):
      raise TypeException('jsWrapper', value, QV4.WeakValue)
    #  writes the data member QV4::WeakValue QQmlData::jsWrapper
    self.uglySide.call(
        'ritual_set_8QQmlData9jsWrapper', self._valueOf(value),
    )

  @propertyCache.SET
  def _setPropertyCache(self, value: QQmlPropertyCache.ConstPtr) -> None:
    """
    Writes Qt's data member 'QQmlPropertyCache::ConstPtr
    QQmlData::propertyCache'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QQmlPropertyCache.ConstPtr):
      raise TypeException('propertyCache', value, QQmlPropertyCache.ConstPtr)
    #  writes the data member QQmlPropertyCache::ConstPtr
    #      QQmlData::propertyCache
    self.uglySide.call(
        'ritual_set_8QQmlData13propertyCache', self._valueOf(value),
    )

  @guards.SET
  def _setGuards(self, value: QQmlGuardImpl) -> None:
    """
    Writes Qt's data member 'QQmlGuardImpl * QQmlData::guards'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QQmlGuardImpl
    if not isinstance(value, (QQmlGuardImpl, NoneType)):
      raise TypeException('guards', value, QQmlGuardImpl, NoneType)
    #  writes the data member QQmlGuardImpl * QQmlData::guards
    self.uglySide.call('ritual_set_8QQmlData6guards', self._addressOf(value))

  def setImplicitDestructible(self) -> None:
    """
    Calls Qt's 'void QQmlData::setImplicitDestructible()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldata.html#setImplicitDestructible
    """
    #  void QQmlData::setImplicitDestructible()
    self.uglySide.call('ritual_ZN8QQmlData23setImplicitDestructibleEv')

  @overload(QObject, int)
  @overload(NoneType, int)
  def setBindingBit(self, obj: Optional[QObject], a1: int) -> None:
    """
    Calls Qt's 'void QQmlData::setBindingBit(QObject *obj, int a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#setBindingBit

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    a1 : int
      Passed on as it is.
    """
    #  void QQmlData::setBindingBit(QObject *obj, int a1)
    self.uglySide.call(
        'ritual_ZN8QQmlData13setBindingBitEP7QObjecti',
        self._addressOf(obj, 'QObject'), a1,
    )

  @overload(QObject, int)
  @overload(NoneType, int)
  def setPendingBindingBit(self, obj: Optional[QObject], a1: int) -> None:
    """
    Calls Qt's 'void QQmlData::setPendingBindingBit(QObject *obj, int a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#setPendingBindingBit

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    a1 : int
      Passed on as it is.
    """
    #  void QQmlData::setPendingBindingBit(QObject *obj, int a1)
    self.uglySide.call(
        'ritual_ZN8QQmlData20setPendingBindingBitEP7QObjecti',
        self._addressOf(obj, 'QObject'), a1,
    )

  @overload(QObject, int)
  @overload(NoneType, int)
  def setBit(self, obj: Optional[QObject], bit: int) -> None:
    """
    Calls Qt's 'void QQmlData::setBit(QObject *obj, int bit)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#setBit

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    bit : int
      Passed on as it is.
    """
    #  void QQmlData::setBit(QObject *obj, int bit)
    self.uglySide.call(
        'ritual_ZN8QQmlData6setBitEP7QObjecti',
        self._addressOf(obj, 'QObject'), bit,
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

  @overload(Ownership)
  def __init__(self, ownership: Ownership) -> None:
    """
    Notes what was given, for Qt's 'QQmlData::QQmlData(Ownership ownership)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#QQmlData

    Parameters
    ----------

    ownership : Ownership
      Passed on as its number.
    """
    #  QQmlData::QQmlData(Ownership ownership)
    self._noteCreation(QQmlData, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN8QQmlDataC1ENS_9OwnershipE', ownership.value,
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

  @overload(int, QQmlNotifierEndpoint)
  @overload(int, NoneType)
  def addNotify(
      self,
      index: int,
      endpoint: Optional[QQmlNotifierEndpoint],
  ) -> None:
    """
    Calls Qt's 'void QQmlData::addNotify(int index, QQmlNotifierEndpoint
    *a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#addNotify

    Parameters
    ----------

    index : int
      Passed on as it is.

    endpoint : Optional[QQmlNotifierEndpoint]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlData::addNotify(int index, QQmlNotifierEndpoint *a1)
    self.uglySide.call(
        'ritual_ZN8QQmlData9addNotifyEiP20QQmlNotifierEndpoint',
        index, self._addressOf(endpoint, 'QQmlNotifierEndpoint'),
    )

  @overload(int)
  def endpointCount(self, index: int) -> int:
    """
    Calls Qt's 'int QQmlData::endpointCount(int index)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#endpointCount

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  int QQmlData::endpointCount(int index)
    return self.uglySide.call('ritual_ZN8QQmlData13endpointCountEi', index)

  @overload(DeleteNotifyList)
  def disconnectNotifiers(self, doDelete: DeleteNotifyList) -> None:
    """
    Calls Qt's 'void QQmlData::disconnectNotifiers(DeleteNotifyList
    doDelete)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#disconnectNotifiers

    Parameters
    ----------

    doDelete : DeleteNotifyList
      Passed on as its number.
    """
    #  void QQmlData::disconnectNotifiers(DeleteNotifyList doDelete)
    self.uglySide.call(
        'ritual_ZN8QQmlData19disconnectNotifiersENS_16DeleteNotifyListE',
        doDelete.value,
    )

  @overload(int)
  def clearBindingBit(self, a0: int) -> None:
    """
    Calls Qt's 'void QQmlData::clearBindingBit(int a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#clearBindingBit

    Parameters
    ----------

    a0 : int
      Passed on as it is.
    """
    #  void QQmlData::clearBindingBit(int a0)
    self.uglySide.call('ritual_ZN8QQmlData15clearBindingBitEi', a0)

  @overload(int)
  def clearPendingBindingBit(self, a0: int) -> None:
    """
    Calls Qt's 'void QQmlData::clearPendingBindingBit(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldata.html#clearPendingBindingBit

    Parameters
    ----------

    a0 : int
      Passed on as it is.
    """
    #  void QQmlData::clearPendingBindingBit(int a0)
    self.uglySide.call('ritual_ZN8QQmlData22clearPendingBindingBitEi', a0)

  def releaseDeferredData(self) -> None:
    """
    Calls Qt's 'void QQmlData::releaseDeferredData()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#releaseDeferredData
    """
    #  void QQmlData::releaseDeferredData()
    self.uglySide.call('ritual_ZN8QQmlData19releaseDeferredDataEv')

  def clear(self) -> None:
    """
    Calls Qt's 'void QQmlData::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#clear
    """
    #  void QQmlData::clear()
    self.uglySide.call('ritual_ZN8QQmlData5clearEv')

  def removeFromContext(self) -> None:
    """
    Calls Qt's 'void QQmlData::removeFromContext()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#removeFromContext
    """
    #  void QQmlData::removeFromContext()
    self.uglySide.call('ritual_ZN8QQmlData17removeFromContextEv')

  def clearBindings(self) -> None:
    """
    Calls Qt's 'void QQmlData::clearBindings()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#clearBindings
    """
    #  void QQmlData::clearBindings()
    self.uglySide.call('ritual_ZN8QQmlData13clearBindingsEv')

  def clearSignalHandlers(self) -> bool:
    """
    Calls Qt's 'bool QQmlData::clearSignalHandlers()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#clearSignalHandlers
    """
    #  bool QQmlData::clearSignalHandlers()
    return self.uglySide.call('ritual_ZN8QQmlData19clearSignalHandlersEv')

  @overload(int)
  def clearBit(self, bit: int) -> None:
    """
    Calls Qt's 'void QQmlData::clearBit(int bit)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmldata.html#clearBit

    Parameters
    ----------

    bit : int
      Passed on as it is.
    """
    #  void QQmlData::clearBit(int bit)
    self.uglySide.call('ritual_ZN8QQmlData8clearBitEi', bit)

  @staticmethod
  def deferData(*__, **_) -> Never:
    """
    Qt's 'void QQmlData::deferData(int objectIndex, const
    QQmlRefPointer<QV4::ExecutableCompilationUnit> &a1, const
    QQmlRefPointer<QQmlContextData> &a2, const QString
    &inlineComponentName)': names
    'QQmlRefPointer<QV4::ExecutableCompilationUnit>', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QQmlData.deferData' has no cute function yet. Qt's 'void "
        "QQmlData::deferData(int objectIndex, const "
        "QQmlRefPointer<QV4::ExecutableCompilationUnit> &a1, const "
        "QQmlRefPointer<QQmlContextData> &a2, const QString "
        "&inlineComponentName)': names "
        "'QQmlRefPointer<QV4::ExecutableCompilationUnit>', which has no "
        "cute class yet.")

  @staticmethod
  def growBits(*__, **_) -> Never:
    """
    Qt's 'BindingBitsType *QQmlData::growBits(QObject *obj, int bit)': takes
    or gives a type that cannot be passed yet: QQmlData::BindingBitsType *.
    """
    raise NotImplementedError(
        "'QQmlData.growBits' has no cute function yet. Qt's "
        "'BindingBitsType *QQmlData::growBits(QObject *obj, int bit)': "
        "takes or gives a type that cannot be passed yet: "
        "QQmlData::BindingBitsType *.")
