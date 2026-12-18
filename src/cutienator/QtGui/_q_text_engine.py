"""
QTextEngine binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-17, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QTextEngine in
#  'QtGui/private/qtextengine_p.h', a header ClassGenerator writes no class
#  file for.
from __future__ import annotations

import ctypes
import weakref
from collections import namedtuple
from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList
from . import QTextCursor, QTextLayout

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List, Optional

  from ..QtCore import QLineF, QPointF
  from . import QFont, QPainter, QRawFont, QTextBlock, QTextOption
else:
  #  The cute classes the signatures below name, each brought in by the
  #  program that uses it; see 'WAIT'.
  QLineF = WAIT['QLineF']
  QPainter = WAIT['QPainter']

#  Two structs of Qt's with data members alone, under Qt's own names: what
#  'boundingBox' gives, and what 'attributes' gives of each letter.
glyph_metrics_t = namedtuple(
    'glyph_metrics_t', ('x', 'y', 'width', 'height', 'xoff', 'yoff'))
QCharAttributes = namedtuple('QCharAttributes', (
    'graphemeBoundary', 'wordBreak', 'sentenceBoundary', 'lineBreak',
    'whiteSpace', 'wordStart', 'wordEnd', 'mandatoryBreak'))


class QTextEngine(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTextEngine: what Qt has behind a QTextLayout.
  'QTextLayout.engine()' gives it:

    engine = QTextLayout('Hello big world', font).engine()
    wide = engine.width(0, 5)
    short = engine.elidedText(Qt.TextElideMode.ElideRight, 60.0)
    breaks = [i for i, one in enumerate(engine.attributes())
              if one.lineBreak]

  An eldritch class: a program cannot make one, and Qt hands them out, by
  'QTextLayout.engine()'.

  What exists
  -----------

  - What a piece of text measures: 'width', 'boundingBox',
    'tightBoundingBox', 'calculateTabWidth', 'elidedText'.
  - What its letters are: 'attributes', 'atWordSeparator', 'isRightToLeft',
    'findItem', 'length', and the static 'bidiReorder'.
  - Where a cursor goes: 'nextLogicalPosition', 'previousLogicalPosition',
    'positionAfterVisualMovement', 'insertionPointsForLine',
    'lineNumberForTextPosition', 'visualCursorMovement'.
  - What QTextLayout has too: 'font', 'formats', 'setFormats', 'hasFormats',
    'setPreeditArea', 'preeditAreaPosition', 'preeditAreaText'.
  - What Qt remembers: 'validate', 'itemize', 'invalidate', 'freeMemory',
    'clearLineData'.
  - Lines under, through and over a text: 'addUnderline', 'addStrikeOut',
    'addOverline', 'enableDelayDecorations', 'adjustUnderlines',
    'drawDecorations', 'clearDecorations'.
  - Qt's data members as attributes, read alone: 'text', 'rawFont', 'block',
    'option', 'minWidth', 'maxWidth', 'position', 'useRawFont'; and to be
    set: 'ignoreBidi', 'cacheGlyphs', 'forceJustification',
    'visualMovement', 'delayDecorations'.

  What is left out, and why
  -------------------------

  - What takes or gives a QScriptItem, QScriptLine, QGlyphLayout or
    QFontEngine, as 'justify', 'alignLine', 'shapeLine', 'fontEngine',
    'logClusters' and the lists 'lines' and 'layoutData': structs of Qt's
    own drawing, which a program gets by nothing else. QTextLine and
    QGlyphRun say what is in them.
  - 'shape', 'ensureSpace' and 'resetFontEngineCache': steps of the
    functions above, of which a program sees nothing.
  - 'docLayout' and 'formatCollection': 'block.document().documentLayout()'
    and 'block.document().allFormats()' give the same.
  - 'stackEngine': False for every engine Qt hands out.

  What to expect
  --------------

  - It goes with its layout, which it holds. Where Qt removes the layout, as
    that of a text block that is taken out of its document, every call
    raises 'RuntimeError', and nothing reaches C++.
  - Places are counted as C++ counts them, in units of UTF-16: an emoji is
    two or more. They count the text with what is being typed in it, and
    that of the block for the layout of one.
  - Each number of pixels is a float, which Qt rounds to 1/64.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(list)
  def bidiReorder(levels: list) -> List[int]:
    """
    Calls Qt's 'static void QTextEngine::bidiReorder(int numRuns, const
    quint8 *levels, int *visualOrder)': in which order the pieces of a line
    are drawn where a text has both directions, by rule L2 of Unicode's
    algorithm: 'bidiReorder([0, 1, 1, 0])' is '[0, 2, 1, 3]'.

    Parameters
    ----------

    levels : list
      A whole number from 0 to 255 for each piece: even where it is written
      from left to right, odd where it is written from right to left, and
      higher within another.

    Returns
    -------

    List[int]
      The pieces from left to right as they are seen, each by its number,
      counted from 0.

    Raises
    ------

    OverflowError
      A level is not from 0 to 255.

    TypeException
      A level is no whole number.
    """
    #  static void QTextEngine::bidiReorder(int numRuns, const quint8
    #      *levels, int *visualOrder)
    for level in levels:
      if type(level) is not int:
        raise TypeException('level', level, int)
      if not 0 <= level <= 255:
        raise OverflowError("A level is from 0 to 255, not %d." % level)
    count = len(levels)
    given, out = (ctypes.c_ubyte * count)(*levels), (ctypes.c_int * count)()
    Rituals.callFrom(
        'QtGui', 'ritual_cute_text_engine_bidi_reorder',
        count, ctypes.addressof(given), ctypes.addressof(out),
    )
    return [*out]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextEngine'
  #  A program may use a QTextEngine and may not make one: a layout has its
  #  own. So calling the class raises 'EldritchError'; see
  #  'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  Qt's data members; see the class docstring.

  text = Field()
  rawFont = Field()
  block = Field()
  option = Field()
  minWidth = Field()
  maxWidth = Field()
  position = Field()
  useRawFont = Field()
  ignoreBidi = Field()
  cacheGlyphs = Field()
  forceJustification = Field()
  visualMovement = Field()
  delayDecorations = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @text.GET
  def _getText(self) -> str:
    """
    Reads Qt's data member 'QTextEngine::text': the text. Empty for the text
    of a document: 'block.text()' gives it there.
    """
    return self.uglySide.call('ritual_cute_text_engine_get_text')

  @rawFont.GET
  def _getRawFont(self) -> QRawFont:
    """
    Reads Qt's data member 'QTextEngine::rawFont': what
    'QTextLayout.setRawFont' set, a copy; see 'useRawFont'.
    """
    address = self.uglySide.call('ritual_cute_text_engine_get_raw_font')
    from . import QRawFont
    return QRawFont._cuteOwning(address)

  @block.GET
  def _getBlock(self) -> QTextBlock:
    """
    Reads Qt's data member 'QTextEngine::block': the piece of a document the
    text is, a copy; one that is not valid for a text by itself.
    """
    address = self.uglySide.call('ritual_cute_text_engine_get_block')
    from . import QTextBlock
    return QTextBlock._cuteOwning(address)

  @option.GET
  def _getOption(self) -> QTextOption:
    """
    Reads Qt's data member 'QTextEngine::option': what
    'QTextLayout.setTextOption' set, a copy.
    """
    address = self.uglySide.call('ritual_cute_text_engine_get_option')
    from . import QTextOption
    return QTextOption._cuteOwning(address)

  @minWidth.GET
  def _getMinWidth(self) -> float:
    """
    Reads Qt's data member 'QTextEngine::minWidth': how wide the widest piece
    is that cannot be broken, once the text is laid out, in pixels.
    """
    return self.uglySide.call('ritual_cute_text_engine_get_min_width')

  @maxWidth.GET
  def _getMaxWidth(self) -> float:
    """
    Reads Qt's data member 'QTextEngine::maxWidth': how wide the text is
    where no line is broken, once it is laid out, in pixels.
    """
    return self.uglySide.call('ritual_cute_text_engine_get_max_width')

  @position.GET
  def _getPosition(self) -> QPointF:
    """
    Reads Qt's data member 'QTextEngine::position': where the text is drawn,
    as 'QTextLayout.position', a copy.
    """
    address = self.uglySide.call('ritual_cute_text_engine_get_position')
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  @useRawFont.GET
  def _getUseRawFont(self) -> bool:
    """
    Reads Qt's data member 'QTextEngine::useRawFont': whether 'rawFont' is
    the font of the text.
    """
    return self.uglySide.call('ritual_cute_text_engine_get_use_raw_font')

  @ignoreBidi.GET
  def _getIgnoreBidi(self) -> bool:
    """
    Reads Qt's data member 'QTextEngine::ignoreBidi': a note of
    'QTextLayout.setFlags' that the text is in one direction. Nothing in Qt
    6.12 reads it.
    """
    return self.uglySide.call('ritual_cute_text_engine_get_ignore_bidi')

  @cacheGlyphs.GET
  def _getCacheGlyphs(self) -> bool:
    """
    Reads Qt's data member 'QTextEngine::cacheGlyphs': as
    'QTextLayout.cacheEnabled'.
    """
    return self.uglySide.call('ritual_cute_text_engine_get_cache_glyphs')

  @forceJustification.GET
  def _getForceJustification(self) -> bool:
    """
    Reads Qt's data member 'QTextEngine::forceJustification': whether the
    last line is stretched too, where the text is justified, as
    'Qt.TextFlag.TextJustificationForced' asks.
    """
    return self.uglySide.call(
        'ritual_cute_text_engine_get_force_justification')

  @visualMovement.GET
  def _getVisualMovement(self) -> bool:
    """
    Reads Qt's data member 'QTextEngine::visualMovement': whether
    'QTextLayout.cursorMoveStyle' is 'VisualMoveStyle'.
    """
    return self.uglySide.call('ritual_cute_text_engine_get_visual_movement')

  @delayDecorations.GET
  def _getDelayDecorations(self) -> bool:
    """
    Reads Qt's data member 'QTextEngine::delayDecorations': what
    'enableDelayDecorations' set.
    """
    return self.uglySide.call(
        'ritual_cute_text_engine_get_delay_decorations')

  def isRightToLeft(self) -> bool:
    """
    Calls Qt's 'bool QTextEngine::isRightToLeft() const': whether the text as
    a whole is written from right to left: what
    'QTextOption.setTextDirection' says, or else the first letter that has a
    direction. An empty text has that of the keyboard.

    Raises
    ------

    RuntimeError
      The text is empty and there is no QGuiApplication to ask for the
      keyboard.
    """
    #  bool QTextEngine::isRightToLeft() const
    self.__held_inside__._requireMovable()
    return self.uglySide.call('ritual_cute_text_engine_is_right_to_left')

  @overload(int, int)
  def width(self, charFrom: int, numChars: int) -> float:
    """
    Calls Qt's 'QFixed QTextEngine::width(int charFrom, int numChars) const':
    how wide a piece of the text is in one line, in pixels. What lies outside
    of the text counts nothing, so 'width(0, len(text))' is that of all of
    it. Needs a QGuiApplication, as every font does.

    Parameters
    ----------

    charFrom : int
      The first letter, counted from 0.

    numChars : int
      How many letters.
    """
    #  QFixed QTextEngine::width(int charFrom, int numChars) const
    return self.uglySide.call(
        'ritual_cute_text_engine_width',
        charFrom,
        numChars,
    )

  @overload(int, int)
  def boundingBox(self, from_: int, len_: int) -> Optional[glyph_metrics_t]:
    """
    Calls Qt's 'glyph_metrics_t QTextEngine::boundingBox(int from, int len)
    const': the box around a piece of the text in one line, as high as the
    font is. The line the letters stand on is 0, and what is above it is
    negative.

    Parameters
    ----------

    from_ : int
      The first letter, counted from 0.

    len_ : int
      How many letters.

    Returns
    -------

    Optional[glyph_metrics_t]
      Six numbers in pixels: 'x' and 'y' of the upper left corner, 'width',
      'height', and how far the next letter is moved on, 'xoff' and 'yoff'.
      None where there is nothing to draw, as outside of the text.
    """
    #  glyph_metrics_t QTextEngine::boundingBox(int from, int len) const
    return self._boxOf('ritual_cute_text_engine_bounding_box', from_, len_)

  @overload(int, int)
  def tightBoundingBox(
      self,
      from_: int,
      len_: int,
  ) -> Optional[glyph_metrics_t]:
    """
    Calls Qt's 'glyph_metrics_t QTextEngine::tightBoundingBox(int from, int
    len) const': as 'boundingBox', and only as high as the letters themselves
    are.

    Parameters
    ----------

    from_ : int
      The first letter, counted from 0.

    len_ : int
      How many letters.

    Returns
    -------

    Optional[glyph_metrics_t]
      As 'boundingBox'. None where there is nothing to draw.
    """
    #  glyph_metrics_t QTextEngine::tightBoundingBox(int from, int len) const
    return self._boxOf(
        'ritual_cute_text_engine_tight_bounding_box', from_, len_)

  def attributes(self) -> List[QCharAttributes]:
    """
    Calls Qt's 'const QCharAttributes *QTextEngine::attributes() const': what
    Unicode says of each letter of the text. A copy, which does not change
    with the text.

    Returns
    -------

    List[QCharAttributes]
      One for each letter and one more for the end of the text, and none at
      all for an empty text. Each holds eight bools: 'graphemeBoundary',
      whether a cursor may stand before the letter; 'lineBreak', whether a
      line may break there; 'mandatoryBreak', whether it has to;
      'whiteSpace', whether it is a space. 'wordBreak', 'wordStart',
      'wordEnd' and 'sentenceBoundary' are there too and always False, as Qt
      does not look for words here: 'QTextBoundaryFinder' does.

    Raises
    ------

    MemoryError
      Qt found no memory for them.
    """
    #  const QCharAttributes *QTextEngine::attributes() const
    count = self._getTextLength() + 1
    if count == 1:
      return []
    bits = (ctypes.c_ubyte * count)()
    if not self.uglySide.call(
        'ritual_cute_text_engine_attributes', ctypes.addressof(bits), count):
      raise MemoryError("Qt has no memory to look at the letters of a text")
    return [QCharAttributes(*(bool(one >> i & 1) for i in range(8)))
            for one in bits]

  @overload(int)
  @overload(int, int)
  def findItem(self, strPos: int, firstItem: int = 0) -> int:
    """
    Calls Qt's 'int QTextEngine::findItem(int strPos, int firstItem) const':
    which piece of the text a letter is in, counted from 0. Qt draws a text
    in pieces: each is of one script and one direction, and a tab is one by
    itself. -1 where there is no such letter.

    Parameters
    ----------

    strPos : int
      The letter, counted from 0.

    firstItem : int
      The piece to look from. May be left out, as in Qt: it is then 0.
    """
    #  int QTextEngine::findItem(int strPos, int firstItem) const
    #  Qt starts after 'firstItem' by adding 1, which overflows the largest
    #  int; past the last item every number gives the same.
    firstItem = min(firstItem, 2 ** 31 - 2)
    return self.uglySide.call(
        'ritual_cute_text_engine_find_item',
        strPos,
        firstItem,
    )

  @overload(int)
  def length(self, item: int) -> int:
    """
    Calls Qt's 'int QTextEngine::length(int item) const': how many letters a
    piece of the text has; see 'findItem'.

    Parameters
    ----------

    item : int
      The piece, as 'findItem' counts them.

    Raises
    ------

    IndexError
      The text has no such piece.
    """
    #  int QTextEngine::length(int item) const
    out = self.uglySide.call('ritual_cute_text_engine_length', item)
    if out < 0:
      raise self._noItem(item)
    return out

  @overload(int, float)
  def calculateTabWidth(self, index: int, x: float) -> float:
    """
    Calls Qt's 'QFixed QTextEngine::calculateTabWidth(int index, QFixed x)
    const': how wide a tab is that begins at a place in the line, by the tabs
    of 'QTextOption'.

    Parameters
    ----------

    index : int
      The piece the tab is, as 'findItem' counts them.

    x : float
      Where in the line the tab begins, in pixels.

    Raises
    ------

    IndexError
      The text has no such piece.
    """
    #  QFixed QTextEngine::calculateTabWidth(int index, QFixed x) const
    out = ctypes.c_double()
    if not self.uglySide.call(
        'ritual_cute_text_engine_calculate_tab_width', index, x,
        ctypes.addressof(out)):
      raise self._noItem(index)
    return out.value

  def font(self) -> QFont:
    """
    Calls Qt's 'QFont QTextEngine::font() const': the font of the text, as
    'QTextLayout.font'.

    Returns
    -------

    QFont
      A new one around the copy Qt gave back, which Python owns.
    """
    #  QFont QTextEngine::font() const
    address = self.uglySide.call('ritual_cute_text_engine_font')
    from . import QFont
    return QFont._cuteOwning(address)

  def preeditAreaPosition(self) -> int:
    """
    Calls Qt's 'int QTextEngine::preeditAreaPosition() const': as
    'QTextLayout.preeditAreaPosition': where the text goes that is being
    typed and not yet settled, as in Japanese; -1 for none.
    """
    #  int QTextEngine::preeditAreaPosition() const
    return self.uglySide.call(
        'ritual_cute_text_engine_preedit_area_position')

  def preeditAreaText(self) -> str:
    """
    Calls Qt's 'QString QTextEngine::preeditAreaText() const': as
    'QTextLayout.preeditAreaText'.
    """
    #  QString QTextEngine::preeditAreaText() const
    return self.uglySide.call('ritual_cute_text_engine_preedit_area_text')

  def hasFormats(self) -> bool:
    """
    Calls Qt's 'bool QTextEngine::hasFormats() const': whether pieces of the
    text have a look of their own. Always True for the text of a document.
    """
    #  bool QTextEngine::hasFormats() const
    return self.uglySide.call('ritual_cute_text_engine_has_formats')

  def formats(self) -> QList[QTextLayout.FormatRange]:
    """
    Calls Qt's 'QList<QTextLayout::FormatRange> QTextEngine::formats()
    const': as 'QTextLayout.formats'.

    Returns
    -------

    QList[QTextLayout.FormatRange]
      A new cute list around the copy Qt gave back, which Python owns.
    """
    #  QList<QTextLayout::FormatRange> QTextEngine::formats() const
    address = self.uglySide.call('ritual_cute_text_engine_formats')
    return QList[QTextLayout.FormatRange]._cuteOwning(address)

  def visualCursorMovement(self) -> bool:
    """
    Calls Qt's 'bool QTextEngine::visualCursorMovement() const': whether the
    cursor goes by what is seen, where a text has both directions, by the
    layout or by its document.
    """
    #  bool QTextEngine::visualCursorMovement() const
    return self.uglySide.call(
        'ritual_cute_text_engine_visual_cursor_movement')

  @overload(int)
  def atWordSeparator(self, position: int) -> bool:
    """
    Calls Qt's 'bool QTextEngine::atWordSeparator(int position) const':
    whether a letter parts words, as '.', '-' and '(' do, by a list of 32
    signs. A space does not count: see 'attributes'.

    Parameters
    ----------

    position : int
      The letter, counted from 0.

    Raises
    ------

    IndexError
      The text has no such letter. Qt reads it without a look.
    """
    #  bool QTextEngine::atWordSeparator(int position) const
    out = self.uglySide.call(
        'ritual_cute_text_engine_at_word_separator', position)
    if out < 0:
      infoSpec = "The text has no letter %d; it has %d."
      raise IndexError(infoSpec % (position, self._getTextLength()))
    return True if out else False

  @overload(int)
  def previousLogicalPosition(self, oldPos: int) -> int:
    """
    Calls Qt's 'int QTextEngine::previousLogicalPosition(int oldPos) const':
    the place before the one given where a cursor may stand: not within a
    letter made of several, as most emojis are. One that is no place in the
    text comes back as it is.

    Parameters
    ----------

    oldPos : int
      A place in the text.
    """
    #  int QTextEngine::previousLogicalPosition(int oldPos) const
    return self.uglySide.call(
        'ritual_cute_text_engine_previous_logical_position',
        oldPos,
    )

  @overload(int)
  def nextLogicalPosition(self, oldPos: int) -> int:
    """
    Calls Qt's 'int QTextEngine::nextLogicalPosition(int oldPos) const': the
    place after the one given where a cursor may stand; see
    'previousLogicalPosition'.

    Parameters
    ----------

    oldPos : int
      A place in the text.
    """
    #  int QTextEngine::nextLogicalPosition(int oldPos) const
    return self.uglySide.call(
        'ritual_cute_text_engine_next_logical_position',
        oldPos,
    )

  @overload(int)
  def lineNumberForTextPosition(self, pos: int) -> int:
    """
    Calls Qt's 'int QTextEngine::lineNumberForTextPosition(int pos)': which
    line a place in the text is in, counted from 0; -1 where no line has it,
    as before the text is laid out.

    Parameters
    ----------

    pos : int
      A place in the text.
    """
    #  int QTextEngine::lineNumberForTextPosition(int pos)
    return self.uglySide.call(
        'ritual_cute_text_engine_line_number_for_text_position',
        pos,
    )

  @overload(int, QTextCursor.MoveOperation)
  def positionAfterVisualMovement(
      self,
      oldPos: int,
      op: QTextCursor.MoveOperation,
  ) -> int:
    """
    Calls Qt's 'int QTextEngine::positionAfterVisualMovement(int oldPos,
    QTextCursor::MoveOperation op)': where the cursor is after one step to
    the right or left as the text is seen, which goes back in a text written
    from right to left.

    Parameters
    ----------

    oldPos : int
      A place in the text.

    op : QTextCursor.MoveOperation
      'Right' moves to the right, and Qt takes every other one as 'Left'.

    Raises
    ------

    RuntimeError
      The last line has no width yet: 'QTextLine.setLineWidth' gives it one.
      Or the text is empty and there is no QGuiApplication.
    """
    #  int QTextEngine::positionAfterVisualMovement(int oldPos,
    #      QTextCursor::MoveOperation op)
    self.__held_inside__._requireMovable()
    return self.uglySide.call(
        'ritual_cute_text_engine_position_after_visual_movement',
        oldPos, op.value,
    )

  @overload(int)
  def insertionPointsForLine(self, lineNum: int) -> List[int]:
    """
    Calls Qt's 'std::vector<int> QTextEngine::insertionPointsForLine(int
    lineNum)': the places in the text a cursor can stand at in one line, from
    left to right as they are seen.

    Parameters
    ----------

    lineNum : int
      The line, counted from 0.

    Raises
    ------

    IndexError
      There is no such line. Qt reads it without a look.

    RuntimeError
      The line has no width yet: 'QTextLine.setLineWidth' gives it one.
    """
    #  std::vector<int> QTextEngine::insertionPointsForLine(int lineNum)
    length = self.uglySide.call(
        'ritual_cute_text_engine_line_length', lineNum)
    if length == -2:
      infoSpec = "The text has no line %d: it is laid out in %d lines."
      count = self.__held_inside__.lineCount()
      raise IndexError(infoSpec % (lineNum, count))
    if length == -1:
      infoSpec = "Line %d has no width yet: 'setLineWidth' gives it one."
      raise RuntimeError(infoSpec % lineNum)
    return [*QList[int]._cuteOwning(self.uglySide.call(
        'ritual_cute_text_engine_insertion_points_for_line', lineNum))]

  @overload(Qt.TextElideMode, float)
  @overload(Qt.TextElideMode, float, int)
  @overload(Qt.TextElideMode, float, int, int)
  @overload(Qt.TextElideMode, float, int, int, int)
  def elidedText(
      self,
      mode: Qt.TextElideMode,
      width: float,
      flags: int = 0,
      from_: int = 0,
      count: int = -1,
  ) -> str:
    """
    Calls Qt's 'QString QTextEngine::elidedText(Qt::TextElideMode mode,
    QFixed width, int flags, int from, int count) const': the text, or a
    piece of it, made to fit a width by dots in the place of what is too
    much. An empty text where not even the dots fit.

    Parameters
    ----------

    mode : Qt.TextElideMode
      Where the text is cut: at its beginning, middle or end, or not at all.

    width : float
      How wide the result may be, in pixels.

    flags : int
      'Qt.TextFlag.TextShowMnemonic' counts an '&' before a letter as
      nothing, as on a button, from then on in 'width' too. May be left out,
      as in Qt: it is then 0.

    from_ : int
      The first letter. May be left out, as in Qt: it is then 0.

    count : int
      How many letters, or -1 for all from there on. Qt looks at it only
      where it cuts: a text that fits comes back up to its end. May be left
      out, as in Qt: it is then -1.

    Raises
    ------

    IndexError
      'from_' is below 0. Qt reads the text there without a look.
    """
    #  QString QTextEngine::elidedText(Qt::TextElideMode mode, QFixed width,
    #      int flags, int from, int count) const
    if from_ < 0:
      raise IndexError("A text has no letter %d." % from_)
    return self.uglySide.call(
        'ritual_cute_text_engine_elided_text',
        mode.value, width, flags, from_, count,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ignoreBidi.SET
  def _setIgnoreBidi(self, value: bool) -> None:
    """Sets Qt's data member 'QTextEngine::ignoreBidi'."""
    self._setBit(
        'ritual_cute_text_engine_set_ignore_bidi',
        'ignoreBidi', value,
    )

  @cacheGlyphs.SET
  def _setCacheGlyphs(self, value: bool) -> None:
    """Sets Qt's data member 'QTextEngine::cacheGlyphs'."""
    self._setBit(
        'ritual_cute_text_engine_set_cache_glyphs',
        'cacheGlyphs', value,
    )

  @forceJustification.SET
  def _setForceJustification(self, value: bool) -> None:
    """Sets Qt's data member 'QTextEngine::forceJustification'."""
    self._setBit(
        'ritual_cute_text_engine_set_force_justification',
        'forceJustification', value,
    )

  @visualMovement.SET
  def _setVisualMovement(self, value: bool) -> None:
    """Sets Qt's data member 'QTextEngine::visualMovement'."""
    self._setBit(
        'ritual_cute_text_engine_set_visual_movement',
        'visualMovement', value,
    )

  @delayDecorations.SET
  def _setDelayDecorations(self, value: bool) -> None:
    """Sets Qt's data member 'QTextEngine::delayDecorations'."""
    self._setBit(
        'ritual_cute_text_engine_set_delay_decorations',
        'delayDecorations', value,
    )

  @overload(int, str)
  def setPreeditArea(self, position: int, text: str) -> None:
    """
    Calls Qt's 'void QTextEngine::setPreeditArea(int position, const QString
    &text)': as 'QTextLayout.setPreeditArea', and the document of the text,
    if it has one, is told nothing. The lines are gone after it.

    Parameters
    ----------

    position : int
      Where in the text it goes.

    text : str
      What is being typed. An empty text takes it away.
    """
    #  void QTextEngine::setPreeditArea(int position, const QString &text)
    self.uglySide.call(
        'ritual_cute_text_engine_set_preedit_area',
        position,
        text,
    )

  @overload(QList[QTextLayout.FormatRange])
  def setFormats(self, formats: QList[QTextLayout.FormatRange]) -> None:
    """
    Calls Qt's 'void QTextEngine::setFormats(const
    QList<QTextLayout::FormatRange> &formats)': as 'QTextLayout.setFormats',
    and the document of the text, if it has one, is told nothing. The lines
    are gone after it.

    Parameters
    ----------

    formats : QList[QTextLayout.FormatRange]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list of Python is made into one first.
    """
    #  void QTextEngine::setFormats(const QList<QTextLayout::FormatRange>
    #      &formats)
    self.uglySide.call(
        'ritual_cute_text_engine_set_formats',
        self._valueOf(formats),
    )

  @overload()
  @overload(bool)
  def enableDelayDecorations(self, enable: bool = True) -> None:
    """
    Calls Qt's 'void QTextEngine::enableDelayDecorations(bool enable)':
    whether 'addUnderline', 'addStrikeOut' and 'addOverline' only note their
    lines, for 'drawDecorations' to draw.

    Parameters
    ----------

    enable : bool
      May be left out, as in Qt: it is then True.
    """
    #  void QTextEngine::enableDelayDecorations(bool enable)
    self.uglySide.call(
        'ritual_cute_text_engine_enable_delay_decorations',
        enable,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _cuteOf(cls, address: int, layout: QTextLayout) -> QTextEngine:
    """
    Gives the cute object standing for the engine of a layout. It is found
    by the layout, which notes the one made for it, and never by its address
    alone: Qt says nothing when it removes one.

    Parameters
    ----------

    address : int
      What 'engine' of the layout gave back.

    layout : QTextLayout
      The layout asked, which the cute object holds.

    Returns
    -------

    QTextEngine
      The cute object.
    """
    noted = layout.__engine_side__
    cuteSide = None if noted is None else noted()
    if cuteSide is None:
      cuteSide = cls._cuteInside(address, layout)
      layout.__engine_side__ = weakref.ref(cuteSide)
    return cuteSide

  def _getUglySide(self, **kwargs) -> Any:
    """
    Gives the Ugly, as 'CuteMixin._getUglySide', which every call and every
    use as an argument asks for, once the layout has said that it is there.

    Raises
    ------

    RuntimeError
      Qt has removed the layout, and the engine with it.
    """
    self.__held_inside__._getUglySide()
    return super()._getUglySide(**kwargs)

  def _getTextLength(self) -> int:
    """
    Gives how many letters of C++ the text has that all places are counted
    in: with what is being typed, and that of the block for the layout of
    one.
    """
    return self.uglySide.call('ritual_cute_text_engine_text_length')

  def _noItem(self, item: int) -> IndexError:
    """Gives what is raised for a piece the text has not."""
    infoSpec = "The text has no piece %d; 'findItem' says which it has."
    return IndexError(infoSpec % item)

  def _boxOf(
      self,
      ritual: str,
      first: int,
      count: int,
  ) -> Optional[glyph_metrics_t]:
    """
    Gives the box of a piece of the text by the ritual of one of the two
    functions for it, or None where there is nothing to draw: C++ leaves the
    corner of the box at 100000 then.
    """
    out = (ctypes.c_double * 6)()
    if self.uglySide.call(ritual, first, count, ctypes.addressof(out)):
      return glyph_metrics_t(*out)
    return None

  def _setBit(self, ritual: str, name: str, value: bool) -> None:
    """
    Sets a data member of one bit, by its ritual.

    Raises
    ------

    TypeException
      The value is no bool.
    """
    if not isinstance(value, bool):
      raise TypeException(name, value, bool)
    self.uglySide.call(ritual, value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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

  def validate(self) -> None:
    """
    Calls Qt's 'void QTextEngine::validate() const': takes the text in, with
    what is being typed, where that has not been done. Every function that
    needs it does so itself.
    """
    #  void QTextEngine::validate() const
    self.uglySide.call('ritual_cute_text_engine_validate')

  def itemize(self) -> None:
    """
    Calls Qt's 'void QTextEngine::itemize() const': splits the text in the
    pieces it is drawn in, where that has not been done; see 'findItem'.
    Every function that needs them does so itself.
    """
    #  void QTextEngine::itemize() const
    self.uglySide.call('ritual_cute_text_engine_itemize')

  def invalidate(self) -> None:
    """
    Calls Qt's 'void QTextEngine::invalidate()': forgets what Qt knows of the
    text but for its lines, so that it is looked at anew. Between
    'beginLayout' and 'endLayout' it ends the laying out: begin again.
    """
    #  void QTextEngine::invalidate()
    self.uglySide.call('ritual_cute_text_engine_invalidate')

  def freeMemory(self) -> None:
    """
    Calls Qt's 'void QTextEngine::freeMemory()': gives back the memory of the
    pieces and letters, which are made again as they are needed. 'endLayout'
    does it, where 'cacheEnabled' is False. Between 'beginLayout' and
    'endLayout' it ends the laying out, as 'invalidate'.
    """
    #  void QTextEngine::freeMemory()
    self.uglySide.call('ritual_cute_text_engine_free_memory')

  def clearLineData(self) -> None:
    """
    Calls Qt's 'void QTextEngine::clearLineData()': takes the lines away, as
    'QTextLayout.clearLayout'. A QTextLine of before raises 'RuntimeError'
    when it is used.
    """
    #  void QTextEngine::clearLineData()
    self.uglySide.call('ritual_cute_text_engine_clear_line_data')

  @overload(QPainter, QLineF)
  def addUnderline(self, painter: QPainter, line: QLineF) -> None:
    """
    Calls Qt's 'void QTextEngine::addUnderline(QPainter *painter, const
    QLineF &line)': draws a line under a text with the pen of the painter;
    where 'enableDelayDecorations' was called, notes it with that pen for
    'drawDecorations'.

    Parameters
    ----------

    painter : QPainter
      Lent for the call alone.

    line : QLineF
      Where it is. A line that is noted is drawn level, at the height of its
      first end.
    """
    #  void QTextEngine::addUnderline(QPainter *painter, const QLineF &line)
    self.uglySide.call(
        'ritual_cute_text_engine_add_underline',
        self._lentAddressOf(painter),
        self._valueOf(line),
    )

  @overload(QPainter, QLineF)
  def addStrikeOut(self, painter: QPainter, line: QLineF) -> None:
    """
    Calls Qt's 'void QTextEngine::addStrikeOut(QPainter *painter, const
    QLineF &line)': draws a line through a text with the pen of the painter;
    where 'enableDelayDecorations' was called, notes it with that pen for
    'drawDecorations'.

    Parameters
    ----------

    painter : QPainter
      Lent for the call alone.

    line : QLineF
      Where it is. A line that is noted is drawn level, at the height of its
      first end.
    """
    #  void QTextEngine::addStrikeOut(QPainter *painter, const QLineF &line)
    self.uglySide.call(
        'ritual_cute_text_engine_add_strike_out',
        self._lentAddressOf(painter),
        self._valueOf(line),
    )

  @overload(QPainter, QLineF)
  def addOverline(self, painter: QPainter, line: QLineF) -> None:
    """
    Calls Qt's 'void QTextEngine::addOverline(QPainter *painter, const QLineF
    &line)': draws a line over a text with the pen of the painter; where
    'enableDelayDecorations' was called, notes it with that pen for
    'drawDecorations'.

    Parameters
    ----------

    painter : QPainter
      Lent for the call alone.

    line : QLineF
      Where it is. A line that is noted is drawn level, at the height of its
      first end.
    """
    #  void QTextEngine::addOverline(QPainter *painter, const QLineF &line)
    self.uglySide.call(
        'ritual_cute_text_engine_add_overline',
        self._lentAddressOf(painter),
        self._valueOf(line),
    )

  def adjustUnderlines(self) -> None:
    """
    Calls Qt's 'void QTextEngine::adjustUnderlines()': gives the noted lines
    under a text that touch each other one height and one thickness, the
    lowest and the thickest. 'drawDecorations' does it itself.
    """
    #  void QTextEngine::adjustUnderlines()
    self.uglySide.call('ritual_cute_text_engine_adjust_underlines')

  @overload(QPainter)
  def drawDecorations(self, painter: QPainter) -> None:
    """
    Calls Qt's 'void QTextEngine::drawDecorations(QPainter *painter)': draws
    the lines that were noted and forgets them; see 'enableDelayDecorations'.

    Parameters
    ----------

    painter : QPainter
      Lent for the call alone. Its pen is the same after it.
    """
    #  void QTextEngine::drawDecorations(QPainter *painter)
    self.uglySide.call(
        'ritual_cute_text_engine_draw_decorations',
        self._lentAddressOf(painter),
    )

  def clearDecorations(self) -> None:
    """
    Calls Qt's 'void QTextEngine::clearDecorations()': forgets the lines that
    were noted.
    """
    #  void QTextEngine::clearDecorations()
    self.uglySide.call('ritual_cute_text_engine_clear_decorations')
