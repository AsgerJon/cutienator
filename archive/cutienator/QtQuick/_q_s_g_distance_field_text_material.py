"""
QSGDistanceFieldTextMaterial binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgdistancefieldglyphnode_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QSGDistanceFieldTextMaterial to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QSGDistanceFieldGlyphCache, QSGMaterial, QSGRendererInterface

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QSize
  from ..QtGui import QColor, QVector4D
  from . import QSGMaterialShader, QSGMaterialType, QSGTexture
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QColor = WAIT['QColor']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGDistanceFieldTextMaterial(QSGMaterial):
  """
  The cute side of Qt's QSGDistanceFieldTextMaterial: a plain Python object
  standing in front of one C++ QSGDistanceFieldTextMaterial.

  It is built on the cute 'QSGMaterial', as Qt's QSGDistanceFieldTextMaterial
  is built on Qt's QSGMaterial, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGDistanceFieldTextMaterial that has a ritual and
  that Python can call so far, 15 names in all: 'type', 'createShader',
  'compare', 'setColor', 'color', 'setGlyphCache', 'glyphCache',
  'setTexture', 'texture', 'setFontScale', 'fontScale', 'textureSize',
  'updateTextureSize', 'updateTextureSizeAndWrapper', 'wrapperTexture'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QSGDistanceFieldTextMaterial that Python can read are attributes, 6 in all:
  'm_size', 'm_color', 'm_glyph_cache', 'm_texture', 'm_fontScale',
  'm_sgTexture'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGDistanceFieldTextMaterial::~QSGDistanceFieldTextMaterial()': the
    destructor: Python never removes a C++ QSGDistanceFieldTextMaterial.

  What to expect
  --------------

  - The C++ QSGDistanceFieldTextMaterial is created at the first use, not by
    'QSGDistanceFieldTextMaterial(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGDistanceFieldTextMaterial.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGDistanceFieldTextMaterial'

  #  A C++ QSGDistanceFieldTextMaterial Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGDistanceFieldTextMaterial'

  #  The functions Qt calls itself that QSGDistanceFieldTextMaterial is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'setColor': (
          ('_ZN28QSGDistanceFieldTextMaterial8setColorERK6QColor',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtGui:QColor'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGDistanceFieldTextMaterial, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_size = Field()
  m_color = Field()
  m_glyph_cache = Field()
  m_texture = Field()
  m_fontScale = Field()
  m_sgTexture = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_size.GET
  def _getM_size(self) -> QSize:
    """
    Reads Qt's data member 'QSize QSGDistanceFieldTextMaterial::m_size' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSGDistanceFieldTextMaterial. It keeps this
    object alive while it is held.
    """
    #  reads the data member QSize QSGDistanceFieldTextMaterial::m_size
    address = self.uglySide.call(
        'ritual_get_28QSGDistanceFieldTextMaterial6m_size',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_color.GET
  def _getM_color(self) -> QVector4D:
    """
    Reads Qt's data member 'QVector4D QSGDistanceFieldTextMaterial::m_color'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSGDistanceFieldTextMaterial. It keeps this
    object alive while it is held.
    """
    #  reads the data member QVector4D QSGDistanceFieldTextMaterial::m_color
    address = self.uglySide.call(
        'ritual_get_28QSGDistanceFieldTextMaterial7m_color',
    )
    from ..QtGui import QVector4D
    return QVector4D._cuteInside(address, self)

  @m_glyph_cache.GET
  def _getM_glyph_cache(self) -> Optional[QSGDistanceFieldGlyphCache]:
    """
    Reads Qt's data member 'QSGDistanceFieldGlyphCache *
    QSGDistanceFieldTextMaterial::m_glyph_cache'.
    """
    #  reads the data member QSGDistanceFieldGlyphCache *
    #      QSGDistanceFieldTextMaterial::m_glyph_cache
    address = self.uglySide.call(
        'ritual_get_28QSGDistanceFieldTextMaterial13m_glyph_cache',
    )
    return QSGDistanceFieldGlyphCache._cuteAt(address)

  @m_texture.GET
  def _getM_texture(self) -> Optional[QSGDistanceFieldGlyphCache.Texture]:
    """
    Reads Qt's data member 'const QSGDistanceFieldGlyphCache::Texture *
    QSGDistanceFieldTextMaterial::m_texture'.
    """
    #  reads the data member const QSGDistanceFieldGlyphCache::Texture *
    #      QSGDistanceFieldTextMaterial::m_texture
    address = self.uglySide.call(
        'ritual_get_28QSGDistanceFieldTextMaterial9m_texture',
    )
    return QSGDistanceFieldGlyphCache.Texture._cuteAt(address)

  @m_fontScale.GET
  def _getM_fontScale(self) -> float:
    """
    Reads Qt's data member 'qreal QSGDistanceFieldTextMaterial::m_fontScale'.
    """
    #  reads the data member qreal QSGDistanceFieldTextMaterial::m_fontScale
    return self.uglySide.call(
        'ritual_get_28QSGDistanceFieldTextMaterial11m_fontScale',
    )

  @m_sgTexture.GET
  def _getM_sgTexture(self) -> Optional[QSGPlainTexture]:
    """
    Reads Qt's data member 'QSGPlainTexture *
    QSGDistanceFieldTextMaterial::m_sgTexture'.
    """
    #  reads the data member QSGPlainTexture *
    #      QSGDistanceFieldTextMaterial::m_sgTexture
    address = self.uglySide.call(
        'ritual_get_28QSGDistanceFieldTextMaterial11m_sgTexture',
    )
    from . import QSGPlainTexture
    return QSGPlainTexture._cuteAt(address)

  def type(self) -> Optional[QSGMaterialType]:
    """
    Calls Qt's 'QSGMaterialType *QSGDistanceFieldTextMaterial::type() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldtextmaterial.html#type

    Returns
    -------

    Optional[QSGMaterialType]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGMaterialType *QSGDistanceFieldTextMaterial::type() const
    ritual = 'ritual_ZNK28QSGDistanceFieldTextMaterial4typeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK28QSGDistanceFieldTextMaterial4typeEv'
    address = self.uglySide.call(ritual)
    from . import QSGMaterialType
    return QSGMaterialType._cuteAt(address)

  @overload(QSGRendererInterface.RenderMode)
  def createShader(
      self,
      renderMode: QSGRendererInterface.RenderMode,
  ) -> Optional[QSGMaterialShader]:
    """
    Calls Qt's 'QSGMaterialShader
    *QSGDistanceFieldTextMaterial::createShader(QSGRendererInterface::
    RenderMode renderMode) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldtextmaterial.html#createShader

    Parameters
    ----------

    renderMode : QSGRendererInterface.RenderMode
      Passed on as its number.

    Returns
    -------

    Optional[QSGMaterialShader]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGMaterialShader *QSGDistanceFieldTextMaterial::createShader(
    #      QSGRendererInterface::RenderMode renderMode) const
    ritual = (
        'ritual_ZNK28QSGDistanceFieldTextMaterial12createShaderEN20QSGRende'
        'rerInterface10RenderModeE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK28QSGDistanceFieldTextMaterial12createShaderEN20QS'
          'GRendererInterface10RenderModeE')
    address = self.uglySide.call(ritual, renderMode.value)
    from . import QSGMaterialShader
    return QSGMaterialShader._cuteAt(address)

  @overload(QSGMaterial)
  @overload(NoneType)
  def compare(self, other: Optional[QSGMaterial]) -> int:
    """
    Calls Qt's 'int QSGDistanceFieldTextMaterial::compare(const QSGMaterial
    *other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldtextmaterial.html#compare

    Parameters
    ----------

    other : Optional[QSGMaterial]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  int QSGDistanceFieldTextMaterial::compare(const QSGMaterial *other)
    #      const
    ritual = (
        'ritual_ZNK28QSGDistanceFieldTextMaterial7compareEPK11QSGMaterial')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK28QSGDistanceFieldTextMaterial7compareEPK11QSGMate'
          'rial')
    return self.uglySide.call(ritual, self._addressOf(other))

  def color(self) -> QVector4D:
    """
    Calls Qt's 'const QVector4D &QSGDistanceFieldTextMaterial::color()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldtextmaterial.html#color

    Returns
    -------

    QVector4D
      A new cute QVector4D around the copy Qt gave back. Python owns it.
    """
    #  const QVector4D &QSGDistanceFieldTextMaterial::color() const
    address = self.uglySide.call(
        'ritual_ZNK28QSGDistanceFieldTextMaterial5colorEv',
    )
    from ..QtGui import QVector4D
    return QVector4D._cuteOwning(address)

  def glyphCache(self) -> Optional[QSGDistanceFieldGlyphCache]:
    """
    Calls Qt's 'QSGDistanceFieldGlyphCache
    *QSGDistanceFieldTextMaterial::glyphCache() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldtextmaterial.html#glyphCache

    Returns
    -------

    Optional[QSGDistanceFieldGlyphCache]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGDistanceFieldGlyphCache *QSGDistanceFieldTextMaterial::glyphCache()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK28QSGDistanceFieldTextMaterial10glyphCacheEv',
    )
    return QSGDistanceFieldGlyphCache._cuteAt(address)

  def texture(self) -> Optional[QSGDistanceFieldGlyphCache.Texture]:
    """
    Calls Qt's 'const QSGDistanceFieldGlyphCache::Texture
    *QSGDistanceFieldTextMaterial::texture() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldtextmaterial.html#texture

    Returns
    -------

    Optional[QSGDistanceFieldGlyphCache.Texture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QSGDistanceFieldGlyphCache::Texture
    #      *QSGDistanceFieldTextMaterial::texture() const
    address = self.uglySide.call(
        'ritual_ZNK28QSGDistanceFieldTextMaterial7textureEv',
    )
    return QSGDistanceFieldGlyphCache.Texture._cuteAt(address)

  def fontScale(self) -> float:
    """
    Calls Qt's 'qreal QSGDistanceFieldTextMaterial::fontScale() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldtextmaterial.html#fontScale
    """
    #  qreal QSGDistanceFieldTextMaterial::fontScale() const
    return self.uglySide.call(
        'ritual_ZNK28QSGDistanceFieldTextMaterial9fontScaleEv',
    )

  def textureSize(self) -> QSize:
    """
    Calls Qt's 'QSize QSGDistanceFieldTextMaterial::textureSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldtextmaterial.html#textureSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QSGDistanceFieldTextMaterial::textureSize() const
    address = self.uglySide.call(
        'ritual_ZNK28QSGDistanceFieldTextMaterial11textureSizeEv',
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def wrapperTexture(self) -> Optional[QSGTexture]:
    """
    Calls Qt's 'QSGTexture *QSGDistanceFieldTextMaterial::wrapperTexture()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldtextmaterial.html#wrapperTexture

    Returns
    -------

    Optional[QSGTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGTexture *QSGDistanceFieldTextMaterial::wrapperTexture() const
    address = self.uglySide.call(
        'ritual_ZNK28QSGDistanceFieldTextMaterial14wrapperTextureEv',
    )
    from . import QSGTexture
    return QSGTexture._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_size.SET
  def _setM_size(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QSGDistanceFieldTextMaterial::m_size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_size', value, QSize)
    #  writes the data member QSize QSGDistanceFieldTextMaterial::m_size
    self.uglySide.call(
        'ritual_set_28QSGDistanceFieldTextMaterial6m_size',
        self._valueOf(value),
    )

  @m_color.SET
  def _setM_color(self, value: QVector4D) -> None:
    """
    Writes Qt's data member 'QVector4D
    QSGDistanceFieldTextMaterial::m_color'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector4D
    if not isinstance(value, QVector4D):
      raise TypeException('m_color', value, QVector4D)
    #  writes the data member QVector4D QSGDistanceFieldTextMaterial::m_color
    self.uglySide.call(
        'ritual_set_28QSGDistanceFieldTextMaterial7m_color',
        self._valueOf(value),
    )

  @m_glyph_cache.SET
  def _setM_glyph_cache(self, value: QSGDistanceFieldGlyphCache) -> None:
    """
    Writes Qt's data member 'QSGDistanceFieldGlyphCache *
    QSGDistanceFieldTextMaterial::m_glyph_cache'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QSGDistanceFieldGlyphCache, NoneType)):
      raise TypeException(
          'm_glyph_cache', value, QSGDistanceFieldGlyphCache, NoneType)
    #  writes the data member QSGDistanceFieldGlyphCache *
    #      QSGDistanceFieldTextMaterial::m_glyph_cache
    self.uglySide.call(
        'ritual_set_28QSGDistanceFieldTextMaterial13m_glyph_cache',
        self._addressOf(value),
    )

  @m_texture.SET
  def _setM_texture(self, value: QSGDistanceFieldGlyphCache.Texture) -> None:
    """
    Writes Qt's data member 'const QSGDistanceFieldGlyphCache::Texture *
    QSGDistanceFieldTextMaterial::m_texture'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QSGDistanceFieldGlyphCache.Texture, NoneType)):
      raise TypeException(
          'm_texture', value, QSGDistanceFieldGlyphCache.Texture, NoneType)
    #  writes the data member const QSGDistanceFieldGlyphCache::Texture *
    #      QSGDistanceFieldTextMaterial::m_texture
    self.uglySide.call(
        'ritual_set_28QSGDistanceFieldTextMaterial9m_texture',
        self._addressOf(value),
    )

  @m_fontScale.SET
  def _setM_fontScale(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QSGDistanceFieldTextMaterial::m_fontScale'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_fontScale', value, int, float)
    #  writes the data member qreal QSGDistanceFieldTextMaterial::m_fontScale
    self.uglySide.call(
        'ritual_set_28QSGDistanceFieldTextMaterial11m_fontScale', value,
    )

  @m_sgTexture.SET
  def _setM_sgTexture(self, value: QSGPlainTexture) -> None:
    """
    Writes Qt's data member 'QSGPlainTexture *
    QSGDistanceFieldTextMaterial::m_sgTexture'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSGPlainTexture
    if not isinstance(value, (QSGPlainTexture, NoneType)):
      raise TypeException('m_sgTexture', value, QSGPlainTexture, NoneType)
    #  writes the data member QSGPlainTexture *
    #      QSGDistanceFieldTextMaterial::m_sgTexture
    self.uglySide.call(
        'ritual_set_28QSGDistanceFieldTextMaterial11m_sgTexture',
        self._addressOf(value),
    )

  @overload(QColor)
  def setColor(self, color: QColor) -> None:
    """
    Calls Qt's 'void QSGDistanceFieldTextMaterial::setColor(const QColor
    &color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldtextmaterial.html#setColor

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QSGDistanceFieldTextMaterial::setColor(const QColor &color)
    ritual = 'ritual_ZN28QSGDistanceFieldTextMaterial8setColorERK6QColor'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN28QSGDistanceFieldTextMaterial8setColorERK6QColor')
    self.uglySide.call(ritual, self._valueOf(color))

  @overload(QSGDistanceFieldGlyphCache)
  @overload(NoneType)
  def setGlyphCache(self, a: Optional[QSGDistanceFieldGlyphCache]) -> None:
    """
    Calls Qt's 'void
    QSGDistanceFieldTextMaterial::setGlyphCache(QSGDistanceFieldGlyphCache
    *a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldtextmaterial.html#setGlyphCache

    Parameters
    ----------

    a : Optional[QSGDistanceFieldGlyphCache]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGDistanceFieldTextMaterial::setGlyphCache(
    #      QSGDistanceFieldGlyphCache *a)
    self.uglySide.call(
        'ritual_ZN28QSGDistanceFieldTextMaterial13setGlyphCacheEP26QSGDista'
        'nceFieldGlyphCache',
        self._addressOf(a),
    )

  @overload(QSGDistanceFieldGlyphCache.Texture)
  @overload(NoneType)
  def setTexture(
      self,
      tex: Optional[QSGDistanceFieldGlyphCache.Texture],
  ) -> None:
    """
    Calls Qt's 'void QSGDistanceFieldTextMaterial::setTexture(const
    QSGDistanceFieldGlyphCache::Texture *tex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldtextmaterial.html#setTexture

    Parameters
    ----------

    tex : Optional[QSGDistanceFieldGlyphCache.Texture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGDistanceFieldTextMaterial::setTexture(const
    #      QSGDistanceFieldGlyphCache::Texture *tex)
    self.uglySide.call(
        'ritual_ZN28QSGDistanceFieldTextMaterial10setTextureEPKN26QSGDistan'
        'ceFieldGlyphCache7TextureE',
        self._addressOf(tex),
    )

  @overload(float)
  def setFontScale(self, fontScale: float) -> None:
    """
    Calls Qt's 'void QSGDistanceFieldTextMaterial::setFontScale(qreal
    fontScale)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldtextmaterial.html#setFontScale

    Parameters
    ----------

    fontScale : float
      Passed on as it is.
    """
    #  void QSGDistanceFieldTextMaterial::setFontScale(qreal fontScale)
    self.uglySide.call(
        'ritual_ZN28QSGDistanceFieldTextMaterial12setFontScaleEd', fontScale,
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
    'QSGDistanceFieldTextMaterial::QSGDistanceFieldTextMaterial()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldtextmaterial.html
    """
    #  QSGDistanceFieldTextMaterial::QSGDistanceFieldTextMaterial()
    self._noteCreation(
        QSGDistanceFieldTextMaterial, lambda: Rituals.callFrom(
            'QtQuick', 'ritual_ZN28QSGDistanceFieldTextMaterialC1Ev',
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

  def updateTextureSize(self) -> bool:
    """
    Calls Qt's 'bool QSGDistanceFieldTextMaterial::updateTextureSize()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldtextmaterial.html
    """
    #  bool QSGDistanceFieldTextMaterial::updateTextureSize()
    return self.uglySide.call(
        'ritual_ZN28QSGDistanceFieldTextMaterial17updateTextureSizeEv',
    )

  def updateTextureSizeAndWrapper(self) -> bool:
    """
    Calls Qt's 'bool
    QSGDistanceFieldTextMaterial::updateTextureSizeAndWrapper()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdistancefieldtextmaterial.html
    """
    #  bool QSGDistanceFieldTextMaterial::updateTextureSizeAndWrapper()
    return self.uglySide.call(
        'ritual_ZN28QSGDistanceFieldTextMaterial27updateTextureSizeAndWrapp'
        'erEv',
    )
