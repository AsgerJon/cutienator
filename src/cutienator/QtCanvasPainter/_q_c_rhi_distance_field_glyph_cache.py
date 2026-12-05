"""
QCRhiDistanceFieldGlyphCache binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcrhidistancefieldglyphcache_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QCRhiDistanceFieldGlyphCache to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QSet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QRect, QSize
  from ..QtGui import QRawFont, QRhi, QRhiResourceUpdateBatch, QRhiTexture
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRawFont = WAIT['QRawFont']
  QRhi = WAIT['QRhi']
  QRhiResourceUpdateBatch = WAIT['QRhiResourceUpdateBatch']
  QRhiTexture = WAIT['QRhiTexture']
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCRhiDistanceFieldGlyphCache(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCRhiDistanceFieldGlyphCache: a plain Python object
  standing in front of one C++ QCRhiDistanceFieldGlyphCache.

  What exists
  -----------

  Every function of Qt's QCRhiDistanceFieldGlyphCache that has a ritual and
  that Python can call so far, 20 names in all: 'setRawFont',
  'createTexture', 'resizeTexture', 'optimizeAfterRendering',
  'commitResourceUpdate', 'getTextures', 'solidTileTexCoord',
  'ensureSolidTileTexture', 'ensureSolidTile', 'uploadSolidTileIfNeeded',
  'maxTextureSize', 'markGlyphsToRender', 'releaseGlyphs',
  'useTextureResizeWorkaround', 'updateRhiTexture', 'glyphMetrics',
  'fontScale', 'distanceFieldRadius', 'textureInfo', 'ensureUpdateBatch'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QCRhiDistanceFieldGlyphCache that Python can read are attributes, 17 in
  all: 'm_rhi', 'm_areaAllocator', 'm_batch', 'm_position', 'm_glyphs',
  'm_referenceFont', 'm_maxTextureSize', 'm_maxTextureCount',
  'm_populatingGlyphs', 'm_unusedGlyphs', 'm_referencedThisFrame',
  'm_referencedPrevFrame', 'm_textures', 'm_currentReferenceFont',
  'm_solidTileTexCoord', 'm_solidTileTexture', 'm_solidTileUploadPending';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCRhiDistanceFieldGlyphCache::~QCRhiDistanceFieldGlyphCache()': the
    destructor: Python never removes a C++ QCRhiDistanceFieldGlyphCache.
  - Qt's 'void QCRhiDistanceFieldGlyphCache::referenceGlyphs(const
    QVarLengthArray<glyph_t, 16> &glyphs)': names 'QVarLengthArray<glyph_t,
    16>', which has no cute class yet.
  - Qt's 'QList<TextureInfo> &QCRhiDistanceFieldGlyphCache::getTextures()':
    gives 'QList<QCRhiDistanceFieldGlyphCache::TextureInfo>', which has no
    cute class yet.

  What has no ritual
  ------------------

  11 of the 36 functions Qt declares: 11 leans on
  'QCRhiDistanceFieldGlyphCache.

  What to expect
  --------------

  - The C++ QCRhiDistanceFieldGlyphCache is created at the first use, not by
    'QCRhiDistanceFieldGlyphCache(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QCRhiDistanceFieldGlyphCache.
  - Each name of Qt's QCRhiDistanceFieldGlyphCache that has no cute function
    yet, 'addGlyphs', 'emptyData', 'generateVertices', 'glyphData',
    'populate', 'referenceGlyphs', 'requestGlyphs', 'setGlyphTexture',
    'setGlyphs', 'setGlyphsPosition', 'storeGlyphs', 'update', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QCRhiDistanceFieldGlyphCache, each a class
  #  in here as in C++.

  class GlyphData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QCRhiDistanceFieldGlyphCache::GlyphData: a plain
    Python object standing in front of one C++
    QCRhiDistanceFieldGlyphCache::GlyphData.

    C++ hands a QCRhiDistanceFieldGlyphCache::GlyphData around as a copy, so
    every C++ QCRhiDistanceFieldGlyphCache::GlyphData behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QCRhiDistanceFieldGlyphCache::GlyphData yet. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QCRhiDistanceFieldGlyphCache::GlyphData that Python can read are
    attributes, 3 in all: 'boundingRect', 'path', 'ref'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QCRhiDistanceFieldGlyphCache::GlyphData::~GlyphData()': the
      destructor: Python removes its C++
      QCRhiDistanceFieldGlyphCache::GlyphData by it, and has no other use for
      it.
    - Qt's 'reads the data member TextureInfo *
      QCRhiDistanceFieldGlyphCache::GlyphData::texture': gives
      'QCRhiDistanceFieldGlyphCache::TextureInfo', which stands beside this
      class inside 'QCRhiDistanceFieldGlyphCache' and cannot be named from
      here.
    - Qt's 'reads the data member TexCoord
      QCRhiDistanceFieldGlyphCache::GlyphData::texCoord': names
      'QCRhiDistanceFieldGlyphCache::TexCoord', which stands beside this
      class inside 'QCRhiDistanceFieldGlyphCache' and cannot be named from
      here.

    What to expect
    --------------

    - The C++ QCRhiDistanceFieldGlyphCache::GlyphData is created at the first
      use, not by 'QCRhiDistanceFieldGlyphCache::GlyphData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QCRhiDistanceFieldGlyphCache::GlyphData back gives
      a copy the ritual made for Python, in a new cute
      QCRhiDistanceFieldGlyphCache::GlyphData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QCRhiDistanceFieldGlyphCache::GlyphData'

    #  Qt's '~QCRhiDistanceFieldGlyphCache::GlyphData()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QCRhiDistanceFieldGlyphCache::GlyphData behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN28QCRhiDistanceFieldGlyphCache9GlyphDataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QCRhiDistanceFieldGlyphCache::GlyphData, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    boundingRect = Field()
    path = Field()
    ref = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @boundingRect.GET
    def _getBoundingRect(self) -> QRectF:
      """
      Reads Qt's data member 'QRectF
      QCRhiDistanceFieldGlyphCache::GlyphData::boundingRect' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QCRhiDistanceFieldGlyphCache::GlyphData. It keeps this
      object alive while it is held.
      """
      #  reads the data member QRectF
      #      QCRhiDistanceFieldGlyphCache::GlyphData::boundingRect
      address = self.uglySide.call(
          'ritual_get_28QCRhiDistanceFieldGlyphCache9GlyphData12boundingRec'
          't',
      )
      from ..QtCore import QRectF
      return QRectF._cuteInside(address, self)

    @path.GET
    def _getPath(self) -> QPainterPath:
      """
      Reads Qt's data member 'QPainterPath
      QCRhiDistanceFieldGlyphCache::GlyphData::path' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QCRhiDistanceFieldGlyphCache::GlyphData. It keeps this object alive
      while it is held.
      """
      #  reads the data member QPainterPath
      #      QCRhiDistanceFieldGlyphCache::GlyphData::path
      address = self.uglySide.call(
          'ritual_get_28QCRhiDistanceFieldGlyphCache9GlyphData4path',
      )
      from ..QtGui import QPainterPath
      return QPainterPath._cuteInside(address, self)

    @ref.GET
    def _getRef(self) -> int:
      """
      Reads Qt's data member 'quint32
      QCRhiDistanceFieldGlyphCache::GlyphData::ref'.
      """
      #  reads the data member quint32
      #      QCRhiDistanceFieldGlyphCache::GlyphData::ref
      return self.uglySide.call(
          'ritual_get_28QCRhiDistanceFieldGlyphCache9GlyphData3ref',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @boundingRect.SET
    def _setBoundingRect(self, value: QRectF) -> None:
      """
      Writes Qt's data member 'QRectF
      QCRhiDistanceFieldGlyphCache::GlyphData::boundingRect'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QRectF
      if not isinstance(value, QRectF):
        raise TypeException('boundingRect', value, QRectF)
      #  writes the data member QRectF
      #      QCRhiDistanceFieldGlyphCache::GlyphData::boundingRect
      self.uglySide.call(
          'ritual_set_28QCRhiDistanceFieldGlyphCache9GlyphData12boundingRec'
          't',
          self._valueOf(value),
      )

    @path.SET
    def _setPath(self, value: QPainterPath) -> None:
      """
      Writes Qt's data member 'QPainterPath
      QCRhiDistanceFieldGlyphCache::GlyphData::path'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QPainterPath
      if not isinstance(value, QPainterPath):
        raise TypeException('path', value, QPainterPath)
      #  writes the data member QPainterPath
      #      QCRhiDistanceFieldGlyphCache::GlyphData::path
      self.uglySide.call(
          'ritual_set_28QCRhiDistanceFieldGlyphCache9GlyphData4path',
          self._valueOf(value),
      )

    @ref.SET
    def _setRef(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QCRhiDistanceFieldGlyphCache::GlyphData::ref'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('ref', value, int)
      #  writes the data member quint32
      #      QCRhiDistanceFieldGlyphCache::GlyphData::ref
      self.uglySide.call(
          'ritual_set_28QCRhiDistanceFieldGlyphCache9GlyphData3ref', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> GlyphData:
      """
      Gives a new QCRhiDistanceFieldGlyphCache::GlyphData made by Qt's copy
      constructor: a C++ QCRhiDistanceFieldGlyphCache::GlyphData of its own,
      which Python owns, holding what this one holds.
      """
      return QCRhiDistanceFieldGlyphCache.GlyphData(self)

    def __deepcopy__(self, memo: dict) -> GlyphData:
      """As '__copy__': C++ copies a QCRhiDistanceFieldGlyphCache::GlyphData whole."""
      return QCRhiDistanceFieldGlyphCache.GlyphData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QCRhiDistanceFieldGlyphCache::GlyphData::GlyphData()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcrhidistancefieldglyphcache-glyphdata.html
      """
      #  QCRhiDistanceFieldGlyphCache::GlyphData::GlyphData()
      self._noteCreation(
          QCRhiDistanceFieldGlyphCache.GlyphData, lambda: Rituals.callFrom(
              'QtCanvasPainter',
              'ritual_ZN28QCRhiDistanceFieldGlyphCache9GlyphDataC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QCRhiDistanceFieldGlyphCache.GlyphData,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QCRhiDistanceFieldGlyphCache::GlyphData::GlyphData(const
      QCRhiDistanceFieldGlyphCache::GlyphData &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcrhidistancefieldglyphcache-glyphdata.html

      Parameters
      ----------

      other : QCRhiDistanceFieldGlyphCache.GlyphData
        Passed on as a value: Qt reads the C++
        QCRhiDistanceFieldGlyphCache::GlyphData, which stays Python's own.
      """
      #  QCRhiDistanceFieldGlyphCache::GlyphData::GlyphData(const
      #      QCRhiDistanceFieldGlyphCache::GlyphData &other)
      self._noteCreation(
          QCRhiDistanceFieldGlyphCache.GlyphData, lambda: Rituals.callFrom(
              'QtCanvasPainter',
              'ritual_ZN28QCRhiDistanceFieldGlyphCache9GlyphDataC1ERKS0_',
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

  class GlyphPosition(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QCRhiDistanceFieldGlyphCache::GlyphPosition: a
    plain Python object standing in front of one C++
    QCRhiDistanceFieldGlyphCache::GlyphPosition.

    C++ hands a QCRhiDistanceFieldGlyphCache::GlyphPosition around as a copy,
    so every C++ QCRhiDistanceFieldGlyphCache::GlyphPosition behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QCRhiDistanceFieldGlyphCache::GlyphPosition yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QCRhiDistanceFieldGlyphCache::GlyphPosition that Python can read are
    attributes, 2 in all: 'glyph', 'position'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QCRhiDistanceFieldGlyphCache::GlyphPosition::~GlyphPosition()':
      the destructor: Python removes its C++
      QCRhiDistanceFieldGlyphCache::GlyphPosition by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QCRhiDistanceFieldGlyphCache::GlyphPosition is created at the
      first use, not by 'QCRhiDistanceFieldGlyphCache::GlyphPosition(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QCRhiDistanceFieldGlyphCache::GlyphPosition back
      gives a copy the ritual made for Python, in a new cute
      QCRhiDistanceFieldGlyphCache::GlyphPosition.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QCRhiDistanceFieldGlyphCache::GlyphPosition'

    #  Qt's '~QCRhiDistanceFieldGlyphCache::GlyphPosition()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QCRhiDistanceFieldGlyphCache::GlyphPosition behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN28QCRhiDistanceFieldGlyphCache13GlyphPositionD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QCRhiDistanceFieldGlyphCache::GlyphPosition,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    glyph = Field()
    position = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @glyph.GET
    def _getGlyph(self) -> int:
      """
      Reads Qt's data member 'glyph_t
      QCRhiDistanceFieldGlyphCache::GlyphPosition::glyph'.
      """
      #  reads the data member glyph_t
      #      QCRhiDistanceFieldGlyphCache::GlyphPosition::glyph
      return self.uglySide.call(
          'ritual_get_28QCRhiDistanceFieldGlyphCache13GlyphPosition5glyph',
      )

    @position.GET
    def _getPosition(self) -> QPointF:
      """
      Reads Qt's data member 'QPointF
      QCRhiDistanceFieldGlyphCache::GlyphPosition::position' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QCRhiDistanceFieldGlyphCache::GlyphPosition. It keeps this
      object alive while it is held.
      """
      #  reads the data member QPointF
      #      QCRhiDistanceFieldGlyphCache::GlyphPosition::position
      address = self.uglySide.call(
          'ritual_get_28QCRhiDistanceFieldGlyphCache13GlyphPosition8positio'
          'n',
      )
      from ..QtCore import QPointF
      return QPointF._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @glyph.SET
    def _setGlyph(self, value: int) -> None:
      """
      Writes Qt's data member 'glyph_t
      QCRhiDistanceFieldGlyphCache::GlyphPosition::glyph'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('glyph', value, int)
      #  writes the data member glyph_t
      #      QCRhiDistanceFieldGlyphCache::GlyphPosition::glyph
      self.uglySide.call(
          'ritual_set_28QCRhiDistanceFieldGlyphCache13GlyphPosition5glyph',
          value,
      )

    @position.SET
    def _setPosition(self, value: QPointF) -> None:
      """
      Writes Qt's data member 'QPointF
      QCRhiDistanceFieldGlyphCache::GlyphPosition::position'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QPointF
      if not isinstance(value, QPointF):
        raise TypeException('position', value, QPointF)
      #  writes the data member QPointF
      #      QCRhiDistanceFieldGlyphCache::GlyphPosition::position
      self.uglySide.call(
          'ritual_set_28QCRhiDistanceFieldGlyphCache13GlyphPosition8positio'
          'n',
          self._valueOf(value, 'QPointF'),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> GlyphPosition:
      """
      Gives a new QCRhiDistanceFieldGlyphCache::GlyphPosition made by Qt's
      copy constructor: a C++ QCRhiDistanceFieldGlyphCache::GlyphPosition of
      its own, which Python owns, holding what this one holds.
      """
      return QCRhiDistanceFieldGlyphCache.GlyphPosition(self)

    def __deepcopy__(self, memo: dict) -> GlyphPosition:
      """As '__copy__': C++ copies a QCRhiDistanceFieldGlyphCache::GlyphPosition whole."""
      return QCRhiDistanceFieldGlyphCache.GlyphPosition(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QCRhiDistanceFieldGlyphCache::GlyphPosition::GlyphPosition()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcrhidistancefieldglyphcache-glyphposition.html
      """
      #  QCRhiDistanceFieldGlyphCache::GlyphPosition::GlyphPosition()
      self._noteCreation(
          QCRhiDistanceFieldGlyphCache.GlyphPosition,
          lambda: Rituals.callFrom(
              'QtCanvasPainter',
              'ritual_ZN28QCRhiDistanceFieldGlyphCache13GlyphPositionC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QCRhiDistanceFieldGlyphCache.GlyphPosition,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QCRhiDistanceFieldGlyphCache::GlyphPosition::GlyphPosition(const
      QCRhiDistanceFieldGlyphCache::GlyphPosition &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcrhidistancefieldglyphcache-glyphposition.html

      Parameters
      ----------

      other : QCRhiDistanceFieldGlyphCache.GlyphPosition
        Passed on as a value: Qt reads the C++
        QCRhiDistanceFieldGlyphCache::GlyphPosition, which stays Python's
        own.
      """
      #  QCRhiDistanceFieldGlyphCache::GlyphPosition::GlyphPosition(const
      #      QCRhiDistanceFieldGlyphCache::GlyphPosition &other)
      self._noteCreation(
          QCRhiDistanceFieldGlyphCache.GlyphPosition,
          lambda: Rituals.callFrom(
              'QtCanvasPainter',
              'ritual_ZN28QCRhiDistanceFieldGlyphCache13GlyphPositionC1ERKS'
              '0_',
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

  #  Qt's 'QList<QCRhiDistanceFieldGlyphCache::GlyphPosition>': the list of
  #  QCRhiDistanceFieldGlyphCache::GlyphPosition, which
  #  'QList[GlyphPosition]' gives. It is made here, so that there is one as
  #  soon as there can be a QCRhiDistanceFieldGlyphCache::GlyphPosition.
  QList.createSpecialization(
      GlyphPosition, 'value',
      make='ritual_list_make_QCRhiDistanceFieldGlyphCache__GlyphPosition',
      add='ritual_list_add_QCRhiDistanceFieldGlyphCache__GlyphPosition',
      size='ritual_list_size_QCRhiDistanceFieldGlyphCache__GlyphPosition',
      at='ritual_list_at_QCRhiDistanceFieldGlyphCache__GlyphPosition',
      drop='ritual_list_drop_QCRhiDistanceFieldGlyphCache__GlyphPosition',
  )

  class Metrics(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QCRhiDistanceFieldGlyphCache::Metrics: a plain
    Python object standing in front of one C++
    QCRhiDistanceFieldGlyphCache::Metrics.

    C++ hands a QCRhiDistanceFieldGlyphCache::Metrics around as a copy, so
    every C++ QCRhiDistanceFieldGlyphCache::Metrics behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QCRhiDistanceFieldGlyphCache::Metrics that has a
    ritual and that Python can call so far, 1 name in all: 'isNull'. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QCRhiDistanceFieldGlyphCache::Metrics that Python can read are
    attributes, 4 in all: 'width', 'height', 'baselineX', 'baselineY'; see
    the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QCRhiDistanceFieldGlyphCache::Metrics::~Metrics()': the
      destructor: Python removes its C++
      QCRhiDistanceFieldGlyphCache::Metrics by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QCRhiDistanceFieldGlyphCache::Metrics is created at the first
      use, not by 'QCRhiDistanceFieldGlyphCache::Metrics(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QCRhiDistanceFieldGlyphCache::Metrics back gives a
      copy the ritual made for Python, in a new cute
      QCRhiDistanceFieldGlyphCache::Metrics.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QCRhiDistanceFieldGlyphCache::Metrics'

    #  Qt's '~QCRhiDistanceFieldGlyphCache::Metrics()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QCRhiDistanceFieldGlyphCache::Metrics behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = 'ritual_ZN28QCRhiDistanceFieldGlyphCache7MetricsD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QCRhiDistanceFieldGlyphCache::Metrics, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    width = Field()
    height = Field()
    baselineX = Field()
    baselineY = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @width.GET
    def _getWidth(self) -> float:
      """
      Reads Qt's data member 'qreal
      QCRhiDistanceFieldGlyphCache::Metrics::width'.
      """
      #  reads the data member qreal
      #      QCRhiDistanceFieldGlyphCache::Metrics::width
      return self.uglySide.call(
          'ritual_get_28QCRhiDistanceFieldGlyphCache7Metrics5width',
      )

    @height.GET
    def _getHeight(self) -> float:
      """
      Reads Qt's data member 'qreal
      QCRhiDistanceFieldGlyphCache::Metrics::height'.
      """
      #  reads the data member qreal
      #      QCRhiDistanceFieldGlyphCache::Metrics::height
      return self.uglySide.call(
          'ritual_get_28QCRhiDistanceFieldGlyphCache7Metrics6height',
      )

    @baselineX.GET
    def _getBaselineX(self) -> float:
      """
      Reads Qt's data member 'qreal
      QCRhiDistanceFieldGlyphCache::Metrics::baselineX'.
      """
      #  reads the data member qreal
      #      QCRhiDistanceFieldGlyphCache::Metrics::baselineX
      return self.uglySide.call(
          'ritual_get_28QCRhiDistanceFieldGlyphCache7Metrics9baselineX',
      )

    @baselineY.GET
    def _getBaselineY(self) -> float:
      """
      Reads Qt's data member 'qreal
      QCRhiDistanceFieldGlyphCache::Metrics::baselineY'.
      """
      #  reads the data member qreal
      #      QCRhiDistanceFieldGlyphCache::Metrics::baselineY
      return self.uglySide.call(
          'ritual_get_28QCRhiDistanceFieldGlyphCache7Metrics9baselineY',
      )

    def isNull(self) -> bool:
      """
      Calls Qt's 'bool QCRhiDistanceFieldGlyphCache::Metrics::isNull()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcrhidistancefieldglyphcache-metrics.html#isNull
      """
      #  bool QCRhiDistanceFieldGlyphCache::Metrics::isNull() const
      return self.uglySide.call(
          'ritual_ZNK28QCRhiDistanceFieldGlyphCache7Metrics6isNullEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @width.SET
    def _setWidth(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QCRhiDistanceFieldGlyphCache::Metrics::width'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('width', value, int, float)
      #  writes the data member qreal
      #      QCRhiDistanceFieldGlyphCache::Metrics::width
      self.uglySide.call(
          'ritual_set_28QCRhiDistanceFieldGlyphCache7Metrics5width', value,
      )

    @height.SET
    def _setHeight(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QCRhiDistanceFieldGlyphCache::Metrics::height'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('height', value, int, float)
      #  writes the data member qreal
      #      QCRhiDistanceFieldGlyphCache::Metrics::height
      self.uglySide.call(
          'ritual_set_28QCRhiDistanceFieldGlyphCache7Metrics6height', value,
      )

    @baselineX.SET
    def _setBaselineX(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QCRhiDistanceFieldGlyphCache::Metrics::baselineX'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('baselineX', value, int, float)
      #  writes the data member qreal
      #      QCRhiDistanceFieldGlyphCache::Metrics::baselineX
      self.uglySide.call(
          'ritual_set_28QCRhiDistanceFieldGlyphCache7Metrics9baselineX',
          value,
      )

    @baselineY.SET
    def _setBaselineY(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QCRhiDistanceFieldGlyphCache::Metrics::baselineY'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('baselineY', value, int, float)
      #  writes the data member qreal
      #      QCRhiDistanceFieldGlyphCache::Metrics::baselineY
      self.uglySide.call(
          'ritual_set_28QCRhiDistanceFieldGlyphCache7Metrics9baselineY',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Metrics:
      """
      Gives a new QCRhiDistanceFieldGlyphCache::Metrics made by Qt's copy
      constructor: a C++ QCRhiDistanceFieldGlyphCache::Metrics of its own,
      which Python owns, holding what this one holds.
      """
      return QCRhiDistanceFieldGlyphCache.Metrics(self)

    def __deepcopy__(self, memo: dict) -> Metrics:
      """As '__copy__': C++ copies a QCRhiDistanceFieldGlyphCache::Metrics whole."""
      return QCRhiDistanceFieldGlyphCache.Metrics(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QCRhiDistanceFieldGlyphCache::Metrics::Metrics()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcrhidistancefieldglyphcache-metrics.html
      """
      #  QCRhiDistanceFieldGlyphCache::Metrics::Metrics()
      self._noteCreation(
          QCRhiDistanceFieldGlyphCache.Metrics, lambda: Rituals.callFrom(
              'QtCanvasPainter',
              'ritual_ZN28QCRhiDistanceFieldGlyphCache7MetricsC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QCRhiDistanceFieldGlyphCache.Metrics) -> None:
      """
      Notes what was given, for Qt's
      'QCRhiDistanceFieldGlyphCache::Metrics::Metrics(const
      QCRhiDistanceFieldGlyphCache::Metrics &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcrhidistancefieldglyphcache-metrics.html

      Parameters
      ----------

      other : QCRhiDistanceFieldGlyphCache.Metrics
        Passed on as a value: Qt reads the C++
        QCRhiDistanceFieldGlyphCache::Metrics, which stays Python's own.
      """
      #  QCRhiDistanceFieldGlyphCache::Metrics::Metrics(const
      #      QCRhiDistanceFieldGlyphCache::Metrics &other)
      self._noteCreation(
          QCRhiDistanceFieldGlyphCache.Metrics, lambda: Rituals.callFrom(
              'QtCanvasPainter',
              'ritual_ZN28QCRhiDistanceFieldGlyphCache7MetricsC1ERKS0_',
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

  class ReferenceFont(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QCRhiDistanceFieldGlyphCache::ReferenceFont: a
    plain Python object standing in front of one C++
    QCRhiDistanceFieldGlyphCache::ReferenceFont.

    C++ hands a QCRhiDistanceFieldGlyphCache::ReferenceFont around as a copy,
    so every C++ QCRhiDistanceFieldGlyphCache::ReferenceFont behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QCRhiDistanceFieldGlyphCache::ReferenceFont yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QCRhiDistanceFieldGlyphCache::ReferenceFont that Python can read are
    attributes, 4 in all: 'mutatedFont', 'pixelSize',
    'doubleGlyphResolution', 'glyphCount'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QCRhiDistanceFieldGlyphCache::ReferenceFont::~ReferenceFont()':
      the destructor: Python removes its C++
      QCRhiDistanceFieldGlyphCache::ReferenceFont by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QCRhiDistanceFieldGlyphCache::ReferenceFont is created at the
      first use, not by 'QCRhiDistanceFieldGlyphCache::ReferenceFont(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QCRhiDistanceFieldGlyphCache::ReferenceFont back
      gives a copy the ritual made for Python, in a new cute
      QCRhiDistanceFieldGlyphCache::ReferenceFont.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QCRhiDistanceFieldGlyphCache::ReferenceFont'

    #  Qt's '~QCRhiDistanceFieldGlyphCache::ReferenceFont()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QCRhiDistanceFieldGlyphCache::ReferenceFont behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN28QCRhiDistanceFieldGlyphCache13ReferenceFontD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QCRhiDistanceFieldGlyphCache::ReferenceFont,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    mutatedFont = Field()
    pixelSize = Field()
    doubleGlyphResolution = Field()
    glyphCount = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @mutatedFont.GET
    def _getMutatedFont(self) -> QRawFont:
      """
      Reads Qt's data member 'QRawFont
      QCRhiDistanceFieldGlyphCache::ReferenceFont::mutatedFont' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QCRhiDistanceFieldGlyphCache::ReferenceFont. It keeps
      this object alive while it is held.
      """
      #  reads the data member QRawFont
      #      QCRhiDistanceFieldGlyphCache::ReferenceFont::mutatedFont
      address = self.uglySide.call(
          'ritual_get_28QCRhiDistanceFieldGlyphCache13ReferenceFont11mutate'
          'dFont',
      )
      from ..QtGui import QRawFont
      return QRawFont._cuteInside(address, self)

    @pixelSize.GET
    def _getPixelSize(self) -> float:
      """
      Reads Qt's data member 'qreal
      QCRhiDistanceFieldGlyphCache::ReferenceFont::pixelSize'.
      """
      #  reads the data member qreal
      #      QCRhiDistanceFieldGlyphCache::ReferenceFont::pixelSize
      return self.uglySide.call(
          'ritual_get_28QCRhiDistanceFieldGlyphCache13ReferenceFont9pixelSi'
          'ze',
      )

    @doubleGlyphResolution.GET
    def _getDoubleGlyphResolution(self) -> bool:
      """
      Reads Qt's data member 'bool
      QCRhiDistanceFieldGlyphCache::ReferenceFont::doubleGlyphResolution'.
      """
      #  reads the data member bool
      #      QCRhiDistanceFieldGlyphCache::ReferenceFont::
      #      doubleGlyphResolution
      return self.uglySide.call(
          'ritual_get_28QCRhiDistanceFieldGlyphCache13ReferenceFont21double'
          'GlyphResolution',
      )

    @glyphCount.GET
    def _getGlyphCount(self) -> int:
      """
      Reads Qt's data member 'int
      QCRhiDistanceFieldGlyphCache::ReferenceFont::glyphCount'.
      """
      #  reads the data member int
      #      QCRhiDistanceFieldGlyphCache::ReferenceFont::glyphCount
      return self.uglySide.call(
          'ritual_get_28QCRhiDistanceFieldGlyphCache13ReferenceFont10glyphC'
          'ount',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @mutatedFont.SET
    def _setMutatedFont(self, value: QRawFont) -> None:
      """
      Writes Qt's data member 'QRawFont
      QCRhiDistanceFieldGlyphCache::ReferenceFont::mutatedFont'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRawFont
      if not isinstance(value, QRawFont):
        raise TypeException('mutatedFont', value, QRawFont)
      #  writes the data member QRawFont
      #      QCRhiDistanceFieldGlyphCache::ReferenceFont::mutatedFont
      self.uglySide.call(
          'ritual_set_28QCRhiDistanceFieldGlyphCache13ReferenceFont11mutate'
          'dFont',
          self._valueOf(value),
      )

    @pixelSize.SET
    def _setPixelSize(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QCRhiDistanceFieldGlyphCache::ReferenceFont::pixelSize'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('pixelSize', value, int, float)
      #  writes the data member qreal
      #      QCRhiDistanceFieldGlyphCache::ReferenceFont::pixelSize
      self.uglySide.call(
          'ritual_set_28QCRhiDistanceFieldGlyphCache13ReferenceFont9pixelSi'
          'ze',
          value,
      )

    @doubleGlyphResolution.SET
    def _setDoubleGlyphResolution(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QCRhiDistanceFieldGlyphCache::ReferenceFont::doubleGlyphResolution'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('doubleGlyphResolution', value, bool)
      #  writes the data member bool
      #      QCRhiDistanceFieldGlyphCache::ReferenceFont::
      #      doubleGlyphResolution
      self.uglySide.call(
          'ritual_set_28QCRhiDistanceFieldGlyphCache13ReferenceFont21double'
          'GlyphResolution',
          value,
      )

    @glyphCount.SET
    def _setGlyphCount(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QCRhiDistanceFieldGlyphCache::ReferenceFont::glyphCount'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('glyphCount', value, int)
      #  writes the data member int
      #      QCRhiDistanceFieldGlyphCache::ReferenceFont::glyphCount
      self.uglySide.call(
          'ritual_set_28QCRhiDistanceFieldGlyphCache13ReferenceFont10glyphC'
          'ount',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ReferenceFont:
      """
      Gives a new QCRhiDistanceFieldGlyphCache::ReferenceFont made by Qt's
      copy constructor: a C++ QCRhiDistanceFieldGlyphCache::ReferenceFont of
      its own, which Python owns, holding what this one holds.
      """
      return QCRhiDistanceFieldGlyphCache.ReferenceFont(self)

    def __deepcopy__(self, memo: dict) -> ReferenceFont:
      """As '__copy__': C++ copies a QCRhiDistanceFieldGlyphCache::ReferenceFont whole."""
      return QCRhiDistanceFieldGlyphCache.ReferenceFont(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QCRhiDistanceFieldGlyphCache::ReferenceFont::ReferenceFont()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcrhidistancefieldglyphcache-referencefont.html
      """
      #  QCRhiDistanceFieldGlyphCache::ReferenceFont::ReferenceFont()
      self._noteCreation(
          QCRhiDistanceFieldGlyphCache.ReferenceFont,
          lambda: Rituals.callFrom(
              'QtCanvasPainter',
              'ritual_ZN28QCRhiDistanceFieldGlyphCache13ReferenceFontC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QCRhiDistanceFieldGlyphCache.ReferenceFont,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QCRhiDistanceFieldGlyphCache::ReferenceFont::ReferenceFont(const
      QCRhiDistanceFieldGlyphCache::ReferenceFont &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcrhidistancefieldglyphcache-referencefont.html

      Parameters
      ----------

      other : QCRhiDistanceFieldGlyphCache.ReferenceFont
        Passed on as a value: Qt reads the C++
        QCRhiDistanceFieldGlyphCache::ReferenceFont, which stays Python's
        own.
      """
      #  QCRhiDistanceFieldGlyphCache::ReferenceFont::ReferenceFont(const
      #      QCRhiDistanceFieldGlyphCache::ReferenceFont &other)
      self._noteCreation(
          QCRhiDistanceFieldGlyphCache.ReferenceFont,
          lambda: Rituals.callFrom(
              'QtCanvasPainter',
              'ritual_ZN28QCRhiDistanceFieldGlyphCache13ReferenceFontC1ERKS'
              '0_',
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

  class TexCoord(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QCRhiDistanceFieldGlyphCache::TexCoord: a plain
    Python object standing in front of one C++
    QCRhiDistanceFieldGlyphCache::TexCoord.

    C++ hands a QCRhiDistanceFieldGlyphCache::TexCoord around as a copy, so
    every C++ QCRhiDistanceFieldGlyphCache::TexCoord behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QCRhiDistanceFieldGlyphCache::TexCoord that has a
    ritual and that Python can call so far, 2 names in all: 'isNull',
    'isValid'. It can be made from Python, in 2 ways; see '__init__'. The
    data members of Qt's QCRhiDistanceFieldGlyphCache::TexCoord that Python
    can read are attributes, 6 in all: 'x', 'y', 'width', 'height',
    'xMargin', 'yMargin'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QCRhiDistanceFieldGlyphCache::TexCoord::~TexCoord()': the
      destructor: Python removes its C++
      QCRhiDistanceFieldGlyphCache::TexCoord by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QCRhiDistanceFieldGlyphCache::TexCoord is created at the first
      use, not by 'QCRhiDistanceFieldGlyphCache::TexCoord(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QCRhiDistanceFieldGlyphCache::TexCoord back gives a
      copy the ritual made for Python, in a new cute
      QCRhiDistanceFieldGlyphCache::TexCoord.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QCRhiDistanceFieldGlyphCache::TexCoord'

    #  Qt's '~QCRhiDistanceFieldGlyphCache::TexCoord()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QCRhiDistanceFieldGlyphCache::TexCoord behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN28QCRhiDistanceFieldGlyphCache8TexCoordD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QCRhiDistanceFieldGlyphCache::TexCoord, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    x = Field()
    y = Field()
    width = Field()
    height = Field()
    xMargin = Field()
    yMargin = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @x.GET
    def _getX(self) -> float:
      """
      Reads Qt's data member 'qreal
      QCRhiDistanceFieldGlyphCache::TexCoord::x'.
      """
      #  reads the data member qreal
      #      QCRhiDistanceFieldGlyphCache::TexCoord::x
      return self.uglySide.call(
          'ritual_get_28QCRhiDistanceFieldGlyphCache8TexCoord1x',
      )

    @y.GET
    def _getY(self) -> float:
      """
      Reads Qt's data member 'qreal
      QCRhiDistanceFieldGlyphCache::TexCoord::y'.
      """
      #  reads the data member qreal
      #      QCRhiDistanceFieldGlyphCache::TexCoord::y
      return self.uglySide.call(
          'ritual_get_28QCRhiDistanceFieldGlyphCache8TexCoord1y',
      )

    @width.GET
    def _getWidth(self) -> float:
      """
      Reads Qt's data member 'qreal
      QCRhiDistanceFieldGlyphCache::TexCoord::width'.
      """
      #  reads the data member qreal
      #      QCRhiDistanceFieldGlyphCache::TexCoord::width
      return self.uglySide.call(
          'ritual_get_28QCRhiDistanceFieldGlyphCache8TexCoord5width',
      )

    @height.GET
    def _getHeight(self) -> float:
      """
      Reads Qt's data member 'qreal
      QCRhiDistanceFieldGlyphCache::TexCoord::height'.
      """
      #  reads the data member qreal
      #      QCRhiDistanceFieldGlyphCache::TexCoord::height
      return self.uglySide.call(
          'ritual_get_28QCRhiDistanceFieldGlyphCache8TexCoord6height',
      )

    @xMargin.GET
    def _getXMargin(self) -> float:
      """
      Reads Qt's data member 'qreal
      QCRhiDistanceFieldGlyphCache::TexCoord::xMargin'.
      """
      #  reads the data member qreal
      #      QCRhiDistanceFieldGlyphCache::TexCoord::xMargin
      return self.uglySide.call(
          'ritual_get_28QCRhiDistanceFieldGlyphCache8TexCoord7xMargin',
      )

    @yMargin.GET
    def _getYMargin(self) -> float:
      """
      Reads Qt's data member 'qreal
      QCRhiDistanceFieldGlyphCache::TexCoord::yMargin'.
      """
      #  reads the data member qreal
      #      QCRhiDistanceFieldGlyphCache::TexCoord::yMargin
      return self.uglySide.call(
          'ritual_get_28QCRhiDistanceFieldGlyphCache8TexCoord7yMargin',
      )

    def isNull(self) -> bool:
      """
      Calls Qt's 'bool QCRhiDistanceFieldGlyphCache::TexCoord::isNull()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcrhidistancefieldglyphcache-texcoord.html
      """
      #  bool QCRhiDistanceFieldGlyphCache::TexCoord::isNull() const
      return self.uglySide.call(
          'ritual_ZNK28QCRhiDistanceFieldGlyphCache8TexCoord6isNullEv',
      )

    def isValid(self) -> bool:
      """
      Calls Qt's 'bool QCRhiDistanceFieldGlyphCache::TexCoord::isValid()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcrhidistancefieldglyphcache-texcoord.html
      """
      #  bool QCRhiDistanceFieldGlyphCache::TexCoord::isValid() const
      return self.uglySide.call(
          'ritual_ZNK28QCRhiDistanceFieldGlyphCache8TexCoord7isValidEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @x.SET
    def _setX(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QCRhiDistanceFieldGlyphCache::TexCoord::x'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('x', value, int, float)
      #  writes the data member qreal
      #      QCRhiDistanceFieldGlyphCache::TexCoord::x
      self.uglySide.call(
          'ritual_set_28QCRhiDistanceFieldGlyphCache8TexCoord1x', value,
      )

    @y.SET
    def _setY(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QCRhiDistanceFieldGlyphCache::TexCoord::y'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('y', value, int, float)
      #  writes the data member qreal
      #      QCRhiDistanceFieldGlyphCache::TexCoord::y
      self.uglySide.call(
          'ritual_set_28QCRhiDistanceFieldGlyphCache8TexCoord1y', value,
      )

    @width.SET
    def _setWidth(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QCRhiDistanceFieldGlyphCache::TexCoord::width'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('width', value, int, float)
      #  writes the data member qreal
      #      QCRhiDistanceFieldGlyphCache::TexCoord::width
      self.uglySide.call(
          'ritual_set_28QCRhiDistanceFieldGlyphCache8TexCoord5width', value,
      )

    @height.SET
    def _setHeight(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QCRhiDistanceFieldGlyphCache::TexCoord::height'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('height', value, int, float)
      #  writes the data member qreal
      #      QCRhiDistanceFieldGlyphCache::TexCoord::height
      self.uglySide.call(
          'ritual_set_28QCRhiDistanceFieldGlyphCache8TexCoord6height', value,
      )

    @xMargin.SET
    def _setXMargin(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QCRhiDistanceFieldGlyphCache::TexCoord::xMargin'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('xMargin', value, int, float)
      #  writes the data member qreal
      #      QCRhiDistanceFieldGlyphCache::TexCoord::xMargin
      self.uglySide.call(
          'ritual_set_28QCRhiDistanceFieldGlyphCache8TexCoord7xMargin',
          value,
      )

    @yMargin.SET
    def _setYMargin(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QCRhiDistanceFieldGlyphCache::TexCoord::yMargin'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('yMargin', value, int, float)
      #  writes the data member qreal
      #      QCRhiDistanceFieldGlyphCache::TexCoord::yMargin
      self.uglySide.call(
          'ritual_set_28QCRhiDistanceFieldGlyphCache8TexCoord7yMargin',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TexCoord:
      """
      Gives a new QCRhiDistanceFieldGlyphCache::TexCoord made by Qt's copy
      constructor: a C++ QCRhiDistanceFieldGlyphCache::TexCoord of its own,
      which Python owns, holding what this one holds.
      """
      return QCRhiDistanceFieldGlyphCache.TexCoord(self)

    def __deepcopy__(self, memo: dict) -> TexCoord:
      """As '__copy__': C++ copies a QCRhiDistanceFieldGlyphCache::TexCoord whole."""
      return QCRhiDistanceFieldGlyphCache.TexCoord(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QCRhiDistanceFieldGlyphCache::TexCoord::TexCoord()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcrhidistancefieldglyphcache-texcoord.html
      """
      #  QCRhiDistanceFieldGlyphCache::TexCoord::TexCoord()
      self._noteCreation(
          QCRhiDistanceFieldGlyphCache.TexCoord, lambda: Rituals.callFrom(
              'QtCanvasPainter',
              'ritual_ZN28QCRhiDistanceFieldGlyphCache8TexCoordC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QCRhiDistanceFieldGlyphCache.TexCoord) -> None:
      """
      Notes what was given, for Qt's
      'QCRhiDistanceFieldGlyphCache::TexCoord::TexCoord(const
      QCRhiDistanceFieldGlyphCache::TexCoord &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcrhidistancefieldglyphcache-texcoord.html

      Parameters
      ----------

      other : QCRhiDistanceFieldGlyphCache.TexCoord
        Passed on as a value: Qt reads the C++
        QCRhiDistanceFieldGlyphCache::TexCoord, which stays Python's own.
      """
      #  QCRhiDistanceFieldGlyphCache::TexCoord::TexCoord(const
      #      QCRhiDistanceFieldGlyphCache::TexCoord &other)
      self._noteCreation(
          QCRhiDistanceFieldGlyphCache.TexCoord, lambda: Rituals.callFrom(
              'QtCanvasPainter',
              'ritual_ZN28QCRhiDistanceFieldGlyphCache8TexCoordC1ERKS0_',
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

  class TextureInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QCRhiDistanceFieldGlyphCache::TextureInfo: a plain
    Python object standing in front of one C++
    QCRhiDistanceFieldGlyphCache::TextureInfo.

    C++ hands a QCRhiDistanceFieldGlyphCache::TextureInfo around as a copy,
    so every C++ QCRhiDistanceFieldGlyphCache::TextureInfo behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QCRhiDistanceFieldGlyphCache::TextureInfo that has
    a ritual and that Python can call so far, 1 name in all: '__eq__'. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QCRhiDistanceFieldGlyphCache::TextureInfo that Python can read are
    attributes, 5 in all: 'texture', 'size', 'allocatedArea', 'image',
    'padding'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QCRhiDistanceFieldGlyphCache::TextureInfo::~TextureInfo()': the
      destructor: Python removes its C++
      QCRhiDistanceFieldGlyphCache::TextureInfo by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QCRhiDistanceFieldGlyphCache::TextureInfo is created at the
      first use, not by 'QCRhiDistanceFieldGlyphCache::TextureInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QCRhiDistanceFieldGlyphCache::TextureInfo back
      gives a copy the ritual made for Python, in a new cute
      QCRhiDistanceFieldGlyphCache::TextureInfo.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QRect = WAIT['QRect']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QCRhiDistanceFieldGlyphCache::TextureInfo'

    #  What C++ makes a QCRhiDistanceFieldGlyphCache::TextureInfo of,
    #  unasked, where a QCRhiDistanceFieldGlyphCache::TextureInfo is taken:
    #  the one argument of each constructor Qt does not declare 'explicit'. A
    #  call given one of these where a
    #  QCRhiDistanceFieldGlyphCache::TextureInfo is taken makes one of it;
    #  see 'CuteSpace'.
    __implicit_from__ = ('QRect',)

    #  Qt's '~QCRhiDistanceFieldGlyphCache::TextureInfo()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QCRhiDistanceFieldGlyphCache::TextureInfo behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN28QCRhiDistanceFieldGlyphCache11TextureInfoD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QCRhiDistanceFieldGlyphCache::TextureInfo,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    texture = Field()
    size = Field()
    allocatedArea = Field()
    image = Field()
    padding = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @texture.GET
    def _getTexture(self) -> Optional[QRhiTexture]:
      """
      Reads Qt's data member 'QRhiTexture *
      QCRhiDistanceFieldGlyphCache::TextureInfo::texture'.
      """
      #  reads the data member QRhiTexture *
      #      QCRhiDistanceFieldGlyphCache::TextureInfo::texture
      address = self.uglySide.call(
          'ritual_get_28QCRhiDistanceFieldGlyphCache11TextureInfo7texture',
      )
      from ..QtGui import QRhiTexture
      return QRhiTexture._cuteAt(address)

    @size.GET
    def _getSize(self) -> QSize:
      """
      Reads Qt's data member 'QSize
      QCRhiDistanceFieldGlyphCache::TextureInfo::size' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QCRhiDistanceFieldGlyphCache::TextureInfo. It keeps this
      object alive while it is held.
      """
      #  reads the data member QSize
      #      QCRhiDistanceFieldGlyphCache::TextureInfo::size
      address = self.uglySide.call(
          'ritual_get_28QCRhiDistanceFieldGlyphCache11TextureInfo4size',
      )
      from ..QtCore import QSize
      return QSize._cuteInside(address, self)

    @allocatedArea.GET
    def _getAllocatedArea(self) -> QRect:
      """
      Reads Qt's data member 'QRect
      QCRhiDistanceFieldGlyphCache::TextureInfo::allocatedArea' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QCRhiDistanceFieldGlyphCache::TextureInfo. It keeps
      this object alive while it is held.
      """
      #  reads the data member QRect
      #      QCRhiDistanceFieldGlyphCache::TextureInfo::allocatedArea
      address = self.uglySide.call(
          'ritual_get_28QCRhiDistanceFieldGlyphCache11TextureInfo13allocate'
          'dArea',
      )
      from ..QtCore import QRect
      return QRect._cuteInside(address, self)

    @image.GET
    def _getImage(self) -> QDistanceField:
      """
      Reads Qt's data member 'QDistanceField
      QCRhiDistanceFieldGlyphCache::TextureInfo::image' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QCRhiDistanceFieldGlyphCache::TextureInfo. It keeps this
      object alive while it is held.
      """
      #  reads the data member QDistanceField
      #      QCRhiDistanceFieldGlyphCache::TextureInfo::image
      address = self.uglySide.call(
          'ritual_get_28QCRhiDistanceFieldGlyphCache11TextureInfo5image',
      )
      from ..QtGui import QDistanceField
      return QDistanceField._cuteInside(address, self)

    @padding.GET
    def _getPadding(self) -> int:
      """
      Reads Qt's data member 'int
      QCRhiDistanceFieldGlyphCache::TextureInfo::padding'.
      """
      #  reads the data member int
      #      QCRhiDistanceFieldGlyphCache::TextureInfo::padding
      return self.uglySide.call(
          'ritual_get_28QCRhiDistanceFieldGlyphCache11TextureInfo7padding',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @texture.SET
    def _setTexture(self, value: QRhiTexture) -> None:
      """
      Writes Qt's data member 'QRhiTexture *
      QCRhiDistanceFieldGlyphCache::TextureInfo::texture'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiTexture
      if not isinstance(value, (QRhiTexture, NoneType)):
        raise TypeException('texture', value, QRhiTexture, NoneType)
      #  writes the data member QRhiTexture *
      #      QCRhiDistanceFieldGlyphCache::TextureInfo::texture
      self.uglySide.call(
          'ritual_set_28QCRhiDistanceFieldGlyphCache11TextureInfo7texture',
          self._addressOf(value),
      )

    @size.SET
    def _setSize(self, value: QSize) -> None:
      """
      Writes Qt's data member 'QSize
      QCRhiDistanceFieldGlyphCache::TextureInfo::size'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QSize
      if not isinstance(value, QSize):
        raise TypeException('size', value, QSize)
      #  writes the data member QSize
      #      QCRhiDistanceFieldGlyphCache::TextureInfo::size
      self.uglySide.call(
          'ritual_set_28QCRhiDistanceFieldGlyphCache11TextureInfo4size',
          self._valueOf(value),
      )

    @allocatedArea.SET
    def _setAllocatedArea(self, value: QRect) -> None:
      """
      Writes Qt's data member 'QRect
      QCRhiDistanceFieldGlyphCache::TextureInfo::allocatedArea'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QRect
      if not isinstance(value, QRect):
        raise TypeException('allocatedArea', value, QRect)
      #  writes the data member QRect
      #      QCRhiDistanceFieldGlyphCache::TextureInfo::allocatedArea
      self.uglySide.call(
          'ritual_set_28QCRhiDistanceFieldGlyphCache11TextureInfo13allocate'
          'dArea',
          self._valueOf(value),
      )

    @image.SET
    def _setImage(self, value: QDistanceField) -> None:
      """
      Writes Qt's data member 'QDistanceField
      QCRhiDistanceFieldGlyphCache::TextureInfo::image'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QDistanceField
      if not isinstance(value, QDistanceField):
        raise TypeException('image', value, QDistanceField)
      #  writes the data member QDistanceField
      #      QCRhiDistanceFieldGlyphCache::TextureInfo::image
      self.uglySide.call(
          'ritual_set_28QCRhiDistanceFieldGlyphCache11TextureInfo5image',
          self._valueOf(value),
      )

    @padding.SET
    def _setPadding(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QCRhiDistanceFieldGlyphCache::TextureInfo::padding'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('padding', value, int)
      #  writes the data member int
      #      QCRhiDistanceFieldGlyphCache::TextureInfo::padding
      self.uglySide.call(
          'ritual_set_28QCRhiDistanceFieldGlyphCache11TextureInfo7padding',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TextureInfo:
      """
      Gives a new QCRhiDistanceFieldGlyphCache::TextureInfo made by Qt's copy
      constructor: a C++ QCRhiDistanceFieldGlyphCache::TextureInfo of its
      own, which Python owns, holding what this one holds.
      """
      return QCRhiDistanceFieldGlyphCache.TextureInfo(self)

    def __deepcopy__(self, memo: dict) -> TextureInfo:
      """As '__copy__': C++ copies a QCRhiDistanceFieldGlyphCache::TextureInfo whole."""
      return QCRhiDistanceFieldGlyphCache.TextureInfo(self)

    @overload(THIS)
    def __eq__(
        self,
        other: QCRhiDistanceFieldGlyphCache.TextureInfo,
    ) -> bool:
      """
      Calls Qt's 'bool
      QCRhiDistanceFieldGlyphCache::TextureInfo::operator==(const TextureInfo
      &other) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcrhidistancefieldglyphcache-textureinfo.html

      Parameters
      ----------

      other : QCRhiDistanceFieldGlyphCache.TextureInfo
        Passed on as a value: Qt reads the C++
        QCRhiDistanceFieldGlyphCache::TextureInfo, which stays Python's own.
      """
      #  bool QCRhiDistanceFieldGlyphCache::TextureInfo::operator==(const
      #      TextureInfo &other) const
      return self.uglySide.call(
          'ritual_ZNK28QCRhiDistanceFieldGlyphCache11TextureInfoeqERKS0_',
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
    @overload(QRect)
    def __init__(self, preallocRect: Optional[QRect] = None) -> None:
      """
      Notes what was given, for Qt's
      'QCRhiDistanceFieldGlyphCache::TextureInfo::TextureInfo(const QRect
      &preallocRect)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcrhidistancefieldglyphcache-textureinfo.html

      Parameters
      ----------

      preallocRect : Optional[QRect]
        Passed on as a value: Qt reads the C++ QRect, which stays Python's
        own. May be left out, as in Qt: a new 'QRect()' is then passed on.
      """
      #  QCRhiDistanceFieldGlyphCache::TextureInfo::TextureInfo(const QRect
      #      &preallocRect)
      if preallocRect is None:
        from ..QtCore import QRect
        preallocRect = QRect()
      self._noteCreation(
          QCRhiDistanceFieldGlyphCache.TextureInfo, lambda: Rituals.callFrom(
              'QtCanvasPainter',
              'ritual_ZN28QCRhiDistanceFieldGlyphCache11TextureInfoC1ERK5QR'
              'ect',
              self._valueOf(preallocRect),
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QCRhiDistanceFieldGlyphCache.TextureInfo,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QCRhiDistanceFieldGlyphCache::TextureInfo::TextureInfo(const
      QCRhiDistanceFieldGlyphCache::TextureInfo &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcrhidistancefieldglyphcache-textureinfo.html

      Parameters
      ----------

      other : QCRhiDistanceFieldGlyphCache.TextureInfo
        Passed on as a value: Qt reads the C++
        QCRhiDistanceFieldGlyphCache::TextureInfo, which stays Python's own.
      """
      #  QCRhiDistanceFieldGlyphCache::TextureInfo::TextureInfo(const
      #      QCRhiDistanceFieldGlyphCache::TextureInfo &other)
      self._noteCreation(
          QCRhiDistanceFieldGlyphCache.TextureInfo, lambda: Rituals.callFrom(
              'QtCanvasPainter',
              'ritual_ZN28QCRhiDistanceFieldGlyphCache11TextureInfoC1ERKS0_',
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

  #  Qt's 'QList<QCRhiDistanceFieldGlyphCache::TextureInfo>': the list of
  #  QCRhiDistanceFieldGlyphCache::TextureInfo, which 'QList[TextureInfo]'
  #  gives. It is made here, so that there is one as soon as there can be a
  #  QCRhiDistanceFieldGlyphCache::TextureInfo.
  QList.createSpecialization(
      TextureInfo, 'value',
      make='ritual_list_make_QCRhiDistanceFieldGlyphCache__TextureInfo',
      add='ritual_list_add_QCRhiDistanceFieldGlyphCache__TextureInfo',
      size='ritual_list_size_QCRhiDistanceFieldGlyphCache__TextureInfo',
      at='ritual_list_at_QCRhiDistanceFieldGlyphCache__TextureInfo',
      drop='ritual_list_drop_QCRhiDistanceFieldGlyphCache__TextureInfo',
  )

  class TexturedPoint2D(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QCRhiDistanceFieldGlyphCache::TexturedPoint2D: a
    plain Python object standing in front of one C++
    QCRhiDistanceFieldGlyphCache::TexturedPoint2D.

    C++ hands a QCRhiDistanceFieldGlyphCache::TexturedPoint2D around as a
    copy, so every C++ QCRhiDistanceFieldGlyphCache::TexturedPoint2D behind a
    cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QCRhiDistanceFieldGlyphCache::TexturedPoint2D that
    has a ritual and that Python can call so far, 1 name in all: 'set'. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QCRhiDistanceFieldGlyphCache::TexturedPoint2D that Python can read
    are attributes, 4 in all: 'x', 'y', 'tx', 'ty'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QCRhiDistanceFieldGlyphCache::TexturedPoint2D::~TexturedPoint2D()':
      the destructor: Python removes its C++
      QCRhiDistanceFieldGlyphCache::TexturedPoint2D by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QCRhiDistanceFieldGlyphCache::TexturedPoint2D is created at the
      first use, not by 'QCRhiDistanceFieldGlyphCache::TexturedPoint2D(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QCRhiDistanceFieldGlyphCache::TexturedPoint2D back
      gives a copy the ritual made for Python, in a new cute
      QCRhiDistanceFieldGlyphCache::TexturedPoint2D.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QCRhiDistanceFieldGlyphCache::TexturedPoint2D'

    #  Qt's '~QCRhiDistanceFieldGlyphCache::TexturedPoint2D()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QCRhiDistanceFieldGlyphCache::TexturedPoint2D behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN28QCRhiDistanceFieldGlyphCache15TexturedPoint2DD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QCRhiDistanceFieldGlyphCache::TexturedPoint2D, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    x = Field()
    y = Field()
    tx = Field()
    ty = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @x.GET
    def _getX(self) -> float:
      """
      Reads Qt's data member 'float
      QCRhiDistanceFieldGlyphCache::TexturedPoint2D::x'.
      """
      #  reads the data member float
      #      QCRhiDistanceFieldGlyphCache::TexturedPoint2D::x
      return self.uglySide.call(
          'ritual_get_28QCRhiDistanceFieldGlyphCache15TexturedPoint2D1x',
      )

    @y.GET
    def _getY(self) -> float:
      """
      Reads Qt's data member 'float
      QCRhiDistanceFieldGlyphCache::TexturedPoint2D::y'.
      """
      #  reads the data member float
      #      QCRhiDistanceFieldGlyphCache::TexturedPoint2D::y
      return self.uglySide.call(
          'ritual_get_28QCRhiDistanceFieldGlyphCache15TexturedPoint2D1y',
      )

    @tx.GET
    def _getTx(self) -> float:
      """
      Reads Qt's data member 'float
      QCRhiDistanceFieldGlyphCache::TexturedPoint2D::tx'.
      """
      #  reads the data member float
      #      QCRhiDistanceFieldGlyphCache::TexturedPoint2D::tx
      return self.uglySide.call(
          'ritual_get_28QCRhiDistanceFieldGlyphCache15TexturedPoint2D2tx',
      )

    @ty.GET
    def _getTy(self) -> float:
      """
      Reads Qt's data member 'float
      QCRhiDistanceFieldGlyphCache::TexturedPoint2D::ty'.
      """
      #  reads the data member float
      #      QCRhiDistanceFieldGlyphCache::TexturedPoint2D::ty
      return self.uglySide.call(
          'ritual_get_28QCRhiDistanceFieldGlyphCache15TexturedPoint2D2ty',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @x.SET
    def _setX(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QCRhiDistanceFieldGlyphCache::TexturedPoint2D::x'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('x', value, int, float)
      #  writes the data member float
      #      QCRhiDistanceFieldGlyphCache::TexturedPoint2D::x
      self.uglySide.call(
          'ritual_set_28QCRhiDistanceFieldGlyphCache15TexturedPoint2D1x',
          value,
      )

    @y.SET
    def _setY(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QCRhiDistanceFieldGlyphCache::TexturedPoint2D::y'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('y', value, int, float)
      #  writes the data member float
      #      QCRhiDistanceFieldGlyphCache::TexturedPoint2D::y
      self.uglySide.call(
          'ritual_set_28QCRhiDistanceFieldGlyphCache15TexturedPoint2D1y',
          value,
      )

    @tx.SET
    def _setTx(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QCRhiDistanceFieldGlyphCache::TexturedPoint2D::tx'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('tx', value, int, float)
      #  writes the data member float
      #      QCRhiDistanceFieldGlyphCache::TexturedPoint2D::tx
      self.uglySide.call(
          'ritual_set_28QCRhiDistanceFieldGlyphCache15TexturedPoint2D2tx',
          value,
      )

    @ty.SET
    def _setTy(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QCRhiDistanceFieldGlyphCache::TexturedPoint2D::ty'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('ty', value, int, float)
      #  writes the data member float
      #      QCRhiDistanceFieldGlyphCache::TexturedPoint2D::ty
      self.uglySide.call(
          'ritual_set_28QCRhiDistanceFieldGlyphCache15TexturedPoint2D2ty',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TexturedPoint2D:
      """
      Gives a new QCRhiDistanceFieldGlyphCache::TexturedPoint2D made by Qt's
      copy constructor: a C++ QCRhiDistanceFieldGlyphCache::TexturedPoint2D
      of its own, which Python owns, holding what this one holds.
      """
      return QCRhiDistanceFieldGlyphCache.TexturedPoint2D(self)

    def __deepcopy__(self, memo: dict) -> TexturedPoint2D:
      """As '__copy__': C++ copies a QCRhiDistanceFieldGlyphCache::TexturedPoint2D whole."""
      return QCRhiDistanceFieldGlyphCache.TexturedPoint2D(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QCRhiDistanceFieldGlyphCache::TexturedPoint2D::TexturedPoint2D()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcrhidistancefieldglyphcache-texturedpoint2d.html
      """
      #  QCRhiDistanceFieldGlyphCache::TexturedPoint2D::TexturedPoint2D()
      self._noteCreation(
          QCRhiDistanceFieldGlyphCache.TexturedPoint2D,
          lambda: Rituals.callFrom(
              'QtCanvasPainter',
              'ritual_ZN28QCRhiDistanceFieldGlyphCache15TexturedPoint2DC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QCRhiDistanceFieldGlyphCache.TexturedPoint2D,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QCRhiDistanceFieldGlyphCache::TexturedPoint2D::TexturedPoint2D(const
      QCRhiDistanceFieldGlyphCache::TexturedPoint2D &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcrhidistancefieldglyphcache-texturedpoint2d.html

      Parameters
      ----------

      other : QCRhiDistanceFieldGlyphCache.TexturedPoint2D
        Passed on as a value: Qt reads the C++
        QCRhiDistanceFieldGlyphCache::TexturedPoint2D, which stays Python's
        own.
      """
      #  QCRhiDistanceFieldGlyphCache::TexturedPoint2D::TexturedPoint2D(const
      #      QCRhiDistanceFieldGlyphCache::TexturedPoint2D &other)
      self._noteCreation(
          QCRhiDistanceFieldGlyphCache.TexturedPoint2D,
          lambda: Rituals.callFrom(
              'QtCanvasPainter',
              'ritual_ZN28QCRhiDistanceFieldGlyphCache15TexturedPoint2DC1ER'
              'KS0_',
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

    @overload(float, float, float, float)
    def set(self, nx: float, ny: float, ntx: float, nty: float) -> None:
      """
      Calls Qt's 'void
      QCRhiDistanceFieldGlyphCache::TexturedPoint2D::set(float nx, float ny,
      float ntx, float nty)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcrhidistancefieldglyphcache-texturedpoint2d.html

      Parameters
      ----------

      nx : float
        Passed on as it is.

      ny : float
        Passed on as it is.

      ntx : float
        Passed on as it is.

      nty : float
        Passed on as it is.
      """
      #  void QCRhiDistanceFieldGlyphCache::TexturedPoint2D::set(float nx,
      #      float ny, float ntx, float nty)
      self.uglySide.call(
          'ritual_ZN28QCRhiDistanceFieldGlyphCache15TexturedPoint2D3setEfff'
          'f',
          nx, ny, ntx, nty,
      )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCRhiDistanceFieldGlyphCache'

  #  What C++ makes a QCRhiDistanceFieldGlyphCache of, unasked, where a
  #  QCRhiDistanceFieldGlyphCache is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QCRhiDistanceFieldGlyphCache is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QRhi',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCRhiDistanceFieldGlyphCache, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_rhi = Field()
  m_areaAllocator = Field()
  m_batch = Field()
  m_position = Field()
  m_glyphs = Field()
  m_referenceFont = Field()
  m_maxTextureSize = Field()
  m_maxTextureCount = Field()
  m_populatingGlyphs = Field()
  m_unusedGlyphs = Field()
  m_referencedThisFrame = Field()
  m_referencedPrevFrame = Field()
  m_textures = Field()
  m_currentReferenceFont = Field()
  m_solidTileTexCoord = Field()
  m_solidTileTexture = Field()
  m_solidTileUploadPending = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rhi.GET
  def _getM_rhi(self) -> Optional[QRhi]:
    """
    Reads Qt's data member 'QRhi * QCRhiDistanceFieldGlyphCache::m_rhi'.
    """
    #  reads the data member QRhi * QCRhiDistanceFieldGlyphCache::m_rhi
    address = self.uglySide.call(
        'ritual_get_28QCRhiDistanceFieldGlyphCache5m_rhi',
    )
    from ..QtGui import QRhi
    return QRhi._cuteAt(address)

  @m_areaAllocator.GET
  def _getM_areaAllocator(self) -> Optional[QCAreaAllocator]:
    """
    Reads Qt's data member 'QCAreaAllocator *
    QCRhiDistanceFieldGlyphCache::m_areaAllocator'.
    """
    #  reads the data member QCAreaAllocator *
    #      QCRhiDistanceFieldGlyphCache::m_areaAllocator
    address = self.uglySide.call(
        'ritual_get_28QCRhiDistanceFieldGlyphCache15m_areaAllocator',
    )
    from . import QCAreaAllocator
    return QCAreaAllocator._cuteAt(address)

  @m_batch.GET
  def _getM_batch(self) -> Optional[QRhiResourceUpdateBatch]:
    """
    Reads Qt's data member 'QRhiResourceUpdateBatch *
    QCRhiDistanceFieldGlyphCache::m_batch'.
    """
    #  reads the data member QRhiResourceUpdateBatch *
    #      QCRhiDistanceFieldGlyphCache::m_batch
    address = self.uglySide.call(
        'ritual_get_28QCRhiDistanceFieldGlyphCache7m_batch',
    )
    from ..QtGui import QRhiResourceUpdateBatch
    return QRhiResourceUpdateBatch._cuteAt(address)

  @m_position.GET
  def _getM_position(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QCRhiDistanceFieldGlyphCache::m_position'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QCRhiDistanceFieldGlyphCache. It keeps this
    object alive while it is held.
    """
    #  reads the data member QPointF QCRhiDistanceFieldGlyphCache::m_position
    address = self.uglySide.call(
        'ritual_get_28QCRhiDistanceFieldGlyphCache10m_position',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_glyphs.GET
  def _getM_glyphs(self) -> QGlyphRun:
    """
    Reads Qt's data member 'QGlyphRun QCRhiDistanceFieldGlyphCache::m_glyphs'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QCRhiDistanceFieldGlyphCache. It keeps this
    object alive while it is held.
    """
    #  reads the data member QGlyphRun QCRhiDistanceFieldGlyphCache::m_glyphs
    address = self.uglySide.call(
        'ritual_get_28QCRhiDistanceFieldGlyphCache8m_glyphs',
    )
    from ..QtGui import QGlyphRun
    return QGlyphRun._cuteInside(address, self)

  @m_referenceFont.GET
  def _getM_referenceFont(self) -> QRawFont:
    """
    Reads Qt's data member 'QRawFont
    QCRhiDistanceFieldGlyphCache::m_referenceFont' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QCRhiDistanceFieldGlyphCache. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRawFont
    #      QCRhiDistanceFieldGlyphCache::m_referenceFont
    address = self.uglySide.call(
        'ritual_get_28QCRhiDistanceFieldGlyphCache15m_referenceFont',
    )
    from ..QtGui import QRawFont
    return QRawFont._cuteInside(address, self)

  @m_maxTextureSize.GET
  def _getM_maxTextureSize(self) -> int:
    """
    Reads Qt's data member 'int
    QCRhiDistanceFieldGlyphCache::m_maxTextureSize'.
    """
    #  reads the data member int
    #      QCRhiDistanceFieldGlyphCache::m_maxTextureSize
    return self.uglySide.call(
        'ritual_get_28QCRhiDistanceFieldGlyphCache16m_maxTextureSize',
    )

  @m_maxTextureCount.GET
  def _getM_maxTextureCount(self) -> int:
    """
    Reads Qt's data member 'int
    QCRhiDistanceFieldGlyphCache::m_maxTextureCount'.
    """
    #  reads the data member int
    #      QCRhiDistanceFieldGlyphCache::m_maxTextureCount
    return self.uglySide.call(
        'ritual_get_28QCRhiDistanceFieldGlyphCache17m_maxTextureCount',
    )

  @m_populatingGlyphs.GET
  def _getM_populatingGlyphs(self) -> QSet['quint32']:
    """
    Reads Qt's data member 'QSet<glyph_t>
    QCRhiDistanceFieldGlyphCache::m_populatingGlyphs' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QCRhiDistanceFieldGlyphCache. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSet<glyph_t>
    #      QCRhiDistanceFieldGlyphCache::m_populatingGlyphs
    address = self.uglySide.call(
        'ritual_get_28QCRhiDistanceFieldGlyphCache18m_populatingGlyphs',
    )
    return QSet['quint32']._cuteInside(address, self)

  @m_unusedGlyphs.GET
  def _getM_unusedGlyphs(self) -> QSet['quint32']:
    """
    Reads Qt's data member 'QSet<glyph_t>
    QCRhiDistanceFieldGlyphCache::m_unusedGlyphs' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QCRhiDistanceFieldGlyphCache. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSet<glyph_t>
    #      QCRhiDistanceFieldGlyphCache::m_unusedGlyphs
    address = self.uglySide.call(
        'ritual_get_28QCRhiDistanceFieldGlyphCache14m_unusedGlyphs',
    )
    return QSet['quint32']._cuteInside(address, self)

  @m_referencedThisFrame.GET
  def _getM_referencedThisFrame(self) -> QSet['quint32']:
    """
    Reads Qt's data member 'QSet<glyph_t>
    QCRhiDistanceFieldGlyphCache::m_referencedThisFrame' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QCRhiDistanceFieldGlyphCache. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSet<glyph_t>
    #      QCRhiDistanceFieldGlyphCache::m_referencedThisFrame
    address = self.uglySide.call(
        'ritual_get_28QCRhiDistanceFieldGlyphCache21m_referencedThisFrame',
    )
    return QSet['quint32']._cuteInside(address, self)

  @m_referencedPrevFrame.GET
  def _getM_referencedPrevFrame(self) -> QSet['quint32']:
    """
    Reads Qt's data member 'QSet<glyph_t>
    QCRhiDistanceFieldGlyphCache::m_referencedPrevFrame' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QCRhiDistanceFieldGlyphCache. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSet<glyph_t>
    #      QCRhiDistanceFieldGlyphCache::m_referencedPrevFrame
    address = self.uglySide.call(
        'ritual_get_28QCRhiDistanceFieldGlyphCache21m_referencedPrevFrame',
    )
    return QSet['quint32']._cuteInside(address, self)

  @m_textures.GET
  def _getM_textures(self) -> QList[TextureInfo]:
    """
    Reads Qt's data member 'QList<QCRhiDistanceFieldGlyphCache::TextureInfo>
    QCRhiDistanceFieldGlyphCache::m_textures' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QCRhiDistanceFieldGlyphCache. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<TextureInfo>
    #      QCRhiDistanceFieldGlyphCache::m_textures
    address = self.uglySide.call(
        'ritual_get_28QCRhiDistanceFieldGlyphCache10m_textures',
    )
    return QList[QCRhiDistanceFieldGlyphCache.TextureInfo]._cuteInside(address, self)

  @m_currentReferenceFont.GET
  def _getM_currentReferenceFont(self) -> ReferenceFont:
    """
    Reads Qt's data member 'QCRhiDistanceFieldGlyphCache::ReferenceFont
    QCRhiDistanceFieldGlyphCache::m_currentReferenceFont' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QCRhiDistanceFieldGlyphCache. It keeps this object alive while it is
    held.
    """
    #  reads the data member ReferenceFont
    #      QCRhiDistanceFieldGlyphCache::m_currentReferenceFont
    address = self.uglySide.call(
        'ritual_get_28QCRhiDistanceFieldGlyphCache22m_currentReferenceFont',
    )
    return QCRhiDistanceFieldGlyphCache.ReferenceFont._cuteInside(address, self)

  @m_solidTileTexCoord.GET
  def _getM_solidTileTexCoord(self) -> TexCoord:
    """
    Reads Qt's data member 'QCRhiDistanceFieldGlyphCache::TexCoord
    QCRhiDistanceFieldGlyphCache::m_solidTileTexCoord' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QCRhiDistanceFieldGlyphCache. It keeps this object alive while it is
    held.
    """
    #  reads the data member TexCoord
    #      QCRhiDistanceFieldGlyphCache::m_solidTileTexCoord
    address = self.uglySide.call(
        'ritual_get_28QCRhiDistanceFieldGlyphCache19m_solidTileTexCoord',
    )
    return QCRhiDistanceFieldGlyphCache.TexCoord._cuteInside(address, self)

  @m_solidTileTexture.GET
  def _getM_solidTileTexture(self) -> Optional[TextureInfo]:
    """
    Reads Qt's data member 'QCRhiDistanceFieldGlyphCache::TextureInfo *
    QCRhiDistanceFieldGlyphCache::m_solidTileTexture'.
    """
    #  reads the data member TextureInfo *
    #      QCRhiDistanceFieldGlyphCache::m_solidTileTexture
    address = self.uglySide.call(
        'ritual_get_28QCRhiDistanceFieldGlyphCache18m_solidTileTexture',
    )
    return QCRhiDistanceFieldGlyphCache.TextureInfo._cuteAt(address)

  @m_solidTileUploadPending.GET
  def _getM_solidTileUploadPending(self) -> bool:
    """
    Reads Qt's data member 'bool
    QCRhiDistanceFieldGlyphCache::m_solidTileUploadPending'.
    """
    #  reads the data member bool
    #      QCRhiDistanceFieldGlyphCache::m_solidTileUploadPending
    return self.uglySide.call(
        'ritual_get_28QCRhiDistanceFieldGlyphCache24m_solidTileUploadPendin'
        'g',
    )

  def getTextures(self) -> QList[TextureInfo]:
    """
    Calls Qt's 'const QList<TextureInfo>
    &QCRhiDistanceFieldGlyphCache::getTextures() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcrhidistancefieldglyphcache.html#getTextures

    Returns
    -------

    QList[TextureInfo]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QList<TextureInfo> &QCRhiDistanceFieldGlyphCache::getTextures()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK28QCRhiDistanceFieldGlyphCache11getTexturesEv',
    )
    return QList[QCRhiDistanceFieldGlyphCache.TextureInfo]._cuteOwning(address)

  def solidTileTexCoord(self) -> TexCoord:
    """
    Calls Qt's 'TexCoord QCRhiDistanceFieldGlyphCache::solidTileTexCoord()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcrhidistancefieldglyphcache.html

    Returns
    -------

    TexCoord
      A new cute QCRhiDistanceFieldGlyphCache::TexCoord around the copy Qt
      gave back. Python owns it.
    """
    #  TexCoord QCRhiDistanceFieldGlyphCache::solidTileTexCoord() const
    address = self.uglySide.call(
        'ritual_ZNK28QCRhiDistanceFieldGlyphCache17solidTileTexCoordEv',
    )
    return QCRhiDistanceFieldGlyphCache.TexCoord._cuteOwning(address)

  def maxTextureSize(self) -> int:
    """
    Calls Qt's 'int QCRhiDistanceFieldGlyphCache::maxTextureSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcrhidistancefieldglyphcache.html#maxTextureSize
    """
    #  int QCRhiDistanceFieldGlyphCache::maxTextureSize() const
    return self.uglySide.call(
        'ritual_ZNK28QCRhiDistanceFieldGlyphCache14maxTextureSizeEv',
    )

  def useTextureResizeWorkaround(self) -> bool:
    """
    Calls Qt's 'bool
    QCRhiDistanceFieldGlyphCache::useTextureResizeWorkaround() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcrhidistancefieldglyphcache.html
    """
    #  bool QCRhiDistanceFieldGlyphCache::useTextureResizeWorkaround() const
    return self.uglySide.call(
        'ritual_ZNK28QCRhiDistanceFieldGlyphCache26useTextureResizeWorkarou'
        'ndEv',
    )

  @overload(GlyphData, float)
  def glyphMetrics(self, gd: GlyphData, pixelSize: float) -> Metrics:
    """
    Calls Qt's 'Metrics QCRhiDistanceFieldGlyphCache::glyphMetrics(const
    GlyphData &gd, qreal pixelSize) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcrhidistancefieldglyphcache.html#glyphMetrics

    Parameters
    ----------

    gd : GlyphData
      Passed on as a value: Qt reads the C++
      QCRhiDistanceFieldGlyphCache::GlyphData, which stays Python's own.

    pixelSize : float
      Passed on as it is.

    Returns
    -------

    Metrics
      A new cute QCRhiDistanceFieldGlyphCache::Metrics around the copy Qt
      gave back. Python owns it.
    """
    #  Metrics QCRhiDistanceFieldGlyphCache::glyphMetrics(const GlyphData
    #      &gd, qreal pixelSize) const
    address = self.uglySide.call(
        'ritual_ZNK28QCRhiDistanceFieldGlyphCache12glyphMetricsERKNS_9Glyph'
        'DataEd',
        self._valueOf(gd), pixelSize,
    )
    return QCRhiDistanceFieldGlyphCache.Metrics._cuteOwning(address)

  @overload(float)
  def fontScale(self, pixelSize: float) -> float:
    """
    Calls Qt's 'qreal QCRhiDistanceFieldGlyphCache::fontScale(qreal
    pixelSize) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcrhidistancefieldglyphcache.html#fontScale

    Parameters
    ----------

    pixelSize : float
      Passed on as it is.
    """
    #  qreal QCRhiDistanceFieldGlyphCache::fontScale(qreal pixelSize) const
    return self.uglySide.call(
        'ritual_ZNK28QCRhiDistanceFieldGlyphCache9fontScaleEd', pixelSize,
    )

  def distanceFieldRadius(self) -> float:
    """
    Calls Qt's 'qreal QCRhiDistanceFieldGlyphCache::distanceFieldRadius()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcrhidistancefieldglyphcache.html
    """
    #  qreal QCRhiDistanceFieldGlyphCache::distanceFieldRadius() const
    return self.uglySide.call(
        'ritual_ZNK28QCRhiDistanceFieldGlyphCache19distanceFieldRadiusEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rhi.SET
  def _setM_rhi(self, value: QRhi) -> None:
    """
    Writes Qt's data member 'QRhi * QCRhiDistanceFieldGlyphCache::m_rhi'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhi
    if not isinstance(value, (QRhi, NoneType)):
      raise TypeException('m_rhi', value, QRhi, NoneType)
    #  writes the data member QRhi * QCRhiDistanceFieldGlyphCache::m_rhi
    self.uglySide.call(
        'ritual_set_28QCRhiDistanceFieldGlyphCache5m_rhi',
        self._addressOf(value),
    )

  @m_areaAllocator.SET
  def _setM_areaAllocator(self, value: QCAreaAllocator) -> None:
    """
    Writes Qt's data member 'QCAreaAllocator *
    QCRhiDistanceFieldGlyphCache::m_areaAllocator'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QCAreaAllocator
    if not isinstance(value, (QCAreaAllocator, NoneType)):
      raise TypeException(
          'm_areaAllocator', value, QCAreaAllocator, NoneType)
    #  writes the data member QCAreaAllocator *
    #      QCRhiDistanceFieldGlyphCache::m_areaAllocator
    self.uglySide.call(
        'ritual_set_28QCRhiDistanceFieldGlyphCache15m_areaAllocator',
        self._addressOf(value),
    )

  @m_batch.SET
  def _setM_batch(self, value: QRhiResourceUpdateBatch) -> None:
    """
    Writes Qt's data member 'QRhiResourceUpdateBatch *
    QCRhiDistanceFieldGlyphCache::m_batch'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiResourceUpdateBatch
    if not isinstance(value, (QRhiResourceUpdateBatch, NoneType)):
      raise TypeException(
          'm_batch', value, QRhiResourceUpdateBatch, NoneType)
    #  writes the data member QRhiResourceUpdateBatch *
    #      QCRhiDistanceFieldGlyphCache::m_batch
    self.uglySide.call(
        'ritual_set_28QCRhiDistanceFieldGlyphCache7m_batch',
        self._addressOf(value),
    )

  @m_position.SET
  def _setM_position(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF
    QCRhiDistanceFieldGlyphCache::m_position'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_position', value, QPointF)
    #  writes the data member QPointF
    #      QCRhiDistanceFieldGlyphCache::m_position
    self.uglySide.call(
        'ritual_set_28QCRhiDistanceFieldGlyphCache10m_position',
        self._valueOf(value, 'QPointF'),
    )

  @m_glyphs.SET
  def _setM_glyphs(self, value: QGlyphRun) -> None:
    """
    Writes Qt's data member 'QGlyphRun
    QCRhiDistanceFieldGlyphCache::m_glyphs'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QGlyphRun
    if not isinstance(value, QGlyphRun):
      raise TypeException('m_glyphs', value, QGlyphRun)
    #  writes the data member QGlyphRun
    #      QCRhiDistanceFieldGlyphCache::m_glyphs
    self.uglySide.call(
        'ritual_set_28QCRhiDistanceFieldGlyphCache8m_glyphs',
        self._valueOf(value),
    )

  @m_referenceFont.SET
  def _setM_referenceFont(self, value: QRawFont) -> None:
    """
    Writes Qt's data member 'QRawFont
    QCRhiDistanceFieldGlyphCache::m_referenceFont'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRawFont
    if not isinstance(value, QRawFont):
      raise TypeException('m_referenceFont', value, QRawFont)
    #  writes the data member QRawFont
    #      QCRhiDistanceFieldGlyphCache::m_referenceFont
    self.uglySide.call(
        'ritual_set_28QCRhiDistanceFieldGlyphCache15m_referenceFont',
        self._valueOf(value),
    )

  @m_maxTextureSize.SET
  def _setM_maxTextureSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QCRhiDistanceFieldGlyphCache::m_maxTextureSize'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_maxTextureSize', value, int)
    #  writes the data member int
    #      QCRhiDistanceFieldGlyphCache::m_maxTextureSize
    self.uglySide.call(
        'ritual_set_28QCRhiDistanceFieldGlyphCache16m_maxTextureSize', value,
    )

  @m_maxTextureCount.SET
  def _setM_maxTextureCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QCRhiDistanceFieldGlyphCache::m_maxTextureCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_maxTextureCount', value, int)
    #  writes the data member int
    #      QCRhiDistanceFieldGlyphCache::m_maxTextureCount
    self.uglySide.call(
        'ritual_set_28QCRhiDistanceFieldGlyphCache17m_maxTextureCount',
        value,
    )

  @m_populatingGlyphs.SET
  def _setM_populatingGlyphs(self, value: QSet['quint32']) -> None:
    """
    Writes Qt's data member 'QSet<glyph_t>
    QCRhiDistanceFieldGlyphCache::m_populatingGlyphs'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet['quint32'](value)
    if not isinstance(value, QSet['quint32']):
      raise TypeException('m_populatingGlyphs', value, QSet['quint32'])
    #  writes the data member QSet<glyph_t>
    #      QCRhiDistanceFieldGlyphCache::m_populatingGlyphs
    self.uglySide.call(
        'ritual_set_28QCRhiDistanceFieldGlyphCache18m_populatingGlyphs',
        self._valueOf(value),
    )

  @m_unusedGlyphs.SET
  def _setM_unusedGlyphs(self, value: QSet['quint32']) -> None:
    """
    Writes Qt's data member 'QSet<glyph_t>
    QCRhiDistanceFieldGlyphCache::m_unusedGlyphs'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet['quint32'](value)
    if not isinstance(value, QSet['quint32']):
      raise TypeException('m_unusedGlyphs', value, QSet['quint32'])
    #  writes the data member QSet<glyph_t>
    #      QCRhiDistanceFieldGlyphCache::m_unusedGlyphs
    self.uglySide.call(
        'ritual_set_28QCRhiDistanceFieldGlyphCache14m_unusedGlyphs',
        self._valueOf(value),
    )

  @m_referencedThisFrame.SET
  def _setM_referencedThisFrame(self, value: QSet['quint32']) -> None:
    """
    Writes Qt's data member 'QSet<glyph_t>
    QCRhiDistanceFieldGlyphCache::m_referencedThisFrame'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet['quint32'](value)
    if not isinstance(value, QSet['quint32']):
      raise TypeException('m_referencedThisFrame', value, QSet['quint32'])
    #  writes the data member QSet<glyph_t>
    #      QCRhiDistanceFieldGlyphCache::m_referencedThisFrame
    self.uglySide.call(
        'ritual_set_28QCRhiDistanceFieldGlyphCache21m_referencedThisFrame',
        self._valueOf(value),
    )

  @m_referencedPrevFrame.SET
  def _setM_referencedPrevFrame(self, value: QSet['quint32']) -> None:
    """
    Writes Qt's data member 'QSet<glyph_t>
    QCRhiDistanceFieldGlyphCache::m_referencedPrevFrame'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet['quint32'](value)
    if not isinstance(value, QSet['quint32']):
      raise TypeException('m_referencedPrevFrame', value, QSet['quint32'])
    #  writes the data member QSet<glyph_t>
    #      QCRhiDistanceFieldGlyphCache::m_referencedPrevFrame
    self.uglySide.call(
        'ritual_set_28QCRhiDistanceFieldGlyphCache21m_referencedPrevFrame',
        self._valueOf(value),
    )

  @m_textures.SET
  def _setM_textures(self, value: QList[TextureInfo]) -> None:
    """
    Writes Qt's data member 'QList<QCRhiDistanceFieldGlyphCache::TextureInfo>
    QCRhiDistanceFieldGlyphCache::m_textures'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QCRhiDistanceFieldGlyphCache.TextureInfo](value)
    if not isinstance(value, QList[QCRhiDistanceFieldGlyphCache.TextureInfo]):
      raise TypeException(
          'm_textures', value, QList[QCRhiDistanceFieldGlyphCache.TextureInfo])
    #  writes the data member QList<TextureInfo>
    #      QCRhiDistanceFieldGlyphCache::m_textures
    self.uglySide.call(
        'ritual_set_28QCRhiDistanceFieldGlyphCache10m_textures',
        self._valueOf(value),
    )

  @m_currentReferenceFont.SET
  def _setM_currentReferenceFont(self, value: ReferenceFont) -> None:
    """
    Writes Qt's data member 'QCRhiDistanceFieldGlyphCache::ReferenceFont
    QCRhiDistanceFieldGlyphCache::m_currentReferenceFont'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QCRhiDistanceFieldGlyphCache.ReferenceFont):
      raise TypeException(
          'm_currentReferenceFont', value, QCRhiDistanceFieldGlyphCache.ReferenceFont)
    #  writes the data member ReferenceFont
    #      QCRhiDistanceFieldGlyphCache::m_currentReferenceFont
    self.uglySide.call(
        'ritual_set_28QCRhiDistanceFieldGlyphCache22m_currentReferenceFont',
        self._valueOf(value),
    )

  @m_solidTileTexCoord.SET
  def _setM_solidTileTexCoord(self, value: TexCoord) -> None:
    """
    Writes Qt's data member 'QCRhiDistanceFieldGlyphCache::TexCoord
    QCRhiDistanceFieldGlyphCache::m_solidTileTexCoord'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QCRhiDistanceFieldGlyphCache.TexCoord):
      raise TypeException(
          'm_solidTileTexCoord', value, QCRhiDistanceFieldGlyphCache.TexCoord)
    #  writes the data member TexCoord
    #      QCRhiDistanceFieldGlyphCache::m_solidTileTexCoord
    self.uglySide.call(
        'ritual_set_28QCRhiDistanceFieldGlyphCache19m_solidTileTexCoord',
        self._valueOf(value),
    )

  @m_solidTileTexture.SET
  def _setM_solidTileTexture(self, value: TextureInfo) -> None:
    """
    Writes Qt's data member 'QCRhiDistanceFieldGlyphCache::TextureInfo *
    QCRhiDistanceFieldGlyphCache::m_solidTileTexture'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QCRhiDistanceFieldGlyphCache.TextureInfo, NoneType)):
      raise TypeException(
          'm_solidTileTexture', value, QCRhiDistanceFieldGlyphCache.TextureInfo, NoneType)
    #  writes the data member TextureInfo *
    #      QCRhiDistanceFieldGlyphCache::m_solidTileTexture
    self.uglySide.call(
        'ritual_set_28QCRhiDistanceFieldGlyphCache18m_solidTileTexture',
        self._addressOf(value),
    )

  @m_solidTileUploadPending.SET
  def _setM_solidTileUploadPending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QCRhiDistanceFieldGlyphCache::m_solidTileUploadPending'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_solidTileUploadPending', value, bool)
    #  writes the data member bool
    #      QCRhiDistanceFieldGlyphCache::m_solidTileUploadPending
    self.uglySide.call(
        'ritual_set_28QCRhiDistanceFieldGlyphCache24m_solidTileUploadPendin'
        'g',
        value,
    )

  @overload(QRawFont)
  def setRawFont(self, font: QRawFont) -> None:
    """
    Calls Qt's 'void QCRhiDistanceFieldGlyphCache::setRawFont(const QRawFont
    &font)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcrhidistancefieldglyphcache.html#setRawFont

    Parameters
    ----------

    font : QRawFont
      Passed on as a value: Qt reads the C++ QRawFont, which stays Python's
      own.
    """
    #  void QCRhiDistanceFieldGlyphCache::setRawFont(const QRawFont &font)
    self.uglySide.call(
        'ritual_ZN28QCRhiDistanceFieldGlyphCache10setRawFontERK8QRawFont',
        self._valueOf(font),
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

  @overload(QRhi)
  @overload(NoneType)
  def __init__(self, rhi: Optional[QRhi]) -> None:
    """
    Notes what was given, for Qt's
    'QCRhiDistanceFieldGlyphCache::QCRhiDistanceFieldGlyphCache(QRhi *rhi)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcrhidistancefieldglyphcache.html

    Parameters
    ----------

    rhi : Optional[QRhi]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QCRhiDistanceFieldGlyphCache::QCRhiDistanceFieldGlyphCache(QRhi *rhi)
    self._noteCreation(
        QCRhiDistanceFieldGlyphCache, lambda: Rituals.callFrom(
            'QtCanvasPainter',
            'ritual_ZN28QCRhiDistanceFieldGlyphCacheC1EP4QRhi',
            self._addressOf(rhi),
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

  @overload(TextureInfo, int, int)
  @overload(NoneType, int, int)
  def createTexture(
      self,
      texInfo: Optional[TextureInfo],
      width: int,
      height: int,
  ) -> None:
    """
    Calls Qt's 'void QCRhiDistanceFieldGlyphCache::createTexture(TextureInfo
    *texInfo, int width, int height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcrhidistancefieldglyphcache.html#createTexture

    Parameters
    ----------

    texInfo : Optional[TextureInfo]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.
    """
    #  void QCRhiDistanceFieldGlyphCache::createTexture(TextureInfo *texInfo,
    #      int width, int height)
    self.uglySide.call(
        'ritual_ZN28QCRhiDistanceFieldGlyphCache13createTextureEPNS_11Textu'
        'reInfoEii',
        self._addressOf(texInfo), width, height,
    )

  @overload(TextureInfo, int, int, object)
  @overload(NoneType, int, int, object)
  def createTexture(
      self,
      texInfo: Optional[TextureInfo],
      width: int,
      height: int,
      pixels: object,
  ) -> None:
    """
    Calls Qt's 'void QCRhiDistanceFieldGlyphCache::createTexture(TextureInfo
    *texInfo, int width, int height, const void *pixels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcrhidistancefieldglyphcache.html#createTexture

    Parameters
    ----------

    texInfo : Optional[TextureInfo]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    pixels : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QCRhiDistanceFieldGlyphCache::createTexture(TextureInfo *texInfo,
    #      int width, int height, const void *pixels)
    pixels = self._memoryOf(pixels, None, False)
    self.uglySide.call(
        'ritual_ZN28QCRhiDistanceFieldGlyphCache13createTextureEPNS_11Textu'
        'reInfoEiiPKv',
        self._addressOf(texInfo), width, height, pixels[0],
    )

  @overload(TextureInfo, int, int)
  @overload(NoneType, int, int)
  def resizeTexture(
      self,
      texInfo: Optional[TextureInfo],
      width: int,
      height: int,
  ) -> None:
    """
    Calls Qt's 'void QCRhiDistanceFieldGlyphCache::resizeTexture(TextureInfo
    *texInfo, int width, int height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcrhidistancefieldglyphcache.html#resizeTexture

    Parameters
    ----------

    texInfo : Optional[TextureInfo]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.
    """
    #  void QCRhiDistanceFieldGlyphCache::resizeTexture(TextureInfo *texInfo,
    #      int width, int height)
    self.uglySide.call(
        'ritual_ZN28QCRhiDistanceFieldGlyphCache13resizeTextureEPNS_11Textu'
        'reInfoEii',
        self._addressOf(texInfo), width, height,
    )

  def optimizeAfterRendering(self) -> None:
    """
    Calls Qt's 'void QCRhiDistanceFieldGlyphCache::optimizeAfterRendering()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcrhidistancefieldglyphcache.html
    """
    #  void QCRhiDistanceFieldGlyphCache::optimizeAfterRendering()
    self.uglySide.call(
        'ritual_ZN28QCRhiDistanceFieldGlyphCache22optimizeAfterRenderingEv',
    )

  @overload(QRhiResourceUpdateBatch)
  @overload(NoneType)
  def commitResourceUpdate(
      self,
      batch: Optional[QRhiResourceUpdateBatch],
  ) -> None:
    """
    Calls Qt's 'void QCRhiDistanceFieldGlyphCache::commitResourceUpdate(
    QRhiResourceUpdateBatch *batch)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcrhidistancefieldglyphcache.html

    Parameters
    ----------

    batch : Optional[QRhiResourceUpdateBatch]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QCRhiDistanceFieldGlyphCache::commitResourceUpdate(
    #      QRhiResourceUpdateBatch *batch)
    self.uglySide.call(
        'ritual_ZN28QCRhiDistanceFieldGlyphCache20commitResourceUpdateEP23Q'
        'RhiResourceUpdateBatch',
        self._addressOf(batch),
    )

  def ensureSolidTileTexture(self) -> None:
    """
    Calls Qt's 'void QCRhiDistanceFieldGlyphCache::ensureSolidTileTexture()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcrhidistancefieldglyphcache.html
    """
    #  void QCRhiDistanceFieldGlyphCache::ensureSolidTileTexture()
    self.uglySide.call(
        'ritual_ZN28QCRhiDistanceFieldGlyphCache22ensureSolidTileTextureEv',
    )

  def ensureSolidTile(self) -> None:
    """
    Calls Qt's 'void QCRhiDistanceFieldGlyphCache::ensureSolidTile()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcrhidistancefieldglyphcache.html#ensureSolidTile
    """
    #  void QCRhiDistanceFieldGlyphCache::ensureSolidTile()
    self.uglySide.call(
        'ritual_ZN28QCRhiDistanceFieldGlyphCache15ensureSolidTileEv',
    )

  def uploadSolidTileIfNeeded(self) -> None:
    """
    Calls Qt's 'void
    QCRhiDistanceFieldGlyphCache::uploadSolidTileIfNeeded()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcrhidistancefieldglyphcache.html
    """
    #  void QCRhiDistanceFieldGlyphCache::uploadSolidTileIfNeeded()
    self.uglySide.call(
        'ritual_ZN28QCRhiDistanceFieldGlyphCache23uploadSolidTileIfNeededEv',
    )

  @overload(QList['quint32'])
  def markGlyphsToRender(self, glyphs: QList['quint32']) -> None:
    """
    Calls Qt's 'void QCRhiDistanceFieldGlyphCache::markGlyphsToRender(const
    QList<glyph_t> &glyphs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcrhidistancefieldglyphcache.html

    Parameters
    ----------

    glyphs : QList['quint32']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QCRhiDistanceFieldGlyphCache::markGlyphsToRender(const
    #      QList<glyph_t> &glyphs)
    self.uglySide.call(
        'ritual_ZN28QCRhiDistanceFieldGlyphCache18markGlyphsToRenderERK5QLi'
        'stIjE',
        self._valueOf(glyphs),
    )

  @overload(QSet['quint32'])
  def releaseGlyphs(self, glyphs: QSet['quint32']) -> None:
    """
    Calls Qt's 'void QCRhiDistanceFieldGlyphCache::releaseGlyphs(const
    QSet<glyph_t> &glyphs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcrhidistancefieldglyphcache.html#releaseGlyphs

    Parameters
    ----------

    glyphs : QSet['quint32']
      Passed on as a set of Qt: Qt reads the C++ set, which stays Python's
      own. A set, frozenset, list or tuple of Python is made into one first,
      and refused when an element does not fit.
    """
    #  void QCRhiDistanceFieldGlyphCache::releaseGlyphs(const QSet<glyph_t>
    #      &glyphs)
    self.uglySide.call(
        'ritual_ZN28QCRhiDistanceFieldGlyphCache13releaseGlyphsERK4QSetIjE',
        self._valueOf(glyphs),
    )

  @overload(QRhiTexture, QRhiTexture, QSize)
  @overload(QRhiTexture, NoneType, QSize)
  @overload(NoneType, QRhiTexture, QSize)
  @overload(NoneType, NoneType, QSize)
  def updateRhiTexture(
      self,
      oldTex: Optional[QRhiTexture],
      newTex: Optional[QRhiTexture],
      newTexSize: QSize,
  ) -> None:
    """
    Calls Qt's 'void
    QCRhiDistanceFieldGlyphCache::updateRhiTexture(QRhiTexture *oldTex,
    QRhiTexture *newTex, QSize newTexSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcrhidistancefieldglyphcache.html#updateRhiTexture

    Parameters
    ----------

    oldTex : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    newTex : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    newTexSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void QCRhiDistanceFieldGlyphCache::updateRhiTexture(QRhiTexture
    #      *oldTex, QRhiTexture *newTex, QSize newTexSize)
    self.uglySide.call(
        'ritual_ZN28QCRhiDistanceFieldGlyphCache16updateRhiTextureEP11QRhiT'
        'extureS1_5QSize',
        self._addressOf(oldTex), self._addressOf(newTex),
        self._valueOf(newTexSize),
    )

  @overload(int)
  def textureInfo(self, index: int) -> Optional[TextureInfo]:
    """
    Calls Qt's 'TextureInfo *QCRhiDistanceFieldGlyphCache::textureInfo(int
    index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcrhidistancefieldglyphcache.html#textureInfo

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[TextureInfo]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  TextureInfo *QCRhiDistanceFieldGlyphCache::textureInfo(int index)
    address = self.uglySide.call(
        'ritual_ZN28QCRhiDistanceFieldGlyphCache11textureInfoEi', index,
    )
    return QCRhiDistanceFieldGlyphCache.TextureInfo._cuteAt(address)

  def ensureUpdateBatch(self) -> bool:
    """
    Calls Qt's 'bool QCRhiDistanceFieldGlyphCache::ensureUpdateBatch()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcrhidistancefieldglyphcache.html
    """
    #  bool QCRhiDistanceFieldGlyphCache::ensureUpdateBatch()
    return self.uglySide.call(
        'ritual_ZN28QCRhiDistanceFieldGlyphCache17ensureUpdateBatchEv',
    )

  @staticmethod
  def addGlyphs(*__, **_) -> Never:
    """
    Qt's 'bool QCRhiDistanceFieldGlyphCache::addGlyphs(QPointF position,
    const QGlyphRun &glyphs)': leans on
    'QCRhiDistanceFieldGlyphCache::s_emptyTexture', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QCRhiDistanceFieldGlyphCache.addGlyphs' has no cute function yet. "
        "Qt's 'bool QCRhiDistanceFieldGlyphCache::addGlyphs(QPointF "
        "position, const QGlyphRun &glyphs)': leans on "
        "'QCRhiDistanceFieldGlyphCache::s_emptyTexture', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def emptyData(*__, **_) -> Never:
    """
    Qt's 'GlyphData &QCRhiDistanceFieldGlyphCache::emptyData(glyph_t glyph)':
    leans on 'QCRhiDistanceFieldGlyphCache::s_emptyTexture', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QCRhiDistanceFieldGlyphCache.emptyData' has no cute function yet. "
        "Qt's 'GlyphData &QCRhiDistanceFieldGlyphCache::emptyData(glyph_t "
        "glyph)': leans on 'QCRhiDistanceFieldGlyphCache::s_emptyTexture', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def generateVertices(*__, **_) -> Never:
    """
    Qt's 'void QCRhiDistanceFieldGlyphCache::generateVertices(VertexList
    *verts, IndexList *indices, const QTransform &transform, QRectF
    *boundingRect)': leans on 'QCRhiDistanceFieldGlyphCache::s_emptyTexture',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QCRhiDistanceFieldGlyphCache.generateVertices' has no cute "
        "function yet. Qt's 'void "
        "QCRhiDistanceFieldGlyphCache::generateVertices(VertexList *verts, "
        "IndexList *indices, const QTransform &transform, QRectF "
        "*boundingRect)': leans on "
        "'QCRhiDistanceFieldGlyphCache::s_emptyTexture', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def glyphData(*__, **_) -> Never:
    """
    Qt's 'GlyphData &QCRhiDistanceFieldGlyphCache::glyphData(glyph_t glyph)':
    leans on 'QCRhiDistanceFieldGlyphCache::s_emptyTexture', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QCRhiDistanceFieldGlyphCache.glyphData' has no cute function yet. "
        "Qt's 'GlyphData &QCRhiDistanceFieldGlyphCache::glyphData(glyph_t "
        "glyph)': leans on 'QCRhiDistanceFieldGlyphCache::s_emptyTexture', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def populate(*__, **_) -> Never:
    """
    Qt's 'bool QCRhiDistanceFieldGlyphCache::populate(const QList<glyph_t>
    &glyphs)': leans on 'QCRhiDistanceFieldGlyphCache::s_emptyTexture', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QCRhiDistanceFieldGlyphCache.populate' has no cute function yet. "
        "Qt's 'bool QCRhiDistanceFieldGlyphCache::populate(const "
        "QList<glyph_t> &glyphs)': leans on "
        "'QCRhiDistanceFieldGlyphCache::s_emptyTexture', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def referenceGlyphs(*__, **_) -> Never:
    """
    Qt's 'void QCRhiDistanceFieldGlyphCache::referenceGlyphs(const
    QVarLengthArray<glyph_t, 16> &glyphs)': names 'QVarLengthArray<glyph_t,
    16>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QCRhiDistanceFieldGlyphCache.referenceGlyphs' has no cute "
        "function yet. Qt's 'void "
        "QCRhiDistanceFieldGlyphCache::referenceGlyphs(const "
        "QVarLengthArray<glyph_t, 16> &glyphs)': names "
        "'QVarLengthArray<glyph_t, 16>', which has no cute class yet.")

  @staticmethod
  def requestGlyphs(*__, **_) -> Never:
    """
    Qt's 'void QCRhiDistanceFieldGlyphCache::requestGlyphs(const
    QVarLengthArray<glyph_t, 16> &glyphs)': leans on
    'QCRhiDistanceFieldGlyphCache::s_emptyTexture', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QCRhiDistanceFieldGlyphCache.requestGlyphs' has no cute function "
        "yet. Qt's 'void QCRhiDistanceFieldGlyphCache::requestGlyphs(const "
        "QVarLengthArray<glyph_t, 16> &glyphs)': leans on "
        "'QCRhiDistanceFieldGlyphCache::s_emptyTexture', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def setGlyphTexture(*__, **_) -> Never:
    """
    Qt's 'void QCRhiDistanceFieldGlyphCache::setGlyphTexture(const
    QList<glyph_t> &glyphs, const TextureInfo &tex)': leans on
    'QCRhiDistanceFieldGlyphCache::s_emptyTexture', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QCRhiDistanceFieldGlyphCache.setGlyphTexture' has no cute "
        "function yet. Qt's 'void "
        "QCRhiDistanceFieldGlyphCache::setGlyphTexture(const QList<glyph_t> "
        "&glyphs, const TextureInfo &tex)': leans on "
        "'QCRhiDistanceFieldGlyphCache::s_emptyTexture', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def setGlyphs(*__, **_) -> Never:
    """
    Qt's 'bool QCRhiDistanceFieldGlyphCache::setGlyphs(QPointF position,
    const QGlyphRun &glyphs)': leans on
    'QCRhiDistanceFieldGlyphCache::s_emptyTexture', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QCRhiDistanceFieldGlyphCache.setGlyphs' has no cute function yet. "
        "Qt's 'bool QCRhiDistanceFieldGlyphCache::setGlyphs(QPointF "
        "position, const QGlyphRun &glyphs)': leans on "
        "'QCRhiDistanceFieldGlyphCache::s_emptyTexture', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def setGlyphsPosition(*__, **_) -> Never:
    """
    Qt's 'void QCRhiDistanceFieldGlyphCache::setGlyphsPosition(const
    QList<GlyphPosition> &glyphs)': leans on
    'QCRhiDistanceFieldGlyphCache::s_emptyTexture', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QCRhiDistanceFieldGlyphCache.setGlyphsPosition' has no cute "
        "function yet. Qt's 'void "
        "QCRhiDistanceFieldGlyphCache::setGlyphsPosition(const "
        "QList<GlyphPosition> &glyphs)': leans on "
        "'QCRhiDistanceFieldGlyphCache::s_emptyTexture', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def storeGlyphs(*__, **_) -> Never:
    """
    Qt's 'void QCRhiDistanceFieldGlyphCache::storeGlyphs(const
    QList<QDistanceField> &glyphs)': leans on
    'QCRhiDistanceFieldGlyphCache::s_emptyTexture', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QCRhiDistanceFieldGlyphCache.storeGlyphs' has no cute function "
        "yet. Qt's 'void QCRhiDistanceFieldGlyphCache::storeGlyphs(const "
        "QList<QDistanceField> &glyphs)': leans on "
        "'QCRhiDistanceFieldGlyphCache::s_emptyTexture', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def update(*__, **_) -> Never:
    """
    Qt's 'void QCRhiDistanceFieldGlyphCache::update()': leans on
    'QCRhiDistanceFieldGlyphCache::s_emptyTexture', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QCRhiDistanceFieldGlyphCache.update' has no cute function yet. "
        "Qt's 'void QCRhiDistanceFieldGlyphCache::update()': leans on "
        "'QCRhiDistanceFieldGlyphCache::s_emptyTexture', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")
