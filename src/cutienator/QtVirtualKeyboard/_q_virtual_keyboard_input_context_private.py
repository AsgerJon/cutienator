"""
QVirtualKeyboardInputContextPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtVirtualKeyboard/6.12.0/QtVirtualKeyboard/private/qvirtualkeyboardinputcontext_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QVirtualKeyboardInputContextPrivate to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList, QObject, QSet, QStringList
from ..QtGui import QInputMethod, QInputMethodEvent
from . import QtVirtualKeyboard

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QEvent, QMetaObject, QPointF, QRectF, QUrl
  from . import QVirtualKeyboardInputContext, QVirtualKeyboardObserver
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEvent = WAIT['QEvent']
  QPointF = WAIT['QPointF']
  QRectF = WAIT['QRectF']
  QUrl = WAIT['QUrl']
  QVirtualKeyboardInputContext = WAIT['QVirtualKeyboardInputContext']
  QVirtualKeyboardObserver = WAIT['QVirtualKeyboardObserver']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QVirtualKeyboardInputContextPrivate(QObject):
  """
  The cute side of Qt's QVirtualKeyboardInputContextPrivate: a plain Python
  object standing in front of one C++ QVirtualKeyboardInputContextPrivate.

  It is built on the cute 'QObject', as Qt's
  QVirtualKeyboardInputContextPrivate is built on Qt's QObject, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QVirtualKeyboardInputContextPrivate that has a
  ritual and that Python can call so far, 48 names in all: 'metaObject',
  'tr', 'q_func', 'init', 'focus', 'setFocus', 'keyboardRectangle',
  'setKeyboardRectangle', 'previewRectangle', 'setPreviewRectangle',
  'previewVisible', 'setPreviewVisible', 'locale', 'setLocale', 'inputItem',
  'shiftHandler', 'shadow', 'setKeyboardObserver', 'fileExists',
  'hasEnterKeyAction', 'registerInputPanel', 'contains',
  'keyboardFunctionKey', 'focusChanged', 'keyboardRectangleChanged',
  'previewRectangleChanged', 'previewVisibleChanged', 'localeChanged',
  'inputItemChanged', 'navigationKeyPressed', 'navigationKeyReleased',
  'hideInputPanel', 'updateAvailableLocales', 'forceCursorPosition',
  'onInputItemChanged', 'sendPreedit', 'sendInputMethodEvent', 'reset',
  'commit', 'update', 'invokeAction', 'maybeCloseOnReturn', 'filterEvent',
  'addSelectionAttribute', 'testAttribute', 'findAttribute', 'isEmptyState',
  'updateSelectionControlVisible'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QVirtualKeyboardInputContextPrivate
  that Python can read are attributes, 29 in all: 'q_ptr',
  'platformInputContext', 'inputEngine', '_shiftHandler', 'inputPanel',
  'dimmer', 'keyboardRect', 'previewRect', '_previewVisible', 'animating',
  '_focus', 'stateFlags', 'cursorPosition', 'anchorPosition',
  'forceAnchorPosition', '_forceCursorPosition', 'inputMethodHints',
  'preeditText', 'preeditTextAttributes', 'surroundingText', 'selectedText',
  'anchorRectangle', 'cursorRectangle', 'selectionControlVisible',
  'anchorRectIntersectsClipRect', 'cursorRectIntersectsClipRect',
  'activeNavigationKeys', 'activeKeys', 'keyboardObserver'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QVirtualKeyboardInputContextPrivate::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int
    QVirtualKeyboardInputContextPrivate::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'const QVirtualKeyboardInputContext
    *QVirtualKeyboardInputContextPrivate::q_func() const': takes in Python
    what 'QVirtualKeyboardInputContext
    *QVirtualKeyboardInputContextPrivate::q_func()' takes.
  - Qt's 'void
    QVirtualKeyboardInputContextPrivate::qt_qmlMarker_uncreatable()': one of
    Qt's own inner workings.
  - Qt's 'QVirtualKeyboardInputContextPrivate::
    ~QVirtualKeyboardInputContextPrivate()': the destructor: Python never
    removes a C++ QVirtualKeyboardInputContextPrivate.
  - Qt's 'void QVirtualKeyboardInputContextPrivate::setState(const State
    &state)': names 'QVirtualKeyboardInputContextPrivate::State', which has
    no cute class yet.
  - Qt's 'void QVirtualKeyboardInputContextPrivate::clearState(const State
    &state)': names 'QVirtualKeyboardInputContextPrivate::State', which has
    no cute class yet.
  - Qt's 'bool QVirtualKeyboardInputContextPrivate::testState(const State
    &state) const': names 'QVirtualKeyboardInputContextPrivate::State', which
    has no cute class yet.
  - Qt's 'writes the data member QPointer<QObject>
    QVirtualKeyboardInputContextPrivate::inputPanel': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickItem>
    QVirtualKeyboardInputContextPrivate::dimmer': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QVirtualKeyboardObserver>
    QVirtualKeyboardInputContextPrivate::keyboardObserver': a data member of
    a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 59 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QVirtualKeyboardInputContextPrivate is created at the first use,
    not by 'QVirtualKeyboardInputContextPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QVirtualKeyboardInputContextPrivate.
  - Qt tells when it has removed the C++ QVirtualKeyboardInputContextPrivate.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QVirtualKeyboardInputContextPrivate that has no cute
    function yet, 'clearState', 'setState', 'testState', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QVirtualKeyboardInputContextPrivate, each a
  #  class in here as in C++, and the names Qt has for the combinations of
  #  its flags enums.

  class QmlIsUncreatable(CuteNum, scoped=True):
    """
    The enum 'QVirtualKeyboardInputContextPrivate::QmlIsUncreatable' of Qt,
    with the 1 names Qt gives in it. C++ keeps these names inside the enum,
    so the class that holds the enum does not have them.
    """

    yes = Kee[int](1)

  class State(CuteFlags, scoped=True):
    """
    The flags enum 'QVirtualKeyboardInputContextPrivate::State' of Qt, with
    the 6 names Qt gives in it. Qt names the type of its combinations
    'QVirtualKeyboardInputContextPrivate::StateFlags'. C++ keeps these names
    inside the enum, so the class that holds the enum does not have them.
    """

    Reselect = 0x1
    InputMethodEvent = 0x2
    KeyEvent = 0x4
    InputMethodClick = 0x8
    SyncShadowInput = 0x10
    SetFocus = 0x20

  StateFlags = State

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
    Calls Qt's 'QString QVirtualKeyboardInputContextPrivate::tr(const char
    *s, const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html#tr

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
    #  QString QVirtualKeyboardInputContextPrivate::tr(const char *s, const
    #      char *c, int n)
    return Rituals.callFrom(
        'QtVirtualKeyboard',
        'ritual_ZN35QVirtualKeyboardInputContextPrivate2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QVirtualKeyboardInputContextPrivate'
  #  The signals Qt declares in QVirtualKeyboardInputContextPrivate, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = (
      'focusChanged', 'keyboardRectangleChanged', 'previewRectangleChanged',
      'previewVisibleChanged', 'localeChanged', 'inputItemChanged',
      'navigationKeyPressed', 'navigationKeyReleased',
  )

  #  A C++ QVirtualKeyboardInputContextPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QVirtualKeyboardInputContextPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QVirtualKeyboardInputContextPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  q_ptr = Field()
  platformInputContext = Field()
  inputEngine = Field()
  _shiftHandler = Field()
  inputPanel = Field()
  dimmer = Field()
  keyboardRect = Field()
  previewRect = Field()
  _previewVisible = Field()
  animating = Field()
  _focus = Field()
  stateFlags = Field()
  cursorPosition = Field()
  anchorPosition = Field()
  forceAnchorPosition = Field()
  _forceCursorPosition = Field()
  inputMethodHints = Field()
  preeditText = Field()
  preeditTextAttributes = Field()
  surroundingText = Field()
  selectedText = Field()
  anchorRectangle = Field()
  cursorRectangle = Field()
  selectionControlVisible = Field()
  anchorRectIntersectsClipRect = Field()
  cursorRectIntersectsClipRect = Field()
  activeNavigationKeys = Field()
  activeKeys = Field()
  keyboardObserver = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QVirtualKeyboardInputContext]:
    """
    Reads Qt's data member 'QVirtualKeyboardInputContext *
    QVirtualKeyboardInputContextPrivate::q_ptr'.
    """
    #  reads the data member QVirtualKeyboardInputContext *
    #      QVirtualKeyboardInputContextPrivate::q_ptr
    address = self.uglySide.call(
        'ritual_get_35QVirtualKeyboardInputContextPrivate5q_ptr',
    )
    from . import QVirtualKeyboardInputContext
    return QVirtualKeyboardInputContext._cuteAt(address)

  @platformInputContext.GET
  def _getPlatformInputContext(
      self,
  ) -> Optional[QtVirtualKeyboard.PlatformInputContext]:
    """
    Reads Qt's data member 'QtVirtualKeyboard::PlatformInputContext *
    QVirtualKeyboardInputContextPrivate::platformInputContext'.
    """
    #  reads the data member QtVirtualKeyboard::PlatformInputContext *
    #      QVirtualKeyboardInputContextPrivate::platformInputContext
    address = self.uglySide.call(
        'ritual_get_35QVirtualKeyboardInputContextPrivate20platformInputCon'
        'text',
    )
    return QtVirtualKeyboard.PlatformInputContext._cuteAt(address)

  @inputEngine.GET
  def _getInputEngine(self) -> Optional[QVirtualKeyboardInputEngine]:
    """
    Reads Qt's data member 'QVirtualKeyboardInputEngine *
    QVirtualKeyboardInputContextPrivate::inputEngine'.
    """
    #  reads the data member QVirtualKeyboardInputEngine *
    #      QVirtualKeyboardInputContextPrivate::inputEngine
    address = self.uglySide.call(
        'ritual_get_35QVirtualKeyboardInputContextPrivate11inputEngine',
    )
    from . import QVirtualKeyboardInputEngine
    return QVirtualKeyboardInputEngine._cuteAt(address)

  @_shiftHandler.GET
  def _getShiftHandler(self) -> Optional[QtVirtualKeyboard.ShiftHandler]:
    """
    Reads Qt's data member 'QtVirtualKeyboard::ShiftHandler *
    QVirtualKeyboardInputContextPrivate::_shiftHandler'.
    """
    #  reads the data member QtVirtualKeyboard::ShiftHandler *
    #      QVirtualKeyboardInputContextPrivate::_shiftHandler
    address = self.uglySide.call(
        'ritual_get_35QVirtualKeyboardInputContextPrivate13_shiftHandler',
    )
    return QtVirtualKeyboard.ShiftHandler._cuteAt(address)

  @inputPanel.GET
  def _getInputPanel(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QPointer<QObject>
    QVirtualKeyboardInputContextPrivate::inputPanel'.
    """
    #  reads the data member QPointer<QObject>
    #      QVirtualKeyboardInputContextPrivate::inputPanel
    address = self.uglySide.call(
        'ritual_get_35QVirtualKeyboardInputContextPrivate10inputPanel',
    )
    return QObject._cuteAt(address)

  @dimmer.GET
  def _getDimmer(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QPointer<QQuickItem>
    QVirtualKeyboardInputContextPrivate::dimmer'.
    """
    #  reads the data member QPointer<QQuickItem>
    #      QVirtualKeyboardInputContextPrivate::dimmer
    address = self.uglySide.call(
        'ritual_get_35QVirtualKeyboardInputContextPrivate6dimmer',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  @keyboardRect.GET
  def _getKeyboardRect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF
    QVirtualKeyboardInputContextPrivate::keyboardRect' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QVirtualKeyboardInputContextPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRectF
    #      QVirtualKeyboardInputContextPrivate::keyboardRect
    address = self.uglySide.call(
        'ritual_get_35QVirtualKeyboardInputContextPrivate12keyboardRect',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @previewRect.GET
  def _getPreviewRect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF
    QVirtualKeyboardInputContextPrivate::previewRect' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QVirtualKeyboardInputContextPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QRectF
    #      QVirtualKeyboardInputContextPrivate::previewRect
    address = self.uglySide.call(
        'ritual_get_35QVirtualKeyboardInputContextPrivate11previewRect',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @_previewVisible.GET
  def _getPreviewVisible(self) -> bool:
    """
    Reads Qt's data member 'bool
    QVirtualKeyboardInputContextPrivate::_previewVisible'.
    """
    #  reads the data member bool
    #      QVirtualKeyboardInputContextPrivate::_previewVisible
    return self.uglySide.call(
        'ritual_get_35QVirtualKeyboardInputContextPrivate15_previewVisible',
    )

  @animating.GET
  def _getAnimating(self) -> bool:
    """
    Reads Qt's data member 'bool
    QVirtualKeyboardInputContextPrivate::animating'.
    """
    #  reads the data member bool
    #      QVirtualKeyboardInputContextPrivate::animating
    return self.uglySide.call(
        'ritual_get_35QVirtualKeyboardInputContextPrivate9animating',
    )

  @_focus.GET
  def _getFocus(self) -> bool:
    """
    Reads Qt's data member 'bool
    QVirtualKeyboardInputContextPrivate::_focus'.
    """
    #  reads the data member bool QVirtualKeyboardInputContextPrivate::_focus
    return self.uglySide.call(
        'ritual_get_35QVirtualKeyboardInputContextPrivate6_focus',
    )

  @stateFlags.GET
  def _getStateFlags(self) -> StateFlags:
    """
    Reads Qt's data member 'QVirtualKeyboardInputContextPrivate::StateFlags
    QVirtualKeyboardInputContextPrivate::stateFlags'.
    """
    #  reads the data member StateFlags
    #      QVirtualKeyboardInputContextPrivate::stateFlags
    return QVirtualKeyboardInputContextPrivate.StateFlags(self.uglySide.call(
        'ritual_get_35QVirtualKeyboardInputContextPrivate10stateFlags',
    ))

  @cursorPosition.GET
  def _getCursorPosition(self) -> int:
    """
    Reads Qt's data member 'int
    QVirtualKeyboardInputContextPrivate::cursorPosition'.
    """
    #  reads the data member int
    #      QVirtualKeyboardInputContextPrivate::cursorPosition
    return self.uglySide.call(
        'ritual_get_35QVirtualKeyboardInputContextPrivate14cursorPosition',
    )

  @anchorPosition.GET
  def _getAnchorPosition(self) -> int:
    """
    Reads Qt's data member 'int
    QVirtualKeyboardInputContextPrivate::anchorPosition'.
    """
    #  reads the data member int
    #      QVirtualKeyboardInputContextPrivate::anchorPosition
    return self.uglySide.call(
        'ritual_get_35QVirtualKeyboardInputContextPrivate14anchorPosition',
    )

  @forceAnchorPosition.GET
  def _getForceAnchorPosition(self) -> int:
    """
    Reads Qt's data member 'int
    QVirtualKeyboardInputContextPrivate::forceAnchorPosition'.
    """
    #  reads the data member int
    #      QVirtualKeyboardInputContextPrivate::forceAnchorPosition
    return self.uglySide.call(
        'ritual_get_35QVirtualKeyboardInputContextPrivate19forceAnchorPosit'
        'ion',
    )

  @_forceCursorPosition.GET
  def _getForceCursorPosition(self) -> int:
    """
    Reads Qt's data member 'int
    QVirtualKeyboardInputContextPrivate::_forceCursorPosition'.
    """
    #  reads the data member int
    #      QVirtualKeyboardInputContextPrivate::_forceCursorPosition
    return self.uglySide.call(
        'ritual_get_35QVirtualKeyboardInputContextPrivate20_forceCursorPosi'
        'tion',
    )

  @inputMethodHints.GET
  def _getInputMethodHints(self) -> Qt.InputMethodHints:
    """
    Reads Qt's data member 'Qt::InputMethodHints
    QVirtualKeyboardInputContextPrivate::inputMethodHints'.
    """
    #  reads the data member Qt::InputMethodHints
    #      QVirtualKeyboardInputContextPrivate::inputMethodHints
    return Qt.InputMethodHints(self.uglySide.call(
        'ritual_get_35QVirtualKeyboardInputContextPrivate16inputMethodHints',
    ))

  @preeditText.GET
  def _getPreeditText(self) -> str:
    """
    Reads Qt's data member 'QString
    QVirtualKeyboardInputContextPrivate::preeditText'.
    """
    #  reads the data member QString
    #      QVirtualKeyboardInputContextPrivate::preeditText
    return self.uglySide.call(
        'ritual_get_35QVirtualKeyboardInputContextPrivate11preeditText',
    )

  @preeditTextAttributes.GET
  def _getPreeditTextAttributes(self) -> QList[QInputMethodEvent.Attribute]:
    """
    Reads Qt's data member 'QList<QInputMethodEvent::Attribute>
    QVirtualKeyboardInputContextPrivate::preeditTextAttributes' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QVirtualKeyboardInputContextPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QList<QInputMethodEvent::Attribute>
    #      QVirtualKeyboardInputContextPrivate::preeditTextAttributes
    address = self.uglySide.call(
        'ritual_get_35QVirtualKeyboardInputContextPrivate21preeditTextAttri'
        'butes',
    )
    return QList[QInputMethodEvent.Attribute]._cuteInside(address, self)

  @surroundingText.GET
  def _getSurroundingText(self) -> str:
    """
    Reads Qt's data member 'QString
    QVirtualKeyboardInputContextPrivate::surroundingText'.
    """
    #  reads the data member QString
    #      QVirtualKeyboardInputContextPrivate::surroundingText
    return self.uglySide.call(
        'ritual_get_35QVirtualKeyboardInputContextPrivate15surroundingText',
    )

  @selectedText.GET
  def _getSelectedText(self) -> str:
    """
    Reads Qt's data member 'QString
    QVirtualKeyboardInputContextPrivate::selectedText'.
    """
    #  reads the data member QString
    #      QVirtualKeyboardInputContextPrivate::selectedText
    return self.uglySide.call(
        'ritual_get_35QVirtualKeyboardInputContextPrivate12selectedText',
    )

  @anchorRectangle.GET
  def _getAnchorRectangle(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF
    QVirtualKeyboardInputContextPrivate::anchorRectangle' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QVirtualKeyboardInputContextPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRectF
    #      QVirtualKeyboardInputContextPrivate::anchorRectangle
    address = self.uglySide.call(
        'ritual_get_35QVirtualKeyboardInputContextPrivate15anchorRectangle',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @cursorRectangle.GET
  def _getCursorRectangle(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF
    QVirtualKeyboardInputContextPrivate::cursorRectangle' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QVirtualKeyboardInputContextPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRectF
    #      QVirtualKeyboardInputContextPrivate::cursorRectangle
    address = self.uglySide.call(
        'ritual_get_35QVirtualKeyboardInputContextPrivate15cursorRectangle',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @selectionControlVisible.GET
  def _getSelectionControlVisible(self) -> bool:
    """
    Reads Qt's data member 'bool
    QVirtualKeyboardInputContextPrivate::selectionControlVisible'.
    """
    #  reads the data member bool
    #      QVirtualKeyboardInputContextPrivate::selectionControlVisible
    return self.uglySide.call(
        'ritual_get_35QVirtualKeyboardInputContextPrivate23selectionControl'
        'Visible',
    )

  @anchorRectIntersectsClipRect.GET
  def _getAnchorRectIntersectsClipRect(self) -> bool:
    """
    Reads Qt's data member 'bool
    QVirtualKeyboardInputContextPrivate::anchorRectIntersectsClipRect'.
    """
    #  reads the data member bool
    #      QVirtualKeyboardInputContextPrivate::anchorRectIntersectsClipRect
    return self.uglySide.call(
        'ritual_get_35QVirtualKeyboardInputContextPrivate28anchorRectInters'
        'ectsClipRect',
    )

  @cursorRectIntersectsClipRect.GET
  def _getCursorRectIntersectsClipRect(self) -> bool:
    """
    Reads Qt's data member 'bool
    QVirtualKeyboardInputContextPrivate::cursorRectIntersectsClipRect'.
    """
    #  reads the data member bool
    #      QVirtualKeyboardInputContextPrivate::cursorRectIntersectsClipRect
    return self.uglySide.call(
        'ritual_get_35QVirtualKeyboardInputContextPrivate28cursorRectInters'
        'ectsClipRect',
    )

  @activeNavigationKeys.GET
  def _getActiveNavigationKeys(self) -> QSet[int]:
    """
    Reads Qt's data member 'QSet<int>
    QVirtualKeyboardInputContextPrivate::activeNavigationKeys' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QVirtualKeyboardInputContextPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSet<int>
    #      QVirtualKeyboardInputContextPrivate::activeNavigationKeys
    address = self.uglySide.call(
        'ritual_get_35QVirtualKeyboardInputContextPrivate20activeNavigation'
        'Keys',
    )
    return QSet[int]._cuteInside(address, self)

  @activeKeys.GET
  def _getActiveKeys(self) -> QSet['quint32']:
    """
    Reads Qt's data member 'QSet<quint32>
    QVirtualKeyboardInputContextPrivate::activeKeys' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QVirtualKeyboardInputContextPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QSet<quint32>
    #      QVirtualKeyboardInputContextPrivate::activeKeys
    address = self.uglySide.call(
        'ritual_get_35QVirtualKeyboardInputContextPrivate10activeKeys',
    )
    return QSet['quint32']._cuteInside(address, self)

  @keyboardObserver.GET
  def _getKeyboardObserver(self) -> Optional[QVirtualKeyboardObserver]:
    """
    Reads Qt's data member 'QPointer<QVirtualKeyboardObserver>
    QVirtualKeyboardInputContextPrivate::keyboardObserver'.
    """
    #  reads the data member QPointer<QVirtualKeyboardObserver>
    #      QVirtualKeyboardInputContextPrivate::keyboardObserver
    address = self.uglySide.call(
        'ritual_get_35QVirtualKeyboardInputContextPrivate16keyboardObserver',
    )
    from . import QVirtualKeyboardObserver
    return QVirtualKeyboardObserver._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QVirtualKeyboardInputContextPrivate::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QVirtualKeyboardInputContextPrivate::metaObject()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK35QVirtualKeyboardInputContextPrivate10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def focus(self) -> bool:
    """
    Calls Qt's 'bool QVirtualKeyboardInputContextPrivate::focus() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html#focus
    """
    #  bool QVirtualKeyboardInputContextPrivate::focus() const
    return self.uglySide.call(
        'ritual_ZNK35QVirtualKeyboardInputContextPrivate5focusEv',
    )

  def keyboardRectangle(self) -> QRectF:
    """
    Calls Qt's 'QRectF
    QVirtualKeyboardInputContextPrivate::keyboardRectangle() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QVirtualKeyboardInputContextPrivate::keyboardRectangle() const
    address = self.uglySide.call(
        'ritual_ZNK35QVirtualKeyboardInputContextPrivate17keyboardRectangle'
        'Ev',
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def previewRectangle(self) -> QRectF:
    """
    Calls Qt's 'QRectF
    QVirtualKeyboardInputContextPrivate::previewRectangle() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QVirtualKeyboardInputContextPrivate::previewRectangle() const
    address = self.uglySide.call(
        'ritual_ZNK35QVirtualKeyboardInputContextPrivate16previewRectangleE'
        'v',
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def previewVisible(self) -> bool:
    """
    Calls Qt's 'bool QVirtualKeyboardInputContextPrivate::previewVisible()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html
    """
    #  bool QVirtualKeyboardInputContextPrivate::previewVisible() const
    return self.uglySide.call(
        'ritual_ZNK35QVirtualKeyboardInputContextPrivate14previewVisibleEv',
    )

  def locale(self) -> str:
    """
    Calls Qt's 'QString QVirtualKeyboardInputContextPrivate::locale() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html#locale

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QVirtualKeyboardInputContextPrivate::locale() const
    return self.uglySide.call(
        'ritual_ZNK35QVirtualKeyboardInputContextPrivate6localeEv',
    )

  def inputItem(self) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QVirtualKeyboardInputContextPrivate::inputItem()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html#inputItem

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QVirtualKeyboardInputContextPrivate::inputItem() const
    address = self.uglySide.call(
        'ritual_ZNK35QVirtualKeyboardInputContextPrivate9inputItemEv',
    )
    return QObject._cuteAt(address)

  def shiftHandler(self) -> Optional[QtVirtualKeyboard.ShiftHandler]:
    """
    Calls Qt's 'QtVirtualKeyboard::ShiftHandler
    *QVirtualKeyboardInputContextPrivate::shiftHandler() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html

    Returns
    -------

    Optional[QtVirtualKeyboard.ShiftHandler]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QtVirtualKeyboard::ShiftHandler
    #      *QVirtualKeyboardInputContextPrivate::shiftHandler() const
    address = self.uglySide.call(
        'ritual_ZNK35QVirtualKeyboardInputContextPrivate12shiftHandlerEv',
    )
    return QtVirtualKeyboard.ShiftHandler._cuteAt(address)

  def shadow(self) -> Optional[QtVirtualKeyboard.ShadowInputContext]:
    """
    Calls Qt's 'QtVirtualKeyboard::ShadowInputContext
    *QVirtualKeyboardInputContextPrivate::shadow() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html#shadow

    Returns
    -------

    Optional[QtVirtualKeyboard.ShadowInputContext]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QtVirtualKeyboard::ShadowInputContext
    #      *QVirtualKeyboardInputContextPrivate::shadow() const
    address = self.uglySide.call(
        'ritual_ZNK35QVirtualKeyboardInputContextPrivate6shadowEv',
    )
    return QtVirtualKeyboard.ShadowInputContext._cuteAt(address)

  @overload(QObject)
  @overload(NoneType)
  def hasEnterKeyAction(self, item: Optional[QObject]) -> bool:
    """
    Calls Qt's 'bool
    QVirtualKeyboardInputContextPrivate::hasEnterKeyAction(QObject *item)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html

    Parameters
    ----------

    item : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QVirtualKeyboardInputContextPrivate::hasEnterKeyAction(QObject
    #      *item) const
    return self.uglySide.call(
        'ritual_ZNK35QVirtualKeyboardInputContextPrivate17hasEnterKeyAction'
        'EP7QObject',
        self._addressOf(item, 'QObject'),
    )

  @overload(QPointF)
  def contains(self, point: QPointF) -> bool:
    """
    Calls Qt's 'bool QVirtualKeyboardInputContextPrivate::contains(const
    QPointF &point) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html#contains

    Parameters
    ----------

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  bool QVirtualKeyboardInputContextPrivate::contains(const QPointF
    #      &point) const
    return self.uglySide.call(
        'ritual_ZNK35QVirtualKeyboardInputContextPrivate8containsERK7QPoint'
        'F',
        self._valueOf(point, 'QPointF'),
    )

  @overload(QtVirtualKeyboard.KeyboardFunction)
  def keyboardFunctionKey(
      self,
      keyboardFunction: QtVirtualKeyboard.KeyboardFunction,
  ) -> QtVirtualKeyboard.KeyboardFunctionKey:
    """
    Calls Qt's 'QtVirtualKeyboard::KeyboardFunctionKey
    QVirtualKeyboardInputContextPrivate::keyboardFunctionKey(
    QtVirtualKeyboard::KeyboardFunction keyboardFunction) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html

    Parameters
    ----------

    keyboardFunction : QtVirtualKeyboard.KeyboardFunction
      Passed on as its number.

    Returns
    -------

    QtVirtualKeyboard.KeyboardFunctionKey
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QtVirtualKeyboard.KeyboardFunctionKey(number)' gives.
    """
    #  QtVirtualKeyboard::KeyboardFunctionKey
    #      QVirtualKeyboardInputContextPrivate::keyboardFunctionKey(
    #      QtVirtualKeyboard::KeyboardFunction keyboardFunction) const
    return QtVirtualKeyboard.KeyboardFunctionKey(self.uglySide.call(
        'ritual_ZNK35QVirtualKeyboardInputContextPrivate19keyboardFunctionK'
        'eyEN17QtVirtualKeyboard16KeyboardFunctionE',
        keyboardFunction.value,
    ))

  @overload(
      QList[QInputMethodEvent.Attribute], QInputMethodEvent.AttributeType,
  )
  def testAttribute(
      self,
      attributes: QList[QInputMethodEvent.Attribute],
      attributeType: QInputMethodEvent.AttributeType,
  ) -> bool:
    """
    Calls Qt's 'bool QVirtualKeyboardInputContextPrivate::testAttribute(const
    QList<QInputMethodEvent::Attribute> &attributes,
    QInputMethodEvent::AttributeType attributeType) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html

    Parameters
    ----------

    attributes : QList[QInputMethodEvent.Attribute]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    attributeType : QInputMethodEvent.AttributeType
      Passed on as its number.
    """
    #  bool QVirtualKeyboardInputContextPrivate::testAttribute(const
    #      QList<QInputMethodEvent::Attribute> &attributes,
    #      QInputMethodEvent::AttributeType attributeType) const
    return self.uglySide.call(
        'ritual_ZNK35QVirtualKeyboardInputContextPrivate13testAttributeERK5'
        'QListIN17QInputMethodEvent9AttributeEENS1_13AttributeTypeE',
        self._valueOf(attributes), attributeType.value,
    )

  @overload(
      QList[QInputMethodEvent.Attribute], QInputMethodEvent.AttributeType,
  )
  def findAttribute(
      self,
      attributes: QList[QInputMethodEvent.Attribute],
      attributeType: QInputMethodEvent.AttributeType,
  ) -> int:
    """
    Calls Qt's 'int QVirtualKeyboardInputContextPrivate::findAttribute(const
    QList<QInputMethodEvent::Attribute> &attributes,
    QInputMethodEvent::AttributeType attributeType) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html

    Parameters
    ----------

    attributes : QList[QInputMethodEvent.Attribute]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    attributeType : QInputMethodEvent.AttributeType
      Passed on as its number.
    """
    #  int QVirtualKeyboardInputContextPrivate::findAttribute(const
    #      QList<QInputMethodEvent::Attribute> &attributes,
    #      QInputMethodEvent::AttributeType attributeType) const
    return self.uglySide.call(
        'ritual_ZNK35QVirtualKeyboardInputContextPrivate13findAttributeERK5'
        'QListIN17QInputMethodEvent9AttributeEENS1_13AttributeTypeE',
        self._valueOf(attributes), attributeType.value,
    )

  def isEmptyState(self) -> bool:
    """
    Calls Qt's 'bool QVirtualKeyboardInputContextPrivate::isEmptyState()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html
    """
    #  bool QVirtualKeyboardInputContextPrivate::isEmptyState() const
    return self.uglySide.call(
        'ritual_ZNK35QVirtualKeyboardInputContextPrivate12isEmptyStateEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.SET
  def _setQ_ptr(self, value: QVirtualKeyboardInputContext) -> None:
    """
    Writes Qt's data member 'QVirtualKeyboardInputContext *
    QVirtualKeyboardInputContextPrivate::q_ptr'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QVirtualKeyboardInputContext
    if not isinstance(value, (QVirtualKeyboardInputContext, NoneType)):
      raise TypeException(
          'q_ptr', value, QVirtualKeyboardInputContext, NoneType)
    #  writes the data member QVirtualKeyboardInputContext *
    #      QVirtualKeyboardInputContextPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_35QVirtualKeyboardInputContextPrivate5q_ptr',
        self._addressOf(value),
    )

  @platformInputContext.SET
  def _setPlatformInputContext(
      self,
      value: QtVirtualKeyboard.PlatformInputContext,
  ) -> None:
    """
    Writes Qt's data member 'QtVirtualKeyboard::PlatformInputContext *
    QVirtualKeyboardInputContextPrivate::platformInputContext'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QtVirtualKeyboard.PlatformInputContext, NoneType)):
      raise TypeException(
          'platformInputContext', value, QtVirtualKeyboard.PlatformInputContext, NoneType)
    #  writes the data member QtVirtualKeyboard::PlatformInputContext *
    #      QVirtualKeyboardInputContextPrivate::platformInputContext
    self.uglySide.call(
        'ritual_set_35QVirtualKeyboardInputContextPrivate20platformInputCon'
        'text',
        self._addressOf(value),
    )

  @inputEngine.SET
  def _setInputEngine(self, value: QVirtualKeyboardInputEngine) -> None:
    """
    Writes Qt's data member 'QVirtualKeyboardInputEngine *
    QVirtualKeyboardInputContextPrivate::inputEngine'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QVirtualKeyboardInputEngine
    if not isinstance(value, (QVirtualKeyboardInputEngine, NoneType)):
      raise TypeException(
          'inputEngine', value, QVirtualKeyboardInputEngine, NoneType)
    #  writes the data member QVirtualKeyboardInputEngine *
    #      QVirtualKeyboardInputContextPrivate::inputEngine
    self.uglySide.call(
        'ritual_set_35QVirtualKeyboardInputContextPrivate11inputEngine',
        self._addressOf(value),
    )

  @_shiftHandler.SET
  def _setShiftHandler(self, value: QtVirtualKeyboard.ShiftHandler) -> None:
    """
    Writes Qt's data member 'QtVirtualKeyboard::ShiftHandler *
    QVirtualKeyboardInputContextPrivate::_shiftHandler'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QtVirtualKeyboard.ShiftHandler, NoneType)):
      raise TypeException(
          '_shiftHandler', value, QtVirtualKeyboard.ShiftHandler, NoneType)
    #  writes the data member QtVirtualKeyboard::ShiftHandler *
    #      QVirtualKeyboardInputContextPrivate::_shiftHandler
    self.uglySide.call(
        'ritual_set_35QVirtualKeyboardInputContextPrivate13_shiftHandler',
        self._addressOf(value),
    )

  @keyboardRect.SET
  def _setKeyboardRect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF
    QVirtualKeyboardInputContextPrivate::keyboardRect'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('keyboardRect', value, QRectF)
    #  writes the data member QRectF
    #      QVirtualKeyboardInputContextPrivate::keyboardRect
    self.uglySide.call(
        'ritual_set_35QVirtualKeyboardInputContextPrivate12keyboardRect',
        self._valueOf(value),
    )

  @previewRect.SET
  def _setPreviewRect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF
    QVirtualKeyboardInputContextPrivate::previewRect'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('previewRect', value, QRectF)
    #  writes the data member QRectF
    #      QVirtualKeyboardInputContextPrivate::previewRect
    self.uglySide.call(
        'ritual_set_35QVirtualKeyboardInputContextPrivate11previewRect',
        self._valueOf(value),
    )

  @_previewVisible.SET
  def _setPreviewVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QVirtualKeyboardInputContextPrivate::_previewVisible'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('_previewVisible', value, bool)
    #  writes the data member bool
    #      QVirtualKeyboardInputContextPrivate::_previewVisible
    self.uglySide.call(
        'ritual_set_35QVirtualKeyboardInputContextPrivate15_previewVisible',
        value,
    )

  @animating.SET
  def _setAnimating(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QVirtualKeyboardInputContextPrivate::animating'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('animating', value, bool)
    #  writes the data member bool
    #      QVirtualKeyboardInputContextPrivate::animating
    self.uglySide.call(
        'ritual_set_35QVirtualKeyboardInputContextPrivate9animating', value,
    )

  @_focus.SET
  def _setFocus(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QVirtualKeyboardInputContextPrivate::_focus'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('_focus', value, bool)
    #  writes the data member bool
    #      QVirtualKeyboardInputContextPrivate::_focus
    self.uglySide.call(
        'ritual_set_35QVirtualKeyboardInputContextPrivate6_focus', value,
    )

  @stateFlags.SET
  def _setStateFlags(self, value: StateFlags) -> None:
    """
    Writes Qt's data member 'QVirtualKeyboardInputContextPrivate::StateFlags
    QVirtualKeyboardInputContextPrivate::stateFlags'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QVirtualKeyboardInputContextPrivate.StateFlags):
      raise TypeException(
          'stateFlags', value, QVirtualKeyboardInputContextPrivate.StateFlags)
    #  writes the data member StateFlags
    #      QVirtualKeyboardInputContextPrivate::stateFlags
    self.uglySide.call(
        'ritual_set_35QVirtualKeyboardInputContextPrivate10stateFlags',
        value.value,
    )

  @cursorPosition.SET
  def _setCursorPosition(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QVirtualKeyboardInputContextPrivate::cursorPosition'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('cursorPosition', value, int)
    #  writes the data member int
    #      QVirtualKeyboardInputContextPrivate::cursorPosition
    self.uglySide.call(
        'ritual_set_35QVirtualKeyboardInputContextPrivate14cursorPosition',
        value,
    )

  @anchorPosition.SET
  def _setAnchorPosition(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QVirtualKeyboardInputContextPrivate::anchorPosition'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('anchorPosition', value, int)
    #  writes the data member int
    #      QVirtualKeyboardInputContextPrivate::anchorPosition
    self.uglySide.call(
        'ritual_set_35QVirtualKeyboardInputContextPrivate14anchorPosition',
        value,
    )

  @forceAnchorPosition.SET
  def _setForceAnchorPosition(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QVirtualKeyboardInputContextPrivate::forceAnchorPosition'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('forceAnchorPosition', value, int)
    #  writes the data member int
    #      QVirtualKeyboardInputContextPrivate::forceAnchorPosition
    self.uglySide.call(
        'ritual_set_35QVirtualKeyboardInputContextPrivate19forceAnchorPosit'
        'ion',
        value,
    )

  @_forceCursorPosition.SET
  def _setForceCursorPosition(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QVirtualKeyboardInputContextPrivate::_forceCursorPosition'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('_forceCursorPosition', value, int)
    #  writes the data member int
    #      QVirtualKeyboardInputContextPrivate::_forceCursorPosition
    self.uglySide.call(
        'ritual_set_35QVirtualKeyboardInputContextPrivate20_forceCursorPosi'
        'tion',
        value,
    )

  @inputMethodHints.SET
  def _setInputMethodHints(self, value: Qt.InputMethodHints) -> None:
    """
    Writes Qt's data member 'Qt::InputMethodHints
    QVirtualKeyboardInputContextPrivate::inputMethodHints'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.InputMethodHints):
      raise TypeException('inputMethodHints', value, Qt.InputMethodHints)
    #  writes the data member Qt::InputMethodHints
    #      QVirtualKeyboardInputContextPrivate::inputMethodHints
    self.uglySide.call(
        'ritual_set_35QVirtualKeyboardInputContextPrivate16inputMethodHints',
        value.value,
    )

  @preeditText.SET
  def _setPreeditText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QVirtualKeyboardInputContextPrivate::preeditText'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('preeditText', value, str)
    #  writes the data member QString
    #      QVirtualKeyboardInputContextPrivate::preeditText
    self.uglySide.call(
        'ritual_set_35QVirtualKeyboardInputContextPrivate11preeditText',
        value,
    )

  @preeditTextAttributes.SET
  def _setPreeditTextAttributes(
      self,
      value: QList[QInputMethodEvent.Attribute],
  ) -> None:
    """
    Writes Qt's data member 'QList<QInputMethodEvent::Attribute>
    QVirtualKeyboardInputContextPrivate::preeditTextAttributes'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QInputMethodEvent.Attribute](value)
    if not isinstance(value, QList[QInputMethodEvent.Attribute]):
      raise TypeException(
          'preeditTextAttributes', value, QList[QInputMethodEvent.Attribute])
    #  writes the data member QList<QInputMethodEvent::Attribute>
    #      QVirtualKeyboardInputContextPrivate::preeditTextAttributes
    self.uglySide.call(
        'ritual_set_35QVirtualKeyboardInputContextPrivate21preeditTextAttri'
        'butes',
        self._valueOf(value),
    )

  @surroundingText.SET
  def _setSurroundingText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QVirtualKeyboardInputContextPrivate::surroundingText'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('surroundingText', value, str)
    #  writes the data member QString
    #      QVirtualKeyboardInputContextPrivate::surroundingText
    self.uglySide.call(
        'ritual_set_35QVirtualKeyboardInputContextPrivate15surroundingText',
        value,
    )

  @selectedText.SET
  def _setSelectedText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QVirtualKeyboardInputContextPrivate::selectedText'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('selectedText', value, str)
    #  writes the data member QString
    #      QVirtualKeyboardInputContextPrivate::selectedText
    self.uglySide.call(
        'ritual_set_35QVirtualKeyboardInputContextPrivate12selectedText',
        value,
    )

  @anchorRectangle.SET
  def _setAnchorRectangle(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF
    QVirtualKeyboardInputContextPrivate::anchorRectangle'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('anchorRectangle', value, QRectF)
    #  writes the data member QRectF
    #      QVirtualKeyboardInputContextPrivate::anchorRectangle
    self.uglySide.call(
        'ritual_set_35QVirtualKeyboardInputContextPrivate15anchorRectangle',
        self._valueOf(value),
    )

  @cursorRectangle.SET
  def _setCursorRectangle(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF
    QVirtualKeyboardInputContextPrivate::cursorRectangle'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('cursorRectangle', value, QRectF)
    #  writes the data member QRectF
    #      QVirtualKeyboardInputContextPrivate::cursorRectangle
    self.uglySide.call(
        'ritual_set_35QVirtualKeyboardInputContextPrivate15cursorRectangle',
        self._valueOf(value),
    )

  @selectionControlVisible.SET
  def _setSelectionControlVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QVirtualKeyboardInputContextPrivate::selectionControlVisible'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('selectionControlVisible', value, bool)
    #  writes the data member bool
    #      QVirtualKeyboardInputContextPrivate::selectionControlVisible
    self.uglySide.call(
        'ritual_set_35QVirtualKeyboardInputContextPrivate23selectionControl'
        'Visible',
        value,
    )

  @anchorRectIntersectsClipRect.SET
  def _setAnchorRectIntersectsClipRect(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QVirtualKeyboardInputContextPrivate::anchorRectIntersectsClipRect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('anchorRectIntersectsClipRect', value, bool)
    #  writes the data member bool
    #      QVirtualKeyboardInputContextPrivate::anchorRectIntersectsClipRect
    self.uglySide.call(
        'ritual_set_35QVirtualKeyboardInputContextPrivate28anchorRectInters'
        'ectsClipRect',
        value,
    )

  @cursorRectIntersectsClipRect.SET
  def _setCursorRectIntersectsClipRect(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QVirtualKeyboardInputContextPrivate::cursorRectIntersectsClipRect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('cursorRectIntersectsClipRect', value, bool)
    #  writes the data member bool
    #      QVirtualKeyboardInputContextPrivate::cursorRectIntersectsClipRect
    self.uglySide.call(
        'ritual_set_35QVirtualKeyboardInputContextPrivate28cursorRectInters'
        'ectsClipRect',
        value,
    )

  @activeNavigationKeys.SET
  def _setActiveNavigationKeys(self, value: QSet[int]) -> None:
    """
    Writes Qt's data member 'QSet<int>
    QVirtualKeyboardInputContextPrivate::activeNavigationKeys'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet[int](value)
    if not isinstance(value, QSet[int]):
      raise TypeException('activeNavigationKeys', value, QSet[int])
    #  writes the data member QSet<int>
    #      QVirtualKeyboardInputContextPrivate::activeNavigationKeys
    self.uglySide.call(
        'ritual_set_35QVirtualKeyboardInputContextPrivate20activeNavigation'
        'Keys',
        self._valueOf(value),
    )

  @activeKeys.SET
  def _setActiveKeys(self, value: QSet['quint32']) -> None:
    """
    Writes Qt's data member 'QSet<quint32>
    QVirtualKeyboardInputContextPrivate::activeKeys'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet['quint32'](value)
    if not isinstance(value, QSet['quint32']):
      raise TypeException('activeKeys', value, QSet['quint32'])
    #  writes the data member QSet<quint32>
    #      QVirtualKeyboardInputContextPrivate::activeKeys
    self.uglySide.call(
        'ritual_set_35QVirtualKeyboardInputContextPrivate10activeKeys',
        self._valueOf(value),
    )

  @overload(bool)
  def setFocus(self, focus: bool) -> None:
    """
    Calls Qt's 'void QVirtualKeyboardInputContextPrivate::setFocus(bool
    focus)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html#setFocus

    Parameters
    ----------

    focus : bool
      Passed on as it is.
    """
    #  void QVirtualKeyboardInputContextPrivate::setFocus(bool focus)
    self.uglySide.call(
        'ritual_ZN35QVirtualKeyboardInputContextPrivate8setFocusEb', focus,
    )

  @overload(QRectF)
  def setKeyboardRectangle(self, rectangle: QRectF) -> None:
    """
    Calls Qt's 'void
    QVirtualKeyboardInputContextPrivate::setKeyboardRectangle(QRectF
    rectangle)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html

    Parameters
    ----------

    rectangle : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QVirtualKeyboardInputContextPrivate::setKeyboardRectangle(QRectF
    #      rectangle)
    self.uglySide.call(
        'ritual_ZN35QVirtualKeyboardInputContextPrivate20setKeyboardRectang'
        'leE6QRectF',
        self._valueOf(rectangle),
    )

  @overload(QRectF)
  def setPreviewRectangle(self, rectangle: QRectF) -> None:
    """
    Calls Qt's 'void
    QVirtualKeyboardInputContextPrivate::setPreviewRectangle(QRectF
    rectangle)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html

    Parameters
    ----------

    rectangle : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QVirtualKeyboardInputContextPrivate::setPreviewRectangle(QRectF
    #      rectangle)
    self.uglySide.call(
        'ritual_ZN35QVirtualKeyboardInputContextPrivate19setPreviewRectangl'
        'eE6QRectF',
        self._valueOf(rectangle),
    )

  @overload(bool)
  def setPreviewVisible(self, visible: bool) -> None:
    """
    Calls Qt's 'void
    QVirtualKeyboardInputContextPrivate::setPreviewVisible(bool visible)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html

    Parameters
    ----------

    visible : bool
      Passed on as it is.
    """
    #  void QVirtualKeyboardInputContextPrivate::setPreviewVisible(bool
    #      visible)
    self.uglySide.call(
        'ritual_ZN35QVirtualKeyboardInputContextPrivate17setPreviewVisibleE'
        'b',
        visible,
    )

  @overload(str)
  def setLocale(self, locale: str) -> None:
    """
    Calls Qt's 'void QVirtualKeyboardInputContextPrivate::setLocale(const
    QString &locale)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html#setLocale

    Parameters
    ----------

    locale : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QVirtualKeyboardInputContextPrivate::setLocale(const QString
    #      &locale)
    self.uglySide.call(
        'ritual_ZN35QVirtualKeyboardInputContextPrivate9setLocaleERK7QStrin'
        'g',
        locale,
    )

  @overload(QVirtualKeyboardObserver)
  @overload(NoneType)
  def setKeyboardObserver(
      self,
      keyboardObserver: Optional[QVirtualKeyboardObserver],
  ) -> None:
    """
    Calls Qt's 'void
    QVirtualKeyboardInputContextPrivate::setKeyboardObserver(
    QVirtualKeyboardObserver *keyboardObserver)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html

    Parameters
    ----------

    keyboardObserver : Optional[QVirtualKeyboardObserver]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QVirtualKeyboardInputContextPrivate::setKeyboardObserver(
    #      QVirtualKeyboardObserver *keyboardObserver)
    self.uglySide.call(
        'ritual_ZN35QVirtualKeyboardInputContextPrivate19setKeyboardObserve'
        'rEP24QVirtualKeyboardObserver',
        self._addressOf(keyboardObserver),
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

  @overload(QVirtualKeyboardInputContext)
  @overload(NoneType)
  def __init__(self, q_ptr: Optional[QVirtualKeyboardInputContext]) -> None:
    """
    Notes what was given, for Qt's 'QVirtualKeyboardInputContextPrivate::
    QVirtualKeyboardInputContextPrivate(QVirtualKeyboardInputContext
    *q_ptr)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html

    Parameters
    ----------

    q_ptr : Optional[QVirtualKeyboardInputContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QVirtualKeyboardInputContextPrivate::
    #      QVirtualKeyboardInputContextPrivate(QVirtualKeyboardInputContext
    #      *q_ptr)
    self._noteCreation(
        QVirtualKeyboardInputContextPrivate, lambda: Rituals.callFrom(
            'QtVirtualKeyboard',
            'ritual_ZN35QVirtualKeyboardInputContextPrivateC1EP28QVirtualKe'
            'yboardInputContext',
            self._addressOf(q_ptr),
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

  def q_func(self) -> Optional[QVirtualKeyboardInputContext]:
    """
    Calls Qt's 'QVirtualKeyboardInputContext
    *QVirtualKeyboardInputContextPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html#q_func

    Returns
    -------

    Optional[QVirtualKeyboardInputContext]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QVirtualKeyboardInputContext
    #      *QVirtualKeyboardInputContextPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN35QVirtualKeyboardInputContextPrivate6q_funcEv',
    )
    from . import QVirtualKeyboardInputContext
    return QVirtualKeyboardInputContext._cuteAt(address)

  def init(self) -> None:
    """
    Calls Qt's 'void QVirtualKeyboardInputContextPrivate::init()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html#init
    """
    #  void QVirtualKeyboardInputContextPrivate::init()
    self.uglySide.call(
        'ritual_ZN35QVirtualKeyboardInputContextPrivate4initEv',
    )

  @overload(QUrl)
  def fileExists(self, fileUrl: QUrl) -> bool:
    """
    Calls Qt's 'bool QVirtualKeyboardInputContextPrivate::fileExists(const
    QUrl &fileUrl)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html

    Parameters
    ----------

    fileUrl : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  bool QVirtualKeyboardInputContextPrivate::fileExists(const QUrl
    #      &fileUrl)
    return self.uglySide.call(
        'ritual_ZN35QVirtualKeyboardInputContextPrivate10fileExistsERK4QUrl',
        self._valueOf(fileUrl),
    )

  @overload(QObject)
  @overload(NoneType)
  def registerInputPanel(self, inputPanel: Optional[QObject]) -> None:
    """
    Calls Qt's 'void
    QVirtualKeyboardInputContextPrivate::registerInputPanel(QObject
    *inputPanel)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html

    Parameters
    ----------

    inputPanel : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QVirtualKeyboardInputContextPrivate::registerInputPanel(QObject
    #      *inputPanel)
    self.uglySide.call(
        'ritual_ZN35QVirtualKeyboardInputContextPrivate18registerInputPanel'
        'EP7QObject',
        self._addressOf(inputPanel, 'QObject'),
    )

  def focusChanged(self) -> None:
    """
    Calls Qt's 'void QVirtualKeyboardInputContextPrivate::focusChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html
    """
    #  void QVirtualKeyboardInputContextPrivate::focusChanged()
    self.uglySide.call(
        'ritual_ZN35QVirtualKeyboardInputContextPrivate12focusChangedEv',
    )

  def keyboardRectangleChanged(self) -> None:
    """
    Calls Qt's 'void
    QVirtualKeyboardInputContextPrivate::keyboardRectangleChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html
    """
    #  void QVirtualKeyboardInputContextPrivate::keyboardRectangleChanged()
    self.uglySide.call(
        'ritual_ZN35QVirtualKeyboardInputContextPrivate24keyboardRectangleC'
        'hangedEv',
    )

  def previewRectangleChanged(self) -> None:
    """
    Calls Qt's 'void
    QVirtualKeyboardInputContextPrivate::previewRectangleChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html
    """
    #  void QVirtualKeyboardInputContextPrivate::previewRectangleChanged()
    self.uglySide.call(
        'ritual_ZN35QVirtualKeyboardInputContextPrivate23previewRectangleCh'
        'angedEv',
    )

  def previewVisibleChanged(self) -> None:
    """
    Calls Qt's 'void
    QVirtualKeyboardInputContextPrivate::previewVisibleChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html
    """
    #  void QVirtualKeyboardInputContextPrivate::previewVisibleChanged()
    self.uglySide.call(
        'ritual_ZN35QVirtualKeyboardInputContextPrivate21previewVisibleChan'
        'gedEv',
    )

  def localeChanged(self) -> None:
    """
    Calls Qt's 'void QVirtualKeyboardInputContextPrivate::localeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html
    """
    #  void QVirtualKeyboardInputContextPrivate::localeChanged()
    self.uglySide.call(
        'ritual_ZN35QVirtualKeyboardInputContextPrivate13localeChangedEv',
    )

  def inputItemChanged(self) -> None:
    """
    Calls Qt's 'void
    QVirtualKeyboardInputContextPrivate::inputItemChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html
    """
    #  void QVirtualKeyboardInputContextPrivate::inputItemChanged()
    self.uglySide.call(
        'ritual_ZN35QVirtualKeyboardInputContextPrivate16inputItemChangedEv',
    )

  @overload(int, bool)
  def navigationKeyPressed(self, key: int, isAutoRepeat: bool) -> None:
    """
    Calls Qt's 'void
    QVirtualKeyboardInputContextPrivate::navigationKeyPressed(int key, bool
    isAutoRepeat)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html

    Parameters
    ----------

    key : int
      Passed on as it is.

    isAutoRepeat : bool
      Passed on as it is.
    """
    #  void QVirtualKeyboardInputContextPrivate::navigationKeyPressed(int
    #      key, bool isAutoRepeat)
    self.uglySide.call(
        'ritual_ZN35QVirtualKeyboardInputContextPrivate20navigationKeyPress'
        'edEib',
        key, isAutoRepeat,
    )

  @overload(int, bool)
  def navigationKeyReleased(self, key: int, isAutoRepeat: bool) -> None:
    """
    Calls Qt's 'void
    QVirtualKeyboardInputContextPrivate::navigationKeyReleased(int key, bool
    isAutoRepeat)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html

    Parameters
    ----------

    key : int
      Passed on as it is.

    isAutoRepeat : bool
      Passed on as it is.
    """
    #  void QVirtualKeyboardInputContextPrivate::navigationKeyReleased(int
    #      key, bool isAutoRepeat)
    self.uglySide.call(
        'ritual_ZN35QVirtualKeyboardInputContextPrivate21navigationKeyRelea'
        'sedEib',
        key, isAutoRepeat,
    )

  def hideInputPanel(self) -> None:
    """
    Calls Qt's 'void QVirtualKeyboardInputContextPrivate::hideInputPanel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html
    """
    #  void QVirtualKeyboardInputContextPrivate::hideInputPanel()
    self.uglySide.call(
        'ritual_ZN35QVirtualKeyboardInputContextPrivate14hideInputPanelEv',
    )

  @overload(QStringList)
  def updateAvailableLocales(self, availableLocales: QStringList) -> None:
    """
    Calls Qt's 'void
    QVirtualKeyboardInputContextPrivate::updateAvailableLocales(const
    QStringList &availableLocales)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html

    Parameters
    ----------

    availableLocales : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QVirtualKeyboardInputContextPrivate::updateAvailableLocales(const
    #      QStringList &availableLocales)
    self.uglySide.call(
        'ritual_ZN35QVirtualKeyboardInputContextPrivate22updateAvailableLoc'
        'alesERK5QListI7QStringE',
        self._valueOf(availableLocales),
    )

  @overload(int, int)
  def forceCursorPosition(
      self,
      anchorPosition: int,
      cursorPosition: int,
  ) -> None:
    """
    Calls Qt's 'void
    QVirtualKeyboardInputContextPrivate::forceCursorPosition(int
    anchorPosition, int cursorPosition)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html

    Parameters
    ----------

    anchorPosition : int
      Passed on as it is.

    cursorPosition : int
      Passed on as it is.
    """
    #  void QVirtualKeyboardInputContextPrivate::forceCursorPosition(int
    #      anchorPosition, int cursorPosition)
    self.uglySide.call(
        'ritual_ZN35QVirtualKeyboardInputContextPrivate19forceCursorPositio'
        'nEii',
        anchorPosition, cursorPosition,
    )

  def onInputItemChanged(self) -> None:
    """
    Calls Qt's 'void
    QVirtualKeyboardInputContextPrivate::onInputItemChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html
    """
    #  void QVirtualKeyboardInputContextPrivate::onInputItemChanged()
    self.uglySide.call(
        'ritual_ZN35QVirtualKeyboardInputContextPrivate18onInputItemChanged'
        'Ev',
    )

  @overload(str, QList[QInputMethodEvent.Attribute], int, int)
  def sendPreedit(
      self,
      text: str,
      attributes: QList[QInputMethodEvent.Attribute],
      replaceFrom: int,
      replaceLength: int,
  ) -> None:
    """
    Calls Qt's 'void QVirtualKeyboardInputContextPrivate::sendPreedit(const
    QString &text, const QList<QInputMethodEvent::Attribute> &attributes, int
    replaceFrom, int replaceLength)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    attributes : QList[QInputMethodEvent.Attribute]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    replaceFrom : int
      Passed on as it is.

    replaceLength : int
      Passed on as it is.
    """
    #  void QVirtualKeyboardInputContextPrivate::sendPreedit(const QString
    #      &text, const QList<QInputMethodEvent::Attribute> &attributes, int
    #      replaceFrom, int replaceLength)
    self.uglySide.call(
        'ritual_ZN35QVirtualKeyboardInputContextPrivate11sendPreeditERK7QSt'
        'ringRK5QListIN17QInputMethodEvent9AttributeEEii',
        text, self._valueOf(attributes), replaceFrom, replaceLength,
    )

  @overload(QInputMethodEvent)
  @overload(NoneType)
  def sendInputMethodEvent(self, event: Optional[QInputMethodEvent]) -> None:
    """
    Calls Qt's 'void
    QVirtualKeyboardInputContextPrivate::sendInputMethodEvent(
    QInputMethodEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html

    Parameters
    ----------

    event : Optional[QInputMethodEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QVirtualKeyboardInputContextPrivate::sendInputMethodEvent(
    #      QInputMethodEvent *event)
    self.uglySide.call(
        'ritual_ZN35QVirtualKeyboardInputContextPrivate20sendInputMethodEve'
        'ntEP17QInputMethodEvent',
        self._addressOf(event),
    )

  def reset(self) -> None:
    """
    Calls Qt's 'void QVirtualKeyboardInputContextPrivate::reset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html#reset
    """
    #  void QVirtualKeyboardInputContextPrivate::reset()
    self.uglySide.call(
        'ritual_ZN35QVirtualKeyboardInputContextPrivate5resetEv',
    )

  def commit(self) -> None:
    """
    Calls Qt's 'void QVirtualKeyboardInputContextPrivate::commit()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html#commit
    """
    #  void QVirtualKeyboardInputContextPrivate::commit()
    self.uglySide.call(
        'ritual_ZN35QVirtualKeyboardInputContextPrivate6commitEv',
    )

  @overload(Qt.InputMethodQueries)
  def update(self, queries: Qt.InputMethodQueries) -> None:
    """
    Calls Qt's 'void
    QVirtualKeyboardInputContextPrivate::update(Qt::InputMethodQueries
    queries)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html#update

    Parameters
    ----------

    queries : Qt.InputMethodQueries
      Passed on as its number.
    """
    #  void
    #      QVirtualKeyboardInputContextPrivate::update(Qt::InputMethodQueries
    #      queries)
    self.uglySide.call(
        'ritual_ZN35QVirtualKeyboardInputContextPrivate6updateE6QFlagsIN2Qt'
        '16InputMethodQueryEE',
        queries.value,
    )

  @overload(QInputMethod.Action, int)
  def invokeAction(
      self,
      action: QInputMethod.Action,
      cursorPosition: int,
  ) -> None:
    """
    Calls Qt's 'void
    QVirtualKeyboardInputContextPrivate::invokeAction(QInputMethod::Action
    action, int cursorPosition)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html

    Parameters
    ----------

    action : QInputMethod.Action
      Passed on as its number.

    cursorPosition : int
      Passed on as it is.
    """
    #  void QVirtualKeyboardInputContextPrivate::invokeAction(QInputMethod::
    #      Action action, int cursorPosition)
    self.uglySide.call(
        'ritual_ZN35QVirtualKeyboardInputContextPrivate12invokeActionEN12QI'
        'nputMethod6ActionEi',
        action.value, cursorPosition,
    )

  def maybeCloseOnReturn(self) -> None:
    """
    Calls Qt's 'void
    QVirtualKeyboardInputContextPrivate::maybeCloseOnReturn()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html
    """
    #  void QVirtualKeyboardInputContextPrivate::maybeCloseOnReturn()
    self.uglySide.call(
        'ritual_ZN35QVirtualKeyboardInputContextPrivate18maybeCloseOnReturn'
        'Ev',
    )

  @overload(QEvent)
  @overload(NoneType)
  def filterEvent(self, event: Optional[QEvent]) -> bool:
    """
    Calls Qt's 'bool QVirtualKeyboardInputContextPrivate::filterEvent(const
    QEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html

    Parameters
    ----------

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QVirtualKeyboardInputContextPrivate::filterEvent(const QEvent
    #      *event)
    return self.uglySide.call(
        'ritual_ZN35QVirtualKeyboardInputContextPrivate11filterEventEPK6QEv'
        'ent',
        self._addressOf(event),
    )

  @overload(QList[QInputMethodEvent.Attribute])
  def addSelectionAttribute(
      self,
      attributes: QList[QInputMethodEvent.Attribute],
  ) -> QList[QInputMethodEvent.Attribute]:
    """
    Calls Qt's 'void
    QVirtualKeyboardInputContextPrivate::addSelectionAttribute(
    QList<QInputMethodEvent::Attribute> &attributes)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html

    Parameters
    ----------

    attributes : QList[QInputMethodEvent.Attribute]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    Returns
    -------

    QList[QInputMethodEvent.Attribute]
      What Qt left in 'attributes', in that order.
    """
    #  void QVirtualKeyboardInputContextPrivate::addSelectionAttribute(
    #      QList<QInputMethodEvent::Attribute> &attributes)
    self.uglySide.call(
        'ritual_ZN35QVirtualKeyboardInputContextPrivate21addSelectionAttrib'
        'uteER5QListIN17QInputMethodEvent9AttributeEE',
        self._valueOf(attributes),
    )
    return attributes

  @overload(bool)
  def updateSelectionControlVisible(self, inputPanelVisible: bool) -> None:
    """
    Calls Qt's 'void
    QVirtualKeyboardInputContextPrivate::updateSelectionControlVisible(bool
    inputPanelVisible)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvirtualkeyboardinputcontextprivate.html

    Parameters
    ----------

    inputPanelVisible : bool
      Passed on as it is.
    """
    #  void QVirtualKeyboardInputContextPrivate::
    #      updateSelectionControlVisible(bool inputPanelVisible)
    self.uglySide.call(
        'ritual_ZN35QVirtualKeyboardInputContextPrivate29updateSelectionCon'
        'trolVisibleEb',
        inputPanelVisible,
    )

  @staticmethod
  def clearState(*__, **_) -> Never:
    """
    Qt's 'void QVirtualKeyboardInputContextPrivate::clearState(const State
    &state)': names 'QVirtualKeyboardInputContextPrivate::State', which has
    no cute class yet.
    """
    raise NotImplementedError(
        "'QVirtualKeyboardInputContextPrivate.clearState' has no cute "
        "function yet. Qt's 'void "
        "QVirtualKeyboardInputContextPrivate::clearState(const State "
        "&state)': names 'QVirtualKeyboardInputContextPrivate::State', "
        "which has no cute class yet.")

  @staticmethod
  def setState(*__, **_) -> Never:
    """
    Qt's 'void QVirtualKeyboardInputContextPrivate::setState(const State
    &state)': names 'QVirtualKeyboardInputContextPrivate::State', which has
    no cute class yet.
    """
    raise NotImplementedError(
        "'QVirtualKeyboardInputContextPrivate.setState' has no cute "
        "function yet. Qt's 'void "
        "QVirtualKeyboardInputContextPrivate::setState(const State "
        "&state)': names 'QVirtualKeyboardInputContextPrivate::State', "
        "which has no cute class yet.")

  @staticmethod
  def testState(*__, **_) -> Never:
    """
    Qt's 'bool QVirtualKeyboardInputContextPrivate::testState(const State
    &state) const': names 'QVirtualKeyboardInputContextPrivate::State', which
    has no cute class yet.
    """
    raise NotImplementedError(
        "'QVirtualKeyboardInputContextPrivate.testState' has no cute "
        "function yet. Qt's 'bool "
        "QVirtualKeyboardInputContextPrivate::testState(const State &state) "
        "const': names 'QVirtualKeyboardInputContextPrivate::State', which "
        "has no cute class yet.")
