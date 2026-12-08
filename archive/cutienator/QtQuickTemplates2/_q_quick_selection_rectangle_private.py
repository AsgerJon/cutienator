"""
QQuickSelectionRectanglePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickselectionrectangle_p_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickSelectionRectanglePrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import Qt
from . import QQuickControlPrivate, QQuickSelectionRectangle

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QObject, QPointF
  from ..QtQml import QQmlComponent
  from ..QtQuick import QQuickItem
  from . import QQuickSelectionRectangleAttached
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QPointF = WAIT['QPointF']
  QQmlComponent = WAIT['QQmlComponent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickSelectionRectanglePrivate(QQuickControlPrivate):
  """
  The cute side of Qt's QQuickSelectionRectanglePrivate: a plain Python
  object standing in front of one C++ QQuickSelectionRectanglePrivate.

  It is built on the cute 'QQuickControlPrivate', as Qt's
  QQuickSelectionRectanglePrivate is built on Qt's QQuickControlPrivate, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickSelectionRectanglePrivate that has a ritual
  and that Python can call so far, 10 names in all: 'q_func',
  'updateDraggingState', 'updateActiveState', 'updateHandles',
  'updateSelectionMode', 'connectToTarget', 'scrollTowardsPos',
  'handleUnderPos', 'createHandle', 'getAttachedObject'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickSelectionRectanglePrivate that Python can read are attributes, 14 in
  all: 'm_target', 'm_topLeftHandleDelegate', 'm_bottomRightHandleDelegate',
  'm_draggedHandle', 'm_selectable', 'm_tapHandler', 'm_dragHandler',
  'm_scrollToPoint', 'm_scrollSpeed', 'm_selectionMode',
  'm_effectiveSelectionMode', 'm_enabled', 'm_active', 'm_dragging'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickSelectionRectangle
    *QQuickSelectionRectanglePrivate::q_func() const': takes in Python what
    'QQuickSelectionRectangle *QQuickSelectionRectanglePrivate::q_func()'
    takes.
  - Qt's 'writes the data member QPointer<QQuickItem>
    QQuickSelectionRectanglePrivate::m_target': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickItem>
    QQuickSelectionRectanglePrivate::m_draggedHandle': a data member of a
    type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QQuickSelectionRectanglePrivate is created at the first use, not
    by 'QQuickSelectionRectanglePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickSelectionRectanglePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickSelectionRectanglePrivate'

  #  A C++ QQuickSelectionRectanglePrivate Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickSelectionRectanglePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickSelectionRectanglePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_target = Field()
  m_topLeftHandleDelegate = Field()
  m_bottomRightHandleDelegate = Field()
  m_draggedHandle = Field()
  m_selectable = Field()
  m_tapHandler = Field()
  m_dragHandler = Field()
  m_scrollToPoint = Field()
  m_scrollSpeed = Field()
  m_selectionMode = Field()
  m_effectiveSelectionMode = Field()
  m_enabled = Field()
  m_active = Field()
  m_dragging = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_target.GET
  def _getM_target(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QPointer<QQuickItem>
    QQuickSelectionRectanglePrivate::m_target'.
    """
    #  reads the data member QPointer<QQuickItem>
    #      QQuickSelectionRectanglePrivate::m_target
    address = self.uglySide.call(
        'ritual_get_31QQuickSelectionRectanglePrivate8m_target',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  @m_topLeftHandleDelegate.GET
  def _getM_topLeftHandleDelegate(self) -> Optional[QQmlComponent]:
    """
    Reads Qt's data member 'QQmlComponent *
    QQuickSelectionRectanglePrivate::m_topLeftHandleDelegate'.
    """
    #  reads the data member QQmlComponent *
    #      QQuickSelectionRectanglePrivate::m_topLeftHandleDelegate
    address = self.uglySide.call(
        'ritual_get_31QQuickSelectionRectanglePrivate23m_topLeftHandleDeleg'
        'ate',
    )
    from ..QtQml import QQmlComponent
    return QQmlComponent._cuteAt(address)

  @m_bottomRightHandleDelegate.GET
  def _getM_bottomRightHandleDelegate(self) -> Optional[QQmlComponent]:
    """
    Reads Qt's data member 'QQmlComponent *
    QQuickSelectionRectanglePrivate::m_bottomRightHandleDelegate'.
    """
    #  reads the data member QQmlComponent *
    #      QQuickSelectionRectanglePrivate::m_bottomRightHandleDelegate
    address = self.uglySide.call(
        'ritual_get_31QQuickSelectionRectanglePrivate27m_bottomRightHandleD'
        'elegate',
    )
    from ..QtQml import QQmlComponent
    return QQmlComponent._cuteAt(address)

  @m_draggedHandle.GET
  def _getM_draggedHandle(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QPointer<QQuickItem>
    QQuickSelectionRectanglePrivate::m_draggedHandle'.
    """
    #  reads the data member QPointer<QQuickItem>
    #      QQuickSelectionRectanglePrivate::m_draggedHandle
    address = self.uglySide.call(
        'ritual_get_31QQuickSelectionRectanglePrivate15m_draggedHandle',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  @m_selectable.GET
  def _getM_selectable(self) -> Optional[QQuickSelectable]:
    """
    Reads Qt's data member 'QQuickSelectable *
    QQuickSelectionRectanglePrivate::m_selectable'.
    """
    #  reads the data member QQuickSelectable *
    #      QQuickSelectionRectanglePrivate::m_selectable
    address = self.uglySide.call(
        'ritual_get_31QQuickSelectionRectanglePrivate12m_selectable',
    )
    from ..QtQuick import QQuickSelectable
    return QQuickSelectable._cuteAt(address)

  @m_tapHandler.GET
  def _getM_tapHandler(self) -> Optional[QQuickTapHandler]:
    """
    Reads Qt's data member 'QQuickTapHandler *
    QQuickSelectionRectanglePrivate::m_tapHandler'.
    """
    #  reads the data member QQuickTapHandler *
    #      QQuickSelectionRectanglePrivate::m_tapHandler
    address = self.uglySide.call(
        'ritual_get_31QQuickSelectionRectanglePrivate12m_tapHandler',
    )
    from ..QtQuick import QQuickTapHandler
    return QQuickTapHandler._cuteAt(address)

  @m_dragHandler.GET
  def _getM_dragHandler(self) -> Optional[QQuickDragHandler]:
    """
    Reads Qt's data member 'QQuickDragHandler *
    QQuickSelectionRectanglePrivate::m_dragHandler'.
    """
    #  reads the data member QQuickDragHandler *
    #      QQuickSelectionRectanglePrivate::m_dragHandler
    address = self.uglySide.call(
        'ritual_get_31QQuickSelectionRectanglePrivate13m_dragHandler',
    )
    from ..QtQuick import QQuickDragHandler
    return QQuickDragHandler._cuteAt(address)

  @m_scrollToPoint.GET
  def _getM_scrollToPoint(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF
    QQuickSelectionRectanglePrivate::m_scrollToPoint' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickSelectionRectanglePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPointF
    #      QQuickSelectionRectanglePrivate::m_scrollToPoint
    address = self.uglySide.call(
        'ritual_get_31QQuickSelectionRectanglePrivate15m_scrollToPoint',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_scrollSpeed.GET
  def _getM_scrollSpeed(self) -> QSizeF:
    """
    Reads Qt's data member 'QSizeF
    QQuickSelectionRectanglePrivate::m_scrollSpeed' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickSelectionRectanglePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSizeF
    #      QQuickSelectionRectanglePrivate::m_scrollSpeed
    address = self.uglySide.call(
        'ritual_get_31QQuickSelectionRectanglePrivate13m_scrollSpeed',
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteInside(address, self)

  @m_selectionMode.GET
  def _getM_selectionMode(self) -> QQuickSelectionRectangle.SelectionMode:
    """
    Reads Qt's data member 'QQuickSelectionRectangle::SelectionMode
    QQuickSelectionRectanglePrivate::m_selectionMode'.
    """
    #  reads the data member QQuickSelectionRectangle::SelectionMode
    #      QQuickSelectionRectanglePrivate::m_selectionMode
    return QQuickSelectionRectangle.SelectionMode(self.uglySide.call(
        'ritual_get_31QQuickSelectionRectanglePrivate15m_selectionMode',
    ))

  @m_effectiveSelectionMode.GET
  def _getM_effectiveSelectionMode(
      self,
  ) -> QQuickSelectionRectangle.SelectionMode:
    """
    Reads Qt's data member 'QQuickSelectionRectangle::SelectionMode
    QQuickSelectionRectanglePrivate::m_effectiveSelectionMode'.
    """
    #  reads the data member QQuickSelectionRectangle::SelectionMode
    #      QQuickSelectionRectanglePrivate::m_effectiveSelectionMode
    return QQuickSelectionRectangle.SelectionMode(self.uglySide.call(
        'ritual_get_31QQuickSelectionRectanglePrivate24m_effectiveSelection'
        'Mode',
    ))

  @m_enabled.GET
  def _getM_enabled(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickSelectionRectanglePrivate::m_enabled'.
    """
    #  reads the data member bool QQuickSelectionRectanglePrivate::m_enabled
    return self.uglySide.call(
        'ritual_get_31QQuickSelectionRectanglePrivate9m_enabled',
    )

  @m_active.GET
  def _getM_active(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickSelectionRectanglePrivate::m_active'.
    """
    #  reads the data member bool QQuickSelectionRectanglePrivate::m_active
    return self.uglySide.call(
        'ritual_get_31QQuickSelectionRectanglePrivate8m_active',
    )

  @m_dragging.GET
  def _getM_dragging(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickSelectionRectanglePrivate::m_dragging'.
    """
    #  reads the data member bool QQuickSelectionRectanglePrivate::m_dragging
    return self.uglySide.call(
        'ritual_get_31QQuickSelectionRectanglePrivate10m_dragging',
    )

  @overload(QObject)
  @overload(NoneType)
  def getAttachedObject(
      self,
      object: Optional[QObject],
  ) -> Optional[QQuickSelectionRectangleAttached]:
    """
    Calls Qt's 'QQuickSelectionRectangleAttached
    *QQuickSelectionRectanglePrivate::getAttachedObject(const QObject
    *object) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickselectionrectangleprivate.html

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickSelectionRectangleAttached]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickSelectionRectangleAttached
    #      *QQuickSelectionRectanglePrivate::getAttachedObject(const QObject
    #      *object) const
    address = self.uglySide.call(
        'ritual_ZNK31QQuickSelectionRectanglePrivate17getAttachedObjectEPK7'
        'QObject',
        self._addressOf(object, 'QObject'),
    )
    from . import QQuickSelectionRectangleAttached
    return QQuickSelectionRectangleAttached._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_topLeftHandleDelegate.SET
  def _setM_topLeftHandleDelegate(self, value: QQmlComponent) -> None:
    """
    Writes Qt's data member 'QQmlComponent *
    QQuickSelectionRectanglePrivate::m_topLeftHandleDelegate'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtQml import QQmlComponent
    if not isinstance(value, (QQmlComponent, NoneType)):
      raise TypeException(
          'm_topLeftHandleDelegate', value, QQmlComponent, NoneType)
    #  writes the data member QQmlComponent *
    #      QQuickSelectionRectanglePrivate::m_topLeftHandleDelegate
    self.uglySide.call(
        'ritual_set_31QQuickSelectionRectanglePrivate23m_topLeftHandleDeleg'
        'ate',
        self._addressOf(value),
    )

  @m_bottomRightHandleDelegate.SET
  def _setM_bottomRightHandleDelegate(self, value: QQmlComponent) -> None:
    """
    Writes Qt's data member 'QQmlComponent *
    QQuickSelectionRectanglePrivate::m_bottomRightHandleDelegate'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtQml import QQmlComponent
    if not isinstance(value, (QQmlComponent, NoneType)):
      raise TypeException(
          'm_bottomRightHandleDelegate', value, QQmlComponent, NoneType)
    #  writes the data member QQmlComponent *
    #      QQuickSelectionRectanglePrivate::m_bottomRightHandleDelegate
    self.uglySide.call(
        'ritual_set_31QQuickSelectionRectanglePrivate27m_bottomRightHandleD'
        'elegate',
        self._addressOf(value),
    )

  @m_selectable.SET
  def _setM_selectable(self, value: QQuickSelectable) -> None:
    """
    Writes Qt's data member 'QQuickSelectable *
    QQuickSelectionRectanglePrivate::m_selectable'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickSelectable
    if not isinstance(value, (QQuickSelectable, NoneType)):
      raise TypeException('m_selectable', value, QQuickSelectable, NoneType)
    #  writes the data member QQuickSelectable *
    #      QQuickSelectionRectanglePrivate::m_selectable
    self.uglySide.call(
        'ritual_set_31QQuickSelectionRectanglePrivate12m_selectable',
        self._addressOf(value, 'QQuickSelectable'),
    )

  @m_tapHandler.SET
  def _setM_tapHandler(self, value: QQuickTapHandler) -> None:
    """
    Writes Qt's data member 'QQuickTapHandler *
    QQuickSelectionRectanglePrivate::m_tapHandler'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickTapHandler
    if not isinstance(value, (QQuickTapHandler, NoneType)):
      raise TypeException('m_tapHandler', value, QQuickTapHandler, NoneType)
    #  writes the data member QQuickTapHandler *
    #      QQuickSelectionRectanglePrivate::m_tapHandler
    self.uglySide.call(
        'ritual_set_31QQuickSelectionRectanglePrivate12m_tapHandler',
        self._addressOf(value),
    )

  @m_dragHandler.SET
  def _setM_dragHandler(self, value: QQuickDragHandler) -> None:
    """
    Writes Qt's data member 'QQuickDragHandler *
    QQuickSelectionRectanglePrivate::m_dragHandler'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickDragHandler
    if not isinstance(value, (QQuickDragHandler, NoneType)):
      raise TypeException(
          'm_dragHandler', value, QQuickDragHandler, NoneType)
    #  writes the data member QQuickDragHandler *
    #      QQuickSelectionRectanglePrivate::m_dragHandler
    self.uglySide.call(
        'ritual_set_31QQuickSelectionRectanglePrivate13m_dragHandler',
        self._addressOf(value),
    )

  @m_scrollToPoint.SET
  def _setM_scrollToPoint(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF
    QQuickSelectionRectanglePrivate::m_scrollToPoint'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_scrollToPoint', value, QPointF)
    #  writes the data member QPointF
    #      QQuickSelectionRectanglePrivate::m_scrollToPoint
    self.uglySide.call(
        'ritual_set_31QQuickSelectionRectanglePrivate15m_scrollToPoint',
        self._valueOf(value, 'QPointF'),
    )

  @m_scrollSpeed.SET
  def _setM_scrollSpeed(self, value: QSizeF) -> None:
    """
    Writes Qt's data member 'QSizeF
    QQuickSelectionRectanglePrivate::m_scrollSpeed'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSizeF
    if not isinstance(value, QSizeF):
      raise TypeException('m_scrollSpeed', value, QSizeF)
    #  writes the data member QSizeF
    #      QQuickSelectionRectanglePrivate::m_scrollSpeed
    self.uglySide.call(
        'ritual_set_31QQuickSelectionRectanglePrivate13m_scrollSpeed',
        self._valueOf(value),
    )

  @m_selectionMode.SET
  def _setM_selectionMode(
      self,
      value: QQuickSelectionRectangle.SelectionMode,
  ) -> None:
    """
    Writes Qt's data member 'QQuickSelectionRectangle::SelectionMode
    QQuickSelectionRectanglePrivate::m_selectionMode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickSelectionRectangle.SelectionMode):
      raise TypeException(
          'm_selectionMode', value, QQuickSelectionRectangle.SelectionMode)
    #  writes the data member QQuickSelectionRectangle::SelectionMode
    #      QQuickSelectionRectanglePrivate::m_selectionMode
    self.uglySide.call(
        'ritual_set_31QQuickSelectionRectanglePrivate15m_selectionMode',
        value.value,
    )

  @m_effectiveSelectionMode.SET
  def _setM_effectiveSelectionMode(
      self,
      value: QQuickSelectionRectangle.SelectionMode,
  ) -> None:
    """
    Writes Qt's data member 'QQuickSelectionRectangle::SelectionMode
    QQuickSelectionRectanglePrivate::m_effectiveSelectionMode'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickSelectionRectangle.SelectionMode):
      raise TypeException(
          'm_effectiveSelectionMode', value, QQuickSelectionRectangle.SelectionMode)
    #  writes the data member QQuickSelectionRectangle::SelectionMode
    #      QQuickSelectionRectanglePrivate::m_effectiveSelectionMode
    self.uglySide.call(
        'ritual_set_31QQuickSelectionRectanglePrivate24m_effectiveSelection'
        'Mode',
        value.value,
    )

  @m_enabled.SET
  def _setM_enabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickSelectionRectanglePrivate::m_enabled'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_enabled', value, bool)
    #  writes the data member bool QQuickSelectionRectanglePrivate::m_enabled
    self.uglySide.call(
        'ritual_set_31QQuickSelectionRectanglePrivate9m_enabled', value,
    )

  @m_active.SET
  def _setM_active(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickSelectionRectanglePrivate::m_active'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_active', value, bool)
    #  writes the data member bool QQuickSelectionRectanglePrivate::m_active
    self.uglySide.call(
        'ritual_set_31QQuickSelectionRectanglePrivate8m_active', value,
    )

  @m_dragging.SET
  def _setM_dragging(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickSelectionRectanglePrivate::m_dragging'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_dragging', value, bool)
    #  writes the data member bool
    #      QQuickSelectionRectanglePrivate::m_dragging
    self.uglySide.call(
        'ritual_set_31QQuickSelectionRectanglePrivate10m_dragging', value,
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
    Notes what was given, for Qt's
    'QQuickSelectionRectanglePrivate::QQuickSelectionRectanglePrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickselectionrectangleprivate.html
    """
    #  QQuickSelectionRectanglePrivate::QQuickSelectionRectanglePrivate()
    self._noteCreation(
        QQuickSelectionRectanglePrivate, lambda: Rituals.callFrom(
            'QtQuickTemplates2',
            'ritual_ZN31QQuickSelectionRectanglePrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickSelectionRectangle]:
    """
    Calls Qt's 'QQuickSelectionRectangle
    *QQuickSelectionRectanglePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickselectionrectangleprivate.html#q_func

    Returns
    -------

    Optional[QQuickSelectionRectangle]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickSelectionRectangle *QQuickSelectionRectanglePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN31QQuickSelectionRectanglePrivate6q_funcEv',
    )
    return QQuickSelectionRectangle._cuteAt(address)

  @overload(bool)
  def updateDraggingState(self, isDragging: bool) -> None:
    """
    Calls Qt's 'void
    QQuickSelectionRectanglePrivate::updateDraggingState(bool isDragging)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickselectionrectangleprivate.html

    Parameters
    ----------

    isDragging : bool
      Passed on as it is.
    """
    #  void QQuickSelectionRectanglePrivate::updateDraggingState(bool
    #      isDragging)
    self.uglySide.call(
        'ritual_ZN31QQuickSelectionRectanglePrivate19updateDraggingStateEb',
        isDragging,
    )

  @overload(bool)
  def updateActiveState(self, isActive: bool) -> None:
    """
    Calls Qt's 'void QQuickSelectionRectanglePrivate::updateActiveState(bool
    isActive)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickselectionrectangleprivate.html

    Parameters
    ----------

    isActive : bool
      Passed on as it is.
    """
    #  void QQuickSelectionRectanglePrivate::updateActiveState(bool isActive)
    self.uglySide.call(
        'ritual_ZN31QQuickSelectionRectanglePrivate17updateActiveStateEb',
        isActive,
    )

  def updateHandles(self) -> None:
    """
    Calls Qt's 'void QQuickSelectionRectanglePrivate::updateHandles()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickselectionrectangleprivate.html#updateHandles
    """
    #  void QQuickSelectionRectanglePrivate::updateHandles()
    self.uglySide.call(
        'ritual_ZN31QQuickSelectionRectanglePrivate13updateHandlesEv',
    )

  def updateSelectionMode(self) -> None:
    """
    Calls Qt's 'void QQuickSelectionRectanglePrivate::updateSelectionMode()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickselectionrectangleprivate.html
    """
    #  void QQuickSelectionRectanglePrivate::updateSelectionMode()
    self.uglySide.call(
        'ritual_ZN31QQuickSelectionRectanglePrivate19updateSelectionModeEv',
    )

  def connectToTarget(self) -> None:
    """
    Calls Qt's 'void QQuickSelectionRectanglePrivate::connectToTarget()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickselectionrectangleprivate.html
    """
    #  void QQuickSelectionRectanglePrivate::connectToTarget()
    self.uglySide.call(
        'ritual_ZN31QQuickSelectionRectanglePrivate15connectToTargetEv',
    )

  @overload(QPointF)
  def scrollTowardsPos(self, pos: QPointF) -> None:
    """
    Calls Qt's 'void QQuickSelectionRectanglePrivate::scrollTowardsPos(const
    QPointF &pos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickselectionrectangleprivate.html

    Parameters
    ----------

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QQuickSelectionRectanglePrivate::scrollTowardsPos(const QPointF
    #      &pos)
    self.uglySide.call(
        'ritual_ZN31QQuickSelectionRectanglePrivate16scrollTowardsPosERK7QP'
        'ointF',
        self._valueOf(pos, 'QPointF'),
    )

  @overload(QPointF)
  def handleUnderPos(self, pos: QPointF) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem
    *QQuickSelectionRectanglePrivate::handleUnderPos(const QPointF &pos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickselectionrectangleprivate.html

    Parameters
    ----------

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem *QQuickSelectionRectanglePrivate::handleUnderPos(const
    #      QPointF &pos)
    address = self.uglySide.call(
        'ritual_ZN31QQuickSelectionRectanglePrivate14handleUnderPosERK7QPoi'
        'ntF',
        self._valueOf(pos, 'QPointF'),
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  @overload(QQmlComponent, Qt.Corner)
  @overload(NoneType, Qt.Corner)
  def createHandle(
      self,
      delegate: Optional[QQmlComponent],
      corner: Qt.Corner,
  ) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem
    *QQuickSelectionRectanglePrivate::createHandle(QQmlComponent *delegate,
    Qt::Corner corner)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickselectionrectangleprivate.html#createHandle

    Parameters
    ----------

    delegate : Optional[QQmlComponent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    corner : Qt.Corner
      Passed on as its number.

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem
    #      *QQuickSelectionRectanglePrivate::createHandle(QQmlComponent
    #      *delegate, Qt::Corner corner)
    address = self.uglySide.call(
        'ritual_ZN31QQuickSelectionRectanglePrivate12createHandleEP13QQmlCo'
        'mponentN2Qt6CornerE',
        self._addressOf(delegate), corner.value,
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)
