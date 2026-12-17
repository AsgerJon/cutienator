"""
QTextLayout binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qtextlayout.h, Qt 6.12.0. Changes made here are lost, save
#  '__doc__', '__engine_side__', '__block_place__', 'engine', 'lineAt',
#  'lineForTextPosition', 'createLine', 'endLayout', 'leftCursorPosition',
#  'rightCursorPosition', '__init__', '_cuteOf', '_getUglySide',
#  '_requireLaying', '_requireMovable', written by hand on 2026-12-17, and
#  '__own_block__', '_getUglySide', '__init__', '_cuteOf', written by hand on
#  2026-12-17, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import weakref
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList
from ._text_part import TextPart

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional

  from ..QtCore import QPointF, QRectF
  from . import QFont, QGlyphRun, QPaintDevice, QPainter, QRawFont
  from . import QTextBlock, QTextEngine, QTextLine, QTextOption
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QFont = WAIT['QFont']
  QPaintDevice = WAIT['QPaintDevice']
  QPainter = WAIT['QPainter']
  QPointF = WAIT['QPointF']
  QRawFont = WAIT['QRawFont']
  QRectF = WAIT['QRectF']
  QTextBlock = WAIT['QTextBlock']
  QTextOption = WAIT['QTextOption']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTextLayout(TextPart, metaclass=MetaCute):
  """
  The cute side of Qt's QTextLayout: a plain Python object standing in front
  of one C++ QTextLayout.

  Nothing of Qt takes a QTextLayout over once a program made it, so the C++
  QTextLayout behind a cute one a program made is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes, and its destructor runs then, as it does in C++ at the end of a
  block. One handed to Qt by its address is Python's no more, and is never
  removed by Python.

  What exists
  -----------

  Every function of Qt's QTextLayout that has a ritual and that Python can
  call so far, 38 names in all: 'setFont', 'font', 'setRawFont', 'setText',
  'text', 'setTextOption', 'textOption', 'setPreeditArea',
  'preeditAreaPosition', 'preeditAreaText', 'setFormats', 'formats',
  'clearFormats', 'setCacheEnabled', 'cacheEnabled', 'setCursorMoveStyle',
  'cursorMoveStyle', 'beginLayout', 'endLayout', 'clearLayout', 'createLine',
  'lineCount', 'lineAt', 'lineForTextPosition', 'isValidCursorPosition',
  'nextCursorPosition', 'previousCursorPosition', 'leftCursorPosition',
  'rightCursorPosition', 'draw', 'drawCursor', 'position', 'setPosition',
  'boundingRect', 'minimumWidth', 'maximumWidth', 'glyphRuns', 'setFlags'. It
  can be made from Python, in 4 ways; see '__init__'.

  Written by hand on 2026-12-17, beside those: 'engine', which gives what Qt
  has behind the layout, a QTextEngine, an eldritch class.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTextLayout::~QTextLayout()': the destructor: Python removes its
    C++ QTextLayout by it, and has no other use for it.

  What has no ritual
  ------------------

  4 of the 49 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QTextLayout is created by 'QTextLayout(...)' at once where it is
    handed a cute object, a list, a map or memory, which Qt reads as it is
    then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python removes the C++ QTextLayout a program made when its cute object
    goes, unless Qt was handed its address. One Qt made and handed out is
    Qt's, and stays.
  - One of a text block, which 'QTextBlock.layout()' gives, holds its
    document; see 'TextPart'. Qt removes it with its block, as when the
    document gets another text: each use raises 'RuntimeError' then, and
    nothing reaches C++. Written by hand on 2026-12-17.
  """

  #  The enums Qt writes inside QTextLayout, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class CursorMode(CuteNum):
    """
    The enum 'QTextLayout::CursorMode' of Qt, with the 2 names Qt gives in
    it.
    """

    SkipCharacters = Kee[int](0)
    SkipWords = Kee[int](1)

  class GlyphRunRetrievalFlag(CuteFlags, number='unsigned short'):
    """
    The flags enum 'QTextLayout::GlyphRunRetrievalFlag' of Qt, with the 6
    names Qt gives in it. Qt names the type of its combinations
    'QTextLayout::GlyphRunRetrievalFlags'.
    """

    RetrieveGlyphIndexes = 0x1
    RetrieveGlyphPositions = 0x2
    RetrieveStringIndexes = 0x4
    RetrieveString = 0x8
    DefaultRetrievalFlags = 0x3
    RetrieveAll = 0xffff

  GlyphRunRetrievalFlags = GlyphRunRetrievalFlag

  #  The classes Qt writes inside QTextLayout, each a class in here as in
  #  C++.

  class FormatRange(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QTextLayout::FormatRange: a plain Python object
    standing in front of one C++ QTextLayout::FormatRange.

    C++ hands a QTextLayout::FormatRange around as a copy, so every C++
    QTextLayout::FormatRange behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QTextLayout::FormatRange that has a ritual and
    that Python can call so far, 2 names in all: '__eq__', '__ne__'. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QTextLayout::FormatRange that Python can read are attributes, 3 in all:
    'start', 'length', 'format'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QTextLayout::FormatRange::~FormatRange()': the destructor: Python
      removes its C++ QTextLayout::FormatRange by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QTextLayout::FormatRange is created by
      'QTextLayout::FormatRange(...)' at once where it is handed a cute
      object, a list, a map or memory, which Qt reads as it is then, as C++
      does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QTextLayout::FormatRange back gives a copy the
      ritual made for Python, in a new cute QTextLayout::FormatRange.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QTextLayout::FormatRange'

    #  Qt's '~QTextLayout::FormatRange()'. Naming it makes this a value
    #  class: Python owns every C++ QTextLayout::FormatRange behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN11QTextLayout11FormatRangeD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QTextLayout::FormatRange, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    start = Field()
    length = Field()
    format = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @start.GET
    def _getStart(self) -> int:
      """
      Reads Qt's data member 'int QTextLayout::FormatRange::start'.
      """
      #  reads the data member int QTextLayout::FormatRange::start
      return self.uglySide.call(
          'ritual_get_11QTextLayout11FormatRange5start',
      )

    @length.GET
    def _getLength(self) -> int:
      """
      Reads Qt's data member 'int QTextLayout::FormatRange::length'.
      """
      #  reads the data member int QTextLayout::FormatRange::length
      return self.uglySide.call(
          'ritual_get_11QTextLayout11FormatRange6length',
      )

    @format.GET
    def _getFormat(self) -> QTextCharFormat:
      """
      Reads Qt's data member 'QTextCharFormat
      QTextLayout::FormatRange::format' in place: what it gives stands for
      the member itself, and a change made through it changes this
      QTextLayout::FormatRange. It keeps this object alive while it is held.
      """
      #  reads the data member QTextCharFormat
      #      QTextLayout::FormatRange::format
      address = self.uglySide.call(
          'ritual_get_11QTextLayout11FormatRange6format',
      )
      from . import QTextCharFormat
      return QTextCharFormat._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @start.SET
    def _setStart(self, value: int) -> None:
      """
      Writes Qt's data member 'int QTextLayout::FormatRange::start'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('start', value, int)
      #  writes the data member int QTextLayout::FormatRange::start
      self.uglySide.call(
          'ritual_set_11QTextLayout11FormatRange5start', value,
      )

    @length.SET
    def _setLength(self, value: int) -> None:
      """
      Writes Qt's data member 'int QTextLayout::FormatRange::length'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('length', value, int)
      #  writes the data member int QTextLayout::FormatRange::length
      self.uglySide.call(
          'ritual_set_11QTextLayout11FormatRange6length', value,
      )

    @format.SET
    def _setFormat(self, value: QTextCharFormat) -> None:
      """
      Writes Qt's data member 'QTextCharFormat
      QTextLayout::FormatRange::format'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      from . import QTextCharFormat
      if not isinstance(value, QTextCharFormat):
        raise TypeException('format', value, QTextCharFormat)
      #  writes the data member QTextCharFormat
      #      QTextLayout::FormatRange::format
      self.uglySide.call(
          'ritual_set_11QTextLayout11FormatRange6format',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> FormatRange:
      """
      Gives a new QTextLayout::FormatRange made by Qt's copy constructor: a
      C++ QTextLayout::FormatRange of its own, which Python owns, holding
      what this one holds.
      """
      return QTextLayout.FormatRange(self)

    def __deepcopy__(self, memo: dict) -> FormatRange:
      """As '__copy__': C++ copies a QTextLayout::FormatRange whole."""
      return QTextLayout.FormatRange(self)

    @overload(THIS)
    def __eq__(self, rhs: QTextLayout.FormatRange) -> bool:
      """
      Calls Qt's 'bool operator==(const FormatRange &lhs, const FormatRange
      &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qtextlayout-formatrange.html#operator==

      Parameters
      ----------

      rhs : QTextLayout.FormatRange
        Passed on as a value: Qt reads the C++ QTextLayout::FormatRange,
        which stays Python's own.
      """
      #  bool operator==(const FormatRange &lhs, const FormatRange &rhs)
      return Rituals.callFrom(
          'QtGui', 'ritual_ZeqRKN11QTextLayout11FormatRangeES2_',
          CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
      )

    @overload.fallback
    def __eq__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(THIS)
    def __ne__(self, rhs: QTextLayout.FormatRange) -> bool:
      """
      Calls Qt's 'bool operator!=(const FormatRange &lhs, const FormatRange
      &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qtextlayout-formatrange.html#operator!=

      Parameters
      ----------

      rhs : QTextLayout.FormatRange
        Passed on as a value: Qt reads the C++ QTextLayout::FormatRange,
        which stays Python's own.
      """
      #  bool operator!=(const FormatRange &lhs, const FormatRange &rhs)
      return Rituals.callFrom(
          'QtGui', 'ritual_ZneRKN11QTextLayout11FormatRangeES2_',
          CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
      )

    @overload.fallback
    def __ne__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QTextLayout::FormatRange::FormatRange()', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtextlayout-formatrange.html#FormatRange
      """
      #  QTextLayout::FormatRange::FormatRange()
      self._noteCreation(QTextLayout.FormatRange, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN11QTextLayout11FormatRangeC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QTextLayout.FormatRange) -> None:
      """
      Calls Qt's 'QTextLayout::FormatRange::FormatRange(const
      QTextLayout::FormatRange &other)' at once, as C++ does: Qt reads what
      it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qtextlayout-formatrange.html#FormatRange

      Parameters
      ----------

      other : QTextLayout.FormatRange
        Passed on as a value: Qt reads the C++ QTextLayout::FormatRange,
        which stays Python's own.
      """
      #  QTextLayout::FormatRange::FormatRange(const QTextLayout::FormatRange
      #      &other)
      self._noteCreation(QTextLayout.FormatRange, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN11QTextLayout11FormatRangeC1ERKS0_',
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

  #  Qt's 'QList<QTextLayout::FormatRange>': the list of
  #  QTextLayout::FormatRange, which 'QList[FormatRange]' gives. It is made
  #  here, so that there is one as soon as there can be a
  #  QTextLayout::FormatRange.
  QList.createSpecialization(
      FormatRange, 'value',
      make='ritual_list_make_QTextLayout__FormatRange',
      add='ritual_list_add_QTextLayout__FormatRange',
      size='ritual_list_size_QTextLayout__FormatRange',
      at='ritual_list_at_QTextLayout__FormatRange',
      drop='ritual_list_drop_QTextLayout__FormatRange',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextLayout'

  #  What C++ makes a QTextLayout of, unasked, where a QTextLayout is taken:
  #  the one argument of each constructor Qt does not declare 'explicit'. A
  #  call given one of these where a QTextLayout is taken makes one of it;
  #  see 'CuteSpace'.
  __implicit_from__ = ('str', 'QTextBlock',)

  #  Qt's '~QTextLayout()'. C++ cannot copy the class, and nothing of Qt
  #  takes one over, so Python owns the C++ QTextLayout behind a cute one a
  #  program made, and removes it by this ritual when the cute object goes.
  __delete_ritual__ = 'ritual_ZN11QTextLayoutD1Ev'

  #  Fallback Variables

  #  Private Variables
  #  The cute object standing for the engine, held weakly; see
  #  'QTextEngine._cuteOf'.
  __engine_side__ = None
  #  For the layout of a text block: the index of the block in its document,
  #  which it keeps, and the number it had last; see '_cuteOf'.
  __block_place__ = None

  #  The block 'QTextLayout(block)' was made of, as a cute copy: Qt reads the
  #  text in it, again and again. None for any other. Written by hand on
  #  2026-12-17.
  __own_block__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def font(self) -> QFont:
    """
    Calls Qt's 'QFont QTextLayout::font() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextlayout.html#font

    Returns
    -------

    QFont
      A new cute QFont around the copy Qt gave back. Python owns it.
    """
    #  QFont QTextLayout::font() const
    address = self.uglySide.call('ritual_ZNK11QTextLayout4fontEv')
    from . import QFont
    return QFont._cuteOwning(address)

  def engine(self) -> QTextEngine:
    """
    Calls Qt's 'QTextEngine *QTextLayout::engine() const': what Qt has behind
    the layout, which measures a piece of the text and says where a line may
    break. Written by hand on 2026-12-17: QTextEngine is an eldritch class,
    which Qt hands out here.

    Qt's own words: none. Qt declares the function in its public header and
    keeps it out of its documentation.

    Returns
    -------

    QTextEngine
      The cute object standing for the engine of the layout, which goes with
      the layout and holds it.
    """
    #  QTextEngine *QTextLayout::engine() const
    address = self.uglySide.call('ritual_cute_text_layout_engine')
    from . import QTextEngine
    return QTextEngine._cuteOf(address, self)

  def text(self) -> str:
    """
    Calls Qt's 'QString QTextLayout::text() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextlayout.html#text

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QTextLayout::text() const
    return self.uglySide.call('ritual_ZNK11QTextLayout4textEv')

  def textOption(self) -> QTextOption:
    """
    Calls Qt's 'const QTextOption &QTextLayout::textOption() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextlayout.html#textOption

    Returns
    -------

    QTextOption
      A new cute QTextOption around the copy Qt gave back. Python owns it.
    """
    #  const QTextOption &QTextLayout::textOption() const
    address = self.uglySide.call('ritual_ZNK11QTextLayout10textOptionEv')
    from . import QTextOption
    return QTextOption._cuteOwning(address)

  def preeditAreaPosition(self) -> int:
    """
    Calls Qt's 'int QTextLayout::preeditAreaPosition() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextlayout.html#preeditAreaPosition
    """
    #  int QTextLayout::preeditAreaPosition() const
    return self.uglySide.call(
        'ritual_ZNK11QTextLayout19preeditAreaPositionEv',
    )

  def preeditAreaText(self) -> str:
    """
    Calls Qt's 'QString QTextLayout::preeditAreaText() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextlayout.html#preeditAreaText

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QTextLayout::preeditAreaText() const
    return self.uglySide.call('ritual_ZNK11QTextLayout15preeditAreaTextEv')

  def formats(self) -> QList[FormatRange]:
    """
    Calls Qt's 'QList<FormatRange> QTextLayout::formats() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextlayout.html#formats

    Returns
    -------

    QList[FormatRange]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<FormatRange> QTextLayout::formats() const
    address = self.uglySide.call('ritual_ZNK11QTextLayout7formatsEv')
    return QList[QTextLayout.FormatRange]._cuteOwning(address)

  def cacheEnabled(self) -> bool:
    """
    Calls Qt's 'bool QTextLayout::cacheEnabled() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextlayout.html#cacheEnabled
    """
    #  bool QTextLayout::cacheEnabled() const
    return self.uglySide.call('ritual_ZNK11QTextLayout12cacheEnabledEv')

  def cursorMoveStyle(self) -> Qt.CursorMoveStyle:
    """
    Calls Qt's 'Qt::CursorMoveStyle QTextLayout::cursorMoveStyle() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextlayout.html#cursorMoveStyle

    Returns
    -------

    Qt.CursorMoveStyle
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt.CursorMoveStyle(number)' gives.
    """
    #  Qt::CursorMoveStyle QTextLayout::cursorMoveStyle() const
    return Qt.CursorMoveStyle(self.uglySide.call(
        'ritual_ZNK11QTextLayout15cursorMoveStyleEv',
    ))

  def lineCount(self) -> int:
    """
    Calls Qt's 'int QTextLayout::lineCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextlayout.html#lineCount
    """
    #  int QTextLayout::lineCount() const
    return self.uglySide.call('ritual_ZNK11QTextLayout9lineCountEv')

  @overload(int)
  def lineAt(self, i: int) -> QTextLine:
    """
    Calls Qt's 'QTextLine QTextLayout::lineAt(int i) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextlayout.html#lineAt

    Parameters
    ----------

    i : int
      Passed on as it is.

    Returns
    -------

    QTextLine
      A new cute QTextLine around the copy Qt gave back. Python owns it.
    """
    #  QTextLine QTextLayout::lineAt(int i) const
    address = self.uglySide.call('ritual_ZNK11QTextLayout6lineAtEi', i)
    from . import QTextLine
    return QTextLine._cuteOf(address, self)

  @overload(int)
  def lineForTextPosition(self, pos: int) -> QTextLine:
    """
    Calls Qt's 'QTextLine QTextLayout::lineForTextPosition(int pos) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextlayout.html#lineForTextPosition

    Parameters
    ----------

    pos : int
      Passed on as it is.

    Returns
    -------

    QTextLine
      A new cute QTextLine around the copy Qt gave back. Python owns it.
    """
    #  QTextLine QTextLayout::lineForTextPosition(int pos) const
    address = self.uglySide.call(
        'ritual_ZNK11QTextLayout19lineForTextPositionEi', pos,
    )
    from . import QTextLine
    return QTextLine._cuteOf(address, self)

  @overload(int)
  def isValidCursorPosition(self, pos: int) -> bool:
    """
    Calls Qt's 'bool QTextLayout::isValidCursorPosition(int pos) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextlayout.html#isValidCursorPosition

    Parameters
    ----------

    pos : int
      Passed on as it is.
    """
    #  bool QTextLayout::isValidCursorPosition(int pos) const
    return self.uglySide.call(
        'ritual_ZNK11QTextLayout21isValidCursorPositionEi', pos,
    )

  @overload(int)
  @overload(int, CursorMode)
  def nextCursorPosition(
      self,
      oldPos: int,
      mode: CursorMode = CursorMode.SkipCharacters,
  ) -> int:
    """
    Calls Qt's 'int QTextLayout::nextCursorPosition(int oldPos, CursorMode
    mode) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextlayout.html#nextCursorPosition

    Parameters
    ----------

    oldPos : int
      Passed on as it is.

    mode : CursorMode
      Passed on as its number. May be left out, as in Qt: it is then
      CursorMode.SkipCharacters.
    """
    #  int QTextLayout::nextCursorPosition(int oldPos, CursorMode mode) const
    return self.uglySide.call(
        'ritual_ZNK11QTextLayout18nextCursorPositionEiNS_10CursorModeE',
        oldPos, mode.value,
    )

  @overload(int)
  @overload(int, CursorMode)
  def previousCursorPosition(
      self,
      oldPos: int,
      mode: CursorMode = CursorMode.SkipCharacters,
  ) -> int:
    """
    Calls Qt's 'int QTextLayout::previousCursorPosition(int oldPos,
    CursorMode mode) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextlayout.html#previousCursorPosition

    Parameters
    ----------

    oldPos : int
      Passed on as it is.

    mode : CursorMode
      Passed on as its number. May be left out, as in Qt: it is then
      CursorMode.SkipCharacters.
    """
    #  int QTextLayout::previousCursorPosition(int oldPos, CursorMode mode)
    #      const
    return self.uglySide.call(
        'ritual_ZNK11QTextLayout22previousCursorPositionEiNS_10CursorModeE',
        oldPos, mode.value,
    )

  @overload(int)
  def leftCursorPosition(self, oldPos: int) -> int:
    """
    Calls Qt's 'int QTextLayout::leftCursorPosition(int oldPos) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextlayout.html#leftCursorPosition

    Parameters
    ----------

    oldPos : int
      Passed on as it is.

    Raises
    ------

    RuntimeError
      The last line has no width yet, or the text is empty and there is no
      QGuiApplication. Qt would end the program.
    """
    #  int QTextLayout::leftCursorPosition(int oldPos) const
    self._requireMovable()
    return self.uglySide.call(
        'ritual_ZNK11QTextLayout18leftCursorPositionEi', oldPos,
    )

  @overload(int)
  def rightCursorPosition(self, oldPos: int) -> int:
    """
    Calls Qt's 'int QTextLayout::rightCursorPosition(int oldPos) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextlayout.html#rightCursorPosition

    Parameters
    ----------

    oldPos : int
      Passed on as it is.

    Raises
    ------

    RuntimeError
      The last line has no width yet, or the text is empty and there is no
      QGuiApplication. Qt would end the program.
    """
    #  int QTextLayout::rightCursorPosition(int oldPos) const
    self._requireMovable()
    return self.uglySide.call(
        'ritual_ZNK11QTextLayout19rightCursorPositionEi', oldPos,
    )

  def position(self) -> QPointF:
    """
    Calls Qt's 'QPointF QTextLayout::position() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextlayout.html#position

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QTextLayout::position() const
    address = self.uglySide.call('ritual_ZNK11QTextLayout8positionEv')
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def boundingRect(self) -> QRectF:
    """
    Calls Qt's 'QRectF QTextLayout::boundingRect() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextlayout.html#boundingRect

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QTextLayout::boundingRect() const
    address = self.uglySide.call('ritual_ZNK11QTextLayout12boundingRectEv')
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def minimumWidth(self) -> float:
    """
    Calls Qt's 'qreal QTextLayout::minimumWidth() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextlayout.html#minimumWidth
    """
    #  qreal QTextLayout::minimumWidth() const
    return self.uglySide.call('ritual_ZNK11QTextLayout12minimumWidthEv')

  def maximumWidth(self) -> float:
    """
    Calls Qt's 'qreal QTextLayout::maximumWidth() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextlayout.html#maximumWidth
    """
    #  qreal QTextLayout::maximumWidth() const
    return self.uglySide.call('ritual_ZNK11QTextLayout12maximumWidthEv')

  @overload(int, int, GlyphRunRetrievalFlags)
  def glyphRuns(
      self,
      from_: int,
      length: int,
      flags: GlyphRunRetrievalFlags,
  ) -> QList[QGlyphRun]:
    """
    Calls Qt's 'QList<QGlyphRun> QTextLayout::glyphRuns(int from, int length,
    GlyphRunRetrievalFlags flags) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextlayout.html#glyphRuns

    Parameters
    ----------

    from_ : int
      Passed on as it is.

    length : int
      Passed on as it is.

    flags : GlyphRunRetrievalFlags
      Passed on as its number.

    Returns
    -------

    QList[QGlyphRun]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QGlyphRun> QTextLayout::glyphRuns(int from, int length,
    #      GlyphRunRetrievalFlags flags) const
    address = self.uglySide.call(
        'ritual_ZNK11QTextLayout9glyphRunsEii6QFlagsINS_21GlyphRunRetrieval'
        'FlagEE',
        from_, length, flags.value,
    )
    from . import QGlyphRun
    return QList[QGlyphRun]._cuteOwning(address)

  @overload()
  @overload(int)
  @overload(int, int)
  def glyphRuns(self, from_: int = -1, length: int = -1) -> QList[QGlyphRun]:
    """
    Calls Qt's 'QList<QGlyphRun> QTextLayout::glyphRuns(int from, int length)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextlayout.html#glyphRuns

    Parameters
    ----------

    from_ : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    length : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    QList[QGlyphRun]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QGlyphRun> QTextLayout::glyphRuns(int from, int length) const
    address = self.uglySide.call(
        'ritual_ZNK11QTextLayout9glyphRunsEii', from_, length,
    )
    from . import QGlyphRun
    return QList[QGlyphRun]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QFont)
  def setFont(self, f: QFont) -> None:
    """
    Calls Qt's 'void QTextLayout::setFont(const QFont &f)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextlayout.html#setFont

    Parameters
    ----------

    f : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.
    """
    #  void QTextLayout::setFont(const QFont &f)
    self.uglySide.call(
        'ritual_ZN11QTextLayout7setFontERK5QFont', self._valueOf(f),
    )

  @overload(QRawFont)
  def setRawFont(self, rawFont: QRawFont) -> None:
    """
    Calls Qt's 'void QTextLayout::setRawFont(const QRawFont &rawFont)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextlayout.html#setRawFont

    Parameters
    ----------

    rawFont : QRawFont
      Passed on as a value: Qt reads the C++ QRawFont, which stays Python's
      own.
    """
    #  void QTextLayout::setRawFont(const QRawFont &rawFont)
    self.uglySide.call(
        'ritual_ZN11QTextLayout10setRawFontERK8QRawFont',
        self._valueOf(rawFont),
    )

  @overload(str)
  def setText(self, string: str) -> None:
    """
    Calls Qt's 'void QTextLayout::setText(const QString &string)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextlayout.html#setText

    Parameters
    ----------

    string : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QTextLayout::setText(const QString &string)
    self.uglySide.call('ritual_ZN11QTextLayout7setTextERK7QString', string)

  @overload(QTextOption)
  def setTextOption(self, option: QTextOption) -> None:
    """
    Calls Qt's 'void QTextLayout::setTextOption(const QTextOption &option)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextlayout.html#setTextOption

    Parameters
    ----------

    option : QTextOption
      Passed on as a value: Qt reads the C++ QTextOption, which stays
      Python's own.
    """
    #  void QTextLayout::setTextOption(const QTextOption &option)
    self.uglySide.call(
        'ritual_ZN11QTextLayout13setTextOptionERK11QTextOption',
        self._valueOf(option),
    )

  @overload(int, str)
  def setPreeditArea(self, position: int, text: str) -> None:
    """
    Calls Qt's 'void QTextLayout::setPreeditArea(int position, const QString
    &text)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextlayout.html#setPreeditArea

    Parameters
    ----------

    position : int
      Passed on as it is.

    text : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QTextLayout::setPreeditArea(int position, const QString &text)
    self.uglySide.call(
        'ritual_ZN11QTextLayout14setPreeditAreaEiRK7QString', position, text,
    )

  @overload(QList[FormatRange])
  def setFormats(self, overrides: QList[FormatRange]) -> None:
    """
    Calls Qt's 'void QTextLayout::setFormats(const QList<FormatRange>
    &overrides)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextlayout.html#setFormats

    Parameters
    ----------

    overrides : QList[FormatRange]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QTextLayout::setFormats(const QList<FormatRange> &overrides)
    self.uglySide.call(
        'ritual_ZN11QTextLayout10setFormatsERK5QListINS_11FormatRangeEE',
        self._valueOf(overrides),
    )

  @overload(bool)
  def setCacheEnabled(self, enable: bool) -> None:
    """
    Calls Qt's 'void QTextLayout::setCacheEnabled(bool enable)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextlayout.html#setCacheEnabled

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QTextLayout::setCacheEnabled(bool enable)
    self.uglySide.call('ritual_ZN11QTextLayout15setCacheEnabledEb', enable)

  @overload(Qt.CursorMoveStyle)
  def setCursorMoveStyle(self, style: Qt.CursorMoveStyle) -> None:
    """
    Calls Qt's 'void QTextLayout::setCursorMoveStyle(Qt::CursorMoveStyle
    style)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextlayout.html#setCursorMoveStyle

    Parameters
    ----------

    style : Qt.CursorMoveStyle
      Passed on as its number.
    """
    #  void QTextLayout::setCursorMoveStyle(Qt::CursorMoveStyle style)
    self.uglySide.call(
        'ritual_ZN11QTextLayout18setCursorMoveStyleEN2Qt15CursorMoveStyleE',
        style.value,
    )

  @overload(QPointF)
  def setPosition(self, p: QPointF) -> None:
    """
    Calls Qt's 'void QTextLayout::setPosition(const QPointF &p)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextlayout.html#setPosition

    Parameters
    ----------

    p : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QTextLayout::setPosition(const QPointF &p)
    self.uglySide.call(
        'ritual_ZN11QTextLayout11setPositionERK7QPointF', self._valueOf(p),
    )

  @overload(int)
  def setFlags(self, flags: int) -> None:
    """
    Calls Qt's 'void QTextLayout::setFlags(int flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextlayout.html#setFlags

    Parameters
    ----------

    flags : int
      Passed on as it is.
    """
    #  void QTextLayout::setFlags(int flags)
    self.uglySide.call('ritual_ZN11QTextLayout8setFlagsEi', flags)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _cuteOf(cls, address: int, block: QTextBlock) -> QTextLayout:
    """
    Gives the cute object standing for the layout of a text block. It is
    found by the document, which notes the one made for each block, and never
    by its address alone: Qt says nothing when it removes one. Written by
    hand on 2026-12-17.

    Parameters
    ----------

    address : int
      What 'layout' of the block gave back.

    block : QTextBlock
      The block asked.

    Returns
    -------

    QTextLayout
      The cute object, which holds the document.
    """
    document, = block._getHolders()
    noted = document.__layout_sides__
    if noted is None:
      noted = document.__layout_sides__ = weakref.WeakValueDictionary()
    fragment = block.fragmentIndex()
    cuteSide = noted.get(fragment, None)
    if cuteSide is None or cuteSide.__ugly_side__.getAddress() != address:
      cuteSide = cls._cuteInside(address, document)
      cuteSide.__goes_with__ = (document,)
      cuteSide.__block_place__ = fragment, block.__place_found__
      noted[fragment] = cuteSide
    return cuteSide

  def _getUglySide(self, **kwargs) -> Any:
    """
    Gives the Ugly, as 'TextPart._getUglySide', which every call and every
    use as an argument asks for. The layout of a text block is looked for in
    its document first. Written by hand on 2026-12-17.

    Raises
    ------

    RuntimeError
      Qt has removed the layout with its block, or the whole document.
    """
    ugly = super()._getUglySide(**kwargs)
    if self.__block_place__ is not None:
      fragment, number = self.__block_place__
      document, = self.__goes_with__
      found = ugly.call(
          'ritual_cute_text_layout_find',
          document.__ugly_side__.getAddress(), fragment, number,
      )
      if found < 0:
        infoSpec = """Qt has removed this QTextLayout with its block of text:
        the text of the document was changed."""
        raise RuntimeError(' '.join(infoSpec.split()))
      if found != number:
        self.__block_place__ = fragment, found
    if self.__own_block__ is not None and not self.__own_block__._isThere():
      infoSpec = """The text of the document was changed, and the block this
      QTextLayout was made of went with it."""
      raise RuntimeError(' '.join(infoSpec.split()))
    return ugly

  def _requireLaying(self) -> None:
    """
    Looks whether the layout has its text split, before the two functions of
    Qt that read it without a look and would end the program. Written by hand
    on 2026-12-17.

    Raises
    ------

    RuntimeError
      It has not: 'beginLayout' was not called, or what it began is over.
    """
    if not self.engine().uglySide.call('ritual_cute_text_engine_state') & 1:
      infoSpec = """The QTextLayout is not being laid out: call
      'beginLayout()' first, and again after 'endLayout()' or a change of the
      text."""
      raise RuntimeError(' '.join(infoSpec.split()))

  def _requireMovable(self) -> None:
    """
    Looks whether Qt can say what is to the left and right in the text,
    before the functions of Qt that would end the program where it cannot.
    Written by hand on 2026-12-17.

    Raises
    ------

    RuntimeError
      The last line has no width yet; or the text is empty, so that the
      keyboard is asked, and there is no QGuiApplication.
    """
    state = self.engine().uglySide.call('ritual_cute_text_engine_state')
    if state & 2:
      raise RuntimeError("The last line of the QTextLayout has no width "
                         "yet: 'QTextLine.setLineWidth' gives it one.")
    if state & 4:
      raise RuntimeError("The text is empty, and there is no "
                         "QGuiApplication to ask which way the keyboard "
                         "writes.")

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QTextLayout::QTextLayout()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtextlayout.html#QTextLayout
    """
    #  QTextLayout::QTextLayout()
    self._noteCreation(QTextLayout, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QTextLayoutC1Ev',
    ))

  @overload(str)
  def __init__(self, text: str) -> None:
    """
    Notes what was given, for Qt's 'QTextLayout::QTextLayout(const QString
    &text)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtextlayout.html#QTextLayout

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QTextLayout::QTextLayout(const QString &text)
    self._noteCreation(QTextLayout, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QTextLayoutC1ERK7QString', text,
    ))

  @overload(str, QFont)
  @overload(str, QFont, QPaintDevice)
  @overload(str, QFont, NoneType)
  def __init__(
      self,
      text: str,
      font: QFont,
      paintdevice: Optional[QPaintDevice] = None,
  ) -> None:
    """
    Calls Qt's 'QTextLayout::QTextLayout(const QString &text, const QFont
    &font, const QPaintDevice *paintdevice)' at once, as C++ does: Qt reads
    what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qtextlayout.html#QTextLayout

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    font : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.

    paintdevice : Optional[QPaintDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QTextLayout::QTextLayout(const QString &text, const QFont &font, const
    #      QPaintDevice *paintdevice)
    self._noteCreation(QTextLayout, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN11QTextLayoutC1ERK7QStringRK5QFontPK12QPaintDevice',
        text, self._valueOf(font), self._addressOf(paintdevice,
        'QPaintDevice'),
    ))
    self._getUglySide()

  @overload(QTextBlock)
  def __init__(self, b: QTextBlock) -> None:
    """
    Calls Qt's 'QTextLayout::QTextLayout(const QTextBlock &b)' at once, as
    C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qtextlayout.html#QTextLayout

    Parameters
    ----------

    b : QTextBlock
      Passed on as a value: Qt reads the C++ QTextBlock, which stays Python's
      own.
    """
    self.__goes_with__ = b._getHolders()
    self.__own_block__ = QTextBlock(b)
    #  QTextLayout::QTextLayout(const QTextBlock &b)
    self._noteCreation(QTextLayout, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QTextLayoutC1ERK10QTextBlock', self._valueOf(b),
    ))
    self._getUglySide()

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

  def clearFormats(self) -> None:
    """
    Calls Qt's 'void QTextLayout::clearFormats()'.

    Qt's own words: https://doc.qt.io/qt-6/qtextlayout.html#clearFormats
    """
    #  void QTextLayout::clearFormats()
    self.uglySide.call('ritual_ZN11QTextLayout12clearFormatsEv')

  def beginLayout(self) -> None:
    """
    Calls Qt's 'void QTextLayout::beginLayout()'.

    Qt's own words: https://doc.qt.io/qt-6/qtextlayout.html#beginLayout
    """
    #  void QTextLayout::beginLayout()
    self.uglySide.call('ritual_ZN11QTextLayout11beginLayoutEv')

  def endLayout(self) -> None:
    """
    Calls Qt's 'void QTextLayout::endLayout()'.

    Qt's own words: https://doc.qt.io/qt-6/qtextlayout.html#endLayout

    Raises
    ------

    RuntimeError
      'beginLayout' was not called, or what it began is over, as after
      'endLayout' or another text. Qt would end the program.
    """
    #  void QTextLayout::endLayout()
    self._requireLaying()
    self.uglySide.call('ritual_ZN11QTextLayout9endLayoutEv')

  def clearLayout(self) -> None:
    """
    Calls Qt's 'void QTextLayout::clearLayout()'.

    Qt's own words: https://doc.qt.io/qt-6/qtextlayout.html#clearLayout
    """
    #  void QTextLayout::clearLayout()
    self.uglySide.call('ritual_ZN11QTextLayout11clearLayoutEv')

  def createLine(self) -> QTextLine:
    """
    Calls Qt's 'QTextLine QTextLayout::createLine()'.

    Qt's own words: https://doc.qt.io/qt-6/qtextlayout.html#createLine

    Returns
    -------

    QTextLine
      A new cute QTextLine around the copy Qt gave back. Python owns it.

    Raises
    ------

    RuntimeError
      'beginLayout' was not called, or what it began is over, as after
      'endLayout' or another text. Qt would end the program.
    """
    #  QTextLine QTextLayout::createLine()
    self._requireLaying()
    address = self.uglySide.call('ritual_ZN11QTextLayout10createLineEv')
    from . import QTextLine
    return QTextLine._cuteOf(address, self)

  @overload(QPainter, QPointF)
  @overload(NoneType, QPointF)
  @overload(QPainter, QPointF, QList[FormatRange])
  @overload(NoneType, QPointF, QList[FormatRange])
  @overload(QPainter, QPointF, QList[FormatRange], QRectF)
  @overload(NoneType, QPointF, QList[FormatRange], QRectF)
  def draw(
      self,
      p: Optional[QPainter],
      pos: QPointF,
      selections: Optional[QList[FormatRange]] = None,
      clip: Optional[QRectF] = None,
  ) -> None:
    """
    Calls Qt's 'void QTextLayout::draw(QPainter *p, const QPointF &pos, const
    QList<FormatRange> &selections, const QRectF &clip) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextlayout.html#draw

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    selections : Optional[QList[FormatRange]]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit. May be left out, as in Qt: a new
      'QList[QTextLayout.FormatRange]()' is then passed on.

    clip : Optional[QRectF]
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own. May be left out, as in Qt: a new 'QRectF()' is then passed on.
    """
    #  void QTextLayout::draw(QPainter *p, const QPointF &pos, const
    #      QList<FormatRange> &selections, const QRectF &clip) const
    if selections is None:
      selections = QList[QTextLayout.FormatRange]()
    if clip is None:
      from ..QtCore import QRectF
      clip = QRectF()
    self.uglySide.call(
        'ritual_ZNK11QTextLayout4drawEP8QPainterRK7QPointFRK5QListINS_11For'
        'matRangeEERK6QRectF',
        self._addressOf(p), self._valueOf(pos), self._valueOf(selections),
        self._valueOf(clip),
    )

  @overload(QPainter, QPointF, int)
  @overload(NoneType, QPointF, int)
  def drawCursor(
      self,
      p: Optional[QPainter],
      pos: QPointF,
      cursorPosition: int,
  ) -> None:
    """
    Calls Qt's 'void QTextLayout::drawCursor(QPainter *p, const QPointF &pos,
    int cursorPosition) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextlayout.html#drawCursor

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    cursorPosition : int
      Passed on as it is.
    """
    #  void QTextLayout::drawCursor(QPainter *p, const QPointF &pos, int
    #      cursorPosition) const
    self.uglySide.call(
        'ritual_ZNK11QTextLayout10drawCursorEP8QPainterRK7QPointFi',
        self._addressOf(p), self._valueOf(pos), cursorPosition,
    )

  @overload(QPainter, QPointF, int, int)
  @overload(NoneType, QPointF, int, int)
  def drawCursor(
      self,
      p: Optional[QPainter],
      pos: QPointF,
      cursorPosition: int,
      width: int,
  ) -> None:
    """
    Calls Qt's 'void QTextLayout::drawCursor(QPainter *p, const QPointF &pos,
    int cursorPosition, int width) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextlayout.html#drawCursor

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    cursorPosition : int
      Passed on as it is.

    width : int
      Passed on as it is.
    """
    #  void QTextLayout::drawCursor(QPainter *p, const QPointF &pos, int
    #      cursorPosition, int width) const
    self.uglySide.call(
        'ritual_ZNK11QTextLayout10drawCursorEP8QPainterRK7QPointFii',
        self._addressOf(p), self._valueOf(pos), cursorPosition, width,
    )
