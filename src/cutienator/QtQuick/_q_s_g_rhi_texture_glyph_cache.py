"""
QSGRhiTextureGlyphCache binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgrhitextureglyphcache_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QSGRhiTextureGlyphCache to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtGui import QFontEngine, QImageTextureGlyphCache, QRhiTexture
from ..QtGui import QTextureGlyphCache

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QColor, QFixedPoint, QImage, QRhiResourceUpdateBatch
  from ..QtGui import QTransform
  from . import QSGDefaultRenderContext
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QColor = WAIT['QColor']
  QFixedPoint = WAIT['QFixedPoint']
  QImage = WAIT['QImage']
  QRhiResourceUpdateBatch = WAIT['QRhiResourceUpdateBatch']
  QSGDefaultRenderContext = WAIT['QSGDefaultRenderContext']
  QTransform = WAIT['QTransform']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGRhiTextureGlyphCache(QImageTextureGlyphCache):
  """
  The cute side of Qt's QSGRhiTextureGlyphCache: a plain Python object
  standing in front of one C++ QSGRhiTextureGlyphCache.

  It is built on the cute 'QImageTextureGlyphCache', as Qt's
  QSGRhiTextureGlyphCache is built on Qt's QImageTextureGlyphCache, and has
  everything that class has.

  C++ hands a QSGRhiTextureGlyphCache around as a copy, so every C++
  QSGRhiTextureGlyphCache behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSGRhiTextureGlyphCache that has a ritual and that
  Python can call so far, 15 names in all: 'createTextureData',
  'resizeTextureData', 'beginFillTexture', 'fillTexture', 'endFillTexture',
  'glyphPadding', 'maxTextureWidth', 'maxTextureHeight', 'texture',
  'commitResourceUpdates', 'width', 'height',
  'eightBitFormatIsAlphaSwizzled', 'prepareGlyphImage', 'createEmptyTexture'.
  It can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QSGRhiTextureGlyphCache that Python can read are attributes, 6 in all:
  'm_rc', 'm_rhi', 'm_resizeWithTextureCopy', 'm_texture', 'm_size',
  'm_bgra'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGRhiTextureGlyphCache::~QSGRhiTextureGlyphCache()': the
    destructor: Python removes its C++ QSGRhiTextureGlyphCache by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ QSGRhiTextureGlyphCache is created at the first use, not by
    'QSGRhiTextureGlyphCache(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSGRhiTextureGlyphCache back gives a copy the ritual
    made for Python, in a new cute QSGRhiTextureGlyphCache.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGRhiTextureGlyphCache'

  #  A C++ QSGRhiTextureGlyphCache Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGRhiTextureGlyphCache'

  #  Qt's '~QSGRhiTextureGlyphCache()'. Naming it makes this a value class:
  #  Python owns every C++ QSGRhiTextureGlyphCache behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QSGRhiTextureGlyphCacheD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGRhiTextureGlyphCache, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_rc = Field()
  m_rhi = Field()
  m_resizeWithTextureCopy = Field()
  m_texture = Field()
  m_size = Field()
  m_bgra = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rc.GET
  def _getM_rc(self) -> Optional[QSGDefaultRenderContext]:
    """
    Reads Qt's data member 'QSGDefaultRenderContext *
    QSGRhiTextureGlyphCache::m_rc'.
    """
    #  reads the data member QSGDefaultRenderContext *
    #      QSGRhiTextureGlyphCache::m_rc
    address = self.uglySide.call('ritual_get_23QSGRhiTextureGlyphCache4m_rc')
    from . import QSGDefaultRenderContext
    return QSGDefaultRenderContext._cuteAt(address)

  @m_rhi.GET
  def _getM_rhi(self) -> Optional[QRhi]:
    """
    Reads Qt's data member 'QRhi * QSGRhiTextureGlyphCache::m_rhi'.
    """
    #  reads the data member QRhi * QSGRhiTextureGlyphCache::m_rhi
    address = self.uglySide.call(
        'ritual_get_23QSGRhiTextureGlyphCache5m_rhi',
    )
    from ..QtGui import QRhi
    return QRhi._cuteAt(address)

  @m_resizeWithTextureCopy.GET
  def _getM_resizeWithTextureCopy(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSGRhiTextureGlyphCache::m_resizeWithTextureCopy'.
    """
    #  reads the data member bool
    #      QSGRhiTextureGlyphCache::m_resizeWithTextureCopy
    return self.uglySide.call(
        'ritual_get_23QSGRhiTextureGlyphCache23m_resizeWithTextureCopy',
    )

  @m_texture.GET
  def _getM_texture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture *
    QSGRhiTextureGlyphCache::m_texture'.
    """
    #  reads the data member QRhiTexture * QSGRhiTextureGlyphCache::m_texture
    address = self.uglySide.call(
        'ritual_get_23QSGRhiTextureGlyphCache9m_texture',
    )
    return QRhiTexture._cuteAt(address)

  @m_size.GET
  def _getM_size(self) -> QSize:
    """
    Reads Qt's data member 'QSize QSGRhiTextureGlyphCache::m_size' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSGRhiTextureGlyphCache. It keeps this object alive while it
    is held.
    """
    #  reads the data member QSize QSGRhiTextureGlyphCache::m_size
    address = self.uglySide.call(
        'ritual_get_23QSGRhiTextureGlyphCache6m_size',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_bgra.GET
  def _getM_bgra(self) -> bool:
    """
    Reads Qt's data member 'bool QSGRhiTextureGlyphCache::m_bgra'.
    """
    #  reads the data member bool QSGRhiTextureGlyphCache::m_bgra
    return self.uglySide.call('ritual_get_23QSGRhiTextureGlyphCache6m_bgra')

  def glyphPadding(self) -> int:
    """
    Calls Qt's 'int QSGRhiTextureGlyphCache::glyphPadding() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhitextureglyphcache.html#glyphPadding
    """
    #  int QSGRhiTextureGlyphCache::glyphPadding() const
    ritual = 'ritual_ZNK23QSGRhiTextureGlyphCache12glyphPaddingEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK23QSGRhiTextureGlyphCache12glyphPaddingEv'
    return self.uglySide.call(ritual)

  def maxTextureWidth(self) -> int:
    """
    Calls Qt's 'int QSGRhiTextureGlyphCache::maxTextureWidth() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhitextureglyphcache.html#maxTextureWidth
    """
    #  int QSGRhiTextureGlyphCache::maxTextureWidth() const
    ritual = 'ritual_ZNK23QSGRhiTextureGlyphCache15maxTextureWidthEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK23QSGRhiTextureGlyphCache15maxTextureWidthEv'
    return self.uglySide.call(ritual)

  def maxTextureHeight(self) -> int:
    """
    Calls Qt's 'int QSGRhiTextureGlyphCache::maxTextureHeight() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhitextureglyphcache.html#maxTextureHeight
    """
    #  int QSGRhiTextureGlyphCache::maxTextureHeight() const
    ritual = 'ritual_ZNK23QSGRhiTextureGlyphCache16maxTextureHeightEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK23QSGRhiTextureGlyphCache16maxTextureHeightEv'
    return self.uglySide.call(ritual)

  def texture(self) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture *QSGRhiTextureGlyphCache::texture() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhitextureglyphcache.html#texture

    Returns
    -------

    Optional[QRhiTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiTexture *QSGRhiTextureGlyphCache::texture() const
    address = self.uglySide.call(
        'ritual_ZNK23QSGRhiTextureGlyphCache7textureEv',
    )
    return QRhiTexture._cuteAt(address)

  def width(self) -> int:
    """
    Calls Qt's 'int QSGRhiTextureGlyphCache::width() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrhitextureglyphcache.html#width
    """
    #  int QSGRhiTextureGlyphCache::width() const
    return self.uglySide.call('ritual_ZNK23QSGRhiTextureGlyphCache5widthEv')

  def height(self) -> int:
    """
    Calls Qt's 'int QSGRhiTextureGlyphCache::height() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhitextureglyphcache.html#height
    """
    #  int QSGRhiTextureGlyphCache::height() const
    return self.uglySide.call('ritual_ZNK23QSGRhiTextureGlyphCache6heightEv')

  def eightBitFormatIsAlphaSwizzled(self) -> bool:
    """
    Calls Qt's 'bool QSGRhiTextureGlyphCache::eightBitFormatIsAlphaSwizzled()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhitextureglyphcache.html
    """
    #  bool QSGRhiTextureGlyphCache::eightBitFormatIsAlphaSwizzled() const
    return self.uglySide.call(
        'ritual_ZNK23QSGRhiTextureGlyphCache29eightBitFormatIsAlphaSwizzled'
        'Ev',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rc.SET
  def _setM_rc(self, value: QSGDefaultRenderContext) -> None:
    """
    Writes Qt's data member 'QSGDefaultRenderContext *
    QSGRhiTextureGlyphCache::m_rc'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSGDefaultRenderContext
    if not isinstance(value, (QSGDefaultRenderContext, NoneType)):
      raise TypeException('m_rc', value, QSGDefaultRenderContext, NoneType)
    #  writes the data member QSGDefaultRenderContext *
    #      QSGRhiTextureGlyphCache::m_rc
    self.uglySide.call(
        'ritual_set_23QSGRhiTextureGlyphCache4m_rc', self._addressOf(value),
    )

  @m_rhi.SET
  def _setM_rhi(self, value: QRhi) -> None:
    """
    Writes Qt's data member 'QRhi * QSGRhiTextureGlyphCache::m_rhi'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhi
    if not isinstance(value, (QRhi, NoneType)):
      raise TypeException('m_rhi', value, QRhi, NoneType)
    #  writes the data member QRhi * QSGRhiTextureGlyphCache::m_rhi
    self.uglySide.call(
        'ritual_set_23QSGRhiTextureGlyphCache5m_rhi', self._addressOf(value),
    )

  @m_resizeWithTextureCopy.SET
  def _setM_resizeWithTextureCopy(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSGRhiTextureGlyphCache::m_resizeWithTextureCopy'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_resizeWithTextureCopy', value, bool)
    #  writes the data member bool
    #      QSGRhiTextureGlyphCache::m_resizeWithTextureCopy
    self.uglySide.call(
        'ritual_set_23QSGRhiTextureGlyphCache23m_resizeWithTextureCopy',
        value,
    )

  @m_texture.SET
  def _setM_texture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QSGRhiTextureGlyphCache::m_texture'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException('m_texture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture *
    #      QSGRhiTextureGlyphCache::m_texture
    self.uglySide.call(
        'ritual_set_23QSGRhiTextureGlyphCache9m_texture',
        self._addressOf(value),
    )

  @m_size.SET
  def _setM_size(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QSGRhiTextureGlyphCache::m_size'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_size', value, QSize)
    #  writes the data member QSize QSGRhiTextureGlyphCache::m_size
    self.uglySide.call(
        'ritual_set_23QSGRhiTextureGlyphCache6m_size', self._valueOf(value),
    )

  @m_bgra.SET
  def _setM_bgra(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSGRhiTextureGlyphCache::m_bgra'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_bgra', value, bool)
    #  writes the data member bool QSGRhiTextureGlyphCache::m_bgra
    self.uglySide.call('ritual_set_23QSGRhiTextureGlyphCache6m_bgra', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSGRhiTextureGlyphCache:
    """
    Gives a new QSGRhiTextureGlyphCache made by Qt's copy constructor: a C++
    QSGRhiTextureGlyphCache of its own, which Python owns, holding what this
    one holds.
    """
    return QSGRhiTextureGlyphCache(self)

  def __deepcopy__(self, memo: dict) -> QSGRhiTextureGlyphCache:
    """As '__copy__': C++ copies a QSGRhiTextureGlyphCache whole."""
    return QSGRhiTextureGlyphCache(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSGDefaultRenderContext, QFontEngine.GlyphFormat, QTransform)
  @overload(NoneType, QFontEngine.GlyphFormat, QTransform)
  @overload(
      QSGDefaultRenderContext, QFontEngine.GlyphFormat, QTransform, QColor,
  )
  @overload(NoneType, QFontEngine.GlyphFormat, QTransform, QColor)
  def __init__(
      self,
      rc: Optional[QSGDefaultRenderContext],
      format: QFontEngine.GlyphFormat,
      matrix: QTransform,
      color: Optional[QColor] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QSGRhiTextureGlyphCache::QSGRhiTextureGlyphCache(QSGDefaultRenderContext
    *rc, QFontEngine::GlyphFormat format, const QTransform &matrix, const
    QColor &color)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhitextureglyphcache.html

    Parameters
    ----------

    rc : Optional[QSGDefaultRenderContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    format : QFontEngine.GlyphFormat
      Passed on as its number.

    matrix : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.

    color : Optional[QColor]
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own. May be left out, as in Qt: a new 'QColor()' is then passed on.
    """
    #  QSGRhiTextureGlyphCache::QSGRhiTextureGlyphCache(
    #      QSGDefaultRenderContext *rc, QFontEngine::GlyphFormat format,
    #      const QTransform &matrix, const QColor &color)
    if color is None:
      from ..QtGui import QColor
      color = QColor()
    self._noteCreation(QSGRhiTextureGlyphCache, lambda: Rituals.callFrom(
        'QtQuick',
        'ritual_ZN23QSGRhiTextureGlyphCacheC1EP23QSGDefaultRenderContextN11'
        'QFontEngine11GlyphFormatERK10QTransformRK6QColor',
        self._addressOf(rc), format.value, self._valueOf(matrix),
        self._valueOf(color),
    ))

  @overload(THIS)
  def __init__(self, other: QSGRhiTextureGlyphCache) -> None:
    """
    Notes what was given, for Qt's
    'QSGRhiTextureGlyphCache::QSGRhiTextureGlyphCache(const
    QSGRhiTextureGlyphCache &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhitextureglyphcache.html

    Parameters
    ----------

    other : QSGRhiTextureGlyphCache
      Passed on as a value: Qt reads the C++ QSGRhiTextureGlyphCache, which
      stays Python's own.
    """
    #  QSGRhiTextureGlyphCache::QSGRhiTextureGlyphCache(const
    #      QSGRhiTextureGlyphCache &other)
    self._noteCreation(QSGRhiTextureGlyphCache, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN23QSGRhiTextureGlyphCacheC1ERKS_',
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

  @overload(int, int)
  def createTextureData(self, width: int, height: int) -> None:
    """
    Calls Qt's 'void QSGRhiTextureGlyphCache::createTextureData(int width,
    int height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhitextureglyphcache.html#createTextureData

    Parameters
    ----------

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.
    """
    #  void QSGRhiTextureGlyphCache::createTextureData(int width, int height)
    ritual = 'ritual_ZN23QSGRhiTextureGlyphCache17createTextureDataEii'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN23QSGRhiTextureGlyphCache17createTextureDataEii'
    self.uglySide.call(ritual, width, height)

  @overload(int, int)
  def resizeTextureData(self, width: int, height: int) -> None:
    """
    Calls Qt's 'void QSGRhiTextureGlyphCache::resizeTextureData(int width,
    int height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhitextureglyphcache.html#resizeTextureData

    Parameters
    ----------

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.
    """
    #  void QSGRhiTextureGlyphCache::resizeTextureData(int width, int height)
    ritual = 'ritual_ZN23QSGRhiTextureGlyphCache17resizeTextureDataEii'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN23QSGRhiTextureGlyphCache17resizeTextureDataEii'
    self.uglySide.call(ritual, width, height)

  def beginFillTexture(self) -> None:
    """
    Calls Qt's 'void QSGRhiTextureGlyphCache::beginFillTexture()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhitextureglyphcache.html#beginFillTexture
    """
    #  void QSGRhiTextureGlyphCache::beginFillTexture()
    ritual = 'ritual_ZN23QSGRhiTextureGlyphCache16beginFillTextureEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN23QSGRhiTextureGlyphCache16beginFillTextureEv'
    self.uglySide.call(ritual)

  @overload(QTextureGlyphCache.Coord, int, QFixedPoint)
  def fillTexture(
      self,
      c: QTextureGlyphCache.Coord,
      glyph: int,
      subPixelPosition: QFixedPoint,
  ) -> None:
    """
    Calls Qt's 'void QSGRhiTextureGlyphCache::fillTexture(const Coord &c,
    glyph_t glyph, const QFixedPoint &subPixelPosition)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhitextureglyphcache.html#fillTexture

    Parameters
    ----------

    c : QTextureGlyphCache.Coord
      Passed on as a value: Qt reads the C++ QTextureGlyphCache::Coord, which
      stays Python's own.

    glyph : int
      Passed on as it is.

    subPixelPosition : QFixedPoint
      Passed on as a value: Qt reads the C++ QFixedPoint, which stays
      Python's own.
    """
    #  void QSGRhiTextureGlyphCache::fillTexture(const Coord &c, glyph_t
    #      glyph, const QFixedPoint &subPixelPosition)
    ritual = (
        'ritual_ZN23QSGRhiTextureGlyphCache11fillTextureERKN18QTextureGlyph'
        'Cache5CoordEjRK11QFixedPoint')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN23QSGRhiTextureGlyphCache11fillTextureERKN18QTextur'
          'eGlyphCache5CoordEjRK11QFixedPoint')
    self.uglySide.call(
        ritual, self._valueOf(c), glyph, self._valueOf(subPixelPosition),
    )

  def endFillTexture(self) -> None:
    """
    Calls Qt's 'void QSGRhiTextureGlyphCache::endFillTexture()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhitextureglyphcache.html#endFillTexture
    """
    #  void QSGRhiTextureGlyphCache::endFillTexture()
    ritual = 'ritual_ZN23QSGRhiTextureGlyphCache14endFillTextureEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN23QSGRhiTextureGlyphCache14endFillTextureEv'
    self.uglySide.call(ritual)

  @overload(QRhiResourceUpdateBatch)
  @overload(NoneType)
  def commitResourceUpdates(
      self,
      mergeInto: Optional[QRhiResourceUpdateBatch],
  ) -> None:
    """
    Calls Qt's 'void
    QSGRhiTextureGlyphCache::commitResourceUpdates(QRhiResourceUpdateBatch
    *mergeInto)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhitextureglyphcache.html#commitResourceUpdates

    Parameters
    ----------

    mergeInto : Optional[QRhiResourceUpdateBatch]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGRhiTextureGlyphCache::commitResourceUpdates(
    #      QRhiResourceUpdateBatch *mergeInto)
    self.uglySide.call(
        'ritual_ZN23QSGRhiTextureGlyphCache21commitResourceUpdatesEP23QRhiR'
        'esourceUpdateBatch',
        self._addressOf(mergeInto),
    )

  @overload(QImage)
  @overload(NoneType)
  def prepareGlyphImage(self, img: Optional[QImage]) -> None:
    """
    Calls Qt's 'void QSGRhiTextureGlyphCache::prepareGlyphImage(QImage
    *img)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhitextureglyphcache.html#prepareGlyphImage

    Parameters
    ----------

    img : Optional[QImage]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGRhiTextureGlyphCache::prepareGlyphImage(QImage *img)
    self.uglySide.call(
        'ritual_ZN23QSGRhiTextureGlyphCache17prepareGlyphImageEP6QImage',
        self._addressOf(img),
    )

  @overload(QRhiTexture.Format)
  def createEmptyTexture(
      self,
      format: QRhiTexture.Format,
  ) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture
    *QSGRhiTextureGlyphCache::createEmptyTexture(QRhiTexture::Format
    format)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhitextureglyphcache.html#createEmptyTexture

    Parameters
    ----------

    format : QRhiTexture.Format
      Passed on as its number.

    Returns
    -------

    Optional[QRhiTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiTexture
    #      *QSGRhiTextureGlyphCache::createEmptyTexture(QRhiTexture::Format
    #      format)
    address = self.uglySide.call(
        'ritual_ZN23QSGRhiTextureGlyphCache18createEmptyTextureEN11QRhiText'
        'ure6FormatE',
        format.value,
    )
    return QRhiTexture._cuteAt(address)
