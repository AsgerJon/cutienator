"""
QOpenGL2PaintEngineExPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpenGL/6.12.0/QtOpenGL/private/qopenglpaintengine_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QOpenGL2PaintEngineExPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..QtGui import QFontEngine, QPaintEngineExPrivate
from . import EngineMode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QRect
  from ..QtGui import QBrush, QPaintEngineEx, QVectorPath
  from . import QOpenGL2PEXVertexArray, QOpenGL2PaintEngineEx
  from . import QOpenGLEngineShaderManager, QOpenGLRect
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QBrush = WAIT['QBrush']
  QOpenGL2PEXVertexArray = WAIT['QOpenGL2PEXVertexArray']
  QOpenGL2PaintEngineEx = WAIT['QOpenGL2PaintEngineEx']
  QOpenGLRect = WAIT['QOpenGLRect']
  QPaintEngineEx = WAIT['QPaintEngineEx']
  QRect = WAIT['QRect']
  QVectorPath = WAIT['QVectorPath']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QOpenGL2PaintEngineExPrivate(QPaintEngineExPrivate):
  """
  The cute side of Qt's QOpenGL2PaintEngineExPrivate: a plain Python object
  standing in front of one C++ QOpenGL2PaintEngineExPrivate.

  It is built on the cute 'QPaintEngineExPrivate', as Qt's
  QOpenGL2PaintEngineExPrivate is built on Qt's QPaintEngineExPrivate, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QOpenGL2PaintEngineExPrivate that has a ritual and
  that Python can call so far, 26 names in all: 'q_func',
  'updateBrushUniforms', 'updateMatrix', 'updateCompositionMode',
  'activateTextureUnit', 'resetGLState', 'uploadData', 'uploadIndexData',
  'drawVertexArrays', 'composite', 'fillStencilWithVertexArray', 'setBrush',
  'transferMode', 'useSimpleShader', 'clearClip', 'writeClip',
  'resetClipIfNeeded', 'updateClipScissorTest', 'setScissor',
  'regenerateClip', 'systemStateChanged', 'setVertexAttribArrayEnabled',
  'syncGlState', 'shaderManagerForEngine', 'getData', 'cleanupVectorPath'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QOpenGL2PaintEngineExPrivate that Python can read are attributes, 36 in
  all: 'funcs', 'q', 'shaderManager', 'device', 'width', 'height', 'ctx',
  'mode', 'glyphCacheFormat', 'matrixDirty', 'compositionModeDirty',
  'brushTextureDirty', 'brushUniformsDirty', 'opacityUniformDirty',
  'matrixUniformDirty', 'stencilClean', 'useSystemClip',
  'dirtyStencilRegion', 'currentScissorBounds', 'maxClip', 'currentBrush',
  'noBrush', 'currentBrushImage', 'elementIndices', 'elementIndicesVBOId',
  'snapToPixelGrid', 'nativePaintingActive', 'inverseScale',
  'lastTextureUnitUsed', 'lastTextureUsed', 'vertexBuffer', 'texCoordBuffer',
  'opacityBuffer', 'indexBuffer', 'needsSync', 'multisamplingAlwaysEnabled';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QOpenGL2PaintEngineEx *QOpenGL2PaintEngineExPrivate::q_func()
    const': takes in Python what 'QOpenGL2PaintEngineEx
    *QOpenGL2PaintEngineExPrivate::q_func()' takes.
  - Qt's 'QOpenGL2PaintEngineExPrivate::~QOpenGL2PaintEngineExPrivate()': the
    destructor: Python never removes a C++ QOpenGL2PaintEngineExPrivate.
  - Qt's 'GLuint QOpenGL2PaintEngineExPrivate::location(const
    QOpenGLEngineShaderManager::Uniform uniform)': takes a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member QPointer<QOpenGLContext>
    QOpenGL2PaintEngineExPrivate::ctx': a data member of a type Python has no
    way to hand over yet.

  What has no ritual
  ------------------

  11 of the 43 functions Qt declares: 4 leans on
  'QOpenGL2PaintEngineExPrivate; 2 a template; 2 cannot be called and cannot
  be called through the meta-object and cannot be copied; 2 leans on 'void
  QOpenGL2PaintEngineExPrivate; 1 Qt's library has no name for it, and its
  code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QOpenGL2PaintEngineExPrivate is created at the first use, not by
    'QOpenGL2PaintEngineExPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QOpenGL2PaintEngineExPrivate.
  - Each name of Qt's QOpenGL2PaintEngineExPrivate that has no cute function
    yet, 'bindTexture', 'drawCachedGlyphs', 'drawPixmapFragments',
    'drawTexture', 'fill', 'location', 'prepareForCachedGlyphDraw',
    'prepareForDraw', 'stroke', 'updateBrushTexture', 'updateTexture', holds
    a function that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QOpenGL2PaintEngineExPrivate, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class StencilFillMode(CuteNum):
    """
    The enum 'QOpenGL2PaintEngineExPrivate::StencilFillMode' of Qt, with the
    3 names Qt gives in it.
    """

    OddEvenFillMode = Kee[int](0)
    WindingFillMode = Kee[int](1)
    TriStripStrokeFillMode = Kee[int](2)

  class TextureUpdateMode(CuteNum):
    """
    The enum 'QOpenGL2PaintEngineExPrivate::TextureUpdateMode' of Qt, with
    the 2 names Qt gives in it.
    """

    UpdateIfNeeded = Kee[int](0)
    ForceUpdate = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QOpenGL2PaintEngineEx)
  @overload(NoneType)
  def shaderManagerForEngine(
      engine: Optional[QOpenGL2PaintEngineEx],
  ) -> Optional[QOpenGLEngineShaderManager]:
    """
    Calls Qt's 'QOpenGLEngineShaderManager
    *QOpenGL2PaintEngineExPrivate::shaderManagerForEngine(
    QOpenGL2PaintEngineEx *engine)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineexprivate.html

    Parameters
    ----------

    engine : Optional[QOpenGL2PaintEngineEx]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QOpenGLEngineShaderManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QOpenGLEngineShaderManager
    #      *QOpenGL2PaintEngineExPrivate::shaderManagerForEngine(
    #      QOpenGL2PaintEngineEx *engine)
    address = Rituals.callFrom(
        'QtOpenGL',
        'ritual_ZN28QOpenGL2PaintEngineExPrivate22shaderManagerForEngineEP2'
        '1QOpenGL2PaintEngineEx',
        CuteMixin._addressOf(engine),
    )
    from . import QOpenGLEngineShaderManager
    return QOpenGLEngineShaderManager._cuteAt(address)

  @staticmethod
  @overload(QOpenGL2PaintEngineEx)
  @overload(NoneType)
  def getData(
      engine: Optional[QOpenGL2PaintEngineEx],
  ) -> Optional[QOpenGL2PaintEngineExPrivate]:
    """
    Calls Qt's 'QOpenGL2PaintEngineExPrivate
    *QOpenGL2PaintEngineExPrivate::getData(QOpenGL2PaintEngineEx *engine)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineexprivate.html#getData

    Parameters
    ----------

    engine : Optional[QOpenGL2PaintEngineEx]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QOpenGL2PaintEngineExPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QOpenGL2PaintEngineExPrivate
    #      *QOpenGL2PaintEngineExPrivate::getData(QOpenGL2PaintEngineEx
    #      *engine)
    address = Rituals.callFrom(
        'QtOpenGL',
        'ritual_ZN28QOpenGL2PaintEngineExPrivate7getDataEP21QOpenGL2PaintEn'
        'gineEx',
        CuteMixin._addressOf(engine),
    )
    return QOpenGL2PaintEngineExPrivate._cuteAt(address)

  @staticmethod
  @overload(QPaintEngineEx, object)
  @overload(NoneType, object)
  def cleanupVectorPath(
      engine: Optional[QPaintEngineEx],
      data: object,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGL2PaintEngineExPrivate::cleanupVectorPath(QPaintEngineEx *engine,
    void *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineexprivate.html

    Parameters
    ----------

    engine : Optional[QPaintEngineEx]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QOpenGL2PaintEngineExPrivate::cleanupVectorPath(QPaintEngineEx
    #      *engine, void *data)
    data = CuteMixin._memoryOf(data, None, True)
    Rituals.callFrom(
        'QtOpenGL',
        'ritual_ZN28QOpenGL2PaintEngineExPrivate17cleanupVectorPathEP14QPai'
        'ntEngineExPv',
        CuteMixin._addressOf(engine), data[0],
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGL2PaintEngineExPrivate'

  #  What C++ makes a QOpenGL2PaintEngineExPrivate of, unasked, where a
  #  QOpenGL2PaintEngineExPrivate is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QOpenGL2PaintEngineExPrivate is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QOpenGL2PaintEngineEx',)

  #  A C++ QOpenGL2PaintEngineExPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QOpenGL2PaintEngineExPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOpenGL2PaintEngineExPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  funcs = Field()
  q = Field()
  shaderManager = Field()
  device = Field()
  width = Field()
  height = Field()
  ctx = Field()
  mode = Field()
  glyphCacheFormat = Field()
  matrixDirty = Field()
  compositionModeDirty = Field()
  brushTextureDirty = Field()
  brushUniformsDirty = Field()
  opacityUniformDirty = Field()
  matrixUniformDirty = Field()
  stencilClean = Field()
  useSystemClip = Field()
  dirtyStencilRegion = Field()
  currentScissorBounds = Field()
  maxClip = Field()
  currentBrush = Field()
  noBrush = Field()
  currentBrushImage = Field()
  elementIndices = Field()
  elementIndicesVBOId = Field()
  snapToPixelGrid = Field()
  nativePaintingActive = Field()
  inverseScale = Field()
  lastTextureUnitUsed = Field()
  lastTextureUsed = Field()
  vertexBuffer = Field()
  texCoordBuffer = Field()
  opacityBuffer = Field()
  indexBuffer = Field()
  needsSync = Field()
  multisamplingAlwaysEnabled = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @funcs.GET
  def _getFuncs(self) -> QOpenGLExtensions:
    """
    Reads Qt's data member 'QOpenGLExtensions
    QOpenGL2PaintEngineExPrivate::funcs' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QOpenGL2PaintEngineExPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QOpenGLExtensions
    #      QOpenGL2PaintEngineExPrivate::funcs
    address = self.uglySide.call(
        'ritual_get_28QOpenGL2PaintEngineExPrivate5funcs',
    )
    from ..QtGui import QOpenGLExtensions
    return QOpenGLExtensions._cuteInside(address, self)

  @q.GET
  def _getQ(self) -> Optional[QOpenGL2PaintEngineEx]:
    """
    Reads Qt's data member 'QOpenGL2PaintEngineEx *
    QOpenGL2PaintEngineExPrivate::q'.
    """
    #  reads the data member QOpenGL2PaintEngineEx *
    #      QOpenGL2PaintEngineExPrivate::q
    address = self.uglySide.call(
        'ritual_get_28QOpenGL2PaintEngineExPrivate1q',
    )
    from . import QOpenGL2PaintEngineEx
    return QOpenGL2PaintEngineEx._cuteAt(address)

  @shaderManager.GET
  def _getShaderManager(self) -> Optional[QOpenGLEngineShaderManager]:
    """
    Reads Qt's data member 'QOpenGLEngineShaderManager *
    QOpenGL2PaintEngineExPrivate::shaderManager'.
    """
    #  reads the data member QOpenGLEngineShaderManager *
    #      QOpenGL2PaintEngineExPrivate::shaderManager
    address = self.uglySide.call(
        'ritual_get_28QOpenGL2PaintEngineExPrivate13shaderManager',
    )
    from . import QOpenGLEngineShaderManager
    return QOpenGLEngineShaderManager._cuteAt(address)

  @device.GET
  def _getDevice(self) -> Optional[QOpenGLPaintDevice]:
    """
    Reads Qt's data member 'QOpenGLPaintDevice *
    QOpenGL2PaintEngineExPrivate::device'.
    """
    #  reads the data member QOpenGLPaintDevice *
    #      QOpenGL2PaintEngineExPrivate::device
    address = self.uglySide.call(
        'ritual_get_28QOpenGL2PaintEngineExPrivate6device',
    )
    from . import QOpenGLPaintDevice
    return QOpenGLPaintDevice._cuteAt(address)

  @width.GET
  def _getWidth(self) -> int:
    """
    Reads Qt's data member 'int QOpenGL2PaintEngineExPrivate::width'.
    """
    #  reads the data member int QOpenGL2PaintEngineExPrivate::width
    return self.uglySide.call(
        'ritual_get_28QOpenGL2PaintEngineExPrivate5width',
    )

  @height.GET
  def _getHeight(self) -> int:
    """
    Reads Qt's data member 'int QOpenGL2PaintEngineExPrivate::height'.
    """
    #  reads the data member int QOpenGL2PaintEngineExPrivate::height
    return self.uglySide.call(
        'ritual_get_28QOpenGL2PaintEngineExPrivate6height',
    )

  @ctx.GET
  def _getCtx(self) -> Optional[QOpenGLContext]:
    """
    Reads Qt's data member 'QPointer<QOpenGLContext>
    QOpenGL2PaintEngineExPrivate::ctx'.
    """
    #  reads the data member QPointer<QOpenGLContext>
    #      QOpenGL2PaintEngineExPrivate::ctx
    address = self.uglySide.call(
        'ritual_get_28QOpenGL2PaintEngineExPrivate3ctx',
    )
    from ..QtGui import QOpenGLContext
    return QOpenGLContext._cuteAt(address)

  @mode.GET
  def _getMode(self) -> EngineMode:
    """
    Reads Qt's data member 'EngineMode QOpenGL2PaintEngineExPrivate::mode'.
    """
    #  reads the data member EngineMode QOpenGL2PaintEngineExPrivate::mode
    return EngineMode(self.uglySide.call(
        'ritual_get_28QOpenGL2PaintEngineExPrivate4mode',
    ))

  @glyphCacheFormat.GET
  def _getGlyphCacheFormat(self) -> QFontEngine.GlyphFormat:
    """
    Reads Qt's data member 'QFontEngine::GlyphFormat
    QOpenGL2PaintEngineExPrivate::glyphCacheFormat'.
    """
    #  reads the data member QFontEngine::GlyphFormat
    #      QOpenGL2PaintEngineExPrivate::glyphCacheFormat
    return QFontEngine.GlyphFormat(self.uglySide.call(
        'ritual_get_28QOpenGL2PaintEngineExPrivate16glyphCacheFormat',
    ))

  @matrixDirty.GET
  def _getMatrixDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QOpenGL2PaintEngineExPrivate::matrixDirty'.
    """
    #  reads the data member bool QOpenGL2PaintEngineExPrivate::matrixDirty
    return self.uglySide.call(
        'ritual_get_28QOpenGL2PaintEngineExPrivate11matrixDirty',
    )

  @compositionModeDirty.GET
  def _getCompositionModeDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    QOpenGL2PaintEngineExPrivate::compositionModeDirty'.
    """
    #  reads the data member bool
    #      QOpenGL2PaintEngineExPrivate::compositionModeDirty
    return self.uglySide.call(
        'ritual_get_28QOpenGL2PaintEngineExPrivate20compositionModeDirty',
    )

  @brushTextureDirty.GET
  def _getBrushTextureDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    QOpenGL2PaintEngineExPrivate::brushTextureDirty'.
    """
    #  reads the data member bool
    #      QOpenGL2PaintEngineExPrivate::brushTextureDirty
    return self.uglySide.call(
        'ritual_get_28QOpenGL2PaintEngineExPrivate17brushTextureDirty',
    )

  @brushUniformsDirty.GET
  def _getBrushUniformsDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    QOpenGL2PaintEngineExPrivate::brushUniformsDirty'.
    """
    #  reads the data member bool
    #      QOpenGL2PaintEngineExPrivate::brushUniformsDirty
    return self.uglySide.call(
        'ritual_get_28QOpenGL2PaintEngineExPrivate18brushUniformsDirty',
    )

  @opacityUniformDirty.GET
  def _getOpacityUniformDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    QOpenGL2PaintEngineExPrivate::opacityUniformDirty'.
    """
    #  reads the data member bool
    #      QOpenGL2PaintEngineExPrivate::opacityUniformDirty
    return self.uglySide.call(
        'ritual_get_28QOpenGL2PaintEngineExPrivate19opacityUniformDirty',
    )

  @matrixUniformDirty.GET
  def _getMatrixUniformDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    QOpenGL2PaintEngineExPrivate::matrixUniformDirty'.
    """
    #  reads the data member bool
    #      QOpenGL2PaintEngineExPrivate::matrixUniformDirty
    return self.uglySide.call(
        'ritual_get_28QOpenGL2PaintEngineExPrivate18matrixUniformDirty',
    )

  @stencilClean.GET
  def _getStencilClean(self) -> bool:
    """
    Reads Qt's data member 'bool QOpenGL2PaintEngineExPrivate::stencilClean'.
    """
    #  reads the data member bool QOpenGL2PaintEngineExPrivate::stencilClean
    return self.uglySide.call(
        'ritual_get_28QOpenGL2PaintEngineExPrivate12stencilClean',
    )

  @useSystemClip.GET
  def _getUseSystemClip(self) -> bool:
    """
    Reads Qt's data member 'bool
    QOpenGL2PaintEngineExPrivate::useSystemClip'.
    """
    #  reads the data member bool QOpenGL2PaintEngineExPrivate::useSystemClip
    return self.uglySide.call(
        'ritual_get_28QOpenGL2PaintEngineExPrivate13useSystemClip',
    )

  @dirtyStencilRegion.GET
  def _getDirtyStencilRegion(self) -> QRegion:
    """
    Reads Qt's data member 'QRegion
    QOpenGL2PaintEngineExPrivate::dirtyStencilRegion' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QOpenGL2PaintEngineExPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRegion
    #      QOpenGL2PaintEngineExPrivate::dirtyStencilRegion
    address = self.uglySide.call(
        'ritual_get_28QOpenGL2PaintEngineExPrivate18dirtyStencilRegion',
    )
    from ..QtGui import QRegion
    return QRegion._cuteInside(address, self)

  @currentScissorBounds.GET
  def _getCurrentScissorBounds(self) -> QRect:
    """
    Reads Qt's data member 'QRect
    QOpenGL2PaintEngineExPrivate::currentScissorBounds' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QOpenGL2PaintEngineExPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRect
    #      QOpenGL2PaintEngineExPrivate::currentScissorBounds
    address = self.uglySide.call(
        'ritual_get_28QOpenGL2PaintEngineExPrivate20currentScissorBounds',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @maxClip.GET
  def _getMaxClip(self) -> int:
    """
    Reads Qt's data member 'uint QOpenGL2PaintEngineExPrivate::maxClip'.
    """
    #  reads the data member uint QOpenGL2PaintEngineExPrivate::maxClip
    return self.uglySide.call(
        'ritual_get_28QOpenGL2PaintEngineExPrivate7maxClip',
    )

  @currentBrush.GET
  def _getCurrentBrush(self) -> QBrush:
    """
    Reads Qt's data member 'QBrush
    QOpenGL2PaintEngineExPrivate::currentBrush' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QOpenGL2PaintEngineExPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QBrush
    #      QOpenGL2PaintEngineExPrivate::currentBrush
    address = self.uglySide.call(
        'ritual_get_28QOpenGL2PaintEngineExPrivate12currentBrush',
    )
    from ..QtGui import QBrush
    return QBrush._cuteInside(address, self)

  @noBrush.GET
  def _getNoBrush(self) -> QBrush:
    """
    Reads Qt's data member 'QBrush QOpenGL2PaintEngineExPrivate::noBrush'.
    """
    #  reads the data member const QBrush
    #      QOpenGL2PaintEngineExPrivate::noBrush
    address = self.uglySide.call(
        'ritual_get_28QOpenGL2PaintEngineExPrivate7noBrush',
    )
    from ..QtGui import QBrush
    return QBrush._cuteOwning(address)

  @currentBrushImage.GET
  def _getCurrentBrushImage(self) -> QImage:
    """
    Reads Qt's data member 'QImage
    QOpenGL2PaintEngineExPrivate::currentBrushImage' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QOpenGL2PaintEngineExPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QImage
    #      QOpenGL2PaintEngineExPrivate::currentBrushImage
    address = self.uglySide.call(
        'ritual_get_28QOpenGL2PaintEngineExPrivate17currentBrushImage',
    )
    from ..QtGui import QImage
    return QImage._cuteInside(address, self)

  @elementIndices.GET
  def _getElementIndices(self) -> QList['quint16']:
    """
    Reads Qt's data member 'QList<GLushort>
    QOpenGL2PaintEngineExPrivate::elementIndices' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QOpenGL2PaintEngineExPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<GLushort>
    #      QOpenGL2PaintEngineExPrivate::elementIndices
    address = self.uglySide.call(
        'ritual_get_28QOpenGL2PaintEngineExPrivate14elementIndices',
    )
    return QList['quint16']._cuteInside(address, self)

  @elementIndicesVBOId.GET
  def _getElementIndicesVBOId(self) -> int:
    """
    Reads Qt's data member 'GLuint
    QOpenGL2PaintEngineExPrivate::elementIndicesVBOId'.
    """
    #  reads the data member GLuint
    #      QOpenGL2PaintEngineExPrivate::elementIndicesVBOId
    return self.uglySide.call(
        'ritual_get_28QOpenGL2PaintEngineExPrivate19elementIndicesVBOId',
    )

  @snapToPixelGrid.GET
  def _getSnapToPixelGrid(self) -> bool:
    """
    Reads Qt's data member 'bool
    QOpenGL2PaintEngineExPrivate::snapToPixelGrid'.
    """
    #  reads the data member bool
    #      QOpenGL2PaintEngineExPrivate::snapToPixelGrid
    return self.uglySide.call(
        'ritual_get_28QOpenGL2PaintEngineExPrivate15snapToPixelGrid',
    )

  @nativePaintingActive.GET
  def _getNativePaintingActive(self) -> bool:
    """
    Reads Qt's data member 'bool
    QOpenGL2PaintEngineExPrivate::nativePaintingActive'.
    """
    #  reads the data member bool
    #      QOpenGL2PaintEngineExPrivate::nativePaintingActive
    return self.uglySide.call(
        'ritual_get_28QOpenGL2PaintEngineExPrivate20nativePaintingActive',
    )

  @inverseScale.GET
  def _getInverseScale(self) -> float:
    """
    Reads Qt's data member 'GLfloat
    QOpenGL2PaintEngineExPrivate::inverseScale'.
    """
    #  reads the data member GLfloat
    #      QOpenGL2PaintEngineExPrivate::inverseScale
    return self.uglySide.call(
        'ritual_get_28QOpenGL2PaintEngineExPrivate12inverseScale',
    )

  @lastTextureUnitUsed.GET
  def _getLastTextureUnitUsed(self) -> int:
    """
    Reads Qt's data member 'GLenum
    QOpenGL2PaintEngineExPrivate::lastTextureUnitUsed'.
    """
    #  reads the data member GLenum
    #      QOpenGL2PaintEngineExPrivate::lastTextureUnitUsed
    return self.uglySide.call(
        'ritual_get_28QOpenGL2PaintEngineExPrivate19lastTextureUnitUsed',
    )

  @lastTextureUsed.GET
  def _getLastTextureUsed(self) -> int:
    """
    Reads Qt's data member 'GLuint
    QOpenGL2PaintEngineExPrivate::lastTextureUsed'.
    """
    #  reads the data member GLuint
    #      QOpenGL2PaintEngineExPrivate::lastTextureUsed
    return self.uglySide.call(
        'ritual_get_28QOpenGL2PaintEngineExPrivate15lastTextureUsed',
    )

  @vertexBuffer.GET
  def _getVertexBuffer(self) -> QOpenGLBuffer:
    """
    Reads Qt's data member 'QOpenGLBuffer
    QOpenGL2PaintEngineExPrivate::vertexBuffer' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QOpenGL2PaintEngineExPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QOpenGLBuffer
    #      QOpenGL2PaintEngineExPrivate::vertexBuffer
    address = self.uglySide.call(
        'ritual_get_28QOpenGL2PaintEngineExPrivate12vertexBuffer',
    )
    from . import QOpenGLBuffer
    return QOpenGLBuffer._cuteInside(address, self)

  @texCoordBuffer.GET
  def _getTexCoordBuffer(self) -> QOpenGLBuffer:
    """
    Reads Qt's data member 'QOpenGLBuffer
    QOpenGL2PaintEngineExPrivate::texCoordBuffer' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QOpenGL2PaintEngineExPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QOpenGLBuffer
    #      QOpenGL2PaintEngineExPrivate::texCoordBuffer
    address = self.uglySide.call(
        'ritual_get_28QOpenGL2PaintEngineExPrivate14texCoordBuffer',
    )
    from . import QOpenGLBuffer
    return QOpenGLBuffer._cuteInside(address, self)

  @opacityBuffer.GET
  def _getOpacityBuffer(self) -> QOpenGLBuffer:
    """
    Reads Qt's data member 'QOpenGLBuffer
    QOpenGL2PaintEngineExPrivate::opacityBuffer' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QOpenGL2PaintEngineExPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QOpenGLBuffer
    #      QOpenGL2PaintEngineExPrivate::opacityBuffer
    address = self.uglySide.call(
        'ritual_get_28QOpenGL2PaintEngineExPrivate13opacityBuffer',
    )
    from . import QOpenGLBuffer
    return QOpenGLBuffer._cuteInside(address, self)

  @indexBuffer.GET
  def _getIndexBuffer(self) -> QOpenGLBuffer:
    """
    Reads Qt's data member 'QOpenGLBuffer
    QOpenGL2PaintEngineExPrivate::indexBuffer' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QOpenGL2PaintEngineExPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QOpenGLBuffer
    #      QOpenGL2PaintEngineExPrivate::indexBuffer
    address = self.uglySide.call(
        'ritual_get_28QOpenGL2PaintEngineExPrivate11indexBuffer',
    )
    from . import QOpenGLBuffer
    return QOpenGLBuffer._cuteInside(address, self)

  @needsSync.GET
  def _getNeedsSync(self) -> bool:
    """
    Reads Qt's data member 'bool QOpenGL2PaintEngineExPrivate::needsSync'.
    """
    #  reads the data member bool QOpenGL2PaintEngineExPrivate::needsSync
    return self.uglySide.call(
        'ritual_get_28QOpenGL2PaintEngineExPrivate9needsSync',
    )

  @multisamplingAlwaysEnabled.GET
  def _getMultisamplingAlwaysEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QOpenGL2PaintEngineExPrivate::multisamplingAlwaysEnabled'.
    """
    #  reads the data member bool
    #      QOpenGL2PaintEngineExPrivate::multisamplingAlwaysEnabled
    return self.uglySide.call(
        'ritual_get_28QOpenGL2PaintEngineExPrivate26multisamplingAlwaysEnab'
        'led',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @funcs.SET
  def _setFuncs(self, value: QOpenGLExtensions) -> None:
    """
    Writes Qt's data member 'QOpenGLExtensions
    QOpenGL2PaintEngineExPrivate::funcs'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtGui import QOpenGLExtensions
    if not isinstance(value, QOpenGLExtensions):
      raise TypeException('funcs', value, QOpenGLExtensions)
    #  writes the data member QOpenGLExtensions
    #      QOpenGL2PaintEngineExPrivate::funcs
    self.uglySide.call(
        'ritual_set_28QOpenGL2PaintEngineExPrivate5funcs',
        self._valueOf(value),
    )

  @q.SET
  def _setQ(self, value: QOpenGL2PaintEngineEx) -> None:
    """
    Writes Qt's data member 'QOpenGL2PaintEngineEx *
    QOpenGL2PaintEngineExPrivate::q'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QOpenGL2PaintEngineEx
    if not isinstance(value, (QOpenGL2PaintEngineEx, NoneType)):
      raise TypeException('q', value, QOpenGL2PaintEngineEx, NoneType)
    #  writes the data member QOpenGL2PaintEngineEx *
    #      QOpenGL2PaintEngineExPrivate::q
    self.uglySide.call(
        'ritual_set_28QOpenGL2PaintEngineExPrivate1q',
        self._addressOf(value),
    )

  @shaderManager.SET
  def _setShaderManager(self, value: QOpenGLEngineShaderManager) -> None:
    """
    Writes Qt's data member 'QOpenGLEngineShaderManager *
    QOpenGL2PaintEngineExPrivate::shaderManager'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpenGLEngineShaderManager
    if not isinstance(value, (QOpenGLEngineShaderManager, NoneType)):
      raise TypeException(
          'shaderManager', value, QOpenGLEngineShaderManager, NoneType)
    #  writes the data member QOpenGLEngineShaderManager *
    #      QOpenGL2PaintEngineExPrivate::shaderManager
    self.uglySide.call(
        'ritual_set_28QOpenGL2PaintEngineExPrivate13shaderManager',
        self._addressOf(value),
    )

  @device.SET
  def _setDevice(self, value: QOpenGLPaintDevice) -> None:
    """
    Writes Qt's data member 'QOpenGLPaintDevice *
    QOpenGL2PaintEngineExPrivate::device'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QOpenGLPaintDevice
    if not isinstance(value, (QOpenGLPaintDevice, NoneType)):
      raise TypeException('device', value, QOpenGLPaintDevice, NoneType)
    #  writes the data member QOpenGLPaintDevice *
    #      QOpenGL2PaintEngineExPrivate::device
    self.uglySide.call(
        'ritual_set_28QOpenGL2PaintEngineExPrivate6device',
        self._addressOf(value),
    )

  @width.SET
  def _setWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'int QOpenGL2PaintEngineExPrivate::width'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('width', value, int)
    #  writes the data member int QOpenGL2PaintEngineExPrivate::width
    self.uglySide.call(
        'ritual_set_28QOpenGL2PaintEngineExPrivate5width', value,
    )

  @height.SET
  def _setHeight(self, value: int) -> None:
    """
    Writes Qt's data member 'int QOpenGL2PaintEngineExPrivate::height'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('height', value, int)
    #  writes the data member int QOpenGL2PaintEngineExPrivate::height
    self.uglySide.call(
        'ritual_set_28QOpenGL2PaintEngineExPrivate6height', value,
    )

  @mode.SET
  def _setMode(self, value: EngineMode) -> None:
    """
    Writes Qt's data member 'EngineMode QOpenGL2PaintEngineExPrivate::mode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, EngineMode):
      raise TypeException('mode', value, EngineMode)
    #  writes the data member EngineMode QOpenGL2PaintEngineExPrivate::mode
    self.uglySide.call(
        'ritual_set_28QOpenGL2PaintEngineExPrivate4mode', value.value,
    )

  @glyphCacheFormat.SET
  def _setGlyphCacheFormat(self, value: QFontEngine.GlyphFormat) -> None:
    """
    Writes Qt's data member 'QFontEngine::GlyphFormat
    QOpenGL2PaintEngineExPrivate::glyphCacheFormat'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QFontEngine.GlyphFormat):
      raise TypeException('glyphCacheFormat', value, QFontEngine.GlyphFormat)
    #  writes the data member QFontEngine::GlyphFormat
    #      QOpenGL2PaintEngineExPrivate::glyphCacheFormat
    self.uglySide.call(
        'ritual_set_28QOpenGL2PaintEngineExPrivate16glyphCacheFormat',
        value.value,
    )

  @matrixDirty.SET
  def _setMatrixDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QOpenGL2PaintEngineExPrivate::matrixDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('matrixDirty', value, bool)
    #  writes the data member bool QOpenGL2PaintEngineExPrivate::matrixDirty
    self.uglySide.call(
        'ritual_set_28QOpenGL2PaintEngineExPrivate11matrixDirty', value,
    )

  @compositionModeDirty.SET
  def _setCompositionModeDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QOpenGL2PaintEngineExPrivate::compositionModeDirty'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('compositionModeDirty', value, bool)
    #  writes the data member bool
    #      QOpenGL2PaintEngineExPrivate::compositionModeDirty
    self.uglySide.call(
        'ritual_set_28QOpenGL2PaintEngineExPrivate20compositionModeDirty',
        value,
    )

  @brushTextureDirty.SET
  def _setBrushTextureDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QOpenGL2PaintEngineExPrivate::brushTextureDirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('brushTextureDirty', value, bool)
    #  writes the data member bool
    #      QOpenGL2PaintEngineExPrivate::brushTextureDirty
    self.uglySide.call(
        'ritual_set_28QOpenGL2PaintEngineExPrivate17brushTextureDirty',
        value,
    )

  @brushUniformsDirty.SET
  def _setBrushUniformsDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QOpenGL2PaintEngineExPrivate::brushUniformsDirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('brushUniformsDirty', value, bool)
    #  writes the data member bool
    #      QOpenGL2PaintEngineExPrivate::brushUniformsDirty
    self.uglySide.call(
        'ritual_set_28QOpenGL2PaintEngineExPrivate18brushUniformsDirty',
        value,
    )

  @opacityUniformDirty.SET
  def _setOpacityUniformDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QOpenGL2PaintEngineExPrivate::opacityUniformDirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('opacityUniformDirty', value, bool)
    #  writes the data member bool
    #      QOpenGL2PaintEngineExPrivate::opacityUniformDirty
    self.uglySide.call(
        'ritual_set_28QOpenGL2PaintEngineExPrivate19opacityUniformDirty',
        value,
    )

  @matrixUniformDirty.SET
  def _setMatrixUniformDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QOpenGL2PaintEngineExPrivate::matrixUniformDirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('matrixUniformDirty', value, bool)
    #  writes the data member bool
    #      QOpenGL2PaintEngineExPrivate::matrixUniformDirty
    self.uglySide.call(
        'ritual_set_28QOpenGL2PaintEngineExPrivate18matrixUniformDirty',
        value,
    )

  @stencilClean.SET
  def _setStencilClean(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QOpenGL2PaintEngineExPrivate::stencilClean'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('stencilClean', value, bool)
    #  writes the data member bool QOpenGL2PaintEngineExPrivate::stencilClean
    self.uglySide.call(
        'ritual_set_28QOpenGL2PaintEngineExPrivate12stencilClean', value,
    )

  @useSystemClip.SET
  def _setUseSystemClip(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QOpenGL2PaintEngineExPrivate::useSystemClip'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('useSystemClip', value, bool)
    #  writes the data member bool
    #      QOpenGL2PaintEngineExPrivate::useSystemClip
    self.uglySide.call(
        'ritual_set_28QOpenGL2PaintEngineExPrivate13useSystemClip', value,
    )

  @dirtyStencilRegion.SET
  def _setDirtyStencilRegion(self, value: QRegion) -> None:
    """
    Writes Qt's data member 'QRegion
    QOpenGL2PaintEngineExPrivate::dirtyStencilRegion'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRegion
    if not isinstance(value, QRegion):
      raise TypeException('dirtyStencilRegion', value, QRegion)
    #  writes the data member QRegion
    #      QOpenGL2PaintEngineExPrivate::dirtyStencilRegion
    self.uglySide.call(
        'ritual_set_28QOpenGL2PaintEngineExPrivate18dirtyStencilRegion',
        self._valueOf(value),
    )

  @currentScissorBounds.SET
  def _setCurrentScissorBounds(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect
    QOpenGL2PaintEngineExPrivate::currentScissorBounds'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('currentScissorBounds', value, QRect)
    #  writes the data member QRect
    #      QOpenGL2PaintEngineExPrivate::currentScissorBounds
    self.uglySide.call(
        'ritual_set_28QOpenGL2PaintEngineExPrivate20currentScissorBounds',
        self._valueOf(value),
    )

  @maxClip.SET
  def _setMaxClip(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QOpenGL2PaintEngineExPrivate::maxClip'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maxClip', value, int)
    #  writes the data member uint QOpenGL2PaintEngineExPrivate::maxClip
    self.uglySide.call(
        'ritual_set_28QOpenGL2PaintEngineExPrivate7maxClip', value,
    )

  @currentBrush.SET
  def _setCurrentBrush(self, value: QBrush) -> None:
    """
    Writes Qt's data member 'QBrush
    QOpenGL2PaintEngineExPrivate::currentBrush'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QBrush
    if not isinstance(value, QBrush):
      raise TypeException('currentBrush', value, QBrush)
    #  writes the data member QBrush
    #      QOpenGL2PaintEngineExPrivate::currentBrush
    self.uglySide.call(
        'ritual_set_28QOpenGL2PaintEngineExPrivate12currentBrush',
        self._valueOf(value),
    )

  @currentBrushImage.SET
  def _setCurrentBrushImage(self, value: QImage) -> None:
    """
    Writes Qt's data member 'QImage
    QOpenGL2PaintEngineExPrivate::currentBrushImage'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QImage
    if not isinstance(value, QImage):
      raise TypeException('currentBrushImage', value, QImage)
    #  writes the data member QImage
    #      QOpenGL2PaintEngineExPrivate::currentBrushImage
    self.uglySide.call(
        'ritual_set_28QOpenGL2PaintEngineExPrivate17currentBrushImage',
        self._valueOf(value),
    )

  @elementIndices.SET
  def _setElementIndices(self, value: QList['quint16']) -> None:
    """
    Writes Qt's data member 'QList<GLushort>
    QOpenGL2PaintEngineExPrivate::elementIndices'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['quint16'](value)
    if not isinstance(value, QList['quint16']):
      raise TypeException('elementIndices', value, QList['quint16'])
    #  writes the data member QList<GLushort>
    #      QOpenGL2PaintEngineExPrivate::elementIndices
    self.uglySide.call(
        'ritual_set_28QOpenGL2PaintEngineExPrivate14elementIndices',
        self._valueOf(value),
    )

  @elementIndicesVBOId.SET
  def _setElementIndicesVBOId(self, value: int) -> None:
    """
    Writes Qt's data member 'GLuint
    QOpenGL2PaintEngineExPrivate::elementIndicesVBOId'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('elementIndicesVBOId', value, int)
    #  writes the data member GLuint
    #      QOpenGL2PaintEngineExPrivate::elementIndicesVBOId
    self.uglySide.call(
        'ritual_set_28QOpenGL2PaintEngineExPrivate19elementIndicesVBOId',
        value,
    )

  @snapToPixelGrid.SET
  def _setSnapToPixelGrid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QOpenGL2PaintEngineExPrivate::snapToPixelGrid'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('snapToPixelGrid', value, bool)
    #  writes the data member bool
    #      QOpenGL2PaintEngineExPrivate::snapToPixelGrid
    self.uglySide.call(
        'ritual_set_28QOpenGL2PaintEngineExPrivate15snapToPixelGrid', value,
    )

  @nativePaintingActive.SET
  def _setNativePaintingActive(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QOpenGL2PaintEngineExPrivate::nativePaintingActive'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('nativePaintingActive', value, bool)
    #  writes the data member bool
    #      QOpenGL2PaintEngineExPrivate::nativePaintingActive
    self.uglySide.call(
        'ritual_set_28QOpenGL2PaintEngineExPrivate20nativePaintingActive',
        value,
    )

  @inverseScale.SET
  def _setInverseScale(self, value: float) -> None:
    """
    Writes Qt's data member 'GLfloat
    QOpenGL2PaintEngineExPrivate::inverseScale'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('inverseScale', value, int, float)
    #  writes the data member GLfloat
    #      QOpenGL2PaintEngineExPrivate::inverseScale
    self.uglySide.call(
        'ritual_set_28QOpenGL2PaintEngineExPrivate12inverseScale', value,
    )

  @lastTextureUnitUsed.SET
  def _setLastTextureUnitUsed(self, value: int) -> None:
    """
    Writes Qt's data member 'GLenum
    QOpenGL2PaintEngineExPrivate::lastTextureUnitUsed'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastTextureUnitUsed', value, int)
    #  writes the data member GLenum
    #      QOpenGL2PaintEngineExPrivate::lastTextureUnitUsed
    self.uglySide.call(
        'ritual_set_28QOpenGL2PaintEngineExPrivate19lastTextureUnitUsed',
        value,
    )

  @lastTextureUsed.SET
  def _setLastTextureUsed(self, value: int) -> None:
    """
    Writes Qt's data member 'GLuint
    QOpenGL2PaintEngineExPrivate::lastTextureUsed'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastTextureUsed', value, int)
    #  writes the data member GLuint
    #      QOpenGL2PaintEngineExPrivate::lastTextureUsed
    self.uglySide.call(
        'ritual_set_28QOpenGL2PaintEngineExPrivate15lastTextureUsed', value,
    )

  @vertexBuffer.SET
  def _setVertexBuffer(self, value: QOpenGLBuffer) -> None:
    """
    Writes Qt's data member 'QOpenGLBuffer
    QOpenGL2PaintEngineExPrivate::vertexBuffer'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QOpenGLBuffer
    if not isinstance(value, QOpenGLBuffer):
      raise TypeException('vertexBuffer', value, QOpenGLBuffer)
    #  writes the data member QOpenGLBuffer
    #      QOpenGL2PaintEngineExPrivate::vertexBuffer
    self.uglySide.call(
        'ritual_set_28QOpenGL2PaintEngineExPrivate12vertexBuffer',
        self._valueOf(value),
    )

  @texCoordBuffer.SET
  def _setTexCoordBuffer(self, value: QOpenGLBuffer) -> None:
    """
    Writes Qt's data member 'QOpenGLBuffer
    QOpenGL2PaintEngineExPrivate::texCoordBuffer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpenGLBuffer
    if not isinstance(value, QOpenGLBuffer):
      raise TypeException('texCoordBuffer', value, QOpenGLBuffer)
    #  writes the data member QOpenGLBuffer
    #      QOpenGL2PaintEngineExPrivate::texCoordBuffer
    self.uglySide.call(
        'ritual_set_28QOpenGL2PaintEngineExPrivate14texCoordBuffer',
        self._valueOf(value),
    )

  @opacityBuffer.SET
  def _setOpacityBuffer(self, value: QOpenGLBuffer) -> None:
    """
    Writes Qt's data member 'QOpenGLBuffer
    QOpenGL2PaintEngineExPrivate::opacityBuffer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QOpenGLBuffer
    if not isinstance(value, QOpenGLBuffer):
      raise TypeException('opacityBuffer', value, QOpenGLBuffer)
    #  writes the data member QOpenGLBuffer
    #      QOpenGL2PaintEngineExPrivate::opacityBuffer
    self.uglySide.call(
        'ritual_set_28QOpenGL2PaintEngineExPrivate13opacityBuffer',
        self._valueOf(value),
    )

  @indexBuffer.SET
  def _setIndexBuffer(self, value: QOpenGLBuffer) -> None:
    """
    Writes Qt's data member 'QOpenGLBuffer
    QOpenGL2PaintEngineExPrivate::indexBuffer'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QOpenGLBuffer
    if not isinstance(value, QOpenGLBuffer):
      raise TypeException('indexBuffer', value, QOpenGLBuffer)
    #  writes the data member QOpenGLBuffer
    #      QOpenGL2PaintEngineExPrivate::indexBuffer
    self.uglySide.call(
        'ritual_set_28QOpenGL2PaintEngineExPrivate11indexBuffer',
        self._valueOf(value),
    )

  @needsSync.SET
  def _setNeedsSync(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QOpenGL2PaintEngineExPrivate::needsSync'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('needsSync', value, bool)
    #  writes the data member bool QOpenGL2PaintEngineExPrivate::needsSync
    self.uglySide.call(
        'ritual_set_28QOpenGL2PaintEngineExPrivate9needsSync', value,
    )

  @multisamplingAlwaysEnabled.SET
  def _setMultisamplingAlwaysEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QOpenGL2PaintEngineExPrivate::multisamplingAlwaysEnabled'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('multisamplingAlwaysEnabled', value, bool)
    #  writes the data member bool
    #      QOpenGL2PaintEngineExPrivate::multisamplingAlwaysEnabled
    self.uglySide.call(
        'ritual_set_28QOpenGL2PaintEngineExPrivate26multisamplingAlwaysEnab'
        'led',
        value,
    )

  @overload(QBrush)
  def setBrush(self, brush: QBrush) -> None:
    """
    Calls Qt's 'void QOpenGL2PaintEngineExPrivate::setBrush(const QBrush
    &brush)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineexprivate.html#setBrush

    Parameters
    ----------

    brush : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.
    """
    #  void QOpenGL2PaintEngineExPrivate::setBrush(const QBrush &brush)
    self.uglySide.call(
        'ritual_ZN28QOpenGL2PaintEngineExPrivate8setBrushERK6QBrush',
        self._valueOf(brush),
    )

  @overload(QRect)
  def setScissor(self, rect: QRect) -> None:
    """
    Calls Qt's 'void QOpenGL2PaintEngineExPrivate::setScissor(const QRect
    &rect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineexprivate.html#setScissor

    Parameters
    ----------

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QOpenGL2PaintEngineExPrivate::setScissor(const QRect &rect)
    self.uglySide.call(
        'ritual_ZN28QOpenGL2PaintEngineExPrivate10setScissorERK5QRect',
        self._valueOf(rect),
    )

  @overload(int)
  @overload(int, bool)
  def setVertexAttribArrayEnabled(
      self,
      arrayIndex: int,
      enabled: bool = True,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGL2PaintEngineExPrivate::setVertexAttribArrayEnabled(int arrayIndex,
    bool enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineexprivate.html

    Parameters
    ----------

    arrayIndex : int
      Passed on as it is.

    enabled : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QOpenGL2PaintEngineExPrivate::setVertexAttribArrayEnabled(int
    #      arrayIndex, bool enabled)
    self.uglySide.call(
        'ritual_ZN28QOpenGL2PaintEngineExPrivate27setVertexAttribArrayEnabl'
        'edEib',
        arrayIndex, enabled,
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

  @overload(QOpenGL2PaintEngineEx)
  @overload(NoneType)
  def __init__(self, q_ptr: Optional[QOpenGL2PaintEngineEx]) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGL2PaintEngineExPrivate::QOpenGL2PaintEngineExPrivate(
    QOpenGL2PaintEngineEx *q_ptr)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineexprivate.html

    Parameters
    ----------

    q_ptr : Optional[QOpenGL2PaintEngineEx]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QOpenGL2PaintEngineExPrivate::QOpenGL2PaintEngineExPrivate(
    #      QOpenGL2PaintEngineEx *q_ptr)
    self._noteCreation(
        QOpenGL2PaintEngineExPrivate, lambda: Rituals.callFrom(
            'QtOpenGL',
            'ritual_ZN28QOpenGL2PaintEngineExPrivateC1EP21QOpenGL2PaintEngi'
            'neEx',
            self._addressOf(q_ptr),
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

  def q_func(self) -> Optional[QOpenGL2PaintEngineEx]:
    """
    Calls Qt's 'QOpenGL2PaintEngineEx
    *QOpenGL2PaintEngineExPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineexprivate.html#q_func

    Returns
    -------

    Optional[QOpenGL2PaintEngineEx]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QOpenGL2PaintEngineEx *QOpenGL2PaintEngineExPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN28QOpenGL2PaintEngineExPrivate6q_funcEv',
    )
    from . import QOpenGL2PaintEngineEx
    return QOpenGL2PaintEngineEx._cuteAt(address)

  def updateBrushUniforms(self) -> None:
    """
    Calls Qt's 'void QOpenGL2PaintEngineExPrivate::updateBrushUniforms()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineexprivate.html
    """
    #  void QOpenGL2PaintEngineExPrivate::updateBrushUniforms()
    self.uglySide.call(
        'ritual_ZN28QOpenGL2PaintEngineExPrivate19updateBrushUniformsEv',
    )

  def updateMatrix(self) -> None:
    """
    Calls Qt's 'void QOpenGL2PaintEngineExPrivate::updateMatrix()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineexprivate.html#updateMatrix
    """
    #  void QOpenGL2PaintEngineExPrivate::updateMatrix()
    self.uglySide.call(
        'ritual_ZN28QOpenGL2PaintEngineExPrivate12updateMatrixEv',
    )

  def updateCompositionMode(self) -> None:
    """
    Calls Qt's 'void QOpenGL2PaintEngineExPrivate::updateCompositionMode()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineexprivate.html
    """
    #  void QOpenGL2PaintEngineExPrivate::updateCompositionMode()
    self.uglySide.call(
        'ritual_ZN28QOpenGL2PaintEngineExPrivate21updateCompositionModeEv',
    )

  @overload(int)
  def activateTextureUnit(self, textureUnit: int) -> None:
    """
    Calls Qt's 'void QOpenGL2PaintEngineExPrivate::activateTextureUnit(GLenum
    textureUnit)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineexprivate.html

    Parameters
    ----------

    textureUnit : int
      Passed on as it is.
    """
    #  void QOpenGL2PaintEngineExPrivate::activateTextureUnit(GLenum
    #      textureUnit)
    self.uglySide.call(
        'ritual_ZN28QOpenGL2PaintEngineExPrivate19activateTextureUnitEj',
        textureUnit,
    )

  def resetGLState(self) -> None:
    """
    Calls Qt's 'void QOpenGL2PaintEngineExPrivate::resetGLState()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineexprivate.html#resetGLState
    """
    #  void QOpenGL2PaintEngineExPrivate::resetGLState()
    self.uglySide.call(
        'ritual_ZN28QOpenGL2PaintEngineExPrivate12resetGLStateEv',
    )

  @overload(int, object, int)
  def uploadData(self, arrayIndex: int, data: object, count: int) -> None:
    """
    Calls Qt's 'void QOpenGL2PaintEngineExPrivate::uploadData(unsigned int
    arrayIndex, const GLfloat *data, GLuint count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineexprivate.html#uploadData

    Parameters
    ----------

    arrayIndex : int
      Passed on as it is.

    data : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    count : int
      Passed on as it is.
    """
    #  void QOpenGL2PaintEngineExPrivate::uploadData(unsigned int arrayIndex,
    #      const GLfloat *data, GLuint count)
    data = self._memoryOf(data, ctypes.c_float, False)
    self.uglySide.call(
        'ritual_ZN28QOpenGL2PaintEngineExPrivate10uploadDataEjPKfj',
        arrayIndex, data[0], count,
    )

  @overload(object, int, int)
  def uploadIndexData(
      self,
      data: object,
      indexValueType: int,
      count: int,
  ) -> bool:
    """
    Calls Qt's 'bool QOpenGL2PaintEngineExPrivate::uploadIndexData(const void
    *data, GLenum indexValueType, GLuint count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineexprivate.html#uploadIndexData

    Parameters
    ----------

    data : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    indexValueType : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  bool QOpenGL2PaintEngineExPrivate::uploadIndexData(const void *data,
    #      GLenum indexValueType, GLuint count)
    data = self._memoryOf(data, None, False)
    return self.uglySide.call(
        'ritual_ZN28QOpenGL2PaintEngineExPrivate15uploadIndexDataEPKvjj',
        data[0], indexValueType, count,
    )

  @overload(QOpenGL2PEXVertexArray, int)
  def drawVertexArrays(
      self,
      vertexArray: QOpenGL2PEXVertexArray,
      primitive: int,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGL2PaintEngineExPrivate::drawVertexArrays(QOpenGL2PEXVertexArray
    &vertexArray, GLenum primitive)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineexprivate.html#drawVertexArrays

    Parameters
    ----------

    vertexArray : QOpenGL2PEXVertexArray
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    primitive : int
      Passed on as it is.
    """
    #  void QOpenGL2PaintEngineExPrivate::drawVertexArrays(
    #      QOpenGL2PEXVertexArray &vertexArray, GLenum primitive)
    self.uglySide.call(
        'ritual_ZN28QOpenGL2PaintEngineExPrivate16drawVertexArraysER22QOpen'
        'GL2PEXVertexArrayj',
        self._addressOf(vertexArray), primitive,
    )

  @overload(object, int, int)
  def drawVertexArrays(
      self,
      data: object,
      stopCount: int,
      primitive: int,
  ) -> int:
    """
    Calls Qt's 'void QOpenGL2PaintEngineExPrivate::drawVertexArrays(const
    float *data, int *stops, int stopCount, GLenum primitive)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineexprivate.html#drawVertexArrays

    Parameters
    ----------

    data : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    stopCount : int
      Passed on as it is.

    primitive : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'stops', in that order.
    """
    #  void QOpenGL2PaintEngineExPrivate::drawVertexArrays(const float *data,
    #      int *stops, int stopCount, GLenum primitive)
    data = self._memoryOf(data, ctypes.c_float, False)
    stops = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN28QOpenGL2PaintEngineExPrivate16drawVertexArraysEPKfPiij',
        data[0], ctypes.addressof(stops), stopCount, primitive,
    )
    return stops.value

  @overload(QOpenGLRect)
  def composite(self, boundingRect: QOpenGLRect) -> None:
    """
    Calls Qt's 'void QOpenGL2PaintEngineExPrivate::composite(const
    QOpenGLRect &boundingRect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineexprivate.html#composite

    Parameters
    ----------

    boundingRect : QOpenGLRect
      Passed on as a value: Qt reads the C++ QOpenGLRect, which stays
      Python's own.
    """
    #  void QOpenGL2PaintEngineExPrivate::composite(const QOpenGLRect
    #      &boundingRect)
    self.uglySide.call(
        'ritual_ZN28QOpenGL2PaintEngineExPrivate9compositeERK11QOpenGLRect',
        self._valueOf(boundingRect),
    )

  @overload(QOpenGL2PEXVertexArray, bool)
  def fillStencilWithVertexArray(
      self,
      vertexArray: QOpenGL2PEXVertexArray,
      useWindingFill: bool,
  ) -> None:
    """
    Calls Qt's 'void
    QOpenGL2PaintEngineExPrivate::fillStencilWithVertexArray(
    QOpenGL2PEXVertexArray &vertexArray, bool useWindingFill)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineexprivate.html

    Parameters
    ----------

    vertexArray : QOpenGL2PEXVertexArray
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    useWindingFill : bool
      Passed on as it is.
    """
    #  void QOpenGL2PaintEngineExPrivate::fillStencilWithVertexArray(
    #      QOpenGL2PEXVertexArray &vertexArray, bool useWindingFill)
    self.uglySide.call(
        'ritual_ZN28QOpenGL2PaintEngineExPrivate26fillStencilWithVertexArra'
        'yER22QOpenGL2PEXVertexArrayb',
        self._addressOf(vertexArray), useWindingFill,
    )

  @overload(object, int, int, QOpenGLRect, StencilFillMode)
  def fillStencilWithVertexArray(
      self,
      data: object,
      count: int,
      stopCount: int,
      bounds: QOpenGLRect,
      mode: StencilFillMode,
  ) -> int:
    """
    Calls Qt's 'void
    QOpenGL2PaintEngineExPrivate::fillStencilWithVertexArray(const float
    *data, int count, int *stops, int stopCount, const QOpenGLRect &bounds,
    StencilFillMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineexprivate.html

    Parameters
    ----------

    data : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    count : int
      Passed on as it is.

    stopCount : int
      Passed on as it is.

    bounds : QOpenGLRect
      Passed on as a value: Qt reads the C++ QOpenGLRect, which stays
      Python's own.

    mode : StencilFillMode
      Passed on as its number.

    Returns
    -------

    int
      What Qt left in 'stops', in that order.
    """
    #  void QOpenGL2PaintEngineExPrivate::fillStencilWithVertexArray(const
    #      float *data, int count, int *stops, int stopCount, const
    #      QOpenGLRect &bounds, StencilFillMode mode)
    data = self._memoryOf(data, ctypes.c_float, False)
    stops = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZN28QOpenGL2PaintEngineExPrivate26fillStencilWithVertexArra'
        'yEPKfiPiiRK11QOpenGLRectNS_15StencilFillModeE',
        data[0], count, ctypes.addressof(stops), stopCount,
        self._valueOf(bounds), mode.value,
    )
    return stops.value

  @overload(EngineMode)
  def transferMode(self, newMode: EngineMode) -> None:
    """
    Calls Qt's 'void QOpenGL2PaintEngineExPrivate::transferMode(EngineMode
    newMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineexprivate.html#transferMode

    Parameters
    ----------

    newMode : EngineMode
      Passed on as its number.
    """
    #  void QOpenGL2PaintEngineExPrivate::transferMode(EngineMode newMode)
    self.uglySide.call(
        'ritual_ZN28QOpenGL2PaintEngineExPrivate12transferModeE10EngineMode',
        newMode.value,
    )

  def useSimpleShader(self) -> None:
    """
    Calls Qt's 'void QOpenGL2PaintEngineExPrivate::useSimpleShader()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineexprivate.html#useSimpleShader
    """
    #  void QOpenGL2PaintEngineExPrivate::useSimpleShader()
    self.uglySide.call(
        'ritual_ZN28QOpenGL2PaintEngineExPrivate15useSimpleShaderEv',
    )

  @overload(int)
  def clearClip(self, value: int) -> None:
    """
    Calls Qt's 'void QOpenGL2PaintEngineExPrivate::clearClip(uint value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineexprivate.html#clearClip

    Parameters
    ----------

    value : int
      Passed on as it is.
    """
    #  void QOpenGL2PaintEngineExPrivate::clearClip(uint value)
    self.uglySide.call(
        'ritual_ZN28QOpenGL2PaintEngineExPrivate9clearClipEj', value,
    )

  @overload(QVectorPath, int)
  def writeClip(self, path: QVectorPath, value: int) -> None:
    """
    Calls Qt's 'void QOpenGL2PaintEngineExPrivate::writeClip(const
    QVectorPath &path, uint value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineexprivate.html#writeClip

    Parameters
    ----------

    path : QVectorPath
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    value : int
      Passed on as it is.
    """
    #  void QOpenGL2PaintEngineExPrivate::writeClip(const QVectorPath &path,
    #      uint value)
    self.uglySide.call(
        'ritual_ZN28QOpenGL2PaintEngineExPrivate9writeClipERK11QVectorPathj',
        self._addressOf(path), value,
    )

  def resetClipIfNeeded(self) -> None:
    """
    Calls Qt's 'void QOpenGL2PaintEngineExPrivate::resetClipIfNeeded()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineexprivate.html
    """
    #  void QOpenGL2PaintEngineExPrivate::resetClipIfNeeded()
    self.uglySide.call(
        'ritual_ZN28QOpenGL2PaintEngineExPrivate17resetClipIfNeededEv',
    )

  def updateClipScissorTest(self) -> None:
    """
    Calls Qt's 'void QOpenGL2PaintEngineExPrivate::updateClipScissorTest()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineexprivate.html
    """
    #  void QOpenGL2PaintEngineExPrivate::updateClipScissorTest()
    self.uglySide.call(
        'ritual_ZN28QOpenGL2PaintEngineExPrivate21updateClipScissorTestEv',
    )

  def regenerateClip(self) -> None:
    """
    Calls Qt's 'void QOpenGL2PaintEngineExPrivate::regenerateClip()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineexprivate.html#regenerateClip
    """
    #  void QOpenGL2PaintEngineExPrivate::regenerateClip()
    self.uglySide.call(
        'ritual_ZN28QOpenGL2PaintEngineExPrivate14regenerateClipEv',
    )

  def systemStateChanged(self) -> None:
    """
    Calls Qt's 'void QOpenGL2PaintEngineExPrivate::systemStateChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineexprivate.html
    """
    #  void QOpenGL2PaintEngineExPrivate::systemStateChanged()
    ritual = 'ritual_ZN28QOpenGL2PaintEngineExPrivate18systemStateChangedEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN28QOpenGL2PaintEngineExPrivate18systemStateChangedE'
          'v')
    self.uglySide.call(ritual)

  def syncGlState(self) -> None:
    """
    Calls Qt's 'void QOpenGL2PaintEngineExPrivate::syncGlState()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopengl2paintengineexprivate.html#syncGlState
    """
    #  void QOpenGL2PaintEngineExPrivate::syncGlState()
    self.uglySide.call(
        'ritual_ZN28QOpenGL2PaintEngineExPrivate11syncGlStateEv',
    )

  @staticmethod
  def bindTexture(*__, **_) -> Never:
    """
    Qt's 'QOpenGL2PaintEngineExPrivate::bindTexture': a template: a pattern
    and no single function.
    """
    raise NotImplementedError(
        "'QOpenGL2PaintEngineExPrivate.bindTexture' has no cute function "
        "yet. Qt's 'QOpenGL2PaintEngineExPrivate::bindTexture': a template: "
        "a pattern and no single function.")

  @staticmethod
  def drawCachedGlyphs(*__, **_) -> Never:
    """
    Qt's 'void
    QOpenGL2PaintEngineExPrivate::drawCachedGlyphs(QFontEngine::GlyphFormat
    glyphFormat, QStaticTextItem *staticTextItem)': leans on 'void
    QOpenGL2PaintEngineExPrivate::updateTexture<unsigned int>(unsigned int,
    unsigned int const&, unsigned int, unsigned int,
    QOpenGL2PaintEngineExPrivate::TextureUpdateMode)', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QOpenGL2PaintEngineExPrivate.drawCachedGlyphs' has no cute "
        "function yet. Qt's 'void "
        "QOpenGL2PaintEngineExPrivate::drawCachedGlyphs(QFontEngine::GlyphFo"
        "rmat glyphFormat, QStaticTextItem *staticTextItem)': leans on "
        "'void QOpenGL2PaintEngineExPrivate::updateTexture<unsigned "
        "int>(unsigned int, unsigned int const&, unsigned int, unsigned "
        "int, QOpenGL2PaintEngineExPrivate::TextureUpdateMode)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def drawPixmapFragments(*__, **_) -> Never:
    """
    - Qt's 'void QOpenGL2PaintEngineExPrivate::drawPixmapFragments(const
      QList<QPainter::PixmapFragment> &fragments, const QPixmap &pixmap,
      QPainter::PixmapFragmentHints hints)': cannot be called and cannot be
      called through the meta-object and cannot be copied: no header file has
      its code, Qt's source does not mark it or its class for use from
      outside Qt or writes it 'inline' or nowhere, and it is no signal, slot
      or invokable function giving back nothing, of a class built on QObject,
      and Qt's source has no code for it that could be told from the rest.
    - Qt's 'void QOpenGL2PaintEngineExPrivate::drawPixmapFragments(const
      QPainter::PixmapFragment *fragments, int fragmentCount, const QPixmap
      &pixmap, QPainter::PixmapFragmentHints hints)': leans on 'void
      QOpenGL2PaintEngineExPrivate::updateTexture<QPixmap>(unsigned int,
      QPixmap const&, unsigned int, unsigned int,
      QOpenGL2PaintEngineExPrivate::TextureUpdateMode)', which Qt's source
      does not mark for use from outside Qt and has no code for that could be
      taken.
    """
    raise NotImplementedError(
        "'QOpenGL2PaintEngineExPrivate.drawPixmapFragments' has no cute "
        "function yet. Qt's 'void "
        "QOpenGL2PaintEngineExPrivate::drawPixmapFragments(const "
        "QList<QPainter::PixmapFragment> &fragments, const QPixmap &pixmap, "
        "QPainter::PixmapFragmentHints hints)': cannot be called and cannot "
        "be called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest. Qt's 'void "
        "QOpenGL2PaintEngineExPrivate::drawPixmapFragments(const "
        "QPainter::PixmapFragment *fragments, int fragmentCount, const "
        "QPixmap &pixmap, QPainter::PixmapFragmentHints hints)': leans on "
        "'void "
        "QOpenGL2PaintEngineExPrivate::updateTexture<QPixmap>(unsigned int, "
        "QPixmap const&, unsigned int, unsigned int, "
        "QOpenGL2PaintEngineExPrivate::TextureUpdateMode)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def drawTexture(*__, **_) -> Never:
    """
    Qt's 'void QOpenGL2PaintEngineExPrivate::drawTexture(const QOpenGLRect
    &dest, const QOpenGLRect &src, const QSize &textureSize, bool opaque,
    bool pattern)': cannot be called and cannot be called through the
    meta-object and cannot be copied: no header file has its code, Qt's
    source does not mark it or its class for use from outside Qt or writes it
    'inline' or nowhere, and it is no signal, slot or invokable function
    giving back nothing, of a class built on QObject, and Qt's source has no
    code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QOpenGL2PaintEngineExPrivate.drawTexture' has no cute function "
        "yet. Qt's 'void QOpenGL2PaintEngineExPrivate::drawTexture(const "
        "QOpenGLRect &dest, const QOpenGLRect &src, const QSize "
        "&textureSize, bool opaque, bool pattern)': cannot be called and "
        "cannot be called through the meta-object and cannot be copied: no "
        "header file has its code, Qt's source does not mark it or its "
        "class for use from outside Qt or writes it 'inline' or nowhere, "
        "and it is no signal, slot or invokable function giving back "
        "nothing, of a class built on QObject, and Qt's source has no code "
        "for it that could be told from the rest.")

  @staticmethod
  def fill(*__, **_) -> Never:
    """
    Qt's 'void QOpenGL2PaintEngineExPrivate::fill(const QVectorPath &path)':
    leans on 'QOpenGL2PaintEngineExPrivate::updateBrushTexture()', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QOpenGL2PaintEngineExPrivate.fill' has no cute function yet. Qt's "
        "'void QOpenGL2PaintEngineExPrivate::fill(const QVectorPath "
        "&path)': leans on "
        "'QOpenGL2PaintEngineExPrivate::updateBrushTexture()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def location(*__, **_) -> Never:
    """
    Qt's 'GLuint QOpenGL2PaintEngineExPrivate::location(const
    QOpenGLEngineShaderManager::Uniform uniform)': takes a type Python has no
    way to hand over yet.
    """
    raise NotImplementedError(
        "'QOpenGL2PaintEngineExPrivate.location' has no cute function yet. "
        "Qt's 'GLuint QOpenGL2PaintEngineExPrivate::location(const "
        "QOpenGLEngineShaderManager::Uniform uniform)': takes a type Python "
        "has no way to hand over yet.")

  @staticmethod
  def prepareForCachedGlyphDraw(*__, **_) -> Never:
    """
    Qt's 'bool QOpenGL2PaintEngineExPrivate::prepareForCachedGlyphDraw(const
    QFontEngineGlyphCache &cache)': leans on
    'QOpenGL2PaintEngineExPrivate::updateBrushTexture()', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QOpenGL2PaintEngineExPrivate.prepareForCachedGlyphDraw' has no "
        "cute function yet. Qt's 'bool "
        "QOpenGL2PaintEngineExPrivate::prepareForCachedGlyphDraw(const "
        "QFontEngineGlyphCache &cache)': leans on "
        "'QOpenGL2PaintEngineExPrivate::updateBrushTexture()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def prepareForDraw(*__, **_) -> Never:
    """
    Qt's 'bool QOpenGL2PaintEngineExPrivate::prepareForDraw(bool
    srcPixelsAreOpaque)': leans on
    'QOpenGL2PaintEngineExPrivate::updateBrushTexture()', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QOpenGL2PaintEngineExPrivate.prepareForDraw' has no cute function "
        "yet. Qt's 'bool QOpenGL2PaintEngineExPrivate::prepareForDraw(bool "
        "srcPixelsAreOpaque)': leans on "
        "'QOpenGL2PaintEngineExPrivate::updateBrushTexture()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def stroke(*__, **_) -> Never:
    """
    Qt's 'void QOpenGL2PaintEngineExPrivate::stroke(const QVectorPath &path,
    const QPen &pen)': leans on
    'QOpenGL2PaintEngineExPrivate::updateBrushTexture()', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QOpenGL2PaintEngineExPrivate.stroke' has no cute function yet. "
        "Qt's 'void QOpenGL2PaintEngineExPrivate::stroke(const QVectorPath "
        "&path, const QPen &pen)': leans on "
        "'QOpenGL2PaintEngineExPrivate::updateBrushTexture()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def updateBrushTexture(*__, **_) -> Never:
    """
    Qt's 'void QOpenGL2PaintEngineExPrivate::updateBrushTexture()': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'qt_imageForBrush'.
    """
    raise NotImplementedError(
        "'QOpenGL2PaintEngineExPrivate.updateBrushTexture' has no cute "
        "function yet. Qt's 'void "
        "QOpenGL2PaintEngineExPrivate::updateBrushTexture()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier "
        "'qt_imageForBrush'.")

  @staticmethod
  def updateTexture(*__, **_) -> Never:
    """
    Qt's 'QOpenGL2PaintEngineExPrivate::updateTexture': a template: a pattern
    and no single function.
    """
    raise NotImplementedError(
        "'QOpenGL2PaintEngineExPrivate.updateTexture' has no cute function "
        "yet. Qt's 'QOpenGL2PaintEngineExPrivate::updateTexture': a "
        "template: a pattern and no single function.")
