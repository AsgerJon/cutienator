"""
QWidgetTextControlPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qwidgettextcontrol_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QWidgetTextControlPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import Qt, QEvent, QList, QObjectPrivate
from ..QtGui import QAbstractTextDocumentLayout, QTextCursor

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMimeData, QObject, QPoint, QPointF, QRectF
  from ..QtGui import QFocusEvent, QInputMethodEvent, QKeyEvent, QTextBlock
  from ..QtGui import QTextDocument
  from . import QWidget, QWidgetTextControl
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QFocusEvent = WAIT['QFocusEvent']
  QInputMethodEvent = WAIT['QInputMethodEvent']
  QKeyEvent = WAIT['QKeyEvent']
  QMimeData = WAIT['QMimeData']
  QObject = WAIT['QObject']
  QPoint = WAIT['QPoint']
  QPointF = WAIT['QPointF']
  QTextBlock = WAIT['QTextBlock']
  QTextDocument = WAIT['QTextDocument']
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWidgetTextControlPrivate(QObjectPrivate):
  """
  The cute side of Qt's QWidgetTextControlPrivate: a plain Python object
  standing in front of one C++ QWidgetTextControlPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QWidgetTextControlPrivate
  is built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QWidgetTextControlPrivate that has a ritual and that
  Python can call so far, 52 names in all: 'q_func', 'cursorMoveKeyEvent',
  'updateCurrentCharFormat', 'indent', 'outdent', 'gotoNextTableCell',
  'gotoPreviousTableCell', 'createAutoBulletList', 'init', 'setContent',
  'startDrag', 'setCursorPosition', 'repaintCursor', 'repaintSelection',
  'repaintOldAndNewSelection', 'selectionChanged',
  '_q_updateCurrentCharFormatAndSelection', 'setClipboardSelection',
  '_q_emitCursorPosChanged', '_q_contentsChanged', 'setCursorVisible',
  'updateCursorBlinking', 'extendWordwiseSelection',
  'extendBlockwiseSelection', '_q_deleteSelected',
  'cursorRectPlusUnicodeDirectionMarkers', 'rectForPosition',
  'anchorForCursor', 'updateHighlightedAnchor', 'resetHighlightedAnchor',
  'keyPressEvent', 'mousePressEvent', 'mouseMoveEvent', 'mouseReleaseEvent',
  'mouseDoubleClickEvent', 'sendMouseEventToInputContext',
  'contextMenuEvent', 'focusEvent', 'dragEnterEvent', 'dragLeaveEvent',
  'dragMoveEvent', 'dropEvent', 'inputMethodEvent',
  'activateLinkUnderCursor', 'showToolTip', 'isPreediting', 'commitPreedit',
  'insertParagraphSeparator', 'append', '_q_copyLink', '_q_updateBlock',
  '_q_documentLayoutChanged'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QWidgetTextControlPrivate that Python
  can read are attributes, 35 in all: 'doc', 'cursorOn', 'cursorVisible',
  'cursor', 'cursorIsFocusIndicator', 'lastCharFormat', 'dndFeedbackCursor',
  'interactionFlags', 'trippleClickPoint', 'dragEnabled', 'mousePressed',
  'mightStartDrag', 'mousePressPos', 'contextWidget',
  'lastSelectionPosition', 'lastSelectionAnchor',
  'ignoreAutomaticScrollbarAdjustement', 'selectedWordOnDoubleClick',
  'selectedBlockOnTrippleClick', 'overwriteMode', 'acceptRichText',
  'preeditCursor', 'hideCursor', 'extraSelections', 'palette', 'hasFocus',
  'isEnabled', 'highlightedAnchor', 'anchorOnMousePress',
  'blockWithMarkerUnderMouse', 'hadSelectionOnMousePress',
  'ignoreUnusedNavigationEvents', 'openExternalLinks',
  'wordSelectionEnabled', 'linkToCopy'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QWidgetTextControl *QWidgetTextControlPrivate::q_func()
    const': takes in Python what 'QWidgetTextControl
    *QWidgetTextControlPrivate::q_func()' takes.
  - Qt's 'writes the data member QPointer<QWidget>
    QWidgetTextControlPrivate::contextWidget': a data member of a type Python
    has no way to hand over yet.

  What has no ritual
  ------------------

  5 of the 60 functions Qt declares: 4 cannot be called and cannot be called
  through the meta-object and cannot be copied; 1 leans on
  'QWidgetTextControlPrivate.

  What to expect
  --------------

  - The C++ QWidgetTextControlPrivate is created at the first use, not by
    'QWidgetTextControlPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWidgetTextControlPrivate.
  - Each name of Qt's QWidgetTextControlPrivate that has no cute function
    yet, '_q_setCursorAfterUndoRedo', 'paste', 'selectionRect',
    'setBlinkingCursorEnabled', holds a function that raises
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
  __qt_class__ = 'QWidgetTextControlPrivate'

  #  A C++ QWidgetTextControlPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWidgetTextControlPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWidgetTextControlPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  doc = Field()
  cursorOn = Field()
  cursorVisible = Field()
  cursor = Field()
  cursorIsFocusIndicator = Field()
  lastCharFormat = Field()
  dndFeedbackCursor = Field()
  interactionFlags = Field()
  trippleClickPoint = Field()
  dragEnabled = Field()
  mousePressed = Field()
  mightStartDrag = Field()
  mousePressPos = Field()
  contextWidget = Field()
  lastSelectionPosition = Field()
  lastSelectionAnchor = Field()
  ignoreAutomaticScrollbarAdjustement = Field()
  selectedWordOnDoubleClick = Field()
  selectedBlockOnTrippleClick = Field()
  overwriteMode = Field()
  acceptRichText = Field()
  preeditCursor = Field()
  hideCursor = Field()
  extraSelections = Field()
  palette = Field()
  hasFocus = Field()
  isEnabled = Field()
  highlightedAnchor = Field()
  anchorOnMousePress = Field()
  blockWithMarkerUnderMouse = Field()
  hadSelectionOnMousePress = Field()
  ignoreUnusedNavigationEvents = Field()
  openExternalLinks = Field()
  wordSelectionEnabled = Field()
  linkToCopy = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @doc.GET
  def _getDoc(self) -> Optional[QTextDocument]:
    """
    Reads Qt's data member 'QTextDocument * QWidgetTextControlPrivate::doc'.
    """
    #  reads the data member QTextDocument * QWidgetTextControlPrivate::doc
    address = self.uglySide.call(
        'ritual_get_25QWidgetTextControlPrivate3doc',
    )
    from ..QtGui import QTextDocument
    return QTextDocument._cuteAt(address)

  @cursorOn.GET
  def _getCursorOn(self) -> bool:
    """
    Reads Qt's data member 'bool QWidgetTextControlPrivate::cursorOn'.
    """
    #  reads the data member bool QWidgetTextControlPrivate::cursorOn
    return self.uglySide.call(
        'ritual_get_25QWidgetTextControlPrivate8cursorOn',
    )

  @cursorVisible.GET
  def _getCursorVisible(self) -> bool:
    """
    Reads Qt's data member 'bool QWidgetTextControlPrivate::cursorVisible'.
    """
    #  reads the data member bool QWidgetTextControlPrivate::cursorVisible
    return self.uglySide.call(
        'ritual_get_25QWidgetTextControlPrivate13cursorVisible',
    )

  @cursor.GET
  def _getCursor(self) -> QTextCursor:
    """
    Reads Qt's data member 'QTextCursor QWidgetTextControlPrivate::cursor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QWidgetTextControlPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QTextCursor QWidgetTextControlPrivate::cursor
    address = self.uglySide.call(
        'ritual_get_25QWidgetTextControlPrivate6cursor',
    )
    return QTextCursor._cuteInside(address, self)

  @cursorIsFocusIndicator.GET
  def _getCursorIsFocusIndicator(self) -> bool:
    """
    Reads Qt's data member 'bool
    QWidgetTextControlPrivate::cursorIsFocusIndicator'.
    """
    #  reads the data member bool
    #      QWidgetTextControlPrivate::cursorIsFocusIndicator
    return self.uglySide.call(
        'ritual_get_25QWidgetTextControlPrivate22cursorIsFocusIndicator',
    )

  @lastCharFormat.GET
  def _getLastCharFormat(self) -> QTextCharFormat:
    """
    Reads Qt's data member 'QTextCharFormat
    QWidgetTextControlPrivate::lastCharFormat' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QWidgetTextControlPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QTextCharFormat
    #      QWidgetTextControlPrivate::lastCharFormat
    address = self.uglySide.call(
        'ritual_get_25QWidgetTextControlPrivate14lastCharFormat',
    )
    from ..QtGui import QTextCharFormat
    return QTextCharFormat._cuteInside(address, self)

  @dndFeedbackCursor.GET
  def _getDndFeedbackCursor(self) -> QTextCursor:
    """
    Reads Qt's data member 'QTextCursor
    QWidgetTextControlPrivate::dndFeedbackCursor' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QWidgetTextControlPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QTextCursor
    #      QWidgetTextControlPrivate::dndFeedbackCursor
    address = self.uglySide.call(
        'ritual_get_25QWidgetTextControlPrivate17dndFeedbackCursor',
    )
    return QTextCursor._cuteInside(address, self)

  @interactionFlags.GET
  def _getInteractionFlags(self) -> Qt.TextInteractionFlags:
    """
    Reads Qt's data member 'Qt::TextInteractionFlags
    QWidgetTextControlPrivate::interactionFlags'.
    """
    #  reads the data member Qt::TextInteractionFlags
    #      QWidgetTextControlPrivate::interactionFlags
    return Qt.TextInteractionFlags(self.uglySide.call(
        'ritual_get_25QWidgetTextControlPrivate16interactionFlags',
    ))

  @trippleClickPoint.GET
  def _getTrippleClickPoint(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF
    QWidgetTextControlPrivate::trippleClickPoint' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QWidgetTextControlPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QPointF
    #      QWidgetTextControlPrivate::trippleClickPoint
    address = self.uglySide.call(
        'ritual_get_25QWidgetTextControlPrivate17trippleClickPoint',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @dragEnabled.GET
  def _getDragEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QWidgetTextControlPrivate::dragEnabled'.
    """
    #  reads the data member bool QWidgetTextControlPrivate::dragEnabled
    return self.uglySide.call(
        'ritual_get_25QWidgetTextControlPrivate11dragEnabled',
    )

  @mousePressed.GET
  def _getMousePressed(self) -> bool:
    """
    Reads Qt's data member 'bool QWidgetTextControlPrivate::mousePressed'.
    """
    #  reads the data member bool QWidgetTextControlPrivate::mousePressed
    return self.uglySide.call(
        'ritual_get_25QWidgetTextControlPrivate12mousePressed',
    )

  @mightStartDrag.GET
  def _getMightStartDrag(self) -> bool:
    """
    Reads Qt's data member 'bool QWidgetTextControlPrivate::mightStartDrag'.
    """
    #  reads the data member bool QWidgetTextControlPrivate::mightStartDrag
    return self.uglySide.call(
        'ritual_get_25QWidgetTextControlPrivate14mightStartDrag',
    )

  @mousePressPos.GET
  def _getMousePressPos(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QWidgetTextControlPrivate::mousePressPos'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QWidgetTextControlPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QPointF QWidgetTextControlPrivate::mousePressPos
    address = self.uglySide.call(
        'ritual_get_25QWidgetTextControlPrivate13mousePressPos',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @contextWidget.GET
  def _getContextWidget(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QPointer<QWidget>
    QWidgetTextControlPrivate::contextWidget'.
    """
    #  reads the data member QPointer<QWidget>
    #      QWidgetTextControlPrivate::contextWidget
    address = self.uglySide.call(
        'ritual_get_25QWidgetTextControlPrivate13contextWidget',
    )
    from . import QWidget
    return QWidget._cuteAt(address)

  @lastSelectionPosition.GET
  def _getLastSelectionPosition(self) -> int:
    """
    Reads Qt's data member 'int
    QWidgetTextControlPrivate::lastSelectionPosition'.
    """
    #  reads the data member int
    #      QWidgetTextControlPrivate::lastSelectionPosition
    return self.uglySide.call(
        'ritual_get_25QWidgetTextControlPrivate21lastSelectionPosition',
    )

  @lastSelectionAnchor.GET
  def _getLastSelectionAnchor(self) -> int:
    """
    Reads Qt's data member 'int
    QWidgetTextControlPrivate::lastSelectionAnchor'.
    """
    #  reads the data member int
    #      QWidgetTextControlPrivate::lastSelectionAnchor
    return self.uglySide.call(
        'ritual_get_25QWidgetTextControlPrivate19lastSelectionAnchor',
    )

  @ignoreAutomaticScrollbarAdjustement.GET
  def _getIgnoreAutomaticScrollbarAdjustement(self) -> bool:
    """
    Reads Qt's data member 'bool
    QWidgetTextControlPrivate::ignoreAutomaticScrollbarAdjustement'.
    """
    #  reads the data member bool
    #      QWidgetTextControlPrivate::ignoreAutomaticScrollbarAdjustement
    return self.uglySide.call(
        'ritual_get_25QWidgetTextControlPrivate35ignoreAutomaticScrollbarAd'
        'justement',
    )

  @selectedWordOnDoubleClick.GET
  def _getSelectedWordOnDoubleClick(self) -> QTextCursor:
    """
    Reads Qt's data member 'QTextCursor
    QWidgetTextControlPrivate::selectedWordOnDoubleClick' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QWidgetTextControlPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QTextCursor
    #      QWidgetTextControlPrivate::selectedWordOnDoubleClick
    address = self.uglySide.call(
        'ritual_get_25QWidgetTextControlPrivate25selectedWordOnDoubleClick',
    )
    return QTextCursor._cuteInside(address, self)

  @selectedBlockOnTrippleClick.GET
  def _getSelectedBlockOnTrippleClick(self) -> QTextCursor:
    """
    Reads Qt's data member 'QTextCursor
    QWidgetTextControlPrivate::selectedBlockOnTrippleClick' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QWidgetTextControlPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QTextCursor
    #      QWidgetTextControlPrivate::selectedBlockOnTrippleClick
    address = self.uglySide.call(
        'ritual_get_25QWidgetTextControlPrivate27selectedBlockOnTrippleClic'
        'k',
    )
    return QTextCursor._cuteInside(address, self)

  @overwriteMode.GET
  def _getOverwriteMode(self) -> bool:
    """
    Reads Qt's data member 'bool QWidgetTextControlPrivate::overwriteMode'.
    """
    #  reads the data member bool QWidgetTextControlPrivate::overwriteMode
    return self.uglySide.call(
        'ritual_get_25QWidgetTextControlPrivate13overwriteMode',
    )

  @acceptRichText.GET
  def _getAcceptRichText(self) -> bool:
    """
    Reads Qt's data member 'bool QWidgetTextControlPrivate::acceptRichText'.
    """
    #  reads the data member bool QWidgetTextControlPrivate::acceptRichText
    return self.uglySide.call(
        'ritual_get_25QWidgetTextControlPrivate14acceptRichText',
    )

  @preeditCursor.GET
  def _getPreeditCursor(self) -> int:
    """
    Reads Qt's data member 'int QWidgetTextControlPrivate::preeditCursor'.
    """
    #  reads the data member int QWidgetTextControlPrivate::preeditCursor
    return self.uglySide.call(
        'ritual_get_25QWidgetTextControlPrivate13preeditCursor',
    )

  @hideCursor.GET
  def _getHideCursor(self) -> bool:
    """
    Reads Qt's data member 'bool QWidgetTextControlPrivate::hideCursor'.
    """
    #  reads the data member bool QWidgetTextControlPrivate::hideCursor
    return self.uglySide.call(
        'ritual_get_25QWidgetTextControlPrivate10hideCursor',
    )

  @extraSelections.GET
  def _getExtraSelections(
      self,
  ) -> QList[QAbstractTextDocumentLayout.Selection]:
    """
    Reads Qt's data member 'QList<QAbstractTextDocumentLayout::Selection>
    QWidgetTextControlPrivate::extraSelections' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QWidgetTextControlPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QAbstractTextDocumentLayout::Selection>
    #      QWidgetTextControlPrivate::extraSelections
    address = self.uglySide.call(
        'ritual_get_25QWidgetTextControlPrivate15extraSelections',
    )
    return QList[QAbstractTextDocumentLayout.Selection]._cuteInside(address, self)

  @palette.GET
  def _getPalette(self) -> QPalette:
    """
    Reads Qt's data member 'QPalette QWidgetTextControlPrivate::palette' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QWidgetTextControlPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QPalette QWidgetTextControlPrivate::palette
    address = self.uglySide.call(
        'ritual_get_25QWidgetTextControlPrivate7palette',
    )
    from ..QtGui import QPalette
    return QPalette._cuteInside(address, self)

  @hasFocus.GET
  def _getHasFocus(self) -> bool:
    """
    Reads Qt's data member 'bool QWidgetTextControlPrivate::hasFocus'.
    """
    #  reads the data member bool QWidgetTextControlPrivate::hasFocus
    return self.uglySide.call(
        'ritual_get_25QWidgetTextControlPrivate8hasFocus',
    )

  @isEnabled.GET
  def _getIsEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QWidgetTextControlPrivate::isEnabled'.
    """
    #  reads the data member bool QWidgetTextControlPrivate::isEnabled
    return self.uglySide.call(
        'ritual_get_25QWidgetTextControlPrivate9isEnabled',
    )

  @highlightedAnchor.GET
  def _getHighlightedAnchor(self) -> str:
    """
    Reads Qt's data member 'QString
    QWidgetTextControlPrivate::highlightedAnchor'.
    """
    #  reads the data member QString
    #      QWidgetTextControlPrivate::highlightedAnchor
    return self.uglySide.call(
        'ritual_get_25QWidgetTextControlPrivate17highlightedAnchor',
    )

  @anchorOnMousePress.GET
  def _getAnchorOnMousePress(self) -> str:
    """
    Reads Qt's data member 'QString
    QWidgetTextControlPrivate::anchorOnMousePress'.
    """
    #  reads the data member QString
    #      QWidgetTextControlPrivate::anchorOnMousePress
    return self.uglySide.call(
        'ritual_get_25QWidgetTextControlPrivate18anchorOnMousePress',
    )

  @blockWithMarkerUnderMouse.GET
  def _getBlockWithMarkerUnderMouse(self) -> QTextBlock:
    """
    Reads Qt's data member 'QTextBlock
    QWidgetTextControlPrivate::blockWithMarkerUnderMouse' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QWidgetTextControlPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QTextBlock
    #      QWidgetTextControlPrivate::blockWithMarkerUnderMouse
    address = self.uglySide.call(
        'ritual_get_25QWidgetTextControlPrivate25blockWithMarkerUnderMouse',
    )
    from ..QtGui import QTextBlock
    return QTextBlock._cuteInside(address, self)

  @hadSelectionOnMousePress.GET
  def _getHadSelectionOnMousePress(self) -> bool:
    """
    Reads Qt's data member 'bool
    QWidgetTextControlPrivate::hadSelectionOnMousePress'.
    """
    #  reads the data member bool
    #      QWidgetTextControlPrivate::hadSelectionOnMousePress
    return self.uglySide.call(
        'ritual_get_25QWidgetTextControlPrivate24hadSelectionOnMousePress',
    )

  @ignoreUnusedNavigationEvents.GET
  def _getIgnoreUnusedNavigationEvents(self) -> bool:
    """
    Reads Qt's data member 'bool
    QWidgetTextControlPrivate::ignoreUnusedNavigationEvents'.
    """
    #  reads the data member bool
    #      QWidgetTextControlPrivate::ignoreUnusedNavigationEvents
    return self.uglySide.call(
        'ritual_get_25QWidgetTextControlPrivate28ignoreUnusedNavigationEven'
        'ts',
    )

  @openExternalLinks.GET
  def _getOpenExternalLinks(self) -> bool:
    """
    Reads Qt's data member 'bool
    QWidgetTextControlPrivate::openExternalLinks'.
    """
    #  reads the data member bool
    #      QWidgetTextControlPrivate::openExternalLinks
    return self.uglySide.call(
        'ritual_get_25QWidgetTextControlPrivate17openExternalLinks',
    )

  @wordSelectionEnabled.GET
  def _getWordSelectionEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QWidgetTextControlPrivate::wordSelectionEnabled'.
    """
    #  reads the data member bool
    #      QWidgetTextControlPrivate::wordSelectionEnabled
    return self.uglySide.call(
        'ritual_get_25QWidgetTextControlPrivate20wordSelectionEnabled',
    )

  @linkToCopy.GET
  def _getLinkToCopy(self) -> str:
    """
    Reads Qt's data member 'QString QWidgetTextControlPrivate::linkToCopy'.
    """
    #  reads the data member QString QWidgetTextControlPrivate::linkToCopy
    return self.uglySide.call(
        'ritual_get_25QWidgetTextControlPrivate10linkToCopy',
    )

  @overload(QTextCursor)
  def cursorRectPlusUnicodeDirectionMarkers(
      self,
      cursor: QTextCursor,
  ) -> QRectF:
    """
    Calls Qt's 'QRectF
    QWidgetTextControlPrivate::cursorRectPlusUnicodeDirectionMarkers(const
    QTextCursor &cursor) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html

    Parameters
    ----------

    cursor : QTextCursor
      Passed on as a value: Qt reads the C++ QTextCursor, which stays
      Python's own.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF
    #      QWidgetTextControlPrivate::cursorRectPlusUnicodeDirectionMarkers(
    #      const QTextCursor &cursor) const
    address = self.uglySide.call(
        'ritual_ZNK25QWidgetTextControlPrivate37cursorRectPlusUnicodeDirect'
        'ionMarkersERK11QTextCursor',
        self._valueOf(cursor),
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  @overload(int)
  def rectForPosition(self, position: int) -> QRectF:
    """
    Calls Qt's 'QRectF QWidgetTextControlPrivate::rectForPosition(int
    position) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html#rectForPosition

    Parameters
    ----------

    position : int
      Passed on as it is.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QWidgetTextControlPrivate::rectForPosition(int position) const
    address = self.uglySide.call(
        'ritual_ZNK25QWidgetTextControlPrivate15rectForPositionEi', position,
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  @overload(QTextCursor)
  def anchorForCursor(self, anchor: QTextCursor) -> str:
    """
    Calls Qt's 'QString QWidgetTextControlPrivate::anchorForCursor(const
    QTextCursor &anchor) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html#anchorForCursor

    Parameters
    ----------

    anchor : QTextCursor
      Passed on as a value: Qt reads the C++ QTextCursor, which stays
      Python's own.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QWidgetTextControlPrivate::anchorForCursor(const QTextCursor
    #      &anchor) const
    return self.uglySide.call(
        'ritual_ZNK25QWidgetTextControlPrivate15anchorForCursorERK11QTextCu'
        'rsor',
        self._valueOf(anchor),
    )

  def isPreediting(self) -> bool:
    """
    Calls Qt's 'bool QWidgetTextControlPrivate::isPreediting() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html#isPreediting
    """
    #  bool QWidgetTextControlPrivate::isPreediting() const
    return self.uglySide.call(
        'ritual_ZNK25QWidgetTextControlPrivate12isPreeditingEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @doc.SET
  def _setDoc(self, value: QTextDocument) -> None:
    """
    Writes Qt's data member 'QTextDocument * QWidgetTextControlPrivate::doc'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QTextDocument
    if not isinstance(value, (QTextDocument, NoneType)):
      raise TypeException('doc', value, QTextDocument, NoneType)
    #  writes the data member QTextDocument * QWidgetTextControlPrivate::doc
    self.uglySide.call(
        'ritual_set_25QWidgetTextControlPrivate3doc', self._addressOf(value),
    )

  @cursorOn.SET
  def _setCursorOn(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWidgetTextControlPrivate::cursorOn'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('cursorOn', value, bool)
    #  writes the data member bool QWidgetTextControlPrivate::cursorOn
    self.uglySide.call(
        'ritual_set_25QWidgetTextControlPrivate8cursorOn', value,
    )

  @cursorVisible.SET
  def _setCursorVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWidgetTextControlPrivate::cursorVisible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('cursorVisible', value, bool)
    #  writes the data member bool QWidgetTextControlPrivate::cursorVisible
    self.uglySide.call(
        'ritual_set_25QWidgetTextControlPrivate13cursorVisible', value,
    )

  @cursor.SET
  def _setCursor(self, value: QTextCursor) -> None:
    """
    Writes Qt's data member 'QTextCursor QWidgetTextControlPrivate::cursor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QTextCursor):
      raise TypeException('cursor', value, QTextCursor)
    #  writes the data member QTextCursor QWidgetTextControlPrivate::cursor
    self.uglySide.call(
        'ritual_set_25QWidgetTextControlPrivate6cursor',
        self._valueOf(value),
    )

  @cursorIsFocusIndicator.SET
  def _setCursorIsFocusIndicator(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QWidgetTextControlPrivate::cursorIsFocusIndicator'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('cursorIsFocusIndicator', value, bool)
    #  writes the data member bool
    #      QWidgetTextControlPrivate::cursorIsFocusIndicator
    self.uglySide.call(
        'ritual_set_25QWidgetTextControlPrivate22cursorIsFocusIndicator',
        value,
    )

  @lastCharFormat.SET
  def _setLastCharFormat(self, value: QTextCharFormat) -> None:
    """
    Writes Qt's data member 'QTextCharFormat
    QWidgetTextControlPrivate::lastCharFormat'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QTextCharFormat
    if not isinstance(value, QTextCharFormat):
      raise TypeException('lastCharFormat', value, QTextCharFormat)
    #  writes the data member QTextCharFormat
    #      QWidgetTextControlPrivate::lastCharFormat
    self.uglySide.call(
        'ritual_set_25QWidgetTextControlPrivate14lastCharFormat',
        self._valueOf(value),
    )

  @dndFeedbackCursor.SET
  def _setDndFeedbackCursor(self, value: QTextCursor) -> None:
    """
    Writes Qt's data member 'QTextCursor
    QWidgetTextControlPrivate::dndFeedbackCursor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QTextCursor):
      raise TypeException('dndFeedbackCursor', value, QTextCursor)
    #  writes the data member QTextCursor
    #      QWidgetTextControlPrivate::dndFeedbackCursor
    self.uglySide.call(
        'ritual_set_25QWidgetTextControlPrivate17dndFeedbackCursor',
        self._valueOf(value),
    )

  @interactionFlags.SET
  def _setInteractionFlags(self, value: Qt.TextInteractionFlags) -> None:
    """
    Writes Qt's data member 'Qt::TextInteractionFlags
    QWidgetTextControlPrivate::interactionFlags'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.TextInteractionFlags):
      raise TypeException('interactionFlags', value, Qt.TextInteractionFlags)
    #  writes the data member Qt::TextInteractionFlags
    #      QWidgetTextControlPrivate::interactionFlags
    self.uglySide.call(
        'ritual_set_25QWidgetTextControlPrivate16interactionFlags',
        value.value,
    )

  @trippleClickPoint.SET
  def _setTrippleClickPoint(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF
    QWidgetTextControlPrivate::trippleClickPoint'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('trippleClickPoint', value, QPointF)
    #  writes the data member QPointF
    #      QWidgetTextControlPrivate::trippleClickPoint
    self.uglySide.call(
        'ritual_set_25QWidgetTextControlPrivate17trippleClickPoint',
        self._valueOf(value, 'QPointF'),
    )

  @dragEnabled.SET
  def _setDragEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWidgetTextControlPrivate::dragEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('dragEnabled', value, bool)
    #  writes the data member bool QWidgetTextControlPrivate::dragEnabled
    self.uglySide.call(
        'ritual_set_25QWidgetTextControlPrivate11dragEnabled', value,
    )

  @mousePressed.SET
  def _setMousePressed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWidgetTextControlPrivate::mousePressed'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('mousePressed', value, bool)
    #  writes the data member bool QWidgetTextControlPrivate::mousePressed
    self.uglySide.call(
        'ritual_set_25QWidgetTextControlPrivate12mousePressed', value,
    )

  @mightStartDrag.SET
  def _setMightStartDrag(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWidgetTextControlPrivate::mightStartDrag'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('mightStartDrag', value, bool)
    #  writes the data member bool QWidgetTextControlPrivate::mightStartDrag
    self.uglySide.call(
        'ritual_set_25QWidgetTextControlPrivate14mightStartDrag', value,
    )

  @mousePressPos.SET
  def _setMousePressPos(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF
    QWidgetTextControlPrivate::mousePressPos'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('mousePressPos', value, QPointF)
    #  writes the data member QPointF
    #      QWidgetTextControlPrivate::mousePressPos
    self.uglySide.call(
        'ritual_set_25QWidgetTextControlPrivate13mousePressPos',
        self._valueOf(value, 'QPointF'),
    )

  @lastSelectionPosition.SET
  def _setLastSelectionPosition(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QWidgetTextControlPrivate::lastSelectionPosition'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastSelectionPosition', value, int)
    #  writes the data member int
    #      QWidgetTextControlPrivate::lastSelectionPosition
    self.uglySide.call(
        'ritual_set_25QWidgetTextControlPrivate21lastSelectionPosition',
        value,
    )

  @lastSelectionAnchor.SET
  def _setLastSelectionAnchor(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QWidgetTextControlPrivate::lastSelectionAnchor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastSelectionAnchor', value, int)
    #  writes the data member int
    #      QWidgetTextControlPrivate::lastSelectionAnchor
    self.uglySide.call(
        'ritual_set_25QWidgetTextControlPrivate19lastSelectionAnchor', value,
    )

  @ignoreAutomaticScrollbarAdjustement.SET
  def _setIgnoreAutomaticScrollbarAdjustement(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QWidgetTextControlPrivate::ignoreAutomaticScrollbarAdjustement'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('ignoreAutomaticScrollbarAdjustement', value, bool)
    #  writes the data member bool
    #      QWidgetTextControlPrivate::ignoreAutomaticScrollbarAdjustement
    self.uglySide.call(
        'ritual_set_25QWidgetTextControlPrivate35ignoreAutomaticScrollbarAd'
        'justement',
        value,
    )

  @selectedWordOnDoubleClick.SET
  def _setSelectedWordOnDoubleClick(self, value: QTextCursor) -> None:
    """
    Writes Qt's data member 'QTextCursor
    QWidgetTextControlPrivate::selectedWordOnDoubleClick'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QTextCursor):
      raise TypeException('selectedWordOnDoubleClick', value, QTextCursor)
    #  writes the data member QTextCursor
    #      QWidgetTextControlPrivate::selectedWordOnDoubleClick
    self.uglySide.call(
        'ritual_set_25QWidgetTextControlPrivate25selectedWordOnDoubleClick',
        self._valueOf(value),
    )

  @selectedBlockOnTrippleClick.SET
  def _setSelectedBlockOnTrippleClick(self, value: QTextCursor) -> None:
    """
    Writes Qt's data member 'QTextCursor
    QWidgetTextControlPrivate::selectedBlockOnTrippleClick'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QTextCursor):
      raise TypeException('selectedBlockOnTrippleClick', value, QTextCursor)
    #  writes the data member QTextCursor
    #      QWidgetTextControlPrivate::selectedBlockOnTrippleClick
    self.uglySide.call(
        'ritual_set_25QWidgetTextControlPrivate27selectedBlockOnTrippleClic'
        'k',
        self._valueOf(value),
    )

  @overwriteMode.SET
  def _setOverwriteMode(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWidgetTextControlPrivate::overwriteMode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('overwriteMode', value, bool)
    #  writes the data member bool QWidgetTextControlPrivate::overwriteMode
    self.uglySide.call(
        'ritual_set_25QWidgetTextControlPrivate13overwriteMode', value,
    )

  @acceptRichText.SET
  def _setAcceptRichText(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWidgetTextControlPrivate::acceptRichText'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('acceptRichText', value, bool)
    #  writes the data member bool QWidgetTextControlPrivate::acceptRichText
    self.uglySide.call(
        'ritual_set_25QWidgetTextControlPrivate14acceptRichText', value,
    )

  @preeditCursor.SET
  def _setPreeditCursor(self, value: int) -> None:
    """
    Writes Qt's data member 'int QWidgetTextControlPrivate::preeditCursor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('preeditCursor', value, int)
    #  writes the data member int QWidgetTextControlPrivate::preeditCursor
    self.uglySide.call(
        'ritual_set_25QWidgetTextControlPrivate13preeditCursor', value,
    )

  @hideCursor.SET
  def _setHideCursor(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWidgetTextControlPrivate::hideCursor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hideCursor', value, bool)
    #  writes the data member bool QWidgetTextControlPrivate::hideCursor
    self.uglySide.call(
        'ritual_set_25QWidgetTextControlPrivate10hideCursor', value,
    )

  @extraSelections.SET
  def _setExtraSelections(
      self,
      value: QList[QAbstractTextDocumentLayout.Selection],
  ) -> None:
    """
    Writes Qt's data member 'QList<QAbstractTextDocumentLayout::Selection>
    QWidgetTextControlPrivate::extraSelections'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QAbstractTextDocumentLayout.Selection](value)
    if not isinstance(value, QList[QAbstractTextDocumentLayout.Selection]):
      raise TypeException(
          'extraSelections', value, QList[QAbstractTextDocumentLayout.Selection])
    #  writes the data member QList<QAbstractTextDocumentLayout::Selection>
    #      QWidgetTextControlPrivate::extraSelections
    self.uglySide.call(
        'ritual_set_25QWidgetTextControlPrivate15extraSelections',
        self._valueOf(value),
    )

  @palette.SET
  def _setPalette(self, value: QPalette) -> None:
    """
    Writes Qt's data member 'QPalette QWidgetTextControlPrivate::palette'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPalette
    if not isinstance(value, QPalette):
      raise TypeException('palette', value, QPalette)
    #  writes the data member QPalette QWidgetTextControlPrivate::palette
    self.uglySide.call(
        'ritual_set_25QWidgetTextControlPrivate7palette',
        self._valueOf(value),
    )

  @hasFocus.SET
  def _setHasFocus(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWidgetTextControlPrivate::hasFocus'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasFocus', value, bool)
    #  writes the data member bool QWidgetTextControlPrivate::hasFocus
    self.uglySide.call(
        'ritual_set_25QWidgetTextControlPrivate8hasFocus', value,
    )

  @isEnabled.SET
  def _setIsEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWidgetTextControlPrivate::isEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isEnabled', value, bool)
    #  writes the data member bool QWidgetTextControlPrivate::isEnabled
    self.uglySide.call(
        'ritual_set_25QWidgetTextControlPrivate9isEnabled', value,
    )

  @highlightedAnchor.SET
  def _setHighlightedAnchor(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QWidgetTextControlPrivate::highlightedAnchor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('highlightedAnchor', value, str)
    #  writes the data member QString
    #      QWidgetTextControlPrivate::highlightedAnchor
    self.uglySide.call(
        'ritual_set_25QWidgetTextControlPrivate17highlightedAnchor', value,
    )

  @anchorOnMousePress.SET
  def _setAnchorOnMousePress(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QWidgetTextControlPrivate::anchorOnMousePress'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('anchorOnMousePress', value, str)
    #  writes the data member QString
    #      QWidgetTextControlPrivate::anchorOnMousePress
    self.uglySide.call(
        'ritual_set_25QWidgetTextControlPrivate18anchorOnMousePress', value,
    )

  @blockWithMarkerUnderMouse.SET
  def _setBlockWithMarkerUnderMouse(self, value: QTextBlock) -> None:
    """
    Writes Qt's data member 'QTextBlock
    QWidgetTextControlPrivate::blockWithMarkerUnderMouse'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QTextBlock
    if not isinstance(value, QTextBlock):
      raise TypeException('blockWithMarkerUnderMouse', value, QTextBlock)
    #  writes the data member QTextBlock
    #      QWidgetTextControlPrivate::blockWithMarkerUnderMouse
    self.uglySide.call(
        'ritual_set_25QWidgetTextControlPrivate25blockWithMarkerUnderMouse',
        self._valueOf(value),
    )

  @hadSelectionOnMousePress.SET
  def _setHadSelectionOnMousePress(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QWidgetTextControlPrivate::hadSelectionOnMousePress'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hadSelectionOnMousePress', value, bool)
    #  writes the data member bool
    #      QWidgetTextControlPrivate::hadSelectionOnMousePress
    self.uglySide.call(
        'ritual_set_25QWidgetTextControlPrivate24hadSelectionOnMousePress',
        value,
    )

  @ignoreUnusedNavigationEvents.SET
  def _setIgnoreUnusedNavigationEvents(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QWidgetTextControlPrivate::ignoreUnusedNavigationEvents'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('ignoreUnusedNavigationEvents', value, bool)
    #  writes the data member bool
    #      QWidgetTextControlPrivate::ignoreUnusedNavigationEvents
    self.uglySide.call(
        'ritual_set_25QWidgetTextControlPrivate28ignoreUnusedNavigationEven'
        'ts',
        value,
    )

  @openExternalLinks.SET
  def _setOpenExternalLinks(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QWidgetTextControlPrivate::openExternalLinks'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('openExternalLinks', value, bool)
    #  writes the data member bool
    #      QWidgetTextControlPrivate::openExternalLinks
    self.uglySide.call(
        'ritual_set_25QWidgetTextControlPrivate17openExternalLinks', value,
    )

  @wordSelectionEnabled.SET
  def _setWordSelectionEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QWidgetTextControlPrivate::wordSelectionEnabled'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('wordSelectionEnabled', value, bool)
    #  writes the data member bool
    #      QWidgetTextControlPrivate::wordSelectionEnabled
    self.uglySide.call(
        'ritual_set_25QWidgetTextControlPrivate20wordSelectionEnabled',
        value,
    )

  @linkToCopy.SET
  def _setLinkToCopy(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QWidgetTextControlPrivate::linkToCopy'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('linkToCopy', value, str)
    #  writes the data member QString QWidgetTextControlPrivate::linkToCopy
    self.uglySide.call(
        'ritual_set_25QWidgetTextControlPrivate10linkToCopy', value,
    )

  @overload()
  @overload(Qt.TextFormat)
  @overload(Qt.TextFormat, str)
  @overload(Qt.TextFormat, str, QTextDocument)
  @overload(Qt.TextFormat, str, NoneType)
  def setContent(
      self,
      format: Qt.TextFormat = Qt.TextFormat.RichText,
      text: str = '',
      document: Optional[QTextDocument] = None,
  ) -> None:
    """
    Calls Qt's 'void QWidgetTextControlPrivate::setContent(Qt::TextFormat
    format, const QString &text, QTextDocument *document)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html#setContent

    Parameters
    ----------

    format : Qt.TextFormat
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.TextFormat.RichText.

    text : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    document : Optional[QTextDocument]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void QWidgetTextControlPrivate::setContent(Qt::TextFormat format,
    #      const QString &text, QTextDocument *document)
    self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate10setContentEN2Qt10TextFormatE'
        'RK7QStringP13QTextDocument',
        format.value, text, self._addressOf(document),
    )

  @overload(QPointF)
  def setCursorPosition(self, pos: QPointF) -> None:
    """
    Calls Qt's 'void QWidgetTextControlPrivate::setCursorPosition(const
    QPointF &pos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html#setCursorPosition

    Parameters
    ----------

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QWidgetTextControlPrivate::setCursorPosition(const QPointF &pos)
    self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate17setCursorPositionERK7QPointF',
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
    Calls Qt's 'void QWidgetTextControlPrivate::setCursorPosition(int pos,
    QTextCursor::MoveMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html#setCursorPosition

    Parameters
    ----------

    pos : int
      Passed on as it is.

    mode : QTextCursor.MoveMode
      Passed on as its number. May be left out, as in Qt: it is then
      QTextCursor.MoveMode.MoveAnchor.
    """
    #  void QWidgetTextControlPrivate::setCursorPosition(int pos,
    #      QTextCursor::MoveMode mode)
    self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate17setCursorPositionEiN11QTextC'
        'ursor8MoveModeE',
        pos, mode.value,
    )

  def setClipboardSelection(self) -> None:
    """
    Calls Qt's 'void QWidgetTextControlPrivate::setClipboardSelection()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html
    """
    #  void QWidgetTextControlPrivate::setClipboardSelection()
    self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate21setClipboardSelectionEv',
    )

  @overload(bool)
  def setCursorVisible(self, visible: bool) -> None:
    """
    Calls Qt's 'void QWidgetTextControlPrivate::setCursorVisible(bool
    visible)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html#setCursorVisible

    Parameters
    ----------

    visible : bool
      Passed on as it is.
    """
    #  void QWidgetTextControlPrivate::setCursorVisible(bool visible)
    self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate16setCursorVisibleEb', visible,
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
    'QWidgetTextControlPrivate::QWidgetTextControlPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html
    """
    #  QWidgetTextControlPrivate::QWidgetTextControlPrivate()
    self._noteCreation(QWidgetTextControlPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN25QWidgetTextControlPrivateC1Ev',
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

  def q_func(self) -> Optional[QWidgetTextControl]:
    """
    Calls Qt's 'QWidgetTextControl *QWidgetTextControlPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html#q_func

    Returns
    -------

    Optional[QWidgetTextControl]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWidgetTextControl *QWidgetTextControlPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate6q_funcEv',
    )
    from . import QWidgetTextControl
    return QWidgetTextControl._cuteAt(address)

  @overload(QKeyEvent)
  @overload(NoneType)
  def cursorMoveKeyEvent(self, e: Optional[QKeyEvent]) -> bool:
    """
    Calls Qt's 'bool QWidgetTextControlPrivate::cursorMoveKeyEvent(QKeyEvent
    *e)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html#cursorMoveKeyEvent

    Parameters
    ----------

    e : Optional[QKeyEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QWidgetTextControlPrivate::cursorMoveKeyEvent(QKeyEvent *e)
    return self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate18cursorMoveKeyEventEP9QKeyEve'
        'nt',
        self._addressOf(e),
    )

  def updateCurrentCharFormat(self) -> None:
    """
    Calls Qt's 'void QWidgetTextControlPrivate::updateCurrentCharFormat()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html
    """
    #  void QWidgetTextControlPrivate::updateCurrentCharFormat()
    self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate23updateCurrentCharFormatEv',
    )

  def indent(self) -> None:
    """
    Calls Qt's 'void QWidgetTextControlPrivate::indent()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html#indent
    """
    #  void QWidgetTextControlPrivate::indent()
    self.uglySide.call('ritual_ZN25QWidgetTextControlPrivate6indentEv')

  def outdent(self) -> None:
    """
    Calls Qt's 'void QWidgetTextControlPrivate::outdent()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html#outdent
    """
    #  void QWidgetTextControlPrivate::outdent()
    self.uglySide.call('ritual_ZN25QWidgetTextControlPrivate7outdentEv')

  def gotoNextTableCell(self) -> None:
    """
    Calls Qt's 'void QWidgetTextControlPrivate::gotoNextTableCell()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html#gotoNextTableCell
    """
    #  void QWidgetTextControlPrivate::gotoNextTableCell()
    self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate17gotoNextTableCellEv',
    )

  def gotoPreviousTableCell(self) -> None:
    """
    Calls Qt's 'void QWidgetTextControlPrivate::gotoPreviousTableCell()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html
    """
    #  void QWidgetTextControlPrivate::gotoPreviousTableCell()
    self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate21gotoPreviousTableCellEv',
    )

  def createAutoBulletList(self) -> None:
    """
    Calls Qt's 'void QWidgetTextControlPrivate::createAutoBulletList()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html
    """
    #  void QWidgetTextControlPrivate::createAutoBulletList()
    self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate20createAutoBulletListEv',
    )

  @overload()
  @overload(Qt.TextFormat)
  @overload(Qt.TextFormat, str)
  @overload(Qt.TextFormat, str, QTextDocument)
  @overload(Qt.TextFormat, str, NoneType)
  def init(
      self,
      format: Qt.TextFormat = Qt.TextFormat.RichText,
      text: str = '',
      document: Optional[QTextDocument] = None,
  ) -> None:
    """
    Calls Qt's 'void QWidgetTextControlPrivate::init(Qt::TextFormat format,
    const QString &text, QTextDocument *document)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html#init

    Parameters
    ----------

    format : Qt.TextFormat
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.TextFormat.RichText.

    text : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    document : Optional[QTextDocument]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void QWidgetTextControlPrivate::init(Qt::TextFormat format, const
    #      QString &text, QTextDocument *document)
    self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate4initEN2Qt10TextFormatERK7QStr'
        'ingP13QTextDocument',
        format.value, text, self._addressOf(document),
    )

  def startDrag(self) -> None:
    """
    Calls Qt's 'void QWidgetTextControlPrivate::startDrag()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html#startDrag
    """
    #  void QWidgetTextControlPrivate::startDrag()
    self.uglySide.call('ritual_ZN25QWidgetTextControlPrivate9startDragEv')

  def repaintCursor(self) -> None:
    """
    Calls Qt's 'void QWidgetTextControlPrivate::repaintCursor()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html#repaintCursor
    """
    #  void QWidgetTextControlPrivate::repaintCursor()
    self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate13repaintCursorEv',
    )

  def repaintSelection(self) -> None:
    """
    Calls Qt's 'void QWidgetTextControlPrivate::repaintSelection()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html#repaintSelection
    """
    #  void QWidgetTextControlPrivate::repaintSelection()
    self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate16repaintSelectionEv',
    )

  @overload(QTextCursor)
  def repaintOldAndNewSelection(self, oldSelection: QTextCursor) -> None:
    """
    Calls Qt's 'void
    QWidgetTextControlPrivate::repaintOldAndNewSelection(const QTextCursor
    &oldSelection)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html

    Parameters
    ----------

    oldSelection : QTextCursor
      Passed on as a value: Qt reads the C++ QTextCursor, which stays
      Python's own.
    """
    #  void QWidgetTextControlPrivate::repaintOldAndNewSelection(const
    #      QTextCursor &oldSelection)
    self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate25repaintOldAndNewSelectionERK'
        '11QTextCursor',
        self._valueOf(oldSelection),
    )

  @overload()
  @overload(bool)
  def selectionChanged(
      self,
      forceEmitSelectionChanged: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QWidgetTextControlPrivate::selectionChanged(bool
    forceEmitSelectionChanged)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html#selectionChanged

    Parameters
    ----------

    forceEmitSelectionChanged : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QWidgetTextControlPrivate::selectionChanged(bool
    #      forceEmitSelectionChanged)
    self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate16selectionChangedEb',
        forceEmitSelectionChanged,
    )

  def _q_updateCurrentCharFormatAndSelection(self) -> None:
    """
    Calls Qt's 'void
    QWidgetTextControlPrivate::_q_updateCurrentCharFormatAndSelection()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html
    """
    #  void
    #      QWidgetTextControlPrivate::_q_updateCurrentCharFormatAndSelection(
    #      )
    self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate38_q_updateCurrentCharFormatAn'
        'dSelectionEv',
    )

  @overload(QTextCursor)
  def _q_emitCursorPosChanged(self, someCursor: QTextCursor) -> None:
    """
    Calls Qt's 'void QWidgetTextControlPrivate::_q_emitCursorPosChanged(const
    QTextCursor &someCursor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html

    Parameters
    ----------

    someCursor : QTextCursor
      Passed on as a value: Qt reads the C++ QTextCursor, which stays
      Python's own.
    """
    #  void QWidgetTextControlPrivate::_q_emitCursorPosChanged(const
    #      QTextCursor &someCursor)
    self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate23_q_emitCursorPosChangedERK11'
        'QTextCursor',
        self._valueOf(someCursor),
    )

  @overload(int, int, int)
  def _q_contentsChanged(
      self,
      from_: int,
      charsRemoved: int,
      charsAdded: int,
  ) -> None:
    """
    Calls Qt's 'void QWidgetTextControlPrivate::_q_contentsChanged(int from,
    int charsRemoved, int charsAdded)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html#_q_contentsChanged

    Parameters
    ----------

    from_ : int
      Passed on as it is.

    charsRemoved : int
      Passed on as it is.

    charsAdded : int
      Passed on as it is.
    """
    #  void QWidgetTextControlPrivate::_q_contentsChanged(int from, int
    #      charsRemoved, int charsAdded)
    self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate18_q_contentsChangedEiii',
        from_, charsRemoved, charsAdded,
    )

  def updateCursorBlinking(self) -> None:
    """
    Calls Qt's 'void QWidgetTextControlPrivate::updateCursorBlinking()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html
    """
    #  void QWidgetTextControlPrivate::updateCursorBlinking()
    self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate20updateCursorBlinkingEv',
    )

  @overload(int, float)
  def extendWordwiseSelection(
      self,
      suggestedNewPosition: int,
      mouseXPosition: float,
  ) -> None:
    """
    Calls Qt's 'void QWidgetTextControlPrivate::extendWordwiseSelection(int
    suggestedNewPosition, qreal mouseXPosition)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html

    Parameters
    ----------

    suggestedNewPosition : int
      Passed on as it is.

    mouseXPosition : float
      Passed on as it is.
    """
    #  void QWidgetTextControlPrivate::extendWordwiseSelection(int
    #      suggestedNewPosition, qreal mouseXPosition)
    self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate23extendWordwiseSelectionEid',
        suggestedNewPosition, mouseXPosition,
    )

  @overload(int)
  def extendBlockwiseSelection(self, suggestedNewPosition: int) -> None:
    """
    Calls Qt's 'void QWidgetTextControlPrivate::extendBlockwiseSelection(int
    suggestedNewPosition)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html

    Parameters
    ----------

    suggestedNewPosition : int
      Passed on as it is.
    """
    #  void QWidgetTextControlPrivate::extendBlockwiseSelection(int
    #      suggestedNewPosition)
    self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate24extendBlockwiseSelectionEi',
        suggestedNewPosition,
    )

  def _q_deleteSelected(self) -> None:
    """
    Calls Qt's 'void QWidgetTextControlPrivate::_q_deleteSelected()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html#_q_deleteSelected
    """
    #  void QWidgetTextControlPrivate::_q_deleteSelected()
    self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate17_q_deleteSelectedEv',
    )

  @overload(QPointF)
  def updateHighlightedAnchor(self, mousePos: QPointF) -> None:
    """
    Calls Qt's 'void
    QWidgetTextControlPrivate::updateHighlightedAnchor(QPointF mousePos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html

    Parameters
    ----------

    mousePos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QWidgetTextControlPrivate::updateHighlightedAnchor(QPointF
    #      mousePos)
    self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate23updateHighlightedAnchorE7QPo'
        'intF',
        self._valueOf(mousePos, 'QPointF'),
    )

  def resetHighlightedAnchor(self) -> None:
    """
    Calls Qt's 'void QWidgetTextControlPrivate::resetHighlightedAnchor()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html
    """
    #  void QWidgetTextControlPrivate::resetHighlightedAnchor()
    self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate22resetHighlightedAnchorEv',
    )

  @overload(QKeyEvent)
  @overload(NoneType)
  def keyPressEvent(self, e: Optional[QKeyEvent]) -> None:
    """
    Calls Qt's 'void QWidgetTextControlPrivate::keyPressEvent(QKeyEvent *e)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html#keyPressEvent

    Parameters
    ----------

    e : Optional[QKeyEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWidgetTextControlPrivate::keyPressEvent(QKeyEvent *e)
    self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate13keyPressEventEP9QKeyEvent',
        self._addressOf(e),
    )

  @overload(
      QEvent, Qt.MouseButton, QPointF, Qt.KeyboardModifiers, Qt.MouseButtons,
      QPointF,
  )
  @overload(
      NoneType, Qt.MouseButton, QPointF, Qt.KeyboardModifiers,
      Qt.MouseButtons, QPointF,
  )
  def mousePressEvent(
      self,
      e: Optional[QEvent],
      button: Qt.MouseButton,
      pos: QPointF,
      modifiers: Qt.KeyboardModifiers,
      buttons: Qt.MouseButtons,
      globalPos: QPointF,
  ) -> None:
    """
    Calls Qt's 'void QWidgetTextControlPrivate::mousePressEvent(QEvent *e,
    Qt::MouseButton button, const QPointF &pos, Qt::KeyboardModifiers
    modifiers, Qt::MouseButtons buttons, const QPointF &globalPos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html#mousePressEvent

    Parameters
    ----------

    e : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    button : Qt.MouseButton
      Passed on as its number.

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    modifiers : Qt.KeyboardModifiers
      Passed on as its number.

    buttons : Qt.MouseButtons
      Passed on as its number.

    globalPos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QWidgetTextControlPrivate::mousePressEvent(QEvent *e,
    #      Qt::MouseButton button, const QPointF &pos, Qt::KeyboardModifiers
    #      modifiers, Qt::MouseButtons buttons, const QPointF &globalPos)
    self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate15mousePressEventEP6QEventN2Qt'
        '11MouseButtonERK7QPointF6QFlagsINS2_16KeyboardModifierEES7_IS3_ES6'
        '_',
        self._addressOf(e), button.value, self._valueOf(pos, 'QPointF'),
        modifiers.value, buttons.value, self._valueOf(globalPos, 'QPointF'),
    )

  @overload(
      QEvent, Qt.MouseButton, QPointF, Qt.KeyboardModifiers, Qt.MouseButtons,
      QPointF,
  )
  @overload(
      NoneType, Qt.MouseButton, QPointF, Qt.KeyboardModifiers,
      Qt.MouseButtons, QPointF,
  )
  def mouseMoveEvent(
      self,
      e: Optional[QEvent],
      button: Qt.MouseButton,
      pos: QPointF,
      modifiers: Qt.KeyboardModifiers,
      buttons: Qt.MouseButtons,
      globalPos: QPointF,
  ) -> None:
    """
    Calls Qt's 'void QWidgetTextControlPrivate::mouseMoveEvent(QEvent *e,
    Qt::MouseButton button, const QPointF &pos, Qt::KeyboardModifiers
    modifiers, Qt::MouseButtons buttons, const QPointF &globalPos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html#mouseMoveEvent

    Parameters
    ----------

    e : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    button : Qt.MouseButton
      Passed on as its number.

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    modifiers : Qt.KeyboardModifiers
      Passed on as its number.

    buttons : Qt.MouseButtons
      Passed on as its number.

    globalPos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QWidgetTextControlPrivate::mouseMoveEvent(QEvent *e,
    #      Qt::MouseButton button, const QPointF &pos, Qt::KeyboardModifiers
    #      modifiers, Qt::MouseButtons buttons, const QPointF &globalPos)
    self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate14mouseMoveEventEP6QEventN2Qt1'
        '1MouseButtonERK7QPointF6QFlagsINS2_16KeyboardModifierEES7_IS3_ES6_',
        self._addressOf(e), button.value, self._valueOf(pos, 'QPointF'),
        modifiers.value, buttons.value, self._valueOf(globalPos, 'QPointF'),
    )

  @overload(
      QEvent, Qt.MouseButton, QPointF, Qt.KeyboardModifiers, Qt.MouseButtons,
      QPointF,
  )
  @overload(
      NoneType, Qt.MouseButton, QPointF, Qt.KeyboardModifiers,
      Qt.MouseButtons, QPointF,
  )
  def mouseReleaseEvent(
      self,
      e: Optional[QEvent],
      button: Qt.MouseButton,
      pos: QPointF,
      modifiers: Qt.KeyboardModifiers,
      buttons: Qt.MouseButtons,
      globalPos: QPointF,
  ) -> None:
    """
    Calls Qt's 'void QWidgetTextControlPrivate::mouseReleaseEvent(QEvent *e,
    Qt::MouseButton button, const QPointF &pos, Qt::KeyboardModifiers
    modifiers, Qt::MouseButtons buttons, const QPointF &globalPos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html#mouseReleaseEvent

    Parameters
    ----------

    e : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    button : Qt.MouseButton
      Passed on as its number.

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    modifiers : Qt.KeyboardModifiers
      Passed on as its number.

    buttons : Qt.MouseButtons
      Passed on as its number.

    globalPos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QWidgetTextControlPrivate::mouseReleaseEvent(QEvent *e,
    #      Qt::MouseButton button, const QPointF &pos, Qt::KeyboardModifiers
    #      modifiers, Qt::MouseButtons buttons, const QPointF &globalPos)
    self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate17mouseReleaseEventEP6QEventN2'
        'Qt11MouseButtonERK7QPointF6QFlagsINS2_16KeyboardModifierEES7_IS3_E'
        'S6_',
        self._addressOf(e), button.value, self._valueOf(pos, 'QPointF'),
        modifiers.value, buttons.value, self._valueOf(globalPos, 'QPointF'),
    )

  @overload(
      QEvent, Qt.MouseButton, QPointF, Qt.KeyboardModifiers, Qt.MouseButtons,
      QPointF,
  )
  @overload(
      NoneType, Qt.MouseButton, QPointF, Qt.KeyboardModifiers,
      Qt.MouseButtons, QPointF,
  )
  def mouseDoubleClickEvent(
      self,
      e: Optional[QEvent],
      button: Qt.MouseButton,
      pos: QPointF,
      modifiers: Qt.KeyboardModifiers,
      buttons: Qt.MouseButtons,
      globalPos: QPointF,
  ) -> None:
    """
    Calls Qt's 'void QWidgetTextControlPrivate::mouseDoubleClickEvent(QEvent
    *e, Qt::MouseButton button, const QPointF &pos, Qt::KeyboardModifiers
    modifiers, Qt::MouseButtons buttons, const QPointF &globalPos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html

    Parameters
    ----------

    e : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    button : Qt.MouseButton
      Passed on as its number.

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    modifiers : Qt.KeyboardModifiers
      Passed on as its number.

    buttons : Qt.MouseButtons
      Passed on as its number.

    globalPos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QWidgetTextControlPrivate::mouseDoubleClickEvent(QEvent *e,
    #      Qt::MouseButton button, const QPointF &pos, Qt::KeyboardModifiers
    #      modifiers, Qt::MouseButtons buttons, const QPointF &globalPos)
    self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate21mouseDoubleClickEventEP6QEve'
        'ntN2Qt11MouseButtonERK7QPointF6QFlagsINS2_16KeyboardModifierEES7_I'
        'S3_ES6_',
        self._addressOf(e), button.value, self._valueOf(pos, 'QPointF'),
        modifiers.value, buttons.value, self._valueOf(globalPos, 'QPointF'),
    )

  @overload(
      QEvent, QEvent.Type, Qt.MouseButton, QPointF, Qt.KeyboardModifiers,
      Qt.MouseButtons, QPointF,
  )
  @overload(
      NoneType, QEvent.Type, Qt.MouseButton, QPointF, Qt.KeyboardModifiers,
      Qt.MouseButtons, QPointF,
  )
  def sendMouseEventToInputContext(
      self,
      e: Optional[QEvent],
      eventType: QEvent.Type,
      button: Qt.MouseButton,
      pos: QPointF,
      modifiers: Qt.KeyboardModifiers,
      buttons: Qt.MouseButtons,
      globalPos: QPointF,
  ) -> bool:
    """
    Calls Qt's 'bool
    QWidgetTextControlPrivate::sendMouseEventToInputContext(QEvent *e,
    QEvent::Type eventType, Qt::MouseButton button, const QPointF &pos,
    Qt::KeyboardModifiers modifiers, Qt::MouseButtons buttons, const QPointF
    &globalPos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html

    Parameters
    ----------

    e : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    eventType : QEvent.Type
      Passed on as its number.

    button : Qt.MouseButton
      Passed on as its number.

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    modifiers : Qt.KeyboardModifiers
      Passed on as its number.

    buttons : Qt.MouseButtons
      Passed on as its number.

    globalPos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  bool QWidgetTextControlPrivate::sendMouseEventToInputContext(QEvent
    #      *e, QEvent::Type eventType, Qt::MouseButton button, const QPointF
    #      &pos, Qt::KeyboardModifiers modifiers, Qt::MouseButtons buttons,
    #      const QPointF &globalPos)
    return self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate28sendMouseEventToInputContext'
        'EP6QEventNS0_4TypeEN2Qt11MouseButtonERK7QPointF6QFlagsINS3_16Keybo'
        'ardModifierEES8_IS4_ES7_',
        self._addressOf(e), eventType.value, button.value, self._valueOf(pos,
        'QPointF'), modifiers.value, buttons.value, self._valueOf(globalPos,
        'QPointF'),
    )

  @overload(QPointF, QPointF, QWidget)
  @overload(QPointF, QPointF, NoneType)
  def contextMenuEvent(
      self,
      screenPos: QPointF,
      docPos: QPointF,
      contextWidget: Optional[QWidget],
  ) -> None:
    """
    Calls Qt's 'void QWidgetTextControlPrivate::contextMenuEvent(const
    QPointF &screenPos, const QPointF &docPos, QWidget *contextWidget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html#contextMenuEvent

    Parameters
    ----------

    screenPos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    docPos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    contextWidget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWidgetTextControlPrivate::contextMenuEvent(const QPointF
    #      &screenPos, const QPointF &docPos, QWidget *contextWidget)
    self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate16contextMenuEventERK7QPointFS'
        '2_P7QWidget',
        self._valueOf(screenPos, 'QPointF'), self._valueOf(docPos,
        'QPointF'), self._addressOf(contextWidget),
    )

  @overload(QFocusEvent)
  @overload(NoneType)
  def focusEvent(self, e: Optional[QFocusEvent]) -> None:
    """
    Calls Qt's 'void QWidgetTextControlPrivate::focusEvent(QFocusEvent *e)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html#focusEvent

    Parameters
    ----------

    e : Optional[QFocusEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWidgetTextControlPrivate::focusEvent(QFocusEvent *e)
    self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate10focusEventEP11QFocusEvent',
        self._addressOf(e),
    )

  @overload(QEvent, QMimeData)
  @overload(QEvent, NoneType)
  @overload(NoneType, QMimeData)
  @overload(NoneType, NoneType)
  def dragEnterEvent(
      self,
      e: Optional[QEvent],
      mimeData: Optional[QMimeData],
  ) -> bool:
    """
    Calls Qt's 'bool QWidgetTextControlPrivate::dragEnterEvent(QEvent *e,
    const QMimeData *mimeData)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html#dragEnterEvent

    Parameters
    ----------

    e : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    mimeData : Optional[QMimeData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QWidgetTextControlPrivate::dragEnterEvent(QEvent *e, const
    #      QMimeData *mimeData)
    return self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate14dragEnterEventEP6QEventPK9QM'
        'imeData',
        self._addressOf(e), self._addressOf(mimeData),
    )

  def dragLeaveEvent(self) -> None:
    """
    Calls Qt's 'void QWidgetTextControlPrivate::dragLeaveEvent()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html#dragLeaveEvent
    """
    #  void QWidgetTextControlPrivate::dragLeaveEvent()
    self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate14dragLeaveEventEv',
    )

  @overload(QEvent, QMimeData, QPointF)
  @overload(QEvent, NoneType, QPointF)
  @overload(NoneType, QMimeData, QPointF)
  @overload(NoneType, NoneType, QPointF)
  def dragMoveEvent(
      self,
      e: Optional[QEvent],
      mimeData: Optional[QMimeData],
      pos: QPointF,
  ) -> bool:
    """
    Calls Qt's 'bool QWidgetTextControlPrivate::dragMoveEvent(QEvent *e,
    const QMimeData *mimeData, const QPointF &pos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html#dragMoveEvent

    Parameters
    ----------

    e : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    mimeData : Optional[QMimeData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  bool QWidgetTextControlPrivate::dragMoveEvent(QEvent *e, const
    #      QMimeData *mimeData, const QPointF &pos)
    return self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate13dragMoveEventEP6QEventPK9QMi'
        'meDataRK7QPointF',
        self._addressOf(e), self._addressOf(mimeData), self._valueOf(pos,
        'QPointF'),
    )

  @overload(QMimeData, QPointF, Qt.DropAction, QObject)
  @overload(QMimeData, QPointF, Qt.DropAction, NoneType)
  @overload(NoneType, QPointF, Qt.DropAction, QObject)
  @overload(NoneType, QPointF, Qt.DropAction, NoneType)
  def dropEvent(
      self,
      mimeData: Optional[QMimeData],
      pos: QPointF,
      dropAction: Qt.DropAction,
      source: Optional[QObject],
  ) -> bool:
    """
    Calls Qt's 'bool QWidgetTextControlPrivate::dropEvent(const QMimeData
    *mimeData, const QPointF &pos, Qt::DropAction dropAction, QObject
    *source)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html#dropEvent

    Parameters
    ----------

    mimeData : Optional[QMimeData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    dropAction : Qt.DropAction
      Passed on as its number.

    source : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QWidgetTextControlPrivate::dropEvent(const QMimeData *mimeData,
    #      const QPointF &pos, Qt::DropAction dropAction, QObject *source)
    return self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate9dropEventEPK9QMimeDataRK7QPoi'
        'ntFN2Qt10DropActionEP7QObject',
        self._addressOf(mimeData), self._valueOf(pos, 'QPointF'),
        dropAction.value, self._addressOf(source, 'QObject'),
    )

  @overload(QInputMethodEvent)
  @overload(NoneType)
  def inputMethodEvent(self, e: Optional[QInputMethodEvent]) -> None:
    """
    Calls Qt's 'void
    QWidgetTextControlPrivate::inputMethodEvent(QInputMethodEvent *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html#inputMethodEvent

    Parameters
    ----------

    e : Optional[QInputMethodEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWidgetTextControlPrivate::inputMethodEvent(QInputMethodEvent
    #      *a0)
    self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate16inputMethodEventEP17QInputMe'
        'thodEvent',
        self._addressOf(e),
    )

  @overload()
  @overload(str)
  def activateLinkUnderCursor(self, href: str = '') -> None:
    """
    Calls Qt's 'void
    QWidgetTextControlPrivate::activateLinkUnderCursor(QString href)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html

    Parameters
    ----------

    href : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void QWidgetTextControlPrivate::activateLinkUnderCursor(QString href)
    self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate23activateLinkUnderCursorE7QSt'
        'ring',
        href,
    )

  @overload(QPoint, QPointF, QWidget)
  @overload(QPoint, QPointF, NoneType)
  def showToolTip(
      self,
      globalPos: QPoint,
      pos: QPointF,
      contextWidget: Optional[QWidget],
  ) -> None:
    """
    Calls Qt's 'void QWidgetTextControlPrivate::showToolTip(const QPoint
    &globalPos, const QPointF &pos, QWidget *contextWidget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html#showToolTip

    Parameters
    ----------

    globalPos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    contextWidget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWidgetTextControlPrivate::showToolTip(const QPoint &globalPos,
    #      const QPointF &pos, QWidget *contextWidget)
    self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate11showToolTipERK6QPointRK7QPoi'
        'ntFP7QWidget',
        self._valueOf(globalPos), self._valueOf(pos, 'QPointF'),
        self._addressOf(contextWidget),
    )

  def commitPreedit(self) -> None:
    """
    Calls Qt's 'void QWidgetTextControlPrivate::commitPreedit()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html#commitPreedit
    """
    #  void QWidgetTextControlPrivate::commitPreedit()
    self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate13commitPreeditEv',
    )

  def insertParagraphSeparator(self) -> None:
    """
    Calls Qt's 'void QWidgetTextControlPrivate::insertParagraphSeparator()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html
    """
    #  void QWidgetTextControlPrivate::insertParagraphSeparator()
    self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate24insertParagraphSeparatorEv',
    )

  @overload(str)
  @overload(str, Qt.TextFormat)
  def append(
      self,
      text: str,
      format: Qt.TextFormat = Qt.TextFormat.AutoText,
  ) -> None:
    """
    Calls Qt's 'void QWidgetTextControlPrivate::append(const QString &text,
    Qt::TextFormat format)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html#append

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    format : Qt.TextFormat
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.TextFormat.AutoText.
    """
    #  void QWidgetTextControlPrivate::append(const QString &text,
    #      Qt::TextFormat format)
    self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate6appendERK7QStringN2Qt10TextFo'
        'rmatE',
        text, format.value,
    )

  def _q_copyLink(self) -> None:
    """
    Calls Qt's 'void QWidgetTextControlPrivate::_q_copyLink()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html#_q_copyLink
    """
    #  void QWidgetTextControlPrivate::_q_copyLink()
    self.uglySide.call('ritual_ZN25QWidgetTextControlPrivate11_q_copyLinkEv')

  @overload(QTextBlock)
  def _q_updateBlock(self, block: QTextBlock) -> None:
    """
    Calls Qt's 'void QWidgetTextControlPrivate::_q_updateBlock(const
    QTextBlock &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html#_q_updateBlock

    Parameters
    ----------

    block : QTextBlock
      Passed on as a value: Qt reads the C++ QTextBlock, which stays Python's
      own.
    """
    #  void QWidgetTextControlPrivate::_q_updateBlock(const QTextBlock &a0)
    self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate14_q_updateBlockERK10QTextBloc'
        'k',
        self._valueOf(block),
    )

  def _q_documentLayoutChanged(self) -> None:
    """
    Calls Qt's 'void QWidgetTextControlPrivate::_q_documentLayoutChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgettextcontrolprivate.html
    """
    #  void QWidgetTextControlPrivate::_q_documentLayoutChanged()
    self.uglySide.call(
        'ritual_ZN25QWidgetTextControlPrivate24_q_documentLayoutChangedEv',
    )

  @staticmethod
  def _q_setCursorAfterUndoRedo(*__, **_) -> Never:
    """
    Qt's 'void QWidgetTextControlPrivate::_q_setCursorAfterUndoRedo(int
    undoPosition, int charsAdded, int charsRemoved)': cannot be called and
    cannot be called through the meta-object and cannot be copied: no header
    file has its code, Qt's source does not mark it or its class for use from
    outside Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QWidgetTextControlPrivate._q_setCursorAfterUndoRedo' has no cute "
        "function yet. Qt's 'void "
        "QWidgetTextControlPrivate::_q_setCursorAfterUndoRedo(int "
        "undoPosition, int charsAdded, int charsRemoved)': cannot be called "
        "and cannot be called through the meta-object and cannot be copied: "
        "no header file has its code, Qt's source does not mark it or its "
        "class for use from outside Qt or writes it 'inline' or nowhere, "
        "and it is no signal, slot or invokable function giving back "
        "nothing, of a class built on QObject, and Qt's source has no code "
        "for it that could be told from the rest.")

  @staticmethod
  def paste(*__, **_) -> Never:
    """
    Qt's 'void QWidgetTextControlPrivate::paste(const QMimeData *source)':
    cannot be called and cannot be called through the meta-object and cannot
    be copied: no header file has its code, Qt's source does not mark it or
    its class for use from outside Qt or writes it 'inline' or nowhere, and
    it is no signal, slot or invokable function giving back nothing, of a
    class built on QObject, and Qt's source has no code for it that could be
    told from the rest.
    """
    raise NotImplementedError(
        "'QWidgetTextControlPrivate.paste' has no cute function yet. Qt's "
        "'void QWidgetTextControlPrivate::paste(const QMimeData *source)': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")

  @staticmethod
  def selectionRect(*__, **_) -> Never:
    """
    - Qt's 'QRectF QWidgetTextControlPrivate::selectionRect(const QTextCursor
      &cursor) const': cannot be called and cannot be called through the
      meta-object and cannot be copied: no header file has its code, Qt's
      source does not mark it or its class for use from outside Qt or writes
      it 'inline' or nowhere, and it is no signal, slot or invokable function
      giving back nothing, of a class built on QObject, and Qt's source has
      no code for it that could be told from the rest.
    - Qt's 'QRectF QWidgetTextControlPrivate::selectionRect() const': leans
      on 'QWidgetTextControlPrivate::selectionRect(QTextCursor const&)
      const', which Qt's source does not mark for use from outside Qt and has
      no code for that could be taken.
    """
    raise NotImplementedError(
        "'QWidgetTextControlPrivate.selectionRect' has no cute function "
        "yet. Qt's 'QRectF QWidgetTextControlPrivate::selectionRect(const "
        "QTextCursor &cursor) const': cannot be called and cannot be called "
        "through the meta-object and cannot be copied: no header file has "
        "its code, Qt's source does not mark it or its class for use from "
        "outside Qt or writes it 'inline' or nowhere, and it is no signal, "
        "slot or invokable function giving back nothing, of a class built "
        "on QObject, and Qt's source has no code for it that could be told "
        "from the rest. Qt's 'QRectF "
        "QWidgetTextControlPrivate::selectionRect() const': leans on "
        "'QWidgetTextControlPrivate::selectionRect(QTextCursor const&) "
        "const', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def setBlinkingCursorEnabled(*__, **_) -> Never:
    """
    Qt's 'void QWidgetTextControlPrivate::setBlinkingCursorEnabled(bool
    enable)': cannot be called and cannot be called through the meta-object
    and cannot be copied: no header file has its code, Qt's source does not
    mark it or its class for use from outside Qt or writes it 'inline' or
    nowhere, and it is no signal, slot or invokable function giving back
    nothing, of a class built on QObject, and Qt's source has no code for it
    that could be told from the rest.
    """
    raise NotImplementedError(
        "'QWidgetTextControlPrivate.setBlinkingCursorEnabled' has no cute "
        "function yet. Qt's 'void "
        "QWidgetTextControlPrivate::setBlinkingCursorEnabled(bool enable)': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")
