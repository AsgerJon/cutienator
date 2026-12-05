"""
QQuickTextEditPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquicktextedit_p_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickTextEditPrivate to be private: it declares the class in a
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
from ..QtGui import QAccessible
from . import QQuickImplicitSizeItemPrivate, QQuickTextEdit

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QDebug
  from ..QtGui import QContextMenuEvent, QFocusEvent
  from . import QQuickItem, QSGInternalTextNode
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QContextMenuEvent = WAIT['QContextMenuEvent']
  QFocusEvent = WAIT['QFocusEvent']
  QQuickItem = WAIT['QQuickItem']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickTextEditPrivate(QQuickImplicitSizeItemPrivate):
  """
  The cute side of Qt's QQuickTextEditPrivate: a plain Python object standing
  in front of one C++ QQuickTextEditPrivate.

  It is built on the cute 'QQuickImplicitSizeItemPrivate', as Qt's
  QQuickTextEditPrivate is built on Qt's QQuickImplicitSizeItemPrivate, and
  has everything that class has. Qt's QQuickTextEditPrivate is built on Qt's
  QAccessible::ActivationObserver as well, which is not reflected.

  What exists
  -----------

  Every function of Qt's QQuickTextEditPrivate that has a ritual and that
  Python can call so far, 28 names in all: 'q_func', 'get', 'init',
  'resetInputMethod', 'updateDefaultTextOption', 'onDocumentStatusChanged',
  'determineHorizontalAlignment', 'setHAlign', 'mirrorChange',
  'transformChanged', 'getImplicitWidth', 'textDirection',
  'isLinkHoveredConnected', 'updateMouseCursorShape',
  'setNativeCursorEnabled', 'handleContextMenuEvent', 'handleFocusEvent',
  'createTextNode', 'effectiveInputMethodHints',
  'accessibilityActiveChanged', 'accessibleRole', 'padding', 'setTopPadding',
  'setLeftPadding', 'setRightPadding', 'setBottomPadding',
  'isImplicitResizeEnabled', 'setImplicitResizeEnabled'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickTextEditPrivate that Python can read are attributes, 55 in all:
  'color', 'selectionColor', 'selectedTextColor', 'contentSize',
  'textMargin', 'xoff', 'yoff', 'text', 'baseUrl', 'sourceFont', 'font',
  'cursorComponent', 'cursorItem', 'document', 'control', 'quickDocument',
  'cursorSelection', 'textNodeMap', 'pixmapsInProgress',
  'lastSelectionStart', 'lastSelectionEnd', 'lineCount',
  'firstBlockInViewport', 'firstBlockPastViewport', 'renderedBlockCount',
  'renderedRegion', 'hAlign', 'vAlign', 'format', 'wrapMode', 'renderType',
  'contentDirection', 'mouseSelectionMode', 'inputMethodHints', 'updateType',
  'dirty', 'richText', 'cursorVisible', 'cursorPending', 'focusOnPress',
  'persistentSelection', 'requireImplicitWidth', 'selectByMouse', 'canPaste',
  'canPasteValid', 'hAlignImplicit', 'textCached', 'inLayout',
  'selectByKeyboard', 'selectByKeyboardSet', 'hadSelection', 'markdownText',
  'inResize', 'ownsDocument', 'containsUnscalableGlyphs'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickTextEdit *QQuickTextEditPrivate::q_func() const': takes
    in Python what 'QQuickTextEdit *QQuickTextEditPrivate::q_func()' takes.
  - Qt's 'QQuickTextEditPrivate::~QQuickTextEditPrivate()': the destructor:
    Python never removes a C++ QQuickTextEditPrivate.
  - Qt's 'void
    QQuickTextEditPrivate::addCurrentTextNodeToRoot(QQuickTextNodeEngine *a0,
    QSGTransformNode *a1, QSGInternalTextNode *a2, TextNodeIterator &a3, int
    startPos)': names 'QQuickTextEditPrivate::TextNodeIterator', which has no
    cute class yet.

  What has no ritual
  ------------------

  1 of the 33 functions Qt declares: 1 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QQuickTextEditPrivate is created at the first use, not by
    'QQuickTextEditPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickTextEditPrivate.
  - Each name of Qt's QQuickTextEditPrivate that has no cute function yet,
    'addCurrentTextNodeToRoot', 'relayoutDocument', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QQuickTextEditPrivate, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class UpdateType(CuteNum):
    """
    The enum 'QQuickTextEditPrivate::UpdateType' of Qt, with the 4 names Qt
    gives in it.
    """

    UpdateNone = Kee[int](0)
    UpdateOnlyPreprocess = Kee[int](1)
    UpdatePaintNode = Kee[int](2)
    UpdateAll = Kee[int](3)

  #  The classes Qt writes inside QQuickTextEditPrivate, each a class in here
  #  as in C++.

  class ExtraData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickTextEditPrivate::ExtraData: a plain Python
    object standing in front of one C++ QQuickTextEditPrivate::ExtraData.

    C++ hands a QQuickTextEditPrivate::ExtraData around as a copy, so every
    C++ QQuickTextEditPrivate::ExtraData behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QQuickTextEditPrivate::ExtraData yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuickTextEditPrivate::ExtraData that Python can read are attributes, 10
    in all: 'padding', 'topPadding', 'leftPadding', 'rightPadding',
    'bottomPadding', 'explicitTopPadding', 'explicitLeftPadding',
    'explicitRightPadding', 'explicitBottomPadding', 'implicitResize'; see
    the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickTextEditPrivate::ExtraData::~ExtraData()': the destructor:
      Python removes its C++ QQuickTextEditPrivate::ExtraData by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ QQuickTextEditPrivate::ExtraData is created at the first use,
      not by 'QQuickTextEditPrivate::ExtraData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickTextEditPrivate::ExtraData back gives a copy
      the ritual made for Python, in a new cute
      QQuickTextEditPrivate::ExtraData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickTextEditPrivate::ExtraData'

    #  Qt's '~QQuickTextEditPrivate::ExtraData()'. Naming it makes this a
    #  value class: Python owns every C++ QQuickTextEditPrivate::ExtraData
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN21QQuickTextEditPrivate9ExtraDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickTextEditPrivate::ExtraData, each read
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
      QQuickTextEditPrivate::ExtraData::padding'.
      """
      #  reads the data member qreal
      #      QQuickTextEditPrivate::ExtraData::padding
      return self.uglySide.call(
          'ritual_get_21QQuickTextEditPrivate9ExtraData7padding',
      )

    @topPadding.GET
    def _getTopPadding(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickTextEditPrivate::ExtraData::topPadding'.
      """
      #  reads the data member qreal
      #      QQuickTextEditPrivate::ExtraData::topPadding
      return self.uglySide.call(
          'ritual_get_21QQuickTextEditPrivate9ExtraData10topPadding',
      )

    @leftPadding.GET
    def _getLeftPadding(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickTextEditPrivate::ExtraData::leftPadding'.
      """
      #  reads the data member qreal
      #      QQuickTextEditPrivate::ExtraData::leftPadding
      return self.uglySide.call(
          'ritual_get_21QQuickTextEditPrivate9ExtraData11leftPadding',
      )

    @rightPadding.GET
    def _getRightPadding(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickTextEditPrivate::ExtraData::rightPadding'.
      """
      #  reads the data member qreal
      #      QQuickTextEditPrivate::ExtraData::rightPadding
      return self.uglySide.call(
          'ritual_get_21QQuickTextEditPrivate9ExtraData12rightPadding',
      )

    @bottomPadding.GET
    def _getBottomPadding(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickTextEditPrivate::ExtraData::bottomPadding'.
      """
      #  reads the data member qreal
      #      QQuickTextEditPrivate::ExtraData::bottomPadding
      return self.uglySide.call(
          'ritual_get_21QQuickTextEditPrivate9ExtraData13bottomPadding',
      )

    @explicitTopPadding.GET
    def _getExplicitTopPadding(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickTextEditPrivate::ExtraData::explicitTopPadding'.
      """
      #  reads the data member bool
      #      QQuickTextEditPrivate::ExtraData::explicitTopPadding
      return self.uglySide.call(
          'ritual_get_21QQuickTextEditPrivate9ExtraData18explicitTopPadding',
      )

    @explicitLeftPadding.GET
    def _getExplicitLeftPadding(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickTextEditPrivate::ExtraData::explicitLeftPadding'.
      """
      #  reads the data member bool
      #      QQuickTextEditPrivate::ExtraData::explicitLeftPadding
      return self.uglySide.call(
          'ritual_get_21QQuickTextEditPrivate9ExtraData19explicitLeftPaddin'
          'g',
      )

    @explicitRightPadding.GET
    def _getExplicitRightPadding(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickTextEditPrivate::ExtraData::explicitRightPadding'.
      """
      #  reads the data member bool
      #      QQuickTextEditPrivate::ExtraData::explicitRightPadding
      return self.uglySide.call(
          'ritual_get_21QQuickTextEditPrivate9ExtraData20explicitRightPaddi'
          'ng',
      )

    @explicitBottomPadding.GET
    def _getExplicitBottomPadding(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickTextEditPrivate::ExtraData::explicitBottomPadding'.
      """
      #  reads the data member bool
      #      QQuickTextEditPrivate::ExtraData::explicitBottomPadding
      return self.uglySide.call(
          'ritual_get_21QQuickTextEditPrivate9ExtraData21explicitBottomPadd'
          'ing',
      )

    @implicitResize.GET
    def _getImplicitResize(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQuickTextEditPrivate::ExtraData::implicitResize'.
      """
      #  reads the data member bool
      #      QQuickTextEditPrivate::ExtraData::implicitResize
      return self.uglySide.call(
          'ritual_get_21QQuickTextEditPrivate9ExtraData14implicitResize',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @padding.SET
    def _setPadding(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickTextEditPrivate::ExtraData::padding'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('padding', value, int, float)
      #  writes the data member qreal
      #      QQuickTextEditPrivate::ExtraData::padding
      self.uglySide.call(
          'ritual_set_21QQuickTextEditPrivate9ExtraData7padding', value,
      )

    @topPadding.SET
    def _setTopPadding(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickTextEditPrivate::ExtraData::topPadding'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('topPadding', value, int, float)
      #  writes the data member qreal
      #      QQuickTextEditPrivate::ExtraData::topPadding
      self.uglySide.call(
          'ritual_set_21QQuickTextEditPrivate9ExtraData10topPadding', value,
      )

    @leftPadding.SET
    def _setLeftPadding(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickTextEditPrivate::ExtraData::leftPadding'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('leftPadding', value, int, float)
      #  writes the data member qreal
      #      QQuickTextEditPrivate::ExtraData::leftPadding
      self.uglySide.call(
          'ritual_set_21QQuickTextEditPrivate9ExtraData11leftPadding', value,
      )

    @rightPadding.SET
    def _setRightPadding(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickTextEditPrivate::ExtraData::rightPadding'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('rightPadding', value, int, float)
      #  writes the data member qreal
      #      QQuickTextEditPrivate::ExtraData::rightPadding
      self.uglySide.call(
          'ritual_set_21QQuickTextEditPrivate9ExtraData12rightPadding',
          value,
      )

    @bottomPadding.SET
    def _setBottomPadding(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickTextEditPrivate::ExtraData::bottomPadding'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('bottomPadding', value, int, float)
      #  writes the data member qreal
      #      QQuickTextEditPrivate::ExtraData::bottomPadding
      self.uglySide.call(
          'ritual_set_21QQuickTextEditPrivate9ExtraData13bottomPadding',
          value,
      )

    @explicitTopPadding.SET
    def _setExplicitTopPadding(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickTextEditPrivate::ExtraData::explicitTopPadding'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('explicitTopPadding', value, bool)
      #  writes the data member bool
      #      QQuickTextEditPrivate::ExtraData::explicitTopPadding
      self.uglySide.call(
          'ritual_set_21QQuickTextEditPrivate9ExtraData18explicitTopPadding',
          value,
      )

    @explicitLeftPadding.SET
    def _setExplicitLeftPadding(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickTextEditPrivate::ExtraData::explicitLeftPadding'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('explicitLeftPadding', value, bool)
      #  writes the data member bool
      #      QQuickTextEditPrivate::ExtraData::explicitLeftPadding
      self.uglySide.call(
          'ritual_set_21QQuickTextEditPrivate9ExtraData19explicitLeftPaddin'
          'g',
          value,
      )

    @explicitRightPadding.SET
    def _setExplicitRightPadding(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickTextEditPrivate::ExtraData::explicitRightPadding'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('explicitRightPadding', value, bool)
      #  writes the data member bool
      #      QQuickTextEditPrivate::ExtraData::explicitRightPadding
      self.uglySide.call(
          'ritual_set_21QQuickTextEditPrivate9ExtraData20explicitRightPaddi'
          'ng',
          value,
      )

    @explicitBottomPadding.SET
    def _setExplicitBottomPadding(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickTextEditPrivate::ExtraData::explicitBottomPadding'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('explicitBottomPadding', value, bool)
      #  writes the data member bool
      #      QQuickTextEditPrivate::ExtraData::explicitBottomPadding
      self.uglySide.call(
          'ritual_set_21QQuickTextEditPrivate9ExtraData21explicitBottomPadd'
          'ing',
          value,
      )

    @implicitResize.SET
    def _setImplicitResize(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQuickTextEditPrivate::ExtraData::implicitResize'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('implicitResize', value, bool)
      #  writes the data member bool
      #      QQuickTextEditPrivate::ExtraData::implicitResize
      self.uglySide.call(
          'ritual_set_21QQuickTextEditPrivate9ExtraData14implicitResize',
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
      Gives a new QQuickTextEditPrivate::ExtraData made by Qt's copy
      constructor: a C++ QQuickTextEditPrivate::ExtraData of its own, which
      Python owns, holding what this one holds.
      """
      return QQuickTextEditPrivate.ExtraData(self)

    def __deepcopy__(self, memo: dict) -> ExtraData:
      """As '__copy__': C++ copies a QQuickTextEditPrivate::ExtraData whole."""
      return QQuickTextEditPrivate.ExtraData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickTextEditPrivate::ExtraData::ExtraData()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquicktexteditprivate-extradata.html#ExtraData
      """
      #  QQuickTextEditPrivate::ExtraData::ExtraData()
      self._noteCreation(
          QQuickTextEditPrivate.ExtraData, lambda: Rituals.callFrom(
              'QtQuick', 'ritual_ZN21QQuickTextEditPrivate9ExtraDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQuickTextEditPrivate.ExtraData) -> None:
      """
      Notes what was given, for Qt's
      'QQuickTextEditPrivate::ExtraData::ExtraData(const
      QQuickTextEditPrivate::ExtraData &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquicktexteditprivate-extradata.html#ExtraData

      Parameters
      ----------

      other : QQuickTextEditPrivate.ExtraData
        Passed on as a value: Qt reads the C++
        QQuickTextEditPrivate::ExtraData, which stays Python's own.
      """
      #  QQuickTextEditPrivate::ExtraData::ExtraData(const
      #      QQuickTextEditPrivate::ExtraData &other)
      self._noteCreation(
          QQuickTextEditPrivate.ExtraData, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN21QQuickTextEditPrivate9ExtraDataC1ERKS0_',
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

  class Node(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickTextEditPrivate::Node: a plain Python object
    standing in front of one C++ QQuickTextEditPrivate::Node.

    C++ hands a QQuickTextEditPrivate::Node around as a copy, so every C++
    QQuickTextEditPrivate::Node behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QQuickTextEditPrivate::Node that has a ritual and
    that Python can call so far, 6 names in all: 'textNode', 'moveStartPos',
    'startPos', 'setDirty', 'dirty', '__rlshift__'. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuickTextEditPrivate::Node that Python can read are attributes, 3 in
    all: 'm_node', 'm_startPos', 'm_dirty'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickTextEditPrivate::Node::~Node()': the destructor: Python
      removes its C++ QQuickTextEditPrivate::Node by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QQuickTextEditPrivate::Node is created at the first use, not by
      'QQuickTextEditPrivate::Node(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickTextEditPrivate::Node back gives a copy the
      ritual made for Python, in a new cute QQuickTextEditPrivate::Node.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QDebug = WAIT['QDebug']
      QSGInternalTextNode = WAIT['QSGInternalTextNode']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickTextEditPrivate::Node'

    #  Qt's '~QQuickTextEditPrivate::Node()'. Naming it makes this a value
    #  class: Python owns every C++ QQuickTextEditPrivate::Node behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN21QQuickTextEditPrivate4NodeD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickTextEditPrivate::Node, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    m_node = Field()
    m_startPos = Field()
    m_dirty = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_node.GET
    def _getM_node(self) -> Optional[QSGInternalTextNode]:
      """
      Reads Qt's data member 'QSGInternalTextNode *
      QQuickTextEditPrivate::Node::m_node'.
      """
      #  reads the data member QSGInternalTextNode *
      #      QQuickTextEditPrivate::Node::m_node
      address = self.uglySide.call(
          'ritual_get_21QQuickTextEditPrivate4Node6m_node',
      )
      from . import QSGInternalTextNode
      return QSGInternalTextNode._cuteAt(address)

    @m_startPos.GET
    def _getM_startPos(self) -> int:
      """
      Reads Qt's data member 'int QQuickTextEditPrivate::Node::m_startPos'.
      """
      #  reads the data member int QQuickTextEditPrivate::Node::m_startPos
      return self.uglySide.call(
          'ritual_get_21QQuickTextEditPrivate4Node10m_startPos',
      )

    @m_dirty.GET
    def _getM_dirty(self) -> bool:
      """
      Reads Qt's data member 'bool QQuickTextEditPrivate::Node::m_dirty'.
      """
      #  reads the data member bool QQuickTextEditPrivate::Node::m_dirty
      return self.uglySide.call(
          'ritual_get_21QQuickTextEditPrivate4Node7m_dirty',
      )

    def textNode(self) -> Optional[QSGInternalTextNode]:
      """
      Calls Qt's 'QSGInternalTextNode
      *QQuickTextEditPrivate::Node::textNode() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquicktexteditprivate-node.html#textNode

      Returns
      -------

      Optional[QSGInternalTextNode]
        The cute object standing for what Qt gave back. None when Qt gave
        back no object.
      """
      #  QSGInternalTextNode *QQuickTextEditPrivate::Node::textNode() const
      address = self.uglySide.call(
          'ritual_ZNK21QQuickTextEditPrivate4Node8textNodeEv',
      )
      from . import QSGInternalTextNode
      return QSGInternalTextNode._cuteAt(address)

    def startPos(self) -> int:
      """
      Calls Qt's 'int QQuickTextEditPrivate::Node::startPos() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquicktexteditprivate-node.html#startPos
      """
      #  int QQuickTextEditPrivate::Node::startPos() const
      return self.uglySide.call(
          'ritual_ZNK21QQuickTextEditPrivate4Node8startPosEv',
      )

    def dirty(self) -> bool:
      """
      Calls Qt's 'bool QQuickTextEditPrivate::Node::dirty() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquicktexteditprivate-node.html#dirty
      """
      #  bool QQuickTextEditPrivate::Node::dirty() const
      return self.uglySide.call(
          'ritual_ZNK21QQuickTextEditPrivate4Node5dirtyEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_node.SET
    def _setM_node(self, value: QSGInternalTextNode) -> None:
      """
      Writes Qt's data member 'QSGInternalTextNode *
      QQuickTextEditPrivate::Node::m_node'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QSGInternalTextNode
      if not isinstance(value, (QSGInternalTextNode, NoneType)):
        raise TypeException('m_node', value, QSGInternalTextNode, NoneType)
      #  writes the data member QSGInternalTextNode *
      #      QQuickTextEditPrivate::Node::m_node
      self.uglySide.call(
          'ritual_set_21QQuickTextEditPrivate4Node6m_node',
          self._addressOf(value),
      )

    @m_startPos.SET
    def _setM_startPos(self, value: int) -> None:
      """
      Writes Qt's data member 'int QQuickTextEditPrivate::Node::m_startPos'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('m_startPos', value, int)
      #  writes the data member int QQuickTextEditPrivate::Node::m_startPos
      self.uglySide.call(
          'ritual_set_21QQuickTextEditPrivate4Node10m_startPos', value,
      )

    @m_dirty.SET
    def _setM_dirty(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool QQuickTextEditPrivate::Node::m_dirty'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('m_dirty', value, bool)
      #  writes the data member bool QQuickTextEditPrivate::Node::m_dirty
      self.uglySide.call(
          'ritual_set_21QQuickTextEditPrivate4Node7m_dirty', value,
      )

    def setDirty(self) -> None:
      """
      Calls Qt's 'void QQuickTextEditPrivate::Node::setDirty()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquicktexteditprivate-node.html#setDirty
      """
      #  void QQuickTextEditPrivate::Node::setDirty()
      self.uglySide.call('ritual_ZN21QQuickTextEditPrivate4Node8setDirtyEv')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Node:
      """
      Gives a new QQuickTextEditPrivate::Node made by Qt's copy constructor:
      a C++ QQuickTextEditPrivate::Node of its own, which Python owns,
      holding what this one holds.
      """
      return QQuickTextEditPrivate.Node(self)

    def __deepcopy__(self, memo: dict) -> Node:
      """As '__copy__': C++ copies a QQuickTextEditPrivate::Node whole."""
      return QQuickTextEditPrivate.Node(self)

    @overload(QDebug)
    def __rlshift__(self, a0: QDebug) -> QDebug:
      """
      Calls Qt's 'QDebug operator<<(QDebug a0, const Node &a1)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquicktexteditprivate-node.html#operator<<

      Parameters
      ----------

      a0 : QDebug
        Passed on as a value: Qt reads the C++ QDebug, which stays Python's
        own.

      Returns
      -------

      QDebug
        A new cute QDebug around the copy Qt gave back. Python owns it.
      """
      #  QDebug operator<<(QDebug a0, const Node &a1)
      address = Rituals.callFrom(
          'QtQuick', 'ritual_Zls6QDebugRKN21QQuickTextEditPrivate4NodeE',
          CuteMixin._valueOf(a0), CuteMixin._valueOf(self),
      )
      from ..QtCore import QDebug
      return QDebug._cuteOwning(address)

    @overload.fallback
    def __rlshift__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(int)
    @overload(int, QSGInternalTextNode)
    @overload(int, NoneType)
    def __init__(
        self,
        startPos: int,
        node: Optional[QSGInternalTextNode] = None,
    ) -> None:
      """
      Notes what was given, for Qt's 'QQuickTextEditPrivate::Node::Node(int
      startPos, QSGInternalTextNode *node)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquicktexteditprivate-node.html#Node

      Parameters
      ----------

      startPos : int
        Passed on as it is.

      node : Optional[QSGInternalTextNode]
        Passed on as the address of its C++ object. None is passed on as no
        object. May be left out, as in Qt: it is then None.
      """
      #  QQuickTextEditPrivate::Node::Node(int startPos, QSGInternalTextNode
      #      *node)
      self._noteCreation(
          QQuickTextEditPrivate.Node, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN21QQuickTextEditPrivate4NodeC1EiP19QSGInternalTextN'
              'ode',
              startPos, self._addressOf(node),
          ))

    @overload(THIS)
    def __init__(self, other: QQuickTextEditPrivate.Node) -> None:
      """
      Notes what was given, for Qt's 'QQuickTextEditPrivate::Node::Node(const
      QQuickTextEditPrivate::Node &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquicktexteditprivate-node.html#Node

      Parameters
      ----------

      other : QQuickTextEditPrivate.Node
        Passed on as a value: Qt reads the C++ QQuickTextEditPrivate::Node,
        which stays Python's own.
      """
      #  QQuickTextEditPrivate::Node::Node(const QQuickTextEditPrivate::Node
      #      &other)
      self._noteCreation(
          QQuickTextEditPrivate.Node, lambda: Rituals.callFrom(
              'QtQuick', 'ritual_ZN21QQuickTextEditPrivate4NodeC1ERKS0_',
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

    @overload(int)
    def moveStartPos(self, delta: int) -> None:
      """
      Calls Qt's 'void QQuickTextEditPrivate::Node::moveStartPos(int delta)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquicktexteditprivate-node.html#moveStartPos

      Parameters
      ----------

      delta : int
        Passed on as it is.
      """
      #  void QQuickTextEditPrivate::Node::moveStartPos(int delta)
      self.uglySide.call(
          'ritual_ZN21QQuickTextEditPrivate4Node12moveStartPosEi', delta,
      )

  #  Qt's 'QList<QQuickTextEditPrivate::Node>': the list of
  #  QQuickTextEditPrivate::Node, which 'QList[Node]' gives. It is made here,
  #  so that there is one as soon as there can be a
  #  QQuickTextEditPrivate::Node.
  QList.createSpecialization(
      Node, 'value',
      make='ritual_list_make_QQuickTextEditPrivate__Node',
      add='ritual_list_add_QQuickTextEditPrivate__Node',
      size='ritual_list_size_QQuickTextEditPrivate__Node',
      at='ritual_list_at_QQuickTextEditPrivate__Node',
      drop='ritual_list_drop_QQuickTextEditPrivate__Node',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickTextEdit)
  @overload(NoneType)
  def get(item: Optional[QQuickTextEdit]) -> Optional[QQuickTextEditPrivate]:
    """
    Calls Qt's 'QQuickTextEditPrivate
    *QQuickTextEditPrivate::get(QQuickTextEdit *item)'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktexteditprivate.html#get

    Parameters
    ----------

    item : Optional[QQuickTextEdit]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickTextEditPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickTextEditPrivate *QQuickTextEditPrivate::get(QQuickTextEdit
    #      *item)
    address = Rituals.callFrom(
        'QtQuick', 'ritual_ZN21QQuickTextEditPrivate3getEP14QQuickTextEdit',
        CuteMixin._addressOf(item),
    )
    return QQuickTextEditPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickTextEditPrivate'

  #  A C++ QQuickTextEditPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickTextEditPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickTextEditPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  color = Field()
  selectionColor = Field()
  selectedTextColor = Field()
  contentSize = Field()
  textMargin = Field()
  xoff = Field()
  yoff = Field()
  text = Field()
  baseUrl = Field()
  sourceFont = Field()
  font = Field()
  cursorComponent = Field()
  cursorItem = Field()
  document = Field()
  control = Field()
  quickDocument = Field()
  cursorSelection = Field()
  textNodeMap = Field()
  pixmapsInProgress = Field()
  lastSelectionStart = Field()
  lastSelectionEnd = Field()
  lineCount = Field()
  firstBlockInViewport = Field()
  firstBlockPastViewport = Field()
  renderedBlockCount = Field()
  renderedRegion = Field()
  hAlign = Field()
  vAlign = Field()
  format = Field()
  wrapMode = Field()
  renderType = Field()
  contentDirection = Field()
  mouseSelectionMode = Field()
  inputMethodHints = Field()
  updateType = Field()
  dirty = Field()
  richText = Field()
  cursorVisible = Field()
  cursorPending = Field()
  focusOnPress = Field()
  persistentSelection = Field()
  requireImplicitWidth = Field()
  selectByMouse = Field()
  canPaste = Field()
  canPasteValid = Field()
  hAlignImplicit = Field()
  textCached = Field()
  inLayout = Field()
  selectByKeyboard = Field()
  selectByKeyboardSet = Field()
  hadSelection = Field()
  markdownText = Field()
  inResize = Field()
  ownsDocument = Field()
  containsUnscalableGlyphs = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @color.GET
  def _getColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QQuickTextEditPrivate::color' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickTextEditPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QColor QQuickTextEditPrivate::color
    address = self.uglySide.call('ritual_get_21QQuickTextEditPrivate5color')
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @selectionColor.GET
  def _getSelectionColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QQuickTextEditPrivate::selectionColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickTextEditPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QColor QQuickTextEditPrivate::selectionColor
    address = self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate14selectionColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @selectedTextColor.GET
  def _getSelectedTextColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QQuickTextEditPrivate::selectedTextColor'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickTextEditPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QColor QQuickTextEditPrivate::selectedTextColor
    address = self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate17selectedTextColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @contentSize.GET
  def _getContentSize(self) -> QSizeF:
    """
    Reads Qt's data member 'QSizeF QQuickTextEditPrivate::contentSize' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickTextEditPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSizeF QQuickTextEditPrivate::contentSize
    address = self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate11contentSize',
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteInside(address, self)

  @textMargin.GET
  def _getTextMargin(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickTextEditPrivate::textMargin'.
    """
    #  reads the data member qreal QQuickTextEditPrivate::textMargin
    return self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate10textMargin',
    )

  @xoff.GET
  def _getXoff(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickTextEditPrivate::xoff'.
    """
    #  reads the data member qreal QQuickTextEditPrivate::xoff
    return self.uglySide.call('ritual_get_21QQuickTextEditPrivate4xoff')

  @yoff.GET
  def _getYoff(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickTextEditPrivate::yoff'.
    """
    #  reads the data member qreal QQuickTextEditPrivate::yoff
    return self.uglySide.call('ritual_get_21QQuickTextEditPrivate4yoff')

  @text.GET
  def _getText(self) -> str:
    """
    Reads Qt's data member 'QString QQuickTextEditPrivate::text'.
    """
    #  reads the data member QString QQuickTextEditPrivate::text
    return self.uglySide.call('ritual_get_21QQuickTextEditPrivate4text')

  @baseUrl.GET
  def _getBaseUrl(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QQuickTextEditPrivate::baseUrl' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickTextEditPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QUrl QQuickTextEditPrivate::baseUrl
    address = self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate7baseUrl',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @sourceFont.GET
  def _getSourceFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QQuickTextEditPrivate::sourceFont' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickTextEditPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QFont QQuickTextEditPrivate::sourceFont
    address = self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate10sourceFont',
    )
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @font.GET
  def _getFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QQuickTextEditPrivate::font' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QQuickTextEditPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QFont QQuickTextEditPrivate::font
    address = self.uglySide.call('ritual_get_21QQuickTextEditPrivate4font')
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @cursorComponent.GET
  def _getCursorComponent(self) -> Optional[QQmlComponent]:
    """
    Reads Qt's data member 'QQmlComponent *
    QQuickTextEditPrivate::cursorComponent'.
    """
    #  reads the data member QQmlComponent *
    #      QQuickTextEditPrivate::cursorComponent
    address = self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate15cursorComponent',
    )
    from ..QtQml import QQmlComponent
    return QQmlComponent._cuteAt(address)

  @cursorItem.GET
  def _getCursorItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem * QQuickTextEditPrivate::cursorItem'.
    """
    #  reads the data member QQuickItem * QQuickTextEditPrivate::cursorItem
    address = self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate10cursorItem',
    )
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  @document.GET
  def _getDocument(self) -> Optional[QTextDocument]:
    """
    Reads Qt's data member 'QTextDocument * QQuickTextEditPrivate::document'.
    """
    #  reads the data member QTextDocument * QQuickTextEditPrivate::document
    address = self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate8document',
    )
    from ..QtGui import QTextDocument
    return QTextDocument._cuteAt(address)

  @control.GET
  def _getControl(self) -> Optional[QQuickTextControl]:
    """
    Reads Qt's data member 'QQuickTextControl *
    QQuickTextEditPrivate::control'.
    """
    #  reads the data member QQuickTextControl *
    #      QQuickTextEditPrivate::control
    address = self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate7control',
    )
    from . import QQuickTextControl
    return QQuickTextControl._cuteAt(address)

  @quickDocument.GET
  def _getQuickDocument(self) -> Optional[QQuickTextDocument]:
    """
    Reads Qt's data member 'QQuickTextDocument *
    QQuickTextEditPrivate::quickDocument'.
    """
    #  reads the data member QQuickTextDocument *
    #      QQuickTextEditPrivate::quickDocument
    address = self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate13quickDocument',
    )
    from . import QQuickTextDocument
    return QQuickTextDocument._cuteAt(address)

  @cursorSelection.GET
  def _getCursorSelection(self) -> Optional[QQuickTextSelection]:
    """
    Reads Qt's data member 'QQuickTextSelection *
    QQuickTextEditPrivate::cursorSelection'.
    """
    #  reads the data member QQuickTextSelection *
    #      QQuickTextEditPrivate::cursorSelection
    address = self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate15cursorSelection',
    )
    from . import QQuickTextSelection
    return QQuickTextSelection._cuteAt(address)

  @textNodeMap.GET
  def _getTextNodeMap(self) -> QList[Node]:
    """
    Reads Qt's data member 'QList<QQuickTextEditPrivate::Node>
    QQuickTextEditPrivate::textNodeMap' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickTextEditPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<Node> QQuickTextEditPrivate::textNodeMap
    address = self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate11textNodeMap',
    )
    return QList[QQuickTextEditPrivate.Node]._cuteInside(address, self)

  @pixmapsInProgress.GET
  def _getPixmapsInProgress(self) -> QList[QQuickPixmap]:
    """
    Reads Qt's data member 'QList<QQuickPixmap *>
    QQuickTextEditPrivate::pixmapsInProgress' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickTextEditPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuickPixmap *>
    #      QQuickTextEditPrivate::pixmapsInProgress
    address = self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate17pixmapsInProgress',
    )
    from . import QQuickPixmap
    return QList[QQuickPixmap]._cuteInside(address, self)

  @lastSelectionStart.GET
  def _getLastSelectionStart(self) -> int:
    """
    Reads Qt's data member 'int QQuickTextEditPrivate::lastSelectionStart'.
    """
    #  reads the data member int QQuickTextEditPrivate::lastSelectionStart
    return self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate18lastSelectionStart',
    )

  @lastSelectionEnd.GET
  def _getLastSelectionEnd(self) -> int:
    """
    Reads Qt's data member 'int QQuickTextEditPrivate::lastSelectionEnd'.
    """
    #  reads the data member int QQuickTextEditPrivate::lastSelectionEnd
    return self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate16lastSelectionEnd',
    )

  @lineCount.GET
  def _getLineCount(self) -> int:
    """
    Reads Qt's data member 'int QQuickTextEditPrivate::lineCount'.
    """
    #  reads the data member int QQuickTextEditPrivate::lineCount
    return self.uglySide.call('ritual_get_21QQuickTextEditPrivate9lineCount')

  @firstBlockInViewport.GET
  def _getFirstBlockInViewport(self) -> int:
    """
    Reads Qt's data member 'int QQuickTextEditPrivate::firstBlockInViewport'.
    """
    #  reads the data member int QQuickTextEditPrivate::firstBlockInViewport
    return self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate20firstBlockInViewport',
    )

  @firstBlockPastViewport.GET
  def _getFirstBlockPastViewport(self) -> int:
    """
    Reads Qt's data member 'int
    QQuickTextEditPrivate::firstBlockPastViewport'.
    """
    #  reads the data member int
    #      QQuickTextEditPrivate::firstBlockPastViewport
    return self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate22firstBlockPastViewport',
    )

  @renderedBlockCount.GET
  def _getRenderedBlockCount(self) -> int:
    """
    Reads Qt's data member 'int QQuickTextEditPrivate::renderedBlockCount'.
    """
    #  reads the data member int QQuickTextEditPrivate::renderedBlockCount
    return self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate18renderedBlockCount',
    )

  @renderedRegion.GET
  def _getRenderedRegion(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QQuickTextEditPrivate::renderedRegion' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickTextEditPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRectF QQuickTextEditPrivate::renderedRegion
    address = self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate14renderedRegion',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @hAlign.GET
  def _getHAlign(self) -> QQuickTextEdit.HAlignment:
    """
    Reads Qt's data member 'QQuickTextEdit::HAlignment
    QQuickTextEditPrivate::hAlign'.
    """
    #  reads the data member QQuickTextEdit::HAlignment
    #      QQuickTextEditPrivate::hAlign
    return QQuickTextEdit.HAlignment(self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate6hAlign',
    ))

  @vAlign.GET
  def _getVAlign(self) -> QQuickTextEdit.VAlignment:
    """
    Reads Qt's data member 'QQuickTextEdit::VAlignment
    QQuickTextEditPrivate::vAlign'.
    """
    #  reads the data member QQuickTextEdit::VAlignment
    #      QQuickTextEditPrivate::vAlign
    return QQuickTextEdit.VAlignment(self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate6vAlign',
    ))

  @format.GET
  def _getFormat(self) -> QQuickTextEdit.TextFormat:
    """
    Reads Qt's data member 'QQuickTextEdit::TextFormat
    QQuickTextEditPrivate::format'.
    """
    #  reads the data member QQuickTextEdit::TextFormat
    #      QQuickTextEditPrivate::format
    return QQuickTextEdit.TextFormat(self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate6format',
    ))

  @wrapMode.GET
  def _getWrapMode(self) -> QQuickTextEdit.WrapMode:
    """
    Reads Qt's data member 'QQuickTextEdit::WrapMode
    QQuickTextEditPrivate::wrapMode'.
    """
    #  reads the data member QQuickTextEdit::WrapMode
    #      QQuickTextEditPrivate::wrapMode
    return QQuickTextEdit.WrapMode(self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate8wrapMode',
    ))

  @renderType.GET
  def _getRenderType(self) -> QQuickTextEdit.RenderType:
    """
    Reads Qt's data member 'QQuickTextEdit::RenderType
    QQuickTextEditPrivate::renderType'.
    """
    #  reads the data member QQuickTextEdit::RenderType
    #      QQuickTextEditPrivate::renderType
    return QQuickTextEdit.RenderType(self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate10renderType',
    ))

  @contentDirection.GET
  def _getContentDirection(self) -> Qt.LayoutDirection:
    """
    Reads Qt's data member 'Qt::LayoutDirection
    QQuickTextEditPrivate::contentDirection'.
    """
    #  reads the data member Qt::LayoutDirection
    #      QQuickTextEditPrivate::contentDirection
    return Qt.LayoutDirection(self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate16contentDirection',
    ))

  @mouseSelectionMode.GET
  def _getMouseSelectionMode(self) -> QQuickTextEdit.SelectionMode:
    """
    Reads Qt's data member 'QQuickTextEdit::SelectionMode
    QQuickTextEditPrivate::mouseSelectionMode'.
    """
    #  reads the data member QQuickTextEdit::SelectionMode
    #      QQuickTextEditPrivate::mouseSelectionMode
    return QQuickTextEdit.SelectionMode(self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate18mouseSelectionMode',
    ))

  @inputMethodHints.GET
  def _getInputMethodHints(self) -> Qt.InputMethodHints:
    """
    Reads Qt's data member 'Qt::InputMethodHints
    QQuickTextEditPrivate::inputMethodHints'.
    """
    #  reads the data member Qt::InputMethodHints
    #      QQuickTextEditPrivate::inputMethodHints
    return Qt.InputMethodHints(self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate16inputMethodHints',
    ))

  @updateType.GET
  def _getUpdateType(self) -> UpdateType:
    """
    Reads Qt's data member 'QQuickTextEditPrivate::UpdateType
    QQuickTextEditPrivate::updateType'.
    """
    #  reads the data member UpdateType QQuickTextEditPrivate::updateType
    return QQuickTextEditPrivate.UpdateType(self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate10updateType',
    ))

  @dirty.GET
  def _getDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextEditPrivate::dirty'.
    """
    #  reads the data member bool QQuickTextEditPrivate::dirty
    return self.uglySide.call('ritual_get_21QQuickTextEditPrivate5dirty')

  @richText.GET
  def _getRichText(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextEditPrivate::richText'.
    """
    #  reads the data member bool QQuickTextEditPrivate::richText
    return self.uglySide.call('ritual_get_21QQuickTextEditPrivate8richText')

  @cursorVisible.GET
  def _getCursorVisible(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextEditPrivate::cursorVisible'.
    """
    #  reads the data member bool QQuickTextEditPrivate::cursorVisible
    return self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate13cursorVisible',
    )

  @cursorPending.GET
  def _getCursorPending(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextEditPrivate::cursorPending'.
    """
    #  reads the data member bool QQuickTextEditPrivate::cursorPending
    return self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate13cursorPending',
    )

  @focusOnPress.GET
  def _getFocusOnPress(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextEditPrivate::focusOnPress'.
    """
    #  reads the data member bool QQuickTextEditPrivate::focusOnPress
    return self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate12focusOnPress',
    )

  @persistentSelection.GET
  def _getPersistentSelection(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextEditPrivate::persistentSelection'.
    """
    #  reads the data member bool QQuickTextEditPrivate::persistentSelection
    return self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate19persistentSelection',
    )

  @requireImplicitWidth.GET
  def _getRequireImplicitWidth(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickTextEditPrivate::requireImplicitWidth'.
    """
    #  reads the data member bool QQuickTextEditPrivate::requireImplicitWidth
    return self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate20requireImplicitWidth',
    )

  @selectByMouse.GET
  def _getSelectByMouse(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextEditPrivate::selectByMouse'.
    """
    #  reads the data member bool QQuickTextEditPrivate::selectByMouse
    return self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate13selectByMouse',
    )

  @canPaste.GET
  def _getCanPaste(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextEditPrivate::canPaste'.
    """
    #  reads the data member bool QQuickTextEditPrivate::canPaste
    return self.uglySide.call('ritual_get_21QQuickTextEditPrivate8canPaste')

  @canPasteValid.GET
  def _getCanPasteValid(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextEditPrivate::canPasteValid'.
    """
    #  reads the data member bool QQuickTextEditPrivate::canPasteValid
    return self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate13canPasteValid',
    )

  @hAlignImplicit.GET
  def _getHAlignImplicit(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextEditPrivate::hAlignImplicit'.
    """
    #  reads the data member bool QQuickTextEditPrivate::hAlignImplicit
    return self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate14hAlignImplicit',
    )

  @textCached.GET
  def _getTextCached(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextEditPrivate::textCached'.
    """
    #  reads the data member bool QQuickTextEditPrivate::textCached
    return self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate10textCached',
    )

  @inLayout.GET
  def _getInLayout(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextEditPrivate::inLayout'.
    """
    #  reads the data member bool QQuickTextEditPrivate::inLayout
    return self.uglySide.call('ritual_get_21QQuickTextEditPrivate8inLayout')

  @selectByKeyboard.GET
  def _getSelectByKeyboard(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextEditPrivate::selectByKeyboard'.
    """
    #  reads the data member bool QQuickTextEditPrivate::selectByKeyboard
    return self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate16selectByKeyboard',
    )

  @selectByKeyboardSet.GET
  def _getSelectByKeyboardSet(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextEditPrivate::selectByKeyboardSet'.
    """
    #  reads the data member bool QQuickTextEditPrivate::selectByKeyboardSet
    return self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate19selectByKeyboardSet',
    )

  @hadSelection.GET
  def _getHadSelection(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextEditPrivate::hadSelection'.
    """
    #  reads the data member bool QQuickTextEditPrivate::hadSelection
    return self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate12hadSelection',
    )

  @markdownText.GET
  def _getMarkdownText(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextEditPrivate::markdownText'.
    """
    #  reads the data member bool QQuickTextEditPrivate::markdownText
    return self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate12markdownText',
    )

  @inResize.GET
  def _getInResize(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextEditPrivate::inResize'.
    """
    #  reads the data member bool QQuickTextEditPrivate::inResize
    return self.uglySide.call('ritual_get_21QQuickTextEditPrivate8inResize')

  @ownsDocument.GET
  def _getOwnsDocument(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickTextEditPrivate::ownsDocument'.
    """
    #  reads the data member bool QQuickTextEditPrivate::ownsDocument
    return self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate12ownsDocument',
    )

  @containsUnscalableGlyphs.GET
  def _getContainsUnscalableGlyphs(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickTextEditPrivate::containsUnscalableGlyphs'.
    """
    #  reads the data member bool
    #      QQuickTextEditPrivate::containsUnscalableGlyphs
    return self.uglySide.call(
        'ritual_get_21QQuickTextEditPrivate24containsUnscalableGlyphs',
    )

  def getImplicitWidth(self) -> float:
    """
    Calls Qt's 'qreal QQuickTextEditPrivate::getImplicitWidth() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktexteditprivate.html#getImplicitWidth
    """
    #  qreal QQuickTextEditPrivate::getImplicitWidth() const
    ritual = 'ritual_ZNK21QQuickTextEditPrivate16getImplicitWidthEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK21QQuickTextEditPrivate16getImplicitWidthEv'
    return self.uglySide.call(ritual)

  @overload(str)
  def textDirection(self, text: str) -> Qt.LayoutDirection:
    """
    Calls Qt's 'Qt::LayoutDirection
    QQuickTextEditPrivate::textDirection(const QString &text) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktexteditprivate.html#textDirection

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Qt.LayoutDirection
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt.LayoutDirection(number)' gives.
    """
    #  Qt::LayoutDirection QQuickTextEditPrivate::textDirection(const QString
    #      &text) const
    return Qt.LayoutDirection(self.uglySide.call(
        'ritual_ZNK21QQuickTextEditPrivate13textDirectionERK7QString', text,
    ))

  def effectiveInputMethodHints(self) -> Qt.InputMethodHints:
    """
    Calls Qt's 'Qt::InputMethodHints
    QQuickTextEditPrivate::effectiveInputMethodHints() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktexteditprivate.html

    Returns
    -------

    Qt.InputMethodHints
      The value standing for the combination Qt gave back.
    """
    #  Qt::InputMethodHints
    #      QQuickTextEditPrivate::effectiveInputMethodHints() const
    return Qt.InputMethodHints(self.uglySide.call(
        'ritual_ZNK21QQuickTextEditPrivate25effectiveInputMethodHintsEv',
    ))

  def accessibleRole(self) -> QAccessible.Role:
    """
    Calls Qt's 'QAccessible::Role QQuickTextEditPrivate::accessibleRole()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktexteditprivate.html#accessibleRole

    Returns
    -------

    QAccessible.Role
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QAccessible.Role(number)'
      gives.
    """
    #  QAccessible::Role QQuickTextEditPrivate::accessibleRole() const
    ritual = 'ritual_ZNK21QQuickTextEditPrivate14accessibleRoleEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK21QQuickTextEditPrivate14accessibleRoleEv'
    return QAccessible.Role(self.uglySide.call(ritual))

  def padding(self) -> float:
    """
    Calls Qt's 'qreal QQuickTextEditPrivate::padding() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktexteditprivate.html#padding
    """
    #  qreal QQuickTextEditPrivate::padding() const
    return self.uglySide.call('ritual_ZNK21QQuickTextEditPrivate7paddingEv')

  def isImplicitResizeEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuickTextEditPrivate::isImplicitResizeEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktexteditprivate.html#isImplicitResizeEnabled
    """
    #  bool QQuickTextEditPrivate::isImplicitResizeEnabled() const
    return self.uglySide.call(
        'ritual_ZNK21QQuickTextEditPrivate23isImplicitResizeEnabledEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @color.SET
  def _setColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QQuickTextEditPrivate::color'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('color', value, QColor)
    #  writes the data member QColor QQuickTextEditPrivate::color
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate5color', self._valueOf(value),
    )

  @selectionColor.SET
  def _setSelectionColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QQuickTextEditPrivate::selectionColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('selectionColor', value, QColor)
    #  writes the data member QColor QQuickTextEditPrivate::selectionColor
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate14selectionColor',
        self._valueOf(value),
    )

  @selectedTextColor.SET
  def _setSelectedTextColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    QQuickTextEditPrivate::selectedTextColor'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('selectedTextColor', value, QColor)
    #  writes the data member QColor QQuickTextEditPrivate::selectedTextColor
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate17selectedTextColor',
        self._valueOf(value),
    )

  @contentSize.SET
  def _setContentSize(self, value: QSizeF) -> None:
    """
    Writes Qt's data member 'QSizeF QQuickTextEditPrivate::contentSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSizeF
    if not isinstance(value, QSizeF):
      raise TypeException('contentSize', value, QSizeF)
    #  writes the data member QSizeF QQuickTextEditPrivate::contentSize
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate11contentSize',
        self._valueOf(value),
    )

  @textMargin.SET
  def _setTextMargin(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickTextEditPrivate::textMargin'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('textMargin', value, int, float)
    #  writes the data member qreal QQuickTextEditPrivate::textMargin
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate10textMargin', value,
    )

  @xoff.SET
  def _setXoff(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickTextEditPrivate::xoff'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('xoff', value, int, float)
    #  writes the data member qreal QQuickTextEditPrivate::xoff
    self.uglySide.call('ritual_set_21QQuickTextEditPrivate4xoff', value)

  @yoff.SET
  def _setYoff(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickTextEditPrivate::yoff'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('yoff', value, int, float)
    #  writes the data member qreal QQuickTextEditPrivate::yoff
    self.uglySide.call('ritual_set_21QQuickTextEditPrivate4yoff', value)

  @text.SET
  def _setText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQuickTextEditPrivate::text'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('text', value, str)
    #  writes the data member QString QQuickTextEditPrivate::text
    self.uglySide.call('ritual_set_21QQuickTextEditPrivate4text', value)

  @baseUrl.SET
  def _setBaseUrl(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QQuickTextEditPrivate::baseUrl'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('baseUrl', value, QUrl)
    #  writes the data member QUrl QQuickTextEditPrivate::baseUrl
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate7baseUrl', self._valueOf(value),
    )

  @sourceFont.SET
  def _setSourceFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QQuickTextEditPrivate::sourceFont'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('sourceFont', value, QFont)
    #  writes the data member QFont QQuickTextEditPrivate::sourceFont
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate10sourceFont',
        self._valueOf(value),
    )

  @font.SET
  def _setFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QQuickTextEditPrivate::font'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('font', value, QFont)
    #  writes the data member QFont QQuickTextEditPrivate::font
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate4font', self._valueOf(value),
    )

  @cursorComponent.SET
  def _setCursorComponent(self, value: QQmlComponent) -> None:
    """
    Writes Qt's data member 'QQmlComponent *
    QQuickTextEditPrivate::cursorComponent'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQml import QQmlComponent
    if not isinstance(value, (QQmlComponent, NoneType)):
      raise TypeException('cursorComponent', value, QQmlComponent, NoneType)
    #  writes the data member QQmlComponent *
    #      QQuickTextEditPrivate::cursorComponent
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate15cursorComponent',
        self._addressOf(value),
    )

  @cursorItem.SET
  def _setCursorItem(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem * QQuickTextEditPrivate::cursorItem'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('cursorItem', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem * QQuickTextEditPrivate::cursorItem
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate10cursorItem',
        self._addressOf(value),
    )

  @document.SET
  def _setDocument(self, value: QTextDocument) -> None:
    """
    Writes Qt's data member 'QTextDocument *
    QQuickTextEditPrivate::document'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QTextDocument
    if not isinstance(value, (QTextDocument, NoneType)):
      raise TypeException('document', value, QTextDocument, NoneType)
    #  writes the data member QTextDocument * QQuickTextEditPrivate::document
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate8document',
        self._addressOf(value),
    )

  @control.SET
  def _setControl(self, value: QQuickTextControl) -> None:
    """
    Writes Qt's data member 'QQuickTextControl *
    QQuickTextEditPrivate::control'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickTextControl
    if not isinstance(value, (QQuickTextControl, NoneType)):
      raise TypeException('control', value, QQuickTextControl, NoneType)
    #  writes the data member QQuickTextControl *
    #      QQuickTextEditPrivate::control
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate7control', self._addressOf(value),
    )

  @quickDocument.SET
  def _setQuickDocument(self, value: QQuickTextDocument) -> None:
    """
    Writes Qt's data member 'QQuickTextDocument *
    QQuickTextEditPrivate::quickDocument'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickTextDocument
    if not isinstance(value, (QQuickTextDocument, NoneType)):
      raise TypeException(
          'quickDocument', value, QQuickTextDocument, NoneType)
    #  writes the data member QQuickTextDocument *
    #      QQuickTextEditPrivate::quickDocument
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate13quickDocument',
        self._addressOf(value),
    )

  @cursorSelection.SET
  def _setCursorSelection(self, value: QQuickTextSelection) -> None:
    """
    Writes Qt's data member 'QQuickTextSelection *
    QQuickTextEditPrivate::cursorSelection'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickTextSelection
    if not isinstance(value, (QQuickTextSelection, NoneType)):
      raise TypeException(
          'cursorSelection', value, QQuickTextSelection, NoneType)
    #  writes the data member QQuickTextSelection *
    #      QQuickTextEditPrivate::cursorSelection
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate15cursorSelection',
        self._addressOf(value),
    )

  @textNodeMap.SET
  def _setTextNodeMap(self, value: QList[Node]) -> None:
    """
    Writes Qt's data member 'QList<QQuickTextEditPrivate::Node>
    QQuickTextEditPrivate::textNodeMap'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQuickTextEditPrivate.Node](value)
    if not isinstance(value, QList[QQuickTextEditPrivate.Node]):
      raise TypeException(
          'textNodeMap', value, QList[QQuickTextEditPrivate.Node])
    #  writes the data member QList<Node> QQuickTextEditPrivate::textNodeMap
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate11textNodeMap',
        self._valueOf(value),
    )

  @pixmapsInProgress.SET
  def _setPixmapsInProgress(self, value: QList[QQuickPixmap]) -> None:
    """
    Writes Qt's data member 'QList<QQuickPixmap *>
    QQuickTextEditPrivate::pixmapsInProgress'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickPixmap
    if isinstance(value, (list, tuple)):
      value = QList[QQuickPixmap](value)
    if not isinstance(value, QList[QQuickPixmap]):
      raise TypeException('pixmapsInProgress', value, QList[QQuickPixmap])
    #  writes the data member QList<QQuickPixmap *>
    #      QQuickTextEditPrivate::pixmapsInProgress
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate17pixmapsInProgress',
        self._valueOf(value),
    )

  @lastSelectionStart.SET
  def _setLastSelectionStart(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickTextEditPrivate::lastSelectionStart'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastSelectionStart', value, int)
    #  writes the data member int QQuickTextEditPrivate::lastSelectionStart
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate18lastSelectionStart', value,
    )

  @lastSelectionEnd.SET
  def _setLastSelectionEnd(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickTextEditPrivate::lastSelectionEnd'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastSelectionEnd', value, int)
    #  writes the data member int QQuickTextEditPrivate::lastSelectionEnd
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate16lastSelectionEnd', value,
    )

  @lineCount.SET
  def _setLineCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickTextEditPrivate::lineCount'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lineCount', value, int)
    #  writes the data member int QQuickTextEditPrivate::lineCount
    self.uglySide.call('ritual_set_21QQuickTextEditPrivate9lineCount', value)

  @firstBlockInViewport.SET
  def _setFirstBlockInViewport(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuickTextEditPrivate::firstBlockInViewport'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('firstBlockInViewport', value, int)
    #  writes the data member int QQuickTextEditPrivate::firstBlockInViewport
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate20firstBlockInViewport', value,
    )

  @firstBlockPastViewport.SET
  def _setFirstBlockPastViewport(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuickTextEditPrivate::firstBlockPastViewport'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('firstBlockPastViewport', value, int)
    #  writes the data member int
    #      QQuickTextEditPrivate::firstBlockPastViewport
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate22firstBlockPastViewport', value,
    )

  @renderedBlockCount.SET
  def _setRenderedBlockCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickTextEditPrivate::renderedBlockCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('renderedBlockCount', value, int)
    #  writes the data member int QQuickTextEditPrivate::renderedBlockCount
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate18renderedBlockCount', value,
    )

  @renderedRegion.SET
  def _setRenderedRegion(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QQuickTextEditPrivate::renderedRegion'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('renderedRegion', value, QRectF)
    #  writes the data member QRectF QQuickTextEditPrivate::renderedRegion
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate14renderedRegion',
        self._valueOf(value),
    )

  @hAlign.SET
  def _setHAlign(self, value: QQuickTextEdit.HAlignment) -> None:
    """
    Writes Qt's data member 'QQuickTextEdit::HAlignment
    QQuickTextEditPrivate::hAlign'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickTextEdit.HAlignment):
      raise TypeException('hAlign', value, QQuickTextEdit.HAlignment)
    #  writes the data member QQuickTextEdit::HAlignment
    #      QQuickTextEditPrivate::hAlign
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate6hAlign', value.value,
    )

  @vAlign.SET
  def _setVAlign(self, value: QQuickTextEdit.VAlignment) -> None:
    """
    Writes Qt's data member 'QQuickTextEdit::VAlignment
    QQuickTextEditPrivate::vAlign'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickTextEdit.VAlignment):
      raise TypeException('vAlign', value, QQuickTextEdit.VAlignment)
    #  writes the data member QQuickTextEdit::VAlignment
    #      QQuickTextEditPrivate::vAlign
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate6vAlign', value.value,
    )

  @format.SET
  def _setFormat(self, value: QQuickTextEdit.TextFormat) -> None:
    """
    Writes Qt's data member 'QQuickTextEdit::TextFormat
    QQuickTextEditPrivate::format'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickTextEdit.TextFormat):
      raise TypeException('format', value, QQuickTextEdit.TextFormat)
    #  writes the data member QQuickTextEdit::TextFormat
    #      QQuickTextEditPrivate::format
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate6format', value.value,
    )

  @wrapMode.SET
  def _setWrapMode(self, value: QQuickTextEdit.WrapMode) -> None:
    """
    Writes Qt's data member 'QQuickTextEdit::WrapMode
    QQuickTextEditPrivate::wrapMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickTextEdit.WrapMode):
      raise TypeException('wrapMode', value, QQuickTextEdit.WrapMode)
    #  writes the data member QQuickTextEdit::WrapMode
    #      QQuickTextEditPrivate::wrapMode
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate8wrapMode', value.value,
    )

  @renderType.SET
  def _setRenderType(self, value: QQuickTextEdit.RenderType) -> None:
    """
    Writes Qt's data member 'QQuickTextEdit::RenderType
    QQuickTextEditPrivate::renderType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickTextEdit.RenderType):
      raise TypeException('renderType', value, QQuickTextEdit.RenderType)
    #  writes the data member QQuickTextEdit::RenderType
    #      QQuickTextEditPrivate::renderType
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate10renderType', value.value,
    )

  @contentDirection.SET
  def _setContentDirection(self, value: Qt.LayoutDirection) -> None:
    """
    Writes Qt's data member 'Qt::LayoutDirection
    QQuickTextEditPrivate::contentDirection'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.LayoutDirection):
      raise TypeException('contentDirection', value, Qt.LayoutDirection)
    #  writes the data member Qt::LayoutDirection
    #      QQuickTextEditPrivate::contentDirection
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate16contentDirection', value.value,
    )

  @mouseSelectionMode.SET
  def _setMouseSelectionMode(
      self,
      value: QQuickTextEdit.SelectionMode,
  ) -> None:
    """
    Writes Qt's data member 'QQuickTextEdit::SelectionMode
    QQuickTextEditPrivate::mouseSelectionMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickTextEdit.SelectionMode):
      raise TypeException(
          'mouseSelectionMode', value, QQuickTextEdit.SelectionMode)
    #  writes the data member QQuickTextEdit::SelectionMode
    #      QQuickTextEditPrivate::mouseSelectionMode
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate18mouseSelectionMode',
        value.value,
    )

  @inputMethodHints.SET
  def _setInputMethodHints(self, value: Qt.InputMethodHints) -> None:
    """
    Writes Qt's data member 'Qt::InputMethodHints
    QQuickTextEditPrivate::inputMethodHints'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.InputMethodHints):
      raise TypeException('inputMethodHints', value, Qt.InputMethodHints)
    #  writes the data member Qt::InputMethodHints
    #      QQuickTextEditPrivate::inputMethodHints
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate16inputMethodHints', value.value,
    )

  @updateType.SET
  def _setUpdateType(self, value: UpdateType) -> None:
    """
    Writes Qt's data member 'QQuickTextEditPrivate::UpdateType
    QQuickTextEditPrivate::updateType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickTextEditPrivate.UpdateType):
      raise TypeException(
          'updateType', value, QQuickTextEditPrivate.UpdateType)
    #  writes the data member UpdateType QQuickTextEditPrivate::updateType
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate10updateType', value.value,
    )

  @dirty.SET
  def _setDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextEditPrivate::dirty'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('dirty', value, bool)
    #  writes the data member bool QQuickTextEditPrivate::dirty
    self.uglySide.call('ritual_set_21QQuickTextEditPrivate5dirty', value)

  @richText.SET
  def _setRichText(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextEditPrivate::richText'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('richText', value, bool)
    #  writes the data member bool QQuickTextEditPrivate::richText
    self.uglySide.call('ritual_set_21QQuickTextEditPrivate8richText', value)

  @cursorVisible.SET
  def _setCursorVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextEditPrivate::cursorVisible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('cursorVisible', value, bool)
    #  writes the data member bool QQuickTextEditPrivate::cursorVisible
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate13cursorVisible', value,
    )

  @cursorPending.SET
  def _setCursorPending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextEditPrivate::cursorPending'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('cursorPending', value, bool)
    #  writes the data member bool QQuickTextEditPrivate::cursorPending
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate13cursorPending', value,
    )

  @focusOnPress.SET
  def _setFocusOnPress(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextEditPrivate::focusOnPress'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('focusOnPress', value, bool)
    #  writes the data member bool QQuickTextEditPrivate::focusOnPress
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate12focusOnPress', value,
    )

  @persistentSelection.SET
  def _setPersistentSelection(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickTextEditPrivate::persistentSelection'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('persistentSelection', value, bool)
    #  writes the data member bool QQuickTextEditPrivate::persistentSelection
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate19persistentSelection', value,
    )

  @requireImplicitWidth.SET
  def _setRequireImplicitWidth(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickTextEditPrivate::requireImplicitWidth'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('requireImplicitWidth', value, bool)
    #  writes the data member bool
    #      QQuickTextEditPrivate::requireImplicitWidth
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate20requireImplicitWidth', value,
    )

  @selectByMouse.SET
  def _setSelectByMouse(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextEditPrivate::selectByMouse'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('selectByMouse', value, bool)
    #  writes the data member bool QQuickTextEditPrivate::selectByMouse
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate13selectByMouse', value,
    )

  @canPaste.SET
  def _setCanPaste(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextEditPrivate::canPaste'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('canPaste', value, bool)
    #  writes the data member bool QQuickTextEditPrivate::canPaste
    self.uglySide.call('ritual_set_21QQuickTextEditPrivate8canPaste', value)

  @canPasteValid.SET
  def _setCanPasteValid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextEditPrivate::canPasteValid'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('canPasteValid', value, bool)
    #  writes the data member bool QQuickTextEditPrivate::canPasteValid
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate13canPasteValid', value,
    )

  @hAlignImplicit.SET
  def _setHAlignImplicit(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextEditPrivate::hAlignImplicit'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hAlignImplicit', value, bool)
    #  writes the data member bool QQuickTextEditPrivate::hAlignImplicit
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate14hAlignImplicit', value,
    )

  @textCached.SET
  def _setTextCached(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextEditPrivate::textCached'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('textCached', value, bool)
    #  writes the data member bool QQuickTextEditPrivate::textCached
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate10textCached', value,
    )

  @inLayout.SET
  def _setInLayout(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextEditPrivate::inLayout'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('inLayout', value, bool)
    #  writes the data member bool QQuickTextEditPrivate::inLayout
    self.uglySide.call('ritual_set_21QQuickTextEditPrivate8inLayout', value)

  @selectByKeyboard.SET
  def _setSelectByKeyboard(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextEditPrivate::selectByKeyboard'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('selectByKeyboard', value, bool)
    #  writes the data member bool QQuickTextEditPrivate::selectByKeyboard
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate16selectByKeyboard', value,
    )

  @selectByKeyboardSet.SET
  def _setSelectByKeyboardSet(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickTextEditPrivate::selectByKeyboardSet'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('selectByKeyboardSet', value, bool)
    #  writes the data member bool QQuickTextEditPrivate::selectByKeyboardSet
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate19selectByKeyboardSet', value,
    )

  @hadSelection.SET
  def _setHadSelection(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextEditPrivate::hadSelection'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hadSelection', value, bool)
    #  writes the data member bool QQuickTextEditPrivate::hadSelection
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate12hadSelection', value,
    )

  @markdownText.SET
  def _setMarkdownText(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextEditPrivate::markdownText'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('markdownText', value, bool)
    #  writes the data member bool QQuickTextEditPrivate::markdownText
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate12markdownText', value,
    )

  @inResize.SET
  def _setInResize(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextEditPrivate::inResize'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('inResize', value, bool)
    #  writes the data member bool QQuickTextEditPrivate::inResize
    self.uglySide.call('ritual_set_21QQuickTextEditPrivate8inResize', value)

  @ownsDocument.SET
  def _setOwnsDocument(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickTextEditPrivate::ownsDocument'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('ownsDocument', value, bool)
    #  writes the data member bool QQuickTextEditPrivate::ownsDocument
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate12ownsDocument', value,
    )

  @containsUnscalableGlyphs.SET
  def _setContainsUnscalableGlyphs(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickTextEditPrivate::containsUnscalableGlyphs'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('containsUnscalableGlyphs', value, bool)
    #  writes the data member bool
    #      QQuickTextEditPrivate::containsUnscalableGlyphs
    self.uglySide.call(
        'ritual_set_21QQuickTextEditPrivate24containsUnscalableGlyphs',
        value,
    )

  @overload(QQuickTextEdit.HAlignment)
  @overload(QQuickTextEdit.HAlignment, bool)
  def setHAlign(
      self,
      align: QQuickTextEdit.HAlignment,
      forceAlign: bool = False,
  ) -> bool:
    """
    Calls Qt's 'bool
    QQuickTextEditPrivate::setHAlign(QQuickTextEdit::HAlignment a0, bool
    forceAlign)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktexteditprivate.html#setHAlign

    Parameters
    ----------

    align : QQuickTextEdit.HAlignment
      Passed on as its number.

    forceAlign : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  bool QQuickTextEditPrivate::setHAlign(QQuickTextEdit::HAlignment a0,
    #      bool forceAlign)
    return self.uglySide.call(
        'ritual_ZN21QQuickTextEditPrivate9setHAlignEN14QQuickTextEdit10HAli'
        'gnmentEb',
        align.value, forceAlign,
    )

  @overload(bool)
  def setNativeCursorEnabled(self, a0: bool) -> None:
    """
    Calls Qt's 'void QQuickTextEditPrivate::setNativeCursorEnabled(bool a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktexteditprivate.html#setNativeCursorEnabled

    Parameters
    ----------

    a0 : bool
      Passed on as it is.
    """
    #  void QQuickTextEditPrivate::setNativeCursorEnabled(bool a0)
    self.uglySide.call(
        'ritual_ZN21QQuickTextEditPrivate22setNativeCursorEnabledEb', a0,
    )

  @overload(float)
  @overload(float, bool)
  def setTopPadding(self, value: float, reset: bool = False) -> None:
    """
    Calls Qt's 'void QQuickTextEditPrivate::setTopPadding(qreal value, bool
    reset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktexteditprivate.html#setTopPadding

    Parameters
    ----------

    value : float
      Passed on as it is.

    reset : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickTextEditPrivate::setTopPadding(qreal value, bool reset)
    self.uglySide.call(
        'ritual_ZN21QQuickTextEditPrivate13setTopPaddingEdb', value, reset,
    )

  @overload(float)
  @overload(float, bool)
  def setLeftPadding(self, value: float, reset: bool = False) -> None:
    """
    Calls Qt's 'void QQuickTextEditPrivate::setLeftPadding(qreal value, bool
    reset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktexteditprivate.html#setLeftPadding

    Parameters
    ----------

    value : float
      Passed on as it is.

    reset : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickTextEditPrivate::setLeftPadding(qreal value, bool reset)
    self.uglySide.call(
        'ritual_ZN21QQuickTextEditPrivate14setLeftPaddingEdb', value, reset,
    )

  @overload(float)
  @overload(float, bool)
  def setRightPadding(self, value: float, reset: bool = False) -> None:
    """
    Calls Qt's 'void QQuickTextEditPrivate::setRightPadding(qreal value, bool
    reset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktexteditprivate.html#setRightPadding

    Parameters
    ----------

    value : float
      Passed on as it is.

    reset : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickTextEditPrivate::setRightPadding(qreal value, bool reset)
    self.uglySide.call(
        'ritual_ZN21QQuickTextEditPrivate15setRightPaddingEdb', value, reset,
    )

  @overload(float)
  @overload(float, bool)
  def setBottomPadding(self, value: float, reset: bool = False) -> None:
    """
    Calls Qt's 'void QQuickTextEditPrivate::setBottomPadding(qreal value,
    bool reset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktexteditprivate.html#setBottomPadding

    Parameters
    ----------

    value : float
      Passed on as it is.

    reset : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickTextEditPrivate::setBottomPadding(qreal value, bool reset)
    self.uglySide.call(
        'ritual_ZN21QQuickTextEditPrivate16setBottomPaddingEdb',
        value, reset,
    )

  @overload(bool)
  def setImplicitResizeEnabled(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QQuickTextEditPrivate::setImplicitResizeEnabled(bool
    enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktexteditprivate.html

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QQuickTextEditPrivate::setImplicitResizeEnabled(bool enabled)
    self.uglySide.call(
        'ritual_ZN21QQuickTextEditPrivate24setImplicitResizeEnabledEb',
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
    'QQuickTextEditPrivate::QQuickTextEditPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktexteditprivate.html#QQuickTextEditPrivate
    """
    #  QQuickTextEditPrivate::QQuickTextEditPrivate()
    self._noteCreation(QQuickTextEditPrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN21QQuickTextEditPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickTextEdit]:
    """
    Calls Qt's 'QQuickTextEdit *QQuickTextEditPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktexteditprivate.html#q_func

    Returns
    -------

    Optional[QQuickTextEdit]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickTextEdit *QQuickTextEditPrivate::q_func()
    address = self.uglySide.call('ritual_ZN21QQuickTextEditPrivate6q_funcEv')
    return QQuickTextEdit._cuteAt(address)

  def init(self) -> None:
    """
    Calls Qt's 'void QQuickTextEditPrivate::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktexteditprivate.html#init
    """
    #  void QQuickTextEditPrivate::init()
    self.uglySide.call('ritual_ZN21QQuickTextEditPrivate4initEv')

  def resetInputMethod(self) -> None:
    """
    Calls Qt's 'void QQuickTextEditPrivate::resetInputMethod()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktexteditprivate.html#resetInputMethod
    """
    #  void QQuickTextEditPrivate::resetInputMethod()
    self.uglySide.call(
        'ritual_ZN21QQuickTextEditPrivate16resetInputMethodEv',
    )

  def updateDefaultTextOption(self) -> None:
    """
    Calls Qt's 'void QQuickTextEditPrivate::updateDefaultTextOption()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktexteditprivate.html#updateDefaultTextOption
    """
    #  void QQuickTextEditPrivate::updateDefaultTextOption()
    self.uglySide.call(
        'ritual_ZN21QQuickTextEditPrivate23updateDefaultTextOptionEv',
    )

  def onDocumentStatusChanged(self) -> None:
    """
    Calls Qt's 'void QQuickTextEditPrivate::onDocumentStatusChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktexteditprivate.html#onDocumentStatusChanged
    """
    #  void QQuickTextEditPrivate::onDocumentStatusChanged()
    self.uglySide.call(
        'ritual_ZN21QQuickTextEditPrivate23onDocumentStatusChangedEv',
    )

  def determineHorizontalAlignment(self) -> bool:
    """
    Calls Qt's 'bool QQuickTextEditPrivate::determineHorizontalAlignment()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktexteditprivate.html
    """
    #  bool QQuickTextEditPrivate::determineHorizontalAlignment()
    return self.uglySide.call(
        'ritual_ZN21QQuickTextEditPrivate28determineHorizontalAlignmentEv',
    )

  def mirrorChange(self) -> None:
    """
    Calls Qt's 'void QQuickTextEditPrivate::mirrorChange()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktexteditprivate.html#mirrorChange
    """
    #  void QQuickTextEditPrivate::mirrorChange()
    ritual = 'ritual_ZN21QQuickTextEditPrivate12mirrorChangeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QQuickTextEditPrivate12mirrorChangeEv'
    self.uglySide.call(ritual)

  @overload(QQuickItem)
  @overload(NoneType)
  def transformChanged(self, transformedItem: Optional[QQuickItem]) -> bool:
    """
    Calls Qt's 'bool QQuickTextEditPrivate::transformChanged(QQuickItem
    *transformedItem)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktexteditprivate.html#transformChanged

    Parameters
    ----------

    transformedItem : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickTextEditPrivate::transformChanged(QQuickItem
    #      *transformedItem)
    ritual = (
        'ritual_ZN21QQuickTextEditPrivate16transformChangedEP10QQuickItem')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QQuickTextEditPrivate16transformChangedEP10QQuick'
          'Item')
    return self.uglySide.call(ritual, self._addressOf(transformedItem))

  def isLinkHoveredConnected(self) -> bool:
    """
    Calls Qt's 'bool QQuickTextEditPrivate::isLinkHoveredConnected()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktexteditprivate.html#isLinkHoveredConnected
    """
    #  bool QQuickTextEditPrivate::isLinkHoveredConnected()
    return self.uglySide.call(
        'ritual_ZN21QQuickTextEditPrivate22isLinkHoveredConnectedEv',
    )

  def updateMouseCursorShape(self) -> None:
    """
    Calls Qt's 'void QQuickTextEditPrivate::updateMouseCursorShape()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktexteditprivate.html#updateMouseCursorShape
    """
    #  void QQuickTextEditPrivate::updateMouseCursorShape()
    self.uglySide.call(
        'ritual_ZN21QQuickTextEditPrivate22updateMouseCursorShapeEv',
    )

  @overload(QContextMenuEvent)
  @overload(NoneType)
  def handleContextMenuEvent(
      self,
      event: Optional[QContextMenuEvent],
  ) -> bool:
    """
    Calls Qt's 'bool
    QQuickTextEditPrivate::handleContextMenuEvent(QContextMenuEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktexteditprivate.html#handleContextMenuEvent

    Parameters
    ----------

    event : Optional[QContextMenuEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickTextEditPrivate::handleContextMenuEvent(QContextMenuEvent
    #      *event)
    ritual = (
        'ritual_ZN21QQuickTextEditPrivate22handleContextMenuEventEP17QConte'
        'xtMenuEvent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QQuickTextEditPrivate22handleContextMenuEventEP17'
          'QContextMenuEvent')
    return self.uglySide.call(ritual, self._addressOf(event))

  @overload(QFocusEvent)
  @overload(NoneType)
  def handleFocusEvent(self, event: Optional[QFocusEvent]) -> None:
    """
    Calls Qt's 'void QQuickTextEditPrivate::handleFocusEvent(QFocusEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktexteditprivate.html#handleFocusEvent

    Parameters
    ----------

    event : Optional[QFocusEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickTextEditPrivate::handleFocusEvent(QFocusEvent *event)
    self.uglySide.call(
        'ritual_ZN21QQuickTextEditPrivate16handleFocusEventEP11QFocusEvent',
        self._addressOf(event),
    )

  def createTextNode(self) -> Optional[QSGInternalTextNode]:
    """
    Calls Qt's 'QSGInternalTextNode
    *QQuickTextEditPrivate::createTextNode()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktexteditprivate.html#createTextNode

    Returns
    -------

    Optional[QSGInternalTextNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGInternalTextNode *QQuickTextEditPrivate::createTextNode()
    address = self.uglySide.call(
        'ritual_ZN21QQuickTextEditPrivate14createTextNodeEv',
    )
    from . import QSGInternalTextNode
    return QSGInternalTextNode._cuteAt(address)

  @overload(bool)
  def accessibilityActiveChanged(self, active: bool) -> None:
    """
    Calls Qt's 'void QQuickTextEditPrivate::accessibilityActiveChanged(bool
    active)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktexteditprivate.html

    Parameters
    ----------

    active : bool
      Passed on as it is.
    """
    #  void QQuickTextEditPrivate::accessibilityActiveChanged(bool active)
    ritual = 'ritual_ZN21QQuickTextEditPrivate26accessibilityActiveChangedEb'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QQuickTextEditPrivate26accessibilityActiveChanged'
          'Eb')
    self.uglySide.call(ritual, active)

  @staticmethod
  def addCurrentTextNodeToRoot(*__, **_) -> Never:
    """
    Qt's 'void
    QQuickTextEditPrivate::addCurrentTextNodeToRoot(QQuickTextNodeEngine *a0,
    QSGTransformNode *a1, QSGInternalTextNode *a2, TextNodeIterator &a3, int
    startPos)': names 'QQuickTextEditPrivate::TextNodeIterator', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QQuickTextEditPrivate.addCurrentTextNodeToRoot' has no cute "
        "function yet. Qt's 'void "
        "QQuickTextEditPrivate::addCurrentTextNodeToRoot(QQuickTextNodeEngin"
        "e *a0, QSGTransformNode *a1, QSGInternalTextNode *a2, "
        "TextNodeIterator &a3, int startPos)': names "
        "'QQuickTextEditPrivate::TextNodeIterator', which has no cute class "
        "yet.")

  @staticmethod
  def relayoutDocument(*__, **_) -> Never:
    """
    Qt's 'void QQuickTextEditPrivate::relayoutDocument()': cannot be called
    and cannot be called through the meta-object and cannot be copied: no
    header file has its code, Qt's source does not mark it or its class for
    use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QQuickTextEditPrivate.relayoutDocument' has no cute function yet. "
        "Qt's 'void QQuickTextEditPrivate::relayoutDocument()': cannot be "
        "called and cannot be called through the meta-object and cannot be "
        "copied: no header file has its code, Qt's source does not mark it "
        "or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")
