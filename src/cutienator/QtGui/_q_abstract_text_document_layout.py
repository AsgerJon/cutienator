"""
QAbstractTextDocumentLayout binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qabstracttextdocumentlayout.h, Qt 6.12.0. Changes made here are
#  lost, save 'PaintContext.selections', written by hand on 2026-12-22, and
#  'registerHandler', 'unregisterHandler', 'handlerForObject', written by
#  hand on 2026-12-23, and '_needInlineObject' and where it is asked, written
#  by hand on 2026-12-26, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import AbstractCute, CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QPointF, QRectF, QSizeF
  from . import QPaintDevice, QPainter, QTextBlock, QTextCharFormat
  from . import QTextDocument, QTextFormat, QTextFrame, QTextInlineObject
  from . import QTextObjectInterface
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPaintDevice = WAIT['QPaintDevice']
  QPainter = WAIT['QPainter']
  QPointF = WAIT['QPointF']
  QRectF = WAIT['QRectF']
  QSizeF = WAIT['QSizeF']
  QTextBlock = WAIT['QTextBlock']
  QTextDocument = WAIT['QTextDocument']
  QTextFormat = WAIT['QTextFormat']
  QTextFrame = WAIT['QTextFrame']
  QTextInlineObject = WAIT['QTextInlineObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractTextDocumentLayout(QObject):
  """
  The cute side of Qt's QAbstractTextDocumentLayout: a plain Python object
  standing in front of one C++ QAbstractTextDocumentLayout.

  It is built on the cute 'QObject', as Qt's QAbstractTextDocumentLayout is
  built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QAbstractTextDocumentLayout that has a ritual and
  that Python can call so far, 28 names in all: 'metaObject', 'tr', 'draw',
  'hitTest', 'anchorAt', 'imageAt', 'formatAt', 'blockWithMarkerAt',
  'pageCount', 'documentSize', 'frameBoundingRect', 'blockBoundingRect',
  'setPaintDevice', 'paintDevice', 'document', 'registerHandler',
  'unregisterHandler', 'handlerForObject', 'update', 'updateBlock',
  'documentSizeChanged', 'pageCountChanged', 'documentChanged',
  'resizeInlineObject', 'positionInlineObject', 'drawInlineObject',
  'formatIndex', 'format'. It can be made from Python, in 1 way; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QAbstractTextDocumentLayout::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int QAbstractTextDocumentLayout::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QAbstractTextDocumentLayout::~QAbstractTextDocumentLayout()': the
    destructor: Python never removes a C++ QAbstractTextDocumentLayout.

  What has no ritual
  ------------------

  5 of the 37 functions Qt declares: 5 not a gap.

  What to expect
  --------------

  - The C++ QAbstractTextDocumentLayout is created by
    'QAbstractTextDocumentLayout(...)' at once, as Qt watches it from then
    on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - Python never removes the C++ QAbstractTextDocumentLayout.
  - Qt tells when it has removed the C++ QAbstractTextDocumentLayout. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The classes Qt writes inside QAbstractTextDocumentLayout, each a class
  #  in here as in C++.

  class PaintContext(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QAbstractTextDocumentLayout::PaintContext: a plain
    Python object standing in front of one C++
    QAbstractTextDocumentLayout::PaintContext.

    C++ hands a QAbstractTextDocumentLayout::PaintContext around as a copy,
    so every C++ QAbstractTextDocumentLayout::PaintContext behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QAbstractTextDocumentLayout::PaintContext yet. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QAbstractTextDocumentLayout::PaintContext that Python can read are
    attributes, 4 in all: 'cursorPosition', 'palette', 'clip', 'selections';
    see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QAbstractTextDocumentLayout::PaintContext::~PaintContext()': the
      destructor: Python removes its C++
      QAbstractTextDocumentLayout::PaintContext by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QAbstractTextDocumentLayout::PaintContext is created by
      'QAbstractTextDocumentLayout::PaintContext(...)' at once where it is
      handed a cute object, a list, a map or memory, which Qt reads as it is
      then, as C++ does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QAbstractTextDocumentLayout::PaintContext back
      gives a copy the ritual made for Python, in a new cute
      QAbstractTextDocumentLayout::PaintContext.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QAbstractTextDocumentLayout::PaintContext'

    #  Qt's '~QAbstractTextDocumentLayout::PaintContext()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QAbstractTextDocumentLayout::PaintContext behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN27QAbstractTextDocumentLayout12PaintContextD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QAbstractTextDocumentLayout::PaintContext,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    cursorPosition = Field()
    palette = Field()
    clip = Field()
    selections = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @cursorPosition.GET
    def _getCursorPosition(self) -> int:
      """
      Reads Qt's data member 'int
      QAbstractTextDocumentLayout::PaintContext::cursorPosition'.
      """
      #  reads the data member int
      #      QAbstractTextDocumentLayout::PaintContext::cursorPosition
      return self.uglySide.call(
          'ritual_get_27QAbstractTextDocumentLayout12PaintContext14cursorPo'
          'sition',
      )

    @palette.GET
    def _getPalette(self) -> QPalette:
      """
      Reads Qt's data member 'QPalette
      QAbstractTextDocumentLayout::PaintContext::palette' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QAbstractTextDocumentLayout::PaintContext. It keeps this
      object alive while it is held.
      """
      #  reads the data member QPalette
      #      QAbstractTextDocumentLayout::PaintContext::palette
      address = self.uglySide.call(
          'ritual_get_27QAbstractTextDocumentLayout12PaintContext7palette',
      )
      from . import QPalette
      return QPalette._cuteInside(address, self)

    @clip.GET
    def _getClip(self) -> QRectF:
      """
      Reads Qt's data member 'QRectF
      QAbstractTextDocumentLayout::PaintContext::clip' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QAbstractTextDocumentLayout::PaintContext. It keeps this
      object alive while it is held.
      """
      #  reads the data member QRectF
      #      QAbstractTextDocumentLayout::PaintContext::clip
      address = self.uglySide.call(
          'ritual_get_27QAbstractTextDocumentLayout12PaintContext4clip',
      )
      from ..QtCore import QRectF
      return QRectF._cuteInside(address, self)

    @selections.GET
    def _getSelections(self) -> QList[Selection]:
      """
      Reads Qt's data member 'QList<Selection>
      QAbstractTextDocumentLayout::PaintContext::selections' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QAbstractTextDocumentLayout::PaintContext. It keeps this
      object alive while it is held.
      """
      #  reads the data member QList<Selection>
      #      QAbstractTextDocumentLayout::PaintContext::selections
      address = self.uglySide.call(
          'ritual_get_27QAbstractTextDocumentLayout12PaintContext10selectio'
          'ns',
      )
      Selection = QAbstractTextDocumentLayout.Selection
      return QList[Selection]._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @cursorPosition.SET
    def _setCursorPosition(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QAbstractTextDocumentLayout::PaintContext::cursorPosition'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('cursorPosition', value, int)
      #  writes the data member int
      #      QAbstractTextDocumentLayout::PaintContext::cursorPosition
      self.uglySide.call(
          'ritual_set_27QAbstractTextDocumentLayout12PaintContext14cursorPo'
          'sition',
          value,
      )

    @palette.SET
    def _setPalette(self, value: QPalette) -> None:
      """
      Writes Qt's data member 'QPalette
      QAbstractTextDocumentLayout::PaintContext::palette'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from . import QPalette
      if not isinstance(value, QPalette):
        raise TypeException('palette', value, QPalette)
      #  writes the data member QPalette
      #      QAbstractTextDocumentLayout::PaintContext::palette
      self.uglySide.call(
          'ritual_set_27QAbstractTextDocumentLayout12PaintContext7palette',
          self._valueOf(value),
      )

    @clip.SET
    def _setClip(self, value: QRectF) -> None:
      """
      Writes Qt's data member 'QRectF
      QAbstractTextDocumentLayout::PaintContext::clip'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QRectF
      if not isinstance(value, QRectF):
        raise TypeException('clip', value, QRectF)
      #  writes the data member QRectF
      #      QAbstractTextDocumentLayout::PaintContext::clip
      self.uglySide.call(
          'ritual_set_27QAbstractTextDocumentLayout12PaintContext4clip',
          self._valueOf(value),
      )

    @selections.SET
    def _setSelections(self, value: QList[Selection]) -> None:
      """
      Writes Qt's data member 'QList<Selection>
      QAbstractTextDocumentLayout::PaintContext::selections'. A list of
      Python is made a list of Qt first. Anything but what the member holds
      is refused with 'TypeException'.
      """
      Selection = QAbstractTextDocumentLayout.Selection
      if isinstance(value, (list, tuple)):
        value = QList[Selection](value)
      if not isinstance(value, QList[Selection]):
        raise TypeException('selections', value, QList[Selection])
      #  writes the data member QList<Selection>
      #      QAbstractTextDocumentLayout::PaintContext::selections
      self.uglySide.call(
          'ritual_set_27QAbstractTextDocumentLayout12PaintContext10selectio'
          'ns',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> PaintContext:
      """
      Gives a new QAbstractTextDocumentLayout::PaintContext made by Qt's copy
      constructor: a C++ QAbstractTextDocumentLayout::PaintContext of its
      own, which Python owns, holding what this one holds.
      """
      return QAbstractTextDocumentLayout.PaintContext(self)

    def __deepcopy__(self, memo: dict) -> PaintContext:
      """As '__copy__': C++ copies a QAbstractTextDocumentLayout::PaintContext whole."""
      return QAbstractTextDocumentLayout.PaintContext(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QAbstractTextDocumentLayout::PaintContext::PaintContext()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qabstracttextdocumentlayout-paintcontext.html
      """
      #  QAbstractTextDocumentLayout::PaintContext::PaintContext()
      self._noteCreation(
          QAbstractTextDocumentLayout.PaintContext, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN27QAbstractTextDocumentLayout12PaintContextC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QAbstractTextDocumentLayout.PaintContext,
    ) -> None:
      """
      Calls Qt's
      'QAbstractTextDocumentLayout::PaintContext::PaintContext(const
      QAbstractTextDocumentLayout::PaintContext &other)' at once, as C++
      does: Qt reads what it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qabstracttextdocumentlayout-paintcontext.html

      Parameters
      ----------

      other : QAbstractTextDocumentLayout.PaintContext
        Passed on as a value: Qt reads the C++
        QAbstractTextDocumentLayout::PaintContext, which stays Python's own.
      """
      #  QAbstractTextDocumentLayout::PaintContext::PaintContext(const
      #      QAbstractTextDocumentLayout::PaintContext &other)
      self._noteCreation(
          QAbstractTextDocumentLayout.PaintContext, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN27QAbstractTextDocumentLayout12PaintContextC1ERKS0_',
              self._valueOf(other),
          ))
      self._getUglySide()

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

  class Selection(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QAbstractTextDocumentLayout::Selection: a plain
    Python object standing in front of one C++
    QAbstractTextDocumentLayout::Selection.

    C++ hands a QAbstractTextDocumentLayout::Selection around as a copy, so
    every C++ QAbstractTextDocumentLayout::Selection behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QAbstractTextDocumentLayout::Selection yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QAbstractTextDocumentLayout::Selection that Python can read are
    attributes, 2 in all: 'cursor', 'format'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QAbstractTextDocumentLayout::Selection::~Selection()': the
      destructor: Python removes its C++
      QAbstractTextDocumentLayout::Selection by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QAbstractTextDocumentLayout::Selection is created by
      'QAbstractTextDocumentLayout::Selection(...)' at once where it is
      handed a cute object, a list, a map or memory, which Qt reads as it is
      then, as C++ does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QAbstractTextDocumentLayout::Selection back gives a
      copy the ritual made for Python, in a new cute
      QAbstractTextDocumentLayout::Selection.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QAbstractTextDocumentLayout::Selection'

    #  Qt's '~QAbstractTextDocumentLayout::Selection()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QAbstractTextDocumentLayout::Selection behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN27QAbstractTextDocumentLayout9SelectionD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QAbstractTextDocumentLayout::Selection, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    cursor = Field()
    format = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @cursor.GET
    def _getCursor(self) -> QTextCursor:
      """
      Reads Qt's data member 'QTextCursor
      QAbstractTextDocumentLayout::Selection::cursor' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QAbstractTextDocumentLayout::Selection. It keeps this object alive
      while it is held.
      """
      #  reads the data member QTextCursor
      #      QAbstractTextDocumentLayout::Selection::cursor
      address = self.uglySide.call(
          'ritual_get_27QAbstractTextDocumentLayout9Selection6cursor',
      )
      from . import QTextCursor
      return QTextCursor._cuteInside(address, self)

    @format.GET
    def _getFormat(self) -> QTextCharFormat:
      """
      Reads Qt's data member 'QTextCharFormat
      QAbstractTextDocumentLayout::Selection::format' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QAbstractTextDocumentLayout::Selection. It keeps this object alive
      while it is held.
      """
      #  reads the data member QTextCharFormat
      #      QAbstractTextDocumentLayout::Selection::format
      address = self.uglySide.call(
          'ritual_get_27QAbstractTextDocumentLayout9Selection6format',
      )
      from . import QTextCharFormat
      return QTextCharFormat._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @cursor.SET
    def _setCursor(self, value: QTextCursor) -> None:
      """
      Writes Qt's data member 'QTextCursor
      QAbstractTextDocumentLayout::Selection::cursor'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QTextCursor
      if not isinstance(value, QTextCursor):
        raise TypeException('cursor', value, QTextCursor)
      #  writes the data member QTextCursor
      #      QAbstractTextDocumentLayout::Selection::cursor
      self.uglySide.call(
          'ritual_set_27QAbstractTextDocumentLayout9Selection6cursor',
          self._valueOf(value),
      )

    @format.SET
    def _setFormat(self, value: QTextCharFormat) -> None:
      """
      Writes Qt's data member 'QTextCharFormat
      QAbstractTextDocumentLayout::Selection::format'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QTextCharFormat
      if not isinstance(value, QTextCharFormat):
        raise TypeException('format', value, QTextCharFormat)
      #  writes the data member QTextCharFormat
      #      QAbstractTextDocumentLayout::Selection::format
      self.uglySide.call(
          'ritual_set_27QAbstractTextDocumentLayout9Selection6format',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Selection:
      """
      Gives a new QAbstractTextDocumentLayout::Selection made by Qt's copy
      constructor: a C++ QAbstractTextDocumentLayout::Selection of its own,
      which Python owns, holding what this one holds.
      """
      return QAbstractTextDocumentLayout.Selection(self)

    def __deepcopy__(self, memo: dict) -> Selection:
      """As '__copy__': C++ copies a QAbstractTextDocumentLayout::Selection whole."""
      return QAbstractTextDocumentLayout.Selection(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QAbstractTextDocumentLayout::Selection::Selection()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qabstracttextdocumentlayout-selection.html
      """
      #  QAbstractTextDocumentLayout::Selection::Selection()
      self._noteCreation(
          QAbstractTextDocumentLayout.Selection, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN27QAbstractTextDocumentLayout9SelectionC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QAbstractTextDocumentLayout.Selection) -> None:
      """
      Calls Qt's 'QAbstractTextDocumentLayout::Selection::Selection(const
      QAbstractTextDocumentLayout::Selection &other)' at once, as C++ does:
      Qt reads what it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qabstracttextdocumentlayout-selection.html

      Parameters
      ----------

      other : QAbstractTextDocumentLayout.Selection
        Passed on as a value: Qt reads the C++
        QAbstractTextDocumentLayout::Selection, which stays Python's own.
      """
      #  QAbstractTextDocumentLayout::Selection::Selection(const
      #      QAbstractTextDocumentLayout::Selection &other)
      self._noteCreation(
          QAbstractTextDocumentLayout.Selection, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN27QAbstractTextDocumentLayout9SelectionC1ERKS0_',
              self._valueOf(other),
          ))
      self._getUglySide()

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

  #  Qt's 'QList<QAbstractTextDocumentLayout::Selection>': the list of
  #  QAbstractTextDocumentLayout::Selection, which 'QList[Selection]' gives.
  #  It is made here, so that there is one as soon as there can be a
  #  QAbstractTextDocumentLayout::Selection.
  QList.createSpecialization(
      Selection, 'value',
      make='ritual_list_make_QAbstractTextDocumentLayout__Selection',
      add='ritual_list_add_QAbstractTextDocumentLayout__Selection',
      size='ritual_list_size_QAbstractTextDocumentLayout__Selection',
      at='ritual_list_at_QAbstractTextDocumentLayout__Selection',
      drop='ritual_list_drop_QAbstractTextDocumentLayout__Selection',
  )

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
    Calls Qt's 'QString QAbstractTextDocumentLayout::tr(const char *s, const
    char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracttextdocumentlayout.html#tr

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
    #  QString QAbstractTextDocumentLayout::tr(const char *s, const char *c,
    #      int n)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN27QAbstractTextDocumentLayout2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractTextDocumentLayout'
  #  The signals Qt declares in QAbstractTextDocumentLayout, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = (
      'update', 'updateBlock', 'documentSizeChanged', 'pageCountChanged',
  )

  #  A C++ QAbstractTextDocumentLayout Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractTextDocumentLayout'

  #  The functions Qt calls itself that QAbstractTextDocumentLayout is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'draw': (
          ('_ZN27QAbstractTextDocumentLayout4drawEP8QPainterRKNS_12PaintCon'
           'textE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QPainter'),
               ('address', 'value',
                'QtGui:QAbstractTextDocumentLayout.PaintContext'),
           )),
      ),
      'hitTest': (
          ('_ZNK27QAbstractTextDocumentLayout7hitTestERK7QPointFN2Qt15HitTe'
           'stAccuracyE',
           ('int', 'number', ''),
           (
               ('address', 'value', 'QtCore:QPointF'),
               ('int', 'enum', 'QtCore:Qt.HitTestAccuracy'),
           )),
      ),
      'pageCount': (
          ('_ZNK27QAbstractTextDocumentLayout9pageCountEv',
           ('int', 'number', ''),
           ()),
      ),
      'documentSize': (
          ('_ZNK27QAbstractTextDocumentLayout12documentSizeEv',
           ('address', 'value', 'QtCore:QSizeF'),
           ()),
      ),
      'frameBoundingRect': (
          ('_ZNK27QAbstractTextDocumentLayout17frameBoundingRectEP10QTextFr'
           'ame',
           ('address', 'value', 'QtCore:QRectF'),
           (
               ('address', 'address', 'QtGui:QTextFrame'),
           )),
      ),
      'blockBoundingRect': (
          ('_ZNK27QAbstractTextDocumentLayout17blockBoundingRectERK10QTextB'
           'lock',
           ('address', 'value', 'QtCore:QRectF'),
           (
               ('address', 'value', 'QtGui:QTextBlock'),
           )),
      ),
      'documentChanged': (
          ('_ZN27QAbstractTextDocumentLayout15documentChangedEiii',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
               ('int', 'number', ''),
               ('int', 'number', ''),
           )),
      ),
      'resizeInlineObject': (
          ('_ZN27QAbstractTextDocumentLayout18resizeInlineObjectE17QTextInl'
           'ineObjectiRK11QTextFormat',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtGui:QTextInlineObject'),
               ('int', 'number', ''),
               ('address', 'value', 'QtGui:QTextFormat'),
           )),
      ),
      'positionInlineObject': (
          ('_ZN27QAbstractTextDocumentLayout20positionInlineObjectE17QTextI'
           'nlineObjectiRK11QTextFormat',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtGui:QTextInlineObject'),
               ('int', 'number', ''),
               ('address', 'value', 'QtGui:QTextFormat'),
           )),
      ),
      'drawInlineObject': (
          ('_ZN27QAbstractTextDocumentLayout16drawInlineObjectEP8QPainterRK'
           '6QRectF17QTextInlineObjectiRK11QTextFormat',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QPainter'),
               ('address', 'value', 'QtCore:QRectF'),
               ('address', 'value', 'QtGui:QTextInlineObject'),
               ('int', 'number', ''),
               ('address', 'value', 'QtGui:QTextFormat'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QAbstractTextDocumentLayout::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracttextdocumentlayout.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QAbstractTextDocumentLayout::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK27QAbstractTextDocumentLayout10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(QPointF, Qt.HitTestAccuracy)
  @AbstractCute
  def hitTest(self, point: QPointF, accuracy: Qt.HitTestAccuracy) -> int:
    """
    Qt's 'int QAbstractTextDocumentLayout::hitTest(const QPointF &point,
    Qt::HitTestAccuracy accuracy) const', an abstract method: a class built
    on QAbstractTextDocumentLayout writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracttextdocumentlayout.html#hitTest

    Parameters
    ----------

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    accuracy : Qt.HitTestAccuracy
      Passed on as its number.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractTextDocumentLayout, as 'super().hitTest(point, accuracy)': Qt
      has no 'hitTest' of its own to run.
    """
    #  int QAbstractTextDocumentLayout::hitTest(const QPointF &point,
    #      Qt::HitTestAccuracy accuracy) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractTextDocumentLayout has no 'hitTest' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK27QAbstractTextDocumentLayout7hitTestERK7QPointFN2Qt15Hi'
        'tTestAccuracyE',
        self._valueOf(point), accuracy.value,
    )

  @overload(QPointF)
  def anchorAt(self, pos: QPointF) -> str:
    """
    Calls Qt's 'QString QAbstractTextDocumentLayout::anchorAt(const QPointF
    &pos) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracttextdocumentlayout.html#anchorAt

    Parameters
    ----------

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QAbstractTextDocumentLayout::anchorAt(const QPointF &pos)
    #      const
    return self.uglySide.call(
        'ritual_ZNK27QAbstractTextDocumentLayout8anchorAtERK7QPointF',
        self._valueOf(pos),
    )

  @overload(QPointF)
  def imageAt(self, pos: QPointF) -> str:
    """
    Calls Qt's 'QString QAbstractTextDocumentLayout::imageAt(const QPointF
    &pos) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracttextdocumentlayout.html#imageAt

    Parameters
    ----------

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QAbstractTextDocumentLayout::imageAt(const QPointF &pos) const
    return self.uglySide.call(
        'ritual_ZNK27QAbstractTextDocumentLayout7imageAtERK7QPointF',
        self._valueOf(pos),
    )

  @overload(QPointF)
  def formatAt(self, pos: QPointF) -> QTextFormat:
    """
    Calls Qt's 'QTextFormat QAbstractTextDocumentLayout::formatAt(const
    QPointF &pos) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracttextdocumentlayout.html#formatAt

    Parameters
    ----------

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    Returns
    -------

    QTextFormat
      A new cute QTextFormat around the copy Qt gave back. Python owns it.
    """
    #  QTextFormat QAbstractTextDocumentLayout::formatAt(const QPointF &pos)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK27QAbstractTextDocumentLayout8formatAtERK7QPointF',
        self._valueOf(pos),
    )
    from . import QTextFormat
    return QTextFormat._cuteOwning(address)

  @overload(QPointF)
  def blockWithMarkerAt(self, pos: QPointF) -> QTextBlock:
    """
    Calls Qt's 'QTextBlock
    QAbstractTextDocumentLayout::blockWithMarkerAt(const QPointF &pos)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracttextdocumentlayout.html#blockWithMarkerAt

    Parameters
    ----------

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    Returns
    -------

    QTextBlock
      A new cute QTextBlock around the copy Qt gave back. Python owns it.
    """
    #  QTextBlock QAbstractTextDocumentLayout::blockWithMarkerAt(const
    #      QPointF &pos) const
    address = self.uglySide.call(
        'ritual_ZNK27QAbstractTextDocumentLayout17blockWithMarkerAtERK7QPoi'
        'ntF',
        self._valueOf(pos),
    )
    from . import QTextBlock
    return QTextBlock._cuteOwning(address)

  @AbstractCute
  def pageCount(self) -> int:
    """
    Qt's 'int QAbstractTextDocumentLayout::pageCount() const', an abstract
    method: a class built on QAbstractTextDocumentLayout writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracttextdocumentlayout.html#pageCount

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractTextDocumentLayout, as 'super().pageCount()': Qt has no
      'pageCount' of its own to run.
    """
    #  int QAbstractTextDocumentLayout::pageCount() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractTextDocumentLayout has no 'pageCount' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK27QAbstractTextDocumentLayout9pageCountEv',
    )

  @AbstractCute
  def documentSize(self) -> QSizeF:
    """
    Qt's 'QSizeF QAbstractTextDocumentLayout::documentSize() const', an
    abstract method: a class built on QAbstractTextDocumentLayout writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracttextdocumentlayout.html#documentSize

    Returns
    -------

    QSizeF
      A new cute QSizeF around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractTextDocumentLayout, as 'super().documentSize()': Qt has no
      'documentSize' of its own to run.
    """
    #  QSizeF QAbstractTextDocumentLayout::documentSize() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractTextDocumentLayout has no 'documentSize'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK27QAbstractTextDocumentLayout12documentSizeEv',
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteOwning(address)

  @overload(QTextFrame)
  @overload(NoneType)
  @AbstractCute
  def frameBoundingRect(self, frame: Optional[QTextFrame]) -> QRectF:
    """
    Qt's 'QRectF QAbstractTextDocumentLayout::frameBoundingRect(QTextFrame
    *frame) const', an abstract method: a class built on
    QAbstractTextDocumentLayout writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracttextdocumentlayout.html#frameBoundingRect

    Parameters
    ----------

    frame : Optional[QTextFrame]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractTextDocumentLayout, as 'super().frameBoundingRect(frame)': Qt
      has no 'frameBoundingRect' of its own to run.
    """
    #  QRectF QAbstractTextDocumentLayout::frameBoundingRect(QTextFrame
    #      *frame) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractTextDocumentLayout has no
      'frameBoundingRect' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK27QAbstractTextDocumentLayout17frameBoundingRectEP10QTex'
        'tFrame',
        self._addressOf(frame),
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  @overload(QTextBlock)
  @AbstractCute
  def blockBoundingRect(self, block: QTextBlock) -> QRectF:
    """
    Qt's 'QRectF QAbstractTextDocumentLayout::blockBoundingRect(const
    QTextBlock &block) const', an abstract method: a class built on
    QAbstractTextDocumentLayout writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracttextdocumentlayout.html#blockBoundingRect

    Parameters
    ----------

    block : QTextBlock
      Passed on as a value: Qt reads the C++ QTextBlock, which stays Python's
      own.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractTextDocumentLayout, as 'super().blockBoundingRect(block)': Qt
      has no 'blockBoundingRect' of its own to run.
    """
    #  QRectF QAbstractTextDocumentLayout::blockBoundingRect(const QTextBlock
    #      &block) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractTextDocumentLayout has no
      'blockBoundingRect' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK27QAbstractTextDocumentLayout17blockBoundingRectERK10QTe'
        'xtBlock',
        self._valueOf(block),
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def paintDevice(self) -> Optional[QPaintDevice]:
    """
    Calls Qt's 'QPaintDevice *QAbstractTextDocumentLayout::paintDevice()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracttextdocumentlayout.html#paintDevice

    Returns
    -------

    Optional[QPaintDevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPaintDevice *QAbstractTextDocumentLayout::paintDevice() const
    address = self.uglySide.call(
        'ritual_ZNK27QAbstractTextDocumentLayout11paintDeviceEv',
    )
    from . import QPaintDevice
    return QPaintDevice._cuteAt(address)

  def document(self) -> Optional[QTextDocument]:
    """
    Calls Qt's 'QTextDocument *QAbstractTextDocumentLayout::document()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracttextdocumentlayout.html#document

    Returns
    -------

    Optional[QTextDocument]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextDocument *QAbstractTextDocumentLayout::document() const
    address = self.uglySide.call(
        'ritual_ZNK27QAbstractTextDocumentLayout8documentEv',
    )
    from . import QTextDocument
    return QTextDocument._cuteAt(address)

  @overload(int)
  def handlerForObject(
      self,
      objectType: int,
  ) -> Optional[QTextObjectInterface]:
    """
    Calls Qt's 'QTextObjectInterface
    *QAbstractTextDocumentLayout::handlerForObject(int objectType) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracttextdocumentlayout.html#handlerForObject

    Parameters
    ----------

    objectType : int
      Passed on as it is.

    Returns
    -------

    Optional[QTextObjectInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextObjectInterface
    #      *QAbstractTextDocumentLayout::handlerForObject(int objectType)
    #      const
    #  By a ritual by hand, which gives an object of the program itself; see
    #  'registerHandler' (2026-12-23, the ledger's P222).
    address = self.uglySide.call(
        'ritual_cute_text_object_handler', objectType)
    from . import QTextObjectInterface
    return QTextObjectInterface._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QPaintDevice)
  @overload(NoneType)
  def setPaintDevice(self, device: Optional[QPaintDevice]) -> None:
    """
    Calls Qt's 'void QAbstractTextDocumentLayout::setPaintDevice(QPaintDevice
    *device)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracttextdocumentlayout.html#setPaintDevice

    Parameters
    ----------

    device : Optional[QPaintDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractTextDocumentLayout::setPaintDevice(QPaintDevice *device)
    self.uglySide.call(
        'ritual_ZN27QAbstractTextDocumentLayout14setPaintDeviceEP12QPaintDe'
        'vice',
        self._addressOf(device, 'QPaintDevice'),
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

  @overload(QTextDocument)
  def __init__(self, doc: QTextDocument) -> None:
    """
    Calls Qt's
    'QAbstractTextDocumentLayout::QAbstractTextDocumentLayout(QTextDocument
    *doc)' at once: Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracttextdocumentlayout.html

    Parameters
    ----------

    doc : QTextDocument
      Passed on as the address of its C++ object.
    """
    #  QAbstractTextDocumentLayout::QAbstractTextDocumentLayout(QTextDocument
    #      *doc)
    self._noteCreation(QAbstractTextDocumentLayout, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN27QAbstractTextDocumentLayoutC1EP13QTextDocument',
        self._addressOf(doc),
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

  @overload(QPainter, PaintContext)
  @AbstractCute
  def draw(self, painter: QPainter, context: PaintContext) -> None:
    """
    Qt's 'void QAbstractTextDocumentLayout::draw(QPainter *painter, const
    PaintContext &context)', an abstract method: a class built on
    QAbstractTextDocumentLayout writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracttextdocumentlayout.html#draw

    Parameters
    ----------

    painter : QPainter
      Passed on as the address of its C++ object.

    context : PaintContext
      Passed on as a value: Qt reads the C++
      QAbstractTextDocumentLayout::PaintContext, which stays Python's own.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractTextDocumentLayout, as 'super().draw(painter, context)': Qt
      has no 'draw' of its own to run.
    """
    #  void QAbstractTextDocumentLayout::draw(QPainter *painter, const
    #      PaintContext &context)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractTextDocumentLayout has no 'draw' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN27QAbstractTextDocumentLayout4drawEP8QPainterRKNS_12Paint'
        'ContextE',
        self._addressOf(painter), self._valueOf(context),
    )

  @overload(int, QObject)
  @overload(int, NoneType)
  def registerHandler(
      self,
      objectType: int,
      component: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void QAbstractTextDocumentLayout::registerHandler(int
    objectType, QObject *component)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracttextdocumentlayout.html#registerHandler

    Parameters
    ----------

    objectType : int
      Passed on as it is.

    component : Optional[QObject]
      What draws them: an object of a class of the program built on both, as
      'class Star(QObject, QTextObjectInterface)', which writes
      'intrinsicSize' and 'drawObject'. None is passed on as no object, and
      Qt then does nothing.

    Raises
    ------

    TypeError
      'component' is no QTextObjectInterface: Qt passes over such a one
      without a word, and nothing would be drawn. Written by hand on
      2026-12-23 (the ledger's P222).
    """
    #  void QAbstractTextDocumentLayout::registerHandler(int objectType,
    #      QObject *component)
    self.uglySide.call(
        'ritual_ZN27QAbstractTextDocumentLayout15registerHandlerEiP7QObject',
        objectType, self._addressOf(component),
    )
    if component is None:
      return
    #  Called for what cutienator notes of an object Qt goes on using; Qt
    #  does nothing there for one whose QTextObjectInterface is an object
    #  apart.
    drawing = component._halfAs('QTextObjectInterface')
    if drawing is component:
      drawing = None
    if not self.uglySide.call(
        'ritual_cute_text_object_register', objectType,
        component._addressAs('QObject'), self._giveAddress(drawing)):
      infoSpec = """A '%s' is no QTextObjectInterface, and Qt would draw
      nothing by it: build its class on both, as 'class Star(QObject,
      QTextObjectInterface)'."""
      info = infoSpec % type(component).__name__
      raise TypeError(' '.join(info.split()))

  @overload(int)
  @overload(int, QObject)
  @overload(int, NoneType)
  def unregisterHandler(
      self,
      objectType: int,
      component: Optional[QObject] = None,
  ) -> None:
    """
    Calls Qt's 'void QAbstractTextDocumentLayout::unregisterHandler(int
    objectType, QObject *component)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracttextdocumentlayout.html#unregisterHandler

    Parameters
    ----------

    objectType : int
      Passed on as it is.

    component : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void QAbstractTextDocumentLayout::unregisterHandler(int objectType,
    #      QObject *component)
    self.uglySide.call(
        'ritual_ZN27QAbstractTextDocumentLayout17unregisterHandlerEiP7QObje'
        'ct',
        objectType, self._addressOf(component),
    )
    if component is not None:
      #  By what Qt was given for it; see 'registerHandler'.
      self.uglySide.call(
          'ritual_cute_text_object_unregister', objectType,
          component._addressAs('QObject'))

  @overload()
  @overload(QRectF)
  def update(self, a0: Optional[QRectF] = None) -> None:
    """
    Calls Qt's 'void QAbstractTextDocumentLayout::update(const QRectF &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracttextdocumentlayout.html#update

    Parameters
    ----------

    a0 : Optional[QRectF]
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own. May be left out, as in Qt: a new 'QRectF(0.0, 0.0, 1000000000.0,
      1000000000.0)' is then passed on.
    """
    #  void QAbstractTextDocumentLayout::update(const QRectF &a0)
    if a0 is None:
      from ..QtCore import QRectF
      a0 = QRectF(0.0, 0.0, 1000000000.0, 1000000000.0)
    self.uglySide.call(
        'ritual_ZN27QAbstractTextDocumentLayout6updateERK6QRectF',
        self._valueOf(a0),
    )

  @overload(QTextBlock)
  def updateBlock(self, block: QTextBlock) -> None:
    """
    Calls Qt's 'void QAbstractTextDocumentLayout::updateBlock(const
    QTextBlock &block)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracttextdocumentlayout.html#updateBlock

    Parameters
    ----------

    block : QTextBlock
      Passed on as a value: Qt reads the C++ QTextBlock, which stays Python's
      own.
    """
    #  void QAbstractTextDocumentLayout::updateBlock(const QTextBlock &block)
    self.uglySide.call(
        'ritual_ZN27QAbstractTextDocumentLayout11updateBlockERK10QTextBlock',
        self._valueOf(block),
    )

  @overload(QSizeF)
  def documentSizeChanged(self, newSize: QSizeF) -> None:
    """
    Calls Qt's 'void QAbstractTextDocumentLayout::documentSizeChanged(const
    QSizeF &newSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracttextdocumentlayout.html

    Parameters
    ----------

    newSize : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.
    """
    #  void QAbstractTextDocumentLayout::documentSizeChanged(const QSizeF
    #      &newSize)
    self.uglySide.call(
        'ritual_ZN27QAbstractTextDocumentLayout19documentSizeChangedERK6QSi'
        'zeF',
        self._valueOf(newSize),
    )

  @overload(int)
  def pageCountChanged(self, newPages: int) -> None:
    """
    Calls Qt's 'void QAbstractTextDocumentLayout::pageCountChanged(int
    newPages)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracttextdocumentlayout.html#pageCountChanged

    Parameters
    ----------

    newPages : int
      Passed on as it is.
    """
    #  void QAbstractTextDocumentLayout::pageCountChanged(int newPages)
    self.uglySide.call(
        'ritual_ZN27QAbstractTextDocumentLayout16pageCountChangedEi',
        newPages,
    )

  @overload(int, int, int)
  @AbstractCute
  def documentChanged(
      self,
      from_: int,
      charsRemoved: int,
      charsAdded: int,
  ) -> None:
    """
    Qt's 'void QAbstractTextDocumentLayout::documentChanged(int from, int
    charsRemoved, int charsAdded)', an abstract method: a class built on
    QAbstractTextDocumentLayout writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracttextdocumentlayout.html#documentChanged

    Parameters
    ----------

    from_ : int
      Passed on as it is.

    charsRemoved : int
      Passed on as it is.

    charsAdded : int
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractTextDocumentLayout, as 'super().documentChanged(from_,
      charsRemoved, charsAdded)': Qt has no 'documentChanged' of its own to
      run.
    """
    #  void QAbstractTextDocumentLayout::documentChanged(int from, int
    #      charsRemoved, int charsAdded)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractTextDocumentLayout has no
      'documentChanged' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN27QAbstractTextDocumentLayout15documentChangedEiii',
        from_, charsRemoved, charsAdded,
    )

  @staticmethod
  def _needInlineObject(item: QTextInlineObject) -> None:
    """Refuses a 'QTextInlineObject()' that stands for no object in a line,
    which Qt reads without a look. Written by hand on 2026-12-26 (the
    ledger's P330)."""
    if not item.isValid():
      infoSpec = """This QTextInlineObject stands for no object in a line of
      text: Qt hands one that does to these functions as it lays out."""
      raise ValueError(' '.join(infoSpec.split()))

  @overload(QTextInlineObject, int, QTextFormat)
  def resizeInlineObject(
      self,
      item: QTextInlineObject,
      posInDocument: int,
      format: QTextFormat,
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractTextDocumentLayout::resizeInlineObject(QTextInlineObject item,
    int posInDocument, const QTextFormat &format)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracttextdocumentlayout.html

    Parameters
    ----------

    item : QTextInlineObject
      Passed on as a value: Qt reads the C++ QTextInlineObject, which stays
      Python's own.

    posInDocument : int
      Passed on as it is.

    format : QTextFormat
      Passed on as a value: Qt reads the C++ QTextFormat, which stays
      Python's own.
    """
    #  void QAbstractTextDocumentLayout::resizeInlineObject(QTextInlineObject
    #      item, int posInDocument, const QTextFormat &format)
    self._needInlineObject(item)
    ritual = (
        'ritual_ZN27QAbstractTextDocumentLayout18resizeInlineObjectE17QText'
        'InlineObjectiRK11QTextFormat')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QAbstractTextDocumentLayout18resizeInlineObjectE1'
          '7QTextInlineObjectiRK11QTextFormat')
    self.uglySide.call(
        ritual, self._valueOf(item), posInDocument, self._valueOf(format),
    )

  @overload(QTextInlineObject, int, QTextFormat)
  def positionInlineObject(
      self,
      item: QTextInlineObject,
      posInDocument: int,
      format: QTextFormat,
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractTextDocumentLayout::positionInlineObject(QTextInlineObject item,
    int posInDocument, const QTextFormat &format)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracttextdocumentlayout.html

    Parameters
    ----------

    item : QTextInlineObject
      Passed on as a value: Qt reads the C++ QTextInlineObject, which stays
      Python's own.

    posInDocument : int
      Passed on as it is.

    format : QTextFormat
      Passed on as a value: Qt reads the C++ QTextFormat, which stays
      Python's own.
    """
    #  void QAbstractTextDocumentLayout::positionInlineObject(
    #      QTextInlineObject item, int posInDocument, const QTextFormat
    #      &format)
    self._needInlineObject(item)
    ritual = (
        'ritual_ZN27QAbstractTextDocumentLayout20positionInlineObjectE17QTe'
        'xtInlineObjectiRK11QTextFormat')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QAbstractTextDocumentLayout20positionInlineObject'
          'E17QTextInlineObjectiRK11QTextFormat')
    self.uglySide.call(
        ritual, self._valueOf(item), posInDocument, self._valueOf(format),
    )

  @overload(QPainter, QRectF, QTextInlineObject, int, QTextFormat)
  def drawInlineObject(
      self,
      painter: QPainter,
      rect: QRectF,
      object: QTextInlineObject,
      posInDocument: int,
      format: QTextFormat,
  ) -> None:
    """
    Calls Qt's 'void QAbstractTextDocumentLayout::drawInlineObject(QPainter
    *painter, const QRectF &rect, QTextInlineObject object, int
    posInDocument, const QTextFormat &format)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracttextdocumentlayout.html#drawInlineObject

    Parameters
    ----------

    painter : QPainter
      Passed on as the address of its C++ object.

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    object : QTextInlineObject
      Passed on as a value: Qt reads the C++ QTextInlineObject, which stays
      Python's own.

    posInDocument : int
      Passed on as it is.

    format : QTextFormat
      Passed on as a value: Qt reads the C++ QTextFormat, which stays
      Python's own.
    """
    #  void QAbstractTextDocumentLayout::drawInlineObject(QPainter *painter,
    #      const QRectF &rect, QTextInlineObject object, int posInDocument,
    #      const QTextFormat &format)
    self._needInlineObject(object)
    ritual = (
        'ritual_ZN27QAbstractTextDocumentLayout16drawInlineObjectEP8QPainte'
        'rRK6QRectF17QTextInlineObjectiRK11QTextFormat')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QAbstractTextDocumentLayout16drawInlineObjectEP8Q'
          'PainterRK6QRectF17QTextInlineObjectiRK11QTextFormat')
    self.uglySide.call(
        ritual,
        self._addressOf(painter), self._valueOf(rect), self._valueOf(object),
        posInDocument, self._valueOf(format),
    )

  @overload(int)
  def formatIndex(self, pos: int) -> int:
    """
    Calls Qt's 'int QAbstractTextDocumentLayout::formatIndex(int pos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracttextdocumentlayout.html#formatIndex

    Parameters
    ----------

    pos : int
      Passed on as it is.
    """
    #  int QAbstractTextDocumentLayout::formatIndex(int pos)
    return self.uglySide.call(
        'ritual_ZN27QAbstractTextDocumentLayout11formatIndexEi', pos,
    )

  @overload(int)
  def format(self, pos: int) -> QTextCharFormat:
    """
    Calls Qt's 'QTextCharFormat QAbstractTextDocumentLayout::format(int
    pos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstracttextdocumentlayout.html#format

    Parameters
    ----------

    pos : int
      Passed on as it is.

    Returns
    -------

    QTextCharFormat
      A new cute QTextCharFormat around the copy Qt gave back. Python owns
      it.
    """
    #  QTextCharFormat QAbstractTextDocumentLayout::format(int pos)
    address = self.uglySide.call(
        'ritual_ZN27QAbstractTextDocumentLayout6formatEi', pos,
    )
    from . import QTextCharFormat
    return QTextCharFormat._cuteOwning(address)
