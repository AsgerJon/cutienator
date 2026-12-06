"""
QPlainTextEditPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qplaintextedit_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QPlainTextEditPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import Qt
from ..QtGui import QTextCursor, QTextOption
from . import QAbstractScrollAreaPrivate, QPlainTextEdit

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QEvent, QPoint, QRectF
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEvent = WAIT['QEvent']
  QPoint = WAIT['QPoint']
  QRectF = WAIT['QRectF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPlainTextEditPrivate(QAbstractScrollAreaPrivate):
  """
  The cute side of Qt's QPlainTextEditPrivate: a plain Python object standing
  in front of one C++ QPlainTextEditPrivate.

  It is built on the cute 'QAbstractScrollAreaPrivate', as Qt's
  QPlainTextEditPrivate is built on Qt's QAbstractScrollAreaPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QPlainTextEditPrivate that has a ritual and that
  Python can call so far, 21 names in all: 'q_func', 'repaintContents',
  'updatePlaceholderVisibility', 'mapToContents', 'adjustScrollbars',
  'verticalScrollbarActionTriggered', 'ensureViewportLayouted',
  'relayoutDocument', 'pageUpDown', 'horizontalOffset', 'verticalOffset',
  'sendControlEvent', 'updateDefaultTextOption', 'setTopLine', 'setTopBlock',
  'ensureVisible', 'ensureCursorVisible', 'updateViewport', 'append',
  'cursorPositionChanged', 'placeHolderTextToBeShown'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QPlainTextEditPrivate that Python can read are attributes, 18 in all:
  'autoScrollDragPos', 'placeholderText', 'control', 'topLineFracture',
  'pageUpDownLastCursorY', 'lineWrap', 'wordWrap', 'originalOffsetY',
  'topLine', 'tabChangesFocus', 'showCursorOnInitialShow',
  'backgroundVisible', 'centerOnScroll', 'inDrag', 'clickCausedFocus',
  'pageUpDownLastCursorYIsValid', 'placeholderTextShown',
  'documentLayoutPtr'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QPlainTextEdit *QPlainTextEditPrivate::q_func() const': takes
    in Python what 'QPlainTextEdit *QPlainTextEditPrivate::q_func()' takes.
  - Qt's 'writes the data member QPointer<QPlainTextDocumentLayout>
    QPlainTextEditPrivate::documentLayoutPtr': a data member of a type Python
    has no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 26 functions Qt declares: 1 cannot be called and cannot be called
  through the meta-object and cannot be copied; 1 leans on 'vtable for
  QPlainTextEditControl', which Qt's source does not mark for use from
  outside Qt and has no code for that could be taken.

  What to expect
  --------------

  - The C++ QPlainTextEditPrivate is created at the first use, not by
    'QPlainTextEditPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPlainTextEditPrivate.
  - Each name of Qt's QPlainTextEditPrivate that has no cute function yet,
    'modificationChanged', holds a function that raises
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
  __qt_class__ = 'QPlainTextEditPrivate'

  #  A C++ QPlainTextEditPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QPlainTextEditPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPlainTextEditPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  autoScrollDragPos = Field()
  placeholderText = Field()
  control = Field()
  topLineFracture = Field()
  pageUpDownLastCursorY = Field()
  lineWrap = Field()
  wordWrap = Field()
  originalOffsetY = Field()
  topLine = Field()
  tabChangesFocus = Field()
  showCursorOnInitialShow = Field()
  backgroundVisible = Field()
  centerOnScroll = Field()
  inDrag = Field()
  clickCausedFocus = Field()
  pageUpDownLastCursorYIsValid = Field()
  placeholderTextShown = Field()
  documentLayoutPtr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @autoScrollDragPos.GET
  def _getAutoScrollDragPos(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint QPlainTextEditPrivate::autoScrollDragPos'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QPlainTextEditPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPoint QPlainTextEditPrivate::autoScrollDragPos
    address = self.uglySide.call(
        'ritual_get_21QPlainTextEditPrivate17autoScrollDragPos',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @placeholderText.GET
  def _getPlaceholderText(self) -> str:
    """
    Reads Qt's data member 'QString QPlainTextEditPrivate::placeholderText'.
    """
    #  reads the data member QString QPlainTextEditPrivate::placeholderText
    return self.uglySide.call(
        'ritual_get_21QPlainTextEditPrivate15placeholderText',
    )

  @control.GET
  def _getControl(self) -> Optional[QPlainTextEditControl]:
    """
    Reads Qt's data member 'QPlainTextEditControl *
    QPlainTextEditPrivate::control'.
    """
    #  reads the data member QPlainTextEditControl *
    #      QPlainTextEditPrivate::control
    address = self.uglySide.call(
        'ritual_get_21QPlainTextEditPrivate7control',
    )
    from . import QPlainTextEditControl
    return QPlainTextEditControl._cuteAt(address)

  @topLineFracture.GET
  def _getTopLineFracture(self) -> float:
    """
    Reads Qt's data member 'qreal QPlainTextEditPrivate::topLineFracture'.
    """
    #  reads the data member qreal QPlainTextEditPrivate::topLineFracture
    return self.uglySide.call(
        'ritual_get_21QPlainTextEditPrivate15topLineFracture',
    )

  @pageUpDownLastCursorY.GET
  def _getPageUpDownLastCursorY(self) -> float:
    """
    Reads Qt's data member 'qreal
    QPlainTextEditPrivate::pageUpDownLastCursorY'.
    """
    #  reads the data member qreal
    #      QPlainTextEditPrivate::pageUpDownLastCursorY
    return self.uglySide.call(
        'ritual_get_21QPlainTextEditPrivate21pageUpDownLastCursorY',
    )

  @lineWrap.GET
  def _getLineWrap(self) -> QPlainTextEdit.LineWrapMode:
    """
    Reads Qt's data member 'QPlainTextEdit::LineWrapMode
    QPlainTextEditPrivate::lineWrap'.
    """
    #  reads the data member QPlainTextEdit::LineWrapMode
    #      QPlainTextEditPrivate::lineWrap
    return QPlainTextEdit.LineWrapMode(self.uglySide.call(
        'ritual_get_21QPlainTextEditPrivate8lineWrap',
    ))

  @wordWrap.GET
  def _getWordWrap(self) -> QTextOption.WrapMode:
    """
    Reads Qt's data member 'QTextOption::WrapMode
    QPlainTextEditPrivate::wordWrap'.
    """
    #  reads the data member QTextOption::WrapMode
    #      QPlainTextEditPrivate::wordWrap
    return QTextOption.WrapMode(self.uglySide.call(
        'ritual_get_21QPlainTextEditPrivate8wordWrap',
    ))

  @originalOffsetY.GET
  def _getOriginalOffsetY(self) -> int:
    """
    Reads Qt's data member 'int QPlainTextEditPrivate::originalOffsetY'.
    """
    #  reads the data member int QPlainTextEditPrivate::originalOffsetY
    return self.uglySide.call(
        'ritual_get_21QPlainTextEditPrivate15originalOffsetY',
    )

  @topLine.GET
  def _getTopLine(self) -> int:
    """
    Reads Qt's data member 'int QPlainTextEditPrivate::topLine'.
    """
    #  reads the data member int QPlainTextEditPrivate::topLine
    return self.uglySide.call('ritual_get_21QPlainTextEditPrivate7topLine')

  @tabChangesFocus.GET
  def _getTabChangesFocus(self) -> int:
    """
    Reads Qt's data member 'uint QPlainTextEditPrivate::tabChangesFocus'.
    """
    #  reads the data member uint QPlainTextEditPrivate::tabChangesFocus
    return self.uglySide.call(
        'ritual_get_21QPlainTextEditPrivate15tabChangesFocus',
    )

  @showCursorOnInitialShow.GET
  def _getShowCursorOnInitialShow(self) -> int:
    """
    Reads Qt's data member 'uint
    QPlainTextEditPrivate::showCursorOnInitialShow'.
    """
    #  reads the data member uint
    #      QPlainTextEditPrivate::showCursorOnInitialShow
    return self.uglySide.call(
        'ritual_get_21QPlainTextEditPrivate23showCursorOnInitialShow',
    )

  @backgroundVisible.GET
  def _getBackgroundVisible(self) -> int:
    """
    Reads Qt's data member 'uint QPlainTextEditPrivate::backgroundVisible'.
    """
    #  reads the data member uint QPlainTextEditPrivate::backgroundVisible
    return self.uglySide.call(
        'ritual_get_21QPlainTextEditPrivate17backgroundVisible',
    )

  @centerOnScroll.GET
  def _getCenterOnScroll(self) -> int:
    """
    Reads Qt's data member 'uint QPlainTextEditPrivate::centerOnScroll'.
    """
    #  reads the data member uint QPlainTextEditPrivate::centerOnScroll
    return self.uglySide.call(
        'ritual_get_21QPlainTextEditPrivate14centerOnScroll',
    )

  @inDrag.GET
  def _getInDrag(self) -> int:
    """
    Reads Qt's data member 'uint QPlainTextEditPrivate::inDrag'.
    """
    #  reads the data member uint QPlainTextEditPrivate::inDrag
    return self.uglySide.call('ritual_get_21QPlainTextEditPrivate6inDrag')

  @clickCausedFocus.GET
  def _getClickCausedFocus(self) -> int:
    """
    Reads Qt's data member 'uint QPlainTextEditPrivate::clickCausedFocus'.
    """
    #  reads the data member uint QPlainTextEditPrivate::clickCausedFocus
    return self.uglySide.call(
        'ritual_get_21QPlainTextEditPrivate16clickCausedFocus',
    )

  @pageUpDownLastCursorYIsValid.GET
  def _getPageUpDownLastCursorYIsValid(self) -> int:
    """
    Reads Qt's data member 'uint
    QPlainTextEditPrivate::pageUpDownLastCursorYIsValid'.
    """
    #  reads the data member uint
    #      QPlainTextEditPrivate::pageUpDownLastCursorYIsValid
    return self.uglySide.call(
        'ritual_get_21QPlainTextEditPrivate28pageUpDownLastCursorYIsValid',
    )

  @placeholderTextShown.GET
  def _getPlaceholderTextShown(self) -> int:
    """
    Reads Qt's data member 'uint
    QPlainTextEditPrivate::placeholderTextShown'.
    """
    #  reads the data member uint QPlainTextEditPrivate::placeholderTextShown
    return self.uglySide.call(
        'ritual_get_21QPlainTextEditPrivate20placeholderTextShown',
    )

  @documentLayoutPtr.GET
  def _getDocumentLayoutPtr(self) -> Optional[QPlainTextDocumentLayout]:
    """
    Reads Qt's data member 'QPointer<QPlainTextDocumentLayout>
    QPlainTextEditPrivate::documentLayoutPtr'.
    """
    #  reads the data member QPointer<QPlainTextDocumentLayout>
    #      QPlainTextEditPrivate::documentLayoutPtr
    address = self.uglySide.call(
        'ritual_get_21QPlainTextEditPrivate17documentLayoutPtr',
    )
    from . import QPlainTextDocumentLayout
    return QPlainTextDocumentLayout._cuteAt(address)

  @overload(QPoint)
  def mapToContents(self, point: QPoint) -> QPoint:
    """
    Calls Qt's 'QPoint QPlainTextEditPrivate::mapToContents(const QPoint
    &point) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaintexteditprivate.html#mapToContents

    Parameters
    ----------

    point : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint QPlainTextEditPrivate::mapToContents(const QPoint &point) const
    address = self.uglySide.call(
        'ritual_ZNK21QPlainTextEditPrivate13mapToContentsERK6QPoint',
        self._valueOf(point),
    )
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  def horizontalOffset(self) -> int:
    """
    Calls Qt's 'int QPlainTextEditPrivate::horizontalOffset() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaintexteditprivate.html#horizontalOffset
    """
    #  int QPlainTextEditPrivate::horizontalOffset() const
    return self.uglySide.call(
        'ritual_ZNK21QPlainTextEditPrivate16horizontalOffsetEv',
    )

  @overload(int, int)
  def verticalOffset(self, topBlock: int, topLine: int) -> float:
    """
    Calls Qt's 'qreal QPlainTextEditPrivate::verticalOffset(int topBlock, int
    topLine) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaintexteditprivate.html#verticalOffset

    Parameters
    ----------

    topBlock : int
      Passed on as it is.

    topLine : int
      Passed on as it is.
    """
    #  qreal QPlainTextEditPrivate::verticalOffset(int topBlock, int topLine)
    #      const
    return self.uglySide.call(
        'ritual_ZNK21QPlainTextEditPrivate14verticalOffsetEii',
        topBlock, topLine,
    )

  @overload()
  def verticalOffset(self) -> float:
    """
    Calls Qt's 'qreal QPlainTextEditPrivate::verticalOffset() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaintexteditprivate.html#verticalOffset
    """
    #  qreal QPlainTextEditPrivate::verticalOffset() const
    return self.uglySide.call(
        'ritual_ZNK21QPlainTextEditPrivate14verticalOffsetEv',
    )

  def placeHolderTextToBeShown(self) -> bool:
    """
    Calls Qt's 'bool QPlainTextEditPrivate::placeHolderTextToBeShown()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaintexteditprivate.html
    """
    #  bool QPlainTextEditPrivate::placeHolderTextToBeShown() const
    return self.uglySide.call(
        'ritual_ZNK21QPlainTextEditPrivate24placeHolderTextToBeShownEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @autoScrollDragPos.SET
  def _setAutoScrollDragPos(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint
    QPlainTextEditPrivate::autoScrollDragPos'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('autoScrollDragPos', value, QPoint)
    #  writes the data member QPoint QPlainTextEditPrivate::autoScrollDragPos
    self.uglySide.call(
        'ritual_set_21QPlainTextEditPrivate17autoScrollDragPos',
        self._valueOf(value),
    )

  @placeholderText.SET
  def _setPlaceholderText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QPlainTextEditPrivate::placeholderText'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('placeholderText', value, str)
    #  writes the data member QString QPlainTextEditPrivate::placeholderText
    self.uglySide.call(
        'ritual_set_21QPlainTextEditPrivate15placeholderText', value,
    )

  @control.SET
  def _setControl(self, value: QPlainTextEditControl) -> None:
    """
    Writes Qt's data member 'QPlainTextEditControl *
    QPlainTextEditPrivate::control'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QPlainTextEditControl
    if not isinstance(value, (QPlainTextEditControl, NoneType)):
      raise TypeException('control', value, QPlainTextEditControl, NoneType)
    #  writes the data member QPlainTextEditControl *
    #      QPlainTextEditPrivate::control
    self.uglySide.call(
        'ritual_set_21QPlainTextEditPrivate7control', self._addressOf(value),
    )

  @topLineFracture.SET
  def _setTopLineFracture(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QPlainTextEditPrivate::topLineFracture'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('topLineFracture', value, int, float)
    #  writes the data member qreal QPlainTextEditPrivate::topLineFracture
    self.uglySide.call(
        'ritual_set_21QPlainTextEditPrivate15topLineFracture', value,
    )

  @pageUpDownLastCursorY.SET
  def _setPageUpDownLastCursorY(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QPlainTextEditPrivate::pageUpDownLastCursorY'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('pageUpDownLastCursorY', value, int, float)
    #  writes the data member qreal
    #      QPlainTextEditPrivate::pageUpDownLastCursorY
    self.uglySide.call(
        'ritual_set_21QPlainTextEditPrivate21pageUpDownLastCursorY', value,
    )

  @lineWrap.SET
  def _setLineWrap(self, value: QPlainTextEdit.LineWrapMode) -> None:
    """
    Writes Qt's data member 'QPlainTextEdit::LineWrapMode
    QPlainTextEditPrivate::lineWrap'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QPlainTextEdit.LineWrapMode):
      raise TypeException('lineWrap', value, QPlainTextEdit.LineWrapMode)
    #  writes the data member QPlainTextEdit::LineWrapMode
    #      QPlainTextEditPrivate::lineWrap
    self.uglySide.call(
        'ritual_set_21QPlainTextEditPrivate8lineWrap', value.value,
    )

  @wordWrap.SET
  def _setWordWrap(self, value: QTextOption.WrapMode) -> None:
    """
    Writes Qt's data member 'QTextOption::WrapMode
    QPlainTextEditPrivate::wordWrap'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QTextOption.WrapMode):
      raise TypeException('wordWrap', value, QTextOption.WrapMode)
    #  writes the data member QTextOption::WrapMode
    #      QPlainTextEditPrivate::wordWrap
    self.uglySide.call(
        'ritual_set_21QPlainTextEditPrivate8wordWrap', value.value,
    )

  @originalOffsetY.SET
  def _setOriginalOffsetY(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPlainTextEditPrivate::originalOffsetY'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('originalOffsetY', value, int)
    #  writes the data member int QPlainTextEditPrivate::originalOffsetY
    self.uglySide.call(
        'ritual_set_21QPlainTextEditPrivate15originalOffsetY', value,
    )

  @topLine.SET
  def _setTopLine(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPlainTextEditPrivate::topLine'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('topLine', value, int)
    #  writes the data member int QPlainTextEditPrivate::topLine
    self.uglySide.call('ritual_set_21QPlainTextEditPrivate7topLine', value)

  @tabChangesFocus.SET
  def _setTabChangesFocus(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QPlainTextEditPrivate::tabChangesFocus'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('tabChangesFocus', value, int)
    #  writes the data member uint QPlainTextEditPrivate::tabChangesFocus
    self.uglySide.call(
        'ritual_set_21QPlainTextEditPrivate15tabChangesFocus', value,
    )

  @showCursorOnInitialShow.SET
  def _setShowCursorOnInitialShow(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QPlainTextEditPrivate::showCursorOnInitialShow'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('showCursorOnInitialShow', value, int)
    #  writes the data member uint
    #      QPlainTextEditPrivate::showCursorOnInitialShow
    self.uglySide.call(
        'ritual_set_21QPlainTextEditPrivate23showCursorOnInitialShow', value,
    )

  @backgroundVisible.SET
  def _setBackgroundVisible(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QPlainTextEditPrivate::backgroundVisible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('backgroundVisible', value, int)
    #  writes the data member uint QPlainTextEditPrivate::backgroundVisible
    self.uglySide.call(
        'ritual_set_21QPlainTextEditPrivate17backgroundVisible', value,
    )

  @centerOnScroll.SET
  def _setCenterOnScroll(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QPlainTextEditPrivate::centerOnScroll'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('centerOnScroll', value, int)
    #  writes the data member uint QPlainTextEditPrivate::centerOnScroll
    self.uglySide.call(
        'ritual_set_21QPlainTextEditPrivate14centerOnScroll', value,
    )

  @inDrag.SET
  def _setInDrag(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QPlainTextEditPrivate::inDrag'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('inDrag', value, int)
    #  writes the data member uint QPlainTextEditPrivate::inDrag
    self.uglySide.call('ritual_set_21QPlainTextEditPrivate6inDrag', value)

  @clickCausedFocus.SET
  def _setClickCausedFocus(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QPlainTextEditPrivate::clickCausedFocus'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('clickCausedFocus', value, int)
    #  writes the data member uint QPlainTextEditPrivate::clickCausedFocus
    self.uglySide.call(
        'ritual_set_21QPlainTextEditPrivate16clickCausedFocus', value,
    )

  @pageUpDownLastCursorYIsValid.SET
  def _setPageUpDownLastCursorYIsValid(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QPlainTextEditPrivate::pageUpDownLastCursorYIsValid'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pageUpDownLastCursorYIsValid', value, int)
    #  writes the data member uint
    #      QPlainTextEditPrivate::pageUpDownLastCursorYIsValid
    self.uglySide.call(
        'ritual_set_21QPlainTextEditPrivate28pageUpDownLastCursorYIsValid',
        value,
    )

  @placeholderTextShown.SET
  def _setPlaceholderTextShown(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QPlainTextEditPrivate::placeholderTextShown'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('placeholderTextShown', value, int)
    #  writes the data member uint
    #      QPlainTextEditPrivate::placeholderTextShown
    self.uglySide.call(
        'ritual_set_21QPlainTextEditPrivate20placeholderTextShown', value,
    )

  @overload(int)
  @overload(int, int)
  def setTopLine(self, visualTopLine: int, dx: int = 0) -> None:
    """
    Calls Qt's 'void QPlainTextEditPrivate::setTopLine(int visualTopLine, int
    dx)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaintexteditprivate.html#setTopLine

    Parameters
    ----------

    visualTopLine : int
      Passed on as it is.

    dx : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  void QPlainTextEditPrivate::setTopLine(int visualTopLine, int dx)
    self.uglySide.call(
        'ritual_ZN21QPlainTextEditPrivate10setTopLineEii', visualTopLine, dx,
    )

  @overload(int, int)
  @overload(int, int, int)
  def setTopBlock(
      self,
      newTopBlock: int,
      newTopLine: int,
      dx: int = 0,
  ) -> None:
    """
    Calls Qt's 'void QPlainTextEditPrivate::setTopBlock(int newTopBlock, int
    newTopLine, int dx)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaintexteditprivate.html#setTopBlock

    Parameters
    ----------

    newTopBlock : int
      Passed on as it is.

    newTopLine : int
      Passed on as it is.

    dx : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  void QPlainTextEditPrivate::setTopBlock(int newTopBlock, int
    #      newTopLine, int dx)
    self.uglySide.call(
        'ritual_ZN21QPlainTextEditPrivate11setTopBlockEiii',
        newTopBlock, newTopLine, dx,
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
    'QPlainTextEditPrivate::QPlainTextEditPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaintexteditprivate.html#QPlainTextEditPrivate
    """
    #  QPlainTextEditPrivate::QPlainTextEditPrivate()
    self._noteCreation(QPlainTextEditPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN21QPlainTextEditPrivateC1Ev',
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

  def q_func(self) -> Optional[QPlainTextEdit]:
    """
    Calls Qt's 'QPlainTextEdit *QPlainTextEditPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qplaintexteditprivate.html#q_func

    Returns
    -------

    Optional[QPlainTextEdit]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPlainTextEdit *QPlainTextEditPrivate::q_func()
    address = self.uglySide.call('ritual_ZN21QPlainTextEditPrivate6q_funcEv')
    return QPlainTextEdit._cuteAt(address)

  @overload(QRectF)
  def repaintContents(self, contentsRect: QRectF) -> None:
    """
    Calls Qt's 'void QPlainTextEditPrivate::repaintContents(const QRectF
    &contentsRect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaintexteditprivate.html#repaintContents

    Parameters
    ----------

    contentsRect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QPlainTextEditPrivate::repaintContents(const QRectF
    #      &contentsRect)
    self.uglySide.call(
        'ritual_ZN21QPlainTextEditPrivate15repaintContentsERK6QRectF',
        self._valueOf(contentsRect),
    )

  def updatePlaceholderVisibility(self) -> None:
    """
    Calls Qt's 'void QPlainTextEditPrivate::updatePlaceholderVisibility()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaintexteditprivate.html
    """
    #  void QPlainTextEditPrivate::updatePlaceholderVisibility()
    self.uglySide.call(
        'ritual_ZN21QPlainTextEditPrivate27updatePlaceholderVisibilityEv',
    )

  def adjustScrollbars(self) -> None:
    """
    Calls Qt's 'void QPlainTextEditPrivate::adjustScrollbars()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaintexteditprivate.html#adjustScrollbars
    """
    #  void QPlainTextEditPrivate::adjustScrollbars()
    self.uglySide.call(
        'ritual_ZN21QPlainTextEditPrivate16adjustScrollbarsEv',
    )

  @overload(int)
  def verticalScrollbarActionTriggered(self, action: int) -> None:
    """
    Calls Qt's 'void
    QPlainTextEditPrivate::verticalScrollbarActionTriggered(int action)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaintexteditprivate.html

    Parameters
    ----------

    action : int
      Passed on as it is.
    """
    #  void QPlainTextEditPrivate::verticalScrollbarActionTriggered(int
    #      action)
    self.uglySide.call(
        'ritual_ZN21QPlainTextEditPrivate32verticalScrollbarActionTriggered'
        'Ei',
        action,
    )

  def ensureViewportLayouted(self) -> None:
    """
    Calls Qt's 'void QPlainTextEditPrivate::ensureViewportLayouted()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaintexteditprivate.html#ensureViewportLayouted
    """
    #  void QPlainTextEditPrivate::ensureViewportLayouted()
    self.uglySide.call(
        'ritual_ZN21QPlainTextEditPrivate22ensureViewportLayoutedEv',
    )

  def relayoutDocument(self) -> None:
    """
    Calls Qt's 'void QPlainTextEditPrivate::relayoutDocument()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaintexteditprivate.html#relayoutDocument
    """
    #  void QPlainTextEditPrivate::relayoutDocument()
    self.uglySide.call(
        'ritual_ZN21QPlainTextEditPrivate16relayoutDocumentEv',
    )

  @overload(QTextCursor.MoveOperation, QTextCursor.MoveMode)
  @overload(QTextCursor.MoveOperation, QTextCursor.MoveMode, bool)
  def pageUpDown(
      self,
      op: QTextCursor.MoveOperation,
      moveMode: QTextCursor.MoveMode,
      moveCursor: bool = True,
  ) -> None:
    """
    Calls Qt's 'void
    QPlainTextEditPrivate::pageUpDown(QTextCursor::MoveOperation op,
    QTextCursor::MoveMode moveMode, bool moveCursor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaintexteditprivate.html#pageUpDown

    Parameters
    ----------

    op : QTextCursor.MoveOperation
      Passed on as its number.

    moveMode : QTextCursor.MoveMode
      Passed on as its number.

    moveCursor : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QPlainTextEditPrivate::pageUpDown(QTextCursor::MoveOperation op,
    #      QTextCursor::MoveMode moveMode, bool moveCursor)
    self.uglySide.call(
        'ritual_ZN21QPlainTextEditPrivate10pageUpDownEN11QTextCursor13MoveO'
        'perationENS0_8MoveModeEb',
        op.value, moveMode.value, moveCursor,
    )

  @overload(QEvent)
  @overload(NoneType)
  def sendControlEvent(self, e: Optional[QEvent]) -> None:
    """
    Calls Qt's 'void QPlainTextEditPrivate::sendControlEvent(QEvent *e)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaintexteditprivate.html#sendControlEvent

    Parameters
    ----------

    e : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QPlainTextEditPrivate::sendControlEvent(QEvent *e)
    self.uglySide.call(
        'ritual_ZN21QPlainTextEditPrivate16sendControlEventEP6QEvent',
        self._addressOf(e),
    )

  def updateDefaultTextOption(self) -> None:
    """
    Calls Qt's 'void QPlainTextEditPrivate::updateDefaultTextOption()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaintexteditprivate.html#updateDefaultTextOption
    """
    #  void QPlainTextEditPrivate::updateDefaultTextOption()
    self.uglySide.call(
        'ritual_ZN21QPlainTextEditPrivate23updateDefaultTextOptionEv',
    )

  @overload(int, bool)
  @overload(int, bool, bool)
  def ensureVisible(
      self,
      position: int,
      center: bool,
      forceCenter: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QPlainTextEditPrivate::ensureVisible(int position, bool
    center, bool forceCenter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaintexteditprivate.html#ensureVisible

    Parameters
    ----------

    position : int
      Passed on as it is.

    center : bool
      Passed on as it is.

    forceCenter : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QPlainTextEditPrivate::ensureVisible(int position, bool center,
    #      bool forceCenter)
    self.uglySide.call(
        'ritual_ZN21QPlainTextEditPrivate13ensureVisibleEibb',
        position, center, forceCenter,
    )

  @overload()
  @overload(bool)
  def ensureCursorVisible(self, center: bool = False) -> None:
    """
    Calls Qt's 'void QPlainTextEditPrivate::ensureCursorVisible(bool
    center)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaintexteditprivate.html#ensureCursorVisible

    Parameters
    ----------

    center : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QPlainTextEditPrivate::ensureCursorVisible(bool center)
    self.uglySide.call(
        'ritual_ZN21QPlainTextEditPrivate19ensureCursorVisibleEb', center,
    )

  def updateViewport(self) -> None:
    """
    Calls Qt's 'void QPlainTextEditPrivate::updateViewport()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaintexteditprivate.html#updateViewport
    """
    #  void QPlainTextEditPrivate::updateViewport()
    self.uglySide.call('ritual_ZN21QPlainTextEditPrivate14updateViewportEv')

  @overload(str)
  @overload(str, Qt.TextFormat)
  def append(
      self,
      text: str,
      format: Qt.TextFormat = Qt.TextFormat.AutoText,
  ) -> None:
    """
    Calls Qt's 'void QPlainTextEditPrivate::append(const QString &text,
    Qt::TextFormat format)'.

    Qt's own words: https://doc.qt.io/qt-6/qplaintexteditprivate.html#append

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    format : Qt.TextFormat
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.TextFormat.AutoText.
    """
    #  void QPlainTextEditPrivate::append(const QString &text, Qt::TextFormat
    #      format)
    self.uglySide.call(
        'ritual_ZN21QPlainTextEditPrivate6appendERK7QStringN2Qt10TextFormat'
        'E',
        text, format.value,
    )

  def cursorPositionChanged(self) -> None:
    """
    Calls Qt's 'void QPlainTextEditPrivate::cursorPositionChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaintexteditprivate.html#cursorPositionChanged
    """
    #  void QPlainTextEditPrivate::cursorPositionChanged()
    self.uglySide.call(
        'ritual_ZN21QPlainTextEditPrivate21cursorPositionChangedEv',
    )

  @staticmethod
  def modificationChanged(*__, **_) -> Never:
    """
    Qt's 'void QPlainTextEditPrivate::modificationChanged(bool a0)': cannot
    be called and cannot be called through the meta-object and cannot be
    copied: no header file has its code, Qt's source does not mark it or its
    class for use from outside Qt or writes it 'inline' or nowhere, and it is
    no signal, slot or invokable function giving back nothing, of a class
    built on QObject, and Qt's source has no code for it that could be told
    from the rest.
    """
    raise NotImplementedError(
        "'QPlainTextEditPrivate.modificationChanged' has no cute function "
        "yet. Qt's 'void QPlainTextEditPrivate::modificationChanged(bool "
        "a0)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")
