"""
QStyleHintsPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qstylehints_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QStyleHintsPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QAccessibilityHints, QPlatformTheme, QStyleHints
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPlatformTheme = WAIT['QPlatformTheme']
  QStyleHints = WAIT['QStyleHints']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QStyleHintsPrivate(QObjectPrivate):
  """
  The cute side of Qt's QStyleHintsPrivate: a plain Python object standing in
  front of one C++ QStyleHintsPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QStyleHintsPrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QStyleHintsPrivate that has a ritual and that Python
  can call so far, 6 names in all: 'q_func', 'colorScheme',
  'updateColorScheme', 'update', 'accessibilityHints', 'get'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QStyleHintsPrivate that Python can read are attributes, 17 in all:
  'm_mouseDoubleClickInterval', 'm_mousePressAndHoldInterval',
  'm_startDragDistance', 'm_startDragTime', 'm_keyboardInputInterval',
  'm_cursorFlashTime', 'm_tabFocusBehavior', 'm_uiEffects',
  'm_showShortcutsInContextMenus', 'm_contextMenuTrigger',
  'm_wheelScrollLines', 'm_mouseQuickSelectionThreshold',
  'm_mouseDoubleClickDistance', 'm_touchDoubleTapDistance',
  'm_toolTipWakeUpDelay', 'm_colorScheme', 'm_accessibilityHints'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QStyleHints *QStyleHintsPrivate::q_func() const': takes in
    Python what 'QStyleHints *QStyleHintsPrivate::q_func()' takes.
  - Qt's 'writes the data member std::chrono::milliseconds
    QStyleHintsPrivate::m_toolTipWakeUpDelay': a data member of a type Python
    has no way to hand over yet.

  What to expect
  --------------

  - The C++ QStyleHintsPrivate is created at the first use, not by
    'QStyleHintsPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QStyleHintsPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QStyleHints)
  @overload(NoneType)
  def get(q: Optional[QStyleHints]) -> Optional[QStyleHintsPrivate]:
    """
    Calls Qt's 'QStyleHintsPrivate *QStyleHintsPrivate::get(QStyleHints *q)'.

    Qt's own words: https://doc.qt.io/qt-6/qstylehintsprivate.html#get

    Parameters
    ----------

    q : Optional[QStyleHints]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QStyleHintsPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QStyleHintsPrivate *QStyleHintsPrivate::get(QStyleHints *q)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN18QStyleHintsPrivate3getEP11QStyleHints',
        CuteMixin._addressOf(q),
    )
    return QStyleHintsPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QStyleHintsPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QStyleHintsPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_mouseDoubleClickInterval = Field()
  m_mousePressAndHoldInterval = Field()
  m_startDragDistance = Field()
  m_startDragTime = Field()
  m_keyboardInputInterval = Field()
  m_cursorFlashTime = Field()
  m_tabFocusBehavior = Field()
  m_uiEffects = Field()
  m_showShortcutsInContextMenus = Field()
  m_contextMenuTrigger = Field()
  m_wheelScrollLines = Field()
  m_mouseQuickSelectionThreshold = Field()
  m_mouseDoubleClickDistance = Field()
  m_touchDoubleTapDistance = Field()
  m_toolTipWakeUpDelay = Field()
  m_colorScheme = Field()
  m_accessibilityHints = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_mouseDoubleClickInterval.GET
  def _getM_mouseDoubleClickInterval(self) -> int:
    """
    Reads Qt's data member 'int
    QStyleHintsPrivate::m_mouseDoubleClickInterval'.
    """
    #  reads the data member int
    #      QStyleHintsPrivate::m_mouseDoubleClickInterval
    return self.uglySide.call(
        'ritual_get_18QStyleHintsPrivate26m_mouseDoubleClickInterval',
    )

  @m_mousePressAndHoldInterval.GET
  def _getM_mousePressAndHoldInterval(self) -> int:
    """
    Reads Qt's data member 'int
    QStyleHintsPrivate::m_mousePressAndHoldInterval'.
    """
    #  reads the data member int
    #      QStyleHintsPrivate::m_mousePressAndHoldInterval
    return self.uglySide.call(
        'ritual_get_18QStyleHintsPrivate27m_mousePressAndHoldInterval',
    )

  @m_startDragDistance.GET
  def _getM_startDragDistance(self) -> int:
    """
    Reads Qt's data member 'int QStyleHintsPrivate::m_startDragDistance'.
    """
    #  reads the data member int QStyleHintsPrivate::m_startDragDistance
    return self.uglySide.call(
        'ritual_get_18QStyleHintsPrivate19m_startDragDistance',
    )

  @m_startDragTime.GET
  def _getM_startDragTime(self) -> int:
    """
    Reads Qt's data member 'int QStyleHintsPrivate::m_startDragTime'.
    """
    #  reads the data member int QStyleHintsPrivate::m_startDragTime
    return self.uglySide.call(
        'ritual_get_18QStyleHintsPrivate15m_startDragTime',
    )

  @m_keyboardInputInterval.GET
  def _getM_keyboardInputInterval(self) -> int:
    """
    Reads Qt's data member 'int QStyleHintsPrivate::m_keyboardInputInterval'.
    """
    #  reads the data member int QStyleHintsPrivate::m_keyboardInputInterval
    return self.uglySide.call(
        'ritual_get_18QStyleHintsPrivate23m_keyboardInputInterval',
    )

  @m_cursorFlashTime.GET
  def _getM_cursorFlashTime(self) -> int:
    """
    Reads Qt's data member 'int QStyleHintsPrivate::m_cursorFlashTime'.
    """
    #  reads the data member int QStyleHintsPrivate::m_cursorFlashTime
    return self.uglySide.call(
        'ritual_get_18QStyleHintsPrivate17m_cursorFlashTime',
    )

  @m_tabFocusBehavior.GET
  def _getM_tabFocusBehavior(self) -> int:
    """
    Reads Qt's data member 'int QStyleHintsPrivate::m_tabFocusBehavior'.
    """
    #  reads the data member int QStyleHintsPrivate::m_tabFocusBehavior
    return self.uglySide.call(
        'ritual_get_18QStyleHintsPrivate18m_tabFocusBehavior',
    )

  @m_uiEffects.GET
  def _getM_uiEffects(self) -> int:
    """
    Reads Qt's data member 'int QStyleHintsPrivate::m_uiEffects'.
    """
    #  reads the data member int QStyleHintsPrivate::m_uiEffects
    return self.uglySide.call('ritual_get_18QStyleHintsPrivate11m_uiEffects')

  @m_showShortcutsInContextMenus.GET
  def _getM_showShortcutsInContextMenus(self) -> int:
    """
    Reads Qt's data member 'int
    QStyleHintsPrivate::m_showShortcutsInContextMenus'.
    """
    #  reads the data member int
    #      QStyleHintsPrivate::m_showShortcutsInContextMenus
    return self.uglySide.call(
        'ritual_get_18QStyleHintsPrivate29m_showShortcutsInContextMenus',
    )

  @m_contextMenuTrigger.GET
  def _getM_contextMenuTrigger(self) -> int:
    """
    Reads Qt's data member 'int QStyleHintsPrivate::m_contextMenuTrigger'.
    """
    #  reads the data member int QStyleHintsPrivate::m_contextMenuTrigger
    return self.uglySide.call(
        'ritual_get_18QStyleHintsPrivate20m_contextMenuTrigger',
    )

  @m_wheelScrollLines.GET
  def _getM_wheelScrollLines(self) -> int:
    """
    Reads Qt's data member 'int QStyleHintsPrivate::m_wheelScrollLines'.
    """
    #  reads the data member int QStyleHintsPrivate::m_wheelScrollLines
    return self.uglySide.call(
        'ritual_get_18QStyleHintsPrivate18m_wheelScrollLines',
    )

  @m_mouseQuickSelectionThreshold.GET
  def _getM_mouseQuickSelectionThreshold(self) -> int:
    """
    Reads Qt's data member 'int
    QStyleHintsPrivate::m_mouseQuickSelectionThreshold'.
    """
    #  reads the data member int
    #      QStyleHintsPrivate::m_mouseQuickSelectionThreshold
    return self.uglySide.call(
        'ritual_get_18QStyleHintsPrivate30m_mouseQuickSelectionThreshold',
    )

  @m_mouseDoubleClickDistance.GET
  def _getM_mouseDoubleClickDistance(self) -> int:
    """
    Reads Qt's data member 'int
    QStyleHintsPrivate::m_mouseDoubleClickDistance'.
    """
    #  reads the data member int
    #      QStyleHintsPrivate::m_mouseDoubleClickDistance
    return self.uglySide.call(
        'ritual_get_18QStyleHintsPrivate26m_mouseDoubleClickDistance',
    )

  @m_touchDoubleTapDistance.GET
  def _getM_touchDoubleTapDistance(self) -> int:
    """
    Reads Qt's data member 'int
    QStyleHintsPrivate::m_touchDoubleTapDistance'.
    """
    #  reads the data member int QStyleHintsPrivate::m_touchDoubleTapDistance
    return self.uglySide.call(
        'ritual_get_18QStyleHintsPrivate24m_touchDoubleTapDistance',
    )

  @m_toolTipWakeUpDelay.GET
  def _getM_toolTipWakeUpDelay(self) -> int:
    """
    Reads Qt's data member 'std::chrono::milliseconds
    QStyleHintsPrivate::m_toolTipWakeUpDelay'.
    """
    #  reads the data member std::chrono::milliseconds
    #      QStyleHintsPrivate::m_toolTipWakeUpDelay
    return self.uglySide.call(
        'ritual_get_18QStyleHintsPrivate20m_toolTipWakeUpDelay',
    )

  @m_colorScheme.GET
  def _getM_colorScheme(self) -> Qt.ColorScheme:
    """
    Reads Qt's data member 'Qt::ColorScheme
    QStyleHintsPrivate::m_colorScheme'.
    """
    #  reads the data member Qt::ColorScheme
    #      QStyleHintsPrivate::m_colorScheme
    return Qt.ColorScheme(self.uglySide.call(
        'ritual_get_18QStyleHintsPrivate13m_colorScheme',
    ))

  @m_accessibilityHints.GET
  def _getM_accessibilityHints(self) -> Optional[QAccessibilityHints]:
    """
    Reads Qt's data member 'QAccessibilityHints *
    QStyleHintsPrivate::m_accessibilityHints'.
    """
    #  reads the data member QAccessibilityHints *
    #      QStyleHintsPrivate::m_accessibilityHints
    address = self.uglySide.call(
        'ritual_get_18QStyleHintsPrivate20m_accessibilityHints',
    )
    from . import QAccessibilityHints
    return QAccessibilityHints._cuteAt(address)

  def colorScheme(self) -> Qt.ColorScheme:
    """
    Calls Qt's 'Qt::ColorScheme QStyleHintsPrivate::colorScheme() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstylehintsprivate.html#colorScheme

    Returns
    -------

    Qt.ColorScheme
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.ColorScheme(number)'
      gives.
    """
    #  Qt::ColorScheme QStyleHintsPrivate::colorScheme() const
    return Qt.ColorScheme(self.uglySide.call(
        'ritual_ZNK18QStyleHintsPrivate11colorSchemeEv',
    ))

  def accessibilityHints(self) -> Optional[QAccessibilityHints]:
    """
    Calls Qt's 'QAccessibilityHints *QStyleHintsPrivate::accessibilityHints()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstylehintsprivate.html#accessibilityHints

    Returns
    -------

    Optional[QAccessibilityHints]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAccessibilityHints *QStyleHintsPrivate::accessibilityHints() const
    address = self.uglySide.call(
        'ritual_ZNK18QStyleHintsPrivate18accessibilityHintsEv',
    )
    from . import QAccessibilityHints
    return QAccessibilityHints._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_mouseDoubleClickInterval.SET
  def _setM_mouseDoubleClickInterval(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QStyleHintsPrivate::m_mouseDoubleClickInterval'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_mouseDoubleClickInterval', value, int)
    #  writes the data member int
    #      QStyleHintsPrivate::m_mouseDoubleClickInterval
    self.uglySide.call(
        'ritual_set_18QStyleHintsPrivate26m_mouseDoubleClickInterval', value,
    )

  @m_mousePressAndHoldInterval.SET
  def _setM_mousePressAndHoldInterval(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QStyleHintsPrivate::m_mousePressAndHoldInterval'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_mousePressAndHoldInterval', value, int)
    #  writes the data member int
    #      QStyleHintsPrivate::m_mousePressAndHoldInterval
    self.uglySide.call(
        'ritual_set_18QStyleHintsPrivate27m_mousePressAndHoldInterval',
        value,
    )

  @m_startDragDistance.SET
  def _setM_startDragDistance(self, value: int) -> None:
    """
    Writes Qt's data member 'int QStyleHintsPrivate::m_startDragDistance'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_startDragDistance', value, int)
    #  writes the data member int QStyleHintsPrivate::m_startDragDistance
    self.uglySide.call(
        'ritual_set_18QStyleHintsPrivate19m_startDragDistance', value,
    )

  @m_startDragTime.SET
  def _setM_startDragTime(self, value: int) -> None:
    """
    Writes Qt's data member 'int QStyleHintsPrivate::m_startDragTime'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_startDragTime', value, int)
    #  writes the data member int QStyleHintsPrivate::m_startDragTime
    self.uglySide.call(
        'ritual_set_18QStyleHintsPrivate15m_startDragTime', value,
    )

  @m_keyboardInputInterval.SET
  def _setM_keyboardInputInterval(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QStyleHintsPrivate::m_keyboardInputInterval'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_keyboardInputInterval', value, int)
    #  writes the data member int QStyleHintsPrivate::m_keyboardInputInterval
    self.uglySide.call(
        'ritual_set_18QStyleHintsPrivate23m_keyboardInputInterval', value,
    )

  @m_cursorFlashTime.SET
  def _setM_cursorFlashTime(self, value: int) -> None:
    """
    Writes Qt's data member 'int QStyleHintsPrivate::m_cursorFlashTime'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_cursorFlashTime', value, int)
    #  writes the data member int QStyleHintsPrivate::m_cursorFlashTime
    self.uglySide.call(
        'ritual_set_18QStyleHintsPrivate17m_cursorFlashTime', value,
    )

  @m_tabFocusBehavior.SET
  def _setM_tabFocusBehavior(self, value: int) -> None:
    """
    Writes Qt's data member 'int QStyleHintsPrivate::m_tabFocusBehavior'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_tabFocusBehavior', value, int)
    #  writes the data member int QStyleHintsPrivate::m_tabFocusBehavior
    self.uglySide.call(
        'ritual_set_18QStyleHintsPrivate18m_tabFocusBehavior', value,
    )

  @m_uiEffects.SET
  def _setM_uiEffects(self, value: int) -> None:
    """
    Writes Qt's data member 'int QStyleHintsPrivate::m_uiEffects'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_uiEffects', value, int)
    #  writes the data member int QStyleHintsPrivate::m_uiEffects
    self.uglySide.call('ritual_set_18QStyleHintsPrivate11m_uiEffects', value)

  @m_showShortcutsInContextMenus.SET
  def _setM_showShortcutsInContextMenus(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QStyleHintsPrivate::m_showShortcutsInContextMenus'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_showShortcutsInContextMenus', value, int)
    #  writes the data member int
    #      QStyleHintsPrivate::m_showShortcutsInContextMenus
    self.uglySide.call(
        'ritual_set_18QStyleHintsPrivate29m_showShortcutsInContextMenus',
        value,
    )

  @m_contextMenuTrigger.SET
  def _setM_contextMenuTrigger(self, value: int) -> None:
    """
    Writes Qt's data member 'int QStyleHintsPrivate::m_contextMenuTrigger'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_contextMenuTrigger', value, int)
    #  writes the data member int QStyleHintsPrivate::m_contextMenuTrigger
    self.uglySide.call(
        'ritual_set_18QStyleHintsPrivate20m_contextMenuTrigger', value,
    )

  @m_wheelScrollLines.SET
  def _setM_wheelScrollLines(self, value: int) -> None:
    """
    Writes Qt's data member 'int QStyleHintsPrivate::m_wheelScrollLines'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_wheelScrollLines', value, int)
    #  writes the data member int QStyleHintsPrivate::m_wheelScrollLines
    self.uglySide.call(
        'ritual_set_18QStyleHintsPrivate18m_wheelScrollLines', value,
    )

  @m_mouseQuickSelectionThreshold.SET
  def _setM_mouseQuickSelectionThreshold(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QStyleHintsPrivate::m_mouseQuickSelectionThreshold'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_mouseQuickSelectionThreshold', value, int)
    #  writes the data member int
    #      QStyleHintsPrivate::m_mouseQuickSelectionThreshold
    self.uglySide.call(
        'ritual_set_18QStyleHintsPrivate30m_mouseQuickSelectionThreshold',
        value,
    )

  @m_mouseDoubleClickDistance.SET
  def _setM_mouseDoubleClickDistance(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QStyleHintsPrivate::m_mouseDoubleClickDistance'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_mouseDoubleClickDistance', value, int)
    #  writes the data member int
    #      QStyleHintsPrivate::m_mouseDoubleClickDistance
    self.uglySide.call(
        'ritual_set_18QStyleHintsPrivate26m_mouseDoubleClickDistance', value,
    )

  @m_touchDoubleTapDistance.SET
  def _setM_touchDoubleTapDistance(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QStyleHintsPrivate::m_touchDoubleTapDistance'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_touchDoubleTapDistance', value, int)
    #  writes the data member int
    #      QStyleHintsPrivate::m_touchDoubleTapDistance
    self.uglySide.call(
        'ritual_set_18QStyleHintsPrivate24m_touchDoubleTapDistance', value,
    )

  @m_colorScheme.SET
  def _setM_colorScheme(self, value: Qt.ColorScheme) -> None:
    """
    Writes Qt's data member 'Qt::ColorScheme
    QStyleHintsPrivate::m_colorScheme'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Qt.ColorScheme):
      raise TypeException('m_colorScheme', value, Qt.ColorScheme)
    #  writes the data member Qt::ColorScheme
    #      QStyleHintsPrivate::m_colorScheme
    self.uglySide.call(
        'ritual_set_18QStyleHintsPrivate13m_colorScheme', value.value,
    )

  @m_accessibilityHints.SET
  def _setM_accessibilityHints(self, value: QAccessibilityHints) -> None:
    """
    Writes Qt's data member 'QAccessibilityHints *
    QStyleHintsPrivate::m_accessibilityHints'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QAccessibilityHints
    if not isinstance(value, (QAccessibilityHints, NoneType)):
      raise TypeException(
          'm_accessibilityHints', value, QAccessibilityHints, NoneType)
    #  writes the data member QAccessibilityHints *
    #      QStyleHintsPrivate::m_accessibilityHints
    self.uglySide.call(
        'ritual_set_18QStyleHintsPrivate20m_accessibilityHints',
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QStyleHintsPrivate::QStyleHintsPrivate()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstylehintsprivate.html#QStyleHintsPrivate
    """
    #  QStyleHintsPrivate::QStyleHintsPrivate()
    self._noteCreation(QStyleHintsPrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN18QStyleHintsPrivateC1Ev',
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

  def q_func(self) -> Optional[QStyleHints]:
    """
    Calls Qt's 'QStyleHints *QStyleHintsPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qstylehintsprivate.html#q_func

    Returns
    -------

    Optional[QStyleHints]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QStyleHints *QStyleHintsPrivate::q_func()
    address = self.uglySide.call('ritual_ZN18QStyleHintsPrivate6q_funcEv')
    from . import QStyleHints
    return QStyleHints._cuteAt(address)

  @overload(Qt.ColorScheme)
  def updateColorScheme(self, colorScheme: Qt.ColorScheme) -> None:
    """
    Calls Qt's 'void QStyleHintsPrivate::updateColorScheme(Qt::ColorScheme
    colorScheme)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qstylehintsprivate.html#updateColorScheme

    Parameters
    ----------

    colorScheme : Qt.ColorScheme
      Passed on as its number.
    """
    #  void QStyleHintsPrivate::updateColorScheme(Qt::ColorScheme
    #      colorScheme)
    self.uglySide.call(
        'ritual_ZN18QStyleHintsPrivate17updateColorSchemeEN2Qt11ColorScheme'
        'E',
        colorScheme.value,
    )

  @overload(QPlatformTheme)
  @overload(NoneType)
  def update(self, theme: Optional[QPlatformTheme]) -> None:
    """
    Calls Qt's 'void QStyleHintsPrivate::update(const QPlatformTheme
    *theme)'.

    Qt's own words: https://doc.qt.io/qt-6/qstylehintsprivate.html#update

    Parameters
    ----------

    theme : Optional[QPlatformTheme]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QStyleHintsPrivate::update(const QPlatformTheme *theme)
    self.uglySide.call(
        'ritual_ZN18QStyleHintsPrivate6updateEPK14QPlatformTheme',
        self._addressOf(theme),
    )
