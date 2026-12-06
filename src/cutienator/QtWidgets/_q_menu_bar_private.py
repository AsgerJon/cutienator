"""
QMenuBarPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qmenubar_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QMenuBarPrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..QtGui import QAction
from . import QWidgetPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPoint, QRect
  from ..QtGui import QPlatformMenu
  from . import QMenuBar
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPlatformMenu = WAIT['QPlatformMenu']
  QPoint = WAIT['QPoint']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QMenuBarPrivate(QWidgetPrivate):
  """
  The cute side of Qt's QMenuBarPrivate: a plain Python object standing in
  front of one C++ QMenuBarPrivate.

  It is built on the cute 'QWidgetPrivate', as Qt's QMenuBarPrivate is built
  on Qt's QWidgetPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QMenuBarPrivate that has a ritual and that Python
  can call so far, 24 names in all: 'q_func', 'init', 'getNextAction',
  'calcActionRects', 'actionRect', 'updateGeometries',
  'mouseRelaseEventFromQMenu', 'actionAt', 'setCurrentAction', 'popupAction',
  'focusFirstAction', 'setKeyboardMode', 'activateAction',
  '_q_actionTriggered', '_q_actionHovered', '_q_internalShortcutActivated',
  '_q_updateLayout', 'isVisible', 'menuRect', 'handleReparent',
  'getPlatformMenu', 'findInsertionPlatformMenu', 'copyActionToPlatformMenu',
  'indexOf'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's QMenuBarPrivate that Python can read are attributes, 20 in
  all: 'itemsDirty', 'shortcutIndexMap', 'actionRects', 'hoverAction',
  'currentAction', 'mouseDown', 'closePopupMode', 'defaultPopDown',
  'popupState', 'activeMenu', 'keyboardState', 'altPressed',
  'keyboardFocusWidget', 'leftWidget', 'rightWidget', 'extension',
  'doChildEffects', 'hiddenActions', 'defaultAction', 'platformMenuBar'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QMenuBar *QMenuBarPrivate::q_func() const': takes in Python
    what 'QMenuBar *QMenuBarPrivate::q_func()' takes.
  - Qt's 'QMenuBarPrivate::~QMenuBarPrivate()': the destructor: Python never
    removes a C++ QMenuBarPrivate.
  - Qt's 'writes the data member QPointer<QAction>
    QMenuBarPrivate::hoverAction': a data member of a type Python has no way
    to hand over yet.
  - Qt's 'writes the data member QPointer<QAction>
    QMenuBarPrivate::currentAction': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member QPointer<QMenu>
    QMenuBarPrivate::activeMenu': a data member of a type Python has no way
    to hand over yet.
  - Qt's 'writes the data member QPointer<QWidget>
    QMenuBarPrivate::keyboardFocusWidget': a data member of a type Python has
    no way to hand over yet.
  - Qt's 'writes the data member QPointer<QWidget>
    QMenuBarPrivate::leftWidget': a data member of a type Python has no way
    to hand over yet.
  - Qt's 'writes the data member QPointer<QWidget>
    QMenuBarPrivate::rightWidget': a data member of a type Python has no way
    to hand over yet.
  - Qt's 'writes the data member QMenuBarExtension *
    QMenuBarPrivate::extension': a data member of a type Python has no way to
    hand over yet.
  - Qt's 'writes the data member QPointer<QAction>
    QMenuBarPrivate::defaultAction': a data member of a type Python has no
    way to hand over yet.

  What to expect
  --------------

  - The C++ QMenuBarPrivate is created at the first use, not by
    'QMenuBarPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QMenuBarPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMenuBarPrivate'

  #  A C++ QMenuBarPrivate Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QMenuBarPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMenuBarPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  itemsDirty = Field()
  shortcutIndexMap = Field()
  actionRects = Field()
  hoverAction = Field()
  currentAction = Field()
  mouseDown = Field()
  closePopupMode = Field()
  defaultPopDown = Field()
  popupState = Field()
  activeMenu = Field()
  keyboardState = Field()
  altPressed = Field()
  keyboardFocusWidget = Field()
  leftWidget = Field()
  rightWidget = Field()
  extension = Field()
  doChildEffects = Field()
  hiddenActions = Field()
  defaultAction = Field()
  platformMenuBar = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @itemsDirty.GET
  def _getItemsDirty(self) -> int:
    """
    Reads Qt's data member 'uint QMenuBarPrivate::itemsDirty'.
    """
    #  reads the data member uint QMenuBarPrivate::itemsDirty
    return self.uglySide.call('ritual_get_15QMenuBarPrivate10itemsDirty')

  @shortcutIndexMap.GET
  def _getShortcutIndexMap(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int> QMenuBarPrivate::shortcutIndexMap' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QMenuBarPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<int> QMenuBarPrivate::shortcutIndexMap
    address = self.uglySide.call(
        'ritual_get_15QMenuBarPrivate16shortcutIndexMap',
    )
    return QList[int]._cuteInside(address, self)

  @actionRects.GET
  def _getActionRects(self) -> QList[QRect]:
    """
    Reads Qt's data member 'QList<QRect> QMenuBarPrivate::actionRects' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QMenuBarPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<QRect> QMenuBarPrivate::actionRects
    address = self.uglySide.call('ritual_get_15QMenuBarPrivate11actionRects')
    from ..QtCore import QRect
    return QList[QRect]._cuteInside(address, self)

  @hoverAction.GET
  def _getHoverAction(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QPointer<QAction> QMenuBarPrivate::hoverAction'.
    """
    #  reads the data member QPointer<QAction> QMenuBarPrivate::hoverAction
    address = self.uglySide.call('ritual_get_15QMenuBarPrivate11hoverAction')
    return QAction._cuteAt(address)

  @currentAction.GET
  def _getCurrentAction(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QPointer<QAction>
    QMenuBarPrivate::currentAction'.
    """
    #  reads the data member QPointer<QAction> QMenuBarPrivate::currentAction
    address = self.uglySide.call(
        'ritual_get_15QMenuBarPrivate13currentAction',
    )
    return QAction._cuteAt(address)

  @mouseDown.GET
  def _getMouseDown(self) -> int:
    """
    Reads Qt's data member 'uint QMenuBarPrivate::mouseDown'.
    """
    #  reads the data member uint QMenuBarPrivate::mouseDown
    return self.uglySide.call('ritual_get_15QMenuBarPrivate9mouseDown')

  @closePopupMode.GET
  def _getClosePopupMode(self) -> int:
    """
    Reads Qt's data member 'uint QMenuBarPrivate::closePopupMode'.
    """
    #  reads the data member uint QMenuBarPrivate::closePopupMode
    return self.uglySide.call('ritual_get_15QMenuBarPrivate14closePopupMode')

  @defaultPopDown.GET
  def _getDefaultPopDown(self) -> int:
    """
    Reads Qt's data member 'uint QMenuBarPrivate::defaultPopDown'.
    """
    #  reads the data member uint QMenuBarPrivate::defaultPopDown
    return self.uglySide.call('ritual_get_15QMenuBarPrivate14defaultPopDown')

  @popupState.GET
  def _getPopupState(self) -> int:
    """
    Reads Qt's data member 'uint QMenuBarPrivate::popupState'.
    """
    #  reads the data member uint QMenuBarPrivate::popupState
    return self.uglySide.call('ritual_get_15QMenuBarPrivate10popupState')

  @activeMenu.GET
  def _getActiveMenu(self) -> Optional[QMenu]:
    """
    Reads Qt's data member 'QPointer<QMenu> QMenuBarPrivate::activeMenu'.
    """
    #  reads the data member QPointer<QMenu> QMenuBarPrivate::activeMenu
    address = self.uglySide.call('ritual_get_15QMenuBarPrivate10activeMenu')
    from . import QMenu
    return QMenu._cuteAt(address)

  @keyboardState.GET
  def _getKeyboardState(self) -> int:
    """
    Reads Qt's data member 'uint QMenuBarPrivate::keyboardState'.
    """
    #  reads the data member uint QMenuBarPrivate::keyboardState
    return self.uglySide.call('ritual_get_15QMenuBarPrivate13keyboardState')

  @altPressed.GET
  def _getAltPressed(self) -> int:
    """
    Reads Qt's data member 'uint QMenuBarPrivate::altPressed'.
    """
    #  reads the data member uint QMenuBarPrivate::altPressed
    return self.uglySide.call('ritual_get_15QMenuBarPrivate10altPressed')

  @keyboardFocusWidget.GET
  def _getKeyboardFocusWidget(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QPointer<QWidget>
    QMenuBarPrivate::keyboardFocusWidget'.
    """
    #  reads the data member QPointer<QWidget>
    #      QMenuBarPrivate::keyboardFocusWidget
    address = self.uglySide.call(
        'ritual_get_15QMenuBarPrivate19keyboardFocusWidget',
    )
    from . import QWidget
    return QWidget._cuteAt(address)

  @leftWidget.GET
  def _getLeftWidget(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QPointer<QWidget> QMenuBarPrivate::leftWidget'.
    """
    #  reads the data member QPointer<QWidget> QMenuBarPrivate::leftWidget
    address = self.uglySide.call('ritual_get_15QMenuBarPrivate10leftWidget')
    from . import QWidget
    return QWidget._cuteAt(address)

  @rightWidget.GET
  def _getRightWidget(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QPointer<QWidget> QMenuBarPrivate::rightWidget'.
    """
    #  reads the data member QPointer<QWidget> QMenuBarPrivate::rightWidget
    address = self.uglySide.call('ritual_get_15QMenuBarPrivate11rightWidget')
    from . import QWidget
    return QWidget._cuteAt(address)

  @extension.GET
  def _getExtension(self) -> Optional[int]:
    """
    Reads Qt's data member 'QMenuBarExtension * QMenuBarPrivate::extension'.
    """
    #  reads the data member QMenuBarExtension * QMenuBarPrivate::extension
    return self.uglySide.call('ritual_get_15QMenuBarPrivate9extension')

  @doChildEffects.GET
  def _getDoChildEffects(self) -> bool:
    """
    Reads Qt's data member 'bool QMenuBarPrivate::doChildEffects'.
    """
    #  reads the data member bool QMenuBarPrivate::doChildEffects
    return self.uglySide.call('ritual_get_15QMenuBarPrivate14doChildEffects')

  @hiddenActions.GET
  def _getHiddenActions(self) -> QList[QAction]:
    """
    Reads Qt's data member 'QList<QAction *> QMenuBarPrivate::hiddenActions'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QMenuBarPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<QAction *> QMenuBarPrivate::hiddenActions
    address = self.uglySide.call(
        'ritual_get_15QMenuBarPrivate13hiddenActions',
    )
    return QList[QAction]._cuteInside(address, self)

  @defaultAction.GET
  def _getDefaultAction(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QPointer<QAction>
    QMenuBarPrivate::defaultAction'.
    """
    #  reads the data member QPointer<QAction> QMenuBarPrivate::defaultAction
    address = self.uglySide.call(
        'ritual_get_15QMenuBarPrivate13defaultAction',
    )
    return QAction._cuteAt(address)

  @platformMenuBar.GET
  def _getPlatformMenuBar(self) -> Optional[QPlatformMenuBar]:
    """
    Reads Qt's data member 'QPlatformMenuBar *
    QMenuBarPrivate::platformMenuBar'.
    """
    #  reads the data member QPlatformMenuBar *
    #      QMenuBarPrivate::platformMenuBar
    address = self.uglySide.call(
        'ritual_get_15QMenuBarPrivate15platformMenuBar',
    )
    from ..QtGui import QPlatformMenuBar
    return QPlatformMenuBar._cuteAt(address)

  @overload(int, int)
  def getNextAction(self, start: int, increment: int) -> Optional[QAction]:
    """
    Calls Qt's 'QAction *QMenuBarPrivate::getNextAction(const qsizetype
    start, const qsizetype increment) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmenubarprivate.html#getNextAction

    Parameters
    ----------

    start : int
      Passed on as it is.

    increment : int
      Passed on as it is.

    Returns
    -------

    Optional[QAction]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAction *QMenuBarPrivate::getNextAction(const qsizetype start, const
    #      qsizetype increment) const
    address = self.uglySide.call(
        'ritual_ZNK15QMenuBarPrivate13getNextActionExx', start, increment,
    )
    return QAction._cuteAt(address)

  @overload(QAction)
  @overload(NoneType)
  def actionRect(self, act: Optional[QAction]) -> QRect:
    """
    Calls Qt's 'QRect QMenuBarPrivate::actionRect(QAction *a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmenubarprivate.html#actionRect

    Parameters
    ----------

    act : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QMenuBarPrivate::actionRect(QAction *a0) const
    address = self.uglySide.call(
        'ritual_ZNK15QMenuBarPrivate10actionRectEP7QAction',
        self._addressOf(act),
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(QPoint)
  def actionAt(self, p: QPoint) -> Optional[QAction]:
    """
    Calls Qt's 'QAction *QMenuBarPrivate::actionAt(QPoint p) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmenubarprivate.html#actionAt

    Parameters
    ----------

    p : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    Returns
    -------

    Optional[QAction]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAction *QMenuBarPrivate::actionAt(QPoint p) const
    address = self.uglySide.call(
        'ritual_ZNK15QMenuBarPrivate8actionAtE6QPoint', self._valueOf(p),
    )
    return QAction._cuteAt(address)

  @overload(bool)
  def menuRect(self, extVisible: bool) -> QRect:
    """
    Calls Qt's 'QRect QMenuBarPrivate::menuRect(bool a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmenubarprivate.html#menuRect

    Parameters
    ----------

    extVisible : bool
      Passed on as it is.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QMenuBarPrivate::menuRect(bool a0) const
    address = self.uglySide.call(
        'ritual_ZNK15QMenuBarPrivate8menuRectEb', extVisible,
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(QAction)
  @overload(NoneType)
  def indexOf(self, act: Optional[QAction]) -> int:
    """
    Calls Qt's 'int QMenuBarPrivate::indexOf(QAction *act) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmenubarprivate.html#indexOf

    Parameters
    ----------

    act : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  int QMenuBarPrivate::indexOf(QAction *act) const
    return self.uglySide.call(
        'ritual_ZNK15QMenuBarPrivate7indexOfEP7QAction',
        self._addressOf(act),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @itemsDirty.SET
  def _setItemsDirty(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QMenuBarPrivate::itemsDirty'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('itemsDirty', value, int)
    #  writes the data member uint QMenuBarPrivate::itemsDirty
    self.uglySide.call('ritual_set_15QMenuBarPrivate10itemsDirty', value)

  @shortcutIndexMap.SET
  def _setShortcutIndexMap(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int> QMenuBarPrivate::shortcutIndexMap'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('shortcutIndexMap', value, QList[int])
    #  writes the data member QList<int> QMenuBarPrivate::shortcutIndexMap
    self.uglySide.call(
        'ritual_set_15QMenuBarPrivate16shortcutIndexMap',
        self._valueOf(value),
    )

  @actionRects.SET
  def _setActionRects(self, value: QList[QRect]) -> None:
    """
    Writes Qt's data member 'QList<QRect> QMenuBarPrivate::actionRects'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if isinstance(value, (list, tuple)):
      value = QList[QRect](value)
    if not isinstance(value, QList[QRect]):
      raise TypeException('actionRects', value, QList[QRect])
    #  writes the data member QList<QRect> QMenuBarPrivate::actionRects
    self.uglySide.call(
        'ritual_set_15QMenuBarPrivate11actionRects', self._valueOf(value),
    )

  @mouseDown.SET
  def _setMouseDown(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QMenuBarPrivate::mouseDown'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('mouseDown', value, int)
    #  writes the data member uint QMenuBarPrivate::mouseDown
    self.uglySide.call('ritual_set_15QMenuBarPrivate9mouseDown', value)

  @closePopupMode.SET
  def _setClosePopupMode(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QMenuBarPrivate::closePopupMode'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('closePopupMode', value, int)
    #  writes the data member uint QMenuBarPrivate::closePopupMode
    self.uglySide.call('ritual_set_15QMenuBarPrivate14closePopupMode', value)

  @defaultPopDown.SET
  def _setDefaultPopDown(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QMenuBarPrivate::defaultPopDown'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('defaultPopDown', value, int)
    #  writes the data member uint QMenuBarPrivate::defaultPopDown
    self.uglySide.call('ritual_set_15QMenuBarPrivate14defaultPopDown', value)

  @popupState.SET
  def _setPopupState(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QMenuBarPrivate::popupState'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('popupState', value, int)
    #  writes the data member uint QMenuBarPrivate::popupState
    self.uglySide.call('ritual_set_15QMenuBarPrivate10popupState', value)

  @keyboardState.SET
  def _setKeyboardState(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QMenuBarPrivate::keyboardState'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('keyboardState', value, int)
    #  writes the data member uint QMenuBarPrivate::keyboardState
    self.uglySide.call('ritual_set_15QMenuBarPrivate13keyboardState', value)

  @altPressed.SET
  def _setAltPressed(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QMenuBarPrivate::altPressed'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('altPressed', value, int)
    #  writes the data member uint QMenuBarPrivate::altPressed
    self.uglySide.call('ritual_set_15QMenuBarPrivate10altPressed', value)

  @doChildEffects.SET
  def _setDoChildEffects(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMenuBarPrivate::doChildEffects'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('doChildEffects', value, bool)
    #  writes the data member bool QMenuBarPrivate::doChildEffects
    self.uglySide.call('ritual_set_15QMenuBarPrivate14doChildEffects', value)

  @hiddenActions.SET
  def _setHiddenActions(self, value: QList[QAction]) -> None:
    """
    Writes Qt's data member 'QList<QAction *>
    QMenuBarPrivate::hiddenActions'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QAction](value)
    if not isinstance(value, QList[QAction]):
      raise TypeException('hiddenActions', value, QList[QAction])
    #  writes the data member QList<QAction *> QMenuBarPrivate::hiddenActions
    self.uglySide.call(
        'ritual_set_15QMenuBarPrivate13hiddenActions', self._valueOf(value),
    )

  @platformMenuBar.SET
  def _setPlatformMenuBar(self, value: QPlatformMenuBar) -> None:
    """
    Writes Qt's data member 'QPlatformMenuBar *
    QMenuBarPrivate::platformMenuBar'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QPlatformMenuBar
    if not isinstance(value, (QPlatformMenuBar, NoneType)):
      raise TypeException(
          'platformMenuBar', value, QPlatformMenuBar, NoneType)
    #  writes the data member QPlatformMenuBar *
    #      QMenuBarPrivate::platformMenuBar
    self.uglySide.call(
        'ritual_set_15QMenuBarPrivate15platformMenuBar',
        self._addressOf(value),
    )

  @overload(QAction)
  @overload(NoneType)
  @overload(QAction, bool)
  @overload(NoneType, bool)
  @overload(QAction, bool, bool)
  @overload(NoneType, bool, bool)
  def setCurrentAction(
      self,
      action: Optional[QAction],
      popup: bool = False,
      activateFirst: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QMenuBarPrivate::setCurrentAction(QAction *a0, bool a1,
    bool a2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmenubarprivate.html#setCurrentAction

    Parameters
    ----------

    action : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    popup : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    activateFirst : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QMenuBarPrivate::setCurrentAction(QAction *a0, bool a1, bool a2)
    self.uglySide.call(
        'ritual_ZN15QMenuBarPrivate16setCurrentActionEP7QActionbb',
        self._addressOf(action), popup, activateFirst,
    )

  @overload(bool)
  def setKeyboardMode(self, b: bool) -> None:
    """
    Calls Qt's 'void QMenuBarPrivate::setKeyboardMode(bool a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmenubarprivate.html#setKeyboardMode

    Parameters
    ----------

    b : bool
      Passed on as it is.
    """
    #  void QMenuBarPrivate::setKeyboardMode(bool a0)
    self.uglySide.call('ritual_ZN15QMenuBarPrivate15setKeyboardModeEb', b)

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
    Notes what was given, for Qt's 'QMenuBarPrivate::QMenuBarPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmenubarprivate.html#QMenuBarPrivate
    """
    #  QMenuBarPrivate::QMenuBarPrivate()
    self._noteCreation(QMenuBarPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN15QMenuBarPrivateC1Ev',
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

  def q_func(self) -> Optional[QMenuBar]:
    """
    Calls Qt's 'QMenuBar *QMenuBarPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qmenubarprivate.html#q_func

    Returns
    -------

    Optional[QMenuBar]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QMenuBar *QMenuBarPrivate::q_func()
    address = self.uglySide.call('ritual_ZN15QMenuBarPrivate6q_funcEv')
    from . import QMenuBar
    return QMenuBar._cuteAt(address)

  def init(self) -> None:
    """
    Calls Qt's 'void QMenuBarPrivate::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qmenubarprivate.html#init
    """
    #  void QMenuBarPrivate::init()
    self.uglySide.call('ritual_ZN15QMenuBarPrivate4initEv')

  @overload(int, int)
  def calcActionRects(self, max_width: int, start: int) -> None:
    """
    Calls Qt's 'void QMenuBarPrivate::calcActionRects(int max_width, int
    start) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmenubarprivate.html#calcActionRects

    Parameters
    ----------

    max_width : int
      Passed on as it is.

    start : int
      Passed on as it is.
    """
    #  void QMenuBarPrivate::calcActionRects(int max_width, int start) const
    self.uglySide.call(
        'ritual_ZNK15QMenuBarPrivate15calcActionRectsEii', max_width, start,
    )

  def updateGeometries(self) -> None:
    """
    Calls Qt's 'void QMenuBarPrivate::updateGeometries()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmenubarprivate.html#updateGeometries
    """
    #  void QMenuBarPrivate::updateGeometries()
    self.uglySide.call('ritual_ZN15QMenuBarPrivate16updateGeometriesEv')

  def mouseRelaseEventFromQMenu(self) -> None:
    """
    Calls Qt's 'void QMenuBarPrivate::mouseRelaseEventFromQMenu()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmenubarprivate.html#mouseRelaseEventFromQMenu
    """
    #  void QMenuBarPrivate::mouseRelaseEventFromQMenu()
    self.uglySide.call(
        'ritual_ZN15QMenuBarPrivate25mouseRelaseEventFromQMenuEv',
    )

  @overload(QAction, bool)
  @overload(NoneType, bool)
  def popupAction(
      self,
      action: Optional[QAction],
      activateFirst: bool,
  ) -> None:
    """
    Calls Qt's 'void QMenuBarPrivate::popupAction(QAction *a0, bool a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qmenubarprivate.html#popupAction

    Parameters
    ----------

    action : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    activateFirst : bool
      Passed on as it is.
    """
    #  void QMenuBarPrivate::popupAction(QAction *a0, bool a1)
    self.uglySide.call(
        'ritual_ZN15QMenuBarPrivate11popupActionEP7QActionb',
        self._addressOf(action), activateFirst,
    )

  def focusFirstAction(self) -> None:
    """
    Calls Qt's 'void QMenuBarPrivate::focusFirstAction()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmenubarprivate.html#focusFirstAction
    """
    #  void QMenuBarPrivate::focusFirstAction()
    self.uglySide.call('ritual_ZN15QMenuBarPrivate16focusFirstActionEv')

  @overload(QAction, QAction.ActionEvent)
  @overload(NoneType, QAction.ActionEvent)
  def activateAction(
      self,
      action: Optional[QAction],
      action_e: QAction.ActionEvent,
  ) -> None:
    """
    Calls Qt's 'void QMenuBarPrivate::activateAction(QAction *a0,
    QAction::ActionEvent a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmenubarprivate.html#activateAction

    Parameters
    ----------

    action : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    action_e : QAction.ActionEvent
      Passed on as its number.
    """
    #  void QMenuBarPrivate::activateAction(QAction *a0, QAction::ActionEvent
    #      a1)
    self.uglySide.call(
        'ritual_ZN15QMenuBarPrivate14activateActionEP7QActionNS0_11ActionEv'
        'entE',
        self._addressOf(action), action_e.value,
    )

  def _q_actionTriggered(self) -> None:
    """
    Calls Qt's 'void QMenuBarPrivate::_q_actionTriggered()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmenubarprivate.html#_q_actionTriggered
    """
    #  void QMenuBarPrivate::_q_actionTriggered()
    self.uglySide.call('ritual_ZN15QMenuBarPrivate18_q_actionTriggeredEv')

  def _q_actionHovered(self) -> None:
    """
    Calls Qt's 'void QMenuBarPrivate::_q_actionHovered()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmenubarprivate.html#_q_actionHovered
    """
    #  void QMenuBarPrivate::_q_actionHovered()
    self.uglySide.call('ritual_ZN15QMenuBarPrivate16_q_actionHoveredEv')

  @overload(int)
  def _q_internalShortcutActivated(self, id: int) -> None:
    """
    Calls Qt's 'void QMenuBarPrivate::_q_internalShortcutActivated(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmenubarprivate.html#_q_internalShortcutActivated

    Parameters
    ----------

    id : int
      Passed on as it is.
    """
    #  void QMenuBarPrivate::_q_internalShortcutActivated(int a0)
    self.uglySide.call(
        'ritual_ZN15QMenuBarPrivate28_q_internalShortcutActivatedEi', id,
    )

  def _q_updateLayout(self) -> None:
    """
    Calls Qt's 'void QMenuBarPrivate::_q_updateLayout()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmenubarprivate.html#_q_updateLayout
    """
    #  void QMenuBarPrivate::_q_updateLayout()
    self.uglySide.call('ritual_ZN15QMenuBarPrivate15_q_updateLayoutEv')

  @overload(QAction)
  @overload(NoneType)
  def isVisible(self, action: Optional[QAction]) -> bool:
    """
    Calls Qt's 'bool QMenuBarPrivate::isVisible(QAction *action)'.

    Qt's own words: https://doc.qt.io/qt-6/qmenubarprivate.html#isVisible

    Parameters
    ----------

    action : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QMenuBarPrivate::isVisible(QAction *action)
    return self.uglySide.call(
        'ritual_ZN15QMenuBarPrivate9isVisibleEP7QAction',
        self._addressOf(action),
    )

  def handleReparent(self) -> None:
    """
    Calls Qt's 'void QMenuBarPrivate::handleReparent()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmenubarprivate.html#handleReparent
    """
    #  void QMenuBarPrivate::handleReparent()
    self.uglySide.call('ritual_ZN15QMenuBarPrivate14handleReparentEv')

  @overload(QAction)
  @overload(NoneType)
  def getPlatformMenu(
      self,
      action: Optional[QAction],
  ) -> Optional[QPlatformMenu]:
    """
    Calls Qt's 'QPlatformMenu *QMenuBarPrivate::getPlatformMenu(const QAction
    *action)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmenubarprivate.html#getPlatformMenu

    Parameters
    ----------

    action : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QPlatformMenu]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPlatformMenu *QMenuBarPrivate::getPlatformMenu(const QAction *action)
    address = self.uglySide.call(
        'ritual_ZN15QMenuBarPrivate15getPlatformMenuEPK7QAction',
        self._addressOf(action),
    )
    from ..QtGui import QPlatformMenu
    return QPlatformMenu._cuteAt(address)

  @overload(QAction)
  @overload(NoneType)
  def findInsertionPlatformMenu(
      self,
      action: Optional[QAction],
  ) -> Optional[QPlatformMenu]:
    """
    Calls Qt's 'QPlatformMenu
    *QMenuBarPrivate::findInsertionPlatformMenu(const QAction *action)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmenubarprivate.html#findInsertionPlatformMenu

    Parameters
    ----------

    action : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QPlatformMenu]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPlatformMenu *QMenuBarPrivate::findInsertionPlatformMenu(const
    #      QAction *action)
    address = self.uglySide.call(
        'ritual_ZN15QMenuBarPrivate25findInsertionPlatformMenuEPK7QAction',
        self._addressOf(action),
    )
    from ..QtGui import QPlatformMenu
    return QPlatformMenu._cuteAt(address)

  @overload(QAction, QPlatformMenu)
  @overload(QAction, NoneType)
  @overload(NoneType, QPlatformMenu)
  @overload(NoneType, NoneType)
  def copyActionToPlatformMenu(
      self,
      e: Optional[QAction],
      menu: Optional[QPlatformMenu],
  ) -> None:
    """
    Calls Qt's 'void QMenuBarPrivate::copyActionToPlatformMenu(const QAction
    *e, QPlatformMenu *menu)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmenubarprivate.html#copyActionToPlatformMenu

    Parameters
    ----------

    e : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    menu : Optional[QPlatformMenu]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMenuBarPrivate::copyActionToPlatformMenu(const QAction *e,
    #      QPlatformMenu *menu)
    self.uglySide.call(
        'ritual_ZN15QMenuBarPrivate24copyActionToPlatformMenuEPK7QActionP13'
        'QPlatformMenu',
        self._addressOf(e), self._addressOf(menu),
    )
