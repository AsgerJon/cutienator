"""
QFontEngine binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qfontengine_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QFontEngine to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QChar, QHash, QList
from . import QTextItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QByteArray, QLatin1String
  from . import QColor, QFixed, QFixedPoint, QFontEngineGlyphCache
  from . import QFontVariableAxis, QGlyphLayout, QImage, QPainterPath
  from . import QTransform, glyph_metrics_t
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QColor = WAIT['QColor']
  QFixed = WAIT['QFixed']
  QFixedPoint = WAIT['QFixedPoint']
  QFontEngineGlyphCache = WAIT['QFontEngineGlyphCache']
  QGlyphLayout = WAIT['QGlyphLayout']
  QLatin1String = WAIT['QLatin1String']
  QPainterPath = WAIT['QPainterPath']
  QTransform = WAIT['QTransform']
  glyph_metrics_t = WAIT['glyph_metrics_t']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QFontEngine(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QFontEngine: a plain Python object standing in front
  of one C++ QFontEngine.

  What exists
  -----------

  Every function of Qt's QFontEngine that has a ritual and that Python can
  call so far, 81 names in all: 'type', 'properties', 'getUnscaledGlyph',
  'getSfntTable', 'getSfntTableData', 'faceId', 'synthesized',
  'supportsSubPixelPositions', 'supportsHorizontalSubPixelPositions',
  'supportsVerticalSubPixelPositions', 'subPixelPositionFor',
  'subPixelPositionForX', 'preferTypoLineMetrics', 'isColorFont',
  'isIgnorableChar', 'maxCachedGlyphSize', 'emSquareSize', 'glyphIndex',
  'stringToCMap', 'recalcAdvances', 'doKerning', 'addGlyphsToPath',
  'addOutlineToPath', 'addBitmapFontToPath', 'alphaMapForGlyph',
  'alphaRGBMapForGlyph', 'bitmapForGlyph', 'renderedPathForGlyph',
  'effectivePixelSizeSquared', 'glyphBoundingBoxExceedsLimit',
  'glyphTransformExceedsLimit', 'glyphData', 'hasInternalCaching',
  'alphaMapBoundingBox', 'removeGlyphFromCache', 'boundingBox',
  'tightBoundingBox', 'ascent', 'capHeight', 'descent', 'leading', 'xHeight',
  'averageCharWidth', 'lineThickness', 'underlinePosition', 'maxCharWidth',
  'minLeftBearing', 'minRightBearing', 'getGlyphBearings', 'canRender',
  'supportsTransformation', 'glyphCount', 'glyphMargin', 'hasHinting',
  'cloneWithSize', 'handle', 'variableAxes', 'glyphName', 'findGlyph',
  'harfbuzzFont', 'harfbuzzFace', 'supportsScript', 'scriptRequiresOpenType',
  'getPointInOutline', 'clearGlyphCache', 'setGlyphCache', 'glyphCache',
  'getCMap', 'getTrueTypeGlyphIndex', 'convertToPostscriptFontFamilyName',
  'hasUnreliableGlyphOutline', 'expectsGammaCorrectedBlending',
  'disableEmojiSegmenter', 'setDefaultHintStyle', 'loadKerningPairs',
  'firstLeftBearing', 'lastRightBearing', 'calculatedCapHeight',
  'initializeHeightMetrics', 'processHheaTable', 'processOS2Table'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QFontEngine that Python can read are attributes, 17 in all: 'm_type',
  'ref', 'fontDef', 'cache_cost', 'fsType', 'symbol', 'isSmoothlyScalable',
  'kerning_pairs', 'glyphFormat', 'm_subPixelPositionCount', 'm_ascent',
  'm_descent', 'm_leading', 'm_heightMetricsQueried', 'm_minLeftBearing',
  'm_minRightBearing', 'm_hasHinting'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QFontEngine::~QFontEngine()': the destructor: Python never removes
    a C++ QFontEngine.
  - Qt's 'void QFontEngine::getGlyphPositions(const QGlyphLayout &glyphs,
    const QTransform &matrix, QTextItem::RenderFlags flags,
    QVarLengthArray<glyph_t> &glyphs_out, QVarLengthArray<QFixedPoint>
    &positions)': names 'QVarLengthArray<glyph_t>', which has no cute class
    yet.

  What to expect
  --------------

  - The C++ QFontEngine is created at the first use, not by
    'QFontEngine(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QFontEngine.
  - Each name of Qt's QFontEngine that has no cute function yet,
    'getGlyphPositions', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  - A class of a program built on QFontEngine writes a function of
    '__virtual_functions__' in the shape of the cute function of its name.
    Where Qt hands text as C has it, it is handed a 'str'; where Qt hands
    memory, an address as a whole number, bytes as 'bytes', or memory to fill
    as a memoryview for the call alone; a number Qt takes back through its
    address it gives back after its result. See 'CuteMixin._turnHanded'.
  """

  #  The enums Qt writes inside QFontEngine, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class GlyphFormat(CuteNum):
    """
    The enum 'QFontEngine::GlyphFormat' of Qt, with the 6 names Qt gives in
    it.
    """

    Format_None = Kee[int](0)
    Format_Render = Kee[int](0)
    Format_Mono = Kee[int](1)
    Format_A8 = Kee[int](2)
    Format_A32 = Kee[int](3)
    Format_ARGB = Kee[int](4)

  class HintStyle(CuteNum):
    """
    The enum 'QFontEngine::HintStyle' of Qt, with the 5 names Qt gives in it.
    """

    HintUnset = Kee[int](-1)
    HintNone = Kee[int](0)
    HintLight = Kee[int](1)
    HintMedium = Kee[int](2)
    HintFull = Kee[int](3)

  class ShaperFlag(CuteFlags):
    """
    The flags enum 'QFontEngine::ShaperFlag' of Qt, with the 3 names Qt gives
    in it. Qt names the type of its combinations 'QFontEngine::ShaperFlags'.
    """

    DesignMetrics = 0x2
    GlyphIndicesOnly = 0x4
    FullStringFallback = 0x8

  ShaperFlags = ShaperFlag

  class SubpixelAntialiasingType(CuteNum):
    """
    The enum 'QFontEngine::SubpixelAntialiasingType' of Qt, with the 6 names
    Qt gives in it.
    """

    Subpixel_Unset = Kee[int](-1)
    Subpixel_None = Kee[int](0)
    Subpixel_RGB = Kee[int](1)
    Subpixel_BGR = Kee[int](2)
    Subpixel_VRGB = Kee[int](3)
    Subpixel_VBGR = Kee[int](4)

  class SynthesizedFlags(CuteNum):
    """
    The enum 'QFontEngine::SynthesizedFlags' of Qt, with the 3 names Qt gives
    in it.
    """

    SynthesizedItalic = Kee[int](1)
    SynthesizedBold = Kee[int](2)
    SynthesizedStretch = Kee[int](4)

  class Type(CuteNum):
    """
    The enum 'QFontEngine::Type' of Qt, with the 10 names Qt gives in it.
    """

    Box = Kee[int](0)
    Multi = Kee[int](1)
    Win = Kee[int](2)
    Mac = Kee[int](3)
    Freetype = Kee[int](4)
    QPF1 = Kee[int](5)
    QPF2 = Kee[int](6)
    Proxy = Kee[int](7)
    DirectWrite = Kee[int](8)
    TestFontEngine = Kee[int](4096)

  #  The classes Qt writes inside QFontEngine, each a class in here as in
  #  C++.

  class FaceData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QFontEngine::FaceData: a plain Python object
    standing in front of one C++ QFontEngine::FaceData.

    C++ hands a QFontEngine::FaceData around as a copy, so every C++
    QFontEngine::FaceData behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QFontEngine::FaceData yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QFontEngine::FaceData that Python can read are attributes, 2 in all:
    'user_data', 'get_font_table'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QFontEngine::FaceData::~FaceData()': the destructor: Python
      removes its C++ QFontEngine::FaceData by it, and has no other use for
      it.
    - Qt's 'writes the data member void * QFontEngine::FaceData::user_data':
      a data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member qt_get_font_table_func_t
      QFontEngine::FaceData::get_font_table': a data member of a type Python
      has no way to hand over yet.

    What to expect
    --------------

    - The C++ QFontEngine::FaceData is created at the first use, not by
      'QFontEngine::FaceData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QFontEngine::FaceData back gives a copy the ritual
      made for Python, in a new cute QFontEngine::FaceData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QFontEngine::FaceData'

    #  Qt's '~QFontEngine::FaceData()'. Naming it makes this a value class:
    #  Python owns every C++ QFontEngine::FaceData behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN11QFontEngine8FaceDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QFontEngine::FaceData, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    user_data = Field()
    get_font_table = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @user_data.GET
    def _getUser_data(self) -> Optional[int]:
      """
      Reads Qt's data member 'void * QFontEngine::FaceData::user_data'.
      """
      #  reads the data member void * QFontEngine::FaceData::user_data
      return self.uglySide.call(
          'ritual_get_11QFontEngine8FaceData9user_data',
      )

    @get_font_table.GET
    def _getGet_font_table(self) -> Optional[int]:
      """
      Reads Qt's data member 'qt_get_font_table_func_t
      QFontEngine::FaceData::get_font_table'.
      """
      #  reads the data member qt_get_font_table_func_t
      #      QFontEngine::FaceData::get_font_table
      return self.uglySide.call(
          'ritual_get_11QFontEngine8FaceData14get_font_table',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> FaceData:
      """
      Gives a new QFontEngine::FaceData made by Qt's copy constructor: a C++
      QFontEngine::FaceData of its own, which Python owns, holding what this
      one holds.
      """
      return QFontEngine.FaceData(self)

    def __deepcopy__(self, memo: dict) -> FaceData:
      """As '__copy__': C++ copies a QFontEngine::FaceData whole."""
      return QFontEngine.FaceData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QFontEngine::FaceData::FaceData()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qfontengine-facedata.html#FaceData
      """
      #  QFontEngine::FaceData::FaceData()
      self._noteCreation(QFontEngine.FaceData, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN11QFontEngine8FaceDataC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QFontEngine.FaceData) -> None:
      """
      Notes what was given, for Qt's 'QFontEngine::FaceData::FaceData(const
      QFontEngine::FaceData &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qfontengine-facedata.html#FaceData

      Parameters
      ----------

      other : QFontEngine.FaceData
        Passed on as a value: Qt reads the C++ QFontEngine::FaceData, which
        stays Python's own.
      """
      #  QFontEngine::FaceData::FaceData(const QFontEngine::FaceData &other)
      self._noteCreation(QFontEngine.FaceData, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN11QFontEngine8FaceDataC1ERKS0_',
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

  class FaceId(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QFontEngine::FaceId: a plain Python object standing
    in front of one C++ QFontEngine::FaceId.

    C++ hands a QFontEngine::FaceId around as a copy, so every C++
    QFontEngine::FaceId behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QFontEngine::FaceId yet. It can be made from Python,
    in 2 ways; see '__init__'. The data members of Qt's QFontEngine::FaceId
    that Python can read are attributes, 5 in all: 'filename', 'uuid',
    'index', 'instanceIndex', 'encoding'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QFontEngine::FaceId::~FaceId()': the destructor: Python removes
      its C++ QFontEngine::FaceId by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QFontEngine::FaceId is created at the first use, not by
      'QFontEngine::FaceId(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QFontEngine::FaceId back gives a copy the ritual
      made for Python, in a new cute QFontEngine::FaceId.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QFontEngine::FaceId'

    #  Qt's '~QFontEngine::FaceId()'. Naming it makes this a value class:
    #  Python owns every C++ QFontEngine::FaceId behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN11QFontEngine6FaceIdD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QFontEngine::FaceId, each read and written by
    #  rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    filename = Field()
    uuid = Field()
    index = Field()
    instanceIndex = Field()
    encoding = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @filename.GET
    def _getFilename(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray QFontEngine::FaceId::filename' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QFontEngine::FaceId. It keeps this object alive
      while it is held.
      """
      #  reads the data member QByteArray QFontEngine::FaceId::filename
      address = self.uglySide.call(
          'ritual_get_11QFontEngine6FaceId8filename',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @uuid.GET
    def _getUuid(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray QFontEngine::FaceId::uuid' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QFontEngine::FaceId. It keeps this object alive while
      it is held.
      """
      #  reads the data member QByteArray QFontEngine::FaceId::uuid
      address = self.uglySide.call('ritual_get_11QFontEngine6FaceId4uuid')
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @index.GET
    def _getIndex(self) -> int:
      """
      Reads Qt's data member 'int QFontEngine::FaceId::index'.
      """
      #  reads the data member int QFontEngine::FaceId::index
      return self.uglySide.call('ritual_get_11QFontEngine6FaceId5index')

    @instanceIndex.GET
    def _getInstanceIndex(self) -> int:
      """
      Reads Qt's data member 'int QFontEngine::FaceId::instanceIndex'.
      """
      #  reads the data member int QFontEngine::FaceId::instanceIndex
      return self.uglySide.call(
          'ritual_get_11QFontEngine6FaceId13instanceIndex',
      )

    @encoding.GET
    def _getEncoding(self) -> int:
      """
      Reads Qt's data member 'int QFontEngine::FaceId::encoding'.
      """
      #  reads the data member int QFontEngine::FaceId::encoding
      return self.uglySide.call('ritual_get_11QFontEngine6FaceId8encoding')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @filename.SET
    def _setFilename(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray QFontEngine::FaceId::filename'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('filename', value, QByteArray)
      #  writes the data member QByteArray QFontEngine::FaceId::filename
      self.uglySide.call(
          'ritual_set_11QFontEngine6FaceId8filename', self._valueOf(value),
      )

    @uuid.SET
    def _setUuid(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray QFontEngine::FaceId::uuid'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('uuid', value, QByteArray)
      #  writes the data member QByteArray QFontEngine::FaceId::uuid
      self.uglySide.call(
          'ritual_set_11QFontEngine6FaceId4uuid', self._valueOf(value),
      )

    @index.SET
    def _setIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int QFontEngine::FaceId::index'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('index', value, int)
      #  writes the data member int QFontEngine::FaceId::index
      self.uglySide.call('ritual_set_11QFontEngine6FaceId5index', value)

    @instanceIndex.SET
    def _setInstanceIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int QFontEngine::FaceId::instanceIndex'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('instanceIndex', value, int)
      #  writes the data member int QFontEngine::FaceId::instanceIndex
      self.uglySide.call(
          'ritual_set_11QFontEngine6FaceId13instanceIndex', value,
      )

    @encoding.SET
    def _setEncoding(self, value: int) -> None:
      """
      Writes Qt's data member 'int QFontEngine::FaceId::encoding'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('encoding', value, int)
      #  writes the data member int QFontEngine::FaceId::encoding
      self.uglySide.call('ritual_set_11QFontEngine6FaceId8encoding', value)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> FaceId:
      """
      Gives a new QFontEngine::FaceId made by Qt's copy constructor: a C++
      QFontEngine::FaceId of its own, which Python owns, holding what this
      one holds.
      """
      return QFontEngine.FaceId(self)

    def __deepcopy__(self, memo: dict) -> FaceId:
      """As '__copy__': C++ copies a QFontEngine::FaceId whole."""
      return QFontEngine.FaceId(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QFontEngine::FaceId::FaceId()', which
      is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qfontengine-faceid.html#FaceId
      """
      #  QFontEngine::FaceId::FaceId()
      self._noteCreation(QFontEngine.FaceId, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN11QFontEngine6FaceIdC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QFontEngine.FaceId) -> None:
      """
      Notes what was given, for Qt's 'QFontEngine::FaceId::FaceId(const
      QFontEngine::FaceId &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qfontengine-faceid.html#FaceId

      Parameters
      ----------

      other : QFontEngine.FaceId
        Passed on as a value: Qt reads the C++ QFontEngine::FaceId, which
        stays Python's own.
      """
      #  QFontEngine::FaceId::FaceId(const QFontEngine::FaceId &other)
      self._noteCreation(QFontEngine.FaceId, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN11QFontEngine6FaceIdC1ERKS0_',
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

  class Glyph(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QFontEngine::Glyph: a plain Python object standing
    in front of one C++ QFontEngine::Glyph.

    What exists
    -----------

    No function of Qt's QFontEngine::Glyph yet. It can be made from Python,
    in 1 way; see '__init__'. The data members of Qt's QFontEngine::Glyph
    that Python can read are attributes, 7 in all: 'linearAdvance', 'width',
    'height', 'x', 'y', 'advance', 'format'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QFontEngine::Glyph::~Glyph()': the destructor: Python never
      removes a C++ QFontEngine::Glyph.

    What has no ritual
    ------------------

    2 of the 4 functions Qt declares: 2 forbidden.

    What to expect
    --------------

    - The C++ QFontEngine::Glyph is created at the first use, not by
      'QFontEngine::Glyph(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QFontEngine::Glyph.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QFontEngine::Glyph'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QFontEngine::Glyph, each read and written by
    #  rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    linearAdvance = Field()
    width = Field()
    height = Field()
    x = Field()
    y = Field()
    advance = Field()
    format = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @linearAdvance.GET
    def _getLinearAdvance(self) -> int:
      """
      Reads Qt's data member 'short QFontEngine::Glyph::linearAdvance'.
      """
      #  reads the data member short QFontEngine::Glyph::linearAdvance
      return self.uglySide.call(
          'ritual_get_11QFontEngine5Glyph13linearAdvance',
      )

    @width.GET
    def _getWidth(self) -> int:
      """
      Reads Qt's data member 'unsigned short QFontEngine::Glyph::width'.
      """
      #  reads the data member unsigned short QFontEngine::Glyph::width
      return self.uglySide.call('ritual_get_11QFontEngine5Glyph5width')

    @height.GET
    def _getHeight(self) -> int:
      """
      Reads Qt's data member 'unsigned short QFontEngine::Glyph::height'.
      """
      #  reads the data member unsigned short QFontEngine::Glyph::height
      return self.uglySide.call('ritual_get_11QFontEngine5Glyph6height')

    @x.GET
    def _getX(self) -> int:
      """
      Reads Qt's data member 'short QFontEngine::Glyph::x'.
      """
      #  reads the data member short QFontEngine::Glyph::x
      return self.uglySide.call('ritual_get_11QFontEngine5Glyph1x')

    @y.GET
    def _getY(self) -> int:
      """
      Reads Qt's data member 'short QFontEngine::Glyph::y'.
      """
      #  reads the data member short QFontEngine::Glyph::y
      return self.uglySide.call('ritual_get_11QFontEngine5Glyph1y')

    @advance.GET
    def _getAdvance(self) -> int:
      """
      Reads Qt's data member 'short QFontEngine::Glyph::advance'.
      """
      #  reads the data member short QFontEngine::Glyph::advance
      return self.uglySide.call('ritual_get_11QFontEngine5Glyph7advance')

    @format.GET
    def _getFormat(self) -> int:
      """
      Reads Qt's data member 'signed char QFontEngine::Glyph::format'.
      """
      #  reads the data member signed char QFontEngine::Glyph::format
      return self.uglySide.call('ritual_get_11QFontEngine5Glyph6format')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @linearAdvance.SET
    def _setLinearAdvance(self, value: int) -> None:
      """
      Writes Qt's data member 'short QFontEngine::Glyph::linearAdvance'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('linearAdvance', value, int)
      #  writes the data member short QFontEngine::Glyph::linearAdvance
      self.uglySide.call(
          'ritual_set_11QFontEngine5Glyph13linearAdvance', value,
      )

    @width.SET
    def _setWidth(self, value: int) -> None:
      """
      Writes Qt's data member 'unsigned short QFontEngine::Glyph::width'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('width', value, int)
      #  writes the data member unsigned short QFontEngine::Glyph::width
      self.uglySide.call('ritual_set_11QFontEngine5Glyph5width', value)

    @height.SET
    def _setHeight(self, value: int) -> None:
      """
      Writes Qt's data member 'unsigned short QFontEngine::Glyph::height'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('height', value, int)
      #  writes the data member unsigned short QFontEngine::Glyph::height
      self.uglySide.call('ritual_set_11QFontEngine5Glyph6height', value)

    @x.SET
    def _setX(self, value: int) -> None:
      """
      Writes Qt's data member 'short QFontEngine::Glyph::x'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('x', value, int)
      #  writes the data member short QFontEngine::Glyph::x
      self.uglySide.call('ritual_set_11QFontEngine5Glyph1x', value)

    @y.SET
    def _setY(self, value: int) -> None:
      """
      Writes Qt's data member 'short QFontEngine::Glyph::y'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('y', value, int)
      #  writes the data member short QFontEngine::Glyph::y
      self.uglySide.call('ritual_set_11QFontEngine5Glyph1y', value)

    @advance.SET
    def _setAdvance(self, value: int) -> None:
      """
      Writes Qt's data member 'short QFontEngine::Glyph::advance'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('advance', value, int)
      #  writes the data member short QFontEngine::Glyph::advance
      self.uglySide.call('ritual_set_11QFontEngine5Glyph7advance', value)

    @format.SET
    def _setFormat(self, value: int) -> None:
      """
      Writes Qt's data member 'signed char QFontEngine::Glyph::format'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('format', value, int)
      #  writes the data member signed char QFontEngine::Glyph::format
      self.uglySide.call('ritual_set_11QFontEngine5Glyph6format', value)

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
      Notes what was given, for Qt's 'QFontEngine::Glyph::Glyph()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qfontengine-glyph.html#Glyph
      """
      #  QFontEngine::Glyph::Glyph()
      self._noteCreation(QFontEngine.Glyph, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN11QFontEngine5GlyphC1Ev',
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

  class GlyphCacheEntry(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QFontEngine::GlyphCacheEntry: a plain Python object
    standing in front of one C++ QFontEngine::GlyphCacheEntry.

    C++ hands a QFontEngine::GlyphCacheEntry around as a copy, so every C++
    QFontEngine::GlyphCacheEntry behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QFontEngine::GlyphCacheEntry that has a ritual and
    that Python can call so far, 1 name in all: '__eq__'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QFontEngine::GlyphCacheEntry::~GlyphCacheEntry()': the
      destructor: Python removes its C++ QFontEngine::GlyphCacheEntry by it,
      and has no other use for it.
    - Qt's 'GlyphCacheEntry &QFontEngine::GlyphCacheEntry::operator=(const
      GlyphCacheEntry &a0)': assignment: Python binds a name and has no
      operator for it.

    What to expect
    --------------

    - The C++ QFontEngine::GlyphCacheEntry is created at the first use, not
      by 'QFontEngine::GlyphCacheEntry(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QFontEngine::GlyphCacheEntry back gives a copy the
      ritual made for Python, in a new cute QFontEngine::GlyphCacheEntry.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QFontEngine::GlyphCacheEntry'

    #  Qt's '~QFontEngine::GlyphCacheEntry()'. Naming it makes this a value
    #  class: Python owns every C++ QFontEngine::GlyphCacheEntry behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN11QFontEngine15GlyphCacheEntryD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> GlyphCacheEntry:
      """
      Gives a new QFontEngine::GlyphCacheEntry made by Qt's copy constructor:
      a C++ QFontEngine::GlyphCacheEntry of its own, which Python owns,
      holding what this one holds.
      """
      return QFontEngine.GlyphCacheEntry(self)

    def __deepcopy__(self, memo: dict) -> GlyphCacheEntry:
      """As '__copy__': C++ copies a QFontEngine::GlyphCacheEntry whole."""
      return QFontEngine.GlyphCacheEntry(self)

    @overload(THIS)
    def __eq__(self, other: QFontEngine.GlyphCacheEntry) -> bool:
      """
      Calls Qt's 'bool QFontEngine::GlyphCacheEntry::operator==(const
      GlyphCacheEntry &other) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qfontengine-glyphcacheentry.html#operator==

      Parameters
      ----------

      other : QFontEngine.GlyphCacheEntry
        Passed on as a value: Qt reads the C++ QFontEngine::GlyphCacheEntry,
        which stays Python's own.
      """
      #  bool QFontEngine::GlyphCacheEntry::operator==(const GlyphCacheEntry
      #      &other) const
      return self.uglySide.call(
          'ritual_ZNK11QFontEngine15GlyphCacheEntryeqERKS0_',
          self._valueOf(other),
      )

    @overload.fallback
    def __eq__(self, *args: object) -> object:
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
      'QFontEngine::GlyphCacheEntry::GlyphCacheEntry()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qfontengine-glyphcacheentry.html#GlyphCacheEntry
      """
      #  QFontEngine::GlyphCacheEntry::GlyphCacheEntry()
      self._noteCreation(
          QFontEngine.GlyphCacheEntry, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN11QFontEngine15GlyphCacheEntryC1Ev',
          ))

    @overload(THIS)
    def __init__(self, o: QFontEngine.GlyphCacheEntry) -> None:
      """
      Notes what was given, for Qt's
      'QFontEngine::GlyphCacheEntry::GlyphCacheEntry(const GlyphCacheEntry
      &a0)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qfontengine-glyphcacheentry.html#GlyphCacheEntry

      Parameters
      ----------

      o : QFontEngine.GlyphCacheEntry
        Passed on as a value: Qt reads the C++ QFontEngine::GlyphCacheEntry,
        which stays Python's own.
      """
      #  QFontEngine::GlyphCacheEntry::GlyphCacheEntry(const GlyphCacheEntry
      #      &a0)
      self._noteCreation(
          QFontEngine.GlyphCacheEntry, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN11QFontEngine15GlyphCacheEntryC1ERKS0_',
              self._valueOf(o),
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

  class Holder(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QFontEngine::Holder: a plain Python object standing
    in front of one C++ QFontEngine::Holder.

    What exists
    -----------

    Every function of Qt's QFontEngine::Holder that has a ritual and that
    Python can call so far, 5 names in all: 'swap', 'get', 'release',
    'reset', 'get_deleter'. It can be made from Python, in 2 ways; see
    '__init__'. The data members of Qt's QFontEngine::Holder that Python can
    read are attributes, 2 in all: 'ptr', 'destroy_func'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QFontEngine::Holder::~Holder()': the destructor: Python never
      removes a C++ QFontEngine::Holder.
    - Qt's 'QFontEngine::Holder::Holder(Holder &&other)': takes a type Python
      has no way to hand over yet.
    - Qt's 'Holder &QFontEngine::Holder::operator=(Holder &&other)':
      assignment: Python binds a name and has no operator for it.
    - Qt's 'bool QFontEngine::Holder::operator!() const': an operator Python
      has no name for.
    - Qt's 'writes the data member void * QFontEngine::Holder::ptr': a data
      member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member qt_destroy_func_t
      QFontEngine::Holder::destroy_func': a data member of a type Python has
      no way to hand over yet.

    What to expect
    --------------

    - The C++ QFontEngine::Holder is created at the first use, not by
      'QFontEngine::Holder(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QFontEngine::Holder.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QFontEngine::Holder'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QFontEngine::Holder, each read and written by
    #  rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    ptr = Field()
    destroy_func = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @ptr.GET
    def _getPtr(self) -> Optional[int]:
      """
      Reads Qt's data member 'void * QFontEngine::Holder::ptr'.
      """
      #  reads the data member void * QFontEngine::Holder::ptr
      return self.uglySide.call('ritual_get_11QFontEngine6Holder3ptr')

    @destroy_func.GET
    def _getDestroy_func(self) -> Optional[int]:
      """
      Reads Qt's data member 'qt_destroy_func_t
      QFontEngine::Holder::destroy_func'.
      """
      #  reads the data member qt_destroy_func_t
      #      QFontEngine::Holder::destroy_func
      return self.uglySide.call(
          'ritual_get_11QFontEngine6Holder12destroy_func',
      )

    def get(self) -> Optional[int]:
      """
      Calls Qt's 'void *QFontEngine::Holder::get() const'.

      Qt's own words: https://doc.qt.io/qt-6/qfontengine-holder.html#get

      Returns
      -------

      Optional[int]
        The address Qt gave back, a 'void *', as a number; None when Qt gave
        back no address.
      """
      #  void *QFontEngine::Holder::get() const
      return self.uglySide.call('ritual_ZNK11QFontEngine6Holder3getEv')

    def get_deleter(self) -> Optional[int]:
      """
      Calls Qt's 'qt_destroy_func_t QFontEngine::Holder::get_deleter()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qfontengine-holder.html#get_deleter

      Returns
      -------

      Optional[int]
        The address Qt gave back, a 'void (*)(void *)', as a number; None
        when Qt gave back no address.
      """
      #  qt_destroy_func_t QFontEngine::Holder::get_deleter() const
      return self.uglySide.call(
          'ritual_ZNK11QFontEngine6Holder11get_deleterEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
      Notes what was given, for Qt's 'QFontEngine::Holder::Holder()', which
      is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qfontengine-holder.html#Holder
      """
      #  QFontEngine::Holder::Holder()
      self._noteCreation(QFontEngine.Holder, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN11QFontEngine6HolderC1Ev',
      ))

    @overload(object, int)
    @overload(object, NoneType)
    def __init__(self, p: object, d: Optional[int]) -> None:
      """
      Notes what was given, for Qt's 'QFontEngine::Holder::Holder(void *p,
      qt_destroy_func_t d)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qfontengine-holder.html#Holder

      Parameters
      ----------

      p : object
        Memory Qt writes: a writable object with the buffer protocol, as a
        bytearray, a writable memoryview or an array.array, as large as Qt
        needs: Python cannot know how much Qt writes there. Qt is handed
        where it begins. An int is taken as an address and passed on as it
        is, and None as no address.

      d : Optional[int]
        The address of a 'void (*)(void *)', which no cute class stands for,
        as a number: an int, passed on as it is. None is passed on as no
        address.
      """
      #  QFontEngine::Holder::Holder(void *p, qt_destroy_func_t d)
      p = self._memoryOf(p, None, True)
      self._noteCreation(QFontEngine.Holder, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN11QFontEngine6HolderC1EPvPFvS1_E', p[0], d,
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

    @overload(THIS)
    def swap(self, other: QFontEngine.Holder) -> None:
      """
      Calls Qt's 'void QFontEngine::Holder::swap(Holder &other)'.

      Qt's own words: https://doc.qt.io/qt-6/qfontengine-holder.html#swap

      Parameters
      ----------

      other : QFontEngine.Holder
        Passed on as the address of its C++ object, which Qt reads and may
        change: the change is seen in the object.
      """
      #  void QFontEngine::Holder::swap(Holder &other)
      self.uglySide.call(
          'ritual_ZN11QFontEngine6Holder4swapERS0_', self._addressOf(other),
      )

    def release(self) -> Optional[int]:
      """
      Calls Qt's 'void *QFontEngine::Holder::release()'.

      Qt's own words: https://doc.qt.io/qt-6/qfontengine-holder.html#release

      Returns
      -------

      Optional[int]
        The address Qt gave back, a 'void *', as a number; None when Qt gave
        back no address.
      """
      #  void *QFontEngine::Holder::release()
      return self.uglySide.call('ritual_ZN11QFontEngine6Holder7releaseEv')

    def reset(self) -> None:
      """
      Calls Qt's 'void QFontEngine::Holder::reset()'.

      Qt's own words: https://doc.qt.io/qt-6/qfontengine-holder.html#reset
      """
      #  void QFontEngine::Holder::reset()
      self.uglySide.call('ritual_ZN11QFontEngine6Holder5resetEv')

  class KernPair(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QFontEngine::KernPair: a plain Python object
    standing in front of one C++ QFontEngine::KernPair.

    C++ hands a QFontEngine::KernPair around as a copy, so every C++
    QFontEngine::KernPair behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QFontEngine::KernPair that has a ritual and that
    Python can call so far, 1 name in all: '__lt__'. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QFontEngine::KernPair that Python can read are attributes, 2 in all:
    'left_right', 'adjust'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QFontEngine::KernPair::~KernPair()': the destructor: Python
      removes its C++ QFontEngine::KernPair by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QFontEngine::KernPair is created at the first use, not by
      'QFontEngine::KernPair(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QFontEngine::KernPair back gives a copy the ritual
      made for Python, in a new cute QFontEngine::KernPair.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QFontEngine::KernPair'

    #  Qt's '~QFontEngine::KernPair()'. Naming it makes this a value class:
    #  Python owns every C++ QFontEngine::KernPair behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN11QFontEngine8KernPairD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QFontEngine::KernPair, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    left_right = Field()
    adjust = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @left_right.GET
    def _getLeft_right(self) -> int:
      """
      Reads Qt's data member 'uint QFontEngine::KernPair::left_right'.
      """
      #  reads the data member uint QFontEngine::KernPair::left_right
      return self.uglySide.call(
          'ritual_get_11QFontEngine8KernPair10left_right',
      )

    @adjust.GET
    def _getAdjust(self) -> QFixed:
      """
      Reads Qt's data member 'QFixed QFontEngine::KernPair::adjust' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QFontEngine::KernPair. It keeps this object alive while
      it is held.
      """
      #  reads the data member QFixed QFontEngine::KernPair::adjust
      address = self.uglySide.call(
          'ritual_get_11QFontEngine8KernPair6adjust',
      )
      from . import QFixed
      return QFixed._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @left_right.SET
    def _setLeft_right(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QFontEngine::KernPair::left_right'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('left_right', value, int)
      #  writes the data member uint QFontEngine::KernPair::left_right
      self.uglySide.call(
          'ritual_set_11QFontEngine8KernPair10left_right', value,
      )

    @adjust.SET
    def _setAdjust(self, value: QFixed) -> None:
      """
      Writes Qt's data member 'QFixed QFontEngine::KernPair::adjust'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QFixed
      if not isinstance(value, QFixed):
        raise TypeException('adjust', value, QFixed)
      #  writes the data member QFixed QFontEngine::KernPair::adjust
      self.uglySide.call(
          'ritual_set_11QFontEngine8KernPair6adjust', self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> KernPair:
      """
      Gives a new QFontEngine::KernPair made by Qt's copy constructor: a C++
      QFontEngine::KernPair of its own, which Python owns, holding what this
      one holds.
      """
      return QFontEngine.KernPair(self)

    def __deepcopy__(self, memo: dict) -> KernPair:
      """As '__copy__': C++ copies a QFontEngine::KernPair whole."""
      return QFontEngine.KernPair(self)

    @overload(THIS)
    def __lt__(self, other: QFontEngine.KernPair) -> bool:
      """
      Calls Qt's 'bool QFontEngine::KernPair::operator<(const KernPair
      &other) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qfontengine-kernpair.html#operator<

      Parameters
      ----------

      other : QFontEngine.KernPair
        Passed on as a value: Qt reads the C++ QFontEngine::KernPair, which
        stays Python's own.
      """
      #  bool QFontEngine::KernPair::operator<(const KernPair &other) const
      return self.uglySide.call(
          'ritual_ZNK11QFontEngine8KernPairltERKS0_', self._valueOf(other),
      )

    @overload.fallback
    def __lt__(self, *args: object) -> object:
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
      Notes what was given, for Qt's 'QFontEngine::KernPair::KernPair()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qfontengine-kernpair.html#KernPair
      """
      #  QFontEngine::KernPair::KernPair()
      self._noteCreation(QFontEngine.KernPair, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN11QFontEngine8KernPairC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QFontEngine.KernPair) -> None:
      """
      Notes what was given, for Qt's 'QFontEngine::KernPair::KernPair(const
      QFontEngine::KernPair &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qfontengine-kernpair.html#KernPair

      Parameters
      ----------

      other : QFontEngine.KernPair
        Passed on as a value: Qt reads the C++ QFontEngine::KernPair, which
        stays Python's own.
      """
      #  QFontEngine::KernPair::KernPair(const QFontEngine::KernPair &other)
      self._noteCreation(QFontEngine.KernPair, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN11QFontEngine8KernPairC1ERKS0_',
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

  #  Qt's 'QList<QFontEngine::KernPair>': the list of QFontEngine::KernPair,
  #  which 'QList[KernPair]' gives. It is made here, so that there is one as
  #  soon as there can be a QFontEngine::KernPair.
  QList.createSpecialization(
      KernPair, 'value',
      make='ritual_list_make_QFontEngine__KernPair',
      add='ritual_list_add_QFontEngine__KernPair',
      size='ritual_list_size_QFontEngine__KernPair',
      at='ritual_list_at_QFontEngine__KernPair',
      drop='ritual_list_drop_QFontEngine__KernPair',
  )

  class Properties(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QFontEngine::Properties: a plain Python object
    standing in front of one C++ QFontEngine::Properties.

    C++ hands a QFontEngine::Properties around as a copy, so every C++
    QFontEngine::Properties behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QFontEngine::Properties yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QFontEngine::Properties that Python can read are attributes, 10 in all:
    'postscriptName', 'copyright', 'boundingBox', 'emSquare', 'ascent',
    'descent', 'leading', 'italicAngle', 'capHeight', 'lineWidth'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QFontEngine::Properties::~Properties()': the destructor: Python
      removes its C++ QFontEngine::Properties by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QFontEngine::Properties is created at the first use, not by
      'QFontEngine::Properties(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QFontEngine::Properties back gives a copy the
      ritual made for Python, in a new cute QFontEngine::Properties.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QFontEngine::Properties'

    #  Qt's '~QFontEngine::Properties()'. Naming it makes this a value class:
    #  Python owns every C++ QFontEngine::Properties behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN11QFontEngine10PropertiesD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QFontEngine::Properties, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    postscriptName = Field()
    copyright = Field()
    boundingBox = Field()
    emSquare = Field()
    ascent = Field()
    descent = Field()
    leading = Field()
    italicAngle = Field()
    capHeight = Field()
    lineWidth = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @postscriptName.GET
    def _getPostscriptName(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QFontEngine::Properties::postscriptName' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QFontEngine::Properties. It keeps this object alive while it is held.
      """
      #  reads the data member QByteArray
      #      QFontEngine::Properties::postscriptName
      address = self.uglySide.call(
          'ritual_get_11QFontEngine10Properties14postscriptName',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @copyright.GET
    def _getCopyright(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray QFontEngine::Properties::copyright'
      in place: what it gives stands for the member itself, and a change made
      through it changes this QFontEngine::Properties. It keeps this object
      alive while it is held.
      """
      #  reads the data member QByteArray QFontEngine::Properties::copyright
      address = self.uglySide.call(
          'ritual_get_11QFontEngine10Properties9copyright',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @boundingBox.GET
    def _getBoundingBox(self) -> QRectF:
      """
      Reads Qt's data member 'QRectF QFontEngine::Properties::boundingBox' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QFontEngine::Properties. It keeps this object
      alive while it is held.
      """
      #  reads the data member QRectF QFontEngine::Properties::boundingBox
      address = self.uglySide.call(
          'ritual_get_11QFontEngine10Properties11boundingBox',
      )
      from ..QtCore import QRectF
      return QRectF._cuteInside(address, self)

    @emSquare.GET
    def _getEmSquare(self) -> QFixed:
      """
      Reads Qt's data member 'QFixed QFontEngine::Properties::emSquare' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QFontEngine::Properties. It keeps this object
      alive while it is held.
      """
      #  reads the data member QFixed QFontEngine::Properties::emSquare
      address = self.uglySide.call(
          'ritual_get_11QFontEngine10Properties8emSquare',
      )
      from . import QFixed
      return QFixed._cuteInside(address, self)

    @ascent.GET
    def _getAscent(self) -> QFixed:
      """
      Reads Qt's data member 'QFixed QFontEngine::Properties::ascent' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QFontEngine::Properties. It keeps this object
      alive while it is held.
      """
      #  reads the data member QFixed QFontEngine::Properties::ascent
      address = self.uglySide.call(
          'ritual_get_11QFontEngine10Properties6ascent',
      )
      from . import QFixed
      return QFixed._cuteInside(address, self)

    @descent.GET
    def _getDescent(self) -> QFixed:
      """
      Reads Qt's data member 'QFixed QFontEngine::Properties::descent' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QFontEngine::Properties. It keeps this object
      alive while it is held.
      """
      #  reads the data member QFixed QFontEngine::Properties::descent
      address = self.uglySide.call(
          'ritual_get_11QFontEngine10Properties7descent',
      )
      from . import QFixed
      return QFixed._cuteInside(address, self)

    @leading.GET
    def _getLeading(self) -> QFixed:
      """
      Reads Qt's data member 'QFixed QFontEngine::Properties::leading' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QFontEngine::Properties. It keeps this object
      alive while it is held.
      """
      #  reads the data member QFixed QFontEngine::Properties::leading
      address = self.uglySide.call(
          'ritual_get_11QFontEngine10Properties7leading',
      )
      from . import QFixed
      return QFixed._cuteInside(address, self)

    @italicAngle.GET
    def _getItalicAngle(self) -> QFixed:
      """
      Reads Qt's data member 'QFixed QFontEngine::Properties::italicAngle' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QFontEngine::Properties. It keeps this object
      alive while it is held.
      """
      #  reads the data member QFixed QFontEngine::Properties::italicAngle
      address = self.uglySide.call(
          'ritual_get_11QFontEngine10Properties11italicAngle',
      )
      from . import QFixed
      return QFixed._cuteInside(address, self)

    @capHeight.GET
    def _getCapHeight(self) -> QFixed:
      """
      Reads Qt's data member 'QFixed QFontEngine::Properties::capHeight' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QFontEngine::Properties. It keeps this object
      alive while it is held.
      """
      #  reads the data member QFixed QFontEngine::Properties::capHeight
      address = self.uglySide.call(
          'ritual_get_11QFontEngine10Properties9capHeight',
      )
      from . import QFixed
      return QFixed._cuteInside(address, self)

    @lineWidth.GET
    def _getLineWidth(self) -> QFixed:
      """
      Reads Qt's data member 'QFixed QFontEngine::Properties::lineWidth' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QFontEngine::Properties. It keeps this object
      alive while it is held.
      """
      #  reads the data member QFixed QFontEngine::Properties::lineWidth
      address = self.uglySide.call(
          'ritual_get_11QFontEngine10Properties9lineWidth',
      )
      from . import QFixed
      return QFixed._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @postscriptName.SET
    def _setPostscriptName(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QFontEngine::Properties::postscriptName'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('postscriptName', value, QByteArray)
      #  writes the data member QByteArray
      #      QFontEngine::Properties::postscriptName
      self.uglySide.call(
          'ritual_set_11QFontEngine10Properties14postscriptName',
          self._valueOf(value),
      )

    @copyright.SET
    def _setCopyright(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QFontEngine::Properties::copyright'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('copyright', value, QByteArray)
      #  writes the data member QByteArray QFontEngine::Properties::copyright
      self.uglySide.call(
          'ritual_set_11QFontEngine10Properties9copyright',
          self._valueOf(value),
      )

    @boundingBox.SET
    def _setBoundingBox(self, value: QRectF) -> None:
      """
      Writes Qt's data member 'QRectF QFontEngine::Properties::boundingBox'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QRectF
      if not isinstance(value, QRectF):
        raise TypeException('boundingBox', value, QRectF)
      #  writes the data member QRectF QFontEngine::Properties::boundingBox
      self.uglySide.call(
          'ritual_set_11QFontEngine10Properties11boundingBox',
          self._valueOf(value),
      )

    @emSquare.SET
    def _setEmSquare(self, value: QFixed) -> None:
      """
      Writes Qt's data member 'QFixed QFontEngine::Properties::emSquare'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QFixed
      if not isinstance(value, QFixed):
        raise TypeException('emSquare', value, QFixed)
      #  writes the data member QFixed QFontEngine::Properties::emSquare
      self.uglySide.call(
          'ritual_set_11QFontEngine10Properties8emSquare',
          self._valueOf(value),
      )

    @ascent.SET
    def _setAscent(self, value: QFixed) -> None:
      """
      Writes Qt's data member 'QFixed QFontEngine::Properties::ascent'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QFixed
      if not isinstance(value, QFixed):
        raise TypeException('ascent', value, QFixed)
      #  writes the data member QFixed QFontEngine::Properties::ascent
      self.uglySide.call(
          'ritual_set_11QFontEngine10Properties6ascent',
          self._valueOf(value),
      )

    @descent.SET
    def _setDescent(self, value: QFixed) -> None:
      """
      Writes Qt's data member 'QFixed QFontEngine::Properties::descent'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QFixed
      if not isinstance(value, QFixed):
        raise TypeException('descent', value, QFixed)
      #  writes the data member QFixed QFontEngine::Properties::descent
      self.uglySide.call(
          'ritual_set_11QFontEngine10Properties7descent',
          self._valueOf(value),
      )

    @leading.SET
    def _setLeading(self, value: QFixed) -> None:
      """
      Writes Qt's data member 'QFixed QFontEngine::Properties::leading'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QFixed
      if not isinstance(value, QFixed):
        raise TypeException('leading', value, QFixed)
      #  writes the data member QFixed QFontEngine::Properties::leading
      self.uglySide.call(
          'ritual_set_11QFontEngine10Properties7leading',
          self._valueOf(value),
      )

    @italicAngle.SET
    def _setItalicAngle(self, value: QFixed) -> None:
      """
      Writes Qt's data member 'QFixed QFontEngine::Properties::italicAngle'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QFixed
      if not isinstance(value, QFixed):
        raise TypeException('italicAngle', value, QFixed)
      #  writes the data member QFixed QFontEngine::Properties::italicAngle
      self.uglySide.call(
          'ritual_set_11QFontEngine10Properties11italicAngle',
          self._valueOf(value),
      )

    @capHeight.SET
    def _setCapHeight(self, value: QFixed) -> None:
      """
      Writes Qt's data member 'QFixed QFontEngine::Properties::capHeight'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QFixed
      if not isinstance(value, QFixed):
        raise TypeException('capHeight', value, QFixed)
      #  writes the data member QFixed QFontEngine::Properties::capHeight
      self.uglySide.call(
          'ritual_set_11QFontEngine10Properties9capHeight',
          self._valueOf(value),
      )

    @lineWidth.SET
    def _setLineWidth(self, value: QFixed) -> None:
      """
      Writes Qt's data member 'QFixed QFontEngine::Properties::lineWidth'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QFixed
      if not isinstance(value, QFixed):
        raise TypeException('lineWidth', value, QFixed)
      #  writes the data member QFixed QFontEngine::Properties::lineWidth
      self.uglySide.call(
          'ritual_set_11QFontEngine10Properties9lineWidth',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Properties:
      """
      Gives a new QFontEngine::Properties made by Qt's copy constructor: a
      C++ QFontEngine::Properties of its own, which Python owns, holding what
      this one holds.
      """
      return QFontEngine.Properties(self)

    def __deepcopy__(self, memo: dict) -> Properties:
      """As '__copy__': C++ copies a QFontEngine::Properties whole."""
      return QFontEngine.Properties(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QFontEngine::Properties::Properties()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qfontengine-properties.html#Properties
      """
      #  QFontEngine::Properties::Properties()
      self._noteCreation(QFontEngine.Properties, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN11QFontEngine10PropertiesC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QFontEngine.Properties) -> None:
      """
      Notes what was given, for Qt's
      'QFontEngine::Properties::Properties(const QFontEngine::Properties
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qfontengine-properties.html#Properties

      Parameters
      ----------

      other : QFontEngine.Properties
        Passed on as a value: Qt reads the C++ QFontEngine::Properties, which
        stays Python's own.
      """
      #  QFontEngine::Properties::Properties(const QFontEngine::Properties
      #      &other)
      self._noteCreation(QFontEngine.Properties, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN11QFontEngine10PropertiesC1ERKS0_',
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
  @overload(int)
  def isIgnorableChar(ucs4: int) -> bool:
    """
    Calls Qt's 'bool QFontEngine::isIgnorableChar(char32_t ucs4)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#isIgnorableChar

    Parameters
    ----------

    ucs4 : int
      Passed on as it is.
    """
    #  bool QFontEngine::isIgnorableChar(char32_t ucs4)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN11QFontEngine15isIgnorableCharEDi', ucs4,
    )

  @staticmethod
  def maxCachedGlyphSize() -> int:
    """
    Calls Qt's 'int QFontEngine::maxCachedGlyphSize()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontengine.html#maxCachedGlyphSize
    """
    #  int QFontEngine::maxCachedGlyphSize()
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN11QFontEngine18maxCachedGlyphSizeEv',
    )

  @staticmethod
  @overload(float, float, float)
  def glyphBoundingBoxExceedsLimit(
      glyphWidth: float,
      glyphHeight: float,
      effectivePixelSizeSquared: float,
  ) -> bool:
    """
    Calls Qt's 'bool QFontEngine::glyphBoundingBoxExceedsLimit(qreal
    glyphWidth, qreal glyphHeight, qreal effectivePixelSizeSquared)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontengine.html#glyphBoundingBoxExceedsLimit

    Parameters
    ----------

    glyphWidth : float
      Passed on as it is.

    glyphHeight : float
      Passed on as it is.

    effectivePixelSizeSquared : float
      Passed on as it is.
    """
    #  bool QFontEngine::glyphBoundingBoxExceedsLimit(qreal glyphWidth, qreal
    #      glyphHeight, qreal effectivePixelSizeSquared)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN11QFontEngine28glyphBoundingBoxExceedsLimitEddd',
        glyphWidth, glyphHeight, effectivePixelSizeSquared,
    )

  @staticmethod
  @overload(QChar.Script)
  def scriptRequiresOpenType(script: QChar.Script) -> bool:
    """
    Calls Qt's 'bool QFontEngine::scriptRequiresOpenType(QChar::Script
    script)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontengine.html#scriptRequiresOpenType

    Parameters
    ----------

    script : QChar.Script
      Passed on as its number.
    """
    #  bool QFontEngine::scriptRequiresOpenType(QChar::Script script)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN11QFontEngine22scriptRequiresOpenTypeEN5QChar6ScriptE',
        script.value,
    )

  @staticmethod
  @overload(object, int)
  def getCMap(
      table: object,
      tableSize: int,
  ) -> Tuple[Optional[int], bool, int]:
    """
    Calls Qt's 'const uchar *QFontEngine::getCMap(const uchar *table, uint
    tableSize, bool *isSymbolFont, int *cmapSize)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#getCMap

    Parameters
    ----------

    table : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    tableSize : int
      Passed on as it is.

    Returns
    -------

    Tuple[Optional[int], bool, int]
      The address Qt gave back, a 'const uchar *', as a number; None when Qt
      gave back no address. Then what Qt left in 'isSymbolFont' and
      'cmapSize'.
    """
    #  const uchar *QFontEngine::getCMap(const uchar *table, uint tableSize,
    #      bool *isSymbolFont, int *cmapSize)
    table = CuteMixin._memoryOf(table, ctypes.c_ubyte, False)
    isSymbolFont = ctypes.c_bool()
    cmapSize = ctypes.c_int()
    given = Rituals.callFrom(
        'QtGui', 'ritual_ZN11QFontEngine7getCMapEPKhjPbPi',
        table[0], tableSize, ctypes.addressof(isSymbolFont),
        ctypes.addressof(cmapSize),
    )
    return given, isSymbolFont.value, cmapSize.value

  @staticmethod
  @overload(object, int, int)
  def getTrueTypeGlyphIndex(
      cmap: object,
      cmapSize: int,
      unicode: int,
  ) -> int:
    """
    Calls Qt's 'quint32 QFontEngine::getTrueTypeGlyphIndex(const uchar *cmap,
    int cmapSize, uint unicode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontengine.html#getTrueTypeGlyphIndex

    Parameters
    ----------

    cmap : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    cmapSize : int
      Passed on as it is.

    unicode : int
      Passed on as it is.
    """
    #  quint32 QFontEngine::getTrueTypeGlyphIndex(const uchar *cmap, int
    #      cmapSize, uint unicode)
    cmap = CuteMixin._memoryOf(cmap, ctypes.c_ubyte, False)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN11QFontEngine21getTrueTypeGlyphIndexEPKhij',
        cmap[0], cmapSize, unicode,
    )

  @staticmethod
  @overload(QByteArray)
  def convertToPostscriptFontFamilyName(
      fontFamily: QByteArray,
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray
    QFontEngine::convertToPostscriptFontFamilyName(const QByteArray
    &fontFamily)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontengine.html#convertToPostscriptFontFamilyName

    Parameters
    ----------

    fontFamily : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QFontEngine::convertToPostscriptFontFamilyName(const
    #      QByteArray &fontFamily)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN11QFontEngine33convertToPostscriptFontFamilyNameERK10QByt'
        'eArray',
        CuteMixin._valueOf(fontFamily),
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @staticmethod
  def disableEmojiSegmenter() -> bool:
    """
    Calls Qt's 'bool QFontEngine::disableEmojiSegmenter()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontengine.html#disableEmojiSegmenter
    """
    #  bool QFontEngine::disableEmojiSegmenter()
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN11QFontEngine21disableEmojiSegmenterEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFontEngine'

  #  A C++ QFontEngine Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QFontEngine'

  #  The functions Qt calls itself that QFontEngine is the first to declare
  #  and that cannot be handed to Python yet, each as Qt declares it. A class
  #  of a program that writes one of them anew is refused, since Qt would
  #  never call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'getSfntTableData': (
          'bool QFontEngine::getSfntTableData(uint, uchar *, uint *) const',
      ),
  }

  #  The functions Qt calls itself that QFontEngine is the first to declare.
  #  A class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'properties': (
          ('_ZNK11QFontEngine10propertiesEv',
           ('address', 'value', 'QtGui:QFontEngine.Properties'),
           ()),
      ),
      'getUnscaledGlyph': (
          ('_ZN11QFontEngine16getUnscaledGlyphEjP12QPainterPathP15glyph_met'
           'rics_t',
           ('nothing', 'nothing', ''),
           (
               ('unsigned int', 'number', ''),
               ('address', 'address', 'QtGui:QPainterPath'),
               ('address', 'address', 'QtGui:glyph_metrics_t'),
           )),
      ),
      'faceId': (
          ('_ZNK11QFontEngine6faceIdEv',
           ('address', 'value', 'QtGui:QFontEngine.FaceId'),
           ()),
      ),
      'synthesized': (
          ('_ZNK11QFontEngine11synthesizedEv',
           ('int', 'number', ''),
           ()),
      ),
      'supportsHorizontalSubPixelPositions': (
          ('_ZNK11QFontEngine35supportsHorizontalSubPixelPositionsEv',
           ('bool', 'number', ''),
           ()),
      ),
      'supportsVerticalSubPixelPositions': (
          ('_ZNK11QFontEngine33supportsVerticalSubPixelPositionsEv',
           ('bool', 'number', ''),
           ()),
      ),
      'subPixelPositionFor': (
          ('_ZNK11QFontEngine19subPixelPositionForERK11QFixedPoint',
           ('address', 'value', 'QtGui:QFixedPoint'),
           (
               ('address', 'value', 'QtGui:QFixedPoint'),
           )),
      ),
      'emSquareSize': (
          ('_ZNK11QFontEngine12emSquareSizeEv',
           ('address', 'value', 'QtGui:QFixed'),
           ()),
      ),
      'glyphIndex': (
          ('_ZNK11QFontEngine10glyphIndexEj',
           ('unsigned int', 'number', ''),
           (
               ('unsigned int', 'number', ''),
           )),
      ),
      'stringToCMap': (
          ('_ZNK11QFontEngine12stringToCMapEPK5QChariP12QGlyphLayoutPi6QFla'
           'gsINS_10ShaperFlagEE',
           ('int', 'number', ''),
           (
               ('address', 'address', 'QtCore:QChar'),
               ('int', 'number', ''),
               ('address', 'address', 'QtGui:QGlyphLayout'),
               ('address', 'number given back', 'int'),
               ('int', 'flags', 'QtGui:QFontEngine.ShaperFlag'),
           )),
      ),
      'recalcAdvances': (
          ('_ZNK11QFontEngine14recalcAdvancesEP12QGlyphLayout6QFlagsINS_10S'
           'haperFlagEE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QGlyphLayout'),
               ('int', 'flags', 'QtGui:QFontEngine.ShaperFlag'),
           )),
      ),
      'doKerning': (
          ('_ZNK11QFontEngine9doKerningEP12QGlyphLayout6QFlagsINS_10ShaperF'
           'lagEE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QGlyphLayout'),
               ('int', 'flags', 'QtGui:QFontEngine.ShaperFlag'),
           )),
      ),
      'addGlyphsToPath': (
          ('_ZN11QFontEngine15addGlyphsToPathEPjP11QFixedPointiP12QPainterP'
           'ath6QFlagsIN9QTextItem10RenderFlagEE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'number given back', 'unsigned int'),
               ('address', 'address', 'QtGui:QFixedPoint'),
               ('int', 'number', ''),
               ('address', 'address', 'QtGui:QPainterPath'),
               ('int', 'flags', 'QtGui:QTextItem.RenderFlag'),
           )),
      ),
      'addOutlineToPath': (
          ('_ZN11QFontEngine16addOutlineToPathEddRK12QGlyphLayoutP12QPainte'
           'rPath6QFlagsIN9QTextItem10RenderFlagEE',
           ('nothing', 'nothing', ''),
           (
               ('double', 'number', ''),
               ('double', 'number', ''),
               ('address', 'value', 'QtGui:QGlyphLayout'),
               ('address', 'address', 'QtGui:QPainterPath'),
               ('int', 'flags', 'QtGui:QTextItem.RenderFlag'),
           )),
      ),
      'alphaMapForGlyph': (
          ('_ZN11QFontEngine16alphaMapForGlyphEj',
           ('address', 'value', 'QtGui:QImage'),
           (
               ('unsigned int', 'number', ''),
           )),
          ('_ZN11QFontEngine16alphaMapForGlyphEjRK11QFixedPoint',
           ('address', 'value', 'QtGui:QImage'),
           (
               ('unsigned int', 'number', ''),
               ('address', 'value', 'QtGui:QFixedPoint'),
           )),
          ('_ZN11QFontEngine16alphaMapForGlyphEjRK10QTransform',
           ('address', 'value', 'QtGui:QImage'),
           (
               ('unsigned int', 'number', ''),
               ('address', 'value', 'QtGui:QTransform'),
           )),
          ('_ZN11QFontEngine16alphaMapForGlyphEjRK11QFixedPointRK10QTransfo'
           'rm',
           ('address', 'value', 'QtGui:QImage'),
           (
               ('unsigned int', 'number', ''),
               ('address', 'value', 'QtGui:QFixedPoint'),
               ('address', 'value', 'QtGui:QTransform'),
           )),
      ),
      'alphaRGBMapForGlyph': (
          ('_ZN11QFontEngine19alphaRGBMapForGlyphEjRK11QFixedPointRK10QTran'
           'sform',
           ('address', 'value', 'QtGui:QImage'),
           (
               ('unsigned int', 'number', ''),
               ('address', 'value', 'QtGui:QFixedPoint'),
               ('address', 'value', 'QtGui:QTransform'),
           )),
      ),
      'bitmapForGlyph': (
          ('_ZN11QFontEngine14bitmapForGlyphEjRK11QFixedPointRK10QTransform'
           'RK6QColor',
           ('address', 'value', 'QtGui:QImage'),
           (
               ('unsigned int', 'number', ''),
               ('address', 'value', 'QtGui:QFixedPoint'),
               ('address', 'value', 'QtGui:QTransform'),
               ('address', 'value', 'QtGui:QColor'),
           )),
      ),
      'glyphData': (
          ('_ZN11QFontEngine9glyphDataEjRK11QFixedPointNS_11GlyphFormatERK1'
           '0QTransform',
           ('address', 'address', 'QtGui:QFontEngine.Glyph'),
           (
               ('unsigned int', 'number', ''),
               ('address', 'value', 'QtGui:QFixedPoint'),
               ('int', 'enum', 'QtGui:QFontEngine.GlyphFormat'),
               ('address', 'value', 'QtGui:QTransform'),
           )),
      ),
      'hasInternalCaching': (
          ('_ZNK11QFontEngine18hasInternalCachingEv',
           ('bool', 'number', ''),
           ()),
      ),
      'alphaMapBoundingBox': (
          ('_ZN11QFontEngine19alphaMapBoundingBoxEjRK11QFixedPointRK10QTran'
           'sformNS_11GlyphFormatE',
           ('address', 'value', 'QtGui:glyph_metrics_t'),
           (
               ('unsigned int', 'number', ''),
               ('address', 'value', 'QtGui:QFixedPoint'),
               ('address', 'value', 'QtGui:QTransform'),
               ('int', 'enum', 'QtGui:QFontEngine.GlyphFormat'),
           )),
      ),
      'removeGlyphFromCache': (
          ('_ZN11QFontEngine20removeGlyphFromCacheEj',
           ('nothing', 'nothing', ''),
           (
               ('unsigned int', 'number', ''),
           )),
      ),
      'boundingBox': (
          ('_ZN11QFontEngine11boundingBoxERK12QGlyphLayout',
           ('address', 'value', 'QtGui:glyph_metrics_t'),
           (
               ('address', 'value', 'QtGui:QGlyphLayout'),
           )),
          ('_ZN11QFontEngine11boundingBoxEj',
           ('address', 'value', 'QtGui:glyph_metrics_t'),
           (
               ('unsigned int', 'number', ''),
           )),
          ('_ZN11QFontEngine11boundingBoxEjRK10QTransform',
           ('address', 'value', 'QtGui:glyph_metrics_t'),
           (
               ('unsigned int', 'number', ''),
               ('address', 'value', 'QtGui:QTransform'),
           )),
      ),
      'ascent': (
          ('_ZNK11QFontEngine6ascentEv',
           ('address', 'value', 'QtGui:QFixed'),
           ()),
      ),
      'capHeight': (
          ('_ZNK11QFontEngine9capHeightEv',
           ('address', 'value', 'QtGui:QFixed'),
           ()),
      ),
      'descent': (
          ('_ZNK11QFontEngine7descentEv',
           ('address', 'value', 'QtGui:QFixed'),
           ()),
      ),
      'leading': (
          ('_ZNK11QFontEngine7leadingEv',
           ('address', 'value', 'QtGui:QFixed'),
           ()),
      ),
      'xHeight': (
          ('_ZNK11QFontEngine7xHeightEv',
           ('address', 'value', 'QtGui:QFixed'),
           ()),
      ),
      'averageCharWidth': (
          ('_ZNK11QFontEngine16averageCharWidthEv',
           ('address', 'value', 'QtGui:QFixed'),
           ()),
      ),
      'lineThickness': (
          ('_ZNK11QFontEngine13lineThicknessEv',
           ('address', 'value', 'QtGui:QFixed'),
           ()),
      ),
      'underlinePosition': (
          ('_ZNK11QFontEngine17underlinePositionEv',
           ('address', 'value', 'QtGui:QFixed'),
           ()),
      ),
      'maxCharWidth': (
          ('_ZNK11QFontEngine12maxCharWidthEv',
           ('double', 'number', ''),
           ()),
      ),
      'minLeftBearing': (
          ('_ZNK11QFontEngine14minLeftBearingEv',
           ('double', 'number', ''),
           ()),
      ),
      'minRightBearing': (
          ('_ZNK11QFontEngine15minRightBearingEv',
           ('double', 'number', ''),
           ()),
      ),
      'getGlyphBearings': (
          ('_ZN11QFontEngine16getGlyphBearingsEjPdS0_',
           ('nothing', 'nothing', ''),
           (
               ('unsigned int', 'number', ''),
               ('address', 'number given back', 'double'),
               ('address', 'number given back', 'double'),
           )),
      ),
      'canRender': (
          ('_ZNK11QFontEngine9canRenderEPK5QChari',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtCore:QChar'),
               ('int', 'number', ''),
           )),
      ),
      'supportsTransformation': (
          ('_ZNK11QFontEngine22supportsTransformationERK10QTransform',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtGui:QTransform'),
           )),
      ),
      'glyphCount': (
          ('_ZNK11QFontEngine10glyphCountEv',
           ('int', 'number', ''),
           ()),
      ),
      'glyphMargin': (
          ('_ZN11QFontEngine11glyphMarginENS_11GlyphFormatE',
           ('int', 'number', ''),
           (
               ('int', 'enum', 'QtGui:QFontEngine.GlyphFormat'),
           )),
      ),
      'cloneWithSize': (
          ('_ZNK11QFontEngine13cloneWithSizeEd',
           ('address', 'address', 'QtGui:QFontEngine'),
           (
               ('double', 'number', ''),
           )),
      ),
      'handle': (
          ('_ZNK11QFontEngine6handleEv',
           ('address', 'memory', ''),
           ()),
      ),
      'variableAxes': (
          ('_ZNK11QFontEngine12variableAxesEv',
           ('address', 'list', 'QList|QtGui:QFontVariableAxis'),
           ()),
      ),
      'glyphName': (
          ('_ZNK11QFontEngine9glyphNameEj',
           ('address', 'text', ''),
           (
               ('unsigned int', 'number', ''),
           )),
      ),
      'findGlyph': (
          ('_ZNK11QFontEngine9findGlyphE13QLatin1String',
           ('unsigned int', 'number', ''),
           (
               ('address', 'value', 'QtCore:QLatin1String'),
           )),
      ),
      'getPointInOutline': (
          ('_ZN11QFontEngine17getPointInOutlineEjijP6QFixedS1_Pj',
           ('int', 'number', ''),
           (
               ('unsigned int', 'number', ''),
               ('int', 'number', ''),
               ('unsigned int', 'number', ''),
               ('address', 'address', 'QtGui:QFixed'),
               ('address', 'address', 'QtGui:QFixed'),
               ('address', 'number given back', 'unsigned int'),
           )),
      ),
      'hasUnreliableGlyphOutline': (
          ('_ZNK11QFontEngine25hasUnreliableGlyphOutlineEv',
           ('bool', 'number', ''),
           ()),
      ),
      'expectsGammaCorrectedBlending': (
          ('_ZNK11QFontEngine29expectsGammaCorrectedBlendingENS_11GlyphForm'
           'atE',
           ('bool', 'number', ''),
           (
               ('int', 'enum', 'QtGui:QFontEngine.GlyphFormat'),
           )),
      ),
      'setDefaultHintStyle': (
          ('_ZN11QFontEngine19setDefaultHintStyleENS_9HintStyleE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum', 'QtGui:QFontEngine.HintStyle'),
           )),
      ),
      'initializeHeightMetrics': (
          ('_ZNK11QFontEngine23initializeHeightMetricsEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QFontEngine, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_type = Field()
  ref = Field()
  fontDef = Field()
  cache_cost = Field()
  fsType = Field()
  symbol = Field()
  isSmoothlyScalable = Field()
  kerning_pairs = Field()
  glyphFormat = Field()
  m_subPixelPositionCount = Field()
  m_ascent = Field()
  m_descent = Field()
  m_leading = Field()
  m_heightMetricsQueried = Field()
  m_minLeftBearing = Field()
  m_minRightBearing = Field()
  m_hasHinting = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_type.GET
  def _getM_type(self) -> Type:
    """
    Reads Qt's data member 'QFontEngine::Type QFontEngine::m_type'.
    """
    #  reads the data member const Type QFontEngine::m_type
    return QFontEngine.Type(self.uglySide.call(
        'ritual_get_11QFontEngine6m_type',
    ))

  @ref.GET
  def _getRef(self) -> QAtomicInt:
    """
    Reads Qt's data member 'QAtomicInt QFontEngine::ref' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QFontEngine. It keeps this object alive while it is held.
    """
    #  reads the data member QAtomicInt QFontEngine::ref
    address = self.uglySide.call('ritual_get_11QFontEngine3ref')
    from ..QtCore import QAtomicInt
    return QAtomicInt._cuteInside(address, self)

  @fontDef.GET
  def _getFontDef(self) -> QFontDef:
    """
    Reads Qt's data member 'QFontDef QFontEngine::fontDef' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QFontEngine. It keeps this object alive while it is held.
    """
    #  reads the data member QFontDef QFontEngine::fontDef
    address = self.uglySide.call('ritual_get_11QFontEngine7fontDef')
    from . import QFontDef
    return QFontDef._cuteInside(address, self)

  @cache_cost.GET
  def _getCache_cost(self) -> int:
    """
    Reads Qt's data member 'uint QFontEngine::cache_cost'.
    """
    #  reads the data member uint QFontEngine::cache_cost
    return self.uglySide.call('ritual_get_11QFontEngine10cache_cost')

  @fsType.GET
  def _getFsType(self) -> int:
    """
    Reads Qt's data member 'uint QFontEngine::fsType'.
    """
    #  reads the data member uint QFontEngine::fsType
    return self.uglySide.call('ritual_get_11QFontEngine6fsType')

  @symbol.GET
  def _getSymbol(self) -> bool:
    """
    Reads Qt's data member 'bool QFontEngine::symbol'.
    """
    #  reads the data member bool QFontEngine::symbol
    return self.uglySide.call('ritual_get_11QFontEngine6symbol')

  @isSmoothlyScalable.GET
  def _getIsSmoothlyScalable(self) -> bool:
    """
    Reads Qt's data member 'bool QFontEngine::isSmoothlyScalable'.
    """
    #  reads the data member bool QFontEngine::isSmoothlyScalable
    return self.uglySide.call('ritual_get_11QFontEngine18isSmoothlyScalable')

  @kerning_pairs.GET
  def _getKerning_pairs(self) -> QList[KernPair]:
    """
    Reads Qt's data member 'QList<QFontEngine::KernPair>
    QFontEngine::kerning_pairs' in place: what it gives stands for the member
    itself, and a change made through it changes this QFontEngine. It keeps
    this object alive while it is held.
    """
    #  reads the data member QList<KernPair> QFontEngine::kerning_pairs
    address = self.uglySide.call('ritual_get_11QFontEngine13kerning_pairs')
    return QList[QFontEngine.KernPair]._cuteInside(address, self)

  @glyphFormat.GET
  def _getGlyphFormat(self) -> GlyphFormat:
    """
    Reads Qt's data member 'QFontEngine::GlyphFormat
    QFontEngine::glyphFormat'.
    """
    #  reads the data member GlyphFormat QFontEngine::glyphFormat
    return QFontEngine.GlyphFormat(self.uglySide.call(
        'ritual_get_11QFontEngine11glyphFormat',
    ))

  @m_subPixelPositionCount.GET
  def _getM_subPixelPositionCount(self) -> int:
    """
    Reads Qt's data member 'int QFontEngine::m_subPixelPositionCount'.
    """
    #  reads the data member int QFontEngine::m_subPixelPositionCount
    return self.uglySide.call(
        'ritual_get_11QFontEngine23m_subPixelPositionCount',
    )

  @m_ascent.GET
  def _getM_ascent(self) -> QFixed:
    """
    Reads Qt's data member 'QFixed QFontEngine::m_ascent' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QFontEngine. It keeps this object alive while it is held.
    """
    #  reads the data member QFixed QFontEngine::m_ascent
    address = self.uglySide.call('ritual_get_11QFontEngine8m_ascent')
    from . import QFixed
    return QFixed._cuteInside(address, self)

  @m_descent.GET
  def _getM_descent(self) -> QFixed:
    """
    Reads Qt's data member 'QFixed QFontEngine::m_descent' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QFontEngine. It keeps this object alive while it is held.
    """
    #  reads the data member QFixed QFontEngine::m_descent
    address = self.uglySide.call('ritual_get_11QFontEngine9m_descent')
    from . import QFixed
    return QFixed._cuteInside(address, self)

  @m_leading.GET
  def _getM_leading(self) -> QFixed:
    """
    Reads Qt's data member 'QFixed QFontEngine::m_leading' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QFontEngine. It keeps this object alive while it is held.
    """
    #  reads the data member QFixed QFontEngine::m_leading
    address = self.uglySide.call('ritual_get_11QFontEngine9m_leading')
    from . import QFixed
    return QFixed._cuteInside(address, self)

  @m_heightMetricsQueried.GET
  def _getM_heightMetricsQueried(self) -> bool:
    """
    Reads Qt's data member 'bool QFontEngine::m_heightMetricsQueried'.
    """
    #  reads the data member bool QFontEngine::m_heightMetricsQueried
    return self.uglySide.call(
        'ritual_get_11QFontEngine22m_heightMetricsQueried',
    )

  @m_minLeftBearing.GET
  def _getM_minLeftBearing(self) -> float:
    """
    Reads Qt's data member 'qreal QFontEngine::m_minLeftBearing'.
    """
    #  reads the data member qreal QFontEngine::m_minLeftBearing
    return self.uglySide.call('ritual_get_11QFontEngine16m_minLeftBearing')

  @m_minRightBearing.GET
  def _getM_minRightBearing(self) -> float:
    """
    Reads Qt's data member 'qreal QFontEngine::m_minRightBearing'.
    """
    #  reads the data member qreal QFontEngine::m_minRightBearing
    return self.uglySide.call('ritual_get_11QFontEngine17m_minRightBearing')

  @m_hasHinting.GET
  def _getM_hasHinting(self) -> int:
    """
    Reads Qt's data member 'int QFontEngine::m_hasHinting'.
    """
    #  reads the data member int QFontEngine::m_hasHinting
    return self.uglySide.call('ritual_get_11QFontEngine12m_hasHinting')

  def type(self) -> Type:
    """
    Calls Qt's 'Type QFontEngine::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#type

    Returns
    -------

    Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Type(number)' gives.
    """
    #  Type QFontEngine::type() const
    return QFontEngine.Type(self.uglySide.call(
        'ritual_ZNK11QFontEngine4typeEv',
    ))

  def properties(self) -> Properties:
    """
    Calls Qt's 'Properties QFontEngine::properties() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#properties

    Returns
    -------

    Properties
      A new cute QFontEngine::Properties around the copy Qt gave back. Python
      owns it.
    """
    #  Properties QFontEngine::properties() const
    ritual = 'ritual_ZNK11QFontEngine10propertiesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QFontEngine10propertiesEv'
    address = self.uglySide.call(ritual)
    return QFontEngine.Properties._cuteOwning(address)

  @overload(int)
  def getSfntTable(self, tag: int) -> QByteArray:
    """
    Calls Qt's 'QByteArray QFontEngine::getSfntTable(uint tag) const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#getSfntTable

    Parameters
    ----------

    tag : int
      Passed on as it is.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QFontEngine::getSfntTable(uint tag) const
    address = self.uglySide.call(
        'ritual_ZNK11QFontEngine12getSfntTableEj', tag,
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(int)
  def getSfntTableData(self, tag: int) -> Tuple[bool, int, int]:
    """
    Calls Qt's 'bool QFontEngine::getSfntTableData(uint tag, uchar *buffer,
    uint *length) const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#getSfntTableData

    Parameters
    ----------

    tag : int
      Passed on as it is.

    Returns
    -------

    Tuple[bool, int, int]
      What Qt gave back. Then what Qt left in 'buffer' and 'length'.
    """
    #  bool QFontEngine::getSfntTableData(uint tag, uchar *buffer, uint
    #      *length) const
    buffer = ctypes.c_ubyte()
    length = ctypes.c_uint()
    given = self.uglySide.call(
        'ritual_ZNK11QFontEngine16getSfntTableDataEjPhPj',
        tag, ctypes.addressof(buffer), ctypes.addressof(length),
    )
    return given, buffer.value, length.value

  def faceId(self) -> FaceId:
    """
    Calls Qt's 'FaceId QFontEngine::faceId() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#faceId

    Returns
    -------

    FaceId
      A new cute QFontEngine::FaceId around the copy Qt gave back. Python
      owns it.
    """
    #  FaceId QFontEngine::faceId() const
    ritual = 'ritual_ZNK11QFontEngine6faceIdEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QFontEngine6faceIdEv'
    address = self.uglySide.call(ritual)
    return QFontEngine.FaceId._cuteOwning(address)

  def synthesized(self) -> int:
    """
    Calls Qt's 'int QFontEngine::synthesized() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#synthesized
    """
    #  int QFontEngine::synthesized() const
    ritual = 'ritual_ZNK11QFontEngine11synthesizedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QFontEngine11synthesizedEv'
    return self.uglySide.call(ritual)

  def supportsSubPixelPositions(self) -> bool:
    """
    Calls Qt's 'bool QFontEngine::supportsSubPixelPositions() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontengine.html#supportsSubPixelPositions
    """
    #  bool QFontEngine::supportsSubPixelPositions() const
    return self.uglySide.call(
        'ritual_ZNK11QFontEngine25supportsSubPixelPositionsEv',
    )

  def supportsHorizontalSubPixelPositions(self) -> bool:
    """
    Calls Qt's 'bool QFontEngine::supportsHorizontalSubPixelPositions()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontengine.html
    """
    #  bool QFontEngine::supportsHorizontalSubPixelPositions() const
    ritual = 'ritual_ZNK11QFontEngine35supportsHorizontalSubPixelPositionsEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK11QFontEngine35supportsHorizontalSubPixelPositions'
          'Ev')
    return self.uglySide.call(ritual)

  def supportsVerticalSubPixelPositions(self) -> bool:
    """
    Calls Qt's 'bool QFontEngine::supportsVerticalSubPixelPositions() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontengine.html#supportsVerticalSubPixelPositions
    """
    #  bool QFontEngine::supportsVerticalSubPixelPositions() const
    ritual = 'ritual_ZNK11QFontEngine33supportsVerticalSubPixelPositionsEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK11QFontEngine33supportsVerticalSubPixelPositionsEv')
    return self.uglySide.call(ritual)

  @overload(QFixedPoint)
  def subPixelPositionFor(self, position: QFixedPoint) -> QFixedPoint:
    """
    Calls Qt's 'QFixedPoint QFontEngine::subPixelPositionFor(const
    QFixedPoint &position) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontengine.html#subPixelPositionFor

    Parameters
    ----------

    position : QFixedPoint
      Passed on as a value: Qt reads the C++ QFixedPoint, which stays
      Python's own.

    Returns
    -------

    QFixedPoint
      A new cute QFixedPoint around the copy Qt gave back. Python owns it.
    """
    #  QFixedPoint QFontEngine::subPixelPositionFor(const QFixedPoint
    #      &position) const
    ritual = 'ritual_ZNK11QFontEngine19subPixelPositionForERK11QFixedPoint'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK11QFontEngine19subPixelPositionForERK11QFixedPoint')
    address = self.uglySide.call(ritual, self._valueOf(position))
    from . import QFixedPoint
    return QFixedPoint._cuteOwning(address)

  @overload(QFixed)
  def subPixelPositionForX(self, x: QFixed) -> QFixed:
    """
    Calls Qt's 'QFixed QFontEngine::subPixelPositionForX(QFixed x) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontengine.html#subPixelPositionForX

    Parameters
    ----------

    x : QFixed
      Passed on as a value: Qt reads the C++ QFixed, which stays Python's
      own.

    Returns
    -------

    QFixed
      A new cute QFixed around the copy Qt gave back. Python owns it.
    """
    #  QFixed QFontEngine::subPixelPositionForX(QFixed x) const
    address = self.uglySide.call(
        'ritual_ZNK11QFontEngine20subPixelPositionForXE6QFixed',
        self._valueOf(x),
    )
    from . import QFixed
    return QFixed._cuteOwning(address)

  def preferTypoLineMetrics(self) -> bool:
    """
    Calls Qt's 'bool QFontEngine::preferTypoLineMetrics() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontengine.html#preferTypoLineMetrics
    """
    #  bool QFontEngine::preferTypoLineMetrics() const
    return self.uglySide.call(
        'ritual_ZNK11QFontEngine21preferTypoLineMetricsEv',
    )

  def isColorFont(self) -> bool:
    """
    Calls Qt's 'bool QFontEngine::isColorFont() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#isColorFont
    """
    #  bool QFontEngine::isColorFont() const
    return self.uglySide.call('ritual_ZNK11QFontEngine11isColorFontEv')

  def emSquareSize(self) -> QFixed:
    """
    Calls Qt's 'QFixed QFontEngine::emSquareSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#emSquareSize

    Returns
    -------

    QFixed
      A new cute QFixed around the copy Qt gave back. Python owns it.
    """
    #  QFixed QFontEngine::emSquareSize() const
    ritual = 'ritual_ZNK11QFontEngine12emSquareSizeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QFontEngine12emSquareSizeEv'
    address = self.uglySide.call(ritual)
    from . import QFixed
    return QFixed._cuteOwning(address)

  @overload(int)
  @abstract
  def glyphIndex(self, ucs4: int) -> int:
    """
    Qt's 'glyph_t QFontEngine::glyphIndex(uint ucs4) const', an abstract
    method: a class built on QFontEngine writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#glyphIndex

    Parameters
    ----------

    ucs4 : int
      Passed on as it is.
    """

  @overload(QChar, int, QGlyphLayout, ShaperFlags)
  @overload(QChar, int, NoneType, ShaperFlags)
  @overload(NoneType, int, QGlyphLayout, ShaperFlags)
  @overload(NoneType, int, NoneType, ShaperFlags)
  def stringToCMap(
      self,
      str: Optional[QChar],
      len: int,
      glyphs: Optional[QGlyphLayout],
      flags: ShaperFlags,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'int QFontEngine::stringToCMap(const QChar *str, int len,
    QGlyphLayout *glyphs, int *nglyphs, ShaperFlags flags) const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#stringToCMap

    In Qt it is an abstract method: a class built on QFontEngine writes it,
    and Qt calls what it wrote, in the shape of this function. It is no
    worktoy '@abstract': 'QFontEngineBox' and 'QFontEngineMulti', built on
    QFontEngine, write it anew taking other signatures, or none, which that
    would leave abstract. So a class of a program leaving it unwritten is
    made, and its C++ object answers Qt with what the type of the answer is
    made of from nothing.

    Parameters
    ----------

    str : Optional[QChar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    len : int
      Passed on as it is.

    glyphs : Optional[QGlyphLayout]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    flags : ShaperFlags
      Passed on as its number.

    Returns
    -------

    Tuple[int, int]
      What Qt gave back. Then what Qt left in 'nglyphs'.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QFontEngine, as
      'super().stringToCMap(str, len, glyphs, flags)': Qt has no
      'stringToCMap' of its own to run.
    """
    #  int QFontEngine::stringToCMap(const QChar *str, int len, QGlyphLayout
    #      *glyphs, int *nglyphs, ShaperFlags flags) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QFontEngine has no 'stringToCMap' of its own: it
      is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    nglyphs = ctypes.c_int()
    given = self.uglySide.call(
        'ritual_ZNK11QFontEngine12stringToCMapEPK5QChariP12QGlyphLayoutPi6Q'
        'FlagsINS_10ShaperFlagEE',
        self._addressOf(str), len, self._addressOf(glyphs, 'QGlyphLayout'),
        ctypes.addressof(nglyphs), flags.value,
    )
    return given, nglyphs.value

  @overload(QTransform)
  def effectivePixelSizeSquared(self, transform: QTransform) -> float:
    """
    Calls Qt's 'qreal QFontEngine::effectivePixelSizeSquared(const QTransform
    &transform) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontengine.html#effectivePixelSizeSquared

    Parameters
    ----------

    transform : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.
    """
    #  qreal QFontEngine::effectivePixelSizeSquared(const QTransform
    #      &transform) const
    return self.uglySide.call(
        'ritual_ZNK11QFontEngine25effectivePixelSizeSquaredERK10QTransform',
        self._valueOf(transform),
    )

  def hasInternalCaching(self) -> bool:
    """
    Calls Qt's 'bool QFontEngine::hasInternalCaching() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontengine.html#hasInternalCaching
    """
    #  bool QFontEngine::hasInternalCaching() const
    ritual = 'ritual_ZNK11QFontEngine18hasInternalCachingEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QFontEngine18hasInternalCachingEv'
    return self.uglySide.call(ritual)

  def ascent(self) -> QFixed:
    """
    Calls Qt's 'QFixed QFontEngine::ascent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#ascent

    Returns
    -------

    QFixed
      A new cute QFixed around the copy Qt gave back. Python owns it.
    """
    #  QFixed QFontEngine::ascent() const
    ritual = 'ritual_ZNK11QFontEngine6ascentEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QFontEngine6ascentEv'
    address = self.uglySide.call(ritual)
    from . import QFixed
    return QFixed._cuteOwning(address)

  @abstract
  def capHeight(self) -> QFixed:
    """
    Qt's 'QFixed QFontEngine::capHeight() const', an abstract method: a class
    built on QFontEngine writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#capHeight

    Returns
    -------

    QFixed
      A new cute QFixed around the copy Qt gave back. Python owns it.
    """

  def descent(self) -> QFixed:
    """
    Calls Qt's 'QFixed QFontEngine::descent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#descent

    Returns
    -------

    QFixed
      A new cute QFixed around the copy Qt gave back. Python owns it.
    """
    #  QFixed QFontEngine::descent() const
    ritual = 'ritual_ZNK11QFontEngine7descentEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QFontEngine7descentEv'
    address = self.uglySide.call(ritual)
    from . import QFixed
    return QFixed._cuteOwning(address)

  def leading(self) -> QFixed:
    """
    Calls Qt's 'QFixed QFontEngine::leading() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#leading

    Returns
    -------

    QFixed
      A new cute QFixed around the copy Qt gave back. Python owns it.
    """
    #  QFixed QFontEngine::leading() const
    ritual = 'ritual_ZNK11QFontEngine7leadingEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QFontEngine7leadingEv'
    address = self.uglySide.call(ritual)
    from . import QFixed
    return QFixed._cuteOwning(address)

  def xHeight(self) -> QFixed:
    """
    Calls Qt's 'QFixed QFontEngine::xHeight() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#xHeight

    Returns
    -------

    QFixed
      A new cute QFixed around the copy Qt gave back. Python owns it.
    """
    #  QFixed QFontEngine::xHeight() const
    ritual = 'ritual_ZNK11QFontEngine7xHeightEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QFontEngine7xHeightEv'
    address = self.uglySide.call(ritual)
    from . import QFixed
    return QFixed._cuteOwning(address)

  def averageCharWidth(self) -> QFixed:
    """
    Calls Qt's 'QFixed QFontEngine::averageCharWidth() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#averageCharWidth

    Returns
    -------

    QFixed
      A new cute QFixed around the copy Qt gave back. Python owns it.
    """
    #  QFixed QFontEngine::averageCharWidth() const
    ritual = 'ritual_ZNK11QFontEngine16averageCharWidthEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QFontEngine16averageCharWidthEv'
    address = self.uglySide.call(ritual)
    from . import QFixed
    return QFixed._cuteOwning(address)

  def lineThickness(self) -> QFixed:
    """
    Calls Qt's 'QFixed QFontEngine::lineThickness() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#lineThickness

    Returns
    -------

    QFixed
      A new cute QFixed around the copy Qt gave back. Python owns it.
    """
    #  QFixed QFontEngine::lineThickness() const
    ritual = 'ritual_ZNK11QFontEngine13lineThicknessEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QFontEngine13lineThicknessEv'
    address = self.uglySide.call(ritual)
    from . import QFixed
    return QFixed._cuteOwning(address)

  def underlinePosition(self) -> QFixed:
    """
    Calls Qt's 'QFixed QFontEngine::underlinePosition() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#underlinePosition

    Returns
    -------

    QFixed
      A new cute QFixed around the copy Qt gave back. Python owns it.
    """
    #  QFixed QFontEngine::underlinePosition() const
    ritual = 'ritual_ZNK11QFontEngine17underlinePositionEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QFontEngine17underlinePositionEv'
    address = self.uglySide.call(ritual)
    from . import QFixed
    return QFixed._cuteOwning(address)

  @abstract
  def maxCharWidth(self) -> float:
    """
    Qt's 'qreal QFontEngine::maxCharWidth() const', an abstract method: a
    class built on QFontEngine writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#maxCharWidth
    """

  def minLeftBearing(self) -> float:
    """
    Calls Qt's 'qreal QFontEngine::minLeftBearing() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#minLeftBearing
    """
    #  qreal QFontEngine::minLeftBearing() const
    ritual = 'ritual_ZNK11QFontEngine14minLeftBearingEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QFontEngine14minLeftBearingEv'
    return self.uglySide.call(ritual)

  def minRightBearing(self) -> float:
    """
    Calls Qt's 'qreal QFontEngine::minRightBearing() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#minRightBearing
    """
    #  qreal QFontEngine::minRightBearing() const
    ritual = 'ritual_ZNK11QFontEngine15minRightBearingEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QFontEngine15minRightBearingEv'
    return self.uglySide.call(ritual)

  @overload(int)
  def canRender(self, ucs4: int) -> bool:
    """
    Calls Qt's 'bool QFontEngine::canRender(uint ucs4) const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#canRender

    Parameters
    ----------

    ucs4 : int
      Passed on as it is.
    """
    #  bool QFontEngine::canRender(uint ucs4) const
    return self.uglySide.call('ritual_ZNK11QFontEngine9canRenderEj', ucs4)

  @overload(QChar, int)
  @overload(NoneType, int)
  def canRender(self, str: Optional[QChar], len: int) -> bool:
    """
    Calls Qt's 'bool QFontEngine::canRender(const QChar *str, int len)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#canRender

    Parameters
    ----------

    str : Optional[QChar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    len : int
      Passed on as it is.
    """
    #  bool QFontEngine::canRender(const QChar *str, int len) const
    ritual = 'ritual_ZNK11QFontEngine9canRenderEPK5QChari'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QFontEngine9canRenderEPK5QChari'
    return self.uglySide.call(ritual, self._addressOf(str), len)

  @overload(QTransform)
  def supportsTransformation(self, transform: QTransform) -> bool:
    """
    Calls Qt's 'bool QFontEngine::supportsTransformation(const QTransform
    &transform) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontengine.html#supportsTransformation

    Parameters
    ----------

    transform : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.
    """
    #  bool QFontEngine::supportsTransformation(const QTransform &transform)
    #      const
    ritual = 'ritual_ZNK11QFontEngine22supportsTransformationERK10QTransform'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK11QFontEngine22supportsTransformationERK10QTransfo'
          'rm')
    return self.uglySide.call(ritual, self._valueOf(transform))

  def glyphCount(self) -> int:
    """
    Calls Qt's 'int QFontEngine::glyphCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#glyphCount
    """
    #  int QFontEngine::glyphCount() const
    ritual = 'ritual_ZNK11QFontEngine10glyphCountEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QFontEngine10glyphCountEv'
    return self.uglySide.call(ritual)

  def hasHinting(self) -> bool:
    """
    Calls Qt's 'bool QFontEngine::hasHinting() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#hasHinting
    """
    #  bool QFontEngine::hasHinting() const
    return self.uglySide.call('ritual_ZNK11QFontEngine10hasHintingEv')

  @overload(float)
  def cloneWithSize(self, pixelSize: float) -> Optional[QFontEngine]:
    """
    Calls Qt's 'QFontEngine *QFontEngine::cloneWithSize(qreal a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#cloneWithSize

    Parameters
    ----------

    pixelSize : float
      Passed on as it is.

    Returns
    -------

    Optional[QFontEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QFontEngine *QFontEngine::cloneWithSize(qreal a0) const
    ritual = 'ritual_ZNK11QFontEngine13cloneWithSizeEd'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QFontEngine13cloneWithSizeEd'
    address = self.uglySide.call(ritual, pixelSize)
    return QFontEngine._cuteAt(address)

  def handle(self) -> Optional[int]:
    """
    Calls Qt's 'Qt::HANDLE QFontEngine::handle() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#handle

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'Qt::HANDLE', as a number; None when Qt
      gave back no address.
    """
    #  Qt::HANDLE QFontEngine::handle() const
    ritual = 'ritual_ZNK11QFontEngine6handleEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QFontEngine6handleEv'
    return self.uglySide.call(ritual)

  def variableAxes(self) -> QList[QFontVariableAxis]:
    """
    Calls Qt's 'QList<QFontVariableAxis> QFontEngine::variableAxes() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#variableAxes

    Returns
    -------

    QList[QFontVariableAxis]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QFontVariableAxis> QFontEngine::variableAxes() const
    ritual = 'ritual_ZNK11QFontEngine12variableAxesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QFontEngine12variableAxesEv'
    address = self.uglySide.call(ritual)
    from . import QFontVariableAxis
    return QList[QFontVariableAxis]._cuteOwning(address)

  @overload(int)
  def glyphName(self, index: int) -> str:
    """
    Calls Qt's 'QString QFontEngine::glyphName(glyph_t index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#glyphName

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFontEngine::glyphName(glyph_t index) const
    ritual = 'ritual_ZNK11QFontEngine9glyphNameEj'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QFontEngine9glyphNameEj'
    return self.uglySide.call(ritual, index)

  @overload(QLatin1String)
  def findGlyph(self, name: QLatin1String) -> int:
    """
    Calls Qt's 'glyph_t QFontEngine::findGlyph(QLatin1StringView name)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#findGlyph

    Parameters
    ----------

    name : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.
    """
    #  glyph_t QFontEngine::findGlyph(QLatin1StringView name) const
    ritual = 'ritual_ZNK11QFontEngine9findGlyphE13QLatin1String'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QFontEngine9findGlyphE13QLatin1String'
    return self.uglySide.call(ritual, self._valueOf(name))

  def harfbuzzFont(self) -> Optional[int]:
    """
    Calls Qt's 'void *QFontEngine::harfbuzzFont() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#harfbuzzFont

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.
    """
    #  void *QFontEngine::harfbuzzFont() const
    return self.uglySide.call('ritual_ZNK11QFontEngine12harfbuzzFontEv')

  def harfbuzzFace(self) -> Optional[int]:
    """
    Calls Qt's 'void *QFontEngine::harfbuzzFace() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#harfbuzzFace

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.
    """
    #  void *QFontEngine::harfbuzzFace() const
    return self.uglySide.call('ritual_ZNK11QFontEngine12harfbuzzFaceEv')

  @overload(QChar.Script)
  def supportsScript(self, script: QChar.Script) -> bool:
    """
    Calls Qt's 'bool QFontEngine::supportsScript(QChar::Script script)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#supportsScript

    Parameters
    ----------

    script : QChar.Script
      Passed on as its number.
    """
    #  bool QFontEngine::supportsScript(QChar::Script script) const
    return self.uglySide.call(
        'ritual_ZNK11QFontEngine14supportsScriptEN5QChar6ScriptE',
        script.value,
    )

  @overload(object, GlyphFormat, QTransform)
  @overload(object, GlyphFormat, QTransform, QColor)
  def glyphCache(
      self,
      key: object,
      format: GlyphFormat,
      transform: QTransform,
      color: Optional[QColor] = None,
  ) -> Optional[QFontEngineGlyphCache]:
    """
    Calls Qt's 'QFontEngineGlyphCache *QFontEngine::glyphCache(const void
    *key, GlyphFormat format, const QTransform &transform, const QColor
    &color) const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#glyphCache

    Parameters
    ----------

    key : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    format : GlyphFormat
      Passed on as its number.

    transform : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.

    color : Optional[QColor]
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own. May be left out, as in Qt: a new 'QColor()' is then passed on.

    Returns
    -------

    Optional[QFontEngineGlyphCache]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QFontEngineGlyphCache *QFontEngine::glyphCache(const void *key,
    #      GlyphFormat format, const QTransform &transform, const QColor
    #      &color) const
    if color is None:
      from . import QColor
      color = QColor()
    key = self._memoryOf(key, None, False)
    address = self.uglySide.call(
        'ritual_ZNK11QFontEngine10glyphCacheEPKvNS_11GlyphFormatERK10QTrans'
        'formRK6QColor',
        key[0], format.value, self._valueOf(transform), self._valueOf(color),
    )
    from . import QFontEngineGlyphCache
    return QFontEngineGlyphCache._cuteAt(address)

  def hasUnreliableGlyphOutline(self) -> bool:
    """
    Calls Qt's 'bool QFontEngine::hasUnreliableGlyphOutline() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontengine.html#hasUnreliableGlyphOutline
    """
    #  bool QFontEngine::hasUnreliableGlyphOutline() const
    ritual = 'ritual_ZNK11QFontEngine25hasUnreliableGlyphOutlineEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QFontEngine25hasUnreliableGlyphOutlineEv'
    return self.uglySide.call(ritual)

  @overload(GlyphFormat)
  def expectsGammaCorrectedBlending(self, format: GlyphFormat) -> bool:
    """
    Calls Qt's 'bool
    QFontEngine::expectsGammaCorrectedBlending(QFontEngine::GlyphFormat
    format) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontengine.html#expectsGammaCorrectedBlending

    Parameters
    ----------

    format : GlyphFormat
      Passed on as its number.
    """
    #  bool QFontEngine::expectsGammaCorrectedBlending(QFontEngine::
    #      GlyphFormat format) const
    ritual = (
        'ritual_ZNK11QFontEngine29expectsGammaCorrectedBlendingENS_11GlyphF'
        'ormatE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK11QFontEngine29expectsGammaCorrectedBlendingENS_11'
          'GlyphFormatE')
    return self.uglySide.call(ritual, format.value)

  def calculatedCapHeight(self) -> QFixed:
    """
    Calls Qt's 'QFixed QFontEngine::calculatedCapHeight() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontengine.html#calculatedCapHeight

    Returns
    -------

    QFixed
      A new cute QFixed around the copy Qt gave back. Python owns it.
    """
    #  QFixed QFontEngine::calculatedCapHeight() const
    address = self.uglySide.call(
        'ritual_ZNK11QFontEngine19calculatedCapHeightEv',
    )
    from . import QFixed
    return QFixed._cuteOwning(address)

  def processHheaTable(self) -> bool:
    """
    Calls Qt's 'bool QFontEngine::processHheaTable() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#processHheaTable
    """
    #  bool QFontEngine::processHheaTable() const
    return self.uglySide.call('ritual_ZNK11QFontEngine16processHheaTableEv')

  def processOS2Table(self) -> bool:
    """
    Calls Qt's 'bool QFontEngine::processOS2Table() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#processOS2Table
    """
    #  bool QFontEngine::processOS2Table() const
    return self.uglySide.call('ritual_ZNK11QFontEngine15processOS2TableEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ref.SET
  def _setRef(self, value: QAtomicInt) -> None:
    """
    Writes Qt's data member 'QAtomicInt QFontEngine::ref'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QAtomicInt
    if not isinstance(value, QAtomicInt):
      raise TypeException('ref', value, QAtomicInt)
    #  writes the data member QAtomicInt QFontEngine::ref
    self.uglySide.call('ritual_set_11QFontEngine3ref', self._valueOf(value))

  @fontDef.SET
  def _setFontDef(self, value: QFontDef) -> None:
    """
    Writes Qt's data member 'QFontDef QFontEngine::fontDef'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QFontDef
    if not isinstance(value, QFontDef):
      raise TypeException('fontDef', value, QFontDef)
    #  writes the data member QFontDef QFontEngine::fontDef
    self.uglySide.call(
        'ritual_set_11QFontEngine7fontDef', self._valueOf(value),
    )

  @cache_cost.SET
  def _setCache_cost(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QFontEngine::cache_cost'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('cache_cost', value, int)
    #  writes the data member uint QFontEngine::cache_cost
    self.uglySide.call('ritual_set_11QFontEngine10cache_cost', value)

  @fsType.SET
  def _setFsType(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QFontEngine::fsType'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('fsType', value, int)
    #  writes the data member uint QFontEngine::fsType
    self.uglySide.call('ritual_set_11QFontEngine6fsType', value)

  @symbol.SET
  def _setSymbol(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QFontEngine::symbol'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('symbol', value, bool)
    #  writes the data member bool QFontEngine::symbol
    self.uglySide.call('ritual_set_11QFontEngine6symbol', value)

  @isSmoothlyScalable.SET
  def _setIsSmoothlyScalable(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QFontEngine::isSmoothlyScalable'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isSmoothlyScalable', value, bool)
    #  writes the data member bool QFontEngine::isSmoothlyScalable
    self.uglySide.call('ritual_set_11QFontEngine18isSmoothlyScalable', value)

  @kerning_pairs.SET
  def _setKerning_pairs(self, value: QList[KernPair]) -> None:
    """
    Writes Qt's data member 'QList<QFontEngine::KernPair>
    QFontEngine::kerning_pairs'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QFontEngine.KernPair](value)
    if not isinstance(value, QList[QFontEngine.KernPair]):
      raise TypeException(
          'kerning_pairs', value, QList[QFontEngine.KernPair])
    #  writes the data member QList<KernPair> QFontEngine::kerning_pairs
    self.uglySide.call(
        'ritual_set_11QFontEngine13kerning_pairs', self._valueOf(value),
    )

  @glyphFormat.SET
  def _setGlyphFormat(self, value: GlyphFormat) -> None:
    """
    Writes Qt's data member 'QFontEngine::GlyphFormat
    QFontEngine::glyphFormat'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QFontEngine.GlyphFormat):
      raise TypeException('glyphFormat', value, QFontEngine.GlyphFormat)
    #  writes the data member GlyphFormat QFontEngine::glyphFormat
    self.uglySide.call('ritual_set_11QFontEngine11glyphFormat', value.value)

  @m_subPixelPositionCount.SET
  def _setM_subPixelPositionCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QFontEngine::m_subPixelPositionCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_subPixelPositionCount', value, int)
    #  writes the data member int QFontEngine::m_subPixelPositionCount
    self.uglySide.call(
        'ritual_set_11QFontEngine23m_subPixelPositionCount', value,
    )

  @m_ascent.SET
  def _setM_ascent(self, value: QFixed) -> None:
    """
    Writes Qt's data member 'QFixed QFontEngine::m_ascent'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QFixed
    if not isinstance(value, QFixed):
      raise TypeException('m_ascent', value, QFixed)
    #  writes the data member QFixed QFontEngine::m_ascent
    self.uglySide.call(
        'ritual_set_11QFontEngine8m_ascent', self._valueOf(value),
    )

  @m_descent.SET
  def _setM_descent(self, value: QFixed) -> None:
    """
    Writes Qt's data member 'QFixed QFontEngine::m_descent'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QFixed
    if not isinstance(value, QFixed):
      raise TypeException('m_descent', value, QFixed)
    #  writes the data member QFixed QFontEngine::m_descent
    self.uglySide.call(
        'ritual_set_11QFontEngine9m_descent', self._valueOf(value),
    )

  @m_leading.SET
  def _setM_leading(self, value: QFixed) -> None:
    """
    Writes Qt's data member 'QFixed QFontEngine::m_leading'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QFixed
    if not isinstance(value, QFixed):
      raise TypeException('m_leading', value, QFixed)
    #  writes the data member QFixed QFontEngine::m_leading
    self.uglySide.call(
        'ritual_set_11QFontEngine9m_leading', self._valueOf(value),
    )

  @m_heightMetricsQueried.SET
  def _setM_heightMetricsQueried(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QFontEngine::m_heightMetricsQueried'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_heightMetricsQueried', value, bool)
    #  writes the data member bool QFontEngine::m_heightMetricsQueried
    self.uglySide.call(
        'ritual_set_11QFontEngine22m_heightMetricsQueried', value,
    )

  @m_minLeftBearing.SET
  def _setM_minLeftBearing(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QFontEngine::m_minLeftBearing'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_minLeftBearing', value, int, float)
    #  writes the data member qreal QFontEngine::m_minLeftBearing
    self.uglySide.call('ritual_set_11QFontEngine16m_minLeftBearing', value)

  @m_minRightBearing.SET
  def _setM_minRightBearing(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QFontEngine::m_minRightBearing'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_minRightBearing', value, int, float)
    #  writes the data member qreal QFontEngine::m_minRightBearing
    self.uglySide.call('ritual_set_11QFontEngine17m_minRightBearing', value)

  @m_hasHinting.SET
  def _setM_hasHinting(self, value: int) -> None:
    """
    Writes Qt's data member 'int QFontEngine::m_hasHinting'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_hasHinting', value, int)
    #  writes the data member int QFontEngine::m_hasHinting
    self.uglySide.call('ritual_set_11QFontEngine12m_hasHinting', value)

  @overload(object, QFontEngineGlyphCache)
  @overload(object, NoneType)
  def setGlyphCache(
      self,
      key: object,
      data: Optional[QFontEngineGlyphCache],
  ) -> None:
    """
    Calls Qt's 'void QFontEngine::setGlyphCache(const void *key,
    QFontEngineGlyphCache *data)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#setGlyphCache

    Parameters
    ----------

    key : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    data : Optional[QFontEngineGlyphCache]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QFontEngine::setGlyphCache(const void *key, QFontEngineGlyphCache
    #      *data)
    key = self._memoryOf(key, None, False)
    self.uglySide.call(
        'ritual_ZN11QFontEngine13setGlyphCacheEPKvP21QFontEngineGlyphCache',
        key[0], self._addressOf(data),
    )

  @overload(HintStyle)
  def setDefaultHintStyle(self, style: HintStyle) -> None:
    """
    Calls Qt's 'void QFontEngine::setDefaultHintStyle(HintStyle a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontengine.html#setDefaultHintStyle

    Parameters
    ----------

    style : HintStyle
      Passed on as its number.
    """
    #  void QFontEngine::setDefaultHintStyle(HintStyle a0)
    ritual = 'ritual_ZN11QFontEngine19setDefaultHintStyleENS_9HintStyleE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN11QFontEngine19setDefaultHintStyleENS_9HintStyleE')
    self.uglySide.call(ritual, style.value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Type)
  def __init__(self, type: Type) -> None:
    """
    Notes what was given, for Qt's 'QFontEngine::QFontEngine(Type type)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#QFontEngine

    Parameters
    ----------

    type : Type
      Passed on as its number.
    """
    #  QFontEngine::QFontEngine(Type type)
    self._noteCreation(QFontEngine, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QFontEngineC1ENS_4TypeE', type.value,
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

  @overload(int, QPainterPath, glyph_metrics_t)
  @overload(int, QPainterPath, NoneType)
  @overload(int, NoneType, glyph_metrics_t)
  @overload(int, NoneType, NoneType)
  def getUnscaledGlyph(
      self,
      glyph: int,
      path: Optional[QPainterPath],
      metrics: Optional[glyph_metrics_t],
  ) -> None:
    """
    Calls Qt's 'void QFontEngine::getUnscaledGlyph(glyph_t glyph,
    QPainterPath *path, glyph_metrics_t *metrics)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#getUnscaledGlyph

    Parameters
    ----------

    glyph : int
      Passed on as it is.

    path : Optional[QPainterPath]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    metrics : Optional[glyph_metrics_t]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QFontEngine::getUnscaledGlyph(glyph_t glyph, QPainterPath *path,
    #      glyph_metrics_t *metrics)
    ritual = (
        'ritual_ZN11QFontEngine16getUnscaledGlyphEjP12QPainterPathP15glyph_'
        'metrics_t')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN11QFontEngine16getUnscaledGlyphEjP12QPainterPathP15'
          'glyph_metrics_t')
    self.uglySide.call(
        ritual, glyph, self._addressOf(path), self._addressOf(metrics),
    )

  @overload(QGlyphLayout, ShaperFlags)
  @overload(NoneType, ShaperFlags)
  def recalcAdvances(
      self,
      glyphs: Optional[QGlyphLayout],
      a1: ShaperFlags,
  ) -> None:
    """
    Calls Qt's 'void QFontEngine::recalcAdvances(QGlyphLayout *a0,
    ShaperFlags a1) const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#recalcAdvances

    Parameters
    ----------

    glyphs : Optional[QGlyphLayout]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    a1 : ShaperFlags
      Passed on as its number.
    """
    #  void QFontEngine::recalcAdvances(QGlyphLayout *a0, ShaperFlags a1)
    #      const
    ritual = (
        'ritual_ZNK11QFontEngine14recalcAdvancesEP12QGlyphLayout6QFlagsINS_'
        '10ShaperFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK11QFontEngine14recalcAdvancesEP12QGlyphLayout6QFla'
          'gsINS_10ShaperFlagEE')
    self.uglySide.call(
        ritual, self._addressOf(glyphs, 'QGlyphLayout'), a1.value,
    )

  @overload(QGlyphLayout, ShaperFlags)
  @overload(NoneType, ShaperFlags)
  def doKerning(
      self,
      glyphs: Optional[QGlyphLayout],
      flags: ShaperFlags,
  ) -> None:
    """
    Calls Qt's 'void QFontEngine::doKerning(QGlyphLayout *a0, ShaperFlags a1)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#doKerning

    Parameters
    ----------

    glyphs : Optional[QGlyphLayout]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    flags : ShaperFlags
      Passed on as its number.
    """
    #  void QFontEngine::doKerning(QGlyphLayout *a0, ShaperFlags a1) const
    ritual = (
        'ritual_ZNK11QFontEngine9doKerningEP12QGlyphLayout6QFlagsINS_10Shap'
        'erFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK11QFontEngine9doKerningEP12QGlyphLayout6QFlagsINS_'
          '10ShaperFlagEE')
    self.uglySide.call(
        ritual, self._addressOf(glyphs, 'QGlyphLayout'), flags.value,
    )

  @overload(QFixedPoint, int, QPainterPath, QTextItem.RenderFlags)
  @overload(QFixedPoint, int, NoneType, QTextItem.RenderFlags)
  @overload(NoneType, int, QPainterPath, QTextItem.RenderFlags)
  @overload(NoneType, int, NoneType, QTextItem.RenderFlags)
  def addGlyphsToPath(
      self,
      positions: Optional[QFixedPoint],
      nglyphs: int,
      path: Optional[QPainterPath],
      flags: QTextItem.RenderFlags,
  ) -> int:
    """
    Calls Qt's 'void QFontEngine::addGlyphsToPath(glyph_t *glyphs,
    QFixedPoint *positions, int nglyphs, QPainterPath *path,
    QTextItem::RenderFlags flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#addGlyphsToPath

    Parameters
    ----------

    positions : Optional[QFixedPoint]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    nglyphs : int
      Passed on as it is.

    path : Optional[QPainterPath]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    flags : QTextItem.RenderFlags
      Passed on as its number.

    Returns
    -------

    int
      What Qt left in 'glyphs', in that order.
    """
    #  void QFontEngine::addGlyphsToPath(glyph_t *glyphs, QFixedPoint
    #      *positions, int nglyphs, QPainterPath *path,
    #      QTextItem::RenderFlags flags)
    glyphs = ctypes.c_uint()
    ritual = (
        'ritual_ZN11QFontEngine15addGlyphsToPathEPjP11QFixedPointiP12QPaint'
        'erPath6QFlagsIN9QTextItem10RenderFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN11QFontEngine15addGlyphsToPathEPjP11QFixedPointiP12'
          'QPainterPath6QFlagsIN9QTextItem10RenderFlagEE')
    self.uglySide.call(
        ritual,
        ctypes.addressof(glyphs), self._addressOf(positions), nglyphs,
        self._addressOf(path), flags.value,
    )
    return glyphs.value

  @overload(float, float, QGlyphLayout, QPainterPath, QTextItem.RenderFlags)
  @overload(float, float, QGlyphLayout, NoneType, QTextItem.RenderFlags)
  def addOutlineToPath(
      self,
      x: float,
      y: float,
      glyphs: QGlyphLayout,
      path: Optional[QPainterPath],
      flags: QTextItem.RenderFlags,
  ) -> None:
    """
    Calls Qt's 'void QFontEngine::addOutlineToPath(qreal a0, qreal a1, const
    QGlyphLayout &a2, QPainterPath *a3, QTextItem::RenderFlags flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#addOutlineToPath

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    glyphs : QGlyphLayout
      Passed on as a value: Qt reads the C++ QGlyphLayout, which stays
      Python's own.

    path : Optional[QPainterPath]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    flags : QTextItem.RenderFlags
      Passed on as its number.
    """
    #  void QFontEngine::addOutlineToPath(qreal a0, qreal a1, const
    #      QGlyphLayout &a2, QPainterPath *a3, QTextItem::RenderFlags flags)
    ritual = (
        'ritual_ZN11QFontEngine16addOutlineToPathEddRK12QGlyphLayoutP12QPai'
        'nterPath6QFlagsIN9QTextItem10RenderFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN11QFontEngine16addOutlineToPathEddRK12QGlyphLayoutP'
          '12QPainterPath6QFlagsIN9QTextItem10RenderFlagEE')
    self.uglySide.call(
        ritual,
        x, y, self._valueOf(glyphs, 'QGlyphLayout'), self._addressOf(path),
        flags.value,
    )

  @overload(float, float, QGlyphLayout, QPainterPath, QTextItem.RenderFlags)
  @overload(float, float, QGlyphLayout, NoneType, QTextItem.RenderFlags)
  def addBitmapFontToPath(
      self,
      x: float,
      y: float,
      glyphs: QGlyphLayout,
      path: Optional[QPainterPath],
      flags: QTextItem.RenderFlags,
  ) -> None:
    """
    Calls Qt's 'void QFontEngine::addBitmapFontToPath(qreal x, qreal y, const
    QGlyphLayout &a2, QPainterPath *a3, QTextItem::RenderFlags a4)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontengine.html#addBitmapFontToPath

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    glyphs : QGlyphLayout
      Passed on as a value: Qt reads the C++ QGlyphLayout, which stays
      Python's own.

    path : Optional[QPainterPath]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    flags : QTextItem.RenderFlags
      Passed on as its number.
    """
    #  void QFontEngine::addBitmapFontToPath(qreal x, qreal y, const
    #      QGlyphLayout &a2, QPainterPath *a3, QTextItem::RenderFlags a4)
    self.uglySide.call(
        'ritual_ZN11QFontEngine19addBitmapFontToPathEddRK12QGlyphLayoutP12Q'
        'PainterPath6QFlagsIN9QTextItem10RenderFlagEE',
        x, y, self._valueOf(glyphs, 'QGlyphLayout'), self._addressOf(path),
        flags.value,
    )

  @overload(int)
  def alphaMapForGlyph(self, glyph: int) -> QImage:
    """
    Calls Qt's 'QImage QFontEngine::alphaMapForGlyph(glyph_t a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#alphaMapForGlyph

    Parameters
    ----------

    glyph : int
      Passed on as it is.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QFontEngine::alphaMapForGlyph(glyph_t a0)
    ritual = 'ritual_ZN11QFontEngine16alphaMapForGlyphEj'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QFontEngine16alphaMapForGlyphEj'
    address = self.uglySide.call(ritual, glyph)
    from . import QImage
    return QImage._cuteOwning(address)

  @overload(int, QFixedPoint)
  def alphaMapForGlyph(
      self,
      glyph: int,
      subPixelPosition: QFixedPoint,
  ) -> QImage:
    """
    Calls Qt's 'QImage QFontEngine::alphaMapForGlyph(glyph_t glyph, const
    QFixedPoint &subPixelPosition)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#alphaMapForGlyph

    Parameters
    ----------

    glyph : int
      Passed on as it is.

    subPixelPosition : QFixedPoint
      Passed on as a value: Qt reads the C++ QFixedPoint, which stays
      Python's own.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QFontEngine::alphaMapForGlyph(glyph_t glyph, const QFixedPoint
    #      &subPixelPosition)
    ritual = 'ritual_ZN11QFontEngine16alphaMapForGlyphEjRK11QFixedPoint'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN11QFontEngine16alphaMapForGlyphEjRK11QFixedPoint')
    address = self.uglySide.call(
        ritual, glyph, self._valueOf(subPixelPosition),
    )
    from . import QImage
    return QImage._cuteOwning(address)

  @overload(int, QTransform)
  def alphaMapForGlyph(self, glyph: int, t: QTransform) -> QImage:
    """
    Calls Qt's 'QImage QFontEngine::alphaMapForGlyph(glyph_t a0, const
    QTransform &t)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#alphaMapForGlyph

    Parameters
    ----------

    glyph : int
      Passed on as it is.

    t : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QFontEngine::alphaMapForGlyph(glyph_t a0, const QTransform &t)
    ritual = 'ritual_ZN11QFontEngine16alphaMapForGlyphEjRK10QTransform'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QFontEngine16alphaMapForGlyphEjRK10QTransform'
    address = self.uglySide.call(ritual, glyph, self._valueOf(t))
    from . import QImage
    return QImage._cuteOwning(address)

  @overload(int, QFixedPoint, QTransform)
  def alphaMapForGlyph(
      self,
      glyph: int,
      subPixelPosition: QFixedPoint,
      t: QTransform,
  ) -> QImage:
    """
    Calls Qt's 'QImage QFontEngine::alphaMapForGlyph(glyph_t a0, const
    QFixedPoint &subPixelPosition, const QTransform &t)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#alphaMapForGlyph

    Parameters
    ----------

    glyph : int
      Passed on as it is.

    subPixelPosition : QFixedPoint
      Passed on as a value: Qt reads the C++ QFixedPoint, which stays
      Python's own.

    t : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QFontEngine::alphaMapForGlyph(glyph_t a0, const QFixedPoint
    #      &subPixelPosition, const QTransform &t)
    ritual = (
        'ritual_ZN11QFontEngine16alphaMapForGlyphEjRK11QFixedPointRK10QTran'
        'sform')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN11QFontEngine16alphaMapForGlyphEjRK11QFixedPointRK1'
          '0QTransform')
    address = self.uglySide.call(
        ritual, glyph, self._valueOf(subPixelPosition), self._valueOf(t),
    )
    from . import QImage
    return QImage._cuteOwning(address)

  @overload(int, QFixedPoint, QTransform)
  def alphaRGBMapForGlyph(
      self,
      glyph: int,
      subPixelPosition: QFixedPoint,
      t: QTransform,
  ) -> QImage:
    """
    Calls Qt's 'QImage QFontEngine::alphaRGBMapForGlyph(glyph_t a0, const
    QFixedPoint &subPixelPosition, const QTransform &t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontengine.html#alphaRGBMapForGlyph

    Parameters
    ----------

    glyph : int
      Passed on as it is.

    subPixelPosition : QFixedPoint
      Passed on as a value: Qt reads the C++ QFixedPoint, which stays
      Python's own.

    t : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QFontEngine::alphaRGBMapForGlyph(glyph_t a0, const QFixedPoint
    #      &subPixelPosition, const QTransform &t)
    ritual = (
        'ritual_ZN11QFontEngine19alphaRGBMapForGlyphEjRK11QFixedPointRK10QT'
        'ransform')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN11QFontEngine19alphaRGBMapForGlyphEjRK11QFixedPoint'
          'RK10QTransform')
    address = self.uglySide.call(
        ritual, glyph, self._valueOf(subPixelPosition), self._valueOf(t),
    )
    from . import QImage
    return QImage._cuteOwning(address)

  @overload(int, QFixedPoint, QTransform)
  @overload(int, QFixedPoint, QTransform, QColor)
  def bitmapForGlyph(
      self,
      a0: int,
      subPixelPosition: QFixedPoint,
      t: QTransform,
      color: Optional[QColor] = None,
  ) -> QImage:
    """
    Calls Qt's 'QImage QFontEngine::bitmapForGlyph(glyph_t a0, const
    QFixedPoint &subPixelPosition, const QTransform &t, const QColor
    &color)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#bitmapForGlyph

    Parameters
    ----------

    a0 : int
      Passed on as it is.

    subPixelPosition : QFixedPoint
      Passed on as a value: Qt reads the C++ QFixedPoint, which stays
      Python's own.

    t : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.

    color : Optional[QColor]
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own. May be left out, as in Qt: a new 'QColor()' is then passed on.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QFontEngine::bitmapForGlyph(glyph_t a0, const QFixedPoint
    #      &subPixelPosition, const QTransform &t, const QColor &color)
    if color is None:
      from . import QColor
      color = QColor()
    ritual = (
        'ritual_ZN11QFontEngine14bitmapForGlyphEjRK11QFixedPointRK10QTransf'
        'ormRK6QColor')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN11QFontEngine14bitmapForGlyphEjRK11QFixedPointRK10Q'
          'TransformRK6QColor')
    address = self.uglySide.call(
        ritual,
        a0, self._valueOf(subPixelPosition), self._valueOf(t),
        self._valueOf(color),
    )
    from . import QImage
    return QImage._cuteOwning(address)

  @overload(int, QColor)
  def renderedPathForGlyph(self, glyph: int, color: QColor) -> QImage:
    """
    Calls Qt's 'QImage QFontEngine::renderedPathForGlyph(glyph_t glyph, const
    QColor &color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontengine.html#renderedPathForGlyph

    Parameters
    ----------

    glyph : int
      Passed on as it is.

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QFontEngine::renderedPathForGlyph(glyph_t glyph, const QColor
    #      &color)
    address = self.uglySide.call(
        'ritual_ZN11QFontEngine20renderedPathForGlyphEjRK6QColor',
        glyph, self._valueOf(color),
    )
    from . import QImage
    return QImage._cuteOwning(address)

  @overload(int, QTransform)
  def glyphTransformExceedsLimit(
      self,
      glyph: int,
      transform: QTransform,
  ) -> bool:
    """
    Calls Qt's 'bool QFontEngine::glyphTransformExceedsLimit(glyph_t glyph,
    const QTransform &transform)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontengine.html#glyphTransformExceedsLimit

    Parameters
    ----------

    glyph : int
      Passed on as it is.

    transform : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.
    """
    #  bool QFontEngine::glyphTransformExceedsLimit(glyph_t glyph, const
    #      QTransform &transform)
    return self.uglySide.call(
        'ritual_ZN11QFontEngine26glyphTransformExceedsLimitEjRK10QTransform',
        glyph, self._valueOf(transform),
    )

  @overload(int, QFixedPoint, GlyphFormat, QTransform)
  def glyphData(
      self,
      glyph: int,
      subPixelPosition: QFixedPoint,
      neededFormat: GlyphFormat,
      t: QTransform,
  ) -> Optional[Glyph]:
    """
    Calls Qt's 'Glyph *QFontEngine::glyphData(glyph_t glyph, const
    QFixedPoint &subPixelPosition, GlyphFormat neededFormat, const QTransform
    &t)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#glyphData

    Parameters
    ----------

    glyph : int
      Passed on as it is.

    subPixelPosition : QFixedPoint
      Passed on as a value: Qt reads the C++ QFixedPoint, which stays
      Python's own.

    neededFormat : GlyphFormat
      Passed on as its number.

    t : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.

    Returns
    -------

    Optional[Glyph]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Glyph *QFontEngine::glyphData(glyph_t glyph, const QFixedPoint
    #      &subPixelPosition, GlyphFormat neededFormat, const QTransform &t)
    ritual = (
        'ritual_ZN11QFontEngine9glyphDataEjRK11QFixedPointNS_11GlyphFormatE'
        'RK10QTransform')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN11QFontEngine9glyphDataEjRK11QFixedPointNS_11GlyphF'
          'ormatERK10QTransform')
    address = self.uglySide.call(
        ritual,
        glyph, self._valueOf(subPixelPosition), neededFormat.value,
        self._valueOf(t),
    )
    return QFontEngine.Glyph._cuteAt(address)

  @overload(int, QFixedPoint, QTransform, GlyphFormat)
  def alphaMapBoundingBox(
      self,
      glyph: int,
      subPixelPosition: QFixedPoint,
      matrix: QTransform,
      format: GlyphFormat,
  ) -> glyph_metrics_t:
    """
    Calls Qt's 'glyph_metrics_t QFontEngine::alphaMapBoundingBox(glyph_t
    glyph, const QFixedPoint &a1, const QTransform &matrix, GlyphFormat a3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontengine.html#alphaMapBoundingBox

    Parameters
    ----------

    glyph : int
      Passed on as it is.

    subPixelPosition : QFixedPoint
      Passed on as a value: Qt reads the C++ QFixedPoint, which stays
      Python's own.

    matrix : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.

    format : GlyphFormat
      Passed on as its number.

    Returns
    -------

    glyph_metrics_t
      A new cute glyph_metrics_t around the copy Qt gave back. Python owns
      it.
    """
    #  glyph_metrics_t QFontEngine::alphaMapBoundingBox(glyph_t glyph, const
    #      QFixedPoint &a1, const QTransform &matrix, GlyphFormat a3)
    ritual = (
        'ritual_ZN11QFontEngine19alphaMapBoundingBoxEjRK11QFixedPointRK10QT'
        'ransformNS_11GlyphFormatE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN11QFontEngine19alphaMapBoundingBoxEjRK11QFixedPoint'
          'RK10QTransformNS_11GlyphFormatE')
    address = self.uglySide.call(
        ritual,
        glyph, self._valueOf(subPixelPosition), self._valueOf(matrix),
        format.value,
    )
    from . import glyph_metrics_t
    return glyph_metrics_t._cuteOwning(address)

  @overload(int)
  def removeGlyphFromCache(self, a0: int) -> None:
    """
    Calls Qt's 'void QFontEngine::removeGlyphFromCache(glyph_t a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontengine.html#removeGlyphFromCache

    Parameters
    ----------

    a0 : int
      Passed on as it is.
    """
    #  void QFontEngine::removeGlyphFromCache(glyph_t a0)
    ritual = 'ritual_ZN11QFontEngine20removeGlyphFromCacheEj'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QFontEngine20removeGlyphFromCacheEj'
    self.uglySide.call(ritual, a0)

  @overload(QGlyphLayout)
  def boundingBox(self, glyphs: QGlyphLayout) -> glyph_metrics_t:
    """
    Calls Qt's 'glyph_metrics_t QFontEngine::boundingBox(const QGlyphLayout
    &glyphs)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#boundingBox

    Parameters
    ----------

    glyphs : QGlyphLayout
      Passed on as a value: Qt reads the C++ QGlyphLayout, which stays
      Python's own.

    Returns
    -------

    glyph_metrics_t
      A new cute glyph_metrics_t around the copy Qt gave back. Python owns
      it.
    """
    #  glyph_metrics_t QFontEngine::boundingBox(const QGlyphLayout &glyphs)
    ritual = 'ritual_ZN11QFontEngine11boundingBoxERK12QGlyphLayout'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QFontEngine11boundingBoxERK12QGlyphLayout'
    address = self.uglySide.call(
        ritual, self._valueOf(glyphs, 'QGlyphLayout'),
    )
    from . import glyph_metrics_t
    return glyph_metrics_t._cuteOwning(address)

  @overload(int)
  @abstract
  def boundingBox(self, glyph: int) -> glyph_metrics_t:
    """
    Qt's 'glyph_metrics_t QFontEngine::boundingBox(glyph_t glyph)', an
    abstract method: a class built on QFontEngine writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#boundingBox

    Parameters
    ----------

    glyph : int
      Passed on as it is.

    Returns
    -------

    glyph_metrics_t
      A new cute glyph_metrics_t around the copy Qt gave back. Python owns
      it.
    """

  @overload(int, QTransform)
  def boundingBox(self, glyph: int, matrix: QTransform) -> glyph_metrics_t:
    """
    Calls Qt's 'glyph_metrics_t QFontEngine::boundingBox(glyph_t glyph, const
    QTransform &matrix)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#boundingBox

    Parameters
    ----------

    glyph : int
      Passed on as it is.

    matrix : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.

    Returns
    -------

    glyph_metrics_t
      A new cute glyph_metrics_t around the copy Qt gave back. Python owns
      it.
    """
    #  glyph_metrics_t QFontEngine::boundingBox(glyph_t glyph, const
    #      QTransform &matrix)
    ritual = 'ritual_ZN11QFontEngine11boundingBoxEjRK10QTransform'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QFontEngine11boundingBoxEjRK10QTransform'
    address = self.uglySide.call(ritual, glyph, self._valueOf(matrix))
    from . import glyph_metrics_t
    return glyph_metrics_t._cuteOwning(address)

  @overload(QGlyphLayout, QTextItem.RenderFlags)
  def tightBoundingBox(
      self,
      glyphs: QGlyphLayout,
      flags: QTextItem.RenderFlags,
  ) -> glyph_metrics_t:
    """
    Calls Qt's 'glyph_metrics_t QFontEngine::tightBoundingBox(const
    QGlyphLayout &glyphs, QTextItem::RenderFlags flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#tightBoundingBox

    Parameters
    ----------

    glyphs : QGlyphLayout
      Passed on as a value: Qt reads the C++ QGlyphLayout, which stays
      Python's own.

    flags : QTextItem.RenderFlags
      Passed on as its number.

    Returns
    -------

    glyph_metrics_t
      A new cute glyph_metrics_t around the copy Qt gave back. Python owns
      it.
    """
    #  glyph_metrics_t QFontEngine::tightBoundingBox(const QGlyphLayout
    #      &glyphs, QTextItem::RenderFlags flags)
    address = self.uglySide.call(
        'ritual_ZN11QFontEngine16tightBoundingBoxERK12QGlyphLayout6QFlagsIN'
        '9QTextItem10RenderFlagEE',
        self._valueOf(glyphs, 'QGlyphLayout'), flags.value,
    )
    from . import glyph_metrics_t
    return glyph_metrics_t._cuteOwning(address)

  @overload(int)
  def getGlyphBearings(self, glyph: int) -> Tuple[float, float]:
    """
    Calls Qt's 'void QFontEngine::getGlyphBearings(glyph_t glyph, qreal
    *leftBearing, qreal *rightBearing)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#getGlyphBearings

    Parameters
    ----------

    glyph : int
      Passed on as it is.

    Returns
    -------

    Tuple[float, float]
      What Qt left in 'leftBearing' and 'rightBearing', in that order.
    """
    #  void QFontEngine::getGlyphBearings(glyph_t glyph, qreal *leftBearing,
    #      qreal *rightBearing)
    leftBearing = ctypes.c_double()
    rightBearing = ctypes.c_double()
    ritual = 'ritual_ZN11QFontEngine16getGlyphBearingsEjPdS0_'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QFontEngine16getGlyphBearingsEjPdS0_'
    self.uglySide.call(
        ritual,
        glyph, ctypes.addressof(leftBearing), ctypes.addressof(rightBearing),
    )
    return leftBearing.value, rightBearing.value

  @overload(GlyphFormat)
  def glyphMargin(self, format: GlyphFormat) -> int:
    """
    Calls Qt's 'int QFontEngine::glyphMargin(GlyphFormat format)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#glyphMargin

    Parameters
    ----------

    format : GlyphFormat
      Passed on as its number.
    """
    #  int QFontEngine::glyphMargin(GlyphFormat format)
    ritual = 'ritual_ZN11QFontEngine11glyphMarginENS_11GlyphFormatE'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QFontEngine11glyphMarginENS_11GlyphFormatE'
    return self.uglySide.call(ritual, format.value)

  @overload(int, int, int, QFixed, QFixed)
  @overload(int, int, int, QFixed, NoneType)
  @overload(int, int, int, NoneType, QFixed)
  @overload(int, int, int, NoneType, NoneType)
  def getPointInOutline(
      self,
      glyph: int,
      flags: int,
      point: int,
      xpos: Optional[QFixed],
      ypos: Optional[QFixed],
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'int QFontEngine::getPointInOutline(glyph_t glyph, int flags,
    quint32 point, QFixed *xpos, QFixed *ypos, quint32 *nPoints)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#getPointInOutline

    Parameters
    ----------

    glyph : int
      Passed on as it is.

    flags : int
      Passed on as it is.

    point : int
      Passed on as it is.

    xpos : Optional[QFixed]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    ypos : Optional[QFixed]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Tuple[int, int]
      What Qt gave back. Then what Qt left in 'nPoints'.
    """
    #  int QFontEngine::getPointInOutline(glyph_t glyph, int flags, quint32
    #      point, QFixed *xpos, QFixed *ypos, quint32 *nPoints)
    nPoints = ctypes.c_uint()
    ritual = 'ritual_ZN11QFontEngine17getPointInOutlineEjijP6QFixedS1_Pj'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN11QFontEngine17getPointInOutlineEjijP6QFixedS1_Pj')
    given = self.uglySide.call(
        ritual,
        glyph, flags, point, self._addressOf(xpos), self._addressOf(ypos),
        ctypes.addressof(nPoints),
    )
    return given, nPoints.value

  @overload(object)
  def clearGlyphCache(self, key: object) -> None:
    """
    Calls Qt's 'void QFontEngine::clearGlyphCache(const void *key)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#clearGlyphCache

    Parameters
    ----------

    key : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QFontEngine::clearGlyphCache(const void *key)
    key = self._memoryOf(key, None, False)
    self.uglySide.call('ritual_ZN11QFontEngine15clearGlyphCacheEPKv', key[0])

  @overload(QFixed)
  def loadKerningPairs(self, scalingFactor: QFixed) -> None:
    """
    Calls Qt's 'void QFontEngine::loadKerningPairs(QFixed scalingFactor)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#loadKerningPairs

    Parameters
    ----------

    scalingFactor : QFixed
      Passed on as a value: Qt reads the C++ QFixed, which stays Python's
      own.
    """
    #  void QFontEngine::loadKerningPairs(QFixed scalingFactor)
    self.uglySide.call(
        'ritual_ZN11QFontEngine16loadKerningPairsE6QFixed',
        self._valueOf(scalingFactor),
    )

  @overload(QGlyphLayout)
  def firstLeftBearing(self, glyphs: QGlyphLayout) -> QFixed:
    """
    Calls Qt's 'QFixed QFontEngine::firstLeftBearing(const QGlyphLayout
    &glyphs)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#firstLeftBearing

    Parameters
    ----------

    glyphs : QGlyphLayout
      Passed on as a value: Qt reads the C++ QGlyphLayout, which stays
      Python's own.

    Returns
    -------

    QFixed
      A new cute QFixed around the copy Qt gave back. Python owns it.
    """
    #  QFixed QFontEngine::firstLeftBearing(const QGlyphLayout &glyphs)
    address = self.uglySide.call(
        'ritual_ZN11QFontEngine16firstLeftBearingERK12QGlyphLayout',
        self._valueOf(glyphs, 'QGlyphLayout'),
    )
    from . import QFixed
    return QFixed._cuteOwning(address)

  @overload(QGlyphLayout)
  def lastRightBearing(self, glyphs: QGlyphLayout) -> QFixed:
    """
    Calls Qt's 'QFixed QFontEngine::lastRightBearing(const QGlyphLayout
    &glyphs)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontengine.html#lastRightBearing

    Parameters
    ----------

    glyphs : QGlyphLayout
      Passed on as a value: Qt reads the C++ QGlyphLayout, which stays
      Python's own.

    Returns
    -------

    QFixed
      A new cute QFixed around the copy Qt gave back. Python owns it.
    """
    #  QFixed QFontEngine::lastRightBearing(const QGlyphLayout &glyphs)
    address = self.uglySide.call(
        'ritual_ZN11QFontEngine16lastRightBearingERK12QGlyphLayout',
        self._valueOf(glyphs, 'QGlyphLayout'),
    )
    from . import QFixed
    return QFixed._cuteOwning(address)

  def initializeHeightMetrics(self) -> None:
    """
    Calls Qt's 'void QFontEngine::initializeHeightMetrics() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontengine.html#initializeHeightMetrics
    """
    #  void QFontEngine::initializeHeightMetrics() const
    ritual = 'ritual_ZNK11QFontEngine23initializeHeightMetricsEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QFontEngine23initializeHeightMetricsEv'
    self.uglySide.call(ritual)

  @staticmethod
  def getGlyphPositions(*__, **_) -> Never:
    """
    Qt's 'void QFontEngine::getGlyphPositions(const QGlyphLayout &glyphs,
    const QTransform &matrix, QTextItem::RenderFlags flags,
    QVarLengthArray<glyph_t> &glyphs_out, QVarLengthArray<QFixedPoint>
    &positions)': names 'QVarLengthArray<glyph_t>', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QFontEngine.getGlyphPositions' has no cute function yet. Qt's "
        "'void QFontEngine::getGlyphPositions(const QGlyphLayout &glyphs, "
        "const QTransform &matrix, QTextItem::RenderFlags flags, "
        "QVarLengthArray<glyph_t> &glyphs_out, QVarLengthArray<QFixedPoint> "
        "&positions)': names 'QVarLengthArray<glyph_t>', which has no cute "
        "class yet.")


#  Qt's 'QList<QFontEngine *>': the list of QFontEngine, which
#  'QList[QFontEngine]' gives. It is made here, so that there is one as soon
#  as there can be a QFontEngine.
QList.createSpecialization(
    QFontEngine, 'address',
    make='ritual_list_make_QFontEngine_ptr',
    add='ritual_list_add_QFontEngine_ptr',
    size='ritual_list_size_QFontEngine_ptr',
    at='ritual_list_at_QFontEngine_ptr',
    drop='ritual_list_drop_QFontEngine_ptr',
)


#  Qt's 'QHash<QFontEngine *, int>', which 'QHash[QFontEngine, int]' gives.
#  It is completed here, in the file of the class whose rituals it has.
QHash.createSpecialization(
    QFontEngine, int, 'number',
    keyCrossing='address',
    make='ritual_map_make_QHash_QFontEngine_ptr_int',
    put='ritual_map_put_QHash_QFontEngine_ptr_int',
    size='ritual_map_size_QHash_QFontEngine_ptr_int',
    key='ritual_map_key_QHash_QFontEngine_ptr_int',
    value='ritual_map_value_QHash_QFontEngine_ptr_int',
    has='ritual_map_has_QHash_QFontEngine_ptr_int',
    get='ritual_map_get_QHash_QFontEngine_ptr_int',
    drop='ritual_map_drop_QHash_QFontEngine_ptr_int',
)
