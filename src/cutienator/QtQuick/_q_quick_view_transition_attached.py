"""
QQuickViewTransitionAttached binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickitemviewtransition_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuickViewTransitionAttached to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum
from ..QtCore import QList, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject, QPointF
  from . import QQuickItem


class QQuickViewTransitionAttached(QObject):
  """
  The cute side of Qt's QQuickViewTransitionAttached: a plain Python object
  standing in front of one C++ QQuickViewTransitionAttached.

  It is built on the cute 'QObject', as Qt's QQuickViewTransitionAttached is
  built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickViewTransitionAttached that has a ritual and
  that Python can call so far, 10 names in all: 'metaObject', 'index',
  'item', 'destination', 'targetIndexes', 'indexChanged', 'itemChanged',
  'destinationChanged', 'targetIndexesChanged', 'targetItemsChanged'. None
  can be made from Python: one comes out of a function of another class that
  gives one back. The data members of Qt's QQuickViewTransitionAttached that
  Python can read are attributes, 5 in all: 'm_destination',
  'm_targetIndexes', 'm_targetItems', 'm_item', 'm_index'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickViewTransitionAttached::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int QQuickViewTransitionAttached::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'void QQuickViewTransitionAttached::qt_qmlMarker_uncreatable()': one
    of Qt's own inner workings.
  - Qt's 'void QQuickViewTransitionAttached::qt_qmlMarker_attached()': one of
    Qt's own inner workings.
  - Qt's 'QQmlListProperty<QObject>
    QQuickViewTransitionAttached::targetItems()': gives a type Python has no
    way to take yet.
  - Qt's 'writes the data member QPointer<QQuickItem>
    QQuickViewTransitionAttached::m_item': a data member of a type Python has
    no way to hand over yet.

  What has no ritual
  ------------------

  5 of the 20 functions Qt declares: 2 not a gap; 2 leans on 'vtable for
  QQuickViewTransitionAttached', which Qt's source does not mark for use from
  outside Qt and has no code for that could be taken; 1 leans on
  'QQuickViewTransitionAttached.

  What to expect
  --------------

  - The C++ QQuickViewTransitionAttached is created at the first use, not by
    'QQuickViewTransitionAttached(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickViewTransitionAttached.
  - Qt tells when it has removed the C++ QQuickViewTransitionAttached. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuickViewTransitionAttached that has no cute function
    yet, '__init__', 'qmlAttachedProperties', 'targetItems', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QQuickViewTransitionAttached, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class QmlIsUncreatable(CuteNum, scoped=True):
    """
    The enum 'QQuickViewTransitionAttached::QmlIsUncreatable' of Qt, with the
    1 names Qt gives in it. C++ keeps these names inside the enum, so the
    class that holds the enum does not have them.
    """

    yes = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickViewTransitionAttached'
  #  The signals Qt declares in QQuickViewTransitionAttached, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = (
      'indexChanged', 'itemChanged', 'destinationChanged',
      'targetIndexesChanged', 'targetItemsChanged',
  )

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickViewTransitionAttached, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_destination = Field()
  m_targetIndexes = Field()
  m_targetItems = Field()
  m_item = Field()
  m_index = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_destination.GET
  def _getM_destination(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF
    QQuickViewTransitionAttached::m_destination' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickViewTransitionAttached. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPointF
    #      QQuickViewTransitionAttached::m_destination
    address = self.uglySide.call(
        'ritual_get_28QQuickViewTransitionAttached13m_destination',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_targetIndexes.GET
  def _getM_targetIndexes(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int>
    QQuickViewTransitionAttached::m_targetIndexes' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickViewTransitionAttached. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<int>
    #      QQuickViewTransitionAttached::m_targetIndexes
    address = self.uglySide.call(
        'ritual_get_28QQuickViewTransitionAttached15m_targetIndexes',
    )
    return QList[int]._cuteInside(address, self)

  @m_targetItems.GET
  def _getM_targetItems(self) -> QList[QObject]:
    """
    Reads Qt's data member 'QList<QObject *>
    QQuickViewTransitionAttached::m_targetItems' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickViewTransitionAttached. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QObject *>
    #      QQuickViewTransitionAttached::m_targetItems
    address = self.uglySide.call(
        'ritual_get_28QQuickViewTransitionAttached13m_targetItems',
    )
    return QList[QObject]._cuteInside(address, self)

  @m_item.GET
  def _getM_item(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QPointer<QQuickItem>
    QQuickViewTransitionAttached::m_item'.
    """
    #  reads the data member QPointer<QQuickItem>
    #      QQuickViewTransitionAttached::m_item
    address = self.uglySide.call(
        'ritual_get_28QQuickViewTransitionAttached6m_item',
    )
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  @m_index.GET
  def _getM_index(self) -> int:
    """
    Reads Qt's data member 'int QQuickViewTransitionAttached::m_index'.
    """
    #  reads the data member int QQuickViewTransitionAttached::m_index
    return self.uglySide.call(
        'ritual_get_28QQuickViewTransitionAttached7m_index',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickViewTransitionAttached::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickviewtransitionattached.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickViewTransitionAttached::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK28QQuickViewTransitionAttached10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def index(self) -> int:
    """
    Calls Qt's 'int QQuickViewTransitionAttached::index() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickviewtransitionattached.html#index
    """
    #  int QQuickViewTransitionAttached::index() const
    return self.uglySide.call(
        'ritual_ZNK28QQuickViewTransitionAttached5indexEv',
    )

  def item(self) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem *QQuickViewTransitionAttached::item() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickviewtransitionattached.html#item

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem *QQuickViewTransitionAttached::item() const
    address = self.uglySide.call(
        'ritual_ZNK28QQuickViewTransitionAttached4itemEv',
    )
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  def destination(self) -> QPointF:
    """
    Calls Qt's 'QPointF QQuickViewTransitionAttached::destination() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickviewtransitionattached.html#destination

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QQuickViewTransitionAttached::destination() const
    address = self.uglySide.call(
        'ritual_ZNK28QQuickViewTransitionAttached11destinationEv',
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def targetIndexes(self) -> QList[int]:
    """
    Calls Qt's 'QList<int> QQuickViewTransitionAttached::targetIndexes()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickviewtransitionattached.html#targetIndexes

    Returns
    -------

    QList[int]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<int> QQuickViewTransitionAttached::targetIndexes() const
    address = self.uglySide.call(
        'ritual_ZNK28QQuickViewTransitionAttached13targetIndexesEv',
    )
    return QList[int]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_destination.SET
  def _setM_destination(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF
    QQuickViewTransitionAttached::m_destination'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_destination', value, QPointF)
    #  writes the data member QPointF
    #      QQuickViewTransitionAttached::m_destination
    self.uglySide.call(
        'ritual_set_28QQuickViewTransitionAttached13m_destination',
        self._valueOf(value, 'QPointF'),
    )

  @m_targetIndexes.SET
  def _setM_targetIndexes(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int>
    QQuickViewTransitionAttached::m_targetIndexes'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('m_targetIndexes', value, QList[int])
    #  writes the data member QList<int>
    #      QQuickViewTransitionAttached::m_targetIndexes
    self.uglySide.call(
        'ritual_set_28QQuickViewTransitionAttached15m_targetIndexes',
        self._valueOf(value),
    )

  @m_targetItems.SET
  def _setM_targetItems(self, value: QList[QObject]) -> None:
    """
    Writes Qt's data member 'QList<QObject *>
    QQuickViewTransitionAttached::m_targetItems'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QObject](value)
    if not isinstance(value, QList[QObject]):
      raise TypeException('m_targetItems', value, QList[QObject])
    #  writes the data member QList<QObject *>
    #      QQuickViewTransitionAttached::m_targetItems
    self.uglySide.call(
        'ritual_set_28QQuickViewTransitionAttached13m_targetItems',
        self._valueOf(value),
    )

  @m_index.SET
  def _setM_index(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickViewTransitionAttached::m_index'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_index', value, int)
    #  writes the data member int QQuickViewTransitionAttached::m_index
    self.uglySide.call(
        'ritual_set_28QQuickViewTransitionAttached7m_index', value,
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
    Qt's 'QQuickViewTransitionAttached::QQuickViewTransitionAttached(QObject
    *parent)': leans on 'vtable for QQuickViewTransitionAttached', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QQuickViewTransitionAttached.__init__' has no cute function yet. "
        "Qt's "
        "'QQuickViewTransitionAttached::QQuickViewTransitionAttached(QObject"
        " *parent)': leans on 'vtable for QQuickViewTransitionAttached', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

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

  def indexChanged(self) -> None:
    """
    Calls Qt's 'void QQuickViewTransitionAttached::indexChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickviewtransitionattached.html#indexChanged
    """
    #  void QQuickViewTransitionAttached::indexChanged()
    self.uglySide.call(
        'ritual_ZN28QQuickViewTransitionAttached12indexChangedEv',
    )

  def itemChanged(self) -> None:
    """
    Calls Qt's 'void QQuickViewTransitionAttached::itemChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickviewtransitionattached.html#itemChanged
    """
    #  void QQuickViewTransitionAttached::itemChanged()
    self.uglySide.call(
        'ritual_ZN28QQuickViewTransitionAttached11itemChangedEv',
    )

  def destinationChanged(self) -> None:
    """
    Calls Qt's 'void QQuickViewTransitionAttached::destinationChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickviewtransitionattached.html
    """
    #  void QQuickViewTransitionAttached::destinationChanged()
    self.uglySide.call(
        'ritual_ZN28QQuickViewTransitionAttached18destinationChangedEv',
    )

  def targetIndexesChanged(self) -> None:
    """
    Calls Qt's 'void QQuickViewTransitionAttached::targetIndexesChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickviewtransitionattached.html
    """
    #  void QQuickViewTransitionAttached::targetIndexesChanged()
    self.uglySide.call(
        'ritual_ZN28QQuickViewTransitionAttached20targetIndexesChangedEv',
    )

  def targetItemsChanged(self) -> None:
    """
    Calls Qt's 'void QQuickViewTransitionAttached::targetItemsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickviewtransitionattached.html
    """
    #  void QQuickViewTransitionAttached::targetItemsChanged()
    self.uglySide.call(
        'ritual_ZN28QQuickViewTransitionAttached18targetItemsChangedEv',
    )

  @staticmethod
  def qmlAttachedProperties(*__, **_) -> Never:
    """
    Qt's 'QQuickViewTransitionAttached
    *QQuickViewTransitionAttached::qmlAttachedProperties(QObject *a0)': leans
    on 'vtable for QQuickViewTransitionAttached', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickViewTransitionAttached.qmlAttachedProperties' has no cute "
        "function yet. Qt's 'QQuickViewTransitionAttached "
        "*QQuickViewTransitionAttached::qmlAttachedProperties(QObject "
        "*a0)': leans on 'vtable for QQuickViewTransitionAttached', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def targetItems(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QObject>
    QQuickViewTransitionAttached::targetItems()': gives a type Python has no
    way to take yet.
    """
    raise NotImplementedError(
        "'QQuickViewTransitionAttached.targetItems' has no cute function "
        "yet. Qt's 'QQmlListProperty<QObject> "
        "QQuickViewTransitionAttached::targetItems()': gives a type Python "
        "has no way to take yet.")
