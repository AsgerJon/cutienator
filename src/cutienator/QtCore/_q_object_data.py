"""
QObjectData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qobject.h, Qt 6.12.0. Changes made here are lost, save '__init__'
#  and the refusal in 'dynamicMetaObject', written by hand on 2026-12-12, and
#  'Limit', written by hand on 2026-12-13, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException
from worktoy.keenum import Kee
from ..occult import Rituals

from ..cute import CuteMixin, CuteNum, MetaCute
from . import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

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
  call so far, 1 name in all: 'dynamicMetaObject'. It can be made from
  Python, in 1 way, written by hand; see '__init__'.
  The data members of Qt's QObjectData that Python can read are attributes,
  18 in all: 'q_ptr', 'parent', 'children', 'isWidget', 'blockSig',
  'wasDeleted', 'isDeletingChildren', 'sendChildEvents',
  'receiveChildEvents', 'isWindow', 'deleteLaterCalled', 'isQuickItem',
  'willBeWidget', 'wasWidget', 'receiveParentEvents', 'unused',
  'postedEvents', 'bindingStorage'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QObjectData::~QObjectData()': the destructor: Python removes a C++
    QObjectData it made by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 5 functions Qt declares: 2 forbidden. Qt's 'QObjectData()' of an
  abstract class has a ritual written by hand, on a Cute++ class.

  What to expect
  --------------

  - The C++ QObjectData 'QObjectData()' makes is made at once, of the Cute++
    class CuteQObjectData, which fills in the one function Qt leaves open,
    its destructor. Every pointer and bit of it starts as 0.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python removes a C++ QObjectData it made when the cute object goes, and
    never one another class gave, as the one of a QObject.
  """

  #  The enum Qt writes inside QObjectData without a name of its own, with
  #  'CheckForParentChildLoopsWarnDepth = 4096'. The name 'Limit' is
  #  cutienator's, not Qt's. C++ has no name for this enum: its name is a
  #  name of QObjectData alone,
  #  'QObjectData::CheckForParentChildLoopsWarnDepth'. PySide6 has no class
  #  for it either: where it has such a name at all, as
  #  'QGraphicsItem.UserType', it is a plain number. Here a name of an enum
  #  is never a plain number, so the enum has a class as every other, and a
  #  class needs a name (decided 2026-12-13). 'Limit' says what the number
  #  is: how deep Qt follows the parents of an object before it warns of a
  #  loop. As for every enum, 'QObjectData.CheckForParentChildLoopsWarnDepth'
  #  is 'QObjectData.Limit.CheckForParentChildLoopsWarnDepth', the very same
  #  member; Qt's documentation and C++ write only the first. The class
  #  statement says 'invented=True', and 'QObjectData.Limit.isInvented()'
  #  gives True; see ShortNameMeta. Written by hand on 2026-12-13; see
  #  bin/dev_tooling/by_hand.txt.
  class Limit(CuteNum, invented=True):
    """
    The enum Qt writes in QObjectData without a name, with the one name Qt
    gives in it. The name 'Limit' is cutienator's own, not Qt's, and no
    documentation of Qt has it; the comment over this class says why. As for
    every enum, 'QObjectData.CheckForParentChildLoopsWarnDepth' is
    'QObjectData.Limit.CheckForParentChildLoopsWarnDepth', the very same
    member.
    """

    CheckForParentChildLoopsWarnDepth = Kee[int](4096)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QObjectData'

  #  Whether Python made the C++ QObjectData, by 'QObjectData()', which
  #  has no QDynamicMetaObjectData, so that 'dynamicMetaObject' refuses
  #  where Qt would read through nullptr (by hand, 2026-12-12).
  __made_by_python__ = False

  #  Qt's '~QObjectData()'. C++ cannot copy the class, and nothing of Qt
  #  takes one over, so Python owns the C++ QObjectData behind a cute one a
  #  program made, and removes it by this ritual when the cute object goes.
  __delete_ritual__ = 'ritual_ZN11QObjectDataD1Ev'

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
    address = self.uglySide.call('ritual_get_11QObjectData5q_ptr')
    from . import QObject
    return QObject._cuteAt(address)

  @parent.GET
  def _getParent(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject * QObjectData::parent'.
    """
    #  reads the data member QObject * QObjectData::parent
    address = self.uglySide.call('ritual_get_11QObjectData6parent')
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
    address = self.uglySide.call('ritual_get_11QObjectData8children')
    from . import QObject
    return QList[QObject]._cuteInside(address, self)

  @isWidget.GET
  def _getIsWidget(self) -> int:
    """
    Reads Qt's data member 'uint QObjectData::isWidget'.
    """
    #  reads the data member uint QObjectData::isWidget
    return self.uglySide.call('ritual_get_11QObjectData8isWidget')

  @blockSig.GET
  def _getBlockSig(self) -> int:
    """
    Reads Qt's data member 'uint QObjectData::blockSig'.
    """
    #  reads the data member uint QObjectData::blockSig
    return self.uglySide.call('ritual_get_11QObjectData8blockSig')

  @wasDeleted.GET
  def _getWasDeleted(self) -> int:
    """
    Reads Qt's data member 'uint QObjectData::wasDeleted'.
    """
    #  reads the data member uint QObjectData::wasDeleted
    return self.uglySide.call('ritual_get_11QObjectData10wasDeleted')

  @isDeletingChildren.GET
  def _getIsDeletingChildren(self) -> int:
    """
    Reads Qt's data member 'uint QObjectData::isDeletingChildren'.
    """
    #  reads the data member uint QObjectData::isDeletingChildren
    return self.uglySide.call('ritual_get_11QObjectData18isDeletingChildren')

  @sendChildEvents.GET
  def _getSendChildEvents(self) -> int:
    """
    Reads Qt's data member 'uint QObjectData::sendChildEvents'.
    """
    #  reads the data member uint QObjectData::sendChildEvents
    return self.uglySide.call('ritual_get_11QObjectData15sendChildEvents')

  @receiveChildEvents.GET
  def _getReceiveChildEvents(self) -> int:
    """
    Reads Qt's data member 'uint QObjectData::receiveChildEvents'.
    """
    #  reads the data member uint QObjectData::receiveChildEvents
    return self.uglySide.call('ritual_get_11QObjectData18receiveChildEvents')

  @isWindow.GET
  def _getIsWindow(self) -> int:
    """
    Reads Qt's data member 'uint QObjectData::isWindow'.
    """
    #  reads the data member uint QObjectData::isWindow
    return self.uglySide.call('ritual_get_11QObjectData8isWindow')

  @deleteLaterCalled.GET
  def _getDeleteLaterCalled(self) -> int:
    """
    Reads Qt's data member 'uint QObjectData::deleteLaterCalled'.
    """
    #  reads the data member uint QObjectData::deleteLaterCalled
    return self.uglySide.call('ritual_get_11QObjectData17deleteLaterCalled')

  @isQuickItem.GET
  def _getIsQuickItem(self) -> int:
    """
    Reads Qt's data member 'uint QObjectData::isQuickItem'.
    """
    #  reads the data member uint QObjectData::isQuickItem
    return self.uglySide.call('ritual_get_11QObjectData11isQuickItem')

  @willBeWidget.GET
  def _getWillBeWidget(self) -> int:
    """
    Reads Qt's data member 'uint QObjectData::willBeWidget'.
    """
    #  reads the data member uint QObjectData::willBeWidget
    return self.uglySide.call('ritual_get_11QObjectData12willBeWidget')

  @wasWidget.GET
  def _getWasWidget(self) -> int:
    """
    Reads Qt's data member 'uint QObjectData::wasWidget'.
    """
    #  reads the data member uint QObjectData::wasWidget
    return self.uglySide.call('ritual_get_11QObjectData9wasWidget')

  @receiveParentEvents.GET
  def _getReceiveParentEvents(self) -> int:
    """
    Reads Qt's data member 'uint QObjectData::receiveParentEvents'.
    """
    #  reads the data member uint QObjectData::receiveParentEvents
    return self.uglySide.call(
        'ritual_get_11QObjectData19receiveParentEvents',
    )

  @unused.GET
  def _getUnused(self) -> int:
    """
    Reads Qt's data member 'uint QObjectData::unused'.
    """
    #  reads the data member uint QObjectData::unused
    return self.uglySide.call('ritual_get_11QObjectData6unused')

  @postedEvents.GET
  def _getPostedEvents(self) -> QAtomicInt:
    """
    Reads Qt's data member 'QAtomicInt QObjectData::postedEvents' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QObjectData. It keeps this object alive while it is held.
    """
    #  reads the data member QAtomicInt QObjectData::postedEvents
    address = self.uglySide.call('ritual_get_11QObjectData12postedEvents')
    from . import QAtomicInt
    return QAtomicInt._cuteInside(address, self)

  @bindingStorage.GET
  def _getBindingStorage(self) -> QBindingStorage:
    """
    Reads Qt's data member 'QBindingStorage QObjectData::bindingStorage' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QObjectData. It keeps this object alive while it
    is held.
    """
    #  reads the data member QBindingStorage QObjectData::bindingStorage
    address = self.uglySide.call('ritual_get_11QObjectData14bindingStorage')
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

    Raises
    ------

    RuntimeError
      Python made this QObjectData, by 'QObjectData()': its 'metaObject',
      a QDynamicMetaObjectData, is nullptr, and Qt reads through it.
      Written by hand on 2026-12-12.
    """
    if self.__made_by_python__:
      infoSpec = """Qt's 'QObjectData::dynamicMetaObject' reads the
      QDynamicMetaObjectData of the object, and a QObjectData Python made
      has none: Qt would read through nullptr."""
      raise RuntimeError(' '.join(infoSpec.split()))
    #  const QMetaObject *QObjectData::dynamicMetaObject() const
    address = self.uglySide.call(
        'ritual_ZNK11QObjectData17dynamicMetaObjectEv',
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
    self.uglySide.call(
        'ritual_set_11QObjectData5q_ptr', self._addressOf(value),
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
    self.uglySide.call(
        'ritual_set_11QObjectData6parent', self._addressOf(value),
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
    self.uglySide.call(
        'ritual_set_11QObjectData8children', self._valueOf(value),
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
    self.uglySide.call('ritual_set_11QObjectData8isWidget', value)

  @blockSig.SET
  def _setBlockSig(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QObjectData::blockSig'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('blockSig', value, int)
    #  writes the data member uint QObjectData::blockSig
    self.uglySide.call('ritual_set_11QObjectData8blockSig', value)

  @wasDeleted.SET
  def _setWasDeleted(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QObjectData::wasDeleted'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('wasDeleted', value, int)
    #  writes the data member uint QObjectData::wasDeleted
    self.uglySide.call('ritual_set_11QObjectData10wasDeleted', value)

  @isDeletingChildren.SET
  def _setIsDeletingChildren(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QObjectData::isDeletingChildren'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isDeletingChildren', value, int)
    #  writes the data member uint QObjectData::isDeletingChildren
    self.uglySide.call('ritual_set_11QObjectData18isDeletingChildren', value)

  @sendChildEvents.SET
  def _setSendChildEvents(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QObjectData::sendChildEvents'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sendChildEvents', value, int)
    #  writes the data member uint QObjectData::sendChildEvents
    self.uglySide.call('ritual_set_11QObjectData15sendChildEvents', value)

  @receiveChildEvents.SET
  def _setReceiveChildEvents(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QObjectData::receiveChildEvents'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('receiveChildEvents', value, int)
    #  writes the data member uint QObjectData::receiveChildEvents
    self.uglySide.call('ritual_set_11QObjectData18receiveChildEvents', value)

  @isWindow.SET
  def _setIsWindow(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QObjectData::isWindow'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isWindow', value, int)
    #  writes the data member uint QObjectData::isWindow
    self.uglySide.call('ritual_set_11QObjectData8isWindow', value)

  @deleteLaterCalled.SET
  def _setDeleteLaterCalled(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QObjectData::deleteLaterCalled'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('deleteLaterCalled', value, int)
    #  writes the data member uint QObjectData::deleteLaterCalled
    self.uglySide.call('ritual_set_11QObjectData17deleteLaterCalled', value)

  @isQuickItem.SET
  def _setIsQuickItem(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QObjectData::isQuickItem'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isQuickItem', value, int)
    #  writes the data member uint QObjectData::isQuickItem
    self.uglySide.call('ritual_set_11QObjectData11isQuickItem', value)

  @willBeWidget.SET
  def _setWillBeWidget(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QObjectData::willBeWidget'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('willBeWidget', value, int)
    #  writes the data member uint QObjectData::willBeWidget
    self.uglySide.call('ritual_set_11QObjectData12willBeWidget', value)

  @wasWidget.SET
  def _setWasWidget(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QObjectData::wasWidget'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('wasWidget', value, int)
    #  writes the data member uint QObjectData::wasWidget
    self.uglySide.call('ritual_set_11QObjectData9wasWidget', value)

  @receiveParentEvents.SET
  def _setReceiveParentEvents(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QObjectData::receiveParentEvents'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('receiveParentEvents', value, int)
    #  writes the data member uint QObjectData::receiveParentEvents
    self.uglySide.call(
        'ritual_set_11QObjectData19receiveParentEvents', value,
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
    self.uglySide.call('ritual_set_11QObjectData6unused', value)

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
    self.uglySide.call(
        'ritual_set_11QObjectData12postedEvents', self._valueOf(value),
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
    self.uglySide.call(
        'ritual_set_11QObjectData14bindingStorage', self._valueOf(value),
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
  def __init__(self) -> None:
    """
    Makes a QObjectData, by Qt's 'QObjectData::QObjectData()'. Written by
    hand on 2026-12-12, on the ritual written by hand
    'ritual_ZN11QObjectDataC1Ev'.

    Qt's QObjectData is abstract by its destructor alone, which it
    declares '= 0' and defines all the same; so C++ makes one of a class
    built on it that declares a destructor of its own, and so does the
    ritual: the Cute++ class CuteQObjectData, which has nothing else. The
    C++ object is made at once. Qt's constructor gives the pointers and
    the bits no value; here every one of them starts as 0: 'q_ptr' and
    'parent' are None, 'isWidget' and the other bits 0.

    It is Python's own, removed by Qt's destructor when the cute object
    goes. Qt makes the QObjectData of a QObject itself, of a class of its
    own inner workings, and never takes one made so.

    Qt's own words: https://doc.qt.io/qt-6/qobjectdata.html
    """
    #  QObjectData::QObjectData() = default, of the Cute++ class
    self._noteCreation(QObjectData, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN11QObjectDataC1Ev',
    ))
    #  Made at once. It is Python's own by the '__delete_ritual__' the
    #  class names (since 2026-12-13, the ledger's P65); a C++ QObjectData
    #  another class hands out by its address is not Python's to remove,
    #  and is not removed. QObjectData::~QObjectData(), virtual: it runs
    #  that of the Cute++ class, then Qt's.
    self._getUglySide()
    self.__made_by_python__ = True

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
