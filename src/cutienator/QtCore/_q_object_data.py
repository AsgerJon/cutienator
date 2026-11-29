"""
QObjectData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qobject.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from . import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QObjectData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QObjectData: a plain Python object standing in front
  of one C++ QObjectData.

  What exists
  -----------

  Every function of Qt's QObjectData that has a ritual and that Python can
  call so far, 1 name in all: 'dynamicMetaObject'. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's QObjectData that Python can read are attributes,
  19 in all: 'q_ptr', 'parent', 'children', 'isWidget', 'blockSig',
  'wasDeleted', 'isDeletingChildren', 'sendChildEvents',
  'receiveChildEvents', 'isWindow', 'deleteLaterCalled', 'isQuickItem',
  'willBeWidget', 'wasWidget', 'receiveParentEvents', 'unused',
  'postedEvents', 'metaObject', 'bindingStorage'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QObjectData::~QObjectData()': the destructor: Python never removes
    a C++ QObjectData.

  What has no ritual
  ------------------

  3 of the 5 functions Qt declares: 2 forbidden; 1 the class is abstract, so
  C++ cannot make one, and the C++ class of ours does not fill in every
  function it leaves open.

  What to expect
  --------------

  - The C++ QObjectData is created at the first use, not by
    'QObjectData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QObjectData.
  - Each name of Qt's QObjectData that has no cute function yet, '__init__',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QObjectData'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QObjectData, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  q_ptr = Field()
  parent = Field()
  children = Field()
  isWidget = Field()
  blockSig = Field()
  wasDeleted = Field()
  isDeletingChildren = Field()
  sendChildEvents = Field()
  receiveChildEvents = Field()
  isWindow = Field()
  deleteLaterCalled = Field()
  isQuickItem = Field()
  willBeWidget = Field()
  wasWidget = Field()
  receiveParentEvents = Field()
  unused = Field()
  postedEvents = Field()
  metaObject = Field()
  bindingStorage = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject * QObjectData::q_ptr'.
    """
    #  reads the data member QObject * QObjectData::q_ptr
    address = self._callAs('QObjectData', 'ritual_get_11QObjectData5q_ptr')
    from . import QObject
    return QObject._cuteAt(address)

  @parent.GET
  def _getParent(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject * QObjectData::parent'.
    """
    #  reads the data member QObject * QObjectData::parent
    address = self._callAs('QObjectData', 'ritual_get_11QObjectData6parent')
    from . import QObject
    return QObject._cuteAt(address)

  @children.GET
  def _getChildren(self) -> QList[QObject]:
    """
    Reads Qt's data member 'QObjectList QObjectData::children' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QObjectData. It keeps this object alive while it is held.
    """
    #  reads the data member QObjectList QObjectData::children
    address = self._callAs(
        'QObjectData', 'ritual_get_11QObjectData8children',
    )
    from . import QObject
    return QList[QObject]._cuteInside(address, self)

  @isWidget.GET
  def _getIsWidget(self) -> int:
    """
    Reads Qt's data member 'uint QObjectData::isWidget'.
    """
    #  reads the data member uint QObjectData::isWidget
    return self._callAs('QObjectData', 'ritual_get_11QObjectData8isWidget')

  @blockSig.GET
  def _getBlockSig(self) -> int:
    """
    Reads Qt's data member 'uint QObjectData::blockSig'.
    """
    #  reads the data member uint QObjectData::blockSig
    return self._callAs('QObjectData', 'ritual_get_11QObjectData8blockSig')

  @wasDeleted.GET
  def _getWasDeleted(self) -> int:
    """
    Reads Qt's data member 'uint QObjectData::wasDeleted'.
    """
    #  reads the data member uint QObjectData::wasDeleted
    return self._callAs(
        'QObjectData', 'ritual_get_11QObjectData10wasDeleted',
    )

  @isDeletingChildren.GET
  def _getIsDeletingChildren(self) -> int:
    """
    Reads Qt's data member 'uint QObjectData::isDeletingChildren'.
    """
    #  reads the data member uint QObjectData::isDeletingChildren
    return self._callAs(
        'QObjectData', 'ritual_get_11QObjectData18isDeletingChildren',
    )

  @sendChildEvents.GET
  def _getSendChildEvents(self) -> int:
    """
    Reads Qt's data member 'uint QObjectData::sendChildEvents'.
    """
    #  reads the data member uint QObjectData::sendChildEvents
    return self._callAs(
        'QObjectData', 'ritual_get_11QObjectData15sendChildEvents',
    )

  @receiveChildEvents.GET
  def _getReceiveChildEvents(self) -> int:
    """
    Reads Qt's data member 'uint QObjectData::receiveChildEvents'.
    """
    #  reads the data member uint QObjectData::receiveChildEvents
    return self._callAs(
        'QObjectData', 'ritual_get_11QObjectData18receiveChildEvents',
    )

  @isWindow.GET
  def _getIsWindow(self) -> int:
    """
    Reads Qt's data member 'uint QObjectData::isWindow'.
    """
    #  reads the data member uint QObjectData::isWindow
    return self._callAs('QObjectData', 'ritual_get_11QObjectData8isWindow')

  @deleteLaterCalled.GET
  def _getDeleteLaterCalled(self) -> int:
    """
    Reads Qt's data member 'uint QObjectData::deleteLaterCalled'.
    """
    #  reads the data member uint QObjectData::deleteLaterCalled
    return self._callAs(
        'QObjectData', 'ritual_get_11QObjectData17deleteLaterCalled',
    )

  @isQuickItem.GET
  def _getIsQuickItem(self) -> int:
    """
    Reads Qt's data member 'uint QObjectData::isQuickItem'.
    """
    #  reads the data member uint QObjectData::isQuickItem
    return self._callAs(
        'QObjectData', 'ritual_get_11QObjectData11isQuickItem',
    )

  @willBeWidget.GET
  def _getWillBeWidget(self) -> int:
    """
    Reads Qt's data member 'uint QObjectData::willBeWidget'.
    """
    #  reads the data member uint QObjectData::willBeWidget
    return self._callAs(
        'QObjectData', 'ritual_get_11QObjectData12willBeWidget',
    )

  @wasWidget.GET
  def _getWasWidget(self) -> int:
    """
    Reads Qt's data member 'uint QObjectData::wasWidget'.
    """
    #  reads the data member uint QObjectData::wasWidget
    return self._callAs('QObjectData', 'ritual_get_11QObjectData9wasWidget')

  @receiveParentEvents.GET
  def _getReceiveParentEvents(self) -> int:
    """
    Reads Qt's data member 'uint QObjectData::receiveParentEvents'.
    """
    #  reads the data member uint QObjectData::receiveParentEvents
    return self._callAs(
        'QObjectData', 'ritual_get_11QObjectData19receiveParentEvents',
    )

  @unused.GET
  def _getUnused(self) -> int:
    """
    Reads Qt's data member 'uint QObjectData::unused'.
    """
    #  reads the data member uint QObjectData::unused
    return self._callAs('QObjectData', 'ritual_get_11QObjectData6unused')

  @postedEvents.GET
  def _getPostedEvents(self) -> QAtomicInt:
    """
    Reads Qt's data member 'QAtomicInt QObjectData::postedEvents' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QObjectData. It keeps this object alive while it is held.
    """
    #  reads the data member QAtomicInt QObjectData::postedEvents
    address = self._callAs(
        'QObjectData', 'ritual_get_11QObjectData12postedEvents',
    )
    from . import QAtomicInt
    return QAtomicInt._cuteInside(address, self)

  @metaObject.GET
  def _getMetaObject(self) -> Optional[QDynamicMetaObjectData]:
    """
    Reads Qt's data member 'QDynamicMetaObjectData *
    QObjectData::metaObject'.
    """
    #  reads the data member QDynamicMetaObjectData * QObjectData::metaObject
    address = self._callAs(
        'QObjectData', 'ritual_get_11QObjectData10metaObject',
    )
    from . import QDynamicMetaObjectData
    return QDynamicMetaObjectData._cuteAt(address)

  @bindingStorage.GET
  def _getBindingStorage(self) -> QBindingStorage:
    """
    Reads Qt's data member 'QBindingStorage QObjectData::bindingStorage' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QObjectData. It keeps this object alive while it
    is held.
    """
    #  reads the data member QBindingStorage QObjectData::bindingStorage
    address = self._callAs(
        'QObjectData', 'ritual_get_11QObjectData14bindingStorage',
    )
    from . import QBindingStorage
    return QBindingStorage._cuteInside(address, self)

  def dynamicMetaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QObjectData::dynamicMetaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qobjectdata.html#dynamicMetaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QObjectData::dynamicMetaObject() const
    address = self._callAs(
        'QObjectData', 'ritual_ZNK11QObjectData17dynamicMetaObjectEv',
    )
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.SET
  def _setQ_ptr(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject * QObjectData::q_ptr'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('q_ptr', value, QObject, NoneType)
    #  writes the data member QObject * QObjectData::q_ptr
    self._callAs(
        'QObjectData', 'ritual_set_11QObjectData5q_ptr',
        self._addressOf(value, 'QObject'),
    )

  @parent.SET
  def _setParent(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject * QObjectData::parent'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('parent', value, QObject, NoneType)
    #  writes the data member QObject * QObjectData::parent
    self._callAs(
        'QObjectData', 'ritual_set_11QObjectData6parent',
        self._addressOf(value, 'QObject'),
    )

  @children.SET
  def _setChildren(self, value: QList[QObject]) -> None:
    """
    Writes Qt's data member 'QObjectList QObjectData::children'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QObject
    if isinstance(value, (list, tuple)):
      value = QList[QObject](value)
    if not isinstance(value, QList[QObject]):
      raise TypeException('children', value, QList[QObject])
    #  writes the data member QObjectList QObjectData::children
    self._callAs(
        'QObjectData', 'ritual_set_11QObjectData8children',
        self._valueOf(value),
    )

  @isWidget.SET
  def _setIsWidget(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QObjectData::isWidget'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isWidget', value, int)
    #  writes the data member uint QObjectData::isWidget
    self._callAs('QObjectData', 'ritual_set_11QObjectData8isWidget', value)

  @blockSig.SET
  def _setBlockSig(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QObjectData::blockSig'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('blockSig', value, int)
    #  writes the data member uint QObjectData::blockSig
    self._callAs('QObjectData', 'ritual_set_11QObjectData8blockSig', value)

  @wasDeleted.SET
  def _setWasDeleted(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QObjectData::wasDeleted'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('wasDeleted', value, int)
    #  writes the data member uint QObjectData::wasDeleted
    self._callAs(
        'QObjectData', 'ritual_set_11QObjectData10wasDeleted', value,
    )

  @isDeletingChildren.SET
  def _setIsDeletingChildren(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QObjectData::isDeletingChildren'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isDeletingChildren', value, int)
    #  writes the data member uint QObjectData::isDeletingChildren
    self._callAs(
        'QObjectData', 'ritual_set_11QObjectData18isDeletingChildren', value,
    )

  @sendChildEvents.SET
  def _setSendChildEvents(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QObjectData::sendChildEvents'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sendChildEvents', value, int)
    #  writes the data member uint QObjectData::sendChildEvents
    self._callAs(
        'QObjectData', 'ritual_set_11QObjectData15sendChildEvents', value,
    )

  @receiveChildEvents.SET
  def _setReceiveChildEvents(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QObjectData::receiveChildEvents'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('receiveChildEvents', value, int)
    #  writes the data member uint QObjectData::receiveChildEvents
    self._callAs(
        'QObjectData', 'ritual_set_11QObjectData18receiveChildEvents', value,
    )

  @isWindow.SET
  def _setIsWindow(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QObjectData::isWindow'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isWindow', value, int)
    #  writes the data member uint QObjectData::isWindow
    self._callAs('QObjectData', 'ritual_set_11QObjectData8isWindow', value)

  @deleteLaterCalled.SET
  def _setDeleteLaterCalled(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QObjectData::deleteLaterCalled'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('deleteLaterCalled', value, int)
    #  writes the data member uint QObjectData::deleteLaterCalled
    self._callAs(
        'QObjectData', 'ritual_set_11QObjectData17deleteLaterCalled', value,
    )

  @isQuickItem.SET
  def _setIsQuickItem(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QObjectData::isQuickItem'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isQuickItem', value, int)
    #  writes the data member uint QObjectData::isQuickItem
    self._callAs(
        'QObjectData', 'ritual_set_11QObjectData11isQuickItem', value,
    )

  @willBeWidget.SET
  def _setWillBeWidget(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QObjectData::willBeWidget'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('willBeWidget', value, int)
    #  writes the data member uint QObjectData::willBeWidget
    self._callAs(
        'QObjectData', 'ritual_set_11QObjectData12willBeWidget', value,
    )

  @wasWidget.SET
  def _setWasWidget(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QObjectData::wasWidget'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('wasWidget', value, int)
    #  writes the data member uint QObjectData::wasWidget
    self._callAs('QObjectData', 'ritual_set_11QObjectData9wasWidget', value)

  @receiveParentEvents.SET
  def _setReceiveParentEvents(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QObjectData::receiveParentEvents'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('receiveParentEvents', value, int)
    #  writes the data member uint QObjectData::receiveParentEvents
    self._callAs(
        'QObjectData', 'ritual_set_11QObjectData19receiveParentEvents',
        value,
    )

  @unused.SET
  def _setUnused(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QObjectData::unused'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('unused', value, int)
    #  writes the data member uint QObjectData::unused
    self._callAs('QObjectData', 'ritual_set_11QObjectData6unused', value)

  @postedEvents.SET
  def _setPostedEvents(self, value: QAtomicInt) -> None:
    """
    Writes Qt's data member 'QAtomicInt QObjectData::postedEvents'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QAtomicInt
    if not isinstance(value, QAtomicInt):
      raise TypeException('postedEvents', value, QAtomicInt)
    #  writes the data member QAtomicInt QObjectData::postedEvents
    self._callAs(
        'QObjectData', 'ritual_set_11QObjectData12postedEvents',
        self._valueOf(value),
    )

  @metaObject.SET
  def _setMetaObject(self, value: QDynamicMetaObjectData) -> None:
    """
    Writes Qt's data member 'QDynamicMetaObjectData *
    QObjectData::metaObject'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QDynamicMetaObjectData
    if not isinstance(value, (QDynamicMetaObjectData, NoneType)):
      raise TypeException(
          'metaObject', value, QDynamicMetaObjectData, NoneType)
    #  writes the data member QDynamicMetaObjectData *
    #      QObjectData::metaObject
    self._callAs(
        'QObjectData', 'ritual_set_11QObjectData10metaObject',
        self._addressOf(value, 'QDynamicMetaObjectData'),
    )

  @bindingStorage.SET
  def _setBindingStorage(self, value: QBindingStorage) -> None:
    """
    Writes Qt's data member 'QBindingStorage QObjectData::bindingStorage'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QBindingStorage
    if not isinstance(value, QBindingStorage):
      raise TypeException('bindingStorage', value, QBindingStorage)
    #  writes the data member QBindingStorage QObjectData::bindingStorage
    self._callAs(
        'QObjectData', 'ritual_set_11QObjectData14bindingStorage',
        self._valueOf(value),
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QObjectData::QObjectData()': the class is abstract, so C++ cannot
    make one, and the C++ class of ours does not fill in every function it
    leaves open.
    """
    raise NotImplementedError(
        "'QObjectData.__init__' has no cute function yet. Qt's "
        "'QObjectData::QObjectData()': the class is abstract, so C++ cannot "
        "make one, and the C++ class of ours does not fill in every "
        "function it leaves open.")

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
