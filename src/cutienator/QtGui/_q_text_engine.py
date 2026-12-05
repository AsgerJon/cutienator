"""
QTextEngine binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qtextengine_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QTextEngine to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList
from . import QTextCursor, QTextLayout

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QCharAttributes, QLineF
  from . import QAbstractTextDocumentLayout, QFixed, QFont, QFontEngine
  from . import QGlyphLayout, QPainter, QPen, QScriptItem, QScriptLine
  from . import QTextCharFormat, QTextFormatCollection, glyph_metrics_t
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCharAttributes = WAIT['QCharAttributes']
  QFixed = WAIT['QFixed']
  QFont = WAIT['QFont']
  QLineF = WAIT['QLineF']
  QPainter = WAIT['QPainter']
  QScriptItem = WAIT['QScriptItem']
  QScriptLine = WAIT['QScriptLine']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTextEngine(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTextEngine: a plain Python object standing in front
  of one C++ QTextEngine.

  C++ hands a QTextEngine around as a copy, so every C++ QTextEngine behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QTextEngine that has a ritual and that Python can
  call so far, 61 names in all: 'invalidate', 'clearLineData', 'validate',
  'itemize', 'isRightToLeft', 'bidiReorder', 'attributes', 'shape',
  'justify', 'alignLine', 'width', 'boundingBox', 'tightBoundingBox',
  'length', 'fontEngine', 'font', 'availableGlyphs', 'shapedGlyphs',
  'ensureSpace', 'freeMemory', 'findItem', 'formatCollection', 'format',
  'docLayout', 'formatIndex', 'calculateTabWidth', 'visualCursorMovement',
  'preeditAreaPosition', 'preeditAreaText', 'setPreeditArea', 'hasFormats',
  'formats', 'setFormats', 'init', 'indexFormats', 'resolveFormats',
  'atWordSeparator', 'elidedText', 'shapeLine', 'leadingSpaceWidth',
  'offsetInLigature', 'positionInLigature', 'previousLogicalPosition',
  'nextLogicalPosition', 'lineNumberForTextPosition',
  'positionAfterVisualMovement', 'resetFontEngineCache',
  'enableDelayDecorations', 'addUnderline', 'addStrikeOut', 'addOverline',
  'drawDecorations', 'clearDecorations', 'adjustUnderlines',
  'addItemDecoration', 'setBoundary', 'addRequiredBoundaries', 'shapeText',
  'endOfLine', 'beginningOfLine', 'getClusterLength'. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's QTextEngine
  that Python can read are attributes, 20 in all: 'lines', 'feCache', 'text',
  'fnt', 'rawFont', 'block', 'option', 'minWidth', 'maxWidth', 'position',
  'ignoreBidi', 'cacheGlyphs', 'stackEngine', 'forceJustification',
  'visualMovement', 'delayDecorations', 'useRawFont', 'layoutData',
  'specialData', 'buffer'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTextEngine::~QTextEngine()': the destructor: Python removes its
    C++ QTextEngine by it, and has no other use for it.
  - Qt's 'std::vector<int> QTextEngine::insertionPointsForLine(int lineNum)':
    gives a type Python has no way to take yet.
  - Qt's 'void QTextEngine::drawItemDecorationList(QPainter *painter, const
    ItemDecorationList &decorationList)': names a list of
    'QTextEngine::ItemDecoration', whose class has no rituals of that list,
    so its cute class makes no kind of list of it.
  - Qt's 'int QTextEngine::shapeTextWithHarfbuzzNG(const QScriptItem &si,
    const ushort *string, int stringBaseIndex, int stringLength, int
    itemLength, QFontEngine *fontEngine, QSpan<uint> itemBoundaries, bool
    kerningEnabled, bool hasLetterSpacing, const QMap<QFont::Tag, quint32>
    &features) const': takes a type Python has no way to hand over yet.
  - Qt's 'reads the data member ItemDecorationList
    QTextEngine::underlineList': a list of 'QTextEngine::ItemDecoration',
    whose class has no rituals of that list, so its cute class makes no kind
    of list of it.
  - Qt's 'reads the data member ItemDecorationList
    QTextEngine::strikeOutList': a list of 'QTextEngine::ItemDecoration',
    whose class has no rituals of that list, so its cute class makes no kind
    of list of it.
  - Qt's 'reads the data member ItemDecorationList
    QTextEngine::overlineList': a list of 'QTextEngine::ItemDecoration',
    whose class has no rituals of that list, so its cute class makes no kind
    of list of it.
  - Qt's 'writes the data member hb_buffer_t * QTextEngine::buffer': a data
    member of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 72 functions Qt declares: 1 takes or gives a type that cannot be
  passed yet; 1 the compiler refuses its ritual as it would be written here.

  What to expect
  --------------

  - The C++ QTextEngine is created at the first use, not by
    'QTextEngine(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTextEngine back gives a copy the ritual made for
    Python, in a new cute QTextEngine.
  - Each name of Qt's QTextEngine that has no cute function yet,
    'drawItemDecorationList', 'insertionPointsForLine', 'logClusters',
    'shapeTextWithHarfbuzzNG', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QTextEngine, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class LayoutState(CuteNum):
    """
    The enum 'QTextEngine::LayoutState' of Qt, with the 3 names Qt gives in
    it.
    """

    LayoutEmpty = Kee[int](0)
    InLayout = Kee[int](1)
    LayoutFailed = Kee[int](2)

  class Mode(CuteNum):
    """
    The enum 'QTextEngine::Mode' of Qt, with the 1 names Qt gives in it.
    """

    WidthOnly = Kee[int](7)

  #  The classes Qt writes inside QTextEngine, each a class in here as in
  #  C++.

  class FontEngineCache(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QTextEngine::FontEngineCache: a plain Python object
    standing in front of one C++ QTextEngine::FontEngineCache.

    C++ hands a QTextEngine::FontEngineCache around as a copy, so every C++
    QTextEngine::FontEngineCache behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QTextEngine::FontEngineCache that has a ritual and
    that Python can call so far, 1 name in all: 'reset'. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QTextEngine::FontEngineCache that Python can read are attributes, 5 in
    all: 'prevFontEngine', 'prevScaledFontEngine', 'prevScript',
    'prevPosition', 'prevLength'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QTextEngine::FontEngineCache::~FontEngineCache()': the
      destructor: Python removes its C++ QTextEngine::FontEngineCache by it,
      and has no other use for it.

    What to expect
    --------------

    - The C++ QTextEngine::FontEngineCache is created at the first use, not
      by 'QTextEngine::FontEngineCache(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QTextEngine::FontEngineCache back gives a copy the
      ritual made for Python, in a new cute QTextEngine::FontEngineCache.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QTextEngine::FontEngineCache'

    #  Qt's '~QTextEngine::FontEngineCache()'. Naming it makes this a value
    #  class: Python owns every C++ QTextEngine::FontEngineCache behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN11QTextEngine15FontEngineCacheD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QTextEngine::FontEngineCache, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    prevFontEngine = Field()
    prevScaledFontEngine = Field()
    prevScript = Field()
    prevPosition = Field()
    prevLength = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @prevFontEngine.GET
    def _getPrevFontEngine(self) -> Optional[QFontEngine]:
      """
      Reads Qt's data member 'QFontEngine *
      QTextEngine::FontEngineCache::prevFontEngine'.
      """
      #  reads the data member QFontEngine *
      #      QTextEngine::FontEngineCache::prevFontEngine
      address = self.uglySide.call(
          'ritual_get_11QTextEngine15FontEngineCache14prevFontEngine',
      )
      from . import QFontEngine
      return QFontEngine._cuteAt(address)

    @prevScaledFontEngine.GET
    def _getPrevScaledFontEngine(self) -> Optional[QFontEngine]:
      """
      Reads Qt's data member 'QFontEngine *
      QTextEngine::FontEngineCache::prevScaledFontEngine'.
      """
      #  reads the data member QFontEngine *
      #      QTextEngine::FontEngineCache::prevScaledFontEngine
      address = self.uglySide.call(
          'ritual_get_11QTextEngine15FontEngineCache20prevScaledFontEngine',
      )
      from . import QFontEngine
      return QFontEngine._cuteAt(address)

    @prevScript.GET
    def _getPrevScript(self) -> int:
      """
      Reads Qt's data member 'int QTextEngine::FontEngineCache::prevScript'.
      """
      #  reads the data member int QTextEngine::FontEngineCache::prevScript
      return self.uglySide.call(
          'ritual_get_11QTextEngine15FontEngineCache10prevScript',
      )

    @prevPosition.GET
    def _getPrevPosition(self) -> int:
      """
      Reads Qt's data member 'int
      QTextEngine::FontEngineCache::prevPosition'.
      """
      #  reads the data member int QTextEngine::FontEngineCache::prevPosition
      return self.uglySide.call(
          'ritual_get_11QTextEngine15FontEngineCache12prevPosition',
      )

    @prevLength.GET
    def _getPrevLength(self) -> int:
      """
      Reads Qt's data member 'int QTextEngine::FontEngineCache::prevLength'.
      """
      #  reads the data member int QTextEngine::FontEngineCache::prevLength
      return self.uglySide.call(
          'ritual_get_11QTextEngine15FontEngineCache10prevLength',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @prevFontEngine.SET
    def _setPrevFontEngine(self, value: QFontEngine) -> None:
      """
      Writes Qt's data member 'QFontEngine *
      QTextEngine::FontEngineCache::prevFontEngine'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QFontEngine
      if not isinstance(value, (QFontEngine, NoneType)):
        raise TypeException('prevFontEngine', value, QFontEngine, NoneType)
      #  writes the data member QFontEngine *
      #      QTextEngine::FontEngineCache::prevFontEngine
      self.uglySide.call(
          'ritual_set_11QTextEngine15FontEngineCache14prevFontEngine',
          self._addressOf(value),
      )

    @prevScaledFontEngine.SET
    def _setPrevScaledFontEngine(self, value: QFontEngine) -> None:
      """
      Writes Qt's data member 'QFontEngine *
      QTextEngine::FontEngineCache::prevScaledFontEngine'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from . import QFontEngine
      if not isinstance(value, (QFontEngine, NoneType)):
        raise TypeException(
            'prevScaledFontEngine', value, QFontEngine, NoneType)
      #  writes the data member QFontEngine *
      #      QTextEngine::FontEngineCache::prevScaledFontEngine
      self.uglySide.call(
          'ritual_set_11QTextEngine15FontEngineCache20prevScaledFontEngine',
          self._addressOf(value),
      )

    @prevScript.SET
    def _setPrevScript(self, value: int) -> None:
      """
      Writes Qt's data member 'int QTextEngine::FontEngineCache::prevScript'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('prevScript', value, int)
      #  writes the data member int QTextEngine::FontEngineCache::prevScript
      self.uglySide.call(
          'ritual_set_11QTextEngine15FontEngineCache10prevScript', value,
      )

    @prevPosition.SET
    def _setPrevPosition(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QTextEngine::FontEngineCache::prevPosition'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('prevPosition', value, int)
      #  writes the data member int
      #      QTextEngine::FontEngineCache::prevPosition
      self.uglySide.call(
          'ritual_set_11QTextEngine15FontEngineCache12prevPosition', value,
      )

    @prevLength.SET
    def _setPrevLength(self, value: int) -> None:
      """
      Writes Qt's data member 'int QTextEngine::FontEngineCache::prevLength'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('prevLength', value, int)
      #  writes the data member int QTextEngine::FontEngineCache::prevLength
      self.uglySide.call(
          'ritual_set_11QTextEngine15FontEngineCache10prevLength', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> FontEngineCache:
      """
      Gives a new QTextEngine::FontEngineCache made by Qt's copy constructor:
      a C++ QTextEngine::FontEngineCache of its own, which Python owns,
      holding what this one holds.
      """
      return QTextEngine.FontEngineCache(self)

    def __deepcopy__(self, memo: dict) -> FontEngineCache:
      """As '__copy__': C++ copies a QTextEngine::FontEngineCache whole."""
      return QTextEngine.FontEngineCache(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QTextEngine::FontEngineCache::FontEngineCache()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtextengine-fontenginecache.html#FontEngineCache
      """
      #  QTextEngine::FontEngineCache::FontEngineCache()
      self._noteCreation(
          QTextEngine.FontEngineCache, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN11QTextEngine15FontEngineCacheC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QTextEngine.FontEngineCache) -> None:
      """
      Notes what was given, for Qt's
      'QTextEngine::FontEngineCache::FontEngineCache(const
      QTextEngine::FontEngineCache &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtextengine-fontenginecache.html#FontEngineCache

      Parameters
      ----------

      other : QTextEngine.FontEngineCache
        Passed on as a value: Qt reads the C++ QTextEngine::FontEngineCache,
        which stays Python's own.
      """
      #  QTextEngine::FontEngineCache::FontEngineCache(const
      #      QTextEngine::FontEngineCache &other)
      self._noteCreation(
          QTextEngine.FontEngineCache, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN11QTextEngine15FontEngineCacheC1ERKS0_',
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

    def reset(self) -> None:
      """
      Calls Qt's 'void QTextEngine::FontEngineCache::reset()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qtextengine-fontenginecache.html#reset
      """
      #  void QTextEngine::FontEngineCache::reset()
      self.uglySide.call('ritual_ZN11QTextEngine15FontEngineCache5resetEv')

  class ItemDecoration(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QTextEngine::ItemDecoration: a plain Python object
    standing in front of one C++ QTextEngine::ItemDecoration.

    C++ hands a QTextEngine::ItemDecoration around as a copy, so every C++
    QTextEngine::ItemDecoration behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QTextEngine::ItemDecoration yet. It can be made from
    Python, in 3 ways; see '__init__'. The data members of Qt's
    QTextEngine::ItemDecoration that Python can read are attributes, 4 in
    all: 'x1', 'x2', 'y', 'pen'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QTextEngine::ItemDecoration::~ItemDecoration()': the destructor:
      Python removes its C++ QTextEngine::ItemDecoration by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QTextEngine::ItemDecoration is created at the first use, not by
      'QTextEngine::ItemDecoration(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QTextEngine::ItemDecoration back gives a copy the
      ritual made for Python, in a new cute QTextEngine::ItemDecoration.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QPen = WAIT['QPen']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QTextEngine::ItemDecoration'

    #  Qt's '~QTextEngine::ItemDecoration()'. Naming it makes this a value
    #  class: Python owns every C++ QTextEngine::ItemDecoration behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN11QTextEngine14ItemDecorationD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QTextEngine::ItemDecoration, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    x1 = Field()
    x2 = Field()
    y = Field()
    pen = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @x1.GET
    def _getX1(self) -> float:
      """
      Reads Qt's data member 'qreal QTextEngine::ItemDecoration::x1'.
      """
      #  reads the data member qreal QTextEngine::ItemDecoration::x1
      return self.uglySide.call(
          'ritual_get_11QTextEngine14ItemDecoration2x1',
      )

    @x2.GET
    def _getX2(self) -> float:
      """
      Reads Qt's data member 'qreal QTextEngine::ItemDecoration::x2'.
      """
      #  reads the data member qreal QTextEngine::ItemDecoration::x2
      return self.uglySide.call(
          'ritual_get_11QTextEngine14ItemDecoration2x2',
      )

    @y.GET
    def _getY(self) -> float:
      """
      Reads Qt's data member 'qreal QTextEngine::ItemDecoration::y'.
      """
      #  reads the data member qreal QTextEngine::ItemDecoration::y
      return self.uglySide.call('ritual_get_11QTextEngine14ItemDecoration1y')

    @pen.GET
    def _getPen(self) -> QPen:
      """
      Reads Qt's data member 'QPen QTextEngine::ItemDecoration::pen' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QTextEngine::ItemDecoration. It keeps this
      object alive while it is held.
      """
      #  reads the data member QPen QTextEngine::ItemDecoration::pen
      address = self.uglySide.call(
          'ritual_get_11QTextEngine14ItemDecoration3pen',
      )
      from . import QPen
      return QPen._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @x1.SET
    def _setX1(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal QTextEngine::ItemDecoration::x1'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('x1', value, int, float)
      #  writes the data member qreal QTextEngine::ItemDecoration::x1
      self.uglySide.call(
          'ritual_set_11QTextEngine14ItemDecoration2x1', value,
      )

    @x2.SET
    def _setX2(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal QTextEngine::ItemDecoration::x2'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('x2', value, int, float)
      #  writes the data member qreal QTextEngine::ItemDecoration::x2
      self.uglySide.call(
          'ritual_set_11QTextEngine14ItemDecoration2x2', value,
      )

    @y.SET
    def _setY(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal QTextEngine::ItemDecoration::y'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('y', value, int, float)
      #  writes the data member qreal QTextEngine::ItemDecoration::y
      self.uglySide.call('ritual_set_11QTextEngine14ItemDecoration1y', value)

    @pen.SET
    def _setPen(self, value: QPen) -> None:
      """
      Writes Qt's data member 'QPen QTextEngine::ItemDecoration::pen'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QPen
      if not isinstance(value, QPen):
        raise TypeException('pen', value, QPen)
      #  writes the data member QPen QTextEngine::ItemDecoration::pen
      self.uglySide.call(
          'ritual_set_11QTextEngine14ItemDecoration3pen',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ItemDecoration:
      """
      Gives a new QTextEngine::ItemDecoration made by Qt's copy constructor:
      a C++ QTextEngine::ItemDecoration of its own, which Python owns,
      holding what this one holds.
      """
      return QTextEngine.ItemDecoration(self)

    def __deepcopy__(self, memo: dict) -> ItemDecoration:
      """As '__copy__': C++ copies a QTextEngine::ItemDecoration whole."""
      return QTextEngine.ItemDecoration(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QTextEngine::ItemDecoration::ItemDecoration()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtextengine-itemdecoration.html#ItemDecoration
      """
      #  QTextEngine::ItemDecoration::ItemDecoration()
      self._noteCreation(
          QTextEngine.ItemDecoration, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN11QTextEngine14ItemDecorationC1Ev',
          ))

    @overload(float, float, float, QPen)
    def __init__(self, x1: float, x2: float, y: float, pen: QPen) -> None:
      """
      Notes what was given, for Qt's
      'QTextEngine::ItemDecoration::ItemDecoration(qreal x1, qreal x2, qreal
      y, const QPen &pen)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtextengine-itemdecoration.html#ItemDecoration

      Parameters
      ----------

      x1 : float
        Passed on as it is.

      x2 : float
        Passed on as it is.

      y : float
        Passed on as it is.

      pen : QPen
        Passed on as a value: Qt reads the C++ QPen, which stays Python's
        own.
      """
      #  QTextEngine::ItemDecoration::ItemDecoration(qreal x1, qreal x2,
      #      qreal y, const QPen &pen)
      self._noteCreation(
          QTextEngine.ItemDecoration, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN11QTextEngine14ItemDecorationC1EdddRK4QPen',
              x1, x2, y, self._valueOf(pen),
          ))

    @overload(THIS)
    def __init__(self, other: QTextEngine.ItemDecoration) -> None:
      """
      Notes what was given, for Qt's
      'QTextEngine::ItemDecoration::ItemDecoration(const
      QTextEngine::ItemDecoration &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtextengine-itemdecoration.html#ItemDecoration

      Parameters
      ----------

      other : QTextEngine.ItemDecoration
        Passed on as a value: Qt reads the C++ QTextEngine::ItemDecoration,
        which stays Python's own.
      """
      #  QTextEngine::ItemDecoration::ItemDecoration(const
      #      QTextEngine::ItemDecoration &other)
      self._noteCreation(
          QTextEngine.ItemDecoration, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN11QTextEngine14ItemDecorationC1ERKS0_',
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

  class LayoutData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QTextEngine::LayoutData: a plain Python object
    standing in front of one C++ QTextEngine::LayoutData.

    C++ hands a QTextEngine::LayoutData around as a copy, so every C++
    QTextEngine::LayoutData behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QTextEngine::LayoutData that has a ritual and that
    Python can call so far, 1 name in all: 'reallocate'. It can be made from
    Python, in 3 ways; see '__init__'. The data members of Qt's
    QTextEngine::LayoutData that Python can read are attributes, 12 in all:
    'items', 'allocated', 'available_glyphs', 'memory', 'glyphLayout',
    'used', 'hasBidi', 'layoutState', 'memory_on_stack',
    'haveCharAttributes', 'currentMaxWidth', 'string'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QTextEngine::LayoutData::~LayoutData()': the destructor: Python
      removes its C++ QTextEngine::LayoutData by it, and has no other use for
      it.
    - Qt's 'writes the data member void ** QTextEngine::LayoutData::memory':
      a data member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QTextEngine::LayoutData is created at the first use, not by
      'QTextEngine::LayoutData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QTextEngine::LayoutData back gives a copy the
      ritual made for Python, in a new cute QTextEngine::LayoutData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QTextEngine::LayoutData'

    #  Qt's '~QTextEngine::LayoutData()'. Naming it makes this a value class:
    #  Python owns every C++ QTextEngine::LayoutData behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN11QTextEngine10LayoutDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QTextEngine::LayoutData, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    items = Field()
    allocated = Field()
    available_glyphs = Field()
    memory = Field()
    glyphLayout = Field()
    used = Field()
    hasBidi = Field()
    layoutState = Field()
    memory_on_stack = Field()
    haveCharAttributes = Field()
    currentMaxWidth = Field()
    string = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @items.GET
    def _getItems(self) -> QList[QScriptItem]:
      """
      Reads Qt's data member 'QScriptItemArray
      QTextEngine::LayoutData::items' in place: what it gives stands for the
      member itself, and a change made through it changes this
      QTextEngine::LayoutData. It keeps this object alive while it is held.
      """
      #  reads the data member QScriptItemArray
      #      QTextEngine::LayoutData::items
      address = self.uglySide.call(
          'ritual_get_11QTextEngine10LayoutData5items',
      )
      from . import QScriptItem
      return QList[QScriptItem]._cuteInside(address, self)

    @allocated.GET
    def _getAllocated(self) -> int:
      """
      Reads Qt's data member 'qsizetype QTextEngine::LayoutData::allocated'.
      """
      #  reads the data member qsizetype QTextEngine::LayoutData::allocated
      return self.uglySide.call(
          'ritual_get_11QTextEngine10LayoutData9allocated',
      )

    @available_glyphs.GET
    def _getAvailable_glyphs(self) -> int:
      """
      Reads Qt's data member 'qsizetype
      QTextEngine::LayoutData::available_glyphs'.
      """
      #  reads the data member qsizetype
      #      QTextEngine::LayoutData::available_glyphs
      return self.uglySide.call(
          'ritual_get_11QTextEngine10LayoutData16available_glyphs',
      )

    @memory.GET
    def _getMemory(self) -> Optional[int]:
      """
      Reads Qt's data member 'void ** QTextEngine::LayoutData::memory'.
      """
      #  reads the data member void ** QTextEngine::LayoutData::memory
      return self.uglySide.call(
          'ritual_get_11QTextEngine10LayoutData6memory',
      )

    @glyphLayout.GET
    def _getGlyphLayout(self) -> QGlyphLayout:
      """
      Reads Qt's data member 'QGlyphLayout
      QTextEngine::LayoutData::glyphLayout' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QTextEngine::LayoutData. It keeps this object alive while it is held.
      """
      #  reads the data member QGlyphLayout
      #      QTextEngine::LayoutData::glyphLayout
      address = self.uglySide.call(
          'ritual_get_11QTextEngine10LayoutData11glyphLayout',
      )
      from . import QGlyphLayout
      return QGlyphLayout._cuteInside(address, self)

    @used.GET
    def _getUsed(self) -> int:
      """
      Reads Qt's data member 'int QTextEngine::LayoutData::used'.
      """
      #  reads the data member int QTextEngine::LayoutData::used
      return self.uglySide.call('ritual_get_11QTextEngine10LayoutData4used')

    @hasBidi.GET
    def _getHasBidi(self) -> int:
      """
      Reads Qt's data member 'uint QTextEngine::LayoutData::hasBidi'.
      """
      #  reads the data member uint QTextEngine::LayoutData::hasBidi
      return self.uglySide.call(
          'ritual_get_11QTextEngine10LayoutData7hasBidi',
      )

    @layoutState.GET
    def _getLayoutState(self) -> int:
      """
      Reads Qt's data member 'uint QTextEngine::LayoutData::layoutState'.
      """
      #  reads the data member uint QTextEngine::LayoutData::layoutState
      return self.uglySide.call(
          'ritual_get_11QTextEngine10LayoutData11layoutState',
      )

    @memory_on_stack.GET
    def _getMemory_on_stack(self) -> int:
      """
      Reads Qt's data member 'uint QTextEngine::LayoutData::memory_on_stack'.
      """
      #  reads the data member uint QTextEngine::LayoutData::memory_on_stack
      return self.uglySide.call(
          'ritual_get_11QTextEngine10LayoutData15memory_on_stack',
      )

    @haveCharAttributes.GET
    def _getHaveCharAttributes(self) -> int:
      """
      Reads Qt's data member 'uint
      QTextEngine::LayoutData::haveCharAttributes'.
      """
      #  reads the data member uint
      #      QTextEngine::LayoutData::haveCharAttributes
      return self.uglySide.call(
          'ritual_get_11QTextEngine10LayoutData18haveCharAttributes',
      )

    @currentMaxWidth.GET
    def _getCurrentMaxWidth(self) -> QFixed:
      """
      Reads Qt's data member 'QFixed
      QTextEngine::LayoutData::currentMaxWidth' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QTextEngine::LayoutData. It keeps this object alive while it is held.
      """
      #  reads the data member QFixed
      #      QTextEngine::LayoutData::currentMaxWidth
      address = self.uglySide.call(
          'ritual_get_11QTextEngine10LayoutData15currentMaxWidth',
      )
      from . import QFixed
      return QFixed._cuteInside(address, self)

    @string.GET
    def _getString(self) -> str:
      """
      Reads Qt's data member 'QString QTextEngine::LayoutData::string'.
      """
      #  reads the data member QString QTextEngine::LayoutData::string
      return self.uglySide.call(
          'ritual_get_11QTextEngine10LayoutData6string',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @items.SET
    def _setItems(self, value: QList[QScriptItem]) -> None:
      """
      Writes Qt's data member 'QScriptItemArray
      QTextEngine::LayoutData::items'. Anything but what the member holds is
      refused with 'TypeException'.
      """
      from . import QScriptItem
      if isinstance(value, (list, tuple)):
        value = QList[QScriptItem](value)
      if not isinstance(value, QList[QScriptItem]):
        raise TypeException('items', value, QList[QScriptItem])
      #  writes the data member QScriptItemArray
      #      QTextEngine::LayoutData::items
      self.uglySide.call(
          'ritual_set_11QTextEngine10LayoutData5items', self._valueOf(value),
      )

    @allocated.SET
    def _setAllocated(self, value: int) -> None:
      """
      Writes Qt's data member 'qsizetype QTextEngine::LayoutData::allocated'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('allocated', value, int)
      #  writes the data member qsizetype QTextEngine::LayoutData::allocated
      self.uglySide.call(
          'ritual_set_11QTextEngine10LayoutData9allocated', value,
      )

    @available_glyphs.SET
    def _setAvailable_glyphs(self, value: int) -> None:
      """
      Writes Qt's data member 'qsizetype
      QTextEngine::LayoutData::available_glyphs'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('available_glyphs', value, int)
      #  writes the data member qsizetype
      #      QTextEngine::LayoutData::available_glyphs
      self.uglySide.call(
          'ritual_set_11QTextEngine10LayoutData16available_glyphs', value,
      )

    @glyphLayout.SET
    def _setGlyphLayout(self, value: QGlyphLayout) -> None:
      """
      Writes Qt's data member 'QGlyphLayout
      QTextEngine::LayoutData::glyphLayout'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QGlyphLayout
      if not isinstance(value, QGlyphLayout):
        raise TypeException('glyphLayout', value, QGlyphLayout)
      #  writes the data member QGlyphLayout
      #      QTextEngine::LayoutData::glyphLayout
      self.uglySide.call(
          'ritual_set_11QTextEngine10LayoutData11glyphLayout',
          self._valueOf(value, 'QGlyphLayout'),
      )

    @used.SET
    def _setUsed(self, value: int) -> None:
      """
      Writes Qt's data member 'int QTextEngine::LayoutData::used'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('used', value, int)
      #  writes the data member int QTextEngine::LayoutData::used
      self.uglySide.call('ritual_set_11QTextEngine10LayoutData4used', value)

    @hasBidi.SET
    def _setHasBidi(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QTextEngine::LayoutData::hasBidi'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('hasBidi', value, int)
      #  writes the data member uint QTextEngine::LayoutData::hasBidi
      self.uglySide.call(
          'ritual_set_11QTextEngine10LayoutData7hasBidi', value,
      )

    @layoutState.SET
    def _setLayoutState(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QTextEngine::LayoutData::layoutState'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('layoutState', value, int)
      #  writes the data member uint QTextEngine::LayoutData::layoutState
      self.uglySide.call(
          'ritual_set_11QTextEngine10LayoutData11layoutState', value,
      )

    @memory_on_stack.SET
    def _setMemory_on_stack(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QTextEngine::LayoutData::memory_on_stack'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('memory_on_stack', value, int)
      #  writes the data member uint QTextEngine::LayoutData::memory_on_stack
      self.uglySide.call(
          'ritual_set_11QTextEngine10LayoutData15memory_on_stack', value,
      )

    @haveCharAttributes.SET
    def _setHaveCharAttributes(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QTextEngine::LayoutData::haveCharAttributes'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('haveCharAttributes', value, int)
      #  writes the data member uint
      #      QTextEngine::LayoutData::haveCharAttributes
      self.uglySide.call(
          'ritual_set_11QTextEngine10LayoutData18haveCharAttributes', value,
      )

    @currentMaxWidth.SET
    def _setCurrentMaxWidth(self, value: QFixed) -> None:
      """
      Writes Qt's data member 'QFixed
      QTextEngine::LayoutData::currentMaxWidth'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QFixed
      if not isinstance(value, QFixed):
        raise TypeException('currentMaxWidth', value, QFixed)
      #  writes the data member QFixed
      #      QTextEngine::LayoutData::currentMaxWidth
      self.uglySide.call(
          'ritual_set_11QTextEngine10LayoutData15currentMaxWidth',
          self._valueOf(value),
      )

    @string.SET
    def _setString(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QTextEngine::LayoutData::string'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('string', value, str)
      #  writes the data member QString QTextEngine::LayoutData::string
      self.uglySide.call(
          'ritual_set_11QTextEngine10LayoutData6string', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> LayoutData:
      """
      Gives a new QTextEngine::LayoutData made by Qt's copy constructor: a
      C++ QTextEngine::LayoutData of its own, which Python owns, holding what
      this one holds.
      """
      return QTextEngine.LayoutData(self)

    def __deepcopy__(self, memo: dict) -> LayoutData:
      """As '__copy__': C++ copies a QTextEngine::LayoutData whole."""
      return QTextEngine.LayoutData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QTextEngine::LayoutData::LayoutData()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtextengine-layoutdata.html#LayoutData
      """
      #  QTextEngine::LayoutData::LayoutData()
      self._noteCreation(QTextEngine.LayoutData, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN11QTextEngine10LayoutDataC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QTextEngine.LayoutData) -> None:
      """
      Notes what was given, for Qt's
      'QTextEngine::LayoutData::LayoutData(const QTextEngine::LayoutData
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtextengine-layoutdata.html#LayoutData

      Parameters
      ----------

      other : QTextEngine.LayoutData
        Passed on as a value: Qt reads the C++ QTextEngine::LayoutData, which
        stays Python's own.
      """
      #  QTextEngine::LayoutData::LayoutData(const QTextEngine::LayoutData
      #      &other)
      self._noteCreation(QTextEngine.LayoutData, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN11QTextEngine10LayoutDataC1ERKS0_',
          self._valueOf(other),
      ))

    @overload(str, object, int)
    def __init__(
        self,
        str: str,
        stack_memory: object,
        mem_size: int,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QTextEngine::LayoutData::LayoutData(const QString &str, void
      **stack_memory, qsizetype mem_size)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtextengine-layoutdata.html#LayoutData

      Parameters
      ----------

      str : str
        Passed on as it is: a QString is made of it for the call.

      stack_memory : object
        Memory Qt writes: a writable object with the buffer protocol, as a
        bytearray, a writable memoryview or an array.array, as large as Qt
        needs: Python cannot know how much Qt writes there. Qt is handed
        where it begins. An int is taken as an address and passed on as it
        is, and None as no address.

      mem_size : int
        Passed on as it is.
      """
      #  QTextEngine::LayoutData::LayoutData(const QString &str, void
      #      **stack_memory, qsizetype mem_size)
      stack_memory = self._memoryOf(stack_memory, ctypes.c_void_p, True)
      self._noteCreation(QTextEngine.LayoutData, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN11QTextEngine10LayoutDataC1ERK7QStringPPvx',
          str, stack_memory[0], mem_size,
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
    def reallocate(self, totalGlyphs: int) -> bool:
      """
      Calls Qt's 'bool QTextEngine::LayoutData::reallocate(int totalGlyphs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qtextengine-layoutdata.html#reallocate

      Parameters
      ----------

      totalGlyphs : int
        Passed on as it is.
      """
      #  bool QTextEngine::LayoutData::reallocate(int totalGlyphs)
      return self.uglySide.call(
          'ritual_ZN11QTextEngine10LayoutData10reallocateEi', totalGlyphs,
      )

  class SpecialData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QTextEngine::SpecialData: a plain Python object
    standing in front of one C++ QTextEngine::SpecialData.

    What exists
    -----------

    No function of Qt's QTextEngine::SpecialData yet. It can be made from
    Python, in 1 way; see '__init__'. The data members of Qt's
    QTextEngine::SpecialData that Python can read are attributes, 4 in all:
    'preeditPosition', 'preeditText', 'formats', 'resolvedFormats'; see the
    section 'NAMESPACE'.

    What to expect
    --------------

    - The C++ QTextEngine::SpecialData is created at the first use, not by
      'QTextEngine::SpecialData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QTextEngine::SpecialData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QTextEngine::SpecialData'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QTextEngine::SpecialData, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    preeditPosition = Field()
    preeditText = Field()
    formats = Field()
    resolvedFormats = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @preeditPosition.GET
    def _getPreeditPosition(self) -> int:
      """
      Reads Qt's data member 'int QTextEngine::SpecialData::preeditPosition'.
      """
      #  reads the data member int QTextEngine::SpecialData::preeditPosition
      return self.uglySide.call(
          'ritual_get_11QTextEngine11SpecialData15preeditPosition',
      )

    @preeditText.GET
    def _getPreeditText(self) -> str:
      """
      Reads Qt's data member 'QString QTextEngine::SpecialData::preeditText'.
      """
      #  reads the data member QString QTextEngine::SpecialData::preeditText
      return self.uglySide.call(
          'ritual_get_11QTextEngine11SpecialData11preeditText',
      )

    @formats.GET
    def _getFormats(self) -> QList[QTextLayout.FormatRange]:
      """
      Reads Qt's data member 'QList<QTextLayout::FormatRange>
      QTextEngine::SpecialData::formats' in place: what it gives stands for
      the member itself, and a change made through it changes this
      QTextEngine::SpecialData. It keeps this object alive while it is held.
      """
      #  reads the data member QList<QTextLayout::FormatRange>
      #      QTextEngine::SpecialData::formats
      address = self.uglySide.call(
          'ritual_get_11QTextEngine11SpecialData7formats',
      )
      return QList[QTextLayout.FormatRange]._cuteInside(address, self)

    @resolvedFormats.GET
    def _getResolvedFormats(self) -> QList[QTextCharFormat]:
      """
      Reads Qt's data member 'QList<QTextCharFormat>
      QTextEngine::SpecialData::resolvedFormats' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QTextEngine::SpecialData. It keeps this object alive while it is held.
      """
      #  reads the data member QList<QTextCharFormat>
      #      QTextEngine::SpecialData::resolvedFormats
      address = self.uglySide.call(
          'ritual_get_11QTextEngine11SpecialData15resolvedFormats',
      )
      from . import QTextCharFormat
      return QList[QTextCharFormat]._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @preeditPosition.SET
    def _setPreeditPosition(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QTextEngine::SpecialData::preeditPosition'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('preeditPosition', value, int)
      #  writes the data member int QTextEngine::SpecialData::preeditPosition
      self.uglySide.call(
          'ritual_set_11QTextEngine11SpecialData15preeditPosition', value,
      )

    @preeditText.SET
    def _setPreeditText(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QTextEngine::SpecialData::preeditText'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('preeditText', value, str)
      #  writes the data member QString QTextEngine::SpecialData::preeditText
      self.uglySide.call(
          'ritual_set_11QTextEngine11SpecialData11preeditText', value,
      )

    @formats.SET
    def _setFormats(self, value: QList[QTextLayout.FormatRange]) -> None:
      """
      Writes Qt's data member 'QList<QTextLayout::FormatRange>
      QTextEngine::SpecialData::formats'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList[QTextLayout.FormatRange](value)
      if not isinstance(value, QList[QTextLayout.FormatRange]):
        raise TypeException('formats', value, QList[QTextLayout.FormatRange])
      #  writes the data member QList<QTextLayout::FormatRange>
      #      QTextEngine::SpecialData::formats
      self.uglySide.call(
          'ritual_set_11QTextEngine11SpecialData7formats',
          self._valueOf(value),
      )

    @resolvedFormats.SET
    def _setResolvedFormats(self, value: QList[QTextCharFormat]) -> None:
      """
      Writes Qt's data member 'QList<QTextCharFormat>
      QTextEngine::SpecialData::resolvedFormats'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QTextCharFormat
      if isinstance(value, (list, tuple)):
        value = QList[QTextCharFormat](value)
      if not isinstance(value, QList[QTextCharFormat]):
        raise TypeException('resolvedFormats', value, QList[QTextCharFormat])
      #  writes the data member QList<QTextCharFormat>
      #      QTextEngine::SpecialData::resolvedFormats
      self.uglySide.call(
          'ritual_set_11QTextEngine11SpecialData15resolvedFormats',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QTextEngine::SpecialData::SpecialData()', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtextengine-specialdata.html#SpecialData
      """
      #  QTextEngine::SpecialData::SpecialData()
      self._noteCreation(QTextEngine.SpecialData, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN11QTextEngine11SpecialDataC1Ev',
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
  @overload(int, object)
  def bidiReorder(numRuns: int, levels: object) -> int:
    """
    Calls Qt's 'void QTextEngine::bidiReorder(int numRuns, const quint8
    *levels, int *visualOrder)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#bidiReorder

    Parameters
    ----------

    numRuns : int
      Passed on as it is.

    levels : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    Returns
    -------

    int
      What Qt left in 'visualOrder', in that order.
    """
    #  void QTextEngine::bidiReorder(int numRuns, const quint8 *levels, int
    #      *visualOrder)
    levels = CuteMixin._memoryOf(levels, ctypes.c_ubyte, False)
    visualOrder = ctypes.c_int()
    Rituals.callFrom(
        'QtGui', 'ritual_ZN11QTextEngine11bidiReorderEiPKhPi',
        numRuns, levels[0], ctypes.addressof(visualOrder),
    )
    return visualOrder.value

  @staticmethod
  @overload(THIS)
  @overload(NoneType)
  def init(e: Optional[QTextEngine]) -> None:
    """
    Calls Qt's 'void QTextEngine::init(QTextEngine *e)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#init

    Parameters
    ----------

    e : Optional[QTextEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QTextEngine::init(QTextEngine *e)
    Rituals.callFrom(
        'QtGui', 'ritual_ZN11QTextEngine4initEPS_', CuteMixin._addressOf(e),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextEngine'

  #  Qt's '~QTextEngine()'. Naming it makes this a value class: Python owns
  #  every C++ QTextEngine behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QTextEngineD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTextEngine, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  lines = Field()
  feCache = Field()
  text = Field()
  fnt = Field()
  rawFont = Field()
  block = Field()
  option = Field()
  minWidth = Field()
  maxWidth = Field()
  position = Field()
  ignoreBidi = Field()
  cacheGlyphs = Field()
  stackEngine = Field()
  forceJustification = Field()
  visualMovement = Field()
  delayDecorations = Field()
  useRawFont = Field()
  layoutData = Field()
  specialData = Field()
  buffer = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lines.GET
  def _getLines(self) -> QList[QScriptLine]:
    """
    Reads Qt's data member 'QScriptLineArray QTextEngine::lines' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QTextEngine. It keeps this object alive while it is held.
    """
    #  reads the data member QScriptLineArray QTextEngine::lines
    address = self.uglySide.call('ritual_get_11QTextEngine5lines')
    from . import QScriptLine
    return QList[QScriptLine]._cuteInside(address, self)

  @feCache.GET
  def _getFeCache(self) -> FontEngineCache:
    """
    Reads Qt's data member 'QTextEngine::FontEngineCache
    QTextEngine::feCache' in place: what it gives stands for the member
    itself, and a change made through it changes this QTextEngine. It keeps
    this object alive while it is held.
    """
    #  reads the data member FontEngineCache QTextEngine::feCache
    address = self.uglySide.call('ritual_get_11QTextEngine7feCache')
    return QTextEngine.FontEngineCache._cuteInside(address, self)

  @text.GET
  def _getText(self) -> str:
    """
    Reads Qt's data member 'QString QTextEngine::text'.
    """
    #  reads the data member QString QTextEngine::text
    return self.uglySide.call('ritual_get_11QTextEngine4text')

  @fnt.GET
  def _getFnt(self) -> QFont:
    """
    Reads Qt's data member 'QFont QTextEngine::fnt' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QTextEngine. It keeps this object alive while it is held.
    """
    #  reads the data member QFont QTextEngine::fnt
    address = self.uglySide.call('ritual_get_11QTextEngine3fnt')
    from . import QFont
    return QFont._cuteInside(address, self)

  @rawFont.GET
  def _getRawFont(self) -> QRawFont:
    """
    Reads Qt's data member 'QRawFont QTextEngine::rawFont' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QTextEngine. It keeps this object alive while it is held.
    """
    #  reads the data member QRawFont QTextEngine::rawFont
    address = self.uglySide.call('ritual_get_11QTextEngine7rawFont')
    from . import QRawFont
    return QRawFont._cuteInside(address, self)

  @block.GET
  def _getBlock(self) -> QTextBlock:
    """
    Reads Qt's data member 'QTextBlock QTextEngine::block' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QTextEngine. It keeps this object alive while it is held.
    """
    #  reads the data member QTextBlock QTextEngine::block
    address = self.uglySide.call('ritual_get_11QTextEngine5block')
    from . import QTextBlock
    return QTextBlock._cuteInside(address, self)

  @option.GET
  def _getOption(self) -> QTextOption:
    """
    Reads Qt's data member 'QTextOption QTextEngine::option' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QTextEngine. It keeps this object alive while it is held.
    """
    #  reads the data member QTextOption QTextEngine::option
    address = self.uglySide.call('ritual_get_11QTextEngine6option')
    from . import QTextOption
    return QTextOption._cuteInside(address, self)

  @minWidth.GET
  def _getMinWidth(self) -> QFixed:
    """
    Reads Qt's data member 'QFixed QTextEngine::minWidth' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QTextEngine. It keeps this object alive while it is held.
    """
    #  reads the data member QFixed QTextEngine::minWidth
    address = self.uglySide.call('ritual_get_11QTextEngine8minWidth')
    from . import QFixed
    return QFixed._cuteInside(address, self)

  @maxWidth.GET
  def _getMaxWidth(self) -> QFixed:
    """
    Reads Qt's data member 'QFixed QTextEngine::maxWidth' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QTextEngine. It keeps this object alive while it is held.
    """
    #  reads the data member QFixed QTextEngine::maxWidth
    address = self.uglySide.call('ritual_get_11QTextEngine8maxWidth')
    from . import QFixed
    return QFixed._cuteInside(address, self)

  @position.GET
  def _getPosition(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QTextEngine::position' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QTextEngine. It keeps this object alive while it is held.
    """
    #  reads the data member QPointF QTextEngine::position
    address = self.uglySide.call('ritual_get_11QTextEngine8position')
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @ignoreBidi.GET
  def _getIgnoreBidi(self) -> int:
    """
    Reads Qt's data member 'uint QTextEngine::ignoreBidi'.
    """
    #  reads the data member uint QTextEngine::ignoreBidi
    return self.uglySide.call('ritual_get_11QTextEngine10ignoreBidi')

  @cacheGlyphs.GET
  def _getCacheGlyphs(self) -> int:
    """
    Reads Qt's data member 'uint QTextEngine::cacheGlyphs'.
    """
    #  reads the data member uint QTextEngine::cacheGlyphs
    return self.uglySide.call('ritual_get_11QTextEngine11cacheGlyphs')

  @stackEngine.GET
  def _getStackEngine(self) -> int:
    """
    Reads Qt's data member 'uint QTextEngine::stackEngine'.
    """
    #  reads the data member uint QTextEngine::stackEngine
    return self.uglySide.call('ritual_get_11QTextEngine11stackEngine')

  @forceJustification.GET
  def _getForceJustification(self) -> int:
    """
    Reads Qt's data member 'uint QTextEngine::forceJustification'.
    """
    #  reads the data member uint QTextEngine::forceJustification
    return self.uglySide.call('ritual_get_11QTextEngine18forceJustification')

  @visualMovement.GET
  def _getVisualMovement(self) -> int:
    """
    Reads Qt's data member 'uint QTextEngine::visualMovement'.
    """
    #  reads the data member uint QTextEngine::visualMovement
    return self.uglySide.call('ritual_get_11QTextEngine14visualMovement')

  @delayDecorations.GET
  def _getDelayDecorations(self) -> int:
    """
    Reads Qt's data member 'uint QTextEngine::delayDecorations'.
    """
    #  reads the data member uint QTextEngine::delayDecorations
    return self.uglySide.call('ritual_get_11QTextEngine16delayDecorations')

  @useRawFont.GET
  def _getUseRawFont(self) -> int:
    """
    Reads Qt's data member 'uint QTextEngine::useRawFont'.
    """
    #  reads the data member uint QTextEngine::useRawFont
    return self.uglySide.call('ritual_get_11QTextEngine10useRawFont')

  @layoutData.GET
  def _getLayoutData(self) -> Optional[LayoutData]:
    """
    Reads Qt's data member 'QTextEngine::LayoutData *
    QTextEngine::layoutData'.
    """
    #  reads the data member LayoutData * QTextEngine::layoutData
    address = self.uglySide.call('ritual_get_11QTextEngine10layoutData')
    return QTextEngine.LayoutData._cuteAt(address)

  @specialData.GET
  def _getSpecialData(self) -> Optional[SpecialData]:
    """
    Reads Qt's data member 'QTextEngine::SpecialData *
    QTextEngine::specialData'.
    """
    #  reads the data member SpecialData * QTextEngine::specialData
    address = self.uglySide.call('ritual_get_11QTextEngine11specialData')
    return QTextEngine.SpecialData._cuteAt(address)

  @buffer.GET
  def _getBuffer(self) -> Optional[int]:
    """
    Reads Qt's data member 'hb_buffer_t * QTextEngine::buffer'.
    """
    #  reads the data member hb_buffer_t * QTextEngine::buffer
    return self.uglySide.call('ritual_get_11QTextEngine6buffer')

  def isRightToLeft(self) -> bool:
    """
    Calls Qt's 'bool QTextEngine::isRightToLeft() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#isRightToLeft
    """
    #  bool QTextEngine::isRightToLeft() const
    return self.uglySide.call('ritual_ZNK11QTextEngine13isRightToLeftEv')

  def attributes(self) -> Optional[QCharAttributes]:
    """
    Calls Qt's 'const QCharAttributes *QTextEngine::attributes() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#attributes

    Returns
    -------

    Optional[QCharAttributes]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QCharAttributes *QTextEngine::attributes() const
    address = self.uglySide.call('ritual_ZNK11QTextEngine10attributesEv')
    from ..QtCore import QCharAttributes
    return QCharAttributes._cuteAt(address)

  @overload(int, int)
  def width(self, charFrom: int, numChars: int) -> QFixed:
    """
    Calls Qt's 'QFixed QTextEngine::width(int charFrom, int numChars) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#width

    Parameters
    ----------

    charFrom : int
      Passed on as it is.

    numChars : int
      Passed on as it is.

    Returns
    -------

    QFixed
      A new cute QFixed around the copy Qt gave back. Python owns it.
    """
    #  QFixed QTextEngine::width(int charFrom, int numChars) const
    address = self.uglySide.call(
        'ritual_ZNK11QTextEngine5widthEii', charFrom, numChars,
    )
    from . import QFixed
    return QFixed._cuteOwning(address)

  @overload(int, int)
  def boundingBox(self, from_: int, len: int) -> glyph_metrics_t:
    """
    Calls Qt's 'glyph_metrics_t QTextEngine::boundingBox(int from, int len)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#boundingBox

    Parameters
    ----------

    from_ : int
      Passed on as it is.

    len : int
      Passed on as it is.

    Returns
    -------

    glyph_metrics_t
      A new cute glyph_metrics_t around the copy Qt gave back. Python owns
      it.
    """
    #  glyph_metrics_t QTextEngine::boundingBox(int from, int len) const
    address = self.uglySide.call(
        'ritual_ZNK11QTextEngine11boundingBoxEii', from_, len,
    )
    from . import glyph_metrics_t
    return glyph_metrics_t._cuteOwning(address)

  @overload(int, int)
  def tightBoundingBox(self, from_: int, len: int) -> glyph_metrics_t:
    """
    Calls Qt's 'glyph_metrics_t QTextEngine::tightBoundingBox(int from, int
    len) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#tightBoundingBox

    Parameters
    ----------

    from_ : int
      Passed on as it is.

    len : int
      Passed on as it is.

    Returns
    -------

    glyph_metrics_t
      A new cute glyph_metrics_t around the copy Qt gave back. Python owns
      it.
    """
    #  glyph_metrics_t QTextEngine::tightBoundingBox(int from, int len) const
    address = self.uglySide.call(
        'ritual_ZNK11QTextEngine16tightBoundingBoxEii', from_, len,
    )
    from . import glyph_metrics_t
    return glyph_metrics_t._cuteOwning(address)

  @overload(int)
  def length(self, item: int) -> int:
    """
    Calls Qt's 'int QTextEngine::length(int item) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#length

    Parameters
    ----------

    item : int
      Passed on as it is.
    """
    #  int QTextEngine::length(int item) const
    return self.uglySide.call('ritual_ZNK11QTextEngine6lengthEi', item)

  @overload(QScriptItem)
  @overload(NoneType)
  def length(self, si: Optional[QScriptItem]) -> int:
    """
    Calls Qt's 'int QTextEngine::length(const QScriptItem *si) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#length

    Parameters
    ----------

    si : Optional[QScriptItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  int QTextEngine::length(const QScriptItem *si) const
    return self.uglySide.call(
        'ritual_ZNK11QTextEngine6lengthEPK11QScriptItem',
        self._addressOf(si),
    )

  @overload(QScriptItem)
  @overload(QScriptItem, QFixed)
  @overload(QScriptItem, NoneType)
  @overload(QScriptItem, QFixed, QFixed)
  @overload(QScriptItem, QFixed, NoneType)
  @overload(QScriptItem, NoneType, QFixed)
  @overload(QScriptItem, NoneType, NoneType)
  @overload(QScriptItem, QFixed, QFixed, QFixed)
  @overload(QScriptItem, QFixed, QFixed, NoneType)
  @overload(QScriptItem, QFixed, NoneType, QFixed)
  @overload(QScriptItem, QFixed, NoneType, NoneType)
  @overload(QScriptItem, NoneType, QFixed, QFixed)
  @overload(QScriptItem, NoneType, QFixed, NoneType)
  @overload(QScriptItem, NoneType, NoneType, QFixed)
  @overload(QScriptItem, NoneType, NoneType, NoneType)
  def fontEngine(
      self,
      si: QScriptItem,
      ascent: Optional[QFixed] = None,
      descent: Optional[QFixed] = None,
      leading: Optional[QFixed] = None,
  ) -> Optional[QFontEngine]:
    """
    Calls Qt's 'QFontEngine *QTextEngine::fontEngine(const QScriptItem &si,
    QFixed *ascent, QFixed *descent, QFixed *leading) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#fontEngine

    Parameters
    ----------

    si : QScriptItem
      Passed on as a value: Qt reads the C++ QScriptItem, which stays
      Python's own.

    ascent : Optional[QFixed]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    descent : Optional[QFixed]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    leading : Optional[QFixed]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    Optional[QFontEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QFontEngine *QTextEngine::fontEngine(const QScriptItem &si, QFixed
    #      *ascent, QFixed *descent, QFixed *leading) const
    address = self.uglySide.call(
        'ritual_ZNK11QTextEngine10fontEngineERK11QScriptItemP6QFixedS4_S4_',
        self._valueOf(si), self._addressOf(ascent), self._addressOf(descent),
        self._addressOf(leading),
    )
    from . import QFontEngine
    return QFontEngine._cuteAt(address)

  @overload(QScriptItem)
  def font(self, si: QScriptItem) -> QFont:
    """
    Calls Qt's 'QFont QTextEngine::font(const QScriptItem &si) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#font

    Parameters
    ----------

    si : QScriptItem
      Passed on as a value: Qt reads the C++ QScriptItem, which stays
      Python's own.

    Returns
    -------

    QFont
      A new cute QFont around the copy Qt gave back. Python owns it.
    """
    #  QFont QTextEngine::font(const QScriptItem &si) const
    address = self.uglySide.call(
        'ritual_ZNK11QTextEngine4fontERK11QScriptItem', self._valueOf(si),
    )
    from . import QFont
    return QFont._cuteOwning(address)

  @overload()
  def font(self) -> QFont:
    """
    Calls Qt's 'QFont QTextEngine::font() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#font

    Returns
    -------

    QFont
      A new cute QFont around the copy Qt gave back. Python owns it.
    """
    #  QFont QTextEngine::font() const
    address = self.uglySide.call('ritual_ZNK11QTextEngine4fontEv')
    from . import QFont
    return QFont._cuteOwning(address)

  @overload(QScriptItem)
  @overload(NoneType)
  def availableGlyphs(self, si: Optional[QScriptItem]) -> QGlyphLayout:
    """
    Calls Qt's 'QGlyphLayout QTextEngine::availableGlyphs(const QScriptItem
    *si) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#availableGlyphs

    Parameters
    ----------

    si : Optional[QScriptItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QGlyphLayout
      A new cute QGlyphLayout around the copy Qt gave back. Python owns it.
    """
    #  QGlyphLayout QTextEngine::availableGlyphs(const QScriptItem *si) const
    address = self.uglySide.call(
        'ritual_ZNK11QTextEngine15availableGlyphsEPK11QScriptItem',
        self._addressOf(si),
    )
    from . import QGlyphLayout
    return QGlyphLayout._cuteOwning(address)

  @overload(QScriptItem)
  @overload(NoneType)
  def shapedGlyphs(self, si: Optional[QScriptItem]) -> QGlyphLayout:
    """
    Calls Qt's 'QGlyphLayout QTextEngine::shapedGlyphs(const QScriptItem *si)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#shapedGlyphs

    Parameters
    ----------

    si : Optional[QScriptItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QGlyphLayout
      A new cute QGlyphLayout around the copy Qt gave back. Python owns it.
    """
    #  QGlyphLayout QTextEngine::shapedGlyphs(const QScriptItem *si) const
    address = self.uglySide.call(
        'ritual_ZNK11QTextEngine12shapedGlyphsEPK11QScriptItem',
        self._addressOf(si),
    )
    from . import QGlyphLayout
    return QGlyphLayout._cuteOwning(address)

  @overload(int)
  def ensureSpace(self, nGlyphs: int) -> bool:
    """
    Calls Qt's 'bool QTextEngine::ensureSpace(int nGlyphs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#ensureSpace

    Parameters
    ----------

    nGlyphs : int
      Passed on as it is.
    """
    #  bool QTextEngine::ensureSpace(int nGlyphs) const
    return self.uglySide.call(
        'ritual_ZNK11QTextEngine11ensureSpaceEi', nGlyphs,
    )

  @overload(int)
  @overload(int, int)
  def findItem(self, strPos: int, firstItem: int = 0) -> int:
    """
    Calls Qt's 'int QTextEngine::findItem(int strPos, int firstItem) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#findItem

    Parameters
    ----------

    strPos : int
      Passed on as it is.

    firstItem : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  int QTextEngine::findItem(int strPos, int firstItem) const
    return self.uglySide.call(
        'ritual_ZNK11QTextEngine8findItemEii', strPos, firstItem,
    )

  def formatCollection(self) -> Optional[QTextFormatCollection]:
    """
    Calls Qt's 'QTextFormatCollection *QTextEngine::formatCollection()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#formatCollection

    Returns
    -------

    Optional[QTextFormatCollection]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextFormatCollection *QTextEngine::formatCollection() const
    address = self.uglySide.call(
        'ritual_ZNK11QTextEngine16formatCollectionEv',
    )
    from . import QTextFormatCollection
    return QTextFormatCollection._cuteAt(address)

  @overload(QScriptItem)
  @overload(NoneType)
  def format(self, si: Optional[QScriptItem]) -> QTextCharFormat:
    """
    Calls Qt's 'QTextCharFormat QTextEngine::format(const QScriptItem *si)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#format

    Parameters
    ----------

    si : Optional[QScriptItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QTextCharFormat
      A new cute QTextCharFormat around the copy Qt gave back. Python owns
      it.
    """
    #  QTextCharFormat QTextEngine::format(const QScriptItem *si) const
    address = self.uglySide.call(
        'ritual_ZNK11QTextEngine6formatEPK11QScriptItem',
        self._addressOf(si),
    )
    from . import QTextCharFormat
    return QTextCharFormat._cuteOwning(address)

  def docLayout(self) -> Optional[QAbstractTextDocumentLayout]:
    """
    Calls Qt's 'QAbstractTextDocumentLayout *QTextEngine::docLayout() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#docLayout

    Returns
    -------

    Optional[QAbstractTextDocumentLayout]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractTextDocumentLayout *QTextEngine::docLayout() const
    address = self.uglySide.call('ritual_ZNK11QTextEngine9docLayoutEv')
    from . import QAbstractTextDocumentLayout
    return QAbstractTextDocumentLayout._cuteAt(address)

  @overload(QScriptItem)
  @overload(NoneType)
  def formatIndex(self, si: Optional[QScriptItem]) -> int:
    """
    Calls Qt's 'int QTextEngine::formatIndex(const QScriptItem *si) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#formatIndex

    Parameters
    ----------

    si : Optional[QScriptItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  int QTextEngine::formatIndex(const QScriptItem *si) const
    return self.uglySide.call(
        'ritual_ZNK11QTextEngine11formatIndexEPK11QScriptItem',
        self._addressOf(si),
    )

  @overload(int, QFixed)
  def calculateTabWidth(self, index: int, x: QFixed) -> QFixed:
    """
    Calls Qt's 'QFixed QTextEngine::calculateTabWidth(int index, QFixed x)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#calculateTabWidth

    Parameters
    ----------

    index : int
      Passed on as it is.

    x : QFixed
      Passed on as a value: Qt reads the C++ QFixed, which stays Python's
      own.

    Returns
    -------

    QFixed
      A new cute QFixed around the copy Qt gave back. Python owns it.
    """
    #  QFixed QTextEngine::calculateTabWidth(int index, QFixed x) const
    address = self.uglySide.call(
        'ritual_ZNK11QTextEngine17calculateTabWidthEi6QFixed',
        index, self._valueOf(x),
    )
    from . import QFixed
    return QFixed._cuteOwning(address)

  def visualCursorMovement(self) -> bool:
    """
    Calls Qt's 'bool QTextEngine::visualCursorMovement() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextengine.html#visualCursorMovement
    """
    #  bool QTextEngine::visualCursorMovement() const
    return self.uglySide.call(
        'ritual_ZNK11QTextEngine20visualCursorMovementEv',
    )

  def preeditAreaPosition(self) -> int:
    """
    Calls Qt's 'int QTextEngine::preeditAreaPosition() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextengine.html#preeditAreaPosition
    """
    #  int QTextEngine::preeditAreaPosition() const
    return self.uglySide.call(
        'ritual_ZNK11QTextEngine19preeditAreaPositionEv',
    )

  def preeditAreaText(self) -> str:
    """
    Calls Qt's 'QString QTextEngine::preeditAreaText() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#preeditAreaText

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QTextEngine::preeditAreaText() const
    return self.uglySide.call('ritual_ZNK11QTextEngine15preeditAreaTextEv')

  def hasFormats(self) -> bool:
    """
    Calls Qt's 'bool QTextEngine::hasFormats() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#hasFormats
    """
    #  bool QTextEngine::hasFormats() const
    return self.uglySide.call('ritual_ZNK11QTextEngine10hasFormatsEv')

  def formats(self) -> QList[QTextLayout.FormatRange]:
    """
    Calls Qt's 'QList<QTextLayout::FormatRange> QTextEngine::formats()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#formats

    Returns
    -------

    QList[QTextLayout.FormatRange]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QTextLayout::FormatRange> QTextEngine::formats() const
    address = self.uglySide.call('ritual_ZNK11QTextEngine7formatsEv')
    return QList[QTextLayout.FormatRange]._cuteOwning(address)

  @overload(int)
  def atWordSeparator(self, position: int) -> bool:
    """
    Calls Qt's 'bool QTextEngine::atWordSeparator(int position) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#atWordSeparator

    Parameters
    ----------

    position : int
      Passed on as it is.
    """
    #  bool QTextEngine::atWordSeparator(int position) const
    return self.uglySide.call(
        'ritual_ZNK11QTextEngine15atWordSeparatorEi', position,
    )

  @overload(Qt.TextElideMode, QFixed)
  @overload(Qt.TextElideMode, QFixed, int)
  @overload(Qt.TextElideMode, QFixed, int, int)
  @overload(Qt.TextElideMode, QFixed, int, int, int)
  def elidedText(
      self,
      mode: Qt.TextElideMode,
      width: QFixed,
      flags: int = 0,
      from_: int = 0,
      count: int = -1,
  ) -> str:
    """
    Calls Qt's 'QString QTextEngine::elidedText(Qt::TextElideMode mode,
    QFixed width, int flags, int from, int count) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#elidedText

    Parameters
    ----------

    mode : Qt.TextElideMode
      Passed on as its number.

    width : QFixed
      Passed on as a value: Qt reads the C++ QFixed, which stays Python's
      own.

    flags : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    from_ : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    count : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QTextEngine::elidedText(Qt::TextElideMode mode, QFixed width,
    #      int flags, int from, int count) const
    return self.uglySide.call(
        'ritual_ZNK11QTextEngine10elidedTextEN2Qt13TextElideModeE6QFixediii',
        mode.value, self._valueOf(width), flags, from_, count,
    )

  @overload(int)
  def previousLogicalPosition(self, oldPos: int) -> int:
    """
    Calls Qt's 'int QTextEngine::previousLogicalPosition(int oldPos) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextengine.html#previousLogicalPosition

    Parameters
    ----------

    oldPos : int
      Passed on as it is.
    """
    #  int QTextEngine::previousLogicalPosition(int oldPos) const
    return self.uglySide.call(
        'ritual_ZNK11QTextEngine23previousLogicalPositionEi', oldPos,
    )

  @overload(int)
  def nextLogicalPosition(self, oldPos: int) -> int:
    """
    Calls Qt's 'int QTextEngine::nextLogicalPosition(int oldPos) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextengine.html#nextLogicalPosition

    Parameters
    ----------

    oldPos : int
      Passed on as it is.
    """
    #  int QTextEngine::nextLogicalPosition(int oldPos) const
    return self.uglySide.call(
        'ritual_ZNK11QTextEngine19nextLogicalPositionEi', oldPos,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lines.SET
  def _setLines(self, value: QList[QScriptLine]) -> None:
    """
    Writes Qt's data member 'QScriptLineArray QTextEngine::lines'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QScriptLine
    if isinstance(value, (list, tuple)):
      value = QList[QScriptLine](value)
    if not isinstance(value, QList[QScriptLine]):
      raise TypeException('lines', value, QList[QScriptLine])
    #  writes the data member QScriptLineArray QTextEngine::lines
    self.uglySide.call(
        'ritual_set_11QTextEngine5lines', self._valueOf(value),
    )

  @feCache.SET
  def _setFeCache(self, value: FontEngineCache) -> None:
    """
    Writes Qt's data member 'QTextEngine::FontEngineCache
    QTextEngine::feCache'. Anything but what the member holds is refused with
    'TypeException'.
    """
    if not isinstance(value, QTextEngine.FontEngineCache):
      raise TypeException('feCache', value, QTextEngine.FontEngineCache)
    #  writes the data member FontEngineCache QTextEngine::feCache
    self.uglySide.call(
        'ritual_set_11QTextEngine7feCache', self._valueOf(value),
    )

  @text.SET
  def _setText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QTextEngine::text'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('text', value, str)
    #  writes the data member QString QTextEngine::text
    self.uglySide.call('ritual_set_11QTextEngine4text', value)

  @fnt.SET
  def _setFnt(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QTextEngine::fnt'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QFont
    if not isinstance(value, QFont):
      raise TypeException('fnt', value, QFont)
    #  writes the data member QFont QTextEngine::fnt
    self.uglySide.call('ritual_set_11QTextEngine3fnt', self._valueOf(value))

  @rawFont.SET
  def _setRawFont(self, value: QRawFont) -> None:
    """
    Writes Qt's data member 'QRawFont QTextEngine::rawFont'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QRawFont
    if not isinstance(value, QRawFont):
      raise TypeException('rawFont', value, QRawFont)
    #  writes the data member QRawFont QTextEngine::rawFont
    self.uglySide.call(
        'ritual_set_11QTextEngine7rawFont', self._valueOf(value),
    )

  @block.SET
  def _setBlock(self, value: QTextBlock) -> None:
    """
    Writes Qt's data member 'QTextBlock QTextEngine::block'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QTextBlock
    if not isinstance(value, QTextBlock):
      raise TypeException('block', value, QTextBlock)
    #  writes the data member QTextBlock QTextEngine::block
    self.uglySide.call(
        'ritual_set_11QTextEngine5block', self._valueOf(value),
    )

  @option.SET
  def _setOption(self, value: QTextOption) -> None:
    """
    Writes Qt's data member 'QTextOption QTextEngine::option'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QTextOption
    if not isinstance(value, QTextOption):
      raise TypeException('option', value, QTextOption)
    #  writes the data member QTextOption QTextEngine::option
    self.uglySide.call(
        'ritual_set_11QTextEngine6option', self._valueOf(value),
    )

  @minWidth.SET
  def _setMinWidth(self, value: QFixed) -> None:
    """
    Writes Qt's data member 'QFixed QTextEngine::minWidth'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QFixed
    if not isinstance(value, QFixed):
      raise TypeException('minWidth', value, QFixed)
    #  writes the data member QFixed QTextEngine::minWidth
    self.uglySide.call(
        'ritual_set_11QTextEngine8minWidth', self._valueOf(value),
    )

  @maxWidth.SET
  def _setMaxWidth(self, value: QFixed) -> None:
    """
    Writes Qt's data member 'QFixed QTextEngine::maxWidth'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QFixed
    if not isinstance(value, QFixed):
      raise TypeException('maxWidth', value, QFixed)
    #  writes the data member QFixed QTextEngine::maxWidth
    self.uglySide.call(
        'ritual_set_11QTextEngine8maxWidth', self._valueOf(value),
    )

  @position.SET
  def _setPosition(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QTextEngine::position'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('position', value, QPointF)
    #  writes the data member QPointF QTextEngine::position
    self.uglySide.call(
        'ritual_set_11QTextEngine8position', self._valueOf(value, 'QPointF'),
    )

  @ignoreBidi.SET
  def _setIgnoreBidi(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QTextEngine::ignoreBidi'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('ignoreBidi', value, int)
    #  writes the data member uint QTextEngine::ignoreBidi
    self.uglySide.call('ritual_set_11QTextEngine10ignoreBidi', value)

  @cacheGlyphs.SET
  def _setCacheGlyphs(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QTextEngine::cacheGlyphs'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('cacheGlyphs', value, int)
    #  writes the data member uint QTextEngine::cacheGlyphs
    self.uglySide.call('ritual_set_11QTextEngine11cacheGlyphs', value)

  @stackEngine.SET
  def _setStackEngine(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QTextEngine::stackEngine'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('stackEngine', value, int)
    #  writes the data member uint QTextEngine::stackEngine
    self.uglySide.call('ritual_set_11QTextEngine11stackEngine', value)

  @forceJustification.SET
  def _setForceJustification(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QTextEngine::forceJustification'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('forceJustification', value, int)
    #  writes the data member uint QTextEngine::forceJustification
    self.uglySide.call('ritual_set_11QTextEngine18forceJustification', value)

  @visualMovement.SET
  def _setVisualMovement(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QTextEngine::visualMovement'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('visualMovement', value, int)
    #  writes the data member uint QTextEngine::visualMovement
    self.uglySide.call('ritual_set_11QTextEngine14visualMovement', value)

  @delayDecorations.SET
  def _setDelayDecorations(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QTextEngine::delayDecorations'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('delayDecorations', value, int)
    #  writes the data member uint QTextEngine::delayDecorations
    self.uglySide.call('ritual_set_11QTextEngine16delayDecorations', value)

  @useRawFont.SET
  def _setUseRawFont(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QTextEngine::useRawFont'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('useRawFont', value, int)
    #  writes the data member uint QTextEngine::useRawFont
    self.uglySide.call('ritual_set_11QTextEngine10useRawFont', value)

  @layoutData.SET
  def _setLayoutData(self, value: LayoutData) -> None:
    """
    Writes Qt's data member 'QTextEngine::LayoutData *
    QTextEngine::layoutData'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, (QTextEngine.LayoutData, NoneType)):
      raise TypeException(
          'layoutData', value, QTextEngine.LayoutData, NoneType)
    #  writes the data member LayoutData * QTextEngine::layoutData
    self.uglySide.call(
        'ritual_set_11QTextEngine10layoutData', self._addressOf(value),
    )

  @specialData.SET
  def _setSpecialData(self, value: SpecialData) -> None:
    """
    Writes Qt's data member 'QTextEngine::SpecialData *
    QTextEngine::specialData'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, (QTextEngine.SpecialData, NoneType)):
      raise TypeException(
          'specialData', value, QTextEngine.SpecialData, NoneType)
    #  writes the data member SpecialData * QTextEngine::specialData
    self.uglySide.call(
        'ritual_set_11QTextEngine11specialData', self._addressOf(value),
    )

  @overload(int, str)
  def setPreeditArea(self, position: int, text: str) -> None:
    """
    Calls Qt's 'void QTextEngine::setPreeditArea(int position, const QString
    &text)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#setPreeditArea

    Parameters
    ----------

    position : int
      Passed on as it is.

    text : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QTextEngine::setPreeditArea(int position, const QString &text)
    self.uglySide.call(
        'ritual_ZN11QTextEngine14setPreeditAreaEiRK7QString', position, text,
    )

  @overload(QList[QTextLayout.FormatRange])
  def setFormats(self, formats: QList[QTextLayout.FormatRange]) -> None:
    """
    Calls Qt's 'void QTextEngine::setFormats(const
    QList<QTextLayout::FormatRange> &formats)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#setFormats

    Parameters
    ----------

    formats : QList[QTextLayout.FormatRange]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QTextEngine::setFormats(const QList<QTextLayout::FormatRange>
    #      &formats)
    self.uglySide.call(
        'ritual_ZN11QTextEngine10setFormatsERK5QListIN11QTextLayout11Format'
        'RangeEE',
        self._valueOf(formats),
    )

  @overload(int)
  def setBoundary(self, strPos: int) -> None:
    """
    Calls Qt's 'void QTextEngine::setBoundary(int strPos) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#setBoundary

    Parameters
    ----------

    strPos : int
      Passed on as it is.
    """
    #  void QTextEngine::setBoundary(int strPos) const
    self.uglySide.call('ritual_ZNK11QTextEngine11setBoundaryEi', strPos)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTextEngine:
    """
    Gives a new QTextEngine made by Qt's copy constructor: a C++ QTextEngine
    of its own, which Python owns, holding what this one holds.
    """
    return QTextEngine(self)

  def __deepcopy__(self, memo: dict) -> QTextEngine:
    """As '__copy__': C++ copies a QTextEngine whole."""
    return QTextEngine(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QTextEngine::QTextEngine()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#QTextEngine
    """
    #  QTextEngine::QTextEngine()
    self._noteCreation(QTextEngine, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QTextEngineC1Ev',
    ))

  @overload(str, QFont)
  def __init__(self, str: str, f: QFont) -> None:
    """
    Notes what was given, for Qt's 'QTextEngine::QTextEngine(const QString
    &str, const QFont &f)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#QTextEngine

    Parameters
    ----------

    str : str
      Passed on as it is: a QString is made of it for the call.

    f : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.
    """
    #  QTextEngine::QTextEngine(const QString &str, const QFont &f)
    self._noteCreation(QTextEngine, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QTextEngineC1ERK7QStringRK5QFont',
        str, self._valueOf(f),
    ))

  @overload(THIS)
  def __init__(self, other: QTextEngine) -> None:
    """
    Notes what was given, for Qt's 'QTextEngine::QTextEngine(const
    QTextEngine &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#QTextEngine

    Parameters
    ----------

    other : QTextEngine
      Passed on as a value: Qt reads the C++ QTextEngine, which stays
      Python's own.
    """
    #  QTextEngine::QTextEngine(const QTextEngine &other)
    self._noteCreation(QTextEngine, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QTextEngineC1ERKS_', self._valueOf(other),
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

  def invalidate(self) -> None:
    """
    Calls Qt's 'void QTextEngine::invalidate()'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#invalidate
    """
    #  void QTextEngine::invalidate()
    self.uglySide.call('ritual_ZN11QTextEngine10invalidateEv')

  def clearLineData(self) -> None:
    """
    Calls Qt's 'void QTextEngine::clearLineData()'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#clearLineData
    """
    #  void QTextEngine::clearLineData()
    self.uglySide.call('ritual_ZN11QTextEngine13clearLineDataEv')

  def validate(self) -> None:
    """
    Calls Qt's 'void QTextEngine::validate() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#validate
    """
    #  void QTextEngine::validate() const
    self.uglySide.call('ritual_ZNK11QTextEngine8validateEv')

  def itemize(self) -> None:
    """
    Calls Qt's 'void QTextEngine::itemize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#itemize
    """
    #  void QTextEngine::itemize() const
    self.uglySide.call('ritual_ZNK11QTextEngine7itemizeEv')

  @overload(int)
  def shape(self, item: int) -> None:
    """
    Calls Qt's 'void QTextEngine::shape(int item) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#shape

    Parameters
    ----------

    item : int
      Passed on as it is.
    """
    #  void QTextEngine::shape(int item) const
    self.uglySide.call('ritual_ZNK11QTextEngine5shapeEi', item)

  @overload(QScriptLine)
  def justify(self, si: QScriptLine) -> None:
    """
    Calls Qt's 'void QTextEngine::justify(const QScriptLine &si)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#justify

    Parameters
    ----------

    si : QScriptLine
      Passed on as a value: Qt reads the C++ QScriptLine, which stays
      Python's own.
    """
    #  void QTextEngine::justify(const QScriptLine &si)
    self.uglySide.call(
        'ritual_ZN11QTextEngine7justifyERK11QScriptLine', self._valueOf(si),
    )

  @overload(QScriptLine)
  def alignLine(self, line: QScriptLine) -> QFixed:
    """
    Calls Qt's 'QFixed QTextEngine::alignLine(const QScriptLine &line)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#alignLine

    Parameters
    ----------

    line : QScriptLine
      Passed on as a value: Qt reads the C++ QScriptLine, which stays
      Python's own.

    Returns
    -------

    QFixed
      A new cute QFixed around the copy Qt gave back. Python owns it.
    """
    #  QFixed QTextEngine::alignLine(const QScriptLine &line)
    address = self.uglySide.call(
        'ritual_ZN11QTextEngine9alignLineERK11QScriptLine',
        self._valueOf(line),
    )
    from . import QFixed
    return QFixed._cuteOwning(address)

  def freeMemory(self) -> None:
    """
    Calls Qt's 'void QTextEngine::freeMemory()'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#freeMemory
    """
    #  void QTextEngine::freeMemory()
    self.uglySide.call('ritual_ZN11QTextEngine10freeMemoryEv')

  def indexFormats(self) -> None:
    """
    Calls Qt's 'void QTextEngine::indexFormats()'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#indexFormats
    """
    #  void QTextEngine::indexFormats()
    self.uglySide.call('ritual_ZN11QTextEngine12indexFormatsEv')

  def resolveFormats(self) -> None:
    """
    Calls Qt's 'void QTextEngine::resolveFormats() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#resolveFormats
    """
    #  void QTextEngine::resolveFormats() const
    self.uglySide.call('ritual_ZNK11QTextEngine14resolveFormatsEv')

  @overload(QScriptLine)
  def shapeLine(self, line: QScriptLine) -> None:
    """
    Calls Qt's 'void QTextEngine::shapeLine(const QScriptLine &line)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#shapeLine

    Parameters
    ----------

    line : QScriptLine
      Passed on as a value: Qt reads the C++ QScriptLine, which stays
      Python's own.
    """
    #  void QTextEngine::shapeLine(const QScriptLine &line)
    self.uglySide.call(
        'ritual_ZN11QTextEngine9shapeLineERK11QScriptLine',
        self._valueOf(line),
    )

  @overload(QScriptLine)
  def leadingSpaceWidth(self, line: QScriptLine) -> QFixed:
    """
    Calls Qt's 'QFixed QTextEngine::leadingSpaceWidth(const QScriptLine
    &line)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#leadingSpaceWidth

    Parameters
    ----------

    line : QScriptLine
      Passed on as a value: Qt reads the C++ QScriptLine, which stays
      Python's own.

    Returns
    -------

    QFixed
      A new cute QFixed around the copy Qt gave back. Python owns it.
    """
    #  QFixed QTextEngine::leadingSpaceWidth(const QScriptLine &line)
    address = self.uglySide.call(
        'ritual_ZN11QTextEngine17leadingSpaceWidthERK11QScriptLine',
        self._valueOf(line),
    )
    from . import QFixed
    return QFixed._cuteOwning(address)

  @overload(QScriptItem, int, int, int)
  @overload(NoneType, int, int, int)
  def offsetInLigature(
      self,
      si: Optional[QScriptItem],
      pos: int,
      max: int,
      glyph_pos: int,
  ) -> QFixed:
    """
    Calls Qt's 'QFixed QTextEngine::offsetInLigature(const QScriptItem *si,
    int pos, int max, int glyph_pos)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#offsetInLigature

    Parameters
    ----------

    si : Optional[QScriptItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    pos : int
      Passed on as it is.

    max : int
      Passed on as it is.

    glyph_pos : int
      Passed on as it is.

    Returns
    -------

    QFixed
      A new cute QFixed around the copy Qt gave back. Python owns it.
    """
    #  QFixed QTextEngine::offsetInLigature(const QScriptItem *si, int pos,
    #      int max, int glyph_pos)
    address = self.uglySide.call(
        'ritual_ZN11QTextEngine16offsetInLigatureEPK11QScriptItemiii',
        self._addressOf(si), pos, max, glyph_pos,
    )
    from . import QFixed
    return QFixed._cuteOwning(address)

  @overload(QScriptItem, int, QFixed, QFixed, int, bool)
  @overload(NoneType, int, QFixed, QFixed, int, bool)
  def positionInLigature(
      self,
      si: Optional[QScriptItem],
      end: int,
      x: QFixed,
      edge: QFixed,
      glyph_pos: int,
      cursorOnCharacter: bool,
  ) -> int:
    """
    Calls Qt's 'int QTextEngine::positionInLigature(const QScriptItem *si,
    int end, QFixed x, QFixed edge, int glyph_pos, bool cursorOnCharacter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextengine.html#positionInLigature

    Parameters
    ----------

    si : Optional[QScriptItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    end : int
      Passed on as it is.

    x : QFixed
      Passed on as a value: Qt reads the C++ QFixed, which stays Python's
      own.

    edge : QFixed
      Passed on as a value: Qt reads the C++ QFixed, which stays Python's
      own.

    glyph_pos : int
      Passed on as it is.

    cursorOnCharacter : bool
      Passed on as it is.
    """
    #  int QTextEngine::positionInLigature(const QScriptItem *si, int end,
    #      QFixed x, QFixed edge, int glyph_pos, bool cursorOnCharacter)
    return self.uglySide.call(
        'ritual_ZN11QTextEngine18positionInLigatureEPK11QScriptItemi6QFixed'
        'S3_ib',
        self._addressOf(si), end, self._valueOf(x), self._valueOf(edge),
        glyph_pos, cursorOnCharacter,
    )

  @overload(int)
  def lineNumberForTextPosition(self, pos: int) -> int:
    """
    Calls Qt's 'int QTextEngine::lineNumberForTextPosition(int pos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextengine.html#lineNumberForTextPosition

    Parameters
    ----------

    pos : int
      Passed on as it is.
    """
    #  int QTextEngine::lineNumberForTextPosition(int pos)
    return self.uglySide.call(
        'ritual_ZN11QTextEngine25lineNumberForTextPositionEi', pos,
    )

  @overload(int, QTextCursor.MoveOperation)
  def positionAfterVisualMovement(
      self,
      oldPos: int,
      op: QTextCursor.MoveOperation,
  ) -> int:
    """
    Calls Qt's 'int QTextEngine::positionAfterVisualMovement(int oldPos,
    QTextCursor::MoveOperation op)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextengine.html#positionAfterVisualMovement

    Parameters
    ----------

    oldPos : int
      Passed on as it is.

    op : QTextCursor.MoveOperation
      Passed on as its number.
    """
    #  int QTextEngine::positionAfterVisualMovement(int oldPos,
    #      QTextCursor::MoveOperation op)
    return self.uglySide.call(
        'ritual_ZN11QTextEngine27positionAfterVisualMovementEiN11QTextCurso'
        'r13MoveOperationE',
        oldPos, op.value,
    )

  def resetFontEngineCache(self) -> None:
    """
    Calls Qt's 'void QTextEngine::resetFontEngineCache()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextengine.html#resetFontEngineCache
    """
    #  void QTextEngine::resetFontEngineCache()
    self.uglySide.call('ritual_ZN11QTextEngine20resetFontEngineCacheEv')

  @overload()
  @overload(bool)
  def enableDelayDecorations(self, enable: bool = True) -> None:
    """
    Calls Qt's 'void QTextEngine::enableDelayDecorations(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextengine.html#enableDelayDecorations

    Parameters
    ----------

    enable : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QTextEngine::enableDelayDecorations(bool enable)
    self.uglySide.call(
        'ritual_ZN11QTextEngine22enableDelayDecorationsEb', enable,
    )

  @overload(QPainter, QLineF)
  @overload(NoneType, QLineF)
  def addUnderline(self, painter: Optional[QPainter], line: QLineF) -> None:
    """
    Calls Qt's 'void QTextEngine::addUnderline(QPainter *painter, const
    QLineF &line)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#addUnderline

    Parameters
    ----------

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    line : QLineF
      Passed on as a value: Qt reads the C++ QLineF, which stays Python's
      own.
    """
    #  void QTextEngine::addUnderline(QPainter *painter, const QLineF &line)
    self.uglySide.call(
        'ritual_ZN11QTextEngine12addUnderlineEP8QPainterRK6QLineF',
        self._addressOf(painter), self._valueOf(line),
    )

  @overload(QPainter, QLineF)
  @overload(NoneType, QLineF)
  def addStrikeOut(self, painter: Optional[QPainter], line: QLineF) -> None:
    """
    Calls Qt's 'void QTextEngine::addStrikeOut(QPainter *painter, const
    QLineF &line)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#addStrikeOut

    Parameters
    ----------

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    line : QLineF
      Passed on as a value: Qt reads the C++ QLineF, which stays Python's
      own.
    """
    #  void QTextEngine::addStrikeOut(QPainter *painter, const QLineF &line)
    self.uglySide.call(
        'ritual_ZN11QTextEngine12addStrikeOutEP8QPainterRK6QLineF',
        self._addressOf(painter), self._valueOf(line),
    )

  @overload(QPainter, QLineF)
  @overload(NoneType, QLineF)
  def addOverline(self, painter: Optional[QPainter], line: QLineF) -> None:
    """
    Calls Qt's 'void QTextEngine::addOverline(QPainter *painter, const QLineF
    &line)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#addOverline

    Parameters
    ----------

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    line : QLineF
      Passed on as a value: Qt reads the C++ QLineF, which stays Python's
      own.
    """
    #  void QTextEngine::addOverline(QPainter *painter, const QLineF &line)
    self.uglySide.call(
        'ritual_ZN11QTextEngine11addOverlineEP8QPainterRK6QLineF',
        self._addressOf(painter), self._valueOf(line),
    )

  @overload(QPainter)
  @overload(NoneType)
  def drawDecorations(self, painter: Optional[QPainter]) -> None:
    """
    Calls Qt's 'void QTextEngine::drawDecorations(QPainter *painter)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#drawDecorations

    Parameters
    ----------

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QTextEngine::drawDecorations(QPainter *painter)
    self.uglySide.call(
        'ritual_ZN11QTextEngine15drawDecorationsEP8QPainter',
        self._addressOf(painter),
    )

  def clearDecorations(self) -> None:
    """
    Calls Qt's 'void QTextEngine::clearDecorations()'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#clearDecorations
    """
    #  void QTextEngine::clearDecorations()
    self.uglySide.call('ritual_ZN11QTextEngine16clearDecorationsEv')

  def adjustUnderlines(self) -> None:
    """
    Calls Qt's 'void QTextEngine::adjustUnderlines()'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#adjustUnderlines
    """
    #  void QTextEngine::adjustUnderlines()
    self.uglySide.call('ritual_ZN11QTextEngine16adjustUnderlinesEv')

  @overload(QPainter, QLineF, int)
  @overload(QPainter, QLineF, NoneType)
  @overload(NoneType, QLineF, int)
  @overload(NoneType, QLineF, NoneType)
  def addItemDecoration(
      self,
      painter: Optional[QPainter],
      line: QLineF,
      decorationList: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QTextEngine::addItemDecoration(QPainter *painter, const
    QLineF &line, ItemDecorationList *decorationList)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#addItemDecoration

    Parameters
    ----------

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    line : QLineF
      Passed on as a value: Qt reads the C++ QLineF, which stays Python's
      own.

    decorationList : Optional[int]
      The address of a 'QTextEngine::ItemDecorationList', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  void QTextEngine::addItemDecoration(QPainter *painter, const QLineF
    #      &line, ItemDecorationList *decorationList)
    self.uglySide.call(
        'ritual_ZN11QTextEngine17addItemDecorationEP8QPainterRK6QLineFP5QLi'
        'stINS_14ItemDecorationEE',
        self._addressOf(painter), self._valueOf(line), decorationList,
    )

  def addRequiredBoundaries(self) -> None:
    """
    Calls Qt's 'void QTextEngine::addRequiredBoundaries() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextengine.html#addRequiredBoundaries
    """
    #  void QTextEngine::addRequiredBoundaries() const
    self.uglySide.call('ritual_ZNK11QTextEngine21addRequiredBoundariesEv')

  @overload(int)
  def shapeText(self, item: int) -> None:
    """
    Calls Qt's 'void QTextEngine::shapeText(int item) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#shapeText

    Parameters
    ----------

    item : int
      Passed on as it is.
    """
    #  void QTextEngine::shapeText(int item) const
    self.uglySide.call('ritual_ZNK11QTextEngine9shapeTextEi', item)

  @overload(int)
  def endOfLine(self, lineNum: int) -> int:
    """
    Calls Qt's 'int QTextEngine::endOfLine(int lineNum)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#endOfLine

    Parameters
    ----------

    lineNum : int
      Passed on as it is.
    """
    #  int QTextEngine::endOfLine(int lineNum)
    return self.uglySide.call('ritual_ZN11QTextEngine9endOfLineEi', lineNum)

  @overload(int)
  def beginningOfLine(self, lineNum: int) -> int:
    """
    Calls Qt's 'int QTextEngine::beginningOfLine(int lineNum)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#beginningOfLine

    Parameters
    ----------

    lineNum : int
      Passed on as it is.
    """
    #  int QTextEngine::beginningOfLine(int lineNum)
    return self.uglySide.call(
        'ritual_ZN11QTextEngine15beginningOfLineEi', lineNum,
    )

  @overload(QCharAttributes, int, int, int)
  @overload(NoneType, int, int, int)
  def getClusterLength(
      self,
      attributes: Optional[QCharAttributes],
      from_: int,
      to: int,
      glyph_pos: int,
  ) -> Tuple[int, int, int]:
    """
    Calls Qt's 'int QTextEngine::getClusterLength(unsigned short
    *logClusters, const QCharAttributes *attributes, int from, int to, int
    glyph_pos, int *start)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextengine.html#getClusterLength

    Parameters
    ----------

    attributes : Optional[QCharAttributes]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    from_ : int
      Passed on as it is.

    to : int
      Passed on as it is.

    glyph_pos : int
      Passed on as it is.

    Returns
    -------

    Tuple[int, int, int]
      What Qt gave back. Then what Qt left in 'logClusters' and 'start'.
    """
    #  int QTextEngine::getClusterLength(unsigned short *logClusters, const
    #      QCharAttributes *attributes, int from, int to, int glyph_pos, int
    #      *start)
    logClusters = ctypes.c_ushort()
    start = ctypes.c_int()
    given = self.uglySide.call(
        'ritual_ZN11QTextEngine16getClusterLengthEPtPK15QCharAttributesiiiP'
        'i',
        ctypes.addressof(logClusters), self._addressOf(attributes), from_,
        to, glyph_pos, ctypes.addressof(start),
    )
    return given, logClusters.value, start.value

  @staticmethod
  def drawItemDecorationList(*__, **_) -> Never:
    """
    Qt's 'void QTextEngine::drawItemDecorationList(QPainter *painter, const
    ItemDecorationList &decorationList)': names a list of
    'QTextEngine::ItemDecoration', whose class has no rituals of that list,
    so its cute class makes no kind of list of it.
    """
    raise NotImplementedError(
        "'QTextEngine.drawItemDecorationList' has no cute function yet. "
        "Qt's 'void QTextEngine::drawItemDecorationList(QPainter *painter, "
        "const ItemDecorationList &decorationList)': names a list of "
        "'QTextEngine::ItemDecoration', whose class has no rituals of that "
        "list, so its cute class makes no kind of list of it.")

  @staticmethod
  def insertionPointsForLine(*__, **_) -> Never:
    """
    Qt's 'std::vector<int> QTextEngine::insertionPointsForLine(int lineNum)':
    gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QTextEngine.insertionPointsForLine' has no cute function yet. "
        "Qt's 'std::vector<int> QTextEngine::insertionPointsForLine(int "
        "lineNum)': gives a type Python has no way to take yet.")

  @staticmethod
  def logClusters(*__, **_) -> Never:
    """
    Qt's 'unsigned short *QTextEngine::logClusters(const QScriptItem *si)
    const': takes or gives a type that cannot be passed yet: unsigned short
    *.
    """
    raise NotImplementedError(
        "'QTextEngine.logClusters' has no cute function yet. Qt's 'unsigned "
        "short *QTextEngine::logClusters(const QScriptItem *si) const': "
        "takes or gives a type that cannot be passed yet: unsigned short *.")

  @staticmethod
  def shapeTextWithHarfbuzzNG(*__, **_) -> Never:
    """
    Qt's 'int QTextEngine::shapeTextWithHarfbuzzNG(const QScriptItem &si,
    const ushort *string, int stringBaseIndex, int stringLength, int
    itemLength, QFontEngine *fontEngine, QSpan<uint> itemBoundaries, bool
    kerningEnabled, bool hasLetterSpacing, const QMap<QFont::Tag, quint32>
    &features) const': takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QTextEngine.shapeTextWithHarfbuzzNG' has no cute function yet. "
        "Qt's 'int QTextEngine::shapeTextWithHarfbuzzNG(const QScriptItem "
        "&si, const ushort *string, int stringBaseIndex, int stringLength, "
        "int itemLength, QFontEngine *fontEngine, QSpan<uint> "
        "itemBoundaries, bool kerningEnabled, bool hasLetterSpacing, const "
        "QMap<QFont::Tag, quint32> &features) const': takes a type Python "
        "has no way to hand over yet.")
