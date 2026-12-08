"""
QQuickTextControlPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquicktextcontrol_p_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickTextControlPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import Qt, QObjectPrivate
from ..QtGui import QTextCursor

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QPointF, QRectF
  from ..QtGui import QKeyEvent, QMouseEvent
  from . import QQuickTextControl
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QKeyEvent = WAIT['QKeyEvent']
  QMouseEvent = WAIT['QMouseEvent']
  QPointF = WAIT['QPointF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickTextControlPrivate(QObjectPrivate):
  """
  The cute side of Qt's QQuickTextControlPrivate: a plain Python object
  standing in front of one C++ QQuickTextControlPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QQuickTextControlPrivate
  is built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickTextControlPrivate that has a ritual and that
  Python can call so far, 9 names in all: 'q_func', 'setCursorPosition',
  'setClipboardSelection', 'rectForPosition', 'keyReleaseEvent',
  'sendMouseEventToInputContext', 'isPreediting', 'commitPreedit',
  'cancelPreedit'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's QQuickTextControlPrivate that Python can read are
  attributes, 34 in all: 'tripleClickPoint', 'mousePressPos',
  'lastCharFormat', 'doc', 'cursor', 'selectedWordOnDoubleClick',
  'selectedBlockOnTripleClick', 'anchorOnMousePress', 'linkToCopy',
  'hoveredLink', 'blockWithMarkerUnderMousePress',
  'timestampAtLastDoubleClick', 'preeditCursor', 'interactionFlags',
  'cursorOn', 'cursorIsFocusIndicator', 'mousePressed', 'lastSelectionState',
  'ignoreAutomaticScrollbarAdjustement', 'overwriteMode', 'acceptRichText',
  'cursorVisible', 'cursorBlinkingEnabled', 'hasFocus',
  'hadSelectionOnMousePress', 'wordSelectionEnabled', 'hasImState',
  'cursorRectangleChanged', 'hoveredMarker', 'selectByTouchDrag',
  'imSelectionAfterPress', 'beingEdited', 'lastSelectionStart',
  'lastSelectionEnd'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickTextControl *QQuickTextControlPrivate::q_func() const':
    takes in Python what 'QQuickTextControl
    *QQuickTextControlPrivate::q_func()' takes.

  What has no ritual
  ------------------

  25 of the 37 functions Qt declares: 22 leans on 'QQuickTextControl; 3
  cannot be called and cannot be called through the meta-object and cannot be
  copied.

  What to expect
  --------------

  - The C++ QQuickTextControlPrivate is created at the first use, not by
    'QQuickTextControlPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickTextControlPrivate.
  - Each name of Qt's QQuickTextControlPrivate that has no cute function yet,
    '_q_copyLink', '_q_setCursorAfterUndoRedo',
    '_q_updateCurrentCharFormatAndSelection', '_q_updateCursorPosChanged',
    'activateLinkUnderCursor', 'cursorMoveKeyEvent',
    'extendBlockwiseSelection', 'extendWordwiseSelection', 'focusEvent',
    'hoverEvent', 'inputMethodEvent', 'keyPressEvent',
    'mouseDoubleClickEvent', 'mouseMoveEvent', 'mousePressEvent',
    'mouseReleaseEvent', 'paste', 'repaintCursor',
    'repaintOldAndNewSelection', 'repaintSelection', 'selectionChanged',
    'setBlinkingCursorEnabled', 'setContent', 'updateCurrentCharFormat',
    'updateCursorFlashTime', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickTextControlPrivate'

  #  A C++ QQuickTextControlPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickTextControlPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickTextControlPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  tripleClickPoint = Field()
  mousePressPos = Field()
  lastCharFormat = Field()
  doc = Field()
  cursor = Field()
  selectedWordOnDoubleClick = Field()
  selectedBlockOnTripleClick = Field()
  anchorOnMousePress = Field()
  linkToCopy = Field()
  hoveredLink = Field()
  blockWithMarkerUnderMousePress = Field()
  timestampAtLastDoubleClick = Field()
  preeditCursor = Field()
  interactionFlags = Field()
  cursorOn = Field()
  cursorIsFocusIndicator = Field()
  mousePressed = Field()
  lastSelectionState = Field()
  ignoreAutomaticScrollbarAdjustement = Field()
  overwriteMode = Field()
  acceptRichText = Field()
  cursorVisible = Field()
  cursorBlinkingEnabled = Field()
  hasFocus = Field()
  hadSelectionOnMousePress = Field()
  wordSelectionEnabled = Field()
  hasImState = Field()
  cursorRectangleChanged = Field()
  hoveredMarker = Field()
  selectByTouchDrag = Field()
  imSelectionAfterPress = Field()
  beingEdited = Field()
  lastSelectionStart = Field()
  lastSelectionEnd = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @tripleClickPoint.GET
  def _getTripleClickPoint(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF
    QQuickTextControlPrivate::tripleClickPoint' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickTextControlPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QPointF
    #      QQuickTextControlPrivate::tripleClickPoint
    address = self.uglySide.call(
        'ritual_get_24QQuickTextControlPrivate16tripleClickPoint',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @mousePressPos.GET
  def _getMousePressPos(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QQuickTextControlPrivate::mousePressPos'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickTextControlPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QPointF QQuickTextControlPrivate::mousePressPos
    address = self.uglySide.call(
        'ritual_get_24QQuickTextControlPrivate13mousePressPos',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @lastCharFormat.GET
  def _getLastCharFormat(self) -> QTextCharFormat:
    """
    Reads Qt's data member 'QTextCharFormat
    QQuickTextControlPrivate::lastCharFormat' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickTextControlPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QTextCharFormat
    #      QQuickTextControlPrivate::lastCharFormat
    address = self.uglySide.call(
        'ritual_get_24QQuickTextControlPrivate14lastCharFormat',
    )
    from ..QtGui import QTextCharFormat
    return QTextCharFormat._cuteInside(address, self)

  @doc.GET
  def _getDoc(self) -> Optional[QTextDocument]:
    """
    Reads Qt's data member 'QTextDocument * QQuickTextControlPrivate::doc'.
    """
    #  reads the data member QTextDocument * QQuickTextControlPrivate::doc
    address = self.uglySide.call('ritual_get_24QQuickTextControlPrivate3doc')
    from ..QtGui import QTextDocument
    return QTextDocument._cuteAt(address)

  @cursor.GET
  def _getCursor(self) -> QTextCursor:
    """
    Reads Qt's data member 'QTextCursor QQuickTextControlPrivate::cursor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickTextControlPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QTextCursor QQuickTextControlPrivate::cursor
    address = self.uglySide.call(
        'ritual_get_24QQuickTextControlPrivate6cursor',
    )
    return QTextCursor._cuteInside(address, self)

  @selectedWordOnDoubleClick.GET
  def _getSelectedWordOnDoubleClick(self) -> QTextCursor:
    """
    Reads Qt's data member 'QTextCursor
    QQuickTextControlPrivate::selectedWordOnDoubleClick' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQuickTextControlPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QTextCursor
    #      QQuickTextControlPrivate::selectedWordOnDoubleClick
    address = self.uglySide.call(
        'ritual_get_24QQuickTextControlPrivate25selectedWordOnDoubleClick',
    )
    return QTextCursor._cuteInside(address, self)

  @selectedBlockOnTripleClick.GET
  def _getSelectedBlockOnTripleClick(self) -> QTextCursor:
    """
    Reads Qt's data member 'QTextCursor
    QQuickTextControlPrivate::selectedBlockOnTripleClick' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQuickTextControlPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QTextCursor
    #      QQuickTextControlPrivate::selectedBlockOnTripleClick
    address = self.uglySide.call(
        'ritual_get_24QQuickTextControlPrivate26selectedBlockOnTripleClick',
    )
    return QTextCursor._cuteInside(address, self)

  @anchorOnMousePress.GET
  def _getAnchorOnMousePress(self) -> str:
    """
    Reads Qt's data member 'QString
    QQuickTextControlPrivate::anchorOnMousePress'.
    """
    #  reads the data member QString
    #      QQuickTextControlPrivate::anchorOnMousePress
    return self.uglySide.call(
        'ritual_get_24QQuickTextControlPrivate18anchorOnMousePress',
    )

  @linkToCopy.GET
  def _getLinkToCopy(self) -> str:
    """
    Reads Qt's data member 'QString QQuickTextControlPrivate::linkToCopy'.
    """
    #  reads the data member QString QQuickTextControlPrivate::linkToCopy
    return self.uglySide.call(
        'ritual_get_24QQuickTextControlPrivate10linkToCopy',
    )

  @hoveredLink.GET
  def _getHoveredLink(self) -> str:
    """
    Reads Qt's data member 'QString QQuickTextControlPrivate::hoveredLink'.
    """
    #  reads the data member QString QQuickTextControlPrivate::hoveredLink
    return self.uglySide.call(
        'ritual_get_24QQuickTextControlPrivate11hoveredLink',
    )

  @blockWithMarkerUnderMousePress.GET
  def _getBlockWithMarkerUnderMousePress(self) -> QTextBlock:
    """
    Reads Qt's data member 'QTextBlock
    QQuickTextControlPrivate::blockWithMarkerUnderMousePress' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QQuickTextControlPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QTextBlock
    #      QQuickTextControlPrivate::blockWithMarkerUnderMousePress
    address = self.uglySide.call(
        'ritual_get_24QQuickTextControlPrivate30blockWithMarkerUnderMousePr'
        'ess',
    )
    from ..QtGui import QTextBlock
    return QTextBlock._cuteInside(address, self)

  @timestampAtLastDoubleClick.GET
  def _getTimestampAtLastDoubleClick(self) -> int:
    """
    Reads Qt's data member 'ulong
    QQuickTextControlPrivate::timestampAtLastDoubleClick'.
    """
    #  reads the data member ulong
    #      QQuickTextControlPrivate::timestampAtLastDoubleClick
    return self.uglySide.call(
        'ritual_get_24QQuickTextControlPrivate26timestampAtLastDoubleClick',
    )

  @preeditCursor.GET
  def _getPreeditCursor(self) -> int:
    """
    Reads Qt's data member 'int QQuickTextControlPrivate::preeditCursor'.
    """
    #  reads the data member int QQuickTextControlPrivate::preeditCursor
    return self.uglySide.call(
        'ritual_get_24QQuickTextControlPrivate13preeditCursor',
    )

  @interactionFlags.GET
  def _getInteractionFlags(self) -> Qt.TextInteractionFlags:
    """
    Reads Qt's data member 'Qt::TextInteractionFlags
    QQuickTextControlPrivate::interactionFlags'.
    """
    #  reads the data member Qt::TextInteractionFlags
    #      QQuickTextControlPrivate::interactionFlags
    return Qt.TextInteractionFlags(self.uglySide.call(
        'ritual_get_24QQuickTextControlPrivate16interactionFlags',
    ))

  @cursorOn.GET
  def _getCursorOn(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextControlPrivate::cursorOn'.
    """
    #  reads the data member bool QQuickTextControlPrivate::cursorOn
    return self.uglySide.call(
        'ritual_get_24QQuickTextControlPrivate8cursorOn',
    )

  @cursorIsFocusIndicator.GET
  def _getCursorIsFocusIndicator(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickTextControlPrivate::cursorIsFocusIndicator'.
    """
    #  reads the data member bool
    #      QQuickTextControlPrivate::cursorIsFocusIndicator
    return self.uglySide.call(
        'ritual_get_24QQuickTextControlPrivate22cursorIsFocusIndicator',
    )

  @mousePressed.GET
  def _getMousePressed(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextControlPrivate::mousePressed'.
    """
    #  reads the data member bool QQuickTextControlPrivate::mousePressed
    return self.uglySide.call(
        'ritual_get_24QQuickTextControlPrivate12mousePressed',
    )

  @lastSelectionState.GET
  def _getLastSelectionState(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickTextControlPrivate::lastSelectionState'.
    """
    #  reads the data member bool
    #      QQuickTextControlPrivate::lastSelectionState
    return self.uglySide.call(
        'ritual_get_24QQuickTextControlPrivate18lastSelectionState',
    )

  @ignoreAutomaticScrollbarAdjustement.GET
  def _getIgnoreAutomaticScrollbarAdjustement(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickTextControlPrivate::ignoreAutomaticScrollbarAdjustement'.
    """
    #  reads the data member bool
    #      QQuickTextControlPrivate::ignoreAutomaticScrollbarAdjustement
    return self.uglySide.call(
        'ritual_get_24QQuickTextControlPrivate35ignoreAutomaticScrollbarAdj'
        'ustement',
    )

  @overwriteMode.GET
  def _getOverwriteMode(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextControlPrivate::overwriteMode'.
    """
    #  reads the data member bool QQuickTextControlPrivate::overwriteMode
    return self.uglySide.call(
        'ritual_get_24QQuickTextControlPrivate13overwriteMode',
    )

  @acceptRichText.GET
  def _getAcceptRichText(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextControlPrivate::acceptRichText'.
    """
    #  reads the data member bool QQuickTextControlPrivate::acceptRichText
    return self.uglySide.call(
        'ritual_get_24QQuickTextControlPrivate14acceptRichText',
    )

  @cursorVisible.GET
  def _getCursorVisible(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextControlPrivate::cursorVisible'.
    """
    #  reads the data member bool QQuickTextControlPrivate::cursorVisible
    return self.uglySide.call(
        'ritual_get_24QQuickTextControlPrivate13cursorVisible',
    )

  @cursorBlinkingEnabled.GET
  def _getCursorBlinkingEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickTextControlPrivate::cursorBlinkingEnabled'.
    """
    #  reads the data member bool
    #      QQuickTextControlPrivate::cursorBlinkingEnabled
    return self.uglySide.call(
        'ritual_get_24QQuickTextControlPrivate21cursorBlinkingEnabled',
    )

  @hasFocus.GET
  def _getHasFocus(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextControlPrivate::hasFocus'.
    """
    #  reads the data member bool QQuickTextControlPrivate::hasFocus
    return self.uglySide.call(
        'ritual_get_24QQuickTextControlPrivate8hasFocus',
    )

  @hadSelectionOnMousePress.GET
  def _getHadSelectionOnMousePress(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickTextControlPrivate::hadSelectionOnMousePress'.
    """
    #  reads the data member bool
    #      QQuickTextControlPrivate::hadSelectionOnMousePress
    return self.uglySide.call(
        'ritual_get_24QQuickTextControlPrivate24hadSelectionOnMousePress',
    )

  @wordSelectionEnabled.GET
  def _getWordSelectionEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickTextControlPrivate::wordSelectionEnabled'.
    """
    #  reads the data member bool
    #      QQuickTextControlPrivate::wordSelectionEnabled
    return self.uglySide.call(
        'ritual_get_24QQuickTextControlPrivate20wordSelectionEnabled',
    )

  @hasImState.GET
  def _getHasImState(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextControlPrivate::hasImState'.
    """
    #  reads the data member bool QQuickTextControlPrivate::hasImState
    return self.uglySide.call(
        'ritual_get_24QQuickTextControlPrivate10hasImState',
    )

  @cursorRectangleChanged.GET
  def _getCursorRectangleChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickTextControlPrivate::cursorRectangleChanged'.
    """
    #  reads the data member bool
    #      QQuickTextControlPrivate::cursorRectangleChanged
    return self.uglySide.call(
        'ritual_get_24QQuickTextControlPrivate22cursorRectangleChanged',
    )

  @hoveredMarker.GET
  def _getHoveredMarker(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextControlPrivate::hoveredMarker'.
    """
    #  reads the data member bool QQuickTextControlPrivate::hoveredMarker
    return self.uglySide.call(
        'ritual_get_24QQuickTextControlPrivate13hoveredMarker',
    )

  @selectByTouchDrag.GET
  def _getSelectByTouchDrag(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickTextControlPrivate::selectByTouchDrag'.
    """
    #  reads the data member bool QQuickTextControlPrivate::selectByTouchDrag
    return self.uglySide.call(
        'ritual_get_24QQuickTextControlPrivate17selectByTouchDrag',
    )

  @imSelectionAfterPress.GET
  def _getImSelectionAfterPress(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickTextControlPrivate::imSelectionAfterPress'.
    """
    #  reads the data member bool
    #      QQuickTextControlPrivate::imSelectionAfterPress
    return self.uglySide.call(
        'ritual_get_24QQuickTextControlPrivate21imSelectionAfterPress',
    )

  @beingEdited.GET
  def _getBeingEdited(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextControlPrivate::beingEdited'.
    """
    #  reads the data member bool QQuickTextControlPrivate::beingEdited
    return self.uglySide.call(
        'ritual_get_24QQuickTextControlPrivate11beingEdited',
    )

  @lastSelectionStart.GET
  def _getLastSelectionStart(self) -> int:
    """
    Reads Qt's data member 'int
    QQuickTextControlPrivate::lastSelectionStart'.
    """
    #  reads the data member int QQuickTextControlPrivate::lastSelectionStart
    return self.uglySide.call(
        'ritual_get_24QQuickTextControlPrivate18lastSelectionStart',
    )

  @lastSelectionEnd.GET
  def _getLastSelectionEnd(self) -> int:
    """
    Reads Qt's data member 'int QQuickTextControlPrivate::lastSelectionEnd'.
    """
    #  reads the data member int QQuickTextControlPrivate::lastSelectionEnd
    return self.uglySide.call(
        'ritual_get_24QQuickTextControlPrivate16lastSelectionEnd',
    )

  @overload(int)
  def rectForPosition(self, position: int) -> QRectF:
    """
    Calls Qt's 'QRectF QQuickTextControlPrivate::rectForPosition(int
    position) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextcontrolprivate.html#rectForPosition

    Parameters
    ----------

    position : int
      Passed on as it is.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QQuickTextControlPrivate::rectForPosition(int position) const
    address = self.uglySide.call(
        'ritual_ZNK24QQuickTextControlPrivate15rectForPositionEi', position,
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def isPreediting(self) -> bool:
    """
    Calls Qt's 'bool QQuickTextControlPrivate::isPreediting() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextcontrolprivate.html#isPreediting
    """
    #  bool QQuickTextControlPrivate::isPreediting() const
    return self.uglySide.call(
        'ritual_ZNK24QQuickTextControlPrivate12isPreeditingEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @tripleClickPoint.SET
  def _setTripleClickPoint(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF
    QQuickTextControlPrivate::tripleClickPoint'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('tripleClickPoint', value, QPointF)
    #  writes the data member QPointF
    #      QQuickTextControlPrivate::tripleClickPoint
    self.uglySide.call(
        'ritual_set_24QQuickTextControlPrivate16tripleClickPoint',
        self._valueOf(value, 'QPointF'),
    )

  @mousePressPos.SET
  def _setMousePressPos(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF
    QQuickTextControlPrivate::mousePressPos'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('mousePressPos', value, QPointF)
    #  writes the data member QPointF QQuickTextControlPrivate::mousePressPos
    self.uglySide.call(
        'ritual_set_24QQuickTextControlPrivate13mousePressPos',
        self._valueOf(value, 'QPointF'),
    )

  @lastCharFormat.SET
  def _setLastCharFormat(self, value: QTextCharFormat) -> None:
    """
    Writes Qt's data member 'QTextCharFormat
    QQuickTextControlPrivate::lastCharFormat'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QTextCharFormat
    if not isinstance(value, QTextCharFormat):
      raise TypeException('lastCharFormat', value, QTextCharFormat)
    #  writes the data member QTextCharFormat
    #      QQuickTextControlPrivate::lastCharFormat
    self.uglySide.call(
        'ritual_set_24QQuickTextControlPrivate14lastCharFormat',
        self._valueOf(value),
    )

  @doc.SET
  def _setDoc(self, value: QTextDocument) -> None:
    """
    Writes Qt's data member 'QTextDocument * QQuickTextControlPrivate::doc'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QTextDocument
    if not isinstance(value, (QTextDocument, NoneType)):
      raise TypeException('doc', value, QTextDocument, NoneType)
    #  writes the data member QTextDocument * QQuickTextControlPrivate::doc
    self.uglySide.call(
        'ritual_set_24QQuickTextControlPrivate3doc', self._addressOf(value),
    )

  @cursor.SET
  def _setCursor(self, value: QTextCursor) -> None:
    """
    Writes Qt's data member 'QTextCursor QQuickTextControlPrivate::cursor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QTextCursor):
      raise TypeException('cursor', value, QTextCursor)
    #  writes the data member QTextCursor QQuickTextControlPrivate::cursor
    self.uglySide.call(
        'ritual_set_24QQuickTextControlPrivate6cursor', self._valueOf(value),
    )

  @selectedWordOnDoubleClick.SET
  def _setSelectedWordOnDoubleClick(self, value: QTextCursor) -> None:
    """
    Writes Qt's data member 'QTextCursor
    QQuickTextControlPrivate::selectedWordOnDoubleClick'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QTextCursor):
      raise TypeException('selectedWordOnDoubleClick', value, QTextCursor)
    #  writes the data member QTextCursor
    #      QQuickTextControlPrivate::selectedWordOnDoubleClick
    self.uglySide.call(
        'ritual_set_24QQuickTextControlPrivate25selectedWordOnDoubleClick',
        self._valueOf(value),
    )

  @selectedBlockOnTripleClick.SET
  def _setSelectedBlockOnTripleClick(self, value: QTextCursor) -> None:
    """
    Writes Qt's data member 'QTextCursor
    QQuickTextControlPrivate::selectedBlockOnTripleClick'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QTextCursor):
      raise TypeException('selectedBlockOnTripleClick', value, QTextCursor)
    #  writes the data member QTextCursor
    #      QQuickTextControlPrivate::selectedBlockOnTripleClick
    self.uglySide.call(
        'ritual_set_24QQuickTextControlPrivate26selectedBlockOnTripleClick',
        self._valueOf(value),
    )

  @anchorOnMousePress.SET
  def _setAnchorOnMousePress(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QQuickTextControlPrivate::anchorOnMousePress'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('anchorOnMousePress', value, str)
    #  writes the data member QString
    #      QQuickTextControlPrivate::anchorOnMousePress
    self.uglySide.call(
        'ritual_set_24QQuickTextControlPrivate18anchorOnMousePress', value,
    )

  @linkToCopy.SET
  def _setLinkToCopy(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQuickTextControlPrivate::linkToCopy'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('linkToCopy', value, str)
    #  writes the data member QString QQuickTextControlPrivate::linkToCopy
    self.uglySide.call(
        'ritual_set_24QQuickTextControlPrivate10linkToCopy', value,
    )

  @hoveredLink.SET
  def _setHoveredLink(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQuickTextControlPrivate::hoveredLink'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('hoveredLink', value, str)
    #  writes the data member QString QQuickTextControlPrivate::hoveredLink
    self.uglySide.call(
        'ritual_set_24QQuickTextControlPrivate11hoveredLink', value,
    )

  @blockWithMarkerUnderMousePress.SET
  def _setBlockWithMarkerUnderMousePress(self, value: QTextBlock) -> None:
    """
    Writes Qt's data member 'QTextBlock
    QQuickTextControlPrivate::blockWithMarkerUnderMousePress'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QTextBlock
    if not isinstance(value, QTextBlock):
      raise TypeException(
          'blockWithMarkerUnderMousePress', value, QTextBlock)
    #  writes the data member QTextBlock
    #      QQuickTextControlPrivate::blockWithMarkerUnderMousePress
    self.uglySide.call(
        'ritual_set_24QQuickTextControlPrivate30blockWithMarkerUnderMousePr'
        'ess',
        self._valueOf(value),
    )

  @timestampAtLastDoubleClick.SET
  def _setTimestampAtLastDoubleClick(self, value: int) -> None:
    """
    Writes Qt's data member 'ulong
    QQuickTextControlPrivate::timestampAtLastDoubleClick'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('timestampAtLastDoubleClick', value, int)
    #  writes the data member ulong
    #      QQuickTextControlPrivate::timestampAtLastDoubleClick
    self.uglySide.call(
        'ritual_set_24QQuickTextControlPrivate26timestampAtLastDoubleClick',
        value,
    )

  @preeditCursor.SET
  def _setPreeditCursor(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickTextControlPrivate::preeditCursor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('preeditCursor', value, int)
    #  writes the data member int QQuickTextControlPrivate::preeditCursor
    self.uglySide.call(
        'ritual_set_24QQuickTextControlPrivate13preeditCursor', value,
    )

  @interactionFlags.SET
  def _setInteractionFlags(self, value: Qt.TextInteractionFlags) -> None:
    """
    Writes Qt's data member 'Qt::TextInteractionFlags
    QQuickTextControlPrivate::interactionFlags'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.TextInteractionFlags):
      raise TypeException('interactionFlags', value, Qt.TextInteractionFlags)
    #  writes the data member Qt::TextInteractionFlags
    #      QQuickTextControlPrivate::interactionFlags
    self.uglySide.call(
        'ritual_set_24QQuickTextControlPrivate16interactionFlags',
        value.value,
    )

  @cursorOn.SET
  def _setCursorOn(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextControlPrivate::cursorOn'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('cursorOn', value, bool)
    #  writes the data member bool QQuickTextControlPrivate::cursorOn
    self.uglySide.call(
        'ritual_set_24QQuickTextControlPrivate8cursorOn', value,
    )

  @cursorIsFocusIndicator.SET
  def _setCursorIsFocusIndicator(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickTextControlPrivate::cursorIsFocusIndicator'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('cursorIsFocusIndicator', value, bool)
    #  writes the data member bool
    #      QQuickTextControlPrivate::cursorIsFocusIndicator
    self.uglySide.call(
        'ritual_set_24QQuickTextControlPrivate22cursorIsFocusIndicator',
        value,
    )

  @mousePressed.SET
  def _setMousePressed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextControlPrivate::mousePressed'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('mousePressed', value, bool)
    #  writes the data member bool QQuickTextControlPrivate::mousePressed
    self.uglySide.call(
        'ritual_set_24QQuickTextControlPrivate12mousePressed', value,
    )

  @lastSelectionState.SET
  def _setLastSelectionState(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickTextControlPrivate::lastSelectionState'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('lastSelectionState', value, bool)
    #  writes the data member bool
    #      QQuickTextControlPrivate::lastSelectionState
    self.uglySide.call(
        'ritual_set_24QQuickTextControlPrivate18lastSelectionState', value,
    )

  @ignoreAutomaticScrollbarAdjustement.SET
  def _setIgnoreAutomaticScrollbarAdjustement(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickTextControlPrivate::ignoreAutomaticScrollbarAdjustement'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('ignoreAutomaticScrollbarAdjustement', value, bool)
    #  writes the data member bool
    #      QQuickTextControlPrivate::ignoreAutomaticScrollbarAdjustement
    self.uglySide.call(
        'ritual_set_24QQuickTextControlPrivate35ignoreAutomaticScrollbarAdj'
        'ustement',
        value,
    )

  @overwriteMode.SET
  def _setOverwriteMode(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextControlPrivate::overwriteMode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('overwriteMode', value, bool)
    #  writes the data member bool QQuickTextControlPrivate::overwriteMode
    self.uglySide.call(
        'ritual_set_24QQuickTextControlPrivate13overwriteMode', value,
    )

  @acceptRichText.SET
  def _setAcceptRichText(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextControlPrivate::acceptRichText'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('acceptRichText', value, bool)
    #  writes the data member bool QQuickTextControlPrivate::acceptRichText
    self.uglySide.call(
        'ritual_set_24QQuickTextControlPrivate14acceptRichText', value,
    )

  @cursorVisible.SET
  def _setCursorVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextControlPrivate::cursorVisible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('cursorVisible', value, bool)
    #  writes the data member bool QQuickTextControlPrivate::cursorVisible
    self.uglySide.call(
        'ritual_set_24QQuickTextControlPrivate13cursorVisible', value,
    )

  @cursorBlinkingEnabled.SET
  def _setCursorBlinkingEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickTextControlPrivate::cursorBlinkingEnabled'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('cursorBlinkingEnabled', value, bool)
    #  writes the data member bool
    #      QQuickTextControlPrivate::cursorBlinkingEnabled
    self.uglySide.call(
        'ritual_set_24QQuickTextControlPrivate21cursorBlinkingEnabled',
        value,
    )

  @hasFocus.SET
  def _setHasFocus(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextControlPrivate::hasFocus'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasFocus', value, bool)
    #  writes the data member bool QQuickTextControlPrivate::hasFocus
    self.uglySide.call(
        'ritual_set_24QQuickTextControlPrivate8hasFocus', value,
    )

  @hadSelectionOnMousePress.SET
  def _setHadSelectionOnMousePress(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickTextControlPrivate::hadSelectionOnMousePress'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hadSelectionOnMousePress', value, bool)
    #  writes the data member bool
    #      QQuickTextControlPrivate::hadSelectionOnMousePress
    self.uglySide.call(
        'ritual_set_24QQuickTextControlPrivate24hadSelectionOnMousePress',
        value,
    )

  @wordSelectionEnabled.SET
  def _setWordSelectionEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickTextControlPrivate::wordSelectionEnabled'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('wordSelectionEnabled', value, bool)
    #  writes the data member bool
    #      QQuickTextControlPrivate::wordSelectionEnabled
    self.uglySide.call(
        'ritual_set_24QQuickTextControlPrivate20wordSelectionEnabled', value,
    )

  @hasImState.SET
  def _setHasImState(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextControlPrivate::hasImState'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasImState', value, bool)
    #  writes the data member bool QQuickTextControlPrivate::hasImState
    self.uglySide.call(
        'ritual_set_24QQuickTextControlPrivate10hasImState', value,
    )

  @cursorRectangleChanged.SET
  def _setCursorRectangleChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickTextControlPrivate::cursorRectangleChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('cursorRectangleChanged', value, bool)
    #  writes the data member bool
    #      QQuickTextControlPrivate::cursorRectangleChanged
    self.uglySide.call(
        'ritual_set_24QQuickTextControlPrivate22cursorRectangleChanged',
        value,
    )

  @hoveredMarker.SET
  def _setHoveredMarker(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextControlPrivate::hoveredMarker'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hoveredMarker', value, bool)
    #  writes the data member bool QQuickTextControlPrivate::hoveredMarker
    self.uglySide.call(
        'ritual_set_24QQuickTextControlPrivate13hoveredMarker', value,
    )

  @selectByTouchDrag.SET
  def _setSelectByTouchDrag(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickTextControlPrivate::selectByTouchDrag'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('selectByTouchDrag', value, bool)
    #  writes the data member bool
    #      QQuickTextControlPrivate::selectByTouchDrag
    self.uglySide.call(
        'ritual_set_24QQuickTextControlPrivate17selectByTouchDrag', value,
    )

  @imSelectionAfterPress.SET
  def _setImSelectionAfterPress(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickTextControlPrivate::imSelectionAfterPress'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('imSelectionAfterPress', value, bool)
    #  writes the data member bool
    #      QQuickTextControlPrivate::imSelectionAfterPress
    self.uglySide.call(
        'ritual_set_24QQuickTextControlPrivate21imSelectionAfterPress',
        value,
    )

  @beingEdited.SET
  def _setBeingEdited(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextControlPrivate::beingEdited'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('beingEdited', value, bool)
    #  writes the data member bool QQuickTextControlPrivate::beingEdited
    self.uglySide.call(
        'ritual_set_24QQuickTextControlPrivate11beingEdited', value,
    )

  @lastSelectionStart.SET
  def _setLastSelectionStart(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuickTextControlPrivate::lastSelectionStart'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastSelectionStart', value, int)
    #  writes the data member int
    #      QQuickTextControlPrivate::lastSelectionStart
    self.uglySide.call(
        'ritual_set_24QQuickTextControlPrivate18lastSelectionStart', value,
    )

  @lastSelectionEnd.SET
  def _setLastSelectionEnd(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickTextControlPrivate::lastSelectionEnd'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastSelectionEnd', value, int)
    #  writes the data member int QQuickTextControlPrivate::lastSelectionEnd
    self.uglySide.call(
        'ritual_set_24QQuickTextControlPrivate16lastSelectionEnd', value,
    )

  @overload(QPointF)
  def setCursorPosition(self, pos: QPointF) -> None:
    """
    Calls Qt's 'void QQuickTextControlPrivate::setCursorPosition(const
    QPointF &pos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextcontrolprivate.html#setCursorPosition

    Parameters
    ----------

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QQuickTextControlPrivate::setCursorPosition(const QPointF &pos)
    self.uglySide.call(
        'ritual_ZN24QQuickTextControlPrivate17setCursorPositionERK7QPointF',
        self._valueOf(pos, 'QPointF'),
    )

  @overload(int)
  @overload(int, QTextCursor.MoveMode)
  def setCursorPosition(
      self,
      pos: int,
      mode: QTextCursor.MoveMode = QTextCursor.MoveMode.MoveAnchor,
  ) -> None:
    """
    Calls Qt's 'void QQuickTextControlPrivate::setCursorPosition(int pos,
    QTextCursor::MoveMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextcontrolprivate.html#setCursorPosition

    Parameters
    ----------

    pos : int
      Passed on as it is.

    mode : QTextCursor.MoveMode
      Passed on as its number. May be left out, as in Qt: it is then
      QTextCursor.MoveMode.MoveAnchor.
    """
    #  void QQuickTextControlPrivate::setCursorPosition(int pos,
    #      QTextCursor::MoveMode mode)
    self.uglySide.call(
        'ritual_ZN24QQuickTextControlPrivate17setCursorPositionEiN11QTextCu'
        'rsor8MoveModeE',
        pos, mode.value,
    )

  def setClipboardSelection(self) -> None:
    """
    Calls Qt's 'void QQuickTextControlPrivate::setClipboardSelection()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextcontrolprivate.html
    """
    #  void QQuickTextControlPrivate::setClipboardSelection()
    self.uglySide.call(
        'ritual_ZN24QQuickTextControlPrivate21setClipboardSelectionEv',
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
    'QQuickTextControlPrivate::QQuickTextControlPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextcontrolprivate.html
    """
    #  QQuickTextControlPrivate::QQuickTextControlPrivate()
    self._noteCreation(QQuickTextControlPrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN24QQuickTextControlPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickTextControl]:
    """
    Calls Qt's 'QQuickTextControl *QQuickTextControlPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextcontrolprivate.html#q_func

    Returns
    -------

    Optional[QQuickTextControl]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickTextControl *QQuickTextControlPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN24QQuickTextControlPrivate6q_funcEv',
    )
    from . import QQuickTextControl
    return QQuickTextControl._cuteAt(address)

  @overload(QKeyEvent)
  @overload(NoneType)
  def keyReleaseEvent(self, e: Optional[QKeyEvent]) -> None:
    """
    Calls Qt's 'void QQuickTextControlPrivate::keyReleaseEvent(QKeyEvent
    *e)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextcontrolprivate.html#keyReleaseEvent

    Parameters
    ----------

    e : Optional[QKeyEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickTextControlPrivate::keyReleaseEvent(QKeyEvent *e)
    self.uglySide.call(
        'ritual_ZN24QQuickTextControlPrivate15keyReleaseEventEP9QKeyEvent',
        self._addressOf(e),
    )

  @overload(QMouseEvent, QPointF)
  @overload(NoneType, QPointF)
  def sendMouseEventToInputContext(
      self,
      event: Optional[QMouseEvent],
      pos: QPointF,
  ) -> bool:
    """
    Calls Qt's 'bool
    QQuickTextControlPrivate::sendMouseEventToInputContext(QMouseEvent
    *event, const QPointF &pos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextcontrolprivate.html

    Parameters
    ----------

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  bool
    #      QQuickTextControlPrivate::sendMouseEventToInputContext(QMouseEvent
    #      *event, const QPointF &pos)
    return self.uglySide.call(
        'ritual_ZN24QQuickTextControlPrivate28sendMouseEventToInputContextE'
        'P11QMouseEventRK7QPointF',
        self._addressOf(event), self._valueOf(pos, 'QPointF'),
    )

  def commitPreedit(self) -> None:
    """
    Calls Qt's 'void QQuickTextControlPrivate::commitPreedit()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextcontrolprivate.html#commitPreedit
    """
    #  void QQuickTextControlPrivate::commitPreedit()
    self.uglySide.call(
        'ritual_ZN24QQuickTextControlPrivate13commitPreeditEv',
    )

  def cancelPreedit(self) -> None:
    """
    Calls Qt's 'void QQuickTextControlPrivate::cancelPreedit()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextcontrolprivate.html#cancelPreedit
    """
    #  void QQuickTextControlPrivate::cancelPreedit()
    self.uglySide.call(
        'ritual_ZN24QQuickTextControlPrivate13cancelPreeditEv',
    )

  @staticmethod
  def _q_copyLink(*__, **_) -> Never:
    """
    Qt's 'void QQuickTextControlPrivate::_q_copyLink()': cannot be called and
    cannot be called through the meta-object and cannot be copied: no header
    file has its code, Qt's source does not mark it or its class for use from
    outside Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QQuickTextControlPrivate._q_copyLink' has no cute function yet. "
        "Qt's 'void QQuickTextControlPrivate::_q_copyLink()': cannot be "
        "called and cannot be called through the meta-object and cannot be "
        "copied: no header file has its code, Qt's source does not mark it "
        "or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def _q_setCursorAfterUndoRedo(*__, **_) -> Never:
    """
    Qt's 'void QQuickTextControlPrivate::_q_setCursorAfterUndoRedo(int
    undoPosition, int charsAdded, int charsRemoved)': cannot be called and
    cannot be called through the meta-object and cannot be copied: no header
    file has its code, Qt's source does not mark it or its class for use from
    outside Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QQuickTextControlPrivate._q_setCursorAfterUndoRedo' has no cute "
        "function yet. Qt's 'void "
        "QQuickTextControlPrivate::_q_setCursorAfterUndoRedo(int "
        "undoPosition, int charsAdded, int charsRemoved)': cannot be called "
        "and cannot be called through the meta-object and cannot be copied: "
        "no header file has its code, Qt's source does not mark it or its "
        "class for use from outside Qt or writes it 'inline' or nowhere, "
        "and it is no signal, slot or invokable function giving back "
        "nothing, of a class built on QObject, and Qt's source has no code "
        "for it that could be told from the rest.")

  @staticmethod
  def _q_updateCurrentCharFormatAndSelection(*__, **_) -> Never:
    """
    Qt's 'void
    QQuickTextControlPrivate::_q_updateCurrentCharFormatAndSelection()':
    leans on 'QQuickTextControl::copyAvailable(bool)', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickTextControlPrivate._q_updateCurrentCharFormatAndSelection' "
        "has no cute function yet. Qt's 'void "
        "QQuickTextControlPrivate::_q_updateCurrentCharFormatAndSelection()'"
        ": leans on 'QQuickTextControl::copyAvailable(bool)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def _q_updateCursorPosChanged(*__, **_) -> Never:
    """
    Qt's 'void QQuickTextControlPrivate::_q_updateCursorPosChanged(const
    QTextCursor &someCursor)': leans on
    'QQuickTextControl::cursorPositionChanged()', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickTextControlPrivate._q_updateCursorPosChanged' has no cute "
        "function yet. Qt's 'void "
        "QQuickTextControlPrivate::_q_updateCursorPosChanged(const "
        "QTextCursor &someCursor)': leans on "
        "'QQuickTextControl::cursorPositionChanged()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def activateLinkUnderCursor(*__, **_) -> Never:
    """
    Qt's 'void QQuickTextControlPrivate::activateLinkUnderCursor(QString
    href)': leans on 'QQuickTextControl::linkActivated(QString const&)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickTextControlPrivate.activateLinkUnderCursor' has no cute "
        "function yet. Qt's 'void "
        "QQuickTextControlPrivate::activateLinkUnderCursor(QString href)': "
        "leans on 'QQuickTextControl::linkActivated(QString const&)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def cursorMoveKeyEvent(*__, **_) -> Never:
    """
    Qt's 'bool QQuickTextControlPrivate::cursorMoveKeyEvent(QKeyEvent *e)':
    leans on 'QQuickTextControl::copyAvailable(bool)', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickTextControlPrivate.cursorMoveKeyEvent' has no cute function "
        "yet. Qt's 'bool "
        "QQuickTextControlPrivate::cursorMoveKeyEvent(QKeyEvent *e)': leans "
        "on 'QQuickTextControl::copyAvailable(bool)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def extendBlockwiseSelection(*__, **_) -> Never:
    """
    Qt's 'void QQuickTextControlPrivate::extendBlockwiseSelection(int
    suggestedNewPosition)': leans on
    'QQuickTextControl::copyAvailable(bool)', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickTextControlPrivate.extendBlockwiseSelection' has no cute "
        "function yet. Qt's 'void "
        "QQuickTextControlPrivate::extendBlockwiseSelection(int "
        "suggestedNewPosition)': leans on "
        "'QQuickTextControl::copyAvailable(bool)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def extendWordwiseSelection(*__, **_) -> Never:
    """
    Qt's 'void QQuickTextControlPrivate::extendWordwiseSelection(int
    suggestedNewPosition, qreal mouseXPosition)': leans on
    'QQuickTextControl::copyAvailable(bool)', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickTextControlPrivate.extendWordwiseSelection' has no cute "
        "function yet. Qt's 'void "
        "QQuickTextControlPrivate::extendWordwiseSelection(int "
        "suggestedNewPosition, qreal mouseXPosition)': leans on "
        "'QQuickTextControl::copyAvailable(bool)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def focusEvent(*__, **_) -> Never:
    """
    Qt's 'void QQuickTextControlPrivate::focusEvent(QFocusEvent *e)': leans
    on 'QQuickTextControl::copyAvailable(bool)', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickTextControlPrivate.focusEvent' has no cute function yet. "
        "Qt's 'void QQuickTextControlPrivate::focusEvent(QFocusEvent *e)': "
        "leans on 'QQuickTextControl::copyAvailable(bool)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def hoverEvent(*__, **_) -> Never:
    """
    Qt's 'void QQuickTextControlPrivate::hoverEvent(QHoverEvent *e, const
    QPointF &pos)': leans on 'QQuickTextControl::linkHovered(QString
    const&)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickTextControlPrivate.hoverEvent' has no cute function yet. "
        "Qt's 'void QQuickTextControlPrivate::hoverEvent(QHoverEvent *e, "
        "const QPointF &pos)': leans on "
        "'QQuickTextControl::linkHovered(QString const&)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def inputMethodEvent(*__, **_) -> Never:
    """
    Qt's 'void QQuickTextControlPrivate::inputMethodEvent(QInputMethodEvent
    *a0)': leans on 'QQuickTextControl::copyAvailable(bool)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QQuickTextControlPrivate.inputMethodEvent' has no cute function "
        "yet. Qt's 'void "
        "QQuickTextControlPrivate::inputMethodEvent(QInputMethodEvent "
        "*a0)': leans on 'QQuickTextControl::copyAvailable(bool)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def keyPressEvent(*__, **_) -> Never:
    """
    Qt's 'void QQuickTextControlPrivate::keyPressEvent(QKeyEvent *e)': leans
    on 'QQuickTextControl::copyAvailable(bool)', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickTextControlPrivate.keyPressEvent' has no cute function yet. "
        "Qt's 'void QQuickTextControlPrivate::keyPressEvent(QKeyEvent *e)': "
        "leans on 'QQuickTextControl::copyAvailable(bool)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def mouseDoubleClickEvent(*__, **_) -> Never:
    """
    Qt's 'void QQuickTextControlPrivate::mouseDoubleClickEvent(QMouseEvent
    *event, const QPointF &pos)': leans on
    'QQuickTextControl::copyAvailable(bool)', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickTextControlPrivate.mouseDoubleClickEvent' has no cute "
        "function yet. Qt's 'void "
        "QQuickTextControlPrivate::mouseDoubleClickEvent(QMouseEvent "
        "*event, const QPointF &pos)': leans on "
        "'QQuickTextControl::copyAvailable(bool)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def mouseMoveEvent(*__, **_) -> Never:
    """
    Qt's 'void QQuickTextControlPrivate::mouseMoveEvent(QMouseEvent *event,
    const QPointF &pos)': leans on 'QQuickTextControl::copyAvailable(bool)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickTextControlPrivate.mouseMoveEvent' has no cute function "
        "yet. Qt's 'void "
        "QQuickTextControlPrivate::mouseMoveEvent(QMouseEvent *event, const "
        "QPointF &pos)': leans on 'QQuickTextControl::copyAvailable(bool)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def mousePressEvent(*__, **_) -> Never:
    """
    Qt's 'void QQuickTextControlPrivate::mousePressEvent(QMouseEvent *event,
    const QPointF &pos)': leans on 'QQuickTextControl::copyAvailable(bool)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickTextControlPrivate.mousePressEvent' has no cute function "
        "yet. Qt's 'void "
        "QQuickTextControlPrivate::mousePressEvent(QMouseEvent *event, "
        "const QPointF &pos)': leans on "
        "'QQuickTextControl::copyAvailable(bool)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def mouseReleaseEvent(*__, **_) -> Never:
    """
    Qt's 'void QQuickTextControlPrivate::mouseReleaseEvent(QMouseEvent
    *event, const QPointF &pos)': leans on
    'QQuickTextControl::copyAvailable(bool)', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickTextControlPrivate.mouseReleaseEvent' has no cute function "
        "yet. Qt's 'void "
        "QQuickTextControlPrivate::mouseReleaseEvent(QMouseEvent *event, "
        "const QPointF &pos)': leans on "
        "'QQuickTextControl::copyAvailable(bool)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def paste(*__, **_) -> Never:
    """
    Qt's 'void QQuickTextControlPrivate::paste(const QMimeData *source)':
    cannot be called and cannot be called through the meta-object and cannot
    be copied: no header file has its code, Qt's source does not mark it or
    its class for use from outside Qt or writes it 'inline' or nowhere, and
    it is no signal, slot or invokable function giving back nothing, of a
    class built on QObject, and Qt's source has no code for it that could be
    told from the rest.
    """
    raise NotImplementedError(
        "'QQuickTextControlPrivate.paste' has no cute function yet. Qt's "
        "'void QQuickTextControlPrivate::paste(const QMimeData *source)': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")

  @staticmethod
  def repaintCursor(*__, **_) -> Never:
    """
    Qt's 'void QQuickTextControlPrivate::repaintCursor()': leans on
    'QQuickTextControl::updateCursorRequest()', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickTextControlPrivate.repaintCursor' has no cute function yet. "
        "Qt's 'void QQuickTextControlPrivate::repaintCursor()': leans on "
        "'QQuickTextControl::updateCursorRequest()', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def repaintOldAndNewSelection(*__, **_) -> Never:
    """
    Qt's 'void QQuickTextControlPrivate::repaintOldAndNewSelection(const
    QTextCursor &oldSelection)': leans on
    'QQuickTextControl::updateRequest()', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickTextControlPrivate.repaintOldAndNewSelection' has no cute "
        "function yet. Qt's 'void "
        "QQuickTextControlPrivate::repaintOldAndNewSelection(const "
        "QTextCursor &oldSelection)': leans on "
        "'QQuickTextControl::updateRequest()', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def repaintSelection(*__, **_) -> Never:
    """
    Qt's 'void QQuickTextControlPrivate::repaintSelection()': leans on
    'QQuickTextControl::updateRequest()', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickTextControlPrivate.repaintSelection' has no cute function "
        "yet. Qt's 'void QQuickTextControlPrivate::repaintSelection()': "
        "leans on 'QQuickTextControl::updateRequest()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def selectionChanged(*__, **_) -> Never:
    """
    Qt's 'void QQuickTextControlPrivate::selectionChanged(bool
    forceEmitSelectionChanged)': leans on
    'QQuickTextControl::copyAvailable(bool)', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickTextControlPrivate.selectionChanged' has no cute function "
        "yet. Qt's 'void QQuickTextControlPrivate::selectionChanged(bool "
        "forceEmitSelectionChanged)': leans on "
        "'QQuickTextControl::copyAvailable(bool)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def setBlinkingCursorEnabled(*__, **_) -> Never:
    """
    Qt's 'void QQuickTextControlPrivate::setBlinkingCursorEnabled(bool
    enable)': leans on 'QQuickTextControl::updateCursorRequest()', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QQuickTextControlPrivate.setBlinkingCursorEnabled' has no cute "
        "function yet. Qt's 'void "
        "QQuickTextControlPrivate::setBlinkingCursorEnabled(bool enable)': "
        "leans on 'QQuickTextControl::updateCursorRequest()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def setContent(*__, **_) -> Never:
    """
    Qt's 'void QQuickTextControlPrivate::setContent(Qt::TextFormat format,
    const QString &text)': leans on 'QQuickTextControl::textChanged()', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QQuickTextControlPrivate.setContent' has no cute function yet. "
        "Qt's 'void QQuickTextControlPrivate::setContent(Qt::TextFormat "
        "format, const QString &text)': leans on "
        "'QQuickTextControl::textChanged()', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def updateCurrentCharFormat(*__, **_) -> Never:
    """
    Qt's 'void QQuickTextControlPrivate::updateCurrentCharFormat()': leans on
    'QQuickTextControl::currentCharFormatChanged(QTextCharFormat const&)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickTextControlPrivate.updateCurrentCharFormat' has no cute "
        "function yet. Qt's 'void "
        "QQuickTextControlPrivate::updateCurrentCharFormat()': leans on "
        "'QQuickTextControl::currentCharFormatChanged(QTextCharFormat "
        "const&)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def updateCursorFlashTime(*__, **_) -> Never:
    """
    Qt's 'void QQuickTextControlPrivate::updateCursorFlashTime()': leans on
    'QQuickTextControl::updateCursorRequest()', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickTextControlPrivate.updateCursorFlashTime' has no cute "
        "function yet. Qt's 'void "
        "QQuickTextControlPrivate::updateCursorFlashTime()': leans on "
        "'QQuickTextControl::updateCursorRequest()', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")
