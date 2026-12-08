"""
QQuickSwipeDelegatePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickswipedelegate_p_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickSwipeDelegatePrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QQuickItemDelegatePrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPointF
  from ..QtGui import QMouseEvent, QPalette
  from ..QtQuick import QQuickItem
  from . import QQuickSwipeDelegate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMouseEvent = WAIT['QMouseEvent']
  QPointF = WAIT['QPointF']
  QQuickItem = WAIT['QQuickItem']
  QQuickSwipeDelegate = WAIT['QQuickSwipeDelegate']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickSwipeDelegatePrivate(QQuickItemDelegatePrivate):
  """
  The cute side of Qt's QQuickSwipeDelegatePrivate: a plain Python object
  standing in front of one C++ QQuickSwipeDelegatePrivate.

  It is built on the cute 'QQuickItemDelegatePrivate', as Qt's
  QQuickSwipeDelegatePrivate is built on Qt's QQuickItemDelegatePrivate, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickSwipeDelegatePrivate that has a ritual and
  that Python can call so far, 10 names in all: 'q_func',
  'handleMousePressEvent', 'handleMouseMoveEvent', 'handleMouseReleaseEvent',
  'forwardMouseEvent', 'attachedObjectsSetPressed', 'getPressedItem',
  'resizeContent', 'resizeBackground', 'defaultPalette'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickSwipeDelegatePrivate that Python can read are attributes, 1 in all:
  'pressedItem'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickSwipeDelegate *QQuickSwipeDelegatePrivate::q_func()
    const': takes in Python what 'QQuickSwipeDelegate
    *QQuickSwipeDelegatePrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QQuickSwipeDelegatePrivate is created at the first use, not by
    'QQuickSwipeDelegatePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickSwipeDelegatePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickSwipeDelegatePrivate'

  #  What C++ makes a QQuickSwipeDelegatePrivate of, unasked, where a
  #  QQuickSwipeDelegatePrivate is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QQuickSwipeDelegatePrivate is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QQuickSwipeDelegate',)

  #  A C++ QQuickSwipeDelegatePrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickSwipeDelegatePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickSwipeDelegatePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  pressedItem = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @pressedItem.GET
  def _getPressedItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem *
    QQuickSwipeDelegatePrivate::pressedItem'.
    """
    #  reads the data member QQuickItem *
    #      QQuickSwipeDelegatePrivate::pressedItem
    address = self.uglySide.call(
        'ritual_get_26QQuickSwipeDelegatePrivate11pressedItem',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  @overload(QQuickItem, QMouseEvent)
  @overload(QQuickItem, NoneType)
  @overload(NoneType, QMouseEvent)
  @overload(NoneType, NoneType)
  def getPressedItem(
      self,
      childItem: Optional[QQuickItem],
      event: Optional[QMouseEvent],
  ) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem
    *QQuickSwipeDelegatePrivate::getPressedItem(QQuickItem *childItem,
    QMouseEvent *event) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickswipedelegateprivate.html#getPressedItem

    Parameters
    ----------

    childItem : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem *QQuickSwipeDelegatePrivate::getPressedItem(QQuickItem
    #      *childItem, QMouseEvent *event) const
    address = self.uglySide.call(
        'ritual_ZNK26QQuickSwipeDelegatePrivate14getPressedItemEP10QQuickIt'
        'emP11QMouseEvent',
        self._addressOf(childItem), self._addressOf(event),
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  def defaultPalette(self) -> QPalette:
    """
    Calls Qt's 'QPalette QQuickSwipeDelegatePrivate::defaultPalette() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickswipedelegateprivate.html#defaultPalette

    Returns
    -------

    QPalette
      A new cute QPalette around the copy Qt gave back. Python owns it.
    """
    #  QPalette QQuickSwipeDelegatePrivate::defaultPalette() const
    ritual = 'ritual_ZNK26QQuickSwipeDelegatePrivate14defaultPaletteEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK26QQuickSwipeDelegatePrivate14defaultPaletteEv'
    address = self.uglySide.call(ritual)
    from ..QtGui import QPalette
    return QPalette._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @pressedItem.SET
  def _setPressedItem(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem *
    QQuickSwipeDelegatePrivate::pressedItem'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('pressedItem', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem *
    #      QQuickSwipeDelegatePrivate::pressedItem
    self.uglySide.call(
        'ritual_set_26QQuickSwipeDelegatePrivate11pressedItem',
        self._addressOf(value),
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

  @overload(QQuickSwipeDelegate)
  @overload(NoneType)
  def __init__(self, control: Optional[QQuickSwipeDelegate]) -> None:
    """
    Notes what was given, for Qt's
    'QQuickSwipeDelegatePrivate::QQuickSwipeDelegatePrivate(
    QQuickSwipeDelegate *control)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickswipedelegateprivate.html

    Parameters
    ----------

    control : Optional[QQuickSwipeDelegate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQuickSwipeDelegatePrivate::QQuickSwipeDelegatePrivate(
    #      QQuickSwipeDelegate *control)
    self._noteCreation(QQuickSwipeDelegatePrivate, lambda: Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN26QQuickSwipeDelegatePrivateC1EP19QQuickSwipeDelegate',
        self._addressOf(control),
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

  def q_func(self) -> Optional[QQuickSwipeDelegate]:
    """
    Calls Qt's 'QQuickSwipeDelegate *QQuickSwipeDelegatePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickswipedelegateprivate.html#q_func

    Returns
    -------

    Optional[QQuickSwipeDelegate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickSwipeDelegate *QQuickSwipeDelegatePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN26QQuickSwipeDelegatePrivate6q_funcEv',
    )
    from . import QQuickSwipeDelegate
    return QQuickSwipeDelegate._cuteAt(address)

  @overload(QQuickItem, QMouseEvent)
  @overload(QQuickItem, NoneType)
  @overload(NoneType, QMouseEvent)
  @overload(NoneType, NoneType)
  def handleMousePressEvent(
      self,
      item: Optional[QQuickItem],
      event: Optional[QMouseEvent],
  ) -> bool:
    """
    Calls Qt's 'bool
    QQuickSwipeDelegatePrivate::handleMousePressEvent(QQuickItem *item,
    QMouseEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickswipedelegateprivate.html

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickSwipeDelegatePrivate::handleMousePressEvent(QQuickItem
    #      *item, QMouseEvent *event)
    return self.uglySide.call(
        'ritual_ZN26QQuickSwipeDelegatePrivate21handleMousePressEventEP10QQ'
        'uickItemP11QMouseEvent',
        self._addressOf(item), self._addressOf(event),
    )

  @overload(QQuickItem, QMouseEvent)
  @overload(QQuickItem, NoneType)
  @overload(NoneType, QMouseEvent)
  @overload(NoneType, NoneType)
  def handleMouseMoveEvent(
      self,
      item: Optional[QQuickItem],
      event: Optional[QMouseEvent],
  ) -> bool:
    """
    Calls Qt's 'bool
    QQuickSwipeDelegatePrivate::handleMouseMoveEvent(QQuickItem *item,
    QMouseEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickswipedelegateprivate.html

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickSwipeDelegatePrivate::handleMouseMoveEvent(QQuickItem
    #      *item, QMouseEvent *event)
    return self.uglySide.call(
        'ritual_ZN26QQuickSwipeDelegatePrivate20handleMouseMoveEventEP10QQu'
        'ickItemP11QMouseEvent',
        self._addressOf(item), self._addressOf(event),
    )

  @overload(QQuickItem, QMouseEvent)
  @overload(QQuickItem, NoneType)
  @overload(NoneType, QMouseEvent)
  @overload(NoneType, NoneType)
  def handleMouseReleaseEvent(
      self,
      item: Optional[QQuickItem],
      event: Optional[QMouseEvent],
  ) -> bool:
    """
    Calls Qt's 'bool
    QQuickSwipeDelegatePrivate::handleMouseReleaseEvent(QQuickItem *item,
    QMouseEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickswipedelegateprivate.html

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickSwipeDelegatePrivate::handleMouseReleaseEvent(QQuickItem
    #      *item, QMouseEvent *event)
    return self.uglySide.call(
        'ritual_ZN26QQuickSwipeDelegatePrivate23handleMouseReleaseEventEP10'
        'QQuickItemP11QMouseEvent',
        self._addressOf(item), self._addressOf(event),
    )

  @overload(QMouseEvent, QQuickItem, QPointF)
  @overload(QMouseEvent, NoneType, QPointF)
  @overload(NoneType, QQuickItem, QPointF)
  @overload(NoneType, NoneType, QPointF)
  def forwardMouseEvent(
      self,
      event: Optional[QMouseEvent],
      destination: Optional[QQuickItem],
      localPos: QPointF,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickSwipeDelegatePrivate::forwardMouseEvent(QMouseEvent *event,
    QQuickItem *destination, QPointF localPos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickswipedelegateprivate.html#forwardMouseEvent

    Parameters
    ----------

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    destination : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    localPos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QQuickSwipeDelegatePrivate::forwardMouseEvent(QMouseEvent *event,
    #      QQuickItem *destination, QPointF localPos)
    self.uglySide.call(
        'ritual_ZN26QQuickSwipeDelegatePrivate17forwardMouseEventEP11QMouse'
        'EventP10QQuickItem7QPointF',
        self._addressOf(event), self._addressOf(destination),
        self._valueOf(localPos, 'QPointF'),
    )

  @overload(QQuickItem, QPointF, bool)
  @overload(NoneType, QPointF, bool)
  @overload(QQuickItem, QPointF, bool, bool)
  @overload(NoneType, QPointF, bool, bool)
  def attachedObjectsSetPressed(
      self,
      item: Optional[QQuickItem],
      scenePos: QPointF,
      pressed: bool,
      cancel: bool = False,
  ) -> bool:
    """
    Calls Qt's 'bool
    QQuickSwipeDelegatePrivate::attachedObjectsSetPressed(QQuickItem *item,
    QPointF scenePos, bool pressed, bool cancel)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickswipedelegateprivate.html

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    scenePos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    pressed : bool
      Passed on as it is.

    cancel : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  bool QQuickSwipeDelegatePrivate::attachedObjectsSetPressed(QQuickItem
    #      *item, QPointF scenePos, bool pressed, bool cancel)
    return self.uglySide.call(
        'ritual_ZN26QQuickSwipeDelegatePrivate25attachedObjectsSetPressedEP'
        '10QQuickItem7QPointFbb',
        self._addressOf(item), self._valueOf(scenePos, 'QPointF'), pressed,
        cancel,
    )

  def resizeContent(self) -> None:
    """
    Calls Qt's 'void QQuickSwipeDelegatePrivate::resizeContent()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickswipedelegateprivate.html#resizeContent
    """
    #  void QQuickSwipeDelegatePrivate::resizeContent()
    ritual = 'ritual_ZN26QQuickSwipeDelegatePrivate13resizeContentEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN26QQuickSwipeDelegatePrivate13resizeContentEv'
    self.uglySide.call(ritual)

  def resizeBackground(self) -> None:
    """
    Calls Qt's 'void QQuickSwipeDelegatePrivate::resizeBackground()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickswipedelegateprivate.html#resizeBackground
    """
    #  void QQuickSwipeDelegatePrivate::resizeBackground()
    ritual = 'ritual_ZN26QQuickSwipeDelegatePrivate16resizeBackgroundEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN26QQuickSwipeDelegatePrivate16resizeBackgroundEv')
    self.uglySide.call(ritual)
