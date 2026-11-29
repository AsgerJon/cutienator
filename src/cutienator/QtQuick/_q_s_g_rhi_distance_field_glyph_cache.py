"""
QSGRhiDistanceFieldGlyphCache binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgrhidistancefieldglyphcache_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QSGRhiDistanceFieldGlyphCache to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QSGDistanceFieldGlyphCache

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtGui import QDistanceField, QRawFont, QRhiResourceUpdateBatch
  from . import QSGDefaultRenderContext
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDistanceField = WAIT['QDistanceField']
  QRawFont = WAIT['QRawFont']
  QRhiResourceUpdateBatch = WAIT['QRhiResourceUpdateBatch']
  QSGDefaultRenderContext = WAIT['QSGDefaultRenderContext']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGRhiDistanceFieldGlyphCache(QSGDistanceFieldGlyphCache):
  """
  The cute side of Qt's QSGRhiDistanceFieldGlyphCache: a plain Python object
  standing in front of one C++ QSGRhiDistanceFieldGlyphCache.

  It is built on the cute 'QSGDistanceFieldGlyphCache', as Qt's
  QSGRhiDistanceFieldGlyphCache is built on Qt's QSGDistanceFieldGlyphCache,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGRhiDistanceFieldGlyphCache that has a ritual and
  that Python can call so far, 11 names in all: 'storeGlyphs',
  'useTextureResizeWorkaround', 'createFullSizeTextures', 'isActive',
  'maxTextureSize', 'setMaxTextureCount', 'maxTextureCount',
  'commitResourceUpdates', 'eightBitFormatIsAlphaSwizzled',
  'screenSpaceDerivativesSupported', 'loadPregeneratedCache'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QSGRhiDistanceFieldGlyphCache that Python can read are attributes, 5 in
  all: 'm_rc', 'm_rhi', 'm_maxTextureSize', 'm_maxTextureCount',
  'm_areaAllocator'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGRhiDistanceFieldGlyphCache::~QSGRhiDistanceFieldGlyphCache()':
    the destructor: Python never removes a C++ QSGRhiDistanceFieldGlyphCache.
  - Qt's 'void QSGRhiDistanceFieldGlyphCache::requestGlyphs(const
    QSet<glyph_t> &glyphs)': names 'QSet<glyph_t>', which has no cute class
    yet.
  - Qt's 'void QSGRhiDistanceFieldGlyphCache::referenceGlyphs(const
    QSet<glyph_t> &glyphs)': names 'QSet<glyph_t>', which has no cute class
    yet.
  - Qt's 'void QSGRhiDistanceFieldGlyphCache::releaseGlyphs(const
    QSet<glyph_t> &glyphs)': names 'QSet<glyph_t>', which has no cute class
    yet.
  - Qt's 'void QSGRhiDistanceFieldGlyphCache::createTexture(TextureInfo
    *texInfo, int width, int height, const void *pixels)': names
    'QSGRhiDistanceFieldGlyphCache::TextureInfo', which has no cute class
    yet.
  - Qt's 'void QSGRhiDistanceFieldGlyphCache::createTexture(TextureInfo
    *texInfo, int width, int height)': names
    'QSGRhiDistanceFieldGlyphCache::TextureInfo', which has no cute class
    yet.
  - Qt's 'void QSGRhiDistanceFieldGlyphCache::resizeTexture(TextureInfo
    *texInfo, int width, int height)': names
    'QSGRhiDistanceFieldGlyphCache::TextureInfo', which has no cute class
    yet.
  - Qt's 'TextureInfo *QSGRhiDistanceFieldGlyphCache::textureInfo(int
    index)': gives 'QSGRhiDistanceFieldGlyphCache::TextureInfo', which has no
    cute class yet.

  What to expect
  --------------

  - The C++ QSGRhiDistanceFieldGlyphCache is created at the first use, not by
    'QSGRhiDistanceFieldGlyphCache(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGRhiDistanceFieldGlyphCache.
  - Each name of Qt's QSGRhiDistanceFieldGlyphCache that has no cute function
    yet, 'createTexture', 'resizeTexture', 'textureInfo', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGRhiDistanceFieldGlyphCache'

  #  A C++ QSGRhiDistanceFieldGlyphCache Python makes is of a C++ class of
  #  ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGRhiDistanceFieldGlyphCache'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGRhiDistanceFieldGlyphCache, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_rc = Field()
  m_rhi = Field()
  m_maxTextureSize = Field()
  m_maxTextureCount = Field()
  m_areaAllocator = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rc.GET
  def _getM_rc(self) -> Optional[QSGDefaultRenderContext]:
    """
    Reads Qt's data member 'QSGDefaultRenderContext *
    QSGRhiDistanceFieldGlyphCache::m_rc'.
    """
    #  reads the data member QSGDefaultRenderContext *
    #      QSGRhiDistanceFieldGlyphCache::m_rc
    address = self.uglySide.call(
        'ritual_get_29QSGRhiDistanceFieldGlyphCache4m_rc',
    )
    from . import QSGDefaultRenderContext
    return QSGDefaultRenderContext._cuteAt(address)

  @m_rhi.GET
  def _getM_rhi(self) -> Optional[QRhi]:
    """
    Reads Qt's data member 'QRhi * QSGRhiDistanceFieldGlyphCache::m_rhi'.
    """
    #  reads the data member QRhi * QSGRhiDistanceFieldGlyphCache::m_rhi
    address = self.uglySide.call(
        'ritual_get_29QSGRhiDistanceFieldGlyphCache5m_rhi',
    )
    from ..QtGui import QRhi
    return QRhi._cuteAt(address)

  @m_maxTextureSize.GET
  def _getM_maxTextureSize(self) -> int:
    """
    Reads Qt's data member 'int
    QSGRhiDistanceFieldGlyphCache::m_maxTextureSize'.
    """
    #  reads the data member int
    #      QSGRhiDistanceFieldGlyphCache::m_maxTextureSize
    return self.uglySide.call(
        'ritual_get_29QSGRhiDistanceFieldGlyphCache16m_maxTextureSize',
    )

  @m_maxTextureCount.GET
  def _getM_maxTextureCount(self) -> int:
    """
    Reads Qt's data member 'int
    QSGRhiDistanceFieldGlyphCache::m_maxTextureCount'.
    """
    #  reads the data member int
    #      QSGRhiDistanceFieldGlyphCache::m_maxTextureCount
    return self.uglySide.call(
        'ritual_get_29QSGRhiDistanceFieldGlyphCache17m_maxTextureCount',
    )

  @m_areaAllocator.GET
  def _getM_areaAllocator(self) -> Optional[QSGAreaAllocator]:
    """
    Reads Qt's data member 'QSGAreaAllocator *
    QSGRhiDistanceFieldGlyphCache::m_areaAllocator'.
    """
    #  reads the data member QSGAreaAllocator *
    #      QSGRhiDistanceFieldGlyphCache::m_areaAllocator
    address = self.uglySide.call(
        'ritual_get_29QSGRhiDistanceFieldGlyphCache15m_areaAllocator',
    )
    from . import QSGAreaAllocator
    return QSGAreaAllocator._cuteAt(address)

  def useTextureResizeWorkaround(self) -> bool:
    """
    Calls Qt's 'bool
    QSGRhiDistanceFieldGlyphCache::useTextureResizeWorkaround() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhidistancefieldglyphcache.html
    """
    #  bool QSGRhiDistanceFieldGlyphCache::useTextureResizeWorkaround() const
    return self.uglySide.call(
        'ritual_ZNK29QSGRhiDistanceFieldGlyphCache26useTextureResizeWorkaro'
        'undEv',
    )

  def createFullSizeTextures(self) -> bool:
    """
    Calls Qt's 'bool QSGRhiDistanceFieldGlyphCache::createFullSizeTextures()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhidistancefieldglyphcache.html
    """
    #  bool QSGRhiDistanceFieldGlyphCache::createFullSizeTextures() const
    return self.uglySide.call(
        'ritual_ZNK29QSGRhiDistanceFieldGlyphCache22createFullSizeTexturesE'
        'v',
    )

  def isActive(self) -> bool:
    """
    Calls Qt's 'bool QSGRhiDistanceFieldGlyphCache::isActive() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhidistancefieldglyphcache.html#isActive
    """
    #  bool QSGRhiDistanceFieldGlyphCache::isActive() const
    ritual = 'ritual_ZNK29QSGRhiDistanceFieldGlyphCache8isActiveEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK29QSGRhiDistanceFieldGlyphCache8isActiveEv'
    return self.uglySide.call(ritual)

  def maxTextureSize(self) -> int:
    """
    Calls Qt's 'int QSGRhiDistanceFieldGlyphCache::maxTextureSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhidistancefieldglyphcache.html#maxTextureSize
    """
    #  int QSGRhiDistanceFieldGlyphCache::maxTextureSize() const
    return self.uglySide.call(
        'ritual_ZNK29QSGRhiDistanceFieldGlyphCache14maxTextureSizeEv',
    )

  def maxTextureCount(self) -> int:
    """
    Calls Qt's 'int QSGRhiDistanceFieldGlyphCache::maxTextureCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhidistancefieldglyphcache.html#maxTextureCount
    """
    #  int QSGRhiDistanceFieldGlyphCache::maxTextureCount() const
    return self.uglySide.call(
        'ritual_ZNK29QSGRhiDistanceFieldGlyphCache15maxTextureCountEv',
    )

  def eightBitFormatIsAlphaSwizzled(self) -> bool:
    """
    Calls Qt's 'bool
    QSGRhiDistanceFieldGlyphCache::eightBitFormatIsAlphaSwizzled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhidistancefieldglyphcache.html
    """
    #  bool QSGRhiDistanceFieldGlyphCache::eightBitFormatIsAlphaSwizzled()
    #      const
    ritual = (
        'ritual_ZNK29QSGRhiDistanceFieldGlyphCache29eightBitFormatIsAlphaSw'
        'izzledEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK29QSGRhiDistanceFieldGlyphCache29eightBitFormatIsA'
          'lphaSwizzledEv')
    return self.uglySide.call(ritual)

  def screenSpaceDerivativesSupported(self) -> bool:
    """
    Calls Qt's 'bool
    QSGRhiDistanceFieldGlyphCache::screenSpaceDerivativesSupported() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhidistancefieldglyphcache.html
    """
    #  bool QSGRhiDistanceFieldGlyphCache::screenSpaceDerivativesSupported()
    #      const
    ritual = (
        'ritual_ZNK29QSGRhiDistanceFieldGlyphCache31screenSpaceDerivativesS'
        'upportedEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK29QSGRhiDistanceFieldGlyphCache31screenSpaceDeriva'
          'tivesSupportedEv')
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rc.SET
  def _setM_rc(self, value: QSGDefaultRenderContext) -> None:
    """
    Writes Qt's data member 'QSGDefaultRenderContext *
    QSGRhiDistanceFieldGlyphCache::m_rc'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSGDefaultRenderContext
    if not isinstance(value, (QSGDefaultRenderContext, NoneType)):
      raise TypeException('m_rc', value, QSGDefaultRenderContext, NoneType)
    #  writes the data member QSGDefaultRenderContext *
    #      QSGRhiDistanceFieldGlyphCache::m_rc
    self.uglySide.call(
        'ritual_set_29QSGRhiDistanceFieldGlyphCache4m_rc',
        self._addressOf(value),
    )

  @m_rhi.SET
  def _setM_rhi(self, value: QRhi) -> None:
    """
    Writes Qt's data member 'QRhi * QSGRhiDistanceFieldGlyphCache::m_rhi'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhi
    if not isinstance(value, (QRhi, NoneType)):
      raise TypeException('m_rhi', value, QRhi, NoneType)
    #  writes the data member QRhi * QSGRhiDistanceFieldGlyphCache::m_rhi
    self.uglySide.call(
        'ritual_set_29QSGRhiDistanceFieldGlyphCache5m_rhi',
        self._addressOf(value),
    )

  @m_maxTextureSize.SET
  def _setM_maxTextureSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSGRhiDistanceFieldGlyphCache::m_maxTextureSize'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_maxTextureSize', value, int)
    #  writes the data member int
    #      QSGRhiDistanceFieldGlyphCache::m_maxTextureSize
    self.uglySide.call(
        'ritual_set_29QSGRhiDistanceFieldGlyphCache16m_maxTextureSize',
        value,
    )

  @m_maxTextureCount.SET
  def _setM_maxTextureCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSGRhiDistanceFieldGlyphCache::m_maxTextureCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_maxTextureCount', value, int)
    #  writes the data member int
    #      QSGRhiDistanceFieldGlyphCache::m_maxTextureCount
    self.uglySide.call(
        'ritual_set_29QSGRhiDistanceFieldGlyphCache17m_maxTextureCount',
        value,
    )

  @m_areaAllocator.SET
  def _setM_areaAllocator(self, value: QSGAreaAllocator) -> None:
    """
    Writes Qt's data member 'QSGAreaAllocator *
    QSGRhiDistanceFieldGlyphCache::m_areaAllocator'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QSGAreaAllocator
    if not isinstance(value, (QSGAreaAllocator, NoneType)):
      raise TypeException(
          'm_areaAllocator', value, QSGAreaAllocator, NoneType)
    #  writes the data member QSGAreaAllocator *
    #      QSGRhiDistanceFieldGlyphCache::m_areaAllocator
    self.uglySide.call(
        'ritual_set_29QSGRhiDistanceFieldGlyphCache15m_areaAllocator',
        self._addressOf(value),
    )

  @overload(int)
  def setMaxTextureCount(self, max: int) -> None:
    """
    Calls Qt's 'void QSGRhiDistanceFieldGlyphCache::setMaxTextureCount(int
    max)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhidistancefieldglyphcache.html

    Parameters
    ----------

    max : int
      Passed on as it is.
    """
    #  void QSGRhiDistanceFieldGlyphCache::setMaxTextureCount(int max)
    self.uglySide.call(
        'ritual_ZN29QSGRhiDistanceFieldGlyphCache18setMaxTextureCountEi',
        max,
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

  @overload(QSGDefaultRenderContext, QRawFont, int)
  @overload(NoneType, QRawFont, int)
  def __init__(
      self,
      rc: Optional[QSGDefaultRenderContext],
      font: QRawFont,
      renderTypeQuality: int,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QSGRhiDistanceFieldGlyphCache::QSGRhiDistanceFieldGlyphCache(
    QSGDefaultRenderContext *rc, const QRawFont &font, int
    renderTypeQuality)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhidistancefieldglyphcache.html

    Parameters
    ----------

    rc : Optional[QSGDefaultRenderContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    font : QRawFont
      Passed on as a value: Qt reads the C++ QRawFont, which stays Python's
      own.

    renderTypeQuality : int
      Passed on as it is.
    """
    #  QSGRhiDistanceFieldGlyphCache::QSGRhiDistanceFieldGlyphCache(
    #      QSGDefaultRenderContext *rc, const QRawFont &font, int
    #      renderTypeQuality)
    self._noteCreation(QSGRhiDistanceFieldGlyphCache, lambda: Rituals.call(
        'ritual_ZN29QSGRhiDistanceFieldGlyphCacheC1EP23QSGDefaultRenderCont'
        'extRK8QRawFonti',
        self._addressOf(rc), self._valueOf(font), renderTypeQuality,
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

  @overload(QList[QDistanceField])
  def storeGlyphs(self, glyphs: QList[QDistanceField]) -> None:
    """
    Calls Qt's 'void QSGRhiDistanceFieldGlyphCache::storeGlyphs(const
    QList<QDistanceField> &glyphs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhidistancefieldglyphcache.html#storeGlyphs

    Parameters
    ----------

    glyphs : QList[QDistanceField]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QSGRhiDistanceFieldGlyphCache::storeGlyphs(const
    #      QList<QDistanceField> &glyphs)
    self.uglySide.call(
        'ritual_ZN29QSGRhiDistanceFieldGlyphCache11storeGlyphsERK5QListI14Q'
        'DistanceFieldE',
        self._valueOf(glyphs),
    )

  @overload(QRhiResourceUpdateBatch)
  @overload(NoneType)
  def commitResourceUpdates(
      self,
      mergeInto: Optional[QRhiResourceUpdateBatch],
  ) -> None:
    """
    Calls Qt's 'void QSGRhiDistanceFieldGlyphCache::commitResourceUpdates(
    QRhiResourceUpdateBatch *mergeInto)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhidistancefieldglyphcache.html

    Parameters
    ----------

    mergeInto : Optional[QRhiResourceUpdateBatch]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGRhiDistanceFieldGlyphCache::commitResourceUpdates(
    #      QRhiResourceUpdateBatch *mergeInto)
    self.uglySide.call(
        'ritual_ZN29QSGRhiDistanceFieldGlyphCache21commitResourceUpdatesEP2'
        '3QRhiResourceUpdateBatch',
        self._addressOf(mergeInto),
    )

  @overload(QRawFont)
  def loadPregeneratedCache(self, font: QRawFont) -> bool:
    """
    Calls Qt's 'bool
    QSGRhiDistanceFieldGlyphCache::loadPregeneratedCache(const QRawFont
    &font)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhidistancefieldglyphcache.html

    Parameters
    ----------

    font : QRawFont
      Passed on as a value: Qt reads the C++ QRawFont, which stays Python's
      own.
    """
    #  bool QSGRhiDistanceFieldGlyphCache::loadPregeneratedCache(const
    #      QRawFont &font)
    return self.uglySide.call(
        'ritual_ZN29QSGRhiDistanceFieldGlyphCache21loadPregeneratedCacheERK'
        '8QRawFont',
        self._valueOf(font),
    )

  @staticmethod
  def createTexture(*__, **_) -> Never:
    """
    - Qt's 'void QSGRhiDistanceFieldGlyphCache::createTexture(TextureInfo
      *texInfo, int width, int height, const void *pixels)': names
      'QSGRhiDistanceFieldGlyphCache::TextureInfo', which has no cute class
      yet.
    - Qt's 'void QSGRhiDistanceFieldGlyphCache::createTexture(TextureInfo
      *texInfo, int width, int height)': names
      'QSGRhiDistanceFieldGlyphCache::TextureInfo', which has no cute class
      yet.
    """
    raise NotImplementedError(
        "'QSGRhiDistanceFieldGlyphCache.createTexture' has no cute function "
        "yet. Qt's 'void "
        "QSGRhiDistanceFieldGlyphCache::createTexture(TextureInfo *texInfo, "
        "int width, int height, const void *pixels)': names "
        "'QSGRhiDistanceFieldGlyphCache::TextureInfo', which has no cute "
        "class yet. Qt's 'void "
        "QSGRhiDistanceFieldGlyphCache::createTexture(TextureInfo *texInfo, "
        "int width, int height)': names "
        "'QSGRhiDistanceFieldGlyphCache::TextureInfo', which has no cute "
        "class yet.")

  @staticmethod
  def resizeTexture(*__, **_) -> Never:
    """
    Qt's 'void QSGRhiDistanceFieldGlyphCache::resizeTexture(TextureInfo
    *texInfo, int width, int height)': names
    'QSGRhiDistanceFieldGlyphCache::TextureInfo', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QSGRhiDistanceFieldGlyphCache.resizeTexture' has no cute function "
        "yet. Qt's 'void "
        "QSGRhiDistanceFieldGlyphCache::resizeTexture(TextureInfo *texInfo, "
        "int width, int height)': names "
        "'QSGRhiDistanceFieldGlyphCache::TextureInfo', which has no cute "
        "class yet.")

  @staticmethod
  def textureInfo(*__, **_) -> Never:
    """
    Qt's 'TextureInfo *QSGRhiDistanceFieldGlyphCache::textureInfo(int
    index)': gives 'QSGRhiDistanceFieldGlyphCache::TextureInfo', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QSGRhiDistanceFieldGlyphCache.textureInfo' has no cute function "
        "yet. Qt's 'TextureInfo "
        "*QSGRhiDistanceFieldGlyphCache::textureInfo(int index)': gives "
        "'QSGRhiDistanceFieldGlyphCache::TextureInfo', which has no cute "
        "class yet.")
