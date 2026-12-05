"""
QCRhiColorGlyphCache binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcrhicolorglyphcache_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QCRhiColorGlyphCache to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QSet
from ..QtGui import QFontEngine

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPointF, QRect, QSize
  from ..QtGui import QColor, QGlyphRun, QRhi, QRhiResourceUpdateBatch
  from ..QtGui import QRhiTexture, QTransform
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QColor = WAIT['QColor']
  QGlyphRun = WAIT['QGlyphRun']
  QPointF = WAIT['QPointF']
  QRhi = WAIT['QRhi']
  QRhiResourceUpdateBatch = WAIT['QRhiResourceUpdateBatch']
  QSize = WAIT['QSize']
  QTransform = WAIT['QTransform']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCRhiColorGlyphCache(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCRhiColorGlyphCache: a plain Python object standing
  in front of one C++ QCRhiColorGlyphCache.

  C++ hands a QCRhiColorGlyphCache around as a copy, so every C++
  QCRhiColorGlyphCache behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QCRhiColorGlyphCache that has a ritual and that
  Python can call so far, 12 names in all: 'addGlyphRun',
  'commitResourceUpdate', 'optimizeAfterRendering', 'texture', 'isEmpty',
  'ensureAtlas', 'growAtlas', 'ensureGlyph', 'useTextureResizeWorkaround',
  'referenceGlyph', 'evictUntilAllocated', 'releaseGlyphs'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QCRhiColorGlyphCache that Python can read are attributes, 11 in all:
  'm_rhi', 'm_atlas', 'm_batch', 'm_allocator', 'm_referencedThisFrame',
  'm_referencedPrevFrame', 'm_unusedGlyphs', 'm_invalidGlyph', 'm_atlasSize',
  'm_maxAtlasSize', 'm_atlasImage'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCRhiColorGlyphCache::~QCRhiColorGlyphCache()': the destructor:
    Python removes its C++ QCRhiColorGlyphCache by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QCRhiColorGlyphCache is created at the first use, not by
    'QCRhiColorGlyphCache(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCRhiColorGlyphCache back gives a copy the ritual
    made for Python, in a new cute QCRhiColorGlyphCache.
  """

  #  The classes Qt writes inside QCRhiColorGlyphCache, each a class in here
  #  as in C++.

  class GlyphData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QCRhiColorGlyphCache::GlyphData: a plain Python
    object standing in front of one C++ QCRhiColorGlyphCache::GlyphData.

    C++ hands a QCRhiColorGlyphCache::GlyphData around as a copy, so every
    C++ QCRhiColorGlyphCache::GlyphData behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QCRhiColorGlyphCache::GlyphData yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QCRhiColorGlyphCache::GlyphData that Python can read are attributes, 4 in
    all: 'atlasRect', 'bearing', 'valid', 'ref'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QCRhiColorGlyphCache::GlyphData::~GlyphData()': the destructor:
      Python removes its C++ QCRhiColorGlyphCache::GlyphData by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ QCRhiColorGlyphCache::GlyphData is created at the first use,
      not by 'QCRhiColorGlyphCache::GlyphData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QCRhiColorGlyphCache::GlyphData back gives a copy
      the ritual made for Python, in a new cute
      QCRhiColorGlyphCache::GlyphData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QCRhiColorGlyphCache::GlyphData'

    #  Qt's '~QCRhiColorGlyphCache::GlyphData()'. Naming it makes this a
    #  value class: Python owns every C++ QCRhiColorGlyphCache::GlyphData
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN20QCRhiColorGlyphCache9GlyphDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QCRhiColorGlyphCache::GlyphData, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    atlasRect = Field()
    bearing = Field()
    valid = Field()
    ref = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @atlasRect.GET
    def _getAtlasRect(self) -> QRect:
      """
      Reads Qt's data member 'QRect
      QCRhiColorGlyphCache::GlyphData::atlasRect' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QCRhiColorGlyphCache::GlyphData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QRect
      #      QCRhiColorGlyphCache::GlyphData::atlasRect
      address = self.uglySide.call(
          'ritual_get_20QCRhiColorGlyphCache9GlyphData9atlasRect',
      )
      from ..QtCore import QRect
      return QRect._cuteInside(address, self)

    @bearing.GET
    def _getBearing(self) -> QPointF:
      """
      Reads Qt's data member 'QPointF
      QCRhiColorGlyphCache::GlyphData::bearing' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QCRhiColorGlyphCache::GlyphData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QPointF
      #      QCRhiColorGlyphCache::GlyphData::bearing
      address = self.uglySide.call(
          'ritual_get_20QCRhiColorGlyphCache9GlyphData7bearing',
      )
      from ..QtCore import QPointF
      return QPointF._cuteInside(address, self)

    @valid.GET
    def _getValid(self) -> bool:
      """
      Reads Qt's data member 'bool QCRhiColorGlyphCache::GlyphData::valid'.
      """
      #  reads the data member bool QCRhiColorGlyphCache::GlyphData::valid
      return self.uglySide.call(
          'ritual_get_20QCRhiColorGlyphCache9GlyphData5valid',
      )

    @ref.GET
    def _getRef(self) -> int:
      """
      Reads Qt's data member 'quint32 QCRhiColorGlyphCache::GlyphData::ref'.
      """
      #  reads the data member quint32 QCRhiColorGlyphCache::GlyphData::ref
      return self.uglySide.call(
          'ritual_get_20QCRhiColorGlyphCache9GlyphData3ref',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @atlasRect.SET
    def _setAtlasRect(self, value: QRect) -> None:
      """
      Writes Qt's data member 'QRect
      QCRhiColorGlyphCache::GlyphData::atlasRect'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QRect
      if not isinstance(value, QRect):
        raise TypeException('atlasRect', value, QRect)
      #  writes the data member QRect
      #      QCRhiColorGlyphCache::GlyphData::atlasRect
      self.uglySide.call(
          'ritual_set_20QCRhiColorGlyphCache9GlyphData9atlasRect',
          self._valueOf(value),
      )

    @bearing.SET
    def _setBearing(self, value: QPointF) -> None:
      """
      Writes Qt's data member 'QPointF
      QCRhiColorGlyphCache::GlyphData::bearing'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtCore import QPointF
      if not isinstance(value, QPointF):
        raise TypeException('bearing', value, QPointF)
      #  writes the data member QPointF
      #      QCRhiColorGlyphCache::GlyphData::bearing
      self.uglySide.call(
          'ritual_set_20QCRhiColorGlyphCache9GlyphData7bearing',
          self._valueOf(value, 'QPointF'),
      )

    @valid.SET
    def _setValid(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool QCRhiColorGlyphCache::GlyphData::valid'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('valid', value, bool)
      #  writes the data member bool QCRhiColorGlyphCache::GlyphData::valid
      self.uglySide.call(
          'ritual_set_20QCRhiColorGlyphCache9GlyphData5valid', value,
      )

    @ref.SET
    def _setRef(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32 QCRhiColorGlyphCache::GlyphData::ref'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('ref', value, int)
      #  writes the data member quint32 QCRhiColorGlyphCache::GlyphData::ref
      self.uglySide.call(
          'ritual_set_20QCRhiColorGlyphCache9GlyphData3ref', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> GlyphData:
      """
      Gives a new QCRhiColorGlyphCache::GlyphData made by Qt's copy
      constructor: a C++ QCRhiColorGlyphCache::GlyphData of its own, which
      Python owns, holding what this one holds.
      """
      return QCRhiColorGlyphCache.GlyphData(self)

    def __deepcopy__(self, memo: dict) -> GlyphData:
      """As '__copy__': C++ copies a QCRhiColorGlyphCache::GlyphData whole."""
      return QCRhiColorGlyphCache.GlyphData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QCRhiColorGlyphCache::GlyphData::GlyphData()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcrhicolorglyphcache-glyphdata.html#GlyphData
      """
      #  QCRhiColorGlyphCache::GlyphData::GlyphData()
      self._noteCreation(
          QCRhiColorGlyphCache.GlyphData, lambda: Rituals.callFrom(
              'QtCanvasPainter',
              'ritual_ZN20QCRhiColorGlyphCache9GlyphDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QCRhiColorGlyphCache.GlyphData) -> None:
      """
      Notes what was given, for Qt's
      'QCRhiColorGlyphCache::GlyphData::GlyphData(const
      QCRhiColorGlyphCache::GlyphData &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcrhicolorglyphcache-glyphdata.html#GlyphData

      Parameters
      ----------

      other : QCRhiColorGlyphCache.GlyphData
        Passed on as a value: Qt reads the C++
        QCRhiColorGlyphCache::GlyphData, which stays Python's own.
      """
      #  QCRhiColorGlyphCache::GlyphData::GlyphData(const
      #      QCRhiColorGlyphCache::GlyphData &other)
      self._noteCreation(
          QCRhiColorGlyphCache.GlyphData, lambda: Rituals.callFrom(
              'QtCanvasPainter',
              'ritual_ZN20QCRhiColorGlyphCache9GlyphDataC1ERKS0_',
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

  class GlyphKey(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QCRhiColorGlyphCache::GlyphKey: a plain Python
    object standing in front of one C++ QCRhiColorGlyphCache::GlyphKey.

    C++ hands a QCRhiColorGlyphCache::GlyphKey around as a copy, so every C++
    QCRhiColorGlyphCache::GlyphKey behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QCRhiColorGlyphCache::GlyphKey that has a ritual
    and that Python can call so far, 1 name in all: '__eq__'. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QCRhiColorGlyphCache::GlyphKey that Python can read are attributes, 5 in
    all: 'faceId', 'glyph', 'pixelSize', 'scale', 'color'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QCRhiColorGlyphCache::GlyphKey::~GlyphKey()': the destructor:
      Python removes its C++ QCRhiColorGlyphCache::GlyphKey by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QCRhiColorGlyphCache::GlyphKey is created at the first use, not
      by 'QCRhiColorGlyphCache::GlyphKey(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QCRhiColorGlyphCache::GlyphKey back gives a copy
      the ritual made for Python, in a new cute
      QCRhiColorGlyphCache::GlyphKey.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QCRhiColorGlyphCache::GlyphKey'

    #  Qt's '~QCRhiColorGlyphCache::GlyphKey()'. Naming it makes this a value
    #  class: Python owns every C++ QCRhiColorGlyphCache::GlyphKey behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN20QCRhiColorGlyphCache8GlyphKeyD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QCRhiColorGlyphCache::GlyphKey, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    faceId = Field()
    glyph = Field()
    pixelSize = Field()
    scale = Field()
    color = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @faceId.GET
    def _getFaceId(self) -> QFontEngine.FaceId:
      """
      Reads Qt's data member 'QFontEngine::FaceId
      QCRhiColorGlyphCache::GlyphKey::faceId' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QCRhiColorGlyphCache::GlyphKey. It keeps this object alive while it is
      held.
      """
      #  reads the data member QFontEngine::FaceId
      #      QCRhiColorGlyphCache::GlyphKey::faceId
      address = self.uglySide.call(
          'ritual_get_20QCRhiColorGlyphCache8GlyphKey6faceId',
      )
      return QFontEngine.FaceId._cuteInside(address, self)

    @glyph.GET
    def _getGlyph(self) -> int:
      """
      Reads Qt's data member 'quint32 QCRhiColorGlyphCache::GlyphKey::glyph'.
      """
      #  reads the data member quint32 QCRhiColorGlyphCache::GlyphKey::glyph
      return self.uglySide.call(
          'ritual_get_20QCRhiColorGlyphCache8GlyphKey5glyph',
      )

    @pixelSize.GET
    def _getPixelSize(self) -> int:
      """
      Reads Qt's data member 'int QCRhiColorGlyphCache::GlyphKey::pixelSize'.
      """
      #  reads the data member int QCRhiColorGlyphCache::GlyphKey::pixelSize
      return self.uglySide.call(
          'ritual_get_20QCRhiColorGlyphCache8GlyphKey9pixelSize',
      )

    @scale.GET
    def _getScale(self) -> float:
      """
      Reads Qt's data member 'float QCRhiColorGlyphCache::GlyphKey::scale'.
      """
      #  reads the data member float QCRhiColorGlyphCache::GlyphKey::scale
      return self.uglySide.call(
          'ritual_get_20QCRhiColorGlyphCache8GlyphKey5scale',
      )

    @color.GET
    def _getColor(self) -> int:
      """
      Reads Qt's data member 'QRgb QCRhiColorGlyphCache::GlyphKey::color'.
      """
      #  reads the data member QRgb QCRhiColorGlyphCache::GlyphKey::color
      return self.uglySide.call(
          'ritual_get_20QCRhiColorGlyphCache8GlyphKey5color',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @faceId.SET
    def _setFaceId(self, value: QFontEngine.FaceId) -> None:
      """
      Writes Qt's data member 'QFontEngine::FaceId
      QCRhiColorGlyphCache::GlyphKey::faceId'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, QFontEngine.FaceId):
        raise TypeException('faceId', value, QFontEngine.FaceId)
      #  writes the data member QFontEngine::FaceId
      #      QCRhiColorGlyphCache::GlyphKey::faceId
      self.uglySide.call(
          'ritual_set_20QCRhiColorGlyphCache8GlyphKey6faceId',
          self._valueOf(value),
      )

    @glyph.SET
    def _setGlyph(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QCRhiColorGlyphCache::GlyphKey::glyph'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('glyph', value, int)
      #  writes the data member quint32 QCRhiColorGlyphCache::GlyphKey::glyph
      self.uglySide.call(
          'ritual_set_20QCRhiColorGlyphCache8GlyphKey5glyph', value,
      )

    @pixelSize.SET
    def _setPixelSize(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QCRhiColorGlyphCache::GlyphKey::pixelSize'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('pixelSize', value, int)
      #  writes the data member int QCRhiColorGlyphCache::GlyphKey::pixelSize
      self.uglySide.call(
          'ritual_set_20QCRhiColorGlyphCache8GlyphKey9pixelSize', value,
      )

    @scale.SET
    def _setScale(self, value: float) -> None:
      """
      Writes Qt's data member 'float QCRhiColorGlyphCache::GlyphKey::scale'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('scale', value, int, float)
      #  writes the data member float QCRhiColorGlyphCache::GlyphKey::scale
      self.uglySide.call(
          'ritual_set_20QCRhiColorGlyphCache8GlyphKey5scale', value,
      )

    @color.SET
    def _setColor(self, value: int) -> None:
      """
      Writes Qt's data member 'QRgb QCRhiColorGlyphCache::GlyphKey::color'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('color', value, int)
      #  writes the data member QRgb QCRhiColorGlyphCache::GlyphKey::color
      self.uglySide.call(
          'ritual_set_20QCRhiColorGlyphCache8GlyphKey5color', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> GlyphKey:
      """
      Gives a new QCRhiColorGlyphCache::GlyphKey made by Qt's copy
      constructor: a C++ QCRhiColorGlyphCache::GlyphKey of its own, which
      Python owns, holding what this one holds.
      """
      return QCRhiColorGlyphCache.GlyphKey(self)

    def __deepcopy__(self, memo: dict) -> GlyphKey:
      """As '__copy__': C++ copies a QCRhiColorGlyphCache::GlyphKey whole."""
      return QCRhiColorGlyphCache.GlyphKey(self)

    @overload(THIS)
    def __eq__(self, o: QCRhiColorGlyphCache.GlyphKey) -> bool:
      """
      Calls Qt's 'bool QCRhiColorGlyphCache::GlyphKey::operator==(const
      GlyphKey &o) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qcrhicolorglyphcache-glyphkey.html#operator==

      Parameters
      ----------

      o : QCRhiColorGlyphCache.GlyphKey
        Passed on as a value: Qt reads the C++
        QCRhiColorGlyphCache::GlyphKey, which stays Python's own.
      """
      #  bool QCRhiColorGlyphCache::GlyphKey::operator==(const GlyphKey &o)
      #      const
      return self.uglySide.call(
          'ritual_ZNK20QCRhiColorGlyphCache8GlyphKeyeqERKS0_',
          self._valueOf(o),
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
      'QCRhiColorGlyphCache::GlyphKey::GlyphKey()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcrhicolorglyphcache-glyphkey.html#GlyphKey
      """
      #  QCRhiColorGlyphCache::GlyphKey::GlyphKey()
      self._noteCreation(
          QCRhiColorGlyphCache.GlyphKey, lambda: Rituals.callFrom(
              'QtCanvasPainter',
              'ritual_ZN20QCRhiColorGlyphCache8GlyphKeyC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QCRhiColorGlyphCache.GlyphKey) -> None:
      """
      Notes what was given, for Qt's
      'QCRhiColorGlyphCache::GlyphKey::GlyphKey(const
      QCRhiColorGlyphCache::GlyphKey &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qcrhicolorglyphcache-glyphkey.html#GlyphKey

      Parameters
      ----------

      other : QCRhiColorGlyphCache.GlyphKey
        Passed on as a value: Qt reads the C++
        QCRhiColorGlyphCache::GlyphKey, which stays Python's own.
      """
      #  QCRhiColorGlyphCache::GlyphKey::GlyphKey(const
      #      QCRhiColorGlyphCache::GlyphKey &other)
      self._noteCreation(
          QCRhiColorGlyphCache.GlyphKey, lambda: Rituals.callFrom(
              'QtCanvasPainter',
              'ritual_ZN20QCRhiColorGlyphCache8GlyphKeyC1ERKS0_',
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

  #  Qt's 'QSet<QCRhiColorGlyphCache::GlyphKey>': the set of
  #  QCRhiColorGlyphCache::GlyphKey, which 'QSet[GlyphKey]' gives. It is made
  #  here, so that there is one as soon as there can be a
  #  QCRhiColorGlyphCache::GlyphKey.
  QSet.createSpecialization(
      GlyphKey, 'value',
      make='ritual_qset_make_QCRhiColorGlyphCache__GlyphKey',
      add='ritual_qset_add_QCRhiColorGlyphCache__GlyphKey',
      size='ritual_qset_size_QCRhiColorGlyphCache__GlyphKey',
      at='ritual_qset_at_QCRhiColorGlyphCache__GlyphKey',
      drop='ritual_qset_drop_QCRhiColorGlyphCache__GlyphKey',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCRhiColorGlyphCache'

  #  What C++ makes a QCRhiColorGlyphCache of, unasked, where a
  #  QCRhiColorGlyphCache is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QCRhiColorGlyphCache is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QRhi',)

  #  Qt's '~QCRhiColorGlyphCache()'. Naming it makes this a value class:
  #  Python owns every C++ QCRhiColorGlyphCache behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QCRhiColorGlyphCacheD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCRhiColorGlyphCache, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_rhi = Field()
  m_atlas = Field()
  m_batch = Field()
  m_allocator = Field()
  m_referencedThisFrame = Field()
  m_referencedPrevFrame = Field()
  m_unusedGlyphs = Field()
  m_invalidGlyph = Field()
  m_atlasSize = Field()
  m_maxAtlasSize = Field()
  m_atlasImage = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rhi.GET
  def _getM_rhi(self) -> Optional[QRhi]:
    """
    Reads Qt's data member 'QRhi * QCRhiColorGlyphCache::m_rhi'.
    """
    #  reads the data member QRhi * QCRhiColorGlyphCache::m_rhi
    address = self.uglySide.call('ritual_get_20QCRhiColorGlyphCache5m_rhi')
    from ..QtGui import QRhi
    return QRhi._cuteAt(address)

  @m_atlas.GET
  def _getM_atlas(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture * QCRhiColorGlyphCache::m_atlas'.
    """
    #  reads the data member QRhiTexture * QCRhiColorGlyphCache::m_atlas
    address = self.uglySide.call('ritual_get_20QCRhiColorGlyphCache7m_atlas')
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @m_batch.GET
  def _getM_batch(self) -> Optional[QRhiResourceUpdateBatch]:
    """
    Reads Qt's data member 'QRhiResourceUpdateBatch *
    QCRhiColorGlyphCache::m_batch'.
    """
    #  reads the data member QRhiResourceUpdateBatch *
    #      QCRhiColorGlyphCache::m_batch
    address = self.uglySide.call('ritual_get_20QCRhiColorGlyphCache7m_batch')
    from ..QtGui import QRhiResourceUpdateBatch
    return QRhiResourceUpdateBatch._cuteAt(address)

  @m_allocator.GET
  def _getM_allocator(self) -> Optional[QCAreaAllocator]:
    """
    Reads Qt's data member 'QCAreaAllocator *
    QCRhiColorGlyphCache::m_allocator'.
    """
    #  reads the data member QCAreaAllocator *
    #      QCRhiColorGlyphCache::m_allocator
    address = self.uglySide.call(
        'ritual_get_20QCRhiColorGlyphCache11m_allocator',
    )
    from . import QCAreaAllocator
    return QCAreaAllocator._cuteAt(address)

  @m_referencedThisFrame.GET
  def _getM_referencedThisFrame(self) -> QSet[GlyphKey]:
    """
    Reads Qt's data member 'QSet<QCRhiColorGlyphCache::GlyphKey>
    QCRhiColorGlyphCache::m_referencedThisFrame' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QCRhiColorGlyphCache. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<GlyphKey>
    #      QCRhiColorGlyphCache::m_referencedThisFrame
    address = self.uglySide.call(
        'ritual_get_20QCRhiColorGlyphCache21m_referencedThisFrame',
    )
    return QSet[QCRhiColorGlyphCache.GlyphKey]._cuteInside(address, self)

  @m_referencedPrevFrame.GET
  def _getM_referencedPrevFrame(self) -> QSet[GlyphKey]:
    """
    Reads Qt's data member 'QSet<QCRhiColorGlyphCache::GlyphKey>
    QCRhiColorGlyphCache::m_referencedPrevFrame' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QCRhiColorGlyphCache. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<GlyphKey>
    #      QCRhiColorGlyphCache::m_referencedPrevFrame
    address = self.uglySide.call(
        'ritual_get_20QCRhiColorGlyphCache21m_referencedPrevFrame',
    )
    return QSet[QCRhiColorGlyphCache.GlyphKey]._cuteInside(address, self)

  @m_unusedGlyphs.GET
  def _getM_unusedGlyphs(self) -> QSet[GlyphKey]:
    """
    Reads Qt's data member 'QSet<QCRhiColorGlyphCache::GlyphKey>
    QCRhiColorGlyphCache::m_unusedGlyphs' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QCRhiColorGlyphCache. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<GlyphKey>
    #      QCRhiColorGlyphCache::m_unusedGlyphs
    address = self.uglySide.call(
        'ritual_get_20QCRhiColorGlyphCache14m_unusedGlyphs',
    )
    return QSet[QCRhiColorGlyphCache.GlyphKey]._cuteInside(address, self)

  @m_invalidGlyph.GET
  def _getM_invalidGlyph(self) -> GlyphData:
    """
    Reads Qt's data member 'QCRhiColorGlyphCache::GlyphData
    QCRhiColorGlyphCache::m_invalidGlyph'.
    """
    #  reads the data member const GlyphData
    #      QCRhiColorGlyphCache::m_invalidGlyph
    address = self.uglySide.call(
        'ritual_get_20QCRhiColorGlyphCache14m_invalidGlyph',
    )
    return QCRhiColorGlyphCache.GlyphData._cuteOwning(address)

  @m_atlasSize.GET
  def _getM_atlasSize(self) -> int:
    """
    Reads Qt's data member 'int QCRhiColorGlyphCache::m_atlasSize'.
    """
    #  reads the data member int QCRhiColorGlyphCache::m_atlasSize
    return self.uglySide.call(
        'ritual_get_20QCRhiColorGlyphCache11m_atlasSize',
    )

  @m_maxAtlasSize.GET
  def _getM_maxAtlasSize(self) -> int:
    """
    Reads Qt's data member 'int QCRhiColorGlyphCache::m_maxAtlasSize'.
    """
    #  reads the data member int QCRhiColorGlyphCache::m_maxAtlasSize
    return self.uglySide.call(
        'ritual_get_20QCRhiColorGlyphCache14m_maxAtlasSize',
    )

  @m_atlasImage.GET
  def _getM_atlasImage(self) -> QImage:
    """
    Reads Qt's data member 'QImage QCRhiColorGlyphCache::m_atlasImage' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QCRhiColorGlyphCache. It keeps this object alive
    while it is held.
    """
    #  reads the data member QImage QCRhiColorGlyphCache::m_atlasImage
    address = self.uglySide.call(
        'ritual_get_20QCRhiColorGlyphCache12m_atlasImage',
    )
    from ..QtGui import QImage
    return QImage._cuteInside(address, self)

  def texture(self) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture *QCRhiColorGlyphCache::texture() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcrhicolorglyphcache.html#texture

    Returns
    -------

    Optional[QRhiTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiTexture *QCRhiColorGlyphCache::texture() const
    address = self.uglySide.call(
        'ritual_ZNK20QCRhiColorGlyphCache7textureEv',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QCRhiColorGlyphCache::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcrhicolorglyphcache.html#isEmpty
    """
    #  bool QCRhiColorGlyphCache::isEmpty() const
    return self.uglySide.call('ritual_ZNK20QCRhiColorGlyphCache7isEmptyEv')

  def useTextureResizeWorkaround(self) -> bool:
    """
    Calls Qt's 'bool QCRhiColorGlyphCache::useTextureResizeWorkaround()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcrhicolorglyphcache.html
    """
    #  bool QCRhiColorGlyphCache::useTextureResizeWorkaround() const
    return self.uglySide.call(
        'ritual_ZNK20QCRhiColorGlyphCache26useTextureResizeWorkaroundEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rhi.SET
  def _setM_rhi(self, value: QRhi) -> None:
    """
    Writes Qt's data member 'QRhi * QCRhiColorGlyphCache::m_rhi'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhi
    if not isinstance(value, (QRhi, NoneType)):
      raise TypeException('m_rhi', value, QRhi, NoneType)
    #  writes the data member QRhi * QCRhiColorGlyphCache::m_rhi
    self.uglySide.call(
        'ritual_set_20QCRhiColorGlyphCache5m_rhi', self._addressOf(value),
    )

  @m_atlas.SET
  def _setM_atlas(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture * QCRhiColorGlyphCache::m_atlas'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException('m_atlas', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture * QCRhiColorGlyphCache::m_atlas
    self.uglySide.call(
        'ritual_set_20QCRhiColorGlyphCache7m_atlas', self._addressOf(value),
    )

  @m_batch.SET
  def _setM_batch(self, value: QRhiResourceUpdateBatch) -> None:
    """
    Writes Qt's data member 'QRhiResourceUpdateBatch *
    QCRhiColorGlyphCache::m_batch'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QRhiResourceUpdateBatch
    if not isinstance(value, (QRhiResourceUpdateBatch, NoneType)):
      raise TypeException(
          'm_batch', value, QRhiResourceUpdateBatch, NoneType)
    #  writes the data member QRhiResourceUpdateBatch *
    #      QCRhiColorGlyphCache::m_batch
    self.uglySide.call(
        'ritual_set_20QCRhiColorGlyphCache7m_batch', self._addressOf(value),
    )

  @m_allocator.SET
  def _setM_allocator(self, value: QCAreaAllocator) -> None:
    """
    Writes Qt's data member 'QCAreaAllocator *
    QCRhiColorGlyphCache::m_allocator'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QCAreaAllocator
    if not isinstance(value, (QCAreaAllocator, NoneType)):
      raise TypeException('m_allocator', value, QCAreaAllocator, NoneType)
    #  writes the data member QCAreaAllocator *
    #      QCRhiColorGlyphCache::m_allocator
    self.uglySide.call(
        'ritual_set_20QCRhiColorGlyphCache11m_allocator',
        self._addressOf(value),
    )

  @m_referencedThisFrame.SET
  def _setM_referencedThisFrame(self, value: QSet[GlyphKey]) -> None:
    """
    Writes Qt's data member 'QSet<QCRhiColorGlyphCache::GlyphKey>
    QCRhiColorGlyphCache::m_referencedThisFrame'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet[QCRhiColorGlyphCache.GlyphKey](value)
    if not isinstance(value, QSet[QCRhiColorGlyphCache.GlyphKey]):
      raise TypeException(
          'm_referencedThisFrame', value, QSet[QCRhiColorGlyphCache.GlyphKey])
    #  writes the data member QSet<GlyphKey>
    #      QCRhiColorGlyphCache::m_referencedThisFrame
    self.uglySide.call(
        'ritual_set_20QCRhiColorGlyphCache21m_referencedThisFrame',
        self._valueOf(value),
    )

  @m_referencedPrevFrame.SET
  def _setM_referencedPrevFrame(self, value: QSet[GlyphKey]) -> None:
    """
    Writes Qt's data member 'QSet<QCRhiColorGlyphCache::GlyphKey>
    QCRhiColorGlyphCache::m_referencedPrevFrame'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet[QCRhiColorGlyphCache.GlyphKey](value)
    if not isinstance(value, QSet[QCRhiColorGlyphCache.GlyphKey]):
      raise TypeException(
          'm_referencedPrevFrame', value, QSet[QCRhiColorGlyphCache.GlyphKey])
    #  writes the data member QSet<GlyphKey>
    #      QCRhiColorGlyphCache::m_referencedPrevFrame
    self.uglySide.call(
        'ritual_set_20QCRhiColorGlyphCache21m_referencedPrevFrame',
        self._valueOf(value),
    )

  @m_unusedGlyphs.SET
  def _setM_unusedGlyphs(self, value: QSet[GlyphKey]) -> None:
    """
    Writes Qt's data member 'QSet<QCRhiColorGlyphCache::GlyphKey>
    QCRhiColorGlyphCache::m_unusedGlyphs'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet[QCRhiColorGlyphCache.GlyphKey](value)
    if not isinstance(value, QSet[QCRhiColorGlyphCache.GlyphKey]):
      raise TypeException(
          'm_unusedGlyphs', value, QSet[QCRhiColorGlyphCache.GlyphKey])
    #  writes the data member QSet<GlyphKey>
    #      QCRhiColorGlyphCache::m_unusedGlyphs
    self.uglySide.call(
        'ritual_set_20QCRhiColorGlyphCache14m_unusedGlyphs',
        self._valueOf(value),
    )

  @m_atlasSize.SET
  def _setM_atlasSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCRhiColorGlyphCache::m_atlasSize'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_atlasSize', value, int)
    #  writes the data member int QCRhiColorGlyphCache::m_atlasSize
    self.uglySide.call(
        'ritual_set_20QCRhiColorGlyphCache11m_atlasSize', value,
    )

  @m_maxAtlasSize.SET
  def _setM_maxAtlasSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCRhiColorGlyphCache::m_maxAtlasSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_maxAtlasSize', value, int)
    #  writes the data member int QCRhiColorGlyphCache::m_maxAtlasSize
    self.uglySide.call(
        'ritual_set_20QCRhiColorGlyphCache14m_maxAtlasSize', value,
    )

  @m_atlasImage.SET
  def _setM_atlasImage(self, value: QImage) -> None:
    """
    Writes Qt's data member 'QImage QCRhiColorGlyphCache::m_atlasImage'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QImage
    if not isinstance(value, QImage):
      raise TypeException('m_atlasImage', value, QImage)
    #  writes the data member QImage QCRhiColorGlyphCache::m_atlasImage
    self.uglySide.call(
        'ritual_set_20QCRhiColorGlyphCache12m_atlasImage',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCRhiColorGlyphCache:
    """
    Gives a new QCRhiColorGlyphCache made by Qt's copy constructor: a C++
    QCRhiColorGlyphCache of its own, which Python owns, holding what this one
    holds.
    """
    return QCRhiColorGlyphCache(self)

  def __deepcopy__(self, memo: dict) -> QCRhiColorGlyphCache:
    """As '__copy__': C++ copies a QCRhiColorGlyphCache whole."""
    return QCRhiColorGlyphCache(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QRhi)
  @overload(NoneType)
  def __init__(self, rhi: Optional[QRhi]) -> None:
    """
    Notes what was given, for Qt's
    'QCRhiColorGlyphCache::QCRhiColorGlyphCache(QRhi *rhi)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcrhicolorglyphcache.html#QCRhiColorGlyphCache

    Parameters
    ----------

    rhi : Optional[QRhi]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QCRhiColorGlyphCache::QCRhiColorGlyphCache(QRhi *rhi)
    self._noteCreation(QCRhiColorGlyphCache, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN20QCRhiColorGlyphCacheC1EP4QRhi',
        self._addressOf(rhi),
    ))

  @overload(THIS)
  def __init__(self, other: QCRhiColorGlyphCache) -> None:
    """
    Notes what was given, for Qt's
    'QCRhiColorGlyphCache::QCRhiColorGlyphCache(const QCRhiColorGlyphCache
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcrhicolorglyphcache.html#QCRhiColorGlyphCache

    Parameters
    ----------

    other : QCRhiColorGlyphCache
      Passed on as a value: Qt reads the C++ QCRhiColorGlyphCache, which
      stays Python's own.
    """
    #  QCRhiColorGlyphCache::QCRhiColorGlyphCache(const QCRhiColorGlyphCache
    #      &other)
    self._noteCreation(QCRhiColorGlyphCache, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN20QCRhiColorGlyphCacheC1ERKS_',
        self._valueOf(other),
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

  @overload(QPointF, QGlyphRun, QColor, QTransform, float, int, int)
  @overload(QPointF, QGlyphRun, QColor, QTransform, float, int, NoneType)
  @overload(QPointF, QGlyphRun, QColor, QTransform, float, NoneType, int)
  @overload(
      QPointF, QGlyphRun, QColor, QTransform, float, NoneType, NoneType,
  )
  def addGlyphRun(
      self,
      glyphPos: QPointF,
      run: QGlyphRun,
      color: QColor,
      transform: QTransform,
      devicePixelRatio: float,
      verts: Optional[int],
      indices: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QCRhiColorGlyphCache::addGlyphRun(QPointF glyphPos,
    const QGlyphRun &run, QColor color, const QTransform &transform, float
    devicePixelRatio, QCRhiDistanceFieldGlyphCache::VertexList *verts,
    QCRhiDistanceFieldGlyphCache::IndexList *indices)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcrhicolorglyphcache.html#addGlyphRun

    Parameters
    ----------

    glyphPos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    run : QGlyphRun
      Passed on as a value: Qt reads the C++ QGlyphRun, which stays Python's
      own.

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.

    transform : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.

    devicePixelRatio : float
      Passed on as it is.

    verts : Optional[int]
      The address of a 'QCRhiDistanceFieldGlyphCache::VertexList', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    indices : Optional[int]
      The address of a 'QCRhiDistanceFieldGlyphCache::IndexList', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  void QCRhiColorGlyphCache::addGlyphRun(QPointF glyphPos, const
    #      QGlyphRun &run, QColor color, const QTransform &transform, float
    #      devicePixelRatio, QCRhiDistanceFieldGlyphCache::VertexList *verts,
    #      QCRhiDistanceFieldGlyphCache::IndexList *indices)
    self.uglySide.call(
        'ritual_ZN20QCRhiColorGlyphCache11addGlyphRunE7QPointFRK9QGlyphRun6'
        'QColorRK10QTransformfP15QVarLengthArrayIN28QCRhiDistanceFieldGlyph'
        'Cache15TexturedPoint2DELx256EEPS8_IjLx384EE',
        self._valueOf(glyphPos, 'QPointF'), self._valueOf(run),
        self._valueOf(color), self._valueOf(transform), devicePixelRatio,
        verts, indices,
    )

  @overload(QRhiResourceUpdateBatch)
  @overload(NoneType)
  def commitResourceUpdate(
      self,
      batch: Optional[QRhiResourceUpdateBatch],
  ) -> None:
    """
    Calls Qt's 'void
    QCRhiColorGlyphCache::commitResourceUpdate(QRhiResourceUpdateBatch
    *batch)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcrhicolorglyphcache.html#commitResourceUpdate

    Parameters
    ----------

    batch : Optional[QRhiResourceUpdateBatch]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void
    #      QCRhiColorGlyphCache::commitResourceUpdate(QRhiResourceUpdateBatch
    #      *batch)
    self.uglySide.call(
        'ritual_ZN20QCRhiColorGlyphCache20commitResourceUpdateEP23QRhiResou'
        'rceUpdateBatch',
        self._addressOf(batch),
    )

  def optimizeAfterRendering(self) -> None:
    """
    Calls Qt's 'void QCRhiColorGlyphCache::optimizeAfterRendering()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcrhicolorglyphcache.html#optimizeAfterRendering
    """
    #  void QCRhiColorGlyphCache::optimizeAfterRendering()
    self.uglySide.call(
        'ritual_ZN20QCRhiColorGlyphCache22optimizeAfterRenderingEv',
    )

  def ensureAtlas(self) -> None:
    """
    Calls Qt's 'void QCRhiColorGlyphCache::ensureAtlas()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcrhicolorglyphcache.html#ensureAtlas
    """
    #  void QCRhiColorGlyphCache::ensureAtlas()
    self.uglySide.call('ritual_ZN20QCRhiColorGlyphCache11ensureAtlasEv')

  @overload(int)
  def growAtlas(self, requiredSize: int) -> None:
    """
    Calls Qt's 'void QCRhiColorGlyphCache::growAtlas(int requiredSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcrhicolorglyphcache.html#growAtlas

    Parameters
    ----------

    requiredSize : int
      Passed on as it is.
    """
    #  void QCRhiColorGlyphCache::growAtlas(int requiredSize)
    self.uglySide.call(
        'ritual_ZN20QCRhiColorGlyphCache9growAtlasEi', requiredSize,
    )

  @overload(GlyphKey, QFontEngine, QColor, QTransform)
  @overload(GlyphKey, NoneType, QColor, QTransform)
  def ensureGlyph(
      self,
      key: GlyphKey,
      fe: Optional[QFontEngine],
      color: QColor,
      rasterTransform: QTransform,
  ) -> GlyphData:
    """
    Calls Qt's 'const GlyphData &QCRhiColorGlyphCache::ensureGlyph(const
    GlyphKey &key, QFontEngine *fe, QColor color, const QTransform
    &rasterTransform)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcrhicolorglyphcache.html#ensureGlyph

    Parameters
    ----------

    key : GlyphKey
      Passed on as a value: Qt reads the C++ QCRhiColorGlyphCache::GlyphKey,
      which stays Python's own.

    fe : Optional[QFontEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.

    rasterTransform : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.

    Returns
    -------

    GlyphData
      A new cute QCRhiColorGlyphCache::GlyphData around the copy Qt gave
      back. Python owns it.
    """
    #  const GlyphData &QCRhiColorGlyphCache::ensureGlyph(const GlyphKey
    #      &key, QFontEngine *fe, QColor color, const QTransform
    #      &rasterTransform)
    address = self.uglySide.call(
        'ritual_ZN20QCRhiColorGlyphCache11ensureGlyphERKNS_8GlyphKeyEP11QFo'
        'ntEngine6QColorRK10QTransform',
        self._valueOf(key), self._addressOf(fe), self._valueOf(color),
        self._valueOf(rasterTransform),
    )
    return QCRhiColorGlyphCache.GlyphData._cuteOwning(address)

  @overload(GlyphKey, GlyphData)
  def referenceGlyph(self, key: GlyphKey, gd: GlyphData) -> None:
    """
    Calls Qt's 'void QCRhiColorGlyphCache::referenceGlyph(const GlyphKey
    &key, GlyphData &gd)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcrhicolorglyphcache.html#referenceGlyph

    Parameters
    ----------

    key : GlyphKey
      Passed on as a value: Qt reads the C++ QCRhiColorGlyphCache::GlyphKey,
      which stays Python's own.

    gd : GlyphData
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QCRhiColorGlyphCache::referenceGlyph(const GlyphKey &key,
    #      GlyphData &gd)
    self.uglySide.call(
        'ritual_ZN20QCRhiColorGlyphCache14referenceGlyphERKNS_8GlyphKeyERNS'
        '_9GlyphDataE',
        self._valueOf(key), self._addressOf(gd),
    )

  @overload(QSize)
  def evictUntilAllocated(self, allocSize: QSize) -> QRect:
    """
    Calls Qt's 'QRect QCRhiColorGlyphCache::evictUntilAllocated(const QSize
    &allocSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcrhicolorglyphcache.html#evictUntilAllocated

    Parameters
    ----------

    allocSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QCRhiColorGlyphCache::evictUntilAllocated(const QSize
    #      &allocSize)
    address = self.uglySide.call(
        'ritual_ZN20QCRhiColorGlyphCache19evictUntilAllocatedERK5QSize',
        self._valueOf(allocSize),
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(QSet[GlyphKey])
  def releaseGlyphs(self, glyphs: QSet[GlyphKey]) -> None:
    """
    Calls Qt's 'void QCRhiColorGlyphCache::releaseGlyphs(const QSet<GlyphKey>
    &glyphs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcrhicolorglyphcache.html#releaseGlyphs

    Parameters
    ----------

    glyphs : QSet[GlyphKey]
      Passed on as a set of Qt: Qt reads the C++ set, which stays Python's
      own. A set, frozenset, list or tuple of Python is made into one first,
      and refused when an element does not fit.
    """
    #  void QCRhiColorGlyphCache::releaseGlyphs(const QSet<GlyphKey> &glyphs)
    self.uglySide.call(
        'ritual_ZN20QCRhiColorGlyphCache13releaseGlyphsERK4QSetINS_8GlyphKe'
        'yEE',
        self._valueOf(glyphs),
    )
