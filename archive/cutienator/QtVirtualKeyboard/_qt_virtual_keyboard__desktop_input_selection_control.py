"""
QtVirtualKeyboard::DesktopInputSelectionControl binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtVirtualKeyboard/6.12.0/QtVirtualKeyboard/private/desktopinputselectioncontrol_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QtVirtualKeyboard::DesktopInputSelectionControl to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QEvent, QMetaObject, QRect, QRectF
  from ..QtGui import QImage
  from . import QVirtualKeyboardInputContext
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEvent = WAIT['QEvent']
  QRectF = WAIT['QRectF']
  QVirtualKeyboardInputContext = WAIT['QVirtualKeyboardInputContext']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class DesktopInputSelectionControl(QObject):
  """
  The cute side of Qt's QtVirtualKeyboard::DesktopInputSelectionControl: a
  plain Python object standing in front of one C++
  QtVirtualKeyboard::DesktopInputSelectionControl.

  It is built on the cute 'QObject', as Qt's
  QtVirtualKeyboard::DesktopInputSelectionControl is built on Qt's QObject,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QtVirtualKeyboard::DesktopInputSelectionControl that
  has a ritual and that Python can call so far, 14 names in all:
  'metaObject', 'tr', 'createHandles', 'destroyHandles', 'setEnabled',
  'handleImage', 'updateAnchorHandlePosition', 'updateCursorHandlePosition',
  'updateVisibility', 'reloadGraphics', 'eventFilter', 'anchorHandleRect',
  'cursorHandleRect', 'handleRectForCursorRect'. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's
  QtVirtualKeyboard::DesktopInputSelectionControl that Python can read are
  attributes, 15 in all: 'm_inputContext', 'm_anchorSelectionHandle',
  'm_cursorSelectionHandle', 'm_handleImage', 'm_handleState',
  'm_currentDragHandle', 'm_enabled', 'm_anchorHandleVisible',
  'm_cursorHandleVisible', 'm_eventFilterEnabled', 'm_otherSelectionPoint',
  'm_eventQueue', 'm_distanceBetweenMouseAndCursor',
  'm_handleDragStartedPosition', 'm_handleWindowSize'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void
    *QtVirtualKeyboard::DesktopInputSelectionControl::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int QtVirtualKeyboard::DesktopInputSelectionControl::qt_metacall(
    QMetaObject::Call a0, int a1, void **a2)': one of Qt's own inner
    workings.
  - Qt's 'QtVirtualKeyboard::DesktopInputSelectionControl::
    ~DesktopInputSelectionControl()': the destructor: Python never removes a
    C++ QtVirtualKeyboard::DesktopInputSelectionControl.
  - Qt's 'writes the data member QSharedPointer<InputSelectionHandle>
    QtVirtualKeyboard::DesktopInputSelectionControl::
    m_anchorSelectionHandle': a data member of a type Python has no way to
    hand over yet.
  - Qt's 'writes the data member QSharedPointer<InputSelectionHandle>
    QtVirtualKeyboard::DesktopInputSelectionControl::
    m_cursorSelectionHandle': a data member of a type Python has no way to
    hand over yet.

  What has no ritual
  ------------------

  2 of the 20 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QtVirtualKeyboard::DesktopInputSelectionControl is created at the
    first use, not by 'QtVirtualKeyboard::DesktopInputSelectionControl(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++
    QtVirtualKeyboard::DesktopInputSelectionControl.
  - Qt tells when it has removed the C++
    QtVirtualKeyboard::DesktopInputSelectionControl. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  """

  #  The enums Qt writes inside
  #  QtVirtualKeyboard::DesktopInputSelectionControl, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class HandleType(CuteNum):
    """
    The enum 'QtVirtualKeyboard::DesktopInputSelectionControl::HandleType' of
    Qt, with the 2 names Qt gives in it.
    """

    AnchorHandle = Kee[int](0)
    CursorHandle = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString
    QtVirtualKeyboard::DesktopInputSelectionControl::tr(const char *s, const
    char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtvirtualkeyboard-desktopinputselectioncontrol.html

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QtVirtualKeyboard::DesktopInputSelectionControl::tr(const char
    #      *s, const char *c, int n)
    return Rituals.callFrom(
        'QtVirtualKeyboard',
        'ritual_ZN17QtVirtualKeyboard28DesktopInputSelectionControl2trEPKcS'
        '2_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtVirtualKeyboard::DesktopInputSelectionControl'

  #  A C++ QtVirtualKeyboard::DesktopInputSelectionControl Python makes is of
  #  a Cute++ class, in which Python can take functions over. This ritual
  #  hands one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QtVirtualKeyboard_DesktopInputSelectionControl'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's
  #  QtVirtualKeyboard::DesktopInputSelectionControl, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_inputContext = Field()
  m_anchorSelectionHandle = Field()
  m_cursorSelectionHandle = Field()
  m_handleImage = Field()
  m_handleState = Field()
  m_currentDragHandle = Field()
  m_enabled = Field()
  m_anchorHandleVisible = Field()
  m_cursorHandleVisible = Field()
  m_eventFilterEnabled = Field()
  m_otherSelectionPoint = Field()
  m_eventQueue = Field()
  m_distanceBetweenMouseAndCursor = Field()
  m_handleDragStartedPosition = Field()
  m_handleWindowSize = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_inputContext.GET
  def _getM_inputContext(self) -> Optional[QVirtualKeyboardInputContext]:
    """
    Reads Qt's data member 'QVirtualKeyboardInputContext *
    QtVirtualKeyboard::DesktopInputSelectionControl::m_inputContext'.
    """
    #  reads the data member QVirtualKeyboardInputContext *
    #      QtVirtualKeyboard::DesktopInputSelectionControl::m_inputContext
    address = self.uglySide.call(
        'ritual_get_17QtVirtualKeyboard28DesktopInputSelectionControl14m_in'
        'putContext',
    )
    from . import QVirtualKeyboardInputContext
    return QVirtualKeyboardInputContext._cuteAt(address)

  @m_anchorSelectionHandle.GET
  def _getM_anchorSelectionHandle(
      self,
  ) -> Optional[QtVirtualKeyboard.InputSelectionHandle]:
    """
    Reads Qt's data member
    'QSharedPointer<QtVirtualKeyboard::InputSelectionHandle>
    QtVirtualKeyboard::DesktopInputSelectionControl::m_anchorSelectionHandle'.
    """
    #  reads the data member QSharedPointer<InputSelectionHandle>
    #      QtVirtualKeyboard::DesktopInputSelectionControl::
    #      m_anchorSelectionHandle
    address = self.uglySide.call(
        'ritual_get_17QtVirtualKeyboard28DesktopInputSelectionControl23m_an'
        'chorSelectionHandle',
    )
    return QtVirtualKeyboard.InputSelectionHandle._cuteShared(
        address,
        'QtVirtualKeyboard',
        (
            'QtVirtualKeyboard_DesktopInputSelectionControl__qsp_QtVirtual'
            'Keyboard_InputSelectionHandle'))

  @m_cursorSelectionHandle.GET
  def _getM_cursorSelectionHandle(
      self,
  ) -> Optional[QtVirtualKeyboard.InputSelectionHandle]:
    """
    Reads Qt's data member
    'QSharedPointer<QtVirtualKeyboard::InputSelectionHandle>
    QtVirtualKeyboard::DesktopInputSelectionControl::m_cursorSelectionHandle'.
    """
    #  reads the data member QSharedPointer<InputSelectionHandle>
    #      QtVirtualKeyboard::DesktopInputSelectionControl::
    #      m_cursorSelectionHandle
    address = self.uglySide.call(
        'ritual_get_17QtVirtualKeyboard28DesktopInputSelectionControl23m_cu'
        'rsorSelectionHandle',
    )
    return QtVirtualKeyboard.InputSelectionHandle._cuteShared(
        address,
        'QtVirtualKeyboard',
        (
            'QtVirtualKeyboard_DesktopInputSelectionControl__qsp_QtVirtual'
            'Keyboard_InputSelectionHandle'))

  @m_handleImage.GET
  def _getM_handleImage(self) -> QImage:
    """
    Reads Qt's data member 'QImage
    QtVirtualKeyboard::DesktopInputSelectionControl::m_handleImage' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QtVirtualKeyboard::DesktopInputSelectionControl. It keeps
    this object alive while it is held.
    """
    #  reads the data member QImage
    #      QtVirtualKeyboard::DesktopInputSelectionControl::m_handleImage
    address = self.uglySide.call(
        'ritual_get_17QtVirtualKeyboard28DesktopInputSelectionControl13m_ha'
        'ndleImage',
    )
    from ..QtGui import QImage
    return QImage._cuteInside(address, self)

  @m_handleState.GET
  def _getM_handleState(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    QtVirtualKeyboard::DesktopInputSelectionControl::m_handleState'.
    """
    #  reads the data member unsigned int
    #      QtVirtualKeyboard::DesktopInputSelectionControl::m_handleState
    return self.uglySide.call(
        'ritual_get_17QtVirtualKeyboard28DesktopInputSelectionControl13m_ha'
        'ndleState',
    )

  @m_currentDragHandle.GET
  def _getM_currentDragHandle(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    QtVirtualKeyboard::DesktopInputSelectionControl::m_currentDragHandle'.
    """
    #  reads the data member unsigned int
    #      QtVirtualKeyboard::DesktopInputSelectionControl::
    #      m_currentDragHandle
    return self.uglySide.call(
        'ritual_get_17QtVirtualKeyboard28DesktopInputSelectionControl19m_cu'
        'rrentDragHandle',
    )

  @m_enabled.GET
  def _getM_enabled(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    QtVirtualKeyboard::DesktopInputSelectionControl::m_enabled'.
    """
    #  reads the data member unsigned int
    #      QtVirtualKeyboard::DesktopInputSelectionControl::m_enabled
    return self.uglySide.call(
        'ritual_get_17QtVirtualKeyboard28DesktopInputSelectionControl9m_ena'
        'bled',
    )

  @m_anchorHandleVisible.GET
  def _getM_anchorHandleVisible(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    QtVirtualKeyboard::DesktopInputSelectionControl::m_anchorHandleVisible'.
    """
    #  reads the data member unsigned int
    #      QtVirtualKeyboard::DesktopInputSelectionControl::
    #      m_anchorHandleVisible
    return self.uglySide.call(
        'ritual_get_17QtVirtualKeyboard28DesktopInputSelectionControl21m_an'
        'chorHandleVisible',
    )

  @m_cursorHandleVisible.GET
  def _getM_cursorHandleVisible(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    QtVirtualKeyboard::DesktopInputSelectionControl::m_cursorHandleVisible'.
    """
    #  reads the data member unsigned int
    #      QtVirtualKeyboard::DesktopInputSelectionControl::
    #      m_cursorHandleVisible
    return self.uglySide.call(
        'ritual_get_17QtVirtualKeyboard28DesktopInputSelectionControl21m_cu'
        'rsorHandleVisible',
    )

  @m_eventFilterEnabled.GET
  def _getM_eventFilterEnabled(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    QtVirtualKeyboard::DesktopInputSelectionControl::m_eventFilterEnabled'.
    """
    #  reads the data member unsigned int
    #      QtVirtualKeyboard::DesktopInputSelectionControl::
    #      m_eventFilterEnabled
    return self.uglySide.call(
        'ritual_get_17QtVirtualKeyboard28DesktopInputSelectionControl20m_ev'
        'entFilterEnabled',
    )

  @m_otherSelectionPoint.GET
  def _getM_otherSelectionPoint(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint
    QtVirtualKeyboard::DesktopInputSelectionControl::m_otherSelectionPoint'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QtVirtualKeyboard::DesktopInputSelectionControl.
    It keeps this object alive while it is held.
    """
    #  reads the data member QPoint
    #      QtVirtualKeyboard::DesktopInputSelectionControl::
    #      m_otherSelectionPoint
    address = self.uglySide.call(
        'ritual_get_17QtVirtualKeyboard28DesktopInputSelectionControl21m_ot'
        'herSelectionPoint',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @m_eventQueue.GET
  def _getM_eventQueue(self) -> QList[QMouseEvent]:
    """
    Reads Qt's data member 'QList<QMouseEvent *>
    QtVirtualKeyboard::DesktopInputSelectionControl::m_eventQueue' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QtVirtualKeyboard::DesktopInputSelectionControl. It keeps
    this object alive while it is held.
    """
    #  reads the data member QList<QMouseEvent *>
    #      QtVirtualKeyboard::DesktopInputSelectionControl::m_eventQueue
    address = self.uglySide.call(
        'ritual_get_17QtVirtualKeyboard28DesktopInputSelectionControl12m_ev'
        'entQueue',
    )
    from ..QtGui import QMouseEvent
    return QList[QMouseEvent]._cuteInside(address, self)

  @m_distanceBetweenMouseAndCursor.GET
  def _getM_distanceBetweenMouseAndCursor(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint
    QtVirtualKeyboard::DesktopInputSelectionControl::m_distanceBetweenMouseAndCursor'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QtVirtualKeyboard::DesktopInputSelectionControl.
    It keeps this object alive while it is held.
    """
    #  reads the data member QPoint
    #      QtVirtualKeyboard::DesktopInputSelectionControl::
    #      m_distanceBetweenMouseAndCursor
    address = self.uglySide.call(
        'ritual_get_17QtVirtualKeyboard28DesktopInputSelectionControl31m_di'
        'stanceBetweenMouseAndCursor',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @m_handleDragStartedPosition.GET
  def _getM_handleDragStartedPosition(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint
    QtVirtualKeyboard::DesktopInputSelectionControl::m_handleDragStartedPosition'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QtVirtualKeyboard::DesktopInputSelectionControl.
    It keeps this object alive while it is held.
    """
    #  reads the data member QPoint
    #      QtVirtualKeyboard::DesktopInputSelectionControl::
    #      m_handleDragStartedPosition
    address = self.uglySide.call(
        'ritual_get_17QtVirtualKeyboard28DesktopInputSelectionControl27m_ha'
        'ndleDragStartedPosition',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @m_handleWindowSize.GET
  def _getM_handleWindowSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize
    QtVirtualKeyboard::DesktopInputSelectionControl::m_handleWindowSize' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QtVirtualKeyboard::DesktopInputSelectionControl.
    It keeps this object alive while it is held.
    """
    #  reads the data member QSize
    #      QtVirtualKeyboard::DesktopInputSelectionControl::
    #      m_handleWindowSize
    address = self.uglySide.call(
        'ritual_get_17QtVirtualKeyboard28DesktopInputSelectionControl18m_ha'
        'ndleWindowSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QtVirtualKeyboard::DesktopInputSelectionControl::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtvirtualkeyboard-desktopinputselectioncontrol.html

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject
    #      *QtVirtualKeyboard::DesktopInputSelectionControl::metaObject()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK17QtVirtualKeyboard28DesktopInputSelectionControl10metaO'
        'bjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def anchorHandleRect(self) -> QRect:
    """
    Calls Qt's 'QRect
    QtVirtualKeyboard::DesktopInputSelectionControl::anchorHandleRect()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtvirtualkeyboard-desktopinputselectioncontrol.html

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect
    #      QtVirtualKeyboard::DesktopInputSelectionControl::anchorHandleRect(
    #      ) const
    address = self.uglySide.call(
        'ritual_ZNK17QtVirtualKeyboard28DesktopInputSelectionControl16ancho'
        'rHandleRectEv',
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  def cursorHandleRect(self) -> QRect:
    """
    Calls Qt's 'QRect
    QtVirtualKeyboard::DesktopInputSelectionControl::cursorHandleRect()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtvirtualkeyboard-desktopinputselectioncontrol.html

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect
    #      QtVirtualKeyboard::DesktopInputSelectionControl::cursorHandleRect(
    #      ) const
    address = self.uglySide.call(
        'ritual_ZNK17QtVirtualKeyboard28DesktopInputSelectionControl16curso'
        'rHandleRectEv',
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(QRectF)
  def handleRectForCursorRect(self, cursorRect: QRectF) -> QRect:
    """
    Calls Qt's 'QRect
    QtVirtualKeyboard::DesktopInputSelectionControl::handleRectForCursorRect(
    const QRectF &cursorRect) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtvirtualkeyboard-desktopinputselectioncontrol.html

    Parameters
    ----------

    cursorRect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QtVirtualKeyboard::DesktopInputSelectionControl::
    #      handleRectForCursorRect(const QRectF &cursorRect) const
    address = self.uglySide.call(
        'ritual_ZNK17QtVirtualKeyboard28DesktopInputSelectionControl23handl'
        'eRectForCursorRectERK6QRectF',
        self._valueOf(cursorRect),
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_inputContext.SET
  def _setM_inputContext(self, value: QVirtualKeyboardInputContext) -> None:
    """
    Writes Qt's data member 'QVirtualKeyboardInputContext *
    QtVirtualKeyboard::DesktopInputSelectionControl::m_inputContext'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QVirtualKeyboardInputContext
    if not isinstance(value, (QVirtualKeyboardInputContext, NoneType)):
      raise TypeException(
          'm_inputContext', value, QVirtualKeyboardInputContext, NoneType)
    #  writes the data member QVirtualKeyboardInputContext *
    #      QtVirtualKeyboard::DesktopInputSelectionControl::m_inputContext
    self.uglySide.call(
        'ritual_set_17QtVirtualKeyboard28DesktopInputSelectionControl14m_in'
        'putContext',
        self._addressOf(value),
    )

  @m_handleImage.SET
  def _setM_handleImage(self, value: QImage) -> None:
    """
    Writes Qt's data member 'QImage
    QtVirtualKeyboard::DesktopInputSelectionControl::m_handleImage'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QImage
    if not isinstance(value, QImage):
      raise TypeException('m_handleImage', value, QImage)
    #  writes the data member QImage
    #      QtVirtualKeyboard::DesktopInputSelectionControl::m_handleImage
    self.uglySide.call(
        'ritual_set_17QtVirtualKeyboard28DesktopInputSelectionControl13m_ha'
        'ndleImage',
        self._valueOf(value),
    )

  @m_handleState.SET
  def _setM_handleState(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    QtVirtualKeyboard::DesktopInputSelectionControl::m_handleState'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_handleState', value, int)
    #  writes the data member unsigned int
    #      QtVirtualKeyboard::DesktopInputSelectionControl::m_handleState
    self.uglySide.call(
        'ritual_set_17QtVirtualKeyboard28DesktopInputSelectionControl13m_ha'
        'ndleState',
        value,
    )

  @m_currentDragHandle.SET
  def _setM_currentDragHandle(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    QtVirtualKeyboard::DesktopInputSelectionControl::m_currentDragHandle'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_currentDragHandle', value, int)
    #  writes the data member unsigned int
    #      QtVirtualKeyboard::DesktopInputSelectionControl::
    #      m_currentDragHandle
    self.uglySide.call(
        'ritual_set_17QtVirtualKeyboard28DesktopInputSelectionControl19m_cu'
        'rrentDragHandle',
        value,
    )

  @m_enabled.SET
  def _setM_enabled(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    QtVirtualKeyboard::DesktopInputSelectionControl::m_enabled'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_enabled', value, int)
    #  writes the data member unsigned int
    #      QtVirtualKeyboard::DesktopInputSelectionControl::m_enabled
    self.uglySide.call(
        'ritual_set_17QtVirtualKeyboard28DesktopInputSelectionControl9m_ena'
        'bled',
        value,
    )

  @m_anchorHandleVisible.SET
  def _setM_anchorHandleVisible(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    QtVirtualKeyboard::DesktopInputSelectionControl::m_anchorHandleVisible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_anchorHandleVisible', value, int)
    #  writes the data member unsigned int
    #      QtVirtualKeyboard::DesktopInputSelectionControl::
    #      m_anchorHandleVisible
    self.uglySide.call(
        'ritual_set_17QtVirtualKeyboard28DesktopInputSelectionControl21m_an'
        'chorHandleVisible',
        value,
    )

  @m_cursorHandleVisible.SET
  def _setM_cursorHandleVisible(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    QtVirtualKeyboard::DesktopInputSelectionControl::m_cursorHandleVisible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_cursorHandleVisible', value, int)
    #  writes the data member unsigned int
    #      QtVirtualKeyboard::DesktopInputSelectionControl::
    #      m_cursorHandleVisible
    self.uglySide.call(
        'ritual_set_17QtVirtualKeyboard28DesktopInputSelectionControl21m_cu'
        'rsorHandleVisible',
        value,
    )

  @m_eventFilterEnabled.SET
  def _setM_eventFilterEnabled(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    QtVirtualKeyboard::DesktopInputSelectionControl::m_eventFilterEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_eventFilterEnabled', value, int)
    #  writes the data member unsigned int
    #      QtVirtualKeyboard::DesktopInputSelectionControl::
    #      m_eventFilterEnabled
    self.uglySide.call(
        'ritual_set_17QtVirtualKeyboard28DesktopInputSelectionControl20m_ev'
        'entFilterEnabled',
        value,
    )

  @m_otherSelectionPoint.SET
  def _setM_otherSelectionPoint(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint
    QtVirtualKeyboard::DesktopInputSelectionControl::m_otherSelectionPoint'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('m_otherSelectionPoint', value, QPoint)
    #  writes the data member QPoint
    #      QtVirtualKeyboard::DesktopInputSelectionControl::
    #      m_otherSelectionPoint
    self.uglySide.call(
        'ritual_set_17QtVirtualKeyboard28DesktopInputSelectionControl21m_ot'
        'herSelectionPoint',
        self._valueOf(value),
    )

  @m_eventQueue.SET
  def _setM_eventQueue(self, value: QList[QMouseEvent]) -> None:
    """
    Writes Qt's data member 'QList<QMouseEvent *>
    QtVirtualKeyboard::DesktopInputSelectionControl::m_eventQueue'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QMouseEvent
    if isinstance(value, (list, tuple)):
      value = QList[QMouseEvent](value)
    if not isinstance(value, QList[QMouseEvent]):
      raise TypeException('m_eventQueue', value, QList[QMouseEvent])
    #  writes the data member QList<QMouseEvent *>
    #      QtVirtualKeyboard::DesktopInputSelectionControl::m_eventQueue
    self.uglySide.call(
        'ritual_set_17QtVirtualKeyboard28DesktopInputSelectionControl12m_ev'
        'entQueue',
        self._valueOf(value),
    )

  @m_distanceBetweenMouseAndCursor.SET
  def _setM_distanceBetweenMouseAndCursor(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint
    QtVirtualKeyboard::DesktopInputSelectionControl::m_distanceBetweenMouseAndCursor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('m_distanceBetweenMouseAndCursor', value, QPoint)
    #  writes the data member QPoint
    #      QtVirtualKeyboard::DesktopInputSelectionControl::
    #      m_distanceBetweenMouseAndCursor
    self.uglySide.call(
        'ritual_set_17QtVirtualKeyboard28DesktopInputSelectionControl31m_di'
        'stanceBetweenMouseAndCursor',
        self._valueOf(value),
    )

  @m_handleDragStartedPosition.SET
  def _setM_handleDragStartedPosition(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint
    QtVirtualKeyboard::DesktopInputSelectionControl::m_handleDragStartedPosition'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('m_handleDragStartedPosition', value, QPoint)
    #  writes the data member QPoint
    #      QtVirtualKeyboard::DesktopInputSelectionControl::
    #      m_handleDragStartedPosition
    self.uglySide.call(
        'ritual_set_17QtVirtualKeyboard28DesktopInputSelectionControl27m_ha'
        'ndleDragStartedPosition',
        self._valueOf(value),
    )

  @m_handleWindowSize.SET
  def _setM_handleWindowSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize
    QtVirtualKeyboard::DesktopInputSelectionControl::m_handleWindowSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_handleWindowSize', value, QSize)
    #  writes the data member QSize
    #      QtVirtualKeyboard::DesktopInputSelectionControl::
    #      m_handleWindowSize
    self.uglySide.call(
        'ritual_set_17QtVirtualKeyboard28DesktopInputSelectionControl18m_ha'
        'ndleWindowSize',
        self._valueOf(value),
    )

  @overload(bool)
  def setEnabled(self, enable: bool) -> None:
    """
    Calls Qt's 'void
    QtVirtualKeyboard::DesktopInputSelectionControl::setEnabled(bool
    enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtvirtualkeyboard-desktopinputselectioncontrol.html

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QtVirtualKeyboard::DesktopInputSelectionControl::setEnabled(bool
    #      enable)
    self.uglySide.call(
        'ritual_ZN17QtVirtualKeyboard28DesktopInputSelectionControl10setEna'
        'bledEb',
        enable,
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

  @overload(QObject, QVirtualKeyboardInputContext)
  @overload(QObject, NoneType)
  @overload(NoneType, QVirtualKeyboardInputContext)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      parent: Optional[QObject],
      inputContext: Optional[QVirtualKeyboardInputContext],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QtVirtualKeyboard::DesktopInputSelectionControl::
    DesktopInputSelectionControl(QObject *parent,
    QVirtualKeyboardInputContext *inputContext)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtvirtualkeyboard-desktopinputselectioncontrol.html

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    inputContext : Optional[QVirtualKeyboardInputContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QtVirtualKeyboard::DesktopInputSelectionControl::
    #      DesktopInputSelectionControl(QObject *parent,
    #      QVirtualKeyboardInputContext *inputContext)
    self._noteCreation(
        DesktopInputSelectionControl, lambda: Rituals.callFrom(
            'QtVirtualKeyboard',
            'ritual_ZN17QtVirtualKeyboard28DesktopInputSelectionControlC1EP'
            '7QObjectP28QVirtualKeyboardInputContext',
            self._addressOf(parent, 'QObject'),
            self._addressOf(inputContext),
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

  def createHandles(self) -> None:
    """
    Calls Qt's 'void
    QtVirtualKeyboard::DesktopInputSelectionControl::createHandles()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtvirtualkeyboard-desktopinputselectioncontrol.html
    """
    #  void QtVirtualKeyboard::DesktopInputSelectionControl::createHandles()
    self.uglySide.call(
        'ritual_ZN17QtVirtualKeyboard28DesktopInputSelectionControl13create'
        'HandlesEv',
    )

  def destroyHandles(self) -> None:
    """
    Calls Qt's 'void
    QtVirtualKeyboard::DesktopInputSelectionControl::destroyHandles()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtvirtualkeyboard-desktopinputselectioncontrol.html
    """
    #  void QtVirtualKeyboard::DesktopInputSelectionControl::destroyHandles()
    self.uglySide.call(
        'ritual_ZN17QtVirtualKeyboard28DesktopInputSelectionControl14destro'
        'yHandlesEv',
    )

  def handleImage(self) -> Optional[QImage]:
    """
    Calls Qt's 'QImage
    *QtVirtualKeyboard::DesktopInputSelectionControl::handleImage()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtvirtualkeyboard-desktopinputselectioncontrol.html

    Returns
    -------

    Optional[QImage]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QImage *QtVirtualKeyboard::DesktopInputSelectionControl::handleImage()
    address = self.uglySide.call(
        'ritual_ZN17QtVirtualKeyboard28DesktopInputSelectionControl11handle'
        'ImageEv',
    )
    from ..QtGui import QImage
    return QImage._cuteAt(address)

  def updateAnchorHandlePosition(self) -> None:
    """
    Calls Qt's 'void QtVirtualKeyboard::DesktopInputSelectionControl::
    updateAnchorHandlePosition()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtvirtualkeyboard-desktopinputselectioncontrol.html
    """
    #  void QtVirtualKeyboard::DesktopInputSelectionControl::
    #      updateAnchorHandlePosition()
    self.uglySide.call(
        'ritual_ZN17QtVirtualKeyboard28DesktopInputSelectionControl26update'
        'AnchorHandlePositionEv',
    )

  def updateCursorHandlePosition(self) -> None:
    """
    Calls Qt's 'void QtVirtualKeyboard::DesktopInputSelectionControl::
    updateCursorHandlePosition()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtvirtualkeyboard-desktopinputselectioncontrol.html
    """
    #  void QtVirtualKeyboard::DesktopInputSelectionControl::
    #      updateCursorHandlePosition()
    self.uglySide.call(
        'ritual_ZN17QtVirtualKeyboard28DesktopInputSelectionControl26update'
        'CursorHandlePositionEv',
    )

  def updateVisibility(self) -> None:
    """
    Calls Qt's 'void
    QtVirtualKeyboard::DesktopInputSelectionControl::updateVisibility()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtvirtualkeyboard-desktopinputselectioncontrol.html
    """
    #  void
    #      QtVirtualKeyboard::DesktopInputSelectionControl::updateVisibility(
    #      )
    self.uglySide.call(
        'ritual_ZN17QtVirtualKeyboard28DesktopInputSelectionControl16update'
        'VisibilityEv',
    )

  def reloadGraphics(self) -> None:
    """
    Calls Qt's 'void
    QtVirtualKeyboard::DesktopInputSelectionControl::reloadGraphics()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtvirtualkeyboard-desktopinputselectioncontrol.html
    """
    #  void QtVirtualKeyboard::DesktopInputSelectionControl::reloadGraphics()
    self.uglySide.call(
        'ritual_ZN17QtVirtualKeyboard28DesktopInputSelectionControl14reload'
        'GraphicsEv',
    )

  @overload(QObject, QEvent)
  @overload(QObject, NoneType)
  @overload(NoneType, QEvent)
  @overload(NoneType, NoneType)
  def eventFilter(
      self,
      object: Optional[QObject],
      event: Optional[QEvent],
  ) -> bool:
    """
    Calls Qt's 'bool
    QtVirtualKeyboard::DesktopInputSelectionControl::eventFilter(QObject
    *object, QEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtvirtualkeyboard-desktopinputselectioncontrol.html

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QtVirtualKeyboard::DesktopInputSelectionControl::eventFilter(
    #      QObject *object, QEvent *event)
    ritual = (
        'ritual_ZN17QtVirtualKeyboard28DesktopInputSelectionControl11eventF'
        'ilterEP7QObjectP6QEvent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QtVirtualKeyboard28DesktopInputSelectionControl11'
          'eventFilterEP7QObjectP6QEvent')
    return self.uglySide.call(
        ritual, self._addressOf(object, 'QObject'), self._addressOf(event),
    )
