"""
QQuickTextInputPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquicktextinput_p_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickTextInputPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList
from ..QtGui import QAccessible, QClipboard, QTextLine
from . import QQuickImplicitSizeItemPrivate, QQuickTextInput

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QChar, QPointF, QRectF
  from ..QtGui import QContextMenuEvent, QFocusEvent, QInputMethodEvent
  from ..QtGui import QKeyEvent, QMouseEvent
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QChar = WAIT['QChar']
  QContextMenuEvent = WAIT['QContextMenuEvent']
  QFocusEvent = WAIT['QFocusEvent']
  QInputMethodEvent = WAIT['QInputMethodEvent']
  QKeyEvent = WAIT['QKeyEvent']
  QMouseEvent = WAIT['QMouseEvent']
  QPointF = WAIT['QPointF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickTextInputPrivate(QQuickImplicitSizeItemPrivate):
  """
  The cute side of Qt's QQuickTextInputPrivate: a plain Python object
  standing in front of one C++ QQuickTextInputPrivate.

  It is built on the cute 'QQuickImplicitSizeItemPrivate', as Qt's
  QQuickTextInputPrivate is built on Qt's QQuickImplicitSizeItemPrivate, and
  has everything that class has. Qt's QQuickTextInputPrivate is built on Qt's
  QAccessible::ActivationObserver as well, which is not reflected.

  What exists
  -----------

  Every function of Qt's QQuickTextInputPrivate that has a ritual and that
  Python can call so far, 108 names in all: 'q_func', 'init', 'cancelInput',
  'ensureVisible', 'updateHorizontalScroll', 'updateVerticalScroll',
  'determineHorizontalAlignment', 'setHAlign', 'mirrorChange',
  'handleContextMenuEvent', 'sendMouseEventToInputContext',
  'effectiveInputMethodHints', 'handleFocusEvent', 'readOnlyChanged',
  'echoModeChanged', 'accessibilityActiveChanged', 'accessibleRole', 'get',
  'hasPendingTripleClick', 'setNativeCursorEnabled', 'nextMaskBlank',
  'prevMaskBlank', 'isUndoAvailable', 'isRedoAvailable', 'clearUndo',
  'allSelected', 'hasSelectedText', 'setSelection', 'selectedText',
  'textBeforeSelection', 'textAfterSelection', 'selectionStart',
  'selectionEnd', 'anchorRectangle', 'positionAt', 'removeSelection',
  'start', 'end', 'realText', 'copy', 'paste', 'commitPreedit',
  'cancelPreedit', 'cursorMoveStyle', 'setCursorMoveStyle', 'moveCursor',
  'cursorForward', 'cursorWordForward', 'cursorWordBackward', 'home',
  'backspace', 'del_', 'deselect', 'selectAll', 'insert', 'clear',
  'selectWordAtPos', 'setCursorPosition', 'fixup', 'inputMask',
  'setInputMask', 'composeMode', 'preeditAreaText',
  'updatePasswordEchoEditing', 'cancelPasswordEchoTimer', 'textDirection',
  'layoutDirection', 'setLayoutDirection', 'processInputMethodEvent',
  'processKeyEvent', 'setBlinkingCursorEnabled', 'updateCursorBlinking',
  'updateLayout', 'updateBaselineOffset', 'calculateImplicitWidthForText',
  'getImplicitWidth', 'padding', 'setTopPadding', 'setLeftPadding',
  'setRightPadding', 'setBottomPadding', 'isImplicitResizeEnabled',
  'setImplicitResizeEnabled', 'removeSelectedText', 'internalSetText',
  'updateDisplayText', 'internalInsert', 'internalDelete',
  'internalDeselect', 'internalUndo', 'internalRedo', 'emitUndoRedoChanged',
  'emitCursorPositionChanged', 'finishChange', 'addCommand', 'separate',
  'separateSelection', 'deleteStartOfWord', 'deleteEndOfWord',
  'deleteEndOfLine', 'parseInputMask', 'isValidInput', 'hasAcceptableInput',
  'checkIsValid', 'maskString', 'clearString', 'stripString', 'findInMask'.
  It can be made from Python, in 1 way; see '__init__'. The data members of
  Qt's QQuickTextInputPrivate that Python can read are attributes, 74 in all:
  'tripleClickTimer', 'contentSize', 'pressPos', 'tripleClickStartPoint',
  'cursorComponent', 'm_validator', 'hscroll', 'vscroll', 'm_text',
  'm_inputMask', 'm_cancelText', 'font', 'sourceFont', 'cursorItem',
  'textNode', 'm_inputControl', 'm_transactions', 'm_history', 'color',
  'selectionColor', 'selectedTextColor', 'lastSelectionStart',
  'lastSelectionEnd', 'm_cursor', 'm_preeditCursor', 'm_undoPreeditState',
  'm_blinkEnabled', 'm_blinkTimer', 'm_maxLength', 'm_lastCursorPos',
  'm_undoState', 'm_selstart', 'm_selend', 'inputMethodHints', 'hAlign',
  'vAlign', 'wrapMode', 'm_echoMode', 'renderType', 'updateType',
  'mouseSelectionMode', 'm_layoutDirection', 'm_blank',
  'm_passwordCharacter', 'm_passwordMaskDelay', 'focusOnPress',
  'cursorVisible', 'cursorPending', 'autoScroll', 'selectByMouse',
  'canPaste', 'canPasteValid', 'canUndo', 'canRedo', 'hAlignImplicit',
  'selectPressed', 'hadSelectionOnMousePress', 'textLayoutDirty',
  'persistentSelection', 'hasImState', 'm_separator', 'm_readOnly',
  'm_textDirty', 'm_preeditDirty', 'm_selDirty', 'm_validInput',
  'm_acceptableInput', 'm_blinkStatus', 'm_passwordEchoEditing', 'inLayout',
  'requireImplicitWidth', 'overwriteMode', 'containsUnscalableGlyphs',
  'selectByTouchDrag'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickTextInput *QQuickTextInputPrivate::q_func() const':
    takes in Python what 'QQuickTextInput *QQuickTextInputPrivate::q_func()'
    takes.
  - Qt's 'QQuickTextInputPrivate::~QQuickTextInputPrivate()': the destructor:
    Python never removes a C++ QQuickTextInputPrivate.
  - Qt's 'writes the data member QPointer<QQmlComponent>
    QQuickTextInputPrivate::cursorComponent': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QValidator>
    QQuickTextInputPrivate::m_validator': a data member of a type Python has
    no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 115 functions Qt declares: 1 cannot be called and cannot be called
  through the meta-object and cannot be copied; 1 not a gap.

  What to expect
  --------------

  - The C++ QQuickTextInputPrivate is created at the first use, not by
    'QQuickTextInputPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickTextInputPrivate.
  - Each name of Qt's QQuickTextInputPrivate that has no cute function yet,
    'startCreatingCursor', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QQuickTextInputPrivate, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class CommandType(CuteNum):
    """
    The enum 'QQuickTextInputPrivate::CommandType' of Qt, with the 7 names Qt
    gives in it.
    """

    Separator = Kee[int](0)
    Insert = Kee[int](1)
    Remove = Kee[int](2)
    Delete = Kee[int](3)
    RemoveSelection = Kee[int](4)
    DeleteSelection = Kee[int](5)
    SetSelection = Kee[int](6)

  class DrawFlags(CuteNum):
    """
    The enum 'QQuickTextInputPrivate::DrawFlags' of Qt, with the 4 names Qt
    gives in it.
    """

    DrawText = Kee[int](1)
    DrawSelections = Kee[int](2)
    DrawCursor = Kee[int](4)
    DrawAll = Kee[int](7)

  class UpdateType(CuteNum):
    """
    The enum 'QQuickTextInputPrivate::UpdateType' of Qt, with the 3 names Qt
    gives in it.
    """

    UpdateNone = Kee[int](0)
    UpdateOnlyPreprocess = Kee[int](1)
    UpdatePaintNode = Kee[int](2)

  class ValidatorState(CuteNum):
    """
    The enum 'QQuickTextInputPrivate::ValidatorState' of Qt, with the 3 names
    Qt gives in it.
    """

    InvalidInput = Kee[int](0)
    IntermediateInput = Kee[int](1)
    AcceptableInput = Kee[int](2)

  #  The classes Qt writes inside QQuickTextInputPrivate, each a class in
  #  here as in C++.

  class Command(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickTextInputPrivate::Command: a plain Python
    object standing in front of one C++ QQuickTextInputPrivate::Command.

    C++ hands a QQuickTextInputPrivate::Command around as a copy, so every
    C++ QQuickTextInputPrivate::Command behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QQuickTextInputPrivate::Command yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuickTextInputPrivate::Command that Python can read are attributes, 5 in
    all: 'type', 'uc', 'pos', 'selStart', 'selEnd'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickTextInputPrivate::Command::Command(CommandType t, int p,
      QChar c, int ss, int se)': names the enum
      'QQuickTextInputPrivate::CommandType', whose class cannot be named
      here.
    - Qt's 'QQuickTextInputPrivate::Command::~Command()': the destructor:
      Python removes its C++ QQuickTextInputPrivate::Command by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ QQuickTextInputPrivate::Command is created at the first use,
      not by 'QQuickTextInputPrivate::Command(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickTextInputPrivate::Command back gives a copy
      the ritual made for Python, in a new cute
      QQuickTextInputPrivate::Command.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickTextInputPrivate::Command'

    #  Qt's '~QQuickTextInputPrivate::Command()'. Naming it makes this a
    #  value class: Python owns every C++ QQuickTextInputPrivate::Command
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN22QQuickTextInputPrivate7CommandD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickTextInputPrivate::Command, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    type = Field()
    uc = Field()
    pos = Field()
    selStart = Field()
    selEnd = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @type.GET
    def _getType(self) -> int:
      """
      Reads Qt's data member 'uint QQuickTextInputPrivate::Command::type'.
      """
      #  reads the data member uint QQuickTextInputPrivate::Command::type
      return self.uglySide.call(
          'ritual_get_22QQuickTextInputPrivate7Command4type',
      )

    @uc.GET
    def _getUc(self) -> QChar:
      """
      Reads Qt's data member 'QChar QQuickTextInputPrivate::Command::uc' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QQuickTextInputPrivate::Command. It keeps this
      object alive while it is held.
      """
      #  reads the data member QChar QQuickTextInputPrivate::Command::uc
      address = self.uglySide.call(
          'ritual_get_22QQuickTextInputPrivate7Command2uc',
      )
      from ..QtCore import QChar
      return QChar._cuteInside(address, self)

    @pos.GET
    def _getPos(self) -> int:
      """
      Reads Qt's data member 'int QQuickTextInputPrivate::Command::pos'.
      """
      #  reads the data member int QQuickTextInputPrivate::Command::pos
      return self.uglySide.call(
          'ritual_get_22QQuickTextInputPrivate7Command3pos',
      )

    @selStart.GET
    def _getSelStart(self) -> int:
      """
      Reads Qt's data member 'int QQuickTextInputPrivate::Command::selStart'.
      """
      #  reads the data member int QQuickTextInputPrivate::Command::selStart
      return self.uglySide.call(
          'ritual_get_22QQuickTextInputPrivate7Command8selStart',
      )

    @selEnd.GET
    def _getSelEnd(self) -> int:
      """
      Reads Qt's data member 'int QQuickTextInputPrivate::Command::selEnd'.
      """
      #  reads the data member int QQuickTextInputPrivate::Command::selEnd
      return self.uglySide.call(
          'ritual_get_22QQuickTextInputPrivate7Command6selEnd',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @type.SET
    def _setType(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QQuickTextInputPrivate::Command::type'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('type', value, int)
      #  writes the data member uint QQuickTextInputPrivate::Command::type
      self.uglySide.call(
          'ritual_set_22QQuickTextInputPrivate7Command4type', value,
      )

    @uc.SET
    def _setUc(self, value: QChar) -> None:
      """
      Writes Qt's data member 'QChar QQuickTextInputPrivate::Command::uc'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QChar
      if not isinstance(value, QChar):
        raise TypeException('uc', value, QChar)
      #  writes the data member QChar QQuickTextInputPrivate::Command::uc
      self.uglySide.call(
          'ritual_set_22QQuickTextInputPrivate7Command2uc',
          self._valueOf(value),
      )

    @pos.SET
    def _setPos(self, value: int) -> None:
      """
      Writes Qt's data member 'int QQuickTextInputPrivate::Command::pos'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('pos', value, int)
      #  writes the data member int QQuickTextInputPrivate::Command::pos
      self.uglySide.call(
          'ritual_set_22QQuickTextInputPrivate7Command3pos', value,
      )

    @selStart.SET
    def _setSelStart(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuickTextInputPrivate::Command::selStart'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('selStart', value, int)
      #  writes the data member int QQuickTextInputPrivate::Command::selStart
      self.uglySide.call(
          'ritual_set_22QQuickTextInputPrivate7Command8selStart', value,
      )

    @selEnd.SET
    def _setSelEnd(self, value: int) -> None:
      """
      Writes Qt's data member 'int QQuickTextInputPrivate::Command::selEnd'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('selEnd', value, int)
      #  writes the data member int QQuickTextInputPrivate::Command::selEnd
      self.uglySide.call(
          'ritual_set_22QQuickTextInputPrivate7Command6selEnd', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Command:
      """
      Gives a new QQuickTextInputPrivate::Command made by Qt's copy
      constructor: a C++ QQuickTextInputPrivate::Command of its own, which
      Python owns, holding what this one holds.
      """
      return QQuickTextInputPrivate.Command(self)

    def __deepcopy__(self, memo: dict) -> Command:
      """As '__copy__': C++ copies a QQuickTextInputPrivate::Command whole."""
      return QQuickTextInputPrivate.Command(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickTextInputPrivate::Command::Command()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquicktextinputprivate-command.html#Command
      """
      #  QQuickTextInputPrivate::Command::Command()
      self._noteCreation(
          QQuickTextInputPrivate.Command, lambda: Rituals.callFrom(
              'QtQuick', 'ritual_ZN22QQuickTextInputPrivate7CommandC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQuickTextInputPrivate.Command) -> None:
      """
      Notes what was given, for Qt's
      'QQuickTextInputPrivate::Command::Command(const
      QQuickTextInputPrivate::Command &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquicktextinputprivate-command.html#Command

      Parameters
      ----------

      other : QQuickTextInputPrivate.Command
        Passed on as a value: Qt reads the C++
        QQuickTextInputPrivate::Command, which stays Python's own.
      """
      #  QQuickTextInputPrivate::Command::Command(const
      #      QQuickTextInputPrivate::Command &other)
      self._noteCreation(
          QQuickTextInputPrivate.Command, lambda: Rituals.callFrom(
              'QtQuick', 'ritual_ZN22QQuickTextInputPrivate7CommandC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Qt's 'QList<QQuickTextInputPrivate::Command>': the list of
  #  QQuickTextInputPrivate::Command, which 'QList[Command]' gives. It is
  #  made here, so that there is one as soon as there can be a
  #  QQuickTextInputPrivate::Command.
  QList.createSpecialization(
      Command, 'value',
      make='ritual_list_make_QQuickTextInputPrivate__Command',
      add='ritual_list_add_QQuickTextInputPrivate__Command',
      size='ritual_list_size_QQuickTextInputPrivate__Command',
      at='ritual_list_at_QQuickTextInputPrivate__Command',
      drop='ritual_list_drop_QQuickTextInputPrivate__Command',
  )

  class ExtraData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickTextInputPrivate::ExtraData: a plain Python
    object standing in front of one C++ QQuickTextInputPrivate::ExtraData.

    C++ hands a QQuickTextInputPrivate::ExtraData around as a copy, so every
    C++ QQuickTextInputPrivate::ExtraData behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QQuickTextInputPrivate::ExtraData yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuickTextInputPrivate::ExtraData that Python can read are attributes, 10
    in all: 'padding', 'topPadding', 'leftPadding', 'rightPadding',
    'bottomPadding', 'explicitTopPadding', 'explicitLeftPadding',
    'explicitRightPadding', 'explicitBottomPadding', 'implicitResize'; see
    the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickTextInputPrivate::ExtraData::~ExtraData()': the destructor:
      Python removes its C++ QQuickTextInputPrivate::ExtraData by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ QQuickTextInputPrivate::ExtraData is created at the first use,
      not by 'QQuickTextInputPrivate::ExtraData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickTextInputPrivate::ExtraData back gives a copy
      the ritual made for Python, in a new cute
      QQuickTextInputPrivate::ExtraData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickTextInputPrivate::ExtraData'

    #  Qt's '~QQuickTextInputPrivate::ExtraData()'. Naming it makes this a
    #  value class: Python owns every C++ QQuickTextInputPrivate::ExtraData
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN22QQuickTextInputPrivate9ExtraDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickTextInputPrivate::ExtraData, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    padding = Field()
    topPadding = Field()
    leftPadding = Field()
    rightPadding = Field()
    bottomPadding = Field()
    explicitTopPadding = Field()
    explicitLeftPadding = Field()
    explicitRightPadding = Field()
    explicitBottomPadding = Field()
    implicitResize = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @padding.GET
    def _getPadding(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickTextInputPrivate::ExtraData::padding'.
      """
      #  reads the data member qreal
      #      QQuickTextInputPrivate::ExtraData::padding
      return self.uglySide.call(
          'ritual_get_22QQuickTextInputPrivate9ExtraData7padding',
      )

    @topPadding.GET
    def _getTopPadding(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickTextInputPrivate::ExtraData::topPadding'.
      """
      #  reads the data member qreal
      #      QQuickTextInputPrivate::ExtraData::topPadding
      return self.uglySide.call(
          'ritual_get_22QQuickTextInputPrivate9ExtraData10topPadding',
      )

    @leftPadding.GET
    def _getLeftPadding(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickTextInputPrivate::ExtraData::leftPadding'.
      """
      #  reads the data member qreal
      #      QQuickTextInputPrivate::ExtraData::leftPadding
      return self.uglySide.call(
          'ritual_get_22QQuickTextInputPrivate9ExtraData11leftPadding',
      )

    @rightPadding.GET
    def _getRightPadding(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickTextInputPrivate::ExtraData::rightPadding'.
      """
      #  reads the data member qreal
      #      QQuickTextInputPrivate::ExtraData::rightPadding
      return self.uglySide.call(
          'ritual_get_22QQuickTextInputPrivate9ExtraData12rightPadding',
      )

    @bottomPadding.GET
    def _getBottomPadding(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickTextInputPrivate::ExtraData::bottomPadding'.
      """
      #  reads the data member qreal
      #      QQuickTextInputPrivate::ExtraData::bottomPadding
      return self.uglySide.call(
          'ritual_get_22QQuickTextInputPrivate9ExtraData13bottomPadding',
      )

    @explicitTopPadding.GET
    def _getExplicitTopPadding(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickTextInputPrivate::ExtraData::explicitTopPadding'.
      """
      #  reads the data member bool
      #      QQuickTextInputPrivate::ExtraData::explicitTopPadding
      return self.uglySide.call(
          'ritual_get_22QQuickTextInputPrivate9ExtraData18explicitTopPaddin'
          'g',
      )

    @explicitLeftPadding.GET
    def _getExplicitLeftPadding(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickTextInputPrivate::ExtraData::explicitLeftPadding'.
      """
      #  reads the data member bool
      #      QQuickTextInputPrivate::ExtraData::explicitLeftPadding
      return self.uglySide.call(
          'ritual_get_22QQuickTextInputPrivate9ExtraData19explicitLeftPaddi'
          'ng',
      )

    @explicitRightPadding.GET
    def _getExplicitRightPadding(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickTextInputPrivate::ExtraData::explicitRightPadding'.
      """
      #  reads the data member bool
      #      QQuickTextInputPrivate::ExtraData::explicitRightPadding
      return self.uglySide.call(
          'ritual_get_22QQuickTextInputPrivate9ExtraData20explicitRightPadd'
          'ing',
      )

    @explicitBottomPadding.GET
    def _getExplicitBottomPadding(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickTextInputPrivate::ExtraData::explicitBottomPadding'.
      """
      #  reads the data member bool
      #      QQuickTextInputPrivate::ExtraData::explicitBottomPadding
      return self.uglySide.call(
          'ritual_get_22QQuickTextInputPrivate9ExtraData21explicitBottomPad'
          'ding',
      )

    @implicitResize.GET
    def _getImplicitResize(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickTextInputPrivate::ExtraData::implicitResize'.
      """
      #  reads the data member bool
      #      QQuickTextInputPrivate::ExtraData::implicitResize
      return self.uglySide.call(
          'ritual_get_22QQuickTextInputPrivate9ExtraData14implicitResize',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @padding.SET
    def _setPadding(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickTextInputPrivate::ExtraData::padding'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('padding', value, int, float)
      #  writes the data member qreal
      #      QQuickTextInputPrivate::ExtraData::padding
      self.uglySide.call(
          'ritual_set_22QQuickTextInputPrivate9ExtraData7padding', value,
      )

    @topPadding.SET
    def _setTopPadding(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickTextInputPrivate::ExtraData::topPadding'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('topPadding', value, int, float)
      #  writes the data member qreal
      #      QQuickTextInputPrivate::ExtraData::topPadding
      self.uglySide.call(
          'ritual_set_22QQuickTextInputPrivate9ExtraData10topPadding', value,
      )

    @leftPadding.SET
    def _setLeftPadding(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickTextInputPrivate::ExtraData::leftPadding'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('leftPadding', value, int, float)
      #  writes the data member qreal
      #      QQuickTextInputPrivate::ExtraData::leftPadding
      self.uglySide.call(
          'ritual_set_22QQuickTextInputPrivate9ExtraData11leftPadding',
          value,
      )

    @rightPadding.SET
    def _setRightPadding(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickTextInputPrivate::ExtraData::rightPadding'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('rightPadding', value, int, float)
      #  writes the data member qreal
      #      QQuickTextInputPrivate::ExtraData::rightPadding
      self.uglySide.call(
          'ritual_set_22QQuickTextInputPrivate9ExtraData12rightPadding',
          value,
      )

    @bottomPadding.SET
    def _setBottomPadding(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickTextInputPrivate::ExtraData::bottomPadding'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('bottomPadding', value, int, float)
      #  writes the data member qreal
      #      QQuickTextInputPrivate::ExtraData::bottomPadding
      self.uglySide.call(
          'ritual_set_22QQuickTextInputPrivate9ExtraData13bottomPadding',
          value,
      )

    @explicitTopPadding.SET
    def _setExplicitTopPadding(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickTextInputPrivate::ExtraData::explicitTopPadding'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('explicitTopPadding', value, bool)
      #  writes the data member bool
      #      QQuickTextInputPrivate::ExtraData::explicitTopPadding
      self.uglySide.call(
          'ritual_set_22QQuickTextInputPrivate9ExtraData18explicitTopPaddin'
          'g',
          value,
      )

    @explicitLeftPadding.SET
    def _setExplicitLeftPadding(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickTextInputPrivate::ExtraData::explicitLeftPadding'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('explicitLeftPadding', value, bool)
      #  writes the data member bool
      #      QQuickTextInputPrivate::ExtraData::explicitLeftPadding
      self.uglySide.call(
          'ritual_set_22QQuickTextInputPrivate9ExtraData19explicitLeftPaddi'
          'ng',
          value,
      )

    @explicitRightPadding.SET
    def _setExplicitRightPadding(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickTextInputPrivate::ExtraData::explicitRightPadding'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('explicitRightPadding', value, bool)
      #  writes the data member bool
      #      QQuickTextInputPrivate::ExtraData::explicitRightPadding
      self.uglySide.call(
          'ritual_set_22QQuickTextInputPrivate9ExtraData20explicitRightPadd'
          'ing',
          value,
      )

    @explicitBottomPadding.SET
    def _setExplicitBottomPadding(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickTextInputPrivate::ExtraData::explicitBottomPadding'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('explicitBottomPadding', value, bool)
      #  writes the data member bool
      #      QQuickTextInputPrivate::ExtraData::explicitBottomPadding
      self.uglySide.call(
          'ritual_set_22QQuickTextInputPrivate9ExtraData21explicitBottomPad'
          'ding',
          value,
      )

    @implicitResize.SET
    def _setImplicitResize(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickTextInputPrivate::ExtraData::implicitResize'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('implicitResize', value, bool)
      #  writes the data member bool
      #      QQuickTextInputPrivate::ExtraData::implicitResize
      self.uglySide.call(
          'ritual_set_22QQuickTextInputPrivate9ExtraData14implicitResize',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ExtraData:
      """
      Gives a new QQuickTextInputPrivate::ExtraData made by Qt's copy
      constructor: a C++ QQuickTextInputPrivate::ExtraData of its own, which
      Python owns, holding what this one holds.
      """
      return QQuickTextInputPrivate.ExtraData(self)

    def __deepcopy__(self, memo: dict) -> ExtraData:
      """As '__copy__': C++ copies a QQuickTextInputPrivate::ExtraData whole."""
      return QQuickTextInputPrivate.ExtraData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickTextInputPrivate::ExtraData::ExtraData()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquicktextinputprivate-extradata.html#ExtraData
      """
      #  QQuickTextInputPrivate::ExtraData::ExtraData()
      self._noteCreation(
          QQuickTextInputPrivate.ExtraData, lambda: Rituals.callFrom(
              'QtQuick', 'ritual_ZN22QQuickTextInputPrivate9ExtraDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQuickTextInputPrivate.ExtraData) -> None:
      """
      Notes what was given, for Qt's
      'QQuickTextInputPrivate::ExtraData::ExtraData(const
      QQuickTextInputPrivate::ExtraData &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquicktextinputprivate-extradata.html#ExtraData

      Parameters
      ----------

      other : QQuickTextInputPrivate.ExtraData
        Passed on as a value: Qt reads the C++
        QQuickTextInputPrivate::ExtraData, which stays Python's own.
      """
      #  QQuickTextInputPrivate::ExtraData::ExtraData(const
      #      QQuickTextInputPrivate::ExtraData &other)
      self._noteCreation(
          QQuickTextInputPrivate.ExtraData, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN22QQuickTextInputPrivate9ExtraDataC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  class MaskInputData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickTextInputPrivate::MaskInputData: a plain
    Python object standing in front of one C++
    QQuickTextInputPrivate::MaskInputData.

    C++ hands a QQuickTextInputPrivate::MaskInputData around as a copy, so
    every C++ QQuickTextInputPrivate::MaskInputData behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QQuickTextInputPrivate::MaskInputData yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuickTextInputPrivate::MaskInputData that Python can read are
    attributes, 3 in all: 'maskChar', 'separator', 'caseMode'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickTextInputPrivate::MaskInputData::~MaskInputData()': the
      destructor: Python removes its C++
      QQuickTextInputPrivate::MaskInputData by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QQuickTextInputPrivate::MaskInputData is created at the first
      use, not by 'QQuickTextInputPrivate::MaskInputData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickTextInputPrivate::MaskInputData back gives a
      copy the ritual made for Python, in a new cute
      QQuickTextInputPrivate::MaskInputData.
    """

    #  The enums Qt writes inside QQuickTextInputPrivate::MaskInputData, each
    #  a class in here as in C++, and the names Qt has for the combinations
    #  of its flags enums.

    class Casemode(CuteNum):
      """
      The enum 'QQuickTextInputPrivate::MaskInputData::Casemode' of Qt, with
      the 3 names Qt gives in it.
      """

      NoCaseMode = Kee[int](0)
      Upper = Kee[int](1)
      Lower = Kee[int](2)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickTextInputPrivate::MaskInputData'

    #  Qt's '~QQuickTextInputPrivate::MaskInputData()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QQuickTextInputPrivate::MaskInputData behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN22QQuickTextInputPrivate13MaskInputDataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickTextInputPrivate::MaskInputData, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    maskChar = Field()
    separator = Field()
    caseMode = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @maskChar.GET
    def _getMaskChar(self) -> QChar:
      """
      Reads Qt's data member 'QChar
      QQuickTextInputPrivate::MaskInputData::maskChar' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QQuickTextInputPrivate::MaskInputData. It keeps this
      object alive while it is held.
      """
      #  reads the data member QChar
      #      QQuickTextInputPrivate::MaskInputData::maskChar
      address = self.uglySide.call(
          'ritual_get_22QQuickTextInputPrivate13MaskInputData8maskChar',
      )
      from ..QtCore import QChar
      return QChar._cuteInside(address, self)

    @separator.GET
    def _getSeparator(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickTextInputPrivate::MaskInputData::separator'.
      """
      #  reads the data member bool
      #      QQuickTextInputPrivate::MaskInputData::separator
      return self.uglySide.call(
          'ritual_get_22QQuickTextInputPrivate13MaskInputData9separator',
      )

    @caseMode.GET
    def _getCaseMode(self) -> Casemode:
      """
      Reads Qt's data member 'QQuickTextInputPrivate::MaskInputData::Casemode
      QQuickTextInputPrivate::MaskInputData::caseMode'.
      """
      #  reads the data member Casemode
      #      QQuickTextInputPrivate::MaskInputData::caseMode
      return QQuickTextInputPrivate.MaskInputData.Casemode(
          self.uglySide.call(
              'ritual_get_22QQuickTextInputPrivate13MaskInputData8caseMode',
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @maskChar.SET
    def _setMaskChar(self, value: QChar) -> None:
      """
      Writes Qt's data member 'QChar
      QQuickTextInputPrivate::MaskInputData::maskChar'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QChar
      if not isinstance(value, QChar):
        raise TypeException('maskChar', value, QChar)
      #  writes the data member QChar
      #      QQuickTextInputPrivate::MaskInputData::maskChar
      self.uglySide.call(
          'ritual_set_22QQuickTextInputPrivate13MaskInputData8maskChar',
          self._valueOf(value),
      )

    @separator.SET
    def _setSeparator(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickTextInputPrivate::MaskInputData::separator'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('separator', value, bool)
      #  writes the data member bool
      #      QQuickTextInputPrivate::MaskInputData::separator
      self.uglySide.call(
          'ritual_set_22QQuickTextInputPrivate13MaskInputData9separator',
          value,
      )

    @caseMode.SET
    def _setCaseMode(self, value: Casemode) -> None:
      """
      Writes Qt's data member
      'QQuickTextInputPrivate::MaskInputData::Casemode
      QQuickTextInputPrivate::MaskInputData::caseMode'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QQuickTextInputPrivate.MaskInputData.Casemode):
        raise TypeException(
            'caseMode', value, QQuickTextInputPrivate.MaskInputData.Casemode)
      #  writes the data member Casemode
      #      QQuickTextInputPrivate::MaskInputData::caseMode
      self.uglySide.call(
          'ritual_set_22QQuickTextInputPrivate13MaskInputData8caseMode',
          value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> MaskInputData:
      """
      Gives a new QQuickTextInputPrivate::MaskInputData made by Qt's copy
      constructor: a C++ QQuickTextInputPrivate::MaskInputData of its own,
      which Python owns, holding what this one holds.
      """
      return QQuickTextInputPrivate.MaskInputData(self)

    def __deepcopy__(self, memo: dict) -> MaskInputData:
      """As '__copy__': C++ copies a QQuickTextInputPrivate::MaskInputData whole."""
      return QQuickTextInputPrivate.MaskInputData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickTextInputPrivate::MaskInputData::MaskInputData()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquicktextinputprivate-maskinputdata.html
      """
      #  QQuickTextInputPrivate::MaskInputData::MaskInputData()
      self._noteCreation(
          QQuickTextInputPrivate.MaskInputData, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN22QQuickTextInputPrivate13MaskInputDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQuickTextInputPrivate.MaskInputData) -> None:
      """
      Notes what was given, for Qt's
      'QQuickTextInputPrivate::MaskInputData::MaskInputData(const
      QQuickTextInputPrivate::MaskInputData &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquicktextinputprivate-maskinputdata.html

      Parameters
      ----------

      other : QQuickTextInputPrivate.MaskInputData
        Passed on as a value: Qt reads the C++
        QQuickTextInputPrivate::MaskInputData, which stays Python's own.
      """
      #  QQuickTextInputPrivate::MaskInputData::MaskInputData(const
      #      QQuickTextInputPrivate::MaskInputData &other)
      self._noteCreation(
          QQuickTextInputPrivate.MaskInputData, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN22QQuickTextInputPrivate13MaskInputDataC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickTextInput)
  @overload(NoneType)
  def get(t: Optional[QQuickTextInput]) -> Optional[QQuickTextInputPrivate]:
    """
    Calls Qt's 'QQuickTextInputPrivate
    *QQuickTextInputPrivate::get(QQuickTextInput *t)'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktextinputprivate.html#get

    Parameters
    ----------

    t : Optional[QQuickTextInput]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickTextInputPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickTextInputPrivate *QQuickTextInputPrivate::get(QQuickTextInput
    #      *t)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN22QQuickTextInputPrivate3getEP15QQuickTextInput',
        CuteMixin._addressOf(t),
    )
    return QQuickTextInputPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickTextInputPrivate'

  #  A C++ QQuickTextInputPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickTextInputPrivate'

  #  The functions Qt calls itself that QQuickTextInputPrivate is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'readOnlyChanged': (
          ('_ZN22QQuickTextInputPrivate15readOnlyChangedEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickTextInputPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  tripleClickTimer = Field()
  contentSize = Field()
  pressPos = Field()
  tripleClickStartPoint = Field()
  cursorComponent = Field()
  m_validator = Field()
  hscroll = Field()
  vscroll = Field()
  m_text = Field()
  m_inputMask = Field()
  m_cancelText = Field()
  font = Field()
  sourceFont = Field()
  cursorItem = Field()
  textNode = Field()
  m_inputControl = Field()
  m_transactions = Field()
  m_history = Field()
  color = Field()
  selectionColor = Field()
  selectedTextColor = Field()
  lastSelectionStart = Field()
  lastSelectionEnd = Field()
  m_cursor = Field()
  m_preeditCursor = Field()
  m_undoPreeditState = Field()
  m_blinkEnabled = Field()
  m_blinkTimer = Field()
  m_maxLength = Field()
  m_lastCursorPos = Field()
  m_undoState = Field()
  m_selstart = Field()
  m_selend = Field()
  inputMethodHints = Field()
  hAlign = Field()
  vAlign = Field()
  wrapMode = Field()
  m_echoMode = Field()
  renderType = Field()
  updateType = Field()
  mouseSelectionMode = Field()
  m_layoutDirection = Field()
  m_blank = Field()
  m_passwordCharacter = Field()
  m_passwordMaskDelay = Field()
  focusOnPress = Field()
  cursorVisible = Field()
  cursorPending = Field()
  autoScroll = Field()
  selectByMouse = Field()
  canPaste = Field()
  canPasteValid = Field()
  canUndo = Field()
  canRedo = Field()
  hAlignImplicit = Field()
  selectPressed = Field()
  hadSelectionOnMousePress = Field()
  textLayoutDirty = Field()
  persistentSelection = Field()
  hasImState = Field()
  m_separator = Field()
  m_readOnly = Field()
  m_textDirty = Field()
  m_preeditDirty = Field()
  m_selDirty = Field()
  m_validInput = Field()
  m_acceptableInput = Field()
  m_blinkStatus = Field()
  m_passwordEchoEditing = Field()
  inLayout = Field()
  requireImplicitWidth = Field()
  overwriteMode = Field()
  containsUnscalableGlyphs = Field()
  selectByTouchDrag = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @tripleClickTimer.GET
  def _getTripleClickTimer(self) -> QElapsedTimer:
    """
    Reads Qt's data member 'QElapsedTimer
    QQuickTextInputPrivate::tripleClickTimer' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickTextInputPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QElapsedTimer
    #      QQuickTextInputPrivate::tripleClickTimer
    address = self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate16tripleClickTimer',
    )
    from ..QtCore import QElapsedTimer
    return QElapsedTimer._cuteInside(address, self)

  @contentSize.GET
  def _getContentSize(self) -> QSizeF:
    """
    Reads Qt's data member 'QSizeF QQuickTextInputPrivate::contentSize' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickTextInputPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSizeF QQuickTextInputPrivate::contentSize
    address = self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate11contentSize',
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteInside(address, self)

  @pressPos.GET
  def _getPressPos(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QQuickTextInputPrivate::pressPos' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickTextInputPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QPointF QQuickTextInputPrivate::pressPos
    address = self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate8pressPos',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @tripleClickStartPoint.GET
  def _getTripleClickStartPoint(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF
    QQuickTextInputPrivate::tripleClickStartPoint' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickTextInputPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QPointF
    #      QQuickTextInputPrivate::tripleClickStartPoint
    address = self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate21tripleClickStartPoint',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @cursorComponent.GET
  def _getCursorComponent(self) -> Optional[QQmlComponent]:
    """
    Reads Qt's data member 'QPointer<QQmlComponent>
    QQuickTextInputPrivate::cursorComponent'.
    """
    #  reads the data member QPointer<QQmlComponent>
    #      QQuickTextInputPrivate::cursorComponent
    address = self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate15cursorComponent',
    )
    from ..QtQml import QQmlComponent
    return QQmlComponent._cuteAt(address)

  @m_validator.GET
  def _getM_validator(self) -> Optional[QValidator]:
    """
    Reads Qt's data member 'QPointer<QValidator>
    QQuickTextInputPrivate::m_validator'.
    """
    #  reads the data member QPointer<QValidator>
    #      QQuickTextInputPrivate::m_validator
    address = self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate11m_validator',
    )
    from ..QtGui import QValidator
    return QValidator._cuteAt(address)

  @hscroll.GET
  def _getHscroll(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickTextInputPrivate::hscroll'.
    """
    #  reads the data member qreal QQuickTextInputPrivate::hscroll
    return self.uglySide.call('ritual_get_22QQuickTextInputPrivate7hscroll')

  @vscroll.GET
  def _getVscroll(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickTextInputPrivate::vscroll'.
    """
    #  reads the data member qreal QQuickTextInputPrivate::vscroll
    return self.uglySide.call('ritual_get_22QQuickTextInputPrivate7vscroll')

  @m_text.GET
  def _getM_text(self) -> str:
    """
    Reads Qt's data member 'QString QQuickTextInputPrivate::m_text'.
    """
    #  reads the data member QString QQuickTextInputPrivate::m_text
    return self.uglySide.call('ritual_get_22QQuickTextInputPrivate6m_text')

  @m_inputMask.GET
  def _getM_inputMask(self) -> str:
    """
    Reads Qt's data member 'QString QQuickTextInputPrivate::m_inputMask'.
    """
    #  reads the data member QString QQuickTextInputPrivate::m_inputMask
    return self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate11m_inputMask',
    )

  @m_cancelText.GET
  def _getM_cancelText(self) -> str:
    """
    Reads Qt's data member 'QString QQuickTextInputPrivate::m_cancelText'.
    """
    #  reads the data member QString QQuickTextInputPrivate::m_cancelText
    return self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate12m_cancelText',
    )

  @font.GET
  def _getFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QQuickTextInputPrivate::font' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickTextInputPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QFont QQuickTextInputPrivate::font
    address = self.uglySide.call('ritual_get_22QQuickTextInputPrivate4font')
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @sourceFont.GET
  def _getSourceFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QQuickTextInputPrivate::sourceFont' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickTextInputPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QFont QQuickTextInputPrivate::sourceFont
    address = self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate10sourceFont',
    )
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @cursorItem.GET
  def _getCursorItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem * QQuickTextInputPrivate::cursorItem'.
    """
    #  reads the data member QQuickItem * QQuickTextInputPrivate::cursorItem
    address = self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate10cursorItem',
    )
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  @textNode.GET
  def _getTextNode(self) -> Optional[QSGInternalTextNode]:
    """
    Reads Qt's data member 'QSGInternalTextNode *
    QQuickTextInputPrivate::textNode'.
    """
    #  reads the data member QSGInternalTextNode *
    #      QQuickTextInputPrivate::textNode
    address = self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate8textNode',
    )
    from . import QSGInternalTextNode
    return QSGInternalTextNode._cuteAt(address)

  @m_inputControl.GET
  def _getM_inputControl(self) -> Optional[QInputControl]:
    """
    Reads Qt's data member 'QInputControl *
    QQuickTextInputPrivate::m_inputControl'.
    """
    #  reads the data member QInputControl *
    #      QQuickTextInputPrivate::m_inputControl
    address = self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate14m_inputControl',
    )
    from ..QtGui import QInputControl
    return QInputControl._cuteAt(address)

  @m_transactions.GET
  def _getM_transactions(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int>
    QQuickTextInputPrivate::m_transactions' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickTextInputPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<int>
    #      QQuickTextInputPrivate::m_transactions
    address = self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate14m_transactions',
    )
    return QList[int]._cuteInside(address, self)

  @m_history.GET
  def _getM_history(self) -> QList[Command]:
    """
    Reads Qt's data member 'QList<QQuickTextInputPrivate::Command>
    QQuickTextInputPrivate::m_history' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickTextInputPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<Command> QQuickTextInputPrivate::m_history
    address = self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate9m_history',
    )
    return QList[QQuickTextInputPrivate.Command]._cuteInside(address, self)

  @color.GET
  def _getColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QQuickTextInputPrivate::color' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickTextInputPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QColor QQuickTextInputPrivate::color
    address = self.uglySide.call('ritual_get_22QQuickTextInputPrivate5color')
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @selectionColor.GET
  def _getSelectionColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QQuickTextInputPrivate::selectionColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickTextInputPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QColor QQuickTextInputPrivate::selectionColor
    address = self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate14selectionColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @selectedTextColor.GET
  def _getSelectedTextColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QQuickTextInputPrivate::selectedTextColor'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickTextInputPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QColor QQuickTextInputPrivate::selectedTextColor
    address = self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate17selectedTextColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @lastSelectionStart.GET
  def _getLastSelectionStart(self) -> int:
    """
    Reads Qt's data member 'int QQuickTextInputPrivate::lastSelectionStart'.
    """
    #  reads the data member int QQuickTextInputPrivate::lastSelectionStart
    return self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate18lastSelectionStart',
    )

  @lastSelectionEnd.GET
  def _getLastSelectionEnd(self) -> int:
    """
    Reads Qt's data member 'int QQuickTextInputPrivate::lastSelectionEnd'.
    """
    #  reads the data member int QQuickTextInputPrivate::lastSelectionEnd
    return self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate16lastSelectionEnd',
    )

  @m_cursor.GET
  def _getM_cursor(self) -> int:
    """
    Reads Qt's data member 'int QQuickTextInputPrivate::m_cursor'.
    """
    #  reads the data member int QQuickTextInputPrivate::m_cursor
    return self.uglySide.call('ritual_get_22QQuickTextInputPrivate8m_cursor')

  @m_preeditCursor.GET
  def _getM_preeditCursor(self) -> int:
    """
    Reads Qt's data member 'int QQuickTextInputPrivate::m_preeditCursor'.
    """
    #  reads the data member int QQuickTextInputPrivate::m_preeditCursor
    return self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate15m_preeditCursor',
    )

  @m_undoPreeditState.GET
  def _getM_undoPreeditState(self) -> int:
    """
    Reads Qt's data member 'int QQuickTextInputPrivate::m_undoPreeditState'.
    """
    #  reads the data member int QQuickTextInputPrivate::m_undoPreeditState
    return self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate18m_undoPreeditState',
    )

  @m_blinkEnabled.GET
  def _getM_blinkEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextInputPrivate::m_blinkEnabled'.
    """
    #  reads the data member bool QQuickTextInputPrivate::m_blinkEnabled
    return self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate14m_blinkEnabled',
    )

  @m_blinkTimer.GET
  def _getM_blinkTimer(self) -> int:
    """
    Reads Qt's data member 'int QQuickTextInputPrivate::m_blinkTimer'.
    """
    #  reads the data member int QQuickTextInputPrivate::m_blinkTimer
    return self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate12m_blinkTimer',
    )

  @m_maxLength.GET
  def _getM_maxLength(self) -> int:
    """
    Reads Qt's data member 'int QQuickTextInputPrivate::m_maxLength'.
    """
    #  reads the data member int QQuickTextInputPrivate::m_maxLength
    return self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate11m_maxLength',
    )

  @m_lastCursorPos.GET
  def _getM_lastCursorPos(self) -> int:
    """
    Reads Qt's data member 'int QQuickTextInputPrivate::m_lastCursorPos'.
    """
    #  reads the data member int QQuickTextInputPrivate::m_lastCursorPos
    return self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate15m_lastCursorPos',
    )

  @m_undoState.GET
  def _getM_undoState(self) -> int:
    """
    Reads Qt's data member 'int QQuickTextInputPrivate::m_undoState'.
    """
    #  reads the data member int QQuickTextInputPrivate::m_undoState
    return self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate11m_undoState',
    )

  @m_selstart.GET
  def _getM_selstart(self) -> int:
    """
    Reads Qt's data member 'int QQuickTextInputPrivate::m_selstart'.
    """
    #  reads the data member int QQuickTextInputPrivate::m_selstart
    return self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate10m_selstart',
    )

  @m_selend.GET
  def _getM_selend(self) -> int:
    """
    Reads Qt's data member 'int QQuickTextInputPrivate::m_selend'.
    """
    #  reads the data member int QQuickTextInputPrivate::m_selend
    return self.uglySide.call('ritual_get_22QQuickTextInputPrivate8m_selend')

  @inputMethodHints.GET
  def _getInputMethodHints(self) -> Qt.InputMethodHints:
    """
    Reads Qt's data member 'Qt::InputMethodHints
    QQuickTextInputPrivate::inputMethodHints'.
    """
    #  reads the data member Qt::InputMethodHints
    #      QQuickTextInputPrivate::inputMethodHints
    return Qt.InputMethodHints(self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate16inputMethodHints',
    ))

  @hAlign.GET
  def _getHAlign(self) -> QQuickTextInput.HAlignment:
    """
    Reads Qt's data member 'QQuickTextInput::HAlignment
    QQuickTextInputPrivate::hAlign'.
    """
    #  reads the data member QQuickTextInput::HAlignment
    #      QQuickTextInputPrivate::hAlign
    return QQuickTextInput.HAlignment(self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate6hAlign',
    ))

  @vAlign.GET
  def _getVAlign(self) -> QQuickTextInput.VAlignment:
    """
    Reads Qt's data member 'QQuickTextInput::VAlignment
    QQuickTextInputPrivate::vAlign'.
    """
    #  reads the data member QQuickTextInput::VAlignment
    #      QQuickTextInputPrivate::vAlign
    return QQuickTextInput.VAlignment(self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate6vAlign',
    ))

  @wrapMode.GET
  def _getWrapMode(self) -> QQuickTextInput.WrapMode:
    """
    Reads Qt's data member 'QQuickTextInput::WrapMode
    QQuickTextInputPrivate::wrapMode'.
    """
    #  reads the data member QQuickTextInput::WrapMode
    #      QQuickTextInputPrivate::wrapMode
    return QQuickTextInput.WrapMode(self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate8wrapMode',
    ))

  @m_echoMode.GET
  def _getM_echoMode(self) -> QQuickTextInput.EchoMode:
    """
    Reads Qt's data member 'QQuickTextInput::EchoMode
    QQuickTextInputPrivate::m_echoMode'.
    """
    #  reads the data member QQuickTextInput::EchoMode
    #      QQuickTextInputPrivate::m_echoMode
    return QQuickTextInput.EchoMode(self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate10m_echoMode',
    ))

  @renderType.GET
  def _getRenderType(self) -> QQuickTextInput.RenderType:
    """
    Reads Qt's data member 'QQuickTextInput::RenderType
    QQuickTextInputPrivate::renderType'.
    """
    #  reads the data member QQuickTextInput::RenderType
    #      QQuickTextInputPrivate::renderType
    return QQuickTextInput.RenderType(self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate10renderType',
    ))

  @updateType.GET
  def _getUpdateType(self) -> UpdateType:
    """
    Reads Qt's data member 'QQuickTextInputPrivate::UpdateType
    QQuickTextInputPrivate::updateType'.
    """
    #  reads the data member UpdateType QQuickTextInputPrivate::updateType
    return QQuickTextInputPrivate.UpdateType(self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate10updateType',
    ))

  @mouseSelectionMode.GET
  def _getMouseSelectionMode(self) -> QQuickTextInput.SelectionMode:
    """
    Reads Qt's data member 'QQuickTextInput::SelectionMode
    QQuickTextInputPrivate::mouseSelectionMode'.
    """
    #  reads the data member QQuickTextInput::SelectionMode
    #      QQuickTextInputPrivate::mouseSelectionMode
    return QQuickTextInput.SelectionMode(self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate18mouseSelectionMode',
    ))

  @m_layoutDirection.GET
  def _getM_layoutDirection(self) -> Qt.LayoutDirection:
    """
    Reads Qt's data member 'Qt::LayoutDirection
    QQuickTextInputPrivate::m_layoutDirection'.
    """
    #  reads the data member Qt::LayoutDirection
    #      QQuickTextInputPrivate::m_layoutDirection
    return Qt.LayoutDirection(self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate17m_layoutDirection',
    ))

  @m_blank.GET
  def _getM_blank(self) -> QChar:
    """
    Reads Qt's data member 'QChar QQuickTextInputPrivate::m_blank' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickTextInputPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QChar QQuickTextInputPrivate::m_blank
    address = self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate7m_blank',
    )
    from ..QtCore import QChar
    return QChar._cuteInside(address, self)

  @m_passwordCharacter.GET
  def _getM_passwordCharacter(self) -> QChar:
    """
    Reads Qt's data member 'QChar
    QQuickTextInputPrivate::m_passwordCharacter' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickTextInputPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QChar
    #      QQuickTextInputPrivate::m_passwordCharacter
    address = self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate19m_passwordCharacter',
    )
    from ..QtCore import QChar
    return QChar._cuteInside(address, self)

  @m_passwordMaskDelay.GET
  def _getM_passwordMaskDelay(self) -> int:
    """
    Reads Qt's data member 'int QQuickTextInputPrivate::m_passwordMaskDelay'.
    """
    #  reads the data member int QQuickTextInputPrivate::m_passwordMaskDelay
    return self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate19m_passwordMaskDelay',
    )

  @focusOnPress.GET
  def _getFocusOnPress(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextInputPrivate::focusOnPress'.
    """
    #  reads the data member bool QQuickTextInputPrivate::focusOnPress
    return self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate12focusOnPress',
    )

  @cursorVisible.GET
  def _getCursorVisible(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextInputPrivate::cursorVisible'.
    """
    #  reads the data member bool QQuickTextInputPrivate::cursorVisible
    return self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate13cursorVisible',
    )

  @cursorPending.GET
  def _getCursorPending(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextInputPrivate::cursorPending'.
    """
    #  reads the data member bool QQuickTextInputPrivate::cursorPending
    return self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate13cursorPending',
    )

  @autoScroll.GET
  def _getAutoScroll(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextInputPrivate::autoScroll'.
    """
    #  reads the data member bool QQuickTextInputPrivate::autoScroll
    return self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate10autoScroll',
    )

  @selectByMouse.GET
  def _getSelectByMouse(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextInputPrivate::selectByMouse'.
    """
    #  reads the data member bool QQuickTextInputPrivate::selectByMouse
    return self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate13selectByMouse',
    )

  @canPaste.GET
  def _getCanPaste(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextInputPrivate::canPaste'.
    """
    #  reads the data member bool QQuickTextInputPrivate::canPaste
    return self.uglySide.call('ritual_get_22QQuickTextInputPrivate8canPaste')

  @canPasteValid.GET
  def _getCanPasteValid(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextInputPrivate::canPasteValid'.
    """
    #  reads the data member bool QQuickTextInputPrivate::canPasteValid
    return self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate13canPasteValid',
    )

  @canUndo.GET
  def _getCanUndo(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextInputPrivate::canUndo'.
    """
    #  reads the data member bool QQuickTextInputPrivate::canUndo
    return self.uglySide.call('ritual_get_22QQuickTextInputPrivate7canUndo')

  @canRedo.GET
  def _getCanRedo(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextInputPrivate::canRedo'.
    """
    #  reads the data member bool QQuickTextInputPrivate::canRedo
    return self.uglySide.call('ritual_get_22QQuickTextInputPrivate7canRedo')

  @hAlignImplicit.GET
  def _getHAlignImplicit(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextInputPrivate::hAlignImplicit'.
    """
    #  reads the data member bool QQuickTextInputPrivate::hAlignImplicit
    return self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate14hAlignImplicit',
    )

  @selectPressed.GET
  def _getSelectPressed(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextInputPrivate::selectPressed'.
    """
    #  reads the data member bool QQuickTextInputPrivate::selectPressed
    return self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate13selectPressed',
    )

  @hadSelectionOnMousePress.GET
  def _getHadSelectionOnMousePress(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickTextInputPrivate::hadSelectionOnMousePress'.
    """
    #  reads the data member bool
    #      QQuickTextInputPrivate::hadSelectionOnMousePress
    return self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate24hadSelectionOnMousePress',
    )

  @textLayoutDirty.GET
  def _getTextLayoutDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextInputPrivate::textLayoutDirty'.
    """
    #  reads the data member bool QQuickTextInputPrivate::textLayoutDirty
    return self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate15textLayoutDirty',
    )

  @persistentSelection.GET
  def _getPersistentSelection(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickTextInputPrivate::persistentSelection'.
    """
    #  reads the data member bool QQuickTextInputPrivate::persistentSelection
    return self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate19persistentSelection',
    )

  @hasImState.GET
  def _getHasImState(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextInputPrivate::hasImState'.
    """
    #  reads the data member bool QQuickTextInputPrivate::hasImState
    return self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate10hasImState',
    )

  @m_separator.GET
  def _getM_separator(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextInputPrivate::m_separator'.
    """
    #  reads the data member bool QQuickTextInputPrivate::m_separator
    return self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate11m_separator',
    )

  @m_readOnly.GET
  def _getM_readOnly(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextInputPrivate::m_readOnly'.
    """
    #  reads the data member bool QQuickTextInputPrivate::m_readOnly
    return self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate10m_readOnly',
    )

  @m_textDirty.GET
  def _getM_textDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextInputPrivate::m_textDirty'.
    """
    #  reads the data member bool QQuickTextInputPrivate::m_textDirty
    return self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate11m_textDirty',
    )

  @m_preeditDirty.GET
  def _getM_preeditDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextInputPrivate::m_preeditDirty'.
    """
    #  reads the data member bool QQuickTextInputPrivate::m_preeditDirty
    return self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate14m_preeditDirty',
    )

  @m_selDirty.GET
  def _getM_selDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextInputPrivate::m_selDirty'.
    """
    #  reads the data member bool QQuickTextInputPrivate::m_selDirty
    return self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate10m_selDirty',
    )

  @m_validInput.GET
  def _getM_validInput(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextInputPrivate::m_validInput'.
    """
    #  reads the data member bool QQuickTextInputPrivate::m_validInput
    return self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate12m_validInput',
    )

  @m_acceptableInput.GET
  def _getM_acceptableInput(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextInputPrivate::m_acceptableInput'.
    """
    #  reads the data member bool QQuickTextInputPrivate::m_acceptableInput
    return self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate17m_acceptableInput',
    )

  @m_blinkStatus.GET
  def _getM_blinkStatus(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextInputPrivate::m_blinkStatus'.
    """
    #  reads the data member bool QQuickTextInputPrivate::m_blinkStatus
    return self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate13m_blinkStatus',
    )

  @m_passwordEchoEditing.GET
  def _getM_passwordEchoEditing(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickTextInputPrivate::m_passwordEchoEditing'.
    """
    #  reads the data member bool
    #      QQuickTextInputPrivate::m_passwordEchoEditing
    return self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate21m_passwordEchoEditing',
    )

  @inLayout.GET
  def _getInLayout(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextInputPrivate::inLayout'.
    """
    #  reads the data member bool QQuickTextInputPrivate::inLayout
    return self.uglySide.call('ritual_get_22QQuickTextInputPrivate8inLayout')

  @requireImplicitWidth.GET
  def _getRequireImplicitWidth(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickTextInputPrivate::requireImplicitWidth'.
    """
    #  reads the data member bool
    #      QQuickTextInputPrivate::requireImplicitWidth
    return self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate20requireImplicitWidth',
    )

  @overwriteMode.GET
  def _getOverwriteMode(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextInputPrivate::overwriteMode'.
    """
    #  reads the data member bool QQuickTextInputPrivate::overwriteMode
    return self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate13overwriteMode',
    )

  @containsUnscalableGlyphs.GET
  def _getContainsUnscalableGlyphs(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickTextInputPrivate::containsUnscalableGlyphs'.
    """
    #  reads the data member bool
    #      QQuickTextInputPrivate::containsUnscalableGlyphs
    return self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate24containsUnscalableGlyphs',
    )

  @selectByTouchDrag.GET
  def _getSelectByTouchDrag(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextInputPrivate::selectByTouchDrag'.
    """
    #  reads the data member bool QQuickTextInputPrivate::selectByTouchDrag
    return self.uglySide.call(
        'ritual_get_22QQuickTextInputPrivate17selectByTouchDrag',
    )

  def effectiveInputMethodHints(self) -> Qt.InputMethodHints:
    """
    Calls Qt's 'Qt::InputMethodHints
    QQuickTextInputPrivate::effectiveInputMethodHints() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html

    Returns
    -------

    Qt.InputMethodHints
      The value standing for the combination Qt gave back.
    """
    #  Qt::InputMethodHints
    #      QQuickTextInputPrivate::effectiveInputMethodHints() const
    return Qt.InputMethodHints(self.uglySide.call(
        'ritual_ZNK22QQuickTextInputPrivate25effectiveInputMethodHintsEv',
    ))

  def accessibleRole(self) -> QAccessible.Role:
    """
    Calls Qt's 'QAccessible::Role QQuickTextInputPrivate::accessibleRole()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#accessibleRole

    Returns
    -------

    QAccessible.Role
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QAccessible.Role(number)'
      gives.
    """
    #  QAccessible::Role QQuickTextInputPrivate::accessibleRole() const
    ritual = 'ritual_ZNK22QQuickTextInputPrivate14accessibleRoleEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK22QQuickTextInputPrivate14accessibleRoleEv'
    return QAccessible.Role(self.uglySide.call(ritual))

  def hasPendingTripleClick(self) -> bool:
    """
    Calls Qt's 'bool QQuickTextInputPrivate::hasPendingTripleClick() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#hasPendingTripleClick
    """
    #  bool QQuickTextInputPrivate::hasPendingTripleClick() const
    return self.uglySide.call(
        'ritual_ZNK22QQuickTextInputPrivate21hasPendingTripleClickEv',
    )

  def isUndoAvailable(self) -> bool:
    """
    Calls Qt's 'bool QQuickTextInputPrivate::isUndoAvailable() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#isUndoAvailable
    """
    #  bool QQuickTextInputPrivate::isUndoAvailable() const
    return self.uglySide.call(
        'ritual_ZNK22QQuickTextInputPrivate15isUndoAvailableEv',
    )

  def isRedoAvailable(self) -> bool:
    """
    Calls Qt's 'bool QQuickTextInputPrivate::isRedoAvailable() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#isRedoAvailable
    """
    #  bool QQuickTextInputPrivate::isRedoAvailable() const
    return self.uglySide.call(
        'ritual_ZNK22QQuickTextInputPrivate15isRedoAvailableEv',
    )

  def allSelected(self) -> bool:
    """
    Calls Qt's 'bool QQuickTextInputPrivate::allSelected() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#allSelected
    """
    #  bool QQuickTextInputPrivate::allSelected() const
    return self.uglySide.call(
        'ritual_ZNK22QQuickTextInputPrivate11allSelectedEv',
    )

  def hasSelectedText(self) -> bool:
    """
    Calls Qt's 'bool QQuickTextInputPrivate::hasSelectedText() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#hasSelectedText
    """
    #  bool QQuickTextInputPrivate::hasSelectedText() const
    return self.uglySide.call(
        'ritual_ZNK22QQuickTextInputPrivate15hasSelectedTextEv',
    )

  def selectedText(self) -> str:
    """
    Calls Qt's 'QString QQuickTextInputPrivate::selectedText() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#selectedText

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickTextInputPrivate::selectedText() const
    return self.uglySide.call(
        'ritual_ZNK22QQuickTextInputPrivate12selectedTextEv',
    )

  def textBeforeSelection(self) -> str:
    """
    Calls Qt's 'QString QQuickTextInputPrivate::textBeforeSelection() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#textBeforeSelection

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickTextInputPrivate::textBeforeSelection() const
    return self.uglySide.call(
        'ritual_ZNK22QQuickTextInputPrivate19textBeforeSelectionEv',
    )

  def textAfterSelection(self) -> str:
    """
    Calls Qt's 'QString QQuickTextInputPrivate::textAfterSelection() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#textAfterSelection

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickTextInputPrivate::textAfterSelection() const
    return self.uglySide.call(
        'ritual_ZNK22QQuickTextInputPrivate18textAfterSelectionEv',
    )

  def selectionStart(self) -> int:
    """
    Calls Qt's 'int QQuickTextInputPrivate::selectionStart() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#selectionStart
    """
    #  int QQuickTextInputPrivate::selectionStart() const
    return self.uglySide.call(
        'ritual_ZNK22QQuickTextInputPrivate14selectionStartEv',
    )

  def selectionEnd(self) -> int:
    """
    Calls Qt's 'int QQuickTextInputPrivate::selectionEnd() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#selectionEnd
    """
    #  int QQuickTextInputPrivate::selectionEnd() const
    return self.uglySide.call(
        'ritual_ZNK22QQuickTextInputPrivate12selectionEndEv',
    )

  def anchorRectangle(self) -> QRectF:
    """
    Calls Qt's 'QRectF QQuickTextInputPrivate::anchorRectangle() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#anchorRectangle

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QQuickTextInputPrivate::anchorRectangle() const
    address = self.uglySide.call(
        'ritual_ZNK22QQuickTextInputPrivate15anchorRectangleEv',
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  @overload(float, float, QTextLine.CursorPosition)
  def positionAt(
      self,
      x: float,
      y: float,
      position: QTextLine.CursorPosition,
  ) -> int:
    """
    Calls Qt's 'int QQuickTextInputPrivate::positionAt(qreal x, qreal y,
    QTextLine::CursorPosition position) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#positionAt

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    position : QTextLine.CursorPosition
      Passed on as its number.
    """
    #  int QQuickTextInputPrivate::positionAt(qreal x, qreal y,
    #      QTextLine::CursorPosition position) const
    return self.uglySide.call(
        'ritual_ZNK22QQuickTextInputPrivate10positionAtEddN9QTextLine14Curs'
        'orPositionE',
        x, y, position.value,
    )

  @overload(QPointF)
  @overload(QPointF, QTextLine.CursorPosition)
  def positionAt(
      self,
      point: QPointF,
      position: QTextLine.CursorPosition = (
          QTextLine.CursorPosition.CursorBetweenCharacters),
  ) -> int:
    """
    Calls Qt's 'int QQuickTextInputPrivate::positionAt(const QPointF &point,
    QTextLine::CursorPosition position) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#positionAt

    Parameters
    ----------

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    position : QTextLine.CursorPosition
      Passed on as its number. May be left out, as in Qt: it is then
      QTextLine.CursorPosition.CursorBetweenCharacters.
    """
    #  int QQuickTextInputPrivate::positionAt(const QPointF &point,
    #      QTextLine::CursorPosition position) const
    return self.uglySide.call(
        'ritual_ZNK22QQuickTextInputPrivate10positionAtERK7QPointFN9QTextLi'
        'ne14CursorPositionE',
        self._valueOf(point, 'QPointF'), position.value,
    )

  def start(self) -> int:
    """
    Calls Qt's 'int QQuickTextInputPrivate::start() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktextinputprivate.html#start
    """
    #  int QQuickTextInputPrivate::start() const
    return self.uglySide.call('ritual_ZNK22QQuickTextInputPrivate5startEv')

  @overload()
  def end(self) -> int:
    """
    Calls Qt's 'int QQuickTextInputPrivate::end() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktextinputprivate.html#end
    """
    #  int QQuickTextInputPrivate::end() const
    return self.uglySide.call('ritual_ZNK22QQuickTextInputPrivate3endEv')

  @overload(bool)
  def end(self, mark: bool) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::end(bool mark)'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktextinputprivate.html#end

    Parameters
    ----------

    mark : bool
      Passed on as it is.
    """
    #  void QQuickTextInputPrivate::end(bool mark)
    self.uglySide.call('ritual_ZN22QQuickTextInputPrivate3endEb', mark)

  def realText(self) -> str:
    """
    Calls Qt's 'QString QQuickTextInputPrivate::realText() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#realText

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickTextInputPrivate::realText() const
    return self.uglySide.call(
        'ritual_ZNK22QQuickTextInputPrivate8realTextEv',
    )

  def cursorMoveStyle(self) -> Qt.CursorMoveStyle:
    """
    Calls Qt's 'Qt::CursorMoveStyle QQuickTextInputPrivate::cursorMoveStyle()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#cursorMoveStyle

    Returns
    -------

    Qt.CursorMoveStyle
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt.CursorMoveStyle(number)' gives.
    """
    #  Qt::CursorMoveStyle QQuickTextInputPrivate::cursorMoveStyle() const
    return Qt.CursorMoveStyle(self.uglySide.call(
        'ritual_ZNK22QQuickTextInputPrivate15cursorMoveStyleEv',
    ))

  def inputMask(self) -> str:
    """
    Calls Qt's 'QString QQuickTextInputPrivate::inputMask() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#inputMask

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickTextInputPrivate::inputMask() const
    return self.uglySide.call(
        'ritual_ZNK22QQuickTextInputPrivate9inputMaskEv',
    )

  def composeMode(self) -> bool:
    """
    Calls Qt's 'bool QQuickTextInputPrivate::composeMode() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#composeMode
    """
    #  bool QQuickTextInputPrivate::composeMode() const
    return self.uglySide.call(
        'ritual_ZNK22QQuickTextInputPrivate11composeModeEv',
    )

  def preeditAreaText(self) -> str:
    """
    Calls Qt's 'QString QQuickTextInputPrivate::preeditAreaText() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#preeditAreaText

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickTextInputPrivate::preeditAreaText() const
    return self.uglySide.call(
        'ritual_ZNK22QQuickTextInputPrivate15preeditAreaTextEv',
    )

  def textDirection(self) -> Qt.LayoutDirection:
    """
    Calls Qt's 'Qt::LayoutDirection QQuickTextInputPrivate::textDirection()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#textDirection

    Returns
    -------

    Qt.LayoutDirection
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt.LayoutDirection(number)' gives.
    """
    #  Qt::LayoutDirection QQuickTextInputPrivate::textDirection() const
    return Qt.LayoutDirection(self.uglySide.call(
        'ritual_ZNK22QQuickTextInputPrivate13textDirectionEv',
    ))

  def layoutDirection(self) -> Qt.LayoutDirection:
    """
    Calls Qt's 'Qt::LayoutDirection QQuickTextInputPrivate::layoutDirection()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#layoutDirection

    Returns
    -------

    Qt.LayoutDirection
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt.LayoutDirection(number)' gives.
    """
    #  Qt::LayoutDirection QQuickTextInputPrivate::layoutDirection() const
    return Qt.LayoutDirection(self.uglySide.call(
        'ritual_ZNK22QQuickTextInputPrivate15layoutDirectionEv',
    ))

  @overload(str)
  def calculateImplicitWidthForText(self, text: str) -> float:
    """
    Calls Qt's 'qreal
    QQuickTextInputPrivate::calculateImplicitWidthForText(const QString
    &text) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  qreal QQuickTextInputPrivate::calculateImplicitWidthForText(const
    #      QString &text) const
    return self.uglySide.call(
        'ritual_ZNK22QQuickTextInputPrivate29calculateImplicitWidthForTextE'
        'RK7QString',
        text,
    )

  def getImplicitWidth(self) -> float:
    """
    Calls Qt's 'qreal QQuickTextInputPrivate::getImplicitWidth() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#getImplicitWidth
    """
    #  qreal QQuickTextInputPrivate::getImplicitWidth() const
    ritual = 'ritual_ZNK22QQuickTextInputPrivate16getImplicitWidthEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK22QQuickTextInputPrivate16getImplicitWidthEv'
    return self.uglySide.call(ritual)

  def padding(self) -> float:
    """
    Calls Qt's 'qreal QQuickTextInputPrivate::padding() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#padding
    """
    #  qreal QQuickTextInputPrivate::padding() const
    return self.uglySide.call('ritual_ZNK22QQuickTextInputPrivate7paddingEv')

  def isImplicitResizeEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuickTextInputPrivate::isImplicitResizeEnabled()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html
    """
    #  bool QQuickTextInputPrivate::isImplicitResizeEnabled() const
    return self.uglySide.call(
        'ritual_ZNK22QQuickTextInputPrivate23isImplicitResizeEnabledEv',
    )

  @overload(QChar, QChar)
  def isValidInput(self, key: QChar, mask: QChar) -> bool:
    """
    Calls Qt's 'bool QQuickTextInputPrivate::isValidInput(QChar key, QChar
    mask) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#isValidInput

    Parameters
    ----------

    key : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    mask : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  bool QQuickTextInputPrivate::isValidInput(QChar key, QChar mask) const
    return self.uglySide.call(
        'ritual_ZNK22QQuickTextInputPrivate12isValidInputE5QCharS0_',
        self._valueOf(key), self._valueOf(mask),
    )

  @overload(str)
  def hasAcceptableInput(self, text: str) -> ValidatorState:
    """
    Calls Qt's 'ValidatorState
    QQuickTextInputPrivate::hasAcceptableInput(const QString &text) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#hasAcceptableInput

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    ValidatorState
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'ValidatorState(number)'
      gives.
    """
    #  ValidatorState QQuickTextInputPrivate::hasAcceptableInput(const
    #      QString &text) const
    return QQuickTextInputPrivate.ValidatorState(self.uglySide.call(
        'ritual_ZNK22QQuickTextInputPrivate18hasAcceptableInputERK7QString',
        text,
    ))

  @overload(int, str)
  @overload(int, str, bool)
  def maskString(self, pos: int, str: str, clear: bool = False) -> str:
    """
    Calls Qt's 'QString QQuickTextInputPrivate::maskString(uint pos, const
    QString &str, bool clear) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#maskString

    Parameters
    ----------

    pos : int
      Passed on as it is.

    str : str
      Passed on as it is: a QString is made of it for the call.

    clear : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickTextInputPrivate::maskString(uint pos, const QString
    #      &str, bool clear) const
    return self.uglySide.call(
        'ritual_ZNK22QQuickTextInputPrivate10maskStringEjRK7QStringb',
        pos, str, clear,
    )

  @overload(int, int)
  def clearString(self, pos: int, len: int) -> str:
    """
    Calls Qt's 'QString QQuickTextInputPrivate::clearString(uint pos, uint
    len) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#clearString

    Parameters
    ----------

    pos : int
      Passed on as it is.

    len : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickTextInputPrivate::clearString(uint pos, uint len) const
    return self.uglySide.call(
        'ritual_ZNK22QQuickTextInputPrivate11clearStringEjj', pos, len,
    )

  @overload(str)
  def stripString(self, str: str) -> str:
    """
    Calls Qt's 'QString QQuickTextInputPrivate::stripString(const QString
    &str) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#stripString

    Parameters
    ----------

    str : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickTextInputPrivate::stripString(const QString &str) const
    return self.uglySide.call(
        'ritual_ZNK22QQuickTextInputPrivate11stripStringERK7QString', str,
    )

  @overload(int, bool, bool)
  @overload(int, bool, bool, QChar)
  def findInMask(
      self,
      pos: int,
      forward: bool,
      findSeparator: bool,
      searchChar: Optional[QChar] = None,
  ) -> int:
    """
    Calls Qt's 'int QQuickTextInputPrivate::findInMask(int pos, bool forward,
    bool findSeparator, QChar searchChar) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#findInMask

    Parameters
    ----------

    pos : int
      Passed on as it is.

    forward : bool
      Passed on as it is.

    findSeparator : bool
      Passed on as it is.

    searchChar : Optional[QChar]
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
      May be left out, as in Qt: a new 'QChar()' is then passed on.
    """
    #  int QQuickTextInputPrivate::findInMask(int pos, bool forward, bool
    #      findSeparator, QChar searchChar) const
    if searchChar is None:
      from ..QtCore import QChar
      searchChar = QChar()
    return self.uglySide.call(
        'ritual_ZNK22QQuickTextInputPrivate10findInMaskEibb5QChar',
        pos, forward, findSeparator, self._valueOf(searchChar),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @tripleClickTimer.SET
  def _setTripleClickTimer(self, value: QElapsedTimer) -> None:
    """
    Writes Qt's data member 'QElapsedTimer
    QQuickTextInputPrivate::tripleClickTimer'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QElapsedTimer
    if not isinstance(value, QElapsedTimer):
      raise TypeException('tripleClickTimer', value, QElapsedTimer)
    #  writes the data member QElapsedTimer
    #      QQuickTextInputPrivate::tripleClickTimer
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate16tripleClickTimer',
        self._valueOf(value),
    )

  @contentSize.SET
  def _setContentSize(self, value: QSizeF) -> None:
    """
    Writes Qt's data member 'QSizeF QQuickTextInputPrivate::contentSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSizeF
    if not isinstance(value, QSizeF):
      raise TypeException('contentSize', value, QSizeF)
    #  writes the data member QSizeF QQuickTextInputPrivate::contentSize
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate11contentSize',
        self._valueOf(value),
    )

  @pressPos.SET
  def _setPressPos(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QQuickTextInputPrivate::pressPos'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('pressPos', value, QPointF)
    #  writes the data member QPointF QQuickTextInputPrivate::pressPos
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate8pressPos',
        self._valueOf(value, 'QPointF'),
    )

  @tripleClickStartPoint.SET
  def _setTripleClickStartPoint(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF
    QQuickTextInputPrivate::tripleClickStartPoint'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('tripleClickStartPoint', value, QPointF)
    #  writes the data member QPointF
    #      QQuickTextInputPrivate::tripleClickStartPoint
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate21tripleClickStartPoint',
        self._valueOf(value, 'QPointF'),
    )

  @hscroll.SET
  def _setHscroll(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickTextInputPrivate::hscroll'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('hscroll', value, int, float)
    #  writes the data member qreal QQuickTextInputPrivate::hscroll
    self.uglySide.call('ritual_set_22QQuickTextInputPrivate7hscroll', value)

  @vscroll.SET
  def _setVscroll(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickTextInputPrivate::vscroll'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('vscroll', value, int, float)
    #  writes the data member qreal QQuickTextInputPrivate::vscroll
    self.uglySide.call('ritual_set_22QQuickTextInputPrivate7vscroll', value)

  @m_text.SET
  def _setM_text(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQuickTextInputPrivate::m_text'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_text', value, str)
    #  writes the data member QString QQuickTextInputPrivate::m_text
    self.uglySide.call('ritual_set_22QQuickTextInputPrivate6m_text', value)

  @m_inputMask.SET
  def _setM_inputMask(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQuickTextInputPrivate::m_inputMask'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_inputMask', value, str)
    #  writes the data member QString QQuickTextInputPrivate::m_inputMask
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate11m_inputMask', value,
    )

  @m_cancelText.SET
  def _setM_cancelText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQuickTextInputPrivate::m_cancelText'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_cancelText', value, str)
    #  writes the data member QString QQuickTextInputPrivate::m_cancelText
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate12m_cancelText', value,
    )

  @font.SET
  def _setFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QQuickTextInputPrivate::font'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('font', value, QFont)
    #  writes the data member QFont QQuickTextInputPrivate::font
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate4font', self._valueOf(value),
    )

  @sourceFont.SET
  def _setSourceFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QQuickTextInputPrivate::sourceFont'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('sourceFont', value, QFont)
    #  writes the data member QFont QQuickTextInputPrivate::sourceFont
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate10sourceFont',
        self._valueOf(value),
    )

  @cursorItem.SET
  def _setCursorItem(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem *
    QQuickTextInputPrivate::cursorItem'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('cursorItem', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem * QQuickTextInputPrivate::cursorItem
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate10cursorItem',
        self._addressOf(value),
    )

  @textNode.SET
  def _setTextNode(self, value: QSGInternalTextNode) -> None:
    """
    Writes Qt's data member 'QSGInternalTextNode *
    QQuickTextInputPrivate::textNode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSGInternalTextNode
    if not isinstance(value, (QSGInternalTextNode, NoneType)):
      raise TypeException('textNode', value, QSGInternalTextNode, NoneType)
    #  writes the data member QSGInternalTextNode *
    #      QQuickTextInputPrivate::textNode
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate8textNode',
        self._addressOf(value),
    )

  @m_inputControl.SET
  def _setM_inputControl(self, value: QInputControl) -> None:
    """
    Writes Qt's data member 'QInputControl *
    QQuickTextInputPrivate::m_inputControl'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QInputControl
    if not isinstance(value, (QInputControl, NoneType)):
      raise TypeException('m_inputControl', value, QInputControl, NoneType)
    #  writes the data member QInputControl *
    #      QQuickTextInputPrivate::m_inputControl
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate14m_inputControl',
        self._addressOf(value),
    )

  @m_transactions.SET
  def _setM_transactions(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int>
    QQuickTextInputPrivate::m_transactions'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('m_transactions', value, QList[int])
    #  writes the data member QList<int>
    #      QQuickTextInputPrivate::m_transactions
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate14m_transactions',
        self._valueOf(value),
    )

  @m_history.SET
  def _setM_history(self, value: QList[Command]) -> None:
    """
    Writes Qt's data member 'QList<QQuickTextInputPrivate::Command>
    QQuickTextInputPrivate::m_history'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQuickTextInputPrivate.Command](value)
    if not isinstance(value, QList[QQuickTextInputPrivate.Command]):
      raise TypeException(
          'm_history', value, QList[QQuickTextInputPrivate.Command])
    #  writes the data member QList<Command>
    #      QQuickTextInputPrivate::m_history
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate9m_history',
        self._valueOf(value),
    )

  @color.SET
  def _setColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QQuickTextInputPrivate::color'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('color', value, QColor)
    #  writes the data member QColor QQuickTextInputPrivate::color
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate5color', self._valueOf(value),
    )

  @selectionColor.SET
  def _setSelectionColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QQuickTextInputPrivate::selectionColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('selectionColor', value, QColor)
    #  writes the data member QColor QQuickTextInputPrivate::selectionColor
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate14selectionColor',
        self._valueOf(value),
    )

  @selectedTextColor.SET
  def _setSelectedTextColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    QQuickTextInputPrivate::selectedTextColor'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('selectedTextColor', value, QColor)
    #  writes the data member QColor
    #      QQuickTextInputPrivate::selectedTextColor
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate17selectedTextColor',
        self._valueOf(value),
    )

  @lastSelectionStart.SET
  def _setLastSelectionStart(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickTextInputPrivate::lastSelectionStart'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastSelectionStart', value, int)
    #  writes the data member int QQuickTextInputPrivate::lastSelectionStart
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate18lastSelectionStart', value,
    )

  @lastSelectionEnd.SET
  def _setLastSelectionEnd(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickTextInputPrivate::lastSelectionEnd'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastSelectionEnd', value, int)
    #  writes the data member int QQuickTextInputPrivate::lastSelectionEnd
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate16lastSelectionEnd', value,
    )

  @m_cursor.SET
  def _setM_cursor(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickTextInputPrivate::m_cursor'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_cursor', value, int)
    #  writes the data member int QQuickTextInputPrivate::m_cursor
    self.uglySide.call('ritual_set_22QQuickTextInputPrivate8m_cursor', value)

  @m_preeditCursor.SET
  def _setM_preeditCursor(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickTextInputPrivate::m_preeditCursor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_preeditCursor', value, int)
    #  writes the data member int QQuickTextInputPrivate::m_preeditCursor
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate15m_preeditCursor', value,
    )

  @m_undoPreeditState.SET
  def _setM_undoPreeditState(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickTextInputPrivate::m_undoPreeditState'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_undoPreeditState', value, int)
    #  writes the data member int QQuickTextInputPrivate::m_undoPreeditState
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate18m_undoPreeditState', value,
    )

  @m_blinkEnabled.SET
  def _setM_blinkEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextInputPrivate::m_blinkEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_blinkEnabled', value, bool)
    #  writes the data member bool QQuickTextInputPrivate::m_blinkEnabled
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate14m_blinkEnabled', value,
    )

  @m_blinkTimer.SET
  def _setM_blinkTimer(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickTextInputPrivate::m_blinkTimer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_blinkTimer', value, int)
    #  writes the data member int QQuickTextInputPrivate::m_blinkTimer
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate12m_blinkTimer', value,
    )

  @m_maxLength.SET
  def _setM_maxLength(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickTextInputPrivate::m_maxLength'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_maxLength', value, int)
    #  writes the data member int QQuickTextInputPrivate::m_maxLength
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate11m_maxLength', value,
    )

  @m_lastCursorPos.SET
  def _setM_lastCursorPos(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickTextInputPrivate::m_lastCursorPos'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_lastCursorPos', value, int)
    #  writes the data member int QQuickTextInputPrivate::m_lastCursorPos
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate15m_lastCursorPos', value,
    )

  @m_undoState.SET
  def _setM_undoState(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickTextInputPrivate::m_undoState'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_undoState', value, int)
    #  writes the data member int QQuickTextInputPrivate::m_undoState
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate11m_undoState', value,
    )

  @m_selstart.SET
  def _setM_selstart(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickTextInputPrivate::m_selstart'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_selstart', value, int)
    #  writes the data member int QQuickTextInputPrivate::m_selstart
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate10m_selstart', value,
    )

  @m_selend.SET
  def _setM_selend(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickTextInputPrivate::m_selend'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_selend', value, int)
    #  writes the data member int QQuickTextInputPrivate::m_selend
    self.uglySide.call('ritual_set_22QQuickTextInputPrivate8m_selend', value)

  @inputMethodHints.SET
  def _setInputMethodHints(self, value: Qt.InputMethodHints) -> None:
    """
    Writes Qt's data member 'Qt::InputMethodHints
    QQuickTextInputPrivate::inputMethodHints'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.InputMethodHints):
      raise TypeException('inputMethodHints', value, Qt.InputMethodHints)
    #  writes the data member Qt::InputMethodHints
    #      QQuickTextInputPrivate::inputMethodHints
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate16inputMethodHints', value.value,
    )

  @hAlign.SET
  def _setHAlign(self, value: QQuickTextInput.HAlignment) -> None:
    """
    Writes Qt's data member 'QQuickTextInput::HAlignment
    QQuickTextInputPrivate::hAlign'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickTextInput.HAlignment):
      raise TypeException('hAlign', value, QQuickTextInput.HAlignment)
    #  writes the data member QQuickTextInput::HAlignment
    #      QQuickTextInputPrivate::hAlign
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate6hAlign', value.value,
    )

  @vAlign.SET
  def _setVAlign(self, value: QQuickTextInput.VAlignment) -> None:
    """
    Writes Qt's data member 'QQuickTextInput::VAlignment
    QQuickTextInputPrivate::vAlign'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickTextInput.VAlignment):
      raise TypeException('vAlign', value, QQuickTextInput.VAlignment)
    #  writes the data member QQuickTextInput::VAlignment
    #      QQuickTextInputPrivate::vAlign
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate6vAlign', value.value,
    )

  @wrapMode.SET
  def _setWrapMode(self, value: QQuickTextInput.WrapMode) -> None:
    """
    Writes Qt's data member 'QQuickTextInput::WrapMode
    QQuickTextInputPrivate::wrapMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickTextInput.WrapMode):
      raise TypeException('wrapMode', value, QQuickTextInput.WrapMode)
    #  writes the data member QQuickTextInput::WrapMode
    #      QQuickTextInputPrivate::wrapMode
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate8wrapMode', value.value,
    )

  @m_echoMode.SET
  def _setM_echoMode(self, value: QQuickTextInput.EchoMode) -> None:
    """
    Writes Qt's data member 'QQuickTextInput::EchoMode
    QQuickTextInputPrivate::m_echoMode'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickTextInput.EchoMode):
      raise TypeException('m_echoMode', value, QQuickTextInput.EchoMode)
    #  writes the data member QQuickTextInput::EchoMode
    #      QQuickTextInputPrivate::m_echoMode
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate10m_echoMode', value.value,
    )

  @renderType.SET
  def _setRenderType(self, value: QQuickTextInput.RenderType) -> None:
    """
    Writes Qt's data member 'QQuickTextInput::RenderType
    QQuickTextInputPrivate::renderType'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickTextInput.RenderType):
      raise TypeException('renderType', value, QQuickTextInput.RenderType)
    #  writes the data member QQuickTextInput::RenderType
    #      QQuickTextInputPrivate::renderType
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate10renderType', value.value,
    )

  @updateType.SET
  def _setUpdateType(self, value: UpdateType) -> None:
    """
    Writes Qt's data member 'QQuickTextInputPrivate::UpdateType
    QQuickTextInputPrivate::updateType'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickTextInputPrivate.UpdateType):
      raise TypeException(
          'updateType', value, QQuickTextInputPrivate.UpdateType)
    #  writes the data member UpdateType QQuickTextInputPrivate::updateType
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate10updateType', value.value,
    )

  @mouseSelectionMode.SET
  def _setMouseSelectionMode(
      self,
      value: QQuickTextInput.SelectionMode,
  ) -> None:
    """
    Writes Qt's data member 'QQuickTextInput::SelectionMode
    QQuickTextInputPrivate::mouseSelectionMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickTextInput.SelectionMode):
      raise TypeException(
          'mouseSelectionMode', value, QQuickTextInput.SelectionMode)
    #  writes the data member QQuickTextInput::SelectionMode
    #      QQuickTextInputPrivate::mouseSelectionMode
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate18mouseSelectionMode',
        value.value,
    )

  @m_layoutDirection.SET
  def _setM_layoutDirection(self, value: Qt.LayoutDirection) -> None:
    """
    Writes Qt's data member 'Qt::LayoutDirection
    QQuickTextInputPrivate::m_layoutDirection'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.LayoutDirection):
      raise TypeException('m_layoutDirection', value, Qt.LayoutDirection)
    #  writes the data member Qt::LayoutDirection
    #      QQuickTextInputPrivate::m_layoutDirection
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate17m_layoutDirection',
        value.value,
    )

  @m_blank.SET
  def _setM_blank(self, value: QChar) -> None:
    """
    Writes Qt's data member 'QChar QQuickTextInputPrivate::m_blank'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QChar
    if not isinstance(value, QChar):
      raise TypeException('m_blank', value, QChar)
    #  writes the data member QChar QQuickTextInputPrivate::m_blank
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate7m_blank', self._valueOf(value),
    )

  @m_passwordCharacter.SET
  def _setM_passwordCharacter(self, value: QChar) -> None:
    """
    Writes Qt's data member 'QChar
    QQuickTextInputPrivate::m_passwordCharacter'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QChar
    if not isinstance(value, QChar):
      raise TypeException('m_passwordCharacter', value, QChar)
    #  writes the data member QChar
    #      QQuickTextInputPrivate::m_passwordCharacter
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate19m_passwordCharacter',
        self._valueOf(value),
    )

  @m_passwordMaskDelay.SET
  def _setM_passwordMaskDelay(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuickTextInputPrivate::m_passwordMaskDelay'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_passwordMaskDelay', value, int)
    #  writes the data member int QQuickTextInputPrivate::m_passwordMaskDelay
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate19m_passwordMaskDelay', value,
    )

  @focusOnPress.SET
  def _setFocusOnPress(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextInputPrivate::focusOnPress'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('focusOnPress', value, bool)
    #  writes the data member bool QQuickTextInputPrivate::focusOnPress
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate12focusOnPress', value,
    )

  @cursorVisible.SET
  def _setCursorVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextInputPrivate::cursorVisible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('cursorVisible', value, bool)
    #  writes the data member bool QQuickTextInputPrivate::cursorVisible
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate13cursorVisible', value,
    )

  @cursorPending.SET
  def _setCursorPending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextInputPrivate::cursorPending'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('cursorPending', value, bool)
    #  writes the data member bool QQuickTextInputPrivate::cursorPending
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate13cursorPending', value,
    )

  @autoScroll.SET
  def _setAutoScroll(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextInputPrivate::autoScroll'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('autoScroll', value, bool)
    #  writes the data member bool QQuickTextInputPrivate::autoScroll
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate10autoScroll', value,
    )

  @selectByMouse.SET
  def _setSelectByMouse(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextInputPrivate::selectByMouse'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('selectByMouse', value, bool)
    #  writes the data member bool QQuickTextInputPrivate::selectByMouse
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate13selectByMouse', value,
    )

  @canPaste.SET
  def _setCanPaste(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextInputPrivate::canPaste'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('canPaste', value, bool)
    #  writes the data member bool QQuickTextInputPrivate::canPaste
    self.uglySide.call('ritual_set_22QQuickTextInputPrivate8canPaste', value)

  @canPasteValid.SET
  def _setCanPasteValid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextInputPrivate::canPasteValid'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('canPasteValid', value, bool)
    #  writes the data member bool QQuickTextInputPrivate::canPasteValid
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate13canPasteValid', value,
    )

  @canUndo.SET
  def _setCanUndo(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextInputPrivate::canUndo'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('canUndo', value, bool)
    #  writes the data member bool QQuickTextInputPrivate::canUndo
    self.uglySide.call('ritual_set_22QQuickTextInputPrivate7canUndo', value)

  @canRedo.SET
  def _setCanRedo(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextInputPrivate::canRedo'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('canRedo', value, bool)
    #  writes the data member bool QQuickTextInputPrivate::canRedo
    self.uglySide.call('ritual_set_22QQuickTextInputPrivate7canRedo', value)

  @hAlignImplicit.SET
  def _setHAlignImplicit(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextInputPrivate::hAlignImplicit'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hAlignImplicit', value, bool)
    #  writes the data member bool QQuickTextInputPrivate::hAlignImplicit
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate14hAlignImplicit', value,
    )

  @selectPressed.SET
  def _setSelectPressed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextInputPrivate::selectPressed'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('selectPressed', value, bool)
    #  writes the data member bool QQuickTextInputPrivate::selectPressed
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate13selectPressed', value,
    )

  @hadSelectionOnMousePress.SET
  def _setHadSelectionOnMousePress(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickTextInputPrivate::hadSelectionOnMousePress'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hadSelectionOnMousePress', value, bool)
    #  writes the data member bool
    #      QQuickTextInputPrivate::hadSelectionOnMousePress
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate24hadSelectionOnMousePress',
        value,
    )

  @textLayoutDirty.SET
  def _setTextLayoutDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextInputPrivate::textLayoutDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('textLayoutDirty', value, bool)
    #  writes the data member bool QQuickTextInputPrivate::textLayoutDirty
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate15textLayoutDirty', value,
    )

  @persistentSelection.SET
  def _setPersistentSelection(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickTextInputPrivate::persistentSelection'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('persistentSelection', value, bool)
    #  writes the data member bool
    #      QQuickTextInputPrivate::persistentSelection
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate19persistentSelection', value,
    )

  @hasImState.SET
  def _setHasImState(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextInputPrivate::hasImState'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasImState', value, bool)
    #  writes the data member bool QQuickTextInputPrivate::hasImState
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate10hasImState', value,
    )

  @m_separator.SET
  def _setM_separator(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextInputPrivate::m_separator'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_separator', value, bool)
    #  writes the data member bool QQuickTextInputPrivate::m_separator
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate11m_separator', value,
    )

  @m_readOnly.SET
  def _setM_readOnly(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextInputPrivate::m_readOnly'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_readOnly', value, bool)
    #  writes the data member bool QQuickTextInputPrivate::m_readOnly
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate10m_readOnly', value,
    )

  @m_textDirty.SET
  def _setM_textDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextInputPrivate::m_textDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_textDirty', value, bool)
    #  writes the data member bool QQuickTextInputPrivate::m_textDirty
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate11m_textDirty', value,
    )

  @m_preeditDirty.SET
  def _setM_preeditDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextInputPrivate::m_preeditDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_preeditDirty', value, bool)
    #  writes the data member bool QQuickTextInputPrivate::m_preeditDirty
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate14m_preeditDirty', value,
    )

  @m_selDirty.SET
  def _setM_selDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextInputPrivate::m_selDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_selDirty', value, bool)
    #  writes the data member bool QQuickTextInputPrivate::m_selDirty
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate10m_selDirty', value,
    )

  @m_validInput.SET
  def _setM_validInput(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextInputPrivate::m_validInput'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_validInput', value, bool)
    #  writes the data member bool QQuickTextInputPrivate::m_validInput
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate12m_validInput', value,
    )

  @m_acceptableInput.SET
  def _setM_acceptableInput(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextInputPrivate::m_acceptableInput'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_acceptableInput', value, bool)
    #  writes the data member bool QQuickTextInputPrivate::m_acceptableInput
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate17m_acceptableInput', value,
    )

  @m_blinkStatus.SET
  def _setM_blinkStatus(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextInputPrivate::m_blinkStatus'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_blinkStatus', value, bool)
    #  writes the data member bool QQuickTextInputPrivate::m_blinkStatus
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate13m_blinkStatus', value,
    )

  @m_passwordEchoEditing.SET
  def _setM_passwordEchoEditing(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickTextInputPrivate::m_passwordEchoEditing'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_passwordEchoEditing', value, bool)
    #  writes the data member bool
    #      QQuickTextInputPrivate::m_passwordEchoEditing
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate21m_passwordEchoEditing', value,
    )

  @inLayout.SET
  def _setInLayout(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextInputPrivate::inLayout'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('inLayout', value, bool)
    #  writes the data member bool QQuickTextInputPrivate::inLayout
    self.uglySide.call('ritual_set_22QQuickTextInputPrivate8inLayout', value)

  @requireImplicitWidth.SET
  def _setRequireImplicitWidth(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickTextInputPrivate::requireImplicitWidth'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('requireImplicitWidth', value, bool)
    #  writes the data member bool
    #      QQuickTextInputPrivate::requireImplicitWidth
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate20requireImplicitWidth', value,
    )

  @overwriteMode.SET
  def _setOverwriteMode(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextInputPrivate::overwriteMode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('overwriteMode', value, bool)
    #  writes the data member bool QQuickTextInputPrivate::overwriteMode
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate13overwriteMode', value,
    )

  @containsUnscalableGlyphs.SET
  def _setContainsUnscalableGlyphs(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickTextInputPrivate::containsUnscalableGlyphs'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('containsUnscalableGlyphs', value, bool)
    #  writes the data member bool
    #      QQuickTextInputPrivate::containsUnscalableGlyphs
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate24containsUnscalableGlyphs',
        value,
    )

  @selectByTouchDrag.SET
  def _setSelectByTouchDrag(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextInputPrivate::selectByTouchDrag'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('selectByTouchDrag', value, bool)
    #  writes the data member bool QQuickTextInputPrivate::selectByTouchDrag
    self.uglySide.call(
        'ritual_set_22QQuickTextInputPrivate17selectByTouchDrag', value,
    )

  @overload(QQuickTextInput.HAlignment)
  @overload(QQuickTextInput.HAlignment, bool)
  def setHAlign(
      self,
      align: QQuickTextInput.HAlignment,
      forceAlign: bool = False,
  ) -> bool:
    """
    Calls Qt's 'bool
    QQuickTextInputPrivate::setHAlign(QQuickTextInput::HAlignment a0, bool
    forceAlign)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#setHAlign

    Parameters
    ----------

    align : QQuickTextInput.HAlignment
      Passed on as its number.

    forceAlign : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  bool QQuickTextInputPrivate::setHAlign(QQuickTextInput::HAlignment a0,
    #      bool forceAlign)
    return self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate9setHAlignEN15QQuickTextInput10HA'
        'lignmentEb',
        align.value, forceAlign,
    )

  @overload(bool)
  def setNativeCursorEnabled(self, a0: bool) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::setNativeCursorEnabled(bool
    a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#setNativeCursorEnabled

    Parameters
    ----------

    a0 : bool
      Passed on as it is.
    """
    #  void QQuickTextInputPrivate::setNativeCursorEnabled(bool a0)
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate22setNativeCursorEnabledEb', a0,
    )

  @overload(int, int)
  def setSelection(self, start: int, length: int) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::setSelection(int start, int
    length)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#setSelection

    Parameters
    ----------

    start : int
      Passed on as it is.

    length : int
      Passed on as it is.
    """
    #  void QQuickTextInputPrivate::setSelection(int start, int length)
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate12setSelectionEii', start, length,
    )

  @overload(Qt.CursorMoveStyle)
  def setCursorMoveStyle(self, style: Qt.CursorMoveStyle) -> None:
    """
    Calls Qt's 'void
    QQuickTextInputPrivate::setCursorMoveStyle(Qt::CursorMoveStyle style)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#setCursorMoveStyle

    Parameters
    ----------

    style : Qt.CursorMoveStyle
      Passed on as its number.
    """
    #  void QQuickTextInputPrivate::setCursorMoveStyle(Qt::CursorMoveStyle
    #      style)
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate18setCursorMoveStyleEN2Qt15Cursor'
        'MoveStyleE',
        style.value,
    )

  @overload(int)
  def setCursorPosition(self, pos: int) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::setCursorPosition(int pos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#setCursorPosition

    Parameters
    ----------

    pos : int
      Passed on as it is.
    """
    #  void QQuickTextInputPrivate::setCursorPosition(int pos)
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate17setCursorPositionEi', pos,
    )

  @overload(str)
  def setInputMask(self, mask: str) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::setInputMask(const QString
    &mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#setInputMask

    Parameters
    ----------

    mask : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQuickTextInputPrivate::setInputMask(const QString &mask)
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate12setInputMaskERK7QString', mask,
    )

  @overload(Qt.LayoutDirection)
  def setLayoutDirection(self, direction: Qt.LayoutDirection) -> None:
    """
    Calls Qt's 'void
    QQuickTextInputPrivate::setLayoutDirection(Qt::LayoutDirection
    direction)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#setLayoutDirection

    Parameters
    ----------

    direction : Qt.LayoutDirection
      Passed on as its number.
    """
    #  void QQuickTextInputPrivate::setLayoutDirection(Qt::LayoutDirection
    #      direction)
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate18setLayoutDirectionEN2Qt15Layout'
        'DirectionE',
        direction.value,
    )

  @overload(bool)
  def setBlinkingCursorEnabled(self, enable: bool) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::setBlinkingCursorEnabled(bool
    enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QQuickTextInputPrivate::setBlinkingCursorEnabled(bool enable)
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate24setBlinkingCursorEnabledEb',
        enable,
    )

  @overload(float)
  @overload(float, bool)
  def setTopPadding(self, value: float, reset: bool = False) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::setTopPadding(qreal value, bool
    reset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#setTopPadding

    Parameters
    ----------

    value : float
      Passed on as it is.

    reset : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickTextInputPrivate::setTopPadding(qreal value, bool reset)
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate13setTopPaddingEdb', value, reset,
    )

  @overload(float)
  @overload(float, bool)
  def setLeftPadding(self, value: float, reset: bool = False) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::setLeftPadding(qreal value, bool
    reset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#setLeftPadding

    Parameters
    ----------

    value : float
      Passed on as it is.

    reset : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickTextInputPrivate::setLeftPadding(qreal value, bool reset)
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate14setLeftPaddingEdb', value, reset,
    )

  @overload(float)
  @overload(float, bool)
  def setRightPadding(self, value: float, reset: bool = False) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::setRightPadding(qreal value,
    bool reset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#setRightPadding

    Parameters
    ----------

    value : float
      Passed on as it is.

    reset : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickTextInputPrivate::setRightPadding(qreal value, bool reset)
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate15setRightPaddingEdb',
        value, reset,
    )

  @overload(float)
  @overload(float, bool)
  def setBottomPadding(self, value: float, reset: bool = False) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::setBottomPadding(qreal value,
    bool reset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#setBottomPadding

    Parameters
    ----------

    value : float
      Passed on as it is.

    reset : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickTextInputPrivate::setBottomPadding(qreal value, bool reset)
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate16setBottomPaddingEdb',
        value, reset,
    )

  @overload(bool)
  def setImplicitResizeEnabled(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::setImplicitResizeEnabled(bool
    enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QQuickTextInputPrivate::setImplicitResizeEnabled(bool enabled)
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate24setImplicitResizeEnabledEb',
        enabled,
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
    'QQuickTextInputPrivate::QQuickTextInputPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#QQuickTextInputPrivate
    """
    #  QQuickTextInputPrivate::QQuickTextInputPrivate()
    self._noteCreation(QQuickTextInputPrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN22QQuickTextInputPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickTextInput]:
    """
    Calls Qt's 'QQuickTextInput *QQuickTextInputPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktextinputprivate.html#q_func

    Returns
    -------

    Optional[QQuickTextInput]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickTextInput *QQuickTextInputPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate6q_funcEv',
    )
    return QQuickTextInput._cuteAt(address)

  def init(self) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktextinputprivate.html#init
    """
    #  void QQuickTextInputPrivate::init()
    self.uglySide.call('ritual_ZN22QQuickTextInputPrivate4initEv')

  def cancelInput(self) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::cancelInput()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#cancelInput
    """
    #  void QQuickTextInputPrivate::cancelInput()
    self.uglySide.call('ritual_ZN22QQuickTextInputPrivate11cancelInputEv')

  @overload(int)
  @overload(int, int)
  @overload(int, int, int)
  def ensureVisible(
      self,
      position: int,
      preeditCursor: int = 0,
      preeditLength: int = 0,
  ) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::ensureVisible(int position, int
    preeditCursor, int preeditLength)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#ensureVisible

    Parameters
    ----------

    position : int
      Passed on as it is.

    preeditCursor : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    preeditLength : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  void QQuickTextInputPrivate::ensureVisible(int position, int
    #      preeditCursor, int preeditLength)
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate13ensureVisibleEiii',
        position, preeditCursor, preeditLength,
    )

  def updateHorizontalScroll(self) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::updateHorizontalScroll()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#updateHorizontalScroll
    """
    #  void QQuickTextInputPrivate::updateHorizontalScroll()
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate22updateHorizontalScrollEv',
    )

  def updateVerticalScroll(self) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::updateVerticalScroll()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#updateVerticalScroll
    """
    #  void QQuickTextInputPrivate::updateVerticalScroll()
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate20updateVerticalScrollEv',
    )

  def determineHorizontalAlignment(self) -> bool:
    """
    Calls Qt's 'bool QQuickTextInputPrivate::determineHorizontalAlignment()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html
    """
    #  bool QQuickTextInputPrivate::determineHorizontalAlignment()
    return self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate28determineHorizontalAlignmentEv',
    )

  def mirrorChange(self) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::mirrorChange()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#mirrorChange
    """
    #  void QQuickTextInputPrivate::mirrorChange()
    ritual = 'ritual_ZN22QQuickTextInputPrivate12mirrorChangeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QQuickTextInputPrivate12mirrorChangeEv'
    self.uglySide.call(ritual)

  @overload(QContextMenuEvent)
  @overload(NoneType)
  def handleContextMenuEvent(
      self,
      event: Optional[QContextMenuEvent],
  ) -> bool:
    """
    Calls Qt's 'bool
    QQuickTextInputPrivate::handleContextMenuEvent(QContextMenuEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#handleContextMenuEvent

    Parameters
    ----------

    event : Optional[QContextMenuEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickTextInputPrivate::handleContextMenuEvent(QContextMenuEvent
    #      *event)
    ritual = (
        'ritual_ZN22QQuickTextInputPrivate22handleContextMenuEventEP17QCont'
        'extMenuEvent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QQuickTextInputPrivate22handleContextMenuEventEP1'
          '7QContextMenuEvent')
    return self.uglySide.call(ritual, self._addressOf(event))

  @overload(QMouseEvent)
  @overload(NoneType)
  def sendMouseEventToInputContext(
      self,
      event: Optional[QMouseEvent],
  ) -> bool:
    """
    Calls Qt's 'bool
    QQuickTextInputPrivate::sendMouseEventToInputContext(QMouseEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html

    Parameters
    ----------

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickTextInputPrivate::sendMouseEventToInputContext(QMouseEvent
    #      *event)
    return self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate28sendMouseEventToInputContextEP1'
        '1QMouseEvent',
        self._addressOf(event),
    )

  @overload(QFocusEvent)
  @overload(NoneType)
  def handleFocusEvent(self, event: Optional[QFocusEvent]) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::handleFocusEvent(QFocusEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#handleFocusEvent

    Parameters
    ----------

    event : Optional[QFocusEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickTextInputPrivate::handleFocusEvent(QFocusEvent *event)
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate16handleFocusEventEP11QFocusEvent',
        self._addressOf(event),
    )

  @overload(bool)
  def readOnlyChanged(self, isReadOnly: bool) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::readOnlyChanged(bool
    isReadOnly)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#readOnlyChanged

    Parameters
    ----------

    isReadOnly : bool
      Passed on as it is.
    """
    #  void QQuickTextInputPrivate::readOnlyChanged(bool isReadOnly)
    ritual = 'ritual_ZN22QQuickTextInputPrivate15readOnlyChangedEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QQuickTextInputPrivate15readOnlyChangedEb'
    self.uglySide.call(ritual, isReadOnly)

  @overload(QQuickTextInput.EchoMode)
  def echoModeChanged(self, echoMode: QQuickTextInput.EchoMode) -> None:
    """
    Calls Qt's 'void
    QQuickTextInputPrivate::echoModeChanged(QQuickTextInput::EchoMode
    echoMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#echoModeChanged

    Parameters
    ----------

    echoMode : QQuickTextInput.EchoMode
      Passed on as its number.
    """
    #  void QQuickTextInputPrivate::echoModeChanged(QQuickTextInput::EchoMode
    #      echoMode)
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate15echoModeChangedEN15QQuickTextIn'
        'put8EchoModeE',
        echoMode.value,
    )

  @overload(bool)
  def accessibilityActiveChanged(self, active: bool) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::accessibilityActiveChanged(bool
    active)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html

    Parameters
    ----------

    active : bool
      Passed on as it is.
    """
    #  void QQuickTextInputPrivate::accessibilityActiveChanged(bool active)
    ritual = (
        'ritual_ZN22QQuickTextInputPrivate26accessibilityActiveChangedEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QQuickTextInputPrivate26accessibilityActiveChange'
          'dEb')
    self.uglySide.call(ritual, active)

  @overload(int)
  def nextMaskBlank(self, pos: int) -> int:
    """
    Calls Qt's 'int QQuickTextInputPrivate::nextMaskBlank(int pos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#nextMaskBlank

    Parameters
    ----------

    pos : int
      Passed on as it is.
    """
    #  int QQuickTextInputPrivate::nextMaskBlank(int pos)
    return self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate13nextMaskBlankEi', pos,
    )

  @overload(int)
  def prevMaskBlank(self, pos: int) -> int:
    """
    Calls Qt's 'int QQuickTextInputPrivate::prevMaskBlank(int pos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#prevMaskBlank

    Parameters
    ----------

    pos : int
      Passed on as it is.
    """
    #  int QQuickTextInputPrivate::prevMaskBlank(int pos)
    return self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate13prevMaskBlankEi', pos,
    )

  def clearUndo(self) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::clearUndo()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#clearUndo
    """
    #  void QQuickTextInputPrivate::clearUndo()
    self.uglySide.call('ritual_ZN22QQuickTextInputPrivate9clearUndoEv')

  def removeSelection(self) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::removeSelection()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#removeSelection
    """
    #  void QQuickTextInputPrivate::removeSelection()
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate15removeSelectionEv',
    )

  @overload()
  @overload(QClipboard.Mode)
  def copy(self, mode: QClipboard.Mode = QClipboard.Mode.Clipboard) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::copy(QClipboard::Mode mode)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktextinputprivate.html#copy

    Parameters
    ----------

    mode : QClipboard.Mode
      Passed on as its number. May be left out, as in Qt: it is then
      QClipboard.Mode.Clipboard.
    """
    #  void QQuickTextInputPrivate::copy(QClipboard::Mode mode) const
    self.uglySide.call(
        'ritual_ZNK22QQuickTextInputPrivate4copyEN10QClipboard4ModeE',
        mode.value,
    )

  @overload()
  @overload(QClipboard.Mode)
  def paste(self, mode: QClipboard.Mode = QClipboard.Mode.Clipboard) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::paste(QClipboard::Mode mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktextinputprivate.html#paste

    Parameters
    ----------

    mode : QClipboard.Mode
      Passed on as its number. May be left out, as in Qt: it is then
      QClipboard.Mode.Clipboard.
    """
    #  void QQuickTextInputPrivate::paste(QClipboard::Mode mode)
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate5pasteEN10QClipboard4ModeE',
        mode.value,
    )

  def commitPreedit(self) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::commitPreedit()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#commitPreedit
    """
    #  void QQuickTextInputPrivate::commitPreedit()
    self.uglySide.call('ritual_ZN22QQuickTextInputPrivate13commitPreeditEv')

  def cancelPreedit(self) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::cancelPreedit()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#cancelPreedit
    """
    #  void QQuickTextInputPrivate::cancelPreedit()
    self.uglySide.call('ritual_ZN22QQuickTextInputPrivate13cancelPreeditEv')

  @overload(int)
  @overload(int, bool)
  def moveCursor(self, pos: int, mark: bool = False) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::moveCursor(int pos, bool mark)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#moveCursor

    Parameters
    ----------

    pos : int
      Passed on as it is.

    mark : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickTextInputPrivate::moveCursor(int pos, bool mark)
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate10moveCursorEib', pos, mark,
    )

  @overload(bool, int)
  def cursorForward(self, mark: bool, steps: int) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::cursorForward(bool mark, int
    steps)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#cursorForward

    Parameters
    ----------

    mark : bool
      Passed on as it is.

    steps : int
      Passed on as it is.
    """
    #  void QQuickTextInputPrivate::cursorForward(bool mark, int steps)
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate13cursorForwardEbi', mark, steps,
    )

  @overload(bool)
  def cursorWordForward(self, mark: bool) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::cursorWordForward(bool mark)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#cursorWordForward

    Parameters
    ----------

    mark : bool
      Passed on as it is.
    """
    #  void QQuickTextInputPrivate::cursorWordForward(bool mark)
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate17cursorWordForwardEb', mark,
    )

  @overload(bool)
  def cursorWordBackward(self, mark: bool) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::cursorWordBackward(bool mark)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#cursorWordBackward

    Parameters
    ----------

    mark : bool
      Passed on as it is.
    """
    #  void QQuickTextInputPrivate::cursorWordBackward(bool mark)
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate18cursorWordBackwardEb', mark,
    )

  @overload(bool)
  def home(self, mark: bool) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::home(bool mark)'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktextinputprivate.html#home

    Parameters
    ----------

    mark : bool
      Passed on as it is.
    """
    #  void QQuickTextInputPrivate::home(bool mark)
    self.uglySide.call('ritual_ZN22QQuickTextInputPrivate4homeEb', mark)

  def backspace(self) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::backspace()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#backspace
    """
    #  void QQuickTextInputPrivate::backspace()
    self.uglySide.call('ritual_ZN22QQuickTextInputPrivate9backspaceEv')

  def del_(self) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::del()'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktextinputprivate.html#del
    """
    #  void QQuickTextInputPrivate::del()
    self.uglySide.call('ritual_ZN22QQuickTextInputPrivate3delEv')

  def deselect(self) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::deselect()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#deselect
    """
    #  void QQuickTextInputPrivate::deselect()
    self.uglySide.call('ritual_ZN22QQuickTextInputPrivate8deselectEv')

  def selectAll(self) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::selectAll()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#selectAll
    """
    #  void QQuickTextInputPrivate::selectAll()
    self.uglySide.call('ritual_ZN22QQuickTextInputPrivate9selectAllEv')

  @overload(str)
  def insert(self, newText: str) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::insert(const QString &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktextinputprivate.html#insert

    Parameters
    ----------

    newText : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQuickTextInputPrivate::insert(const QString &a0)
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate6insertERK7QString', newText,
    )

  def clear(self) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktextinputprivate.html#clear
    """
    #  void QQuickTextInputPrivate::clear()
    self.uglySide.call('ritual_ZN22QQuickTextInputPrivate5clearEv')

  @overload(int)
  def selectWordAtPos(self, cursor: int) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::selectWordAtPos(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#selectWordAtPos

    Parameters
    ----------

    cursor : int
      Passed on as it is.
    """
    #  void QQuickTextInputPrivate::selectWordAtPos(int a0)
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate15selectWordAtPosEi', cursor,
    )

  def fixup(self) -> bool:
    """
    Calls Qt's 'bool QQuickTextInputPrivate::fixup()'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktextinputprivate.html#fixup
    """
    #  bool QQuickTextInputPrivate::fixup()
    return self.uglySide.call('ritual_ZN22QQuickTextInputPrivate5fixupEv')

  @overload(bool)
  def updatePasswordEchoEditing(self, editing: bool) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::updatePasswordEchoEditing(bool
    editing)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html

    Parameters
    ----------

    editing : bool
      Passed on as it is.
    """
    #  void QQuickTextInputPrivate::updatePasswordEchoEditing(bool editing)
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate25updatePasswordEchoEditingEb',
        editing,
    )

  def cancelPasswordEchoTimer(self) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::cancelPasswordEchoTimer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html
    """
    #  void QQuickTextInputPrivate::cancelPasswordEchoTimer()
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate23cancelPasswordEchoTimerEv',
    )

  @overload(QInputMethodEvent)
  @overload(NoneType)
  def processInputMethodEvent(
      self,
      event: Optional[QInputMethodEvent],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickTextInputPrivate::processInputMethodEvent(QInputMethodEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html

    Parameters
    ----------

    event : Optional[QInputMethodEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickTextInputPrivate::processInputMethodEvent(QInputMethodEvent
    #      *event)
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate23processInputMethodEventEP17QInp'
        'utMethodEvent',
        self._addressOf(event),
    )

  @overload(QKeyEvent)
  @overload(NoneType)
  def processKeyEvent(self, ev: Optional[QKeyEvent]) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::processKeyEvent(QKeyEvent *ev)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#processKeyEvent

    Parameters
    ----------

    ev : Optional[QKeyEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickTextInputPrivate::processKeyEvent(QKeyEvent *ev)
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate15processKeyEventEP9QKeyEvent',
        self._addressOf(ev),
    )

  def updateCursorBlinking(self) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::updateCursorBlinking()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#updateCursorBlinking
    """
    #  void QQuickTextInputPrivate::updateCursorBlinking()
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate20updateCursorBlinkingEv',
    )

  def updateLayout(self) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::updateLayout()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#updateLayout
    """
    #  void QQuickTextInputPrivate::updateLayout()
    self.uglySide.call('ritual_ZN22QQuickTextInputPrivate12updateLayoutEv')

  def updateBaselineOffset(self) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::updateBaselineOffset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#updateBaselineOffset
    """
    #  void QQuickTextInputPrivate::updateBaselineOffset()
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate20updateBaselineOffsetEv',
    )

  def removeSelectedText(self) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::removeSelectedText()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#removeSelectedText
    """
    #  void QQuickTextInputPrivate::removeSelectedText()
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate18removeSelectedTextEv',
    )

  @overload(str)
  @overload(str, int)
  @overload(str, int, bool)
  def internalSetText(
      self,
      txt: str,
      pos: int = -1,
      edited: bool = True,
  ) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::internalSetText(const QString
    &txt, int pos, bool edited)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#internalSetText

    Parameters
    ----------

    txt : str
      Passed on as it is: a QString is made of it for the call.

    pos : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    edited : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QQuickTextInputPrivate::internalSetText(const QString &txt, int
    #      pos, bool edited)
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate15internalSetTextERK7QStringib',
        txt, pos, edited,
    )

  @overload()
  @overload(bool)
  def updateDisplayText(self, forceUpdate: bool = False) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::updateDisplayText(bool
    forceUpdate)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#updateDisplayText

    Parameters
    ----------

    forceUpdate : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickTextInputPrivate::updateDisplayText(bool forceUpdate)
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate17updateDisplayTextEb',
        forceUpdate,
    )

  @overload(str)
  def internalInsert(self, s: str) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::internalInsert(const QString
    &s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#internalInsert

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQuickTextInputPrivate::internalInsert(const QString &s)
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate14internalInsertERK7QString', s,
    )

  @overload()
  @overload(bool)
  def internalDelete(self, wasBackspace: bool = False) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::internalDelete(bool
    wasBackspace)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#internalDelete

    Parameters
    ----------

    wasBackspace : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickTextInputPrivate::internalDelete(bool wasBackspace)
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate14internalDeleteEb', wasBackspace,
    )

  def internalDeselect(self) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::internalDeselect()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#internalDeselect
    """
    #  void QQuickTextInputPrivate::internalDeselect()
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate16internalDeselectEv',
    )

  @overload()
  @overload(int)
  def internalUndo(self, until: int = -1) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::internalUndo(int until)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#internalUndo

    Parameters
    ----------

    until : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  void QQuickTextInputPrivate::internalUndo(int until)
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate12internalUndoEi', until,
    )

  def internalRedo(self) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::internalRedo()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#internalRedo
    """
    #  void QQuickTextInputPrivate::internalRedo()
    self.uglySide.call('ritual_ZN22QQuickTextInputPrivate12internalRedoEv')

  def emitUndoRedoChanged(self) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::emitUndoRedoChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#emitUndoRedoChanged
    """
    #  void QQuickTextInputPrivate::emitUndoRedoChanged()
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate19emitUndoRedoChangedEv',
    )

  def emitCursorPositionChanged(self) -> bool:
    """
    Calls Qt's 'bool QQuickTextInputPrivate::emitCursorPositionChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html
    """
    #  bool QQuickTextInputPrivate::emitCursorPositionChanged()
    return self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate25emitCursorPositionChangedEv',
    )

  @overload()
  @overload(int)
  @overload(int, bool)
  @overload(int, bool, bool)
  def finishChange(
      self,
      validateFromState: int = -1,
      update: bool = False,
      edited: bool = True,
  ) -> bool:
    """
    Calls Qt's 'bool QQuickTextInputPrivate::finishChange(int
    validateFromState, bool update, bool edited)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#finishChange

    Parameters
    ----------

    validateFromState : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    update : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    edited : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  bool QQuickTextInputPrivate::finishChange(int validateFromState, bool
    #      update, bool edited)
    return self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate12finishChangeEibb',
        validateFromState, update, edited,
    )

  @overload(Command)
  def addCommand(self, cmd: Command) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::addCommand(const Command &cmd)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#addCommand

    Parameters
    ----------

    cmd : Command
      Passed on as a value: Qt reads the C++ QQuickTextInputPrivate::Command,
      which stays Python's own.
    """
    #  void QQuickTextInputPrivate::addCommand(const Command &cmd)
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate10addCommandERKNS_7CommandE',
        self._valueOf(cmd),
    )

  def separate(self) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::separate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#separate
    """
    #  void QQuickTextInputPrivate::separate()
    self.uglySide.call('ritual_ZN22QQuickTextInputPrivate8separateEv')

  def separateSelection(self) -> bool:
    """
    Calls Qt's 'bool QQuickTextInputPrivate::separateSelection()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#separateSelection
    """
    #  bool QQuickTextInputPrivate::separateSelection()
    return self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate17separateSelectionEv',
    )

  def deleteStartOfWord(self) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::deleteStartOfWord()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#deleteStartOfWord
    """
    #  void QQuickTextInputPrivate::deleteStartOfWord()
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate17deleteStartOfWordEv',
    )

  def deleteEndOfWord(self) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::deleteEndOfWord()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#deleteEndOfWord
    """
    #  void QQuickTextInputPrivate::deleteEndOfWord()
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate15deleteEndOfWordEv',
    )

  def deleteEndOfLine(self) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::deleteEndOfLine()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#deleteEndOfLine
    """
    #  void QQuickTextInputPrivate::deleteEndOfLine()
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate15deleteEndOfLineEv',
    )

  @overload(str)
  def parseInputMask(self, maskFields: str) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::parseInputMask(const QString
    &maskFields)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#parseInputMask

    Parameters
    ----------

    maskFields : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQuickTextInputPrivate::parseInputMask(const QString &maskFields)
    self.uglySide.call(
        'ritual_ZN22QQuickTextInputPrivate14parseInputMaskERK7QString',
        maskFields,
    )

  def checkIsValid(self) -> None:
    """
    Calls Qt's 'void QQuickTextInputPrivate::checkIsValid()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextinputprivate.html#checkIsValid
    """
    #  void QQuickTextInputPrivate::checkIsValid()
    self.uglySide.call('ritual_ZN22QQuickTextInputPrivate12checkIsValidEv')

  @staticmethod
  def startCreatingCursor(*__, **_) -> Never:
    """
    Qt's 'void QQuickTextInputPrivate::startCreatingCursor()': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QQuickTextInputPrivate.startCreatingCursor' has no cute function "
        "yet. Qt's 'void QQuickTextInputPrivate::startCreatingCursor()': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")
