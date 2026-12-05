"""
QQuickItemViewTransitionableItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickitemviewtransition_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuickItemViewTransitionableItem to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QQuickItemViewTransitioner

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPointF, QRectF
  from . import QQuickItem, QQuickTransition
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPointF = WAIT['QPointF']
  QQuickItem = WAIT['QQuickItem']
  QQuickTransition = WAIT['QQuickTransition']
  QRectF = WAIT['QRectF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickItemViewTransitionableItem(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickItemViewTransitionableItem: a plain Python
  object standing in front of one C++ QQuickItemViewTransitionableItem.

  C++ hands a QQuickItemViewTransitionableItem around as a copy, so every C++
  QQuickItemViewTransitionableItem behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QQuickItemViewTransitionableItem that has a ritual
  and that Python can call so far, 15 names in all: 'itemX', 'itemY',
  'moveTo', 'transitionScheduledOrRunning', 'transitionRunning',
  'isPendingRemoval', 'prepareTransition', 'startTransition',
  'completeTransition', 'setNextTransition', 'transitionWillChangePosition',
  'finishedTransition', 'resetNextTransitionPos',
  'clearCurrentScheduledTransition', 'stopTransition'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QQuickItemViewTransitionableItem that Python can read are attributes, 12 in
  all: 'm_selfDeletable', 'nextTransitionTo', 'lastMovedTo',
  'nextTransitionFrom', 'item', 'transition', 'nextTransitionType',
  'isTransitionTarget', 'nextTransitionToSet', 'nextTransitionFromSet',
  'lastMovedToSet', 'prepared'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QQuickItemViewTransitionableItem::~QQuickItemViewTransitionableItem()':
    the destructor: Python removes its C++ QQuickItemViewTransitionableItem
    by it, and has no other use for it.
  - Qt's 'writes the data member QQuickItemViewTransitionJob *
    QQuickItemViewTransitionableItem::transition': a data member of a type
    Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QQuickItemViewTransitionableItem is created at the first use, not
    by 'QQuickItemViewTransitionableItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickItemViewTransitionableItem back gives a copy
    the ritual made for Python, in a new cute
    QQuickItemViewTransitionableItem.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickItemViewTransitionableItem'

  #  What C++ makes a QQuickItemViewTransitionableItem of, unasked, where a
  #  QQuickItemViewTransitionableItem is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QQuickItemViewTransitionableItem is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QQuickItem',)

  #  Qt's '~QQuickItemViewTransitionableItem()'. Naming it makes this a value
  #  class: Python owns every C++ QQuickItemViewTransitionableItem behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN32QQuickItemViewTransitionableItemD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickItemViewTransitionableItem, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_selfDeletable = Field()
  nextTransitionTo = Field()
  lastMovedTo = Field()
  nextTransitionFrom = Field()
  item = Field()
  transition = Field()
  nextTransitionType = Field()
  isTransitionTarget = Field()
  nextTransitionToSet = Field()
  nextTransitionFromSet = Field()
  lastMovedToSet = Field()
  prepared = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_selfDeletable.GET
  def _getM_selfDeletable(self) -> SelfDeletable:
    """
    Reads Qt's data member 'SelfDeletable
    QQuickItemViewTransitionableItem::m_selfDeletable' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQuickItemViewTransitionableItem. It keeps this object alive while
    it is held.
    """
    #  reads the data member SelfDeletable
    #      QQuickItemViewTransitionableItem::m_selfDeletable
    address = self.uglySide.call(
        'ritual_get_32QQuickItemViewTransitionableItem15m_selfDeletable',
    )
    from ..QtQml import SelfDeletable
    return SelfDeletable._cuteInside(address, self)

  @nextTransitionTo.GET
  def _getNextTransitionTo(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF
    QQuickItemViewTransitionableItem::nextTransitionTo' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQuickItemViewTransitionableItem. It keeps this object alive while
    it is held.
    """
    #  reads the data member QPointF
    #      QQuickItemViewTransitionableItem::nextTransitionTo
    address = self.uglySide.call(
        'ritual_get_32QQuickItemViewTransitionableItem16nextTransitionTo',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @lastMovedTo.GET
  def _getLastMovedTo(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF
    QQuickItemViewTransitionableItem::lastMovedTo' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickItemViewTransitionableItem. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPointF
    #      QQuickItemViewTransitionableItem::lastMovedTo
    address = self.uglySide.call(
        'ritual_get_32QQuickItemViewTransitionableItem11lastMovedTo',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @nextTransitionFrom.GET
  def _getNextTransitionFrom(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF
    QQuickItemViewTransitionableItem::nextTransitionFrom' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQuickItemViewTransitionableItem. It keeps this object alive while
    it is held.
    """
    #  reads the data member QPointF
    #      QQuickItemViewTransitionableItem::nextTransitionFrom
    address = self.uglySide.call(
        'ritual_get_32QQuickItemViewTransitionableItem18nextTransitionFrom',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @item.GET
  def _getItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem *
    QQuickItemViewTransitionableItem::item'.
    """
    #  reads the data member QQuickItem *
    #      QQuickItemViewTransitionableItem::item
    address = self.uglySide.call(
        'ritual_get_32QQuickItemViewTransitionableItem4item',
    )
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  @transition.GET
  def _getTransition(self) -> Optional[int]:
    """
    Reads Qt's data member 'QQuickItemViewTransitionJob *
    QQuickItemViewTransitionableItem::transition'.
    """
    #  reads the data member QQuickItemViewTransitionJob *
    #      QQuickItemViewTransitionableItem::transition
    return self.uglySide.call(
        'ritual_get_32QQuickItemViewTransitionableItem10transition',
    )

  @nextTransitionType.GET
  def _getNextTransitionType(
      self,
  ) -> QQuickItemViewTransitioner.TransitionType:
    """
    Reads Qt's data member 'QQuickItemViewTransitioner::TransitionType
    QQuickItemViewTransitionableItem::nextTransitionType'.
    """
    #  reads the data member QQuickItemViewTransitioner::TransitionType
    #      QQuickItemViewTransitionableItem::nextTransitionType
    return QQuickItemViewTransitioner.TransitionType(self.uglySide.call(
        'ritual_get_32QQuickItemViewTransitionableItem18nextTransitionType',
    ))

  @isTransitionTarget.GET
  def _getIsTransitionTarget(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickItemViewTransitionableItem::isTransitionTarget'.
    """
    #  reads the data member bool
    #      QQuickItemViewTransitionableItem::isTransitionTarget
    return self.uglySide.call(
        'ritual_get_32QQuickItemViewTransitionableItem18isTransitionTarget',
    )

  @nextTransitionToSet.GET
  def _getNextTransitionToSet(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickItemViewTransitionableItem::nextTransitionToSet'.
    """
    #  reads the data member bool
    #      QQuickItemViewTransitionableItem::nextTransitionToSet
    return self.uglySide.call(
        'ritual_get_32QQuickItemViewTransitionableItem19nextTransitionToSet',
    )

  @nextTransitionFromSet.GET
  def _getNextTransitionFromSet(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickItemViewTransitionableItem::nextTransitionFromSet'.
    """
    #  reads the data member bool
    #      QQuickItemViewTransitionableItem::nextTransitionFromSet
    return self.uglySide.call(
        'ritual_get_32QQuickItemViewTransitionableItem21nextTransitionFromS'
        'et',
    )

  @lastMovedToSet.GET
  def _getLastMovedToSet(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickItemViewTransitionableItem::lastMovedToSet'.
    """
    #  reads the data member bool
    #      QQuickItemViewTransitionableItem::lastMovedToSet
    return self.uglySide.call(
        'ritual_get_32QQuickItemViewTransitionableItem14lastMovedToSet',
    )

  @prepared.GET
  def _getPrepared(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickItemViewTransitionableItem::prepared'.
    """
    #  reads the data member bool QQuickItemViewTransitionableItem::prepared
    return self.uglySide.call(
        'ritual_get_32QQuickItemViewTransitionableItem8prepared',
    )

  def itemX(self) -> float:
    """
    Calls Qt's 'qreal QQuickItemViewTransitionableItem::itemX() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewtransitionableitem.html#itemX
    """
    #  qreal QQuickItemViewTransitionableItem::itemX() const
    return self.uglySide.call(
        'ritual_ZNK32QQuickItemViewTransitionableItem5itemXEv',
    )

  def itemY(self) -> float:
    """
    Calls Qt's 'qreal QQuickItemViewTransitionableItem::itemY() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewtransitionableitem.html#itemY
    """
    #  qreal QQuickItemViewTransitionableItem::itemY() const
    return self.uglySide.call(
        'ritual_ZNK32QQuickItemViewTransitionableItem5itemYEv',
    )

  def transitionScheduledOrRunning(self) -> bool:
    """
    Calls Qt's 'bool
    QQuickItemViewTransitionableItem::transitionScheduledOrRunning() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewtransitionableitem.html
    """
    #  bool QQuickItemViewTransitionableItem::transitionScheduledOrRunning()
    #      const
    return self.uglySide.call(
        'ritual_ZNK32QQuickItemViewTransitionableItem28transitionScheduledO'
        'rRunningEv',
    )

  def transitionRunning(self) -> bool:
    """
    Calls Qt's 'bool QQuickItemViewTransitionableItem::transitionRunning()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewtransitionableitem.html
    """
    #  bool QQuickItemViewTransitionableItem::transitionRunning() const
    return self.uglySide.call(
        'ritual_ZNK32QQuickItemViewTransitionableItem17transitionRunningEv',
    )

  def isPendingRemoval(self) -> bool:
    """
    Calls Qt's 'bool QQuickItemViewTransitionableItem::isPendingRemoval()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewtransitionableitem.html
    """
    #  bool QQuickItemViewTransitionableItem::isPendingRemoval() const
    return self.uglySide.call(
        'ritual_ZNK32QQuickItemViewTransitionableItem16isPendingRemovalEv',
    )

  def transitionWillChangePosition(self) -> bool:
    """
    Calls Qt's 'bool
    QQuickItemViewTransitionableItem::transitionWillChangePosition() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewtransitionableitem.html
    """
    #  bool QQuickItemViewTransitionableItem::transitionWillChangePosition()
    #      const
    return self.uglySide.call(
        'ritual_ZNK32QQuickItemViewTransitionableItem28transitionWillChange'
        'PositionEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_selfDeletable.SET
  def _setM_selfDeletable(self, value: SelfDeletable) -> None:
    """
    Writes Qt's data member 'SelfDeletable
    QQuickItemViewTransitionableItem::m_selfDeletable'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtQml import SelfDeletable
    if not isinstance(value, SelfDeletable):
      raise TypeException('m_selfDeletable', value, SelfDeletable)
    #  writes the data member SelfDeletable
    #      QQuickItemViewTransitionableItem::m_selfDeletable
    self.uglySide.call(
        'ritual_set_32QQuickItemViewTransitionableItem15m_selfDeletable',
        self._valueOf(value),
    )

  @nextTransitionTo.SET
  def _setNextTransitionTo(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF
    QQuickItemViewTransitionableItem::nextTransitionTo'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('nextTransitionTo', value, QPointF)
    #  writes the data member QPointF
    #      QQuickItemViewTransitionableItem::nextTransitionTo
    self.uglySide.call(
        'ritual_set_32QQuickItemViewTransitionableItem16nextTransitionTo',
        self._valueOf(value, 'QPointF'),
    )

  @lastMovedTo.SET
  def _setLastMovedTo(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF
    QQuickItemViewTransitionableItem::lastMovedTo'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('lastMovedTo', value, QPointF)
    #  writes the data member QPointF
    #      QQuickItemViewTransitionableItem::lastMovedTo
    self.uglySide.call(
        'ritual_set_32QQuickItemViewTransitionableItem11lastMovedTo',
        self._valueOf(value, 'QPointF'),
    )

  @nextTransitionFrom.SET
  def _setNextTransitionFrom(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF
    QQuickItemViewTransitionableItem::nextTransitionFrom'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('nextTransitionFrom', value, QPointF)
    #  writes the data member QPointF
    #      QQuickItemViewTransitionableItem::nextTransitionFrom
    self.uglySide.call(
        'ritual_set_32QQuickItemViewTransitionableItem18nextTransitionFrom',
        self._valueOf(value, 'QPointF'),
    )

  @item.SET
  def _setItem(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem *
    QQuickItemViewTransitionableItem::item'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('item', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem *
    #      QQuickItemViewTransitionableItem::item
    self.uglySide.call(
        'ritual_set_32QQuickItemViewTransitionableItem4item',
        self._addressOf(value),
    )

  @nextTransitionType.SET
  def _setNextTransitionType(
      self,
      value: QQuickItemViewTransitioner.TransitionType,
  ) -> None:
    """
    Writes Qt's data member 'QQuickItemViewTransitioner::TransitionType
    QQuickItemViewTransitionableItem::nextTransitionType'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickItemViewTransitioner.TransitionType):
      raise TypeException(
          'nextTransitionType', value, QQuickItemViewTransitioner.TransitionType)
    #  writes the data member QQuickItemViewTransitioner::TransitionType
    #      QQuickItemViewTransitionableItem::nextTransitionType
    self.uglySide.call(
        'ritual_set_32QQuickItemViewTransitionableItem18nextTransitionType',
        value.value,
    )

  @isTransitionTarget.SET
  def _setIsTransitionTarget(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickItemViewTransitionableItem::isTransitionTarget'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isTransitionTarget', value, bool)
    #  writes the data member bool
    #      QQuickItemViewTransitionableItem::isTransitionTarget
    self.uglySide.call(
        'ritual_set_32QQuickItemViewTransitionableItem18isTransitionTarget',
        value,
    )

  @nextTransitionToSet.SET
  def _setNextTransitionToSet(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickItemViewTransitionableItem::nextTransitionToSet'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('nextTransitionToSet', value, bool)
    #  writes the data member bool
    #      QQuickItemViewTransitionableItem::nextTransitionToSet
    self.uglySide.call(
        'ritual_set_32QQuickItemViewTransitionableItem19nextTransitionToSet',
        value,
    )

  @nextTransitionFromSet.SET
  def _setNextTransitionFromSet(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickItemViewTransitionableItem::nextTransitionFromSet'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('nextTransitionFromSet', value, bool)
    #  writes the data member bool
    #      QQuickItemViewTransitionableItem::nextTransitionFromSet
    self.uglySide.call(
        'ritual_set_32QQuickItemViewTransitionableItem21nextTransitionFromS'
        'et',
        value,
    )

  @lastMovedToSet.SET
  def _setLastMovedToSet(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickItemViewTransitionableItem::lastMovedToSet'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('lastMovedToSet', value, bool)
    #  writes the data member bool
    #      QQuickItemViewTransitionableItem::lastMovedToSet
    self.uglySide.call(
        'ritual_set_32QQuickItemViewTransitionableItem14lastMovedToSet',
        value,
    )

  @prepared.SET
  def _setPrepared(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickItemViewTransitionableItem::prepared'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('prepared', value, bool)
    #  writes the data member bool QQuickItemViewTransitionableItem::prepared
    self.uglySide.call(
        'ritual_set_32QQuickItemViewTransitionableItem8prepared', value,
    )

  @overload(QQuickItemViewTransitioner.TransitionType, bool)
  def setNextTransition(
      self,
      type: QQuickItemViewTransitioner.TransitionType,
      isTargetItem: bool,
  ) -> None:
    """
    Calls Qt's 'void QQuickItemViewTransitionableItem::setNextTransition(
    QQuickItemViewTransitioner::TransitionType a0, bool isTargetItem)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewtransitionableitem.html

    Parameters
    ----------

    type : QQuickItemViewTransitioner.TransitionType
      Passed on as its number.

    isTargetItem : bool
      Passed on as it is.
    """
    #  void QQuickItemViewTransitionableItem::setNextTransition(
    #      QQuickItemViewTransitioner::TransitionType a0, bool isTargetItem)
    self.uglySide.call(
        'ritual_ZN32QQuickItemViewTransitionableItem17setNextTransitionEN26'
        'QQuickItemViewTransitioner14TransitionTypeEb',
        type.value, isTargetItem,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickItemViewTransitionableItem:
    """
    Gives a new QQuickItemViewTransitionableItem made by Qt's copy
    constructor: a C++ QQuickItemViewTransitionableItem of its own, which
    Python owns, holding what this one holds.
    """
    return QQuickItemViewTransitionableItem(self)

  def __deepcopy__(self, memo: dict) -> QQuickItemViewTransitionableItem:
    """As '__copy__': C++ copies a QQuickItemViewTransitionableItem whole."""
    return QQuickItemViewTransitionableItem(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QQuickItem)
  @overload(NoneType)
  def __init__(self, i: Optional[QQuickItem]) -> None:
    """
    Notes what was given, for Qt's
    'QQuickItemViewTransitionableItem::QQuickItemViewTransitionableItem(
    QQuickItem *i)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewtransitionableitem.html

    Parameters
    ----------

    i : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQuickItemViewTransitionableItem::
    #      QQuickItemViewTransitionableItem(QQuickItem *i)
    self._noteCreation(
        QQuickItemViewTransitionableItem, lambda: Rituals.callFrom(
            'QtQuick',
            'ritual_ZN32QQuickItemViewTransitionableItemC1EP10QQuickItem',
            self._addressOf(i),
        ))

  @overload(THIS)
  def __init__(self, other: QQuickItemViewTransitionableItem) -> None:
    """
    Notes what was given, for Qt's
    'QQuickItemViewTransitionableItem::QQuickItemViewTransitionableItem(const
    QQuickItemViewTransitionableItem &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewtransitionableitem.html

    Parameters
    ----------

    other : QQuickItemViewTransitionableItem
      Passed on as a value: Qt reads the C++
      QQuickItemViewTransitionableItem, which stays Python's own.
    """
    #  QQuickItemViewTransitionableItem::
    #      QQuickItemViewTransitionableItem(const
    #      QQuickItemViewTransitionableItem &other)
    self._noteCreation(
        QQuickItemViewTransitionableItem, lambda: Rituals.callFrom(
            'QtQuick', 'ritual_ZN32QQuickItemViewTransitionableItemC1ERKS_',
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

  @overload(QPointF)
  @overload(QPointF, bool)
  def moveTo(self, pos: QPointF, immediate: bool = False) -> None:
    """
    Calls Qt's 'void QQuickItemViewTransitionableItem::moveTo(const QPointF
    &pos, bool immediate)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewtransitionableitem.html#moveTo

    Parameters
    ----------

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    immediate : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickItemViewTransitionableItem::moveTo(const QPointF &pos, bool
    #      immediate)
    self.uglySide.call(
        'ritual_ZN32QQuickItemViewTransitionableItem6moveToERK7QPointFb',
        self._valueOf(pos, 'QPointF'), immediate,
    )

  @overload(QQuickItemViewTransitioner, int, QRectF)
  @overload(NoneType, int, QRectF)
  def prepareTransition(
      self,
      transitioner: Optional[QQuickItemViewTransitioner],
      index: int,
      viewBounds: QRectF,
  ) -> bool:
    """
    Calls Qt's 'bool QQuickItemViewTransitionableItem::prepareTransition(
    QQuickItemViewTransitioner *transitioner, int index, const QRectF
    &viewBounds)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewtransitionableitem.html

    Parameters
    ----------

    transitioner : Optional[QQuickItemViewTransitioner]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    index : int
      Passed on as it is.

    viewBounds : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  bool QQuickItemViewTransitionableItem::prepareTransition(
    #      QQuickItemViewTransitioner *transitioner, int index, const QRectF
    #      &viewBounds)
    return self.uglySide.call(
        'ritual_ZN32QQuickItemViewTransitionableItem17prepareTransitionEP26'
        'QQuickItemViewTransitioneriRK6QRectF',
        self._addressOf(transitioner), index, self._valueOf(viewBounds),
    )

  @overload(QQuickItemViewTransitioner, int)
  @overload(NoneType, int)
  def startTransition(
      self,
      transitioner: Optional[QQuickItemViewTransitioner],
      index: int,
  ) -> None:
    """
    Calls Qt's 'void QQuickItemViewTransitionableItem::startTransition(
    QQuickItemViewTransitioner *transitioner, int index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewtransitionableitem.html

    Parameters
    ----------

    transitioner : Optional[QQuickItemViewTransitioner]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    index : int
      Passed on as it is.
    """
    #  void QQuickItemViewTransitionableItem::startTransition(
    #      QQuickItemViewTransitioner *transitioner, int index)
    self.uglySide.call(
        'ritual_ZN32QQuickItemViewTransitionableItem15startTransitionEP26QQ'
        'uickItemViewTransitioneri',
        self._addressOf(transitioner), index,
    )

  @overload(QQuickTransition)
  @overload(NoneType)
  def completeTransition(
      self,
      quickTransition: Optional[QQuickTransition],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickItemViewTransitionableItem::completeTransition(QQuickTransition
    *quickTransition)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewtransitionableitem.html

    Parameters
    ----------

    quickTransition : Optional[QQuickTransition]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickItemViewTransitionableItem::completeTransition(
    #      QQuickTransition *quickTransition)
    self.uglySide.call(
        'ritual_ZN32QQuickItemViewTransitionableItem18completeTransitionEP1'
        '6QQuickTransition',
        self._addressOf(quickTransition),
    )

  def finishedTransition(self) -> None:
    """
    Calls Qt's 'void QQuickItemViewTransitionableItem::finishedTransition()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewtransitionableitem.html
    """
    #  void QQuickItemViewTransitionableItem::finishedTransition()
    self.uglySide.call(
        'ritual_ZN32QQuickItemViewTransitionableItem18finishedTransitionEv',
    )

  def resetNextTransitionPos(self) -> None:
    """
    Calls Qt's 'void
    QQuickItemViewTransitionableItem::resetNextTransitionPos()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewtransitionableitem.html
    """
    #  void QQuickItemViewTransitionableItem::resetNextTransitionPos()
    self.uglySide.call(
        'ritual_ZN32QQuickItemViewTransitionableItem22resetNextTransitionPo'
        'sEv',
    )

  def clearCurrentScheduledTransition(self) -> None:
    """
    Calls Qt's 'void
    QQuickItemViewTransitionableItem::clearCurrentScheduledTransition()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewtransitionableitem.html
    """
    #  void
    #      QQuickItemViewTransitionableItem::clearCurrentScheduledTransition(
    #      )
    self.uglySide.call(
        'ritual_ZN32QQuickItemViewTransitionableItem31clearCurrentScheduled'
        'TransitionEv',
    )

  def stopTransition(self) -> None:
    """
    Calls Qt's 'void QQuickItemViewTransitionableItem::stopTransition()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewtransitionableitem.html
    """
    #  void QQuickItemViewTransitionableItem::stopTransition()
    self.uglySide.call(
        'ritual_ZN32QQuickItemViewTransitionableItem14stopTransitionEv',
    )
