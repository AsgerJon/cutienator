"""
QQuickItemViewFxItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickitemviewfxitem_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuickItemViewFxItem to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QQuickItemViewTransitioner

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPointF, QRectF
  from . import QQuickItem, QQuickItemChangeListener
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPointF = WAIT['QPointF']
  QQuickItem = WAIT['QQuickItem']
  QQuickItemChangeListener = WAIT['QQuickItemChangeListener']
  QRectF = WAIT['QRectF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickItemViewFxItem(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickItemViewFxItem: a plain Python object standing
  in front of one C++ QQuickItemViewFxItem.

  What exists
  -----------

  Every function of Qt's QQuickItemViewFxItem that has a ritual and that
  Python can call so far, 21 names in all: 'itemX', 'itemY', 'itemWidth',
  'itemHeight', 'moveTo', 'setVisible', 'trackGeometry', 'geometry',
  'setGeometry', 'scheduledTransitionType', 'transitionScheduledOrRunning',
  'transitionRunning', 'isPendingRemoval', 'transitionNextReposition',
  'prepareTransition', 'startTransition', 'position', 'endPosition', 'size',
  'sectionSize', 'contains'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQuickItemViewFxItem that Python can
  read are attributes, 8 in all: 'm_selfDeletable', 'item', 'changeListener',
  'transitionableItem', 'index', 'ownItem', 'releaseAfterTransition',
  'trackGeom'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickItemViewFxItem::~QQuickItemViewFxItem()': the destructor:
    Python never removes a C++ QQuickItemViewFxItem.
  - Qt's 'writes the data member QPointer<QQuickItem>
    QQuickItemViewFxItem::item': a data member of a type Python has no way to
    hand over yet.

  What to expect
  --------------

  - The C++ QQuickItemViewFxItem is created at the first use, not by
    'QQuickItemViewFxItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickItemViewFxItem.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickItemViewFxItem'

  #  A C++ QQuickItemViewFxItem Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickItemViewFxItem'

  #  The functions Qt calls itself that QQuickItemViewFxItem is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'position': (
          ('_ZNK20QQuickItemViewFxItem8positionEv',
           ('double', 'number', ''),
           ()),
      ),
      'endPosition': (
          ('_ZNK20QQuickItemViewFxItem11endPositionEv',
           ('double', 'number', ''),
           ()),
      ),
      'size': (
          ('_ZNK20QQuickItemViewFxItem4sizeEv',
           ('double', 'number', ''),
           ()),
      ),
      'sectionSize': (
          ('_ZNK20QQuickItemViewFxItem11sectionSizeEv',
           ('double', 'number', ''),
           ()),
      ),
      'contains': (
          ('_ZNK20QQuickItemViewFxItem8containsEdd',
           ('bool', 'number', ''),
           (
               ('double', 'number', ''),
               ('double', 'number', ''),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickItemViewFxItem, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_selfDeletable = Field()
  item = Field()
  changeListener = Field()
  transitionableItem = Field()
  index = Field()
  ownItem = Field()
  releaseAfterTransition = Field()
  trackGeom = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_selfDeletable.GET
  def _getM_selfDeletable(self) -> SelfDeletable:
    """
    Reads Qt's data member 'SelfDeletable
    QQuickItemViewFxItem::m_selfDeletable' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickItemViewFxItem. It keeps this object alive while it is held.
    """
    #  reads the data member SelfDeletable
    #      QQuickItemViewFxItem::m_selfDeletable
    address = self.uglySide.call(
        'ritual_get_20QQuickItemViewFxItem15m_selfDeletable',
    )
    from ..QtQml import SelfDeletable
    return SelfDeletable._cuteInside(address, self)

  @item.GET
  def _getItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QPointer<QQuickItem> QQuickItemViewFxItem::item'.
    """
    #  reads the data member QPointer<QQuickItem> QQuickItemViewFxItem::item
    address = self.uglySide.call('ritual_get_20QQuickItemViewFxItem4item')
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  @changeListener.GET
  def _getChangeListener(self) -> Optional[QQuickItemChangeListener]:
    """
    Reads Qt's data member 'QQuickItemChangeListener *
    QQuickItemViewFxItem::changeListener'.
    """
    #  reads the data member QQuickItemChangeListener *
    #      QQuickItemViewFxItem::changeListener
    address = self.uglySide.call(
        'ritual_get_20QQuickItemViewFxItem14changeListener',
    )
    from . import QQuickItemChangeListener
    return QQuickItemChangeListener._cuteAt(address)

  @transitionableItem.GET
  def _getTransitionableItem(
      self,
  ) -> Optional[QQuickItemViewTransitionableItem]:
    """
    Reads Qt's data member 'QQuickItemViewTransitionableItem *
    QQuickItemViewFxItem::transitionableItem'.
    """
    #  reads the data member QQuickItemViewTransitionableItem *
    #      QQuickItemViewFxItem::transitionableItem
    address = self.uglySide.call(
        'ritual_get_20QQuickItemViewFxItem18transitionableItem',
    )
    from . import QQuickItemViewTransitionableItem
    return QQuickItemViewTransitionableItem._cuteAt(address)

  @index.GET
  def _getIndex(self) -> int:
    """
    Reads Qt's data member 'int QQuickItemViewFxItem::index'.
    """
    #  reads the data member int QQuickItemViewFxItem::index
    return self.uglySide.call('ritual_get_20QQuickItemViewFxItem5index')

  @ownItem.GET
  def _getOwnItem(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickItemViewFxItem::ownItem'.
    """
    #  reads the data member bool QQuickItemViewFxItem::ownItem
    return self.uglySide.call('ritual_get_20QQuickItemViewFxItem7ownItem')

  @releaseAfterTransition.GET
  def _getReleaseAfterTransition(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickItemViewFxItem::releaseAfterTransition'.
    """
    #  reads the data member bool
    #      QQuickItemViewFxItem::releaseAfterTransition
    return self.uglySide.call(
        'ritual_get_20QQuickItemViewFxItem22releaseAfterTransition',
    )

  @trackGeom.GET
  def _getTrackGeom(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickItemViewFxItem::trackGeom'.
    """
    #  reads the data member bool QQuickItemViewFxItem::trackGeom
    return self.uglySide.call('ritual_get_20QQuickItemViewFxItem9trackGeom')

  def itemX(self) -> float:
    """
    Calls Qt's 'qreal QQuickItemViewFxItem::itemX() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemviewfxitem.html#itemX
    """
    #  qreal QQuickItemViewFxItem::itemX() const
    return self.uglySide.call('ritual_ZNK20QQuickItemViewFxItem5itemXEv')

  def itemY(self) -> float:
    """
    Calls Qt's 'qreal QQuickItemViewFxItem::itemY() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemviewfxitem.html#itemY
    """
    #  qreal QQuickItemViewFxItem::itemY() const
    return self.uglySide.call('ritual_ZNK20QQuickItemViewFxItem5itemYEv')

  def itemWidth(self) -> float:
    """
    Calls Qt's 'qreal QQuickItemViewFxItem::itemWidth() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewfxitem.html#itemWidth
    """
    #  qreal QQuickItemViewFxItem::itemWidth() const
    return self.uglySide.call('ritual_ZNK20QQuickItemViewFxItem9itemWidthEv')

  def itemHeight(self) -> float:
    """
    Calls Qt's 'qreal QQuickItemViewFxItem::itemHeight() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewfxitem.html#itemHeight
    """
    #  qreal QQuickItemViewFxItem::itemHeight() const
    return self.uglySide.call(
        'ritual_ZNK20QQuickItemViewFxItem10itemHeightEv',
    )

  def geometry(self) -> QRectF:
    """
    Calls Qt's 'QRectF QQuickItemViewFxItem::geometry() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemviewfxitem.html#geometry

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QQuickItemViewFxItem::geometry() const
    address = self.uglySide.call(
        'ritual_ZNK20QQuickItemViewFxItem8geometryEv',
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def scheduledTransitionType(
      self,
  ) -> QQuickItemViewTransitioner.TransitionType:
    """
    Calls Qt's 'QQuickItemViewTransitioner::TransitionType
    QQuickItemViewFxItem::scheduledTransitionType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewfxitem.html#scheduledTransitionType

    Returns
    -------

    QQuickItemViewTransitioner.TransitionType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QQuickItemViewTransitioner.TransitionType(number)' gives.
    """
    #  QQuickItemViewTransitioner::TransitionType
    #      QQuickItemViewFxItem::scheduledTransitionType() const
    return QQuickItemViewTransitioner.TransitionType(self.uglySide.call(
        'ritual_ZNK20QQuickItemViewFxItem23scheduledTransitionTypeEv',
    ))

  def transitionScheduledOrRunning(self) -> bool:
    """
    Calls Qt's 'bool QQuickItemViewFxItem::transitionScheduledOrRunning()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewfxitem.html
    """
    #  bool QQuickItemViewFxItem::transitionScheduledOrRunning() const
    return self.uglySide.call(
        'ritual_ZNK20QQuickItemViewFxItem28transitionScheduledOrRunningEv',
    )

  def transitionRunning(self) -> bool:
    """
    Calls Qt's 'bool QQuickItemViewFxItem::transitionRunning() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewfxitem.html#transitionRunning
    """
    #  bool QQuickItemViewFxItem::transitionRunning() const
    return self.uglySide.call(
        'ritual_ZNK20QQuickItemViewFxItem17transitionRunningEv',
    )

  def isPendingRemoval(self) -> bool:
    """
    Calls Qt's 'bool QQuickItemViewFxItem::isPendingRemoval() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewfxitem.html#isPendingRemoval
    """
    #  bool QQuickItemViewFxItem::isPendingRemoval() const
    return self.uglySide.call(
        'ritual_ZNK20QQuickItemViewFxItem16isPendingRemovalEv',
    )

  @abstract
  def position(self) -> float:
    """
    Qt's 'qreal QQuickItemViewFxItem::position() const', an abstract method:
    a class built on QQuickItemViewFxItem writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemviewfxitem.html#position
    """

  @abstract
  def endPosition(self) -> float:
    """
    Qt's 'qreal QQuickItemViewFxItem::endPosition() const', an abstract
    method: a class built on QQuickItemViewFxItem writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewfxitem.html#endPosition
    """

  @abstract
  def size(self) -> float:
    """
    Qt's 'qreal QQuickItemViewFxItem::size() const', an abstract method: a
    class built on QQuickItemViewFxItem writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemviewfxitem.html#size
    """

  @abstract
  def sectionSize(self) -> float:
    """
    Qt's 'qreal QQuickItemViewFxItem::sectionSize() const', an abstract
    method: a class built on QQuickItemViewFxItem writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewfxitem.html#sectionSize
    """

  @overload(float, float)
  @abstract
  def contains(self, x: float, y: float) -> bool:
    """
    Qt's 'bool QQuickItemViewFxItem::contains(qreal x, qreal y) const', an
    abstract method: a class built on QQuickItemViewFxItem writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemviewfxitem.html#contains

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_selfDeletable.SET
  def _setM_selfDeletable(self, value: SelfDeletable) -> None:
    """
    Writes Qt's data member 'SelfDeletable
    QQuickItemViewFxItem::m_selfDeletable'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQml import SelfDeletable
    if not isinstance(value, SelfDeletable):
      raise TypeException('m_selfDeletable', value, SelfDeletable)
    #  writes the data member SelfDeletable
    #      QQuickItemViewFxItem::m_selfDeletable
    self.uglySide.call(
        'ritual_set_20QQuickItemViewFxItem15m_selfDeletable',
        self._valueOf(value),
    )

  @changeListener.SET
  def _setChangeListener(self, value: QQuickItemChangeListener) -> None:
    """
    Writes Qt's data member 'QQuickItemChangeListener *
    QQuickItemViewFxItem::changeListener'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickItemChangeListener
    if not isinstance(value, (QQuickItemChangeListener, NoneType)):
      raise TypeException(
          'changeListener', value, QQuickItemChangeListener, NoneType)
    #  writes the data member QQuickItemChangeListener *
    #      QQuickItemViewFxItem::changeListener
    self.uglySide.call(
        'ritual_set_20QQuickItemViewFxItem14changeListener',
        self._addressOf(value, 'QQuickItemChangeListener'),
    )

  @transitionableItem.SET
  def _setTransitionableItem(
      self,
      value: QQuickItemViewTransitionableItem,
  ) -> None:
    """
    Writes Qt's data member 'QQuickItemViewTransitionableItem *
    QQuickItemViewFxItem::transitionableItem'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickItemViewTransitionableItem
    if not isinstance(value, (QQuickItemViewTransitionableItem, NoneType)):
      raise TypeException(
          'transitionableItem', value, QQuickItemViewTransitionableItem, NoneType)
    #  writes the data member QQuickItemViewTransitionableItem *
    #      QQuickItemViewFxItem::transitionableItem
    self.uglySide.call(
        'ritual_set_20QQuickItemViewFxItem18transitionableItem',
        self._addressOf(value),
    )

  @index.SET
  def _setIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickItemViewFxItem::index'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('index', value, int)
    #  writes the data member int QQuickItemViewFxItem::index
    self.uglySide.call('ritual_set_20QQuickItemViewFxItem5index', value)

  @ownItem.SET
  def _setOwnItem(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickItemViewFxItem::ownItem'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('ownItem', value, bool)
    #  writes the data member bool QQuickItemViewFxItem::ownItem
    self.uglySide.call('ritual_set_20QQuickItemViewFxItem7ownItem', value)

  @releaseAfterTransition.SET
  def _setReleaseAfterTransition(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickItemViewFxItem::releaseAfterTransition'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('releaseAfterTransition', value, bool)
    #  writes the data member bool
    #      QQuickItemViewFxItem::releaseAfterTransition
    self.uglySide.call(
        'ritual_set_20QQuickItemViewFxItem22releaseAfterTransition', value,
    )

  @trackGeom.SET
  def _setTrackGeom(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickItemViewFxItem::trackGeom'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('trackGeom', value, bool)
    #  writes the data member bool QQuickItemViewFxItem::trackGeom
    self.uglySide.call('ritual_set_20QQuickItemViewFxItem9trackGeom', value)

  @overload(bool)
  def setVisible(self, visible: bool) -> None:
    """
    Calls Qt's 'void QQuickItemViewFxItem::setVisible(bool visible)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewfxitem.html#setVisible

    Parameters
    ----------

    visible : bool
      Passed on as it is.
    """
    #  void QQuickItemViewFxItem::setVisible(bool visible)
    self.uglySide.call(
        'ritual_ZN20QQuickItemViewFxItem10setVisibleEb', visible,
    )

  @overload(QRectF)
  def setGeometry(self, geometry: QRectF) -> None:
    """
    Calls Qt's 'void QQuickItemViewFxItem::setGeometry(const QRectF
    &geometry)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewfxitem.html#setGeometry

    Parameters
    ----------

    geometry : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QQuickItemViewFxItem::setGeometry(const QRectF &geometry)
    self.uglySide.call(
        'ritual_ZN20QQuickItemViewFxItem11setGeometryERK6QRectF',
        self._valueOf(geometry),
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

  @overload(QQuickItem, bool, QQuickItemChangeListener)
  @overload(QQuickItem, bool, NoneType)
  @overload(NoneType, bool, QQuickItemChangeListener)
  @overload(NoneType, bool, NoneType)
  def __init__(
      self,
      item: Optional[QQuickItem],
      ownItem: bool,
      changeListener: Optional[QQuickItemChangeListener],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQuickItemViewFxItem::QQuickItemViewFxItem(QQuickItem *item, bool
    ownItem, QQuickItemChangeListener *changeListener)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewfxitem.html#QQuickItemViewFxItem

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    ownItem : bool
      Passed on as it is.

    changeListener : Optional[QQuickItemChangeListener]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQuickItemViewFxItem::QQuickItemViewFxItem(QQuickItem *item, bool
    #      ownItem, QQuickItemChangeListener *changeListener)
    self._noteCreation(QQuickItemViewFxItem, lambda: Rituals.callFrom(
        'QtQuick',
        'ritual_ZN20QQuickItemViewFxItemC1EP10QQuickItembP24QQuickItemChang'
        'eListener',
        self._addressOf(item), ownItem, self._addressOf(changeListener,
        'QQuickItemChangeListener'),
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

  @overload(QPointF, bool)
  def moveTo(self, pos: QPointF, immediate: bool) -> None:
    """
    Calls Qt's 'void QQuickItemViewFxItem::moveTo(const QPointF &pos, bool
    immediate)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemviewfxitem.html#moveTo

    Parameters
    ----------

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    immediate : bool
      Passed on as it is.
    """
    #  void QQuickItemViewFxItem::moveTo(const QPointF &pos, bool immediate)
    self.uglySide.call(
        'ritual_ZN20QQuickItemViewFxItem6moveToERK7QPointFb',
        self._valueOf(pos, 'QPointF'), immediate,
    )

  @overload(bool)
  def trackGeometry(self, track: bool) -> None:
    """
    Calls Qt's 'void QQuickItemViewFxItem::trackGeometry(bool track)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewfxitem.html#trackGeometry

    Parameters
    ----------

    track : bool
      Passed on as it is.
    """
    #  void QQuickItemViewFxItem::trackGeometry(bool track)
    self.uglySide.call(
        'ritual_ZN20QQuickItemViewFxItem13trackGeometryEb', track,
    )

  @overload(
      QQuickItemViewTransitioner, QQuickItemViewTransitioner.TransitionType,
      bool,
  )
  @overload(NoneType, QQuickItemViewTransitioner.TransitionType, bool)
  def transitionNextReposition(
      self,
      transitioner: Optional[QQuickItemViewTransitioner],
      type: QQuickItemViewTransitioner.TransitionType,
      asTarget: bool,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickItemViewFxItem::transitionNextReposition(QQuickItemViewTransitioner
    *transitioner, QQuickItemViewTransitioner::TransitionType type, bool
    asTarget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewfxitem.html#transitionNextReposition

    Parameters
    ----------

    transitioner : Optional[QQuickItemViewTransitioner]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    type : QQuickItemViewTransitioner.TransitionType
      Passed on as its number.

    asTarget : bool
      Passed on as it is.
    """
    #  void QQuickItemViewFxItem::transitionNextReposition(
    #      QQuickItemViewTransitioner *transitioner,
    #      QQuickItemViewTransitioner::TransitionType type, bool asTarget)
    self.uglySide.call(
        'ritual_ZN20QQuickItemViewFxItem24transitionNextRepositionEP26QQuic'
        'kItemViewTransitionerNS0_14TransitionTypeEb',
        self._addressOf(transitioner), type.value, asTarget,
    )

  @overload(QQuickItemViewTransitioner, QRectF)
  @overload(NoneType, QRectF)
  def prepareTransition(
      self,
      transitioner: Optional[QQuickItemViewTransitioner],
      viewBounds: QRectF,
  ) -> bool:
    """
    Calls Qt's 'bool
    QQuickItemViewFxItem::prepareTransition(QQuickItemViewTransitioner
    *transitioner, const QRectF &viewBounds)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewfxitem.html#prepareTransition

    Parameters
    ----------

    transitioner : Optional[QQuickItemViewTransitioner]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    viewBounds : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  bool
    #      QQuickItemViewFxItem::prepareTransition(QQuickItemViewTransitioner
    #      *transitioner, const QRectF &viewBounds)
    return self.uglySide.call(
        'ritual_ZN20QQuickItemViewFxItem17prepareTransitionEP26QQuickItemVi'
        'ewTransitionerRK6QRectF',
        self._addressOf(transitioner), self._valueOf(viewBounds),
    )

  @overload(QQuickItemViewTransitioner)
  @overload(NoneType)
  def startTransition(
      self,
      transitioner: Optional[QQuickItemViewTransitioner],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickItemViewFxItem::startTransition(QQuickItemViewTransitioner
    *transitioner)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewfxitem.html#startTransition

    Parameters
    ----------

    transitioner : Optional[QQuickItemViewTransitioner]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickItemViewFxItem::startTransition(QQuickItemViewTransitioner
    #      *transitioner)
    self.uglySide.call(
        'ritual_ZN20QQuickItemViewFxItem15startTransitionEP26QQuickItemView'
        'Transitioner',
        self._addressOf(transitioner),
    )
