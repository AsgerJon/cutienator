"""
QSGTextMaskMaterial binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgdefaultglyphnode_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QSGTextMaskMaterial to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QList
from ..QtGui import QFontEngine
from . import QSGMaterial, QSGRendererInterface

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMargins, QPointF, QRectF
  from ..QtGui import QColor, QTextureGlyphCache, QVector4D
  from . import QSGGeometry, QSGMaterialShader, QSGMaterialType
  from . import QSGRhiTextureGlyphCache, QSGTexture
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QColor = WAIT['QColor']
  QMargins = WAIT['QMargins']
  QPointF = WAIT['QPointF']
  QRectF = WAIT['QRectF']
  QSGGeometry = WAIT['QSGGeometry']
  QVector4D = WAIT['QVector4D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGTextMaskMaterial(QSGMaterial):
  """
  The cute side of Qt's QSGTextMaskMaterial: a plain Python object standing
  in front of one C++ QSGTextMaskMaterial.

  It is built on the cute 'QSGMaterial', as Qt's QSGTextMaskMaterial is built
  on Qt's QSGMaterial, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGTextMaskMaterial that has a ritual and that
  Python can call so far, 12 names in all: 'type', 'createShader', 'compare',
  'setColor', 'color', 'texture', 'ensureUpToDate', 'glyphCache',
  'rhiGlyphCache', 'populate', 'init', 'updateCache'. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's QSGTextMaskMaterial that Python can read are
  attributes, 7 in all: 'm_rc', 'm_texture', 'm_font',
  'm_retainedFontEngine', 'm_rhi', 'm_color', 'm_size'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGTextMaskMaterial::~QSGTextMaskMaterial()': the destructor:
    Python never removes a C++ QSGTextMaskMaterial.

  What has no ritual
  ------------------

  1 of the 15 functions Qt declares: 1 leans on 'QSGTextMaskMaterial.

  What to expect
  --------------

  - The C++ QSGTextMaskMaterial is created at the first use, not by
    'QSGTextMaskMaterial(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGTextMaskMaterial.
  - Each name of Qt's QSGTextMaskMaterial that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGTextMaskMaterial'

  #  A C++ QSGTextMaskMaterial Python makes is of a C++ class of ours, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGTextMaskMaterial'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGTextMaskMaterial, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_rc = Field()
  m_texture = Field()
  m_font = Field()
  m_retainedFontEngine = Field()
  m_rhi = Field()
  m_color = Field()
  m_size = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rc.GET
  def _getM_rc(self) -> Optional[QSGDefaultRenderContext]:
    """
    Reads Qt's data member 'QSGDefaultRenderContext *
    QSGTextMaskMaterial::m_rc'.
    """
    #  reads the data member QSGDefaultRenderContext *
    #      QSGTextMaskMaterial::m_rc
    address = self.uglySide.call('ritual_get_19QSGTextMaskMaterial4m_rc')
    from . import QSGDefaultRenderContext
    return QSGDefaultRenderContext._cuteAt(address)

  @m_texture.GET
  def _getM_texture(self) -> Optional[QSGPlainTexture]:
    """
    Reads Qt's data member 'QSGPlainTexture *
    QSGTextMaskMaterial::m_texture'.
    """
    #  reads the data member QSGPlainTexture * QSGTextMaskMaterial::m_texture
    address = self.uglySide.call(
        'ritual_get_19QSGTextMaskMaterial9m_texture',
    )
    from . import QSGPlainTexture
    return QSGPlainTexture._cuteAt(address)

  @m_font.GET
  def _getM_font(self) -> QRawFont:
    """
    Reads Qt's data member 'QRawFont QSGTextMaskMaterial::m_font' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSGTextMaskMaterial. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRawFont QSGTextMaskMaterial::m_font
    address = self.uglySide.call('ritual_get_19QSGTextMaskMaterial6m_font')
    from ..QtGui import QRawFont
    return QRawFont._cuteInside(address, self)

  @m_retainedFontEngine.GET
  def _getM_retainedFontEngine(self) -> Optional[QFontEngine]:
    """
    Reads Qt's data member 'QFontEngine *
    QSGTextMaskMaterial::m_retainedFontEngine'.
    """
    #  reads the data member QFontEngine *
    #      QSGTextMaskMaterial::m_retainedFontEngine
    address = self.uglySide.call(
        'ritual_get_19QSGTextMaskMaterial20m_retainedFontEngine',
    )
    return QFontEngine._cuteAt(address)

  @m_rhi.GET
  def _getM_rhi(self) -> Optional[QRhi]:
    """
    Reads Qt's data member 'QRhi * QSGTextMaskMaterial::m_rhi'.
    """
    #  reads the data member QRhi * QSGTextMaskMaterial::m_rhi
    address = self.uglySide.call('ritual_get_19QSGTextMaskMaterial5m_rhi')
    from ..QtGui import QRhi
    return QRhi._cuteAt(address)

  @m_color.GET
  def _getM_color(self) -> QVector4D:
    """
    Reads Qt's data member 'QVector4D QSGTextMaskMaterial::m_color' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSGTextMaskMaterial. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector4D QSGTextMaskMaterial::m_color
    address = self.uglySide.call('ritual_get_19QSGTextMaskMaterial7m_color')
    from ..QtGui import QVector4D
    return QVector4D._cuteInside(address, self)

  @m_size.GET
  def _getM_size(self) -> QSize:
    """
    Reads Qt's data member 'QSize QSGTextMaskMaterial::m_size' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QSGTextMaskMaterial. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSize QSGTextMaskMaterial::m_size
    address = self.uglySide.call('ritual_get_19QSGTextMaskMaterial6m_size')
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  def type(self) -> Optional[QSGMaterialType]:
    """
    Calls Qt's 'QSGMaterialType *QSGTextMaskMaterial::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgtextmaskmaterial.html#type

    Returns
    -------

    Optional[QSGMaterialType]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGMaterialType *QSGTextMaskMaterial::type() const
    ritual = 'ritual_ZNK19QSGTextMaskMaterial4typeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK19QSGTextMaskMaterial4typeEv'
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
    *QSGTextMaskMaterial::createShader(QSGRendererInterface::RenderMode
    renderMode) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgtextmaskmaterial.html#createShader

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
    #  QSGMaterialShader
    #      *QSGTextMaskMaterial::createShader(QSGRendererInterface::
    #      RenderMode renderMode) const
    address = self.uglySide.call(
        'ritual_ZNK19QSGTextMaskMaterial12createShaderEN20QSGRendererInterf'
        'ace10RenderModeE',
        renderMode.value,
    )
    from . import QSGMaterialShader
    return QSGMaterialShader._cuteAt(address)

  @overload(QSGMaterial)
  @overload(NoneType)
  def compare(self, other: Optional[QSGMaterial]) -> int:
    """
    Calls Qt's 'int QSGTextMaskMaterial::compare(const QSGMaterial *other)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgtextmaskmaterial.html#compare

    Parameters
    ----------

    other : Optional[QSGMaterial]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  int QSGTextMaskMaterial::compare(const QSGMaterial *other) const
    ritual = 'ritual_ZNK19QSGTextMaskMaterial7compareEPK11QSGMaterial'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK19QSGTextMaskMaterial7compareEPK11QSGMaterial'
    return self.uglySide.call(ritual, self._addressOf(other))

  def color(self) -> QVector4D:
    """
    Calls Qt's 'const QVector4D &QSGTextMaskMaterial::color() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgtextmaskmaterial.html#color

    Returns
    -------

    QVector4D
      A new cute QVector4D around the copy Qt gave back. Python owns it.
    """
    #  const QVector4D &QSGTextMaskMaterial::color() const
    address = self.uglySide.call('ritual_ZNK19QSGTextMaskMaterial5colorEv')
    from ..QtGui import QVector4D
    return QVector4D._cuteOwning(address)

  def texture(self) -> Optional[QSGTexture]:
    """
    Calls Qt's 'QSGTexture *QSGTextMaskMaterial::texture() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgtextmaskmaterial.html#texture

    Returns
    -------

    Optional[QSGTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGTexture *QSGTextMaskMaterial::texture() const
    address = self.uglySide.call('ritual_ZNK19QSGTextMaskMaterial7textureEv')
    from . import QSGTexture
    return QSGTexture._cuteAt(address)

  def glyphCache(self) -> Optional[QTextureGlyphCache]:
    """
    Calls Qt's 'QTextureGlyphCache *QSGTextMaskMaterial::glyphCache() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgtextmaskmaterial.html#glyphCache

    Returns
    -------

    Optional[QTextureGlyphCache]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextureGlyphCache *QSGTextMaskMaterial::glyphCache() const
    address = self.uglySide.call(
        'ritual_ZNK19QSGTextMaskMaterial10glyphCacheEv',
    )
    from ..QtGui import QTextureGlyphCache
    return QTextureGlyphCache._cuteAt(address)

  def rhiGlyphCache(self) -> Optional[QSGRhiTextureGlyphCache]:
    """
    Calls Qt's 'QSGRhiTextureGlyphCache *QSGTextMaskMaterial::rhiGlyphCache()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgtextmaskmaterial.html#rhiGlyphCache

    Returns
    -------

    Optional[QSGRhiTextureGlyphCache]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGRhiTextureGlyphCache *QSGTextMaskMaterial::rhiGlyphCache() const
    address = self.uglySide.call(
        'ritual_ZNK19QSGTextMaskMaterial13rhiGlyphCacheEv',
    )
    from . import QSGRhiTextureGlyphCache
    return QSGRhiTextureGlyphCache._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rc.SET
  def _setM_rc(self, value: QSGDefaultRenderContext) -> None:
    """
    Writes Qt's data member 'QSGDefaultRenderContext *
    QSGTextMaskMaterial::m_rc'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QSGDefaultRenderContext
    if not isinstance(value, (QSGDefaultRenderContext, NoneType)):
      raise TypeException('m_rc', value, QSGDefaultRenderContext, NoneType)
    #  writes the data member QSGDefaultRenderContext *
    #      QSGTextMaskMaterial::m_rc
    self.uglySide.call(
        'ritual_set_19QSGTextMaskMaterial4m_rc', self._addressOf(value),
    )

  @m_texture.SET
  def _setM_texture(self, value: QSGPlainTexture) -> None:
    """
    Writes Qt's data member 'QSGPlainTexture *
    QSGTextMaskMaterial::m_texture'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSGPlainTexture
    if not isinstance(value, (QSGPlainTexture, NoneType)):
      raise TypeException('m_texture', value, QSGPlainTexture, NoneType)
    #  writes the data member QSGPlainTexture *
    #      QSGTextMaskMaterial::m_texture
    self.uglySide.call(
        'ritual_set_19QSGTextMaskMaterial9m_texture', self._addressOf(value),
    )

  @m_font.SET
  def _setM_font(self, value: QRawFont) -> None:
    """
    Writes Qt's data member 'QRawFont QSGTextMaskMaterial::m_font'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRawFont
    if not isinstance(value, QRawFont):
      raise TypeException('m_font', value, QRawFont)
    #  writes the data member QRawFont QSGTextMaskMaterial::m_font
    self.uglySide.call(
        'ritual_set_19QSGTextMaskMaterial6m_font', self._valueOf(value),
    )

  @m_retainedFontEngine.SET
  def _setM_retainedFontEngine(self, value: QFontEngine) -> None:
    """
    Writes Qt's data member 'QFontEngine *
    QSGTextMaskMaterial::m_retainedFontEngine'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QFontEngine, NoneType)):
      raise TypeException(
          'm_retainedFontEngine', value, QFontEngine, NoneType)
    #  writes the data member QFontEngine *
    #      QSGTextMaskMaterial::m_retainedFontEngine
    self.uglySide.call(
        'ritual_set_19QSGTextMaskMaterial20m_retainedFontEngine',
        self._addressOf(value),
    )

  @m_rhi.SET
  def _setM_rhi(self, value: QRhi) -> None:
    """
    Writes Qt's data member 'QRhi * QSGTextMaskMaterial::m_rhi'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhi
    if not isinstance(value, (QRhi, NoneType)):
      raise TypeException('m_rhi', value, QRhi, NoneType)
    #  writes the data member QRhi * QSGTextMaskMaterial::m_rhi
    self.uglySide.call(
        'ritual_set_19QSGTextMaskMaterial5m_rhi', self._addressOf(value),
    )

  @m_color.SET
  def _setM_color(self, value: QVector4D) -> None:
    """
    Writes Qt's data member 'QVector4D QSGTextMaskMaterial::m_color'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector4D
    if not isinstance(value, QVector4D):
      raise TypeException('m_color', value, QVector4D)
    #  writes the data member QVector4D QSGTextMaskMaterial::m_color
    self.uglySide.call(
        'ritual_set_19QSGTextMaskMaterial7m_color', self._valueOf(value),
    )

  @m_size.SET
  def _setM_size(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QSGTextMaskMaterial::m_size'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_size', value, QSize)
    #  writes the data member QSize QSGTextMaskMaterial::m_size
    self.uglySide.call(
        'ritual_set_19QSGTextMaskMaterial6m_size', self._valueOf(value),
    )

  @overload(QColor)
  def setColor(self, c: QColor) -> None:
    """
    Calls Qt's 'void QSGTextMaskMaterial::setColor(const QColor &c)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgtextmaskmaterial.html#setColor

    Parameters
    ----------

    c : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QSGTextMaskMaterial::setColor(const QColor &c)
    self.uglySide.call(
        'ritual_ZN19QSGTextMaskMaterial8setColorERK6QColor',
        self._valueOf(c),
    )

  @overload(QVector4D)
  def setColor(self, color: QVector4D) -> None:
    """
    Calls Qt's 'void QSGTextMaskMaterial::setColor(const QVector4D &color)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgtextmaskmaterial.html#setColor

    Parameters
    ----------

    color : QVector4D
      Passed on as a value: Qt reads the C++ QVector4D, which stays Python's
      own.
    """
    #  void QSGTextMaskMaterial::setColor(const QVector4D &color)
    self.uglySide.call(
        'ritual_ZN19QSGTextMaskMaterial8setColorERK9QVector4D',
        self._valueOf(color),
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QSGTextMaskMaterial::QSGTextMaskMaterial(QSGRenderContext *rc,
    const QVector4D &color, const QRawFont &font, QFontEngine::GlyphFormat
    glyphFormat)': leans on
    'QSGTextMaskMaterial::createShader(QSGRendererInterface::RenderMode)
    const', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QSGTextMaskMaterial.__init__' has no cute function yet. Qt's "
        "'QSGTextMaskMaterial::QSGTextMaskMaterial(QSGRenderContext *rc, "
        "const QVector4D &color, const QRawFont &font, "
        "QFontEngine::GlyphFormat glyphFormat)': leans on "
        "'QSGTextMaskMaterial::createShader(QSGRendererInterface::RenderMode"
        ") const', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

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

  def ensureUpToDate(self) -> bool:
    """
    Calls Qt's 'bool QSGTextMaskMaterial::ensureUpToDate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgtextmaskmaterial.html#ensureUpToDate
    """
    #  bool QSGTextMaskMaterial::ensureUpToDate()
    return self.uglySide.call(
        'ritual_ZN19QSGTextMaskMaterial14ensureUpToDateEv',
    )

  @overload(
      QPointF, QList['quint32'], QList[QPointF], QSGGeometry, QRectF,
      QPointF,
  )
  @overload(
      QPointF, QList['quint32'], QList[QPointF], QSGGeometry, QRectF,
      NoneType,
  )
  @overload(
      QPointF, QList['quint32'], QList[QPointF], QSGGeometry, NoneType,
      QPointF,
  )
  @overload(
      QPointF, QList['quint32'], QList[QPointF], QSGGeometry, NoneType,
      NoneType,
  )
  @overload(
      QPointF, QList['quint32'], QList[QPointF], NoneType, QRectF, QPointF,
  )
  @overload(
      QPointF, QList['quint32'], QList[QPointF], NoneType, QRectF, NoneType,
  )
  @overload(
      QPointF, QList['quint32'], QList[QPointF], NoneType, NoneType, QPointF,
  )
  @overload(
      QPointF, QList['quint32'], QList[QPointF], NoneType, NoneType,
      NoneType,
  )
  @overload(
      QPointF, QList['quint32'], QList[QPointF], QSGGeometry, QRectF,
      QPointF, QMargins,
  )
  @overload(
      QPointF, QList['quint32'], QList[QPointF], QSGGeometry, QRectF,
      NoneType, QMargins,
  )
  @overload(
      QPointF, QList['quint32'], QList[QPointF], QSGGeometry, NoneType,
      QPointF, QMargins,
  )
  @overload(
      QPointF, QList['quint32'], QList[QPointF], QSGGeometry, NoneType,
      NoneType, QMargins,
  )
  @overload(
      QPointF, QList['quint32'], QList[QPointF], NoneType, QRectF, QPointF,
      QMargins,
  )
  @overload(
      QPointF, QList['quint32'], QList[QPointF], NoneType, QRectF, NoneType,
      QMargins,
  )
  @overload(
      QPointF, QList['quint32'], QList[QPointF], NoneType, NoneType, QPointF,
      QMargins,
  )
  @overload(
      QPointF, QList['quint32'], QList[QPointF], NoneType, NoneType,
      NoneType, QMargins,
  )
  def populate(
      self,
      position: QPointF,
      glyphIndexes: QList['quint32'],
      glyphPositions: QList[QPointF],
      geometry: Optional[QSGGeometry],
      boundingRect: Optional[QRectF],
      baseLine: Optional[QPointF],
      margins: Optional[QMargins] = None,
  ) -> None:
    """
    Calls Qt's 'void QSGTextMaskMaterial::populate(const QPointF &position,
    const QList<quint32> &glyphIndexes, const QList<QPointF> &glyphPositions,
    QSGGeometry *geometry, QRectF *boundingRect, QPointF *baseLine, const
    QMargins &margins)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgtextmaskmaterial.html#populate

    Parameters
    ----------

    position : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    glyphIndexes : QList['quint32']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    glyphPositions : QList[QPointF]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    geometry : Optional[QSGGeometry]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    boundingRect : Optional[QRectF]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    baseLine : Optional[QPointF]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    margins : Optional[QMargins]
      Passed on as a value: Qt reads the C++ QMargins, which stays Python's
      own. May be left out, as in Qt: a new 'QMargins(0, 0, 0, 0)' is then
      passed on.
    """
    #  void QSGTextMaskMaterial::populate(const QPointF &position, const
    #      QList<quint32> &glyphIndexes, const QList<QPointF>
    #      &glyphPositions, QSGGeometry *geometry, QRectF *boundingRect,
    #      QPointF *baseLine, const QMargins &margins)
    if margins is None:
      from ..QtCore import QMargins
      margins = QMargins(0, 0, 0, 0)
    self.uglySide.call(
        'ritual_ZN19QSGTextMaskMaterial8populateERK7QPointFRK5QListIjERKS3_'
        'IS0_EP11QSGGeometryP6QRectFPS0_RK8QMargins',
        self._valueOf(position, 'QPointF'), self._valueOf(glyphIndexes),
        self._valueOf(glyphPositions), self._addressOf(geometry),
        self._addressOf(boundingRect), self._addressOf(baseLine, 'QPointF'),
        self._valueOf(margins, 'QMargins'),
    )

  @overload(QFontEngine.GlyphFormat)
  def init(self, glyphFormat: QFontEngine.GlyphFormat) -> None:
    """
    Calls Qt's 'void QSGTextMaskMaterial::init(QFontEngine::GlyphFormat
    glyphFormat)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgtextmaskmaterial.html#init

    Parameters
    ----------

    glyphFormat : QFontEngine.GlyphFormat
      Passed on as its number.
    """
    #  void QSGTextMaskMaterial::init(QFontEngine::GlyphFormat glyphFormat)
    self.uglySide.call(
        'ritual_ZN19QSGTextMaskMaterial4initEN11QFontEngine11GlyphFormatE',
        glyphFormat.value,
    )

  @overload(QFontEngine.GlyphFormat)
  def updateCache(self, glyphFormat: QFontEngine.GlyphFormat) -> None:
    """
    Calls Qt's 'void
    QSGTextMaskMaterial::updateCache(QFontEngine::GlyphFormat glyphFormat)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgtextmaskmaterial.html#updateCache

    Parameters
    ----------

    glyphFormat : QFontEngine.GlyphFormat
      Passed on as its number.
    """
    #  void QSGTextMaskMaterial::updateCache(QFontEngine::GlyphFormat
    #      glyphFormat)
    self.uglySide.call(
        'ritual_ZN19QSGTextMaskMaterial11updateCacheEN11QFontEngine11GlyphF'
        'ormatE',
        glyphFormat.value,
    )
