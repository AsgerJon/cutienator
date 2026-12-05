"""
QCPainterRhiRenderer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcpainterrhirenderer_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QCPainterRhiRenderer to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..QtGui import QRhiTexture

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QSize
  from ..QtGui import QMatrix4x4
  from . import QCPainterEngine
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMatrix4x4 = WAIT['QMatrix4x4']
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCPainterRhiRenderer(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCPainterRhiRenderer: a plain Python object standing
  in front of one C++ QCPainterRhiRenderer.

  What exists
  -----------

  Every function of Qt's QCPainterRhiRenderer that has a ritual and that
  Python can call so far, 5 names in all: 'isValid', 'engine',
  'setCustomMatrix', 'resetDebugCounters', 'textureFormatInfo'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QCPainterRhiRenderer that Python can read are attributes, 11 in all: 'ctx',
  'rhiCtx', 'm_painter', 'm_e', 'm_canvases', 'logFillDrawCallCount',
  'logStrokeDrawCallCount', 'logTextDrawCallCount', 'logFillTriCount',
  'logStrokeTriCount', 'logTextTriCount'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'writes the data member QCRHIContext *
    QCPainterRhiRenderer::rhiCtx': a data member of a type Python has no way
    to hand over yet.

  What has no ritual
  ------------------

  73 of the 79 functions Qt declares: 59 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 9 leans on
  'QCPainterRhiRenderer; 3 cannot be called and cannot be called through the
  meta-object and cannot be copied; 1 the compiler refuses its ritual as it
  would be written here; 1 the compiler refuses code it writes itself for the
  class, where the file stands, and names no line of the ritual.

  What to expect
  --------------

  - The C++ QCPainterRhiRenderer is created at the first use, not by
    'QCPainterRhiRenderer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QCPainterRhiRenderer.
  - Each name of Qt's QCPainterRhiRenderer that has no cute function yet,
    'allocCall', 'allocCommonUniforms', 'allocIndices', 'allocPaths',
    'allocTexture', 'allocVerts', 'beginPrepare', 'beginPrepareAndPaint',
    'bindPipeline', 'canvasRenderTarget', 'clearStencil',
    'commitResourceUpdates', 'create', 'createCanvas', 'createRhiContext',
    'createSrb', 'customUniformPtr', 'destroy', 'destroyCanvas',
    'endPrepare', 'endPrepareAndPaint', 'findTexture', 'flags',
    'flagsCacheProps', 'grabCanvas', 'hasDrawCalls', 'isOffscreenCanvasYUp',
    'isPathCachedForFill', 'isPathCachedForStroke', 'isYUpInNDC', 'pipeline',
    'populateColorFont', 'populateFont', 'populateFontFromShapedText',
    'prepareCustomPaint', 'preparePaint', 'recordCanvasRenderPass',
    'recordRenderPass', 'removePathGroup', 'render', 'renderCreate',
    'renderCreateNativeTexture', 'renderCreateTexture', 'renderDelete',
    'renderDeleteTexture', 'renderFill', 'renderStencil', 'renderStroke',
    'renderTextFill', 'renderTextFillCustom', 'renderUpdateNativeTexture',
    'renderUpdateTexture', 'resetForNewFrame', 'resetForPass',
    'resourceUpdateBatch', 'sampler', 'setFlag', 'setViewport',
    'syncDebugCounters', 'testFlag', 'transferFillGeom',
    'transferPathsFromCachedPathGroup', 'transferStrokeGeom', 'uniformPtr',
    'updateVertUniforms', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  #  The enums Qt writes inside QCPainterRhiRenderer, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class RenderFlag(CuteFlags):
    """
    The flags enum 'QCPainterRhiRenderer::RenderFlag' of Qt, with the 7 names
    Qt gives in it. Qt names the type of its combinations
    'QCPainterRhiRenderer::RenderFlags'.
    """

    Antialiasing = 0x1
    StencilStrokes = 0x2
    TransformedClipping = 0x8
    SimpleClipping = 0x10
    DepthTest = 0x20
    CustomMatrix = 0x40
    WindingEnforce = 0x80

  RenderFlags = RenderFlag

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QRhiTexture.Format, QSize)
  def textureFormatInfo(
      format: QRhiTexture.Format,
      size: QSize,
  ) -> Tuple[int, int, int]:
    """
    Calls Qt's 'void
    QCPainterRhiRenderer::textureFormatInfo(QRhiTexture::Format format, QSize
    size, quint32 *bpl, quint32 *byteSize, quint32 *bytesPerPixel)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcpainterrhirenderer.html#textureFormatInfo

    Parameters
    ----------

    format : QRhiTexture.Format
      Passed on as its number.

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    Returns
    -------

    Tuple[int, int, int]
      What Qt left in 'bpl', 'byteSize' and 'bytesPerPixel', in that order.
    """
    #  void QCPainterRhiRenderer::textureFormatInfo(QRhiTexture::Format
    #      format, QSize size, quint32 *bpl, quint32 *byteSize, quint32
    #      *bytesPerPixel)
    bpl = ctypes.c_uint()
    byteSize = ctypes.c_uint()
    bytesPerPixel = ctypes.c_uint()
    Rituals.callFrom(
        'QtCanvasPainter',
        'ritual_ZN20QCPainterRhiRenderer17textureFormatInfoEN11QRhiTexture6'
        'FormatE5QSizePjS3_S3_',
        format.value, CuteMixin._valueOf(size), ctypes.addressof(bpl),
        ctypes.addressof(byteSize), ctypes.addressof(bytesPerPixel),
    )
    return bpl.value, byteSize.value, bytesPerPixel.value

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCPainterRhiRenderer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCPainterRhiRenderer, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  ctx = Field()
  rhiCtx = Field()
  m_painter = Field()
  m_e = Field()
  m_canvases = Field()
  logFillDrawCallCount = Field()
  logStrokeDrawCallCount = Field()
  logTextDrawCallCount = Field()
  logFillTriCount = Field()
  logStrokeTriCount = Field()
  logTextTriCount = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ctx.GET
  def _getCtx(self) -> Optional[QCContext]:
    """
    Reads Qt's data member 'QCContext * QCPainterRhiRenderer::ctx'.
    """
    #  reads the data member QCContext * QCPainterRhiRenderer::ctx
    address = self.uglySide.call('ritual_get_20QCPainterRhiRenderer3ctx')
    from . import QCContext
    return QCContext._cuteAt(address)

  @rhiCtx.GET
  def _getRhiCtx(self) -> Optional[int]:
    """
    Reads Qt's data member 'QCRHIContext * QCPainterRhiRenderer::rhiCtx'.
    """
    #  reads the data member QCRHIContext * QCPainterRhiRenderer::rhiCtx
    return self.uglySide.call('ritual_get_20QCPainterRhiRenderer6rhiCtx')

  @m_painter.GET
  def _getM_painter(self) -> Optional[QCanvasPainter]:
    """
    Reads Qt's data member 'QCanvasPainter *
    QCPainterRhiRenderer::m_painter'.
    """
    #  reads the data member QCanvasPainter * QCPainterRhiRenderer::m_painter
    address = self.uglySide.call(
        'ritual_get_20QCPainterRhiRenderer9m_painter',
    )
    from . import QCanvasPainter
    return QCanvasPainter._cuteAt(address)

  @m_e.GET
  def _getM_e(self) -> Optional[QCPainterEngine]:
    """
    Reads Qt's data member 'QCPainterEngine * QCPainterRhiRenderer::m_e'.
    """
    #  reads the data member QCPainterEngine * QCPainterRhiRenderer::m_e
    address = self.uglySide.call('ritual_get_20QCPainterRhiRenderer3m_e')
    from . import QCPainterEngine
    return QCPainterEngine._cuteAt(address)

  @m_canvases.GET
  def _getM_canvases(self) -> QList[QCRhiCanvas]:
    """
    Reads Qt's data member 'QVector<QCRhiCanvas>
    QCPainterRhiRenderer::m_canvases' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QCPainterRhiRenderer. It keeps this object alive while it is held.
    """
    #  reads the data member QVector<QCRhiCanvas>
    #      QCPainterRhiRenderer::m_canvases
    address = self.uglySide.call(
        'ritual_get_20QCPainterRhiRenderer10m_canvases',
    )
    from . import QCRhiCanvas
    return QList[QCRhiCanvas]._cuteInside(address, self)

  @logFillDrawCallCount.GET
  def _getLogFillDrawCallCount(self) -> int:
    """
    Reads Qt's data member 'int QCPainterRhiRenderer::logFillDrawCallCount'.
    """
    #  reads the data member int QCPainterRhiRenderer::logFillDrawCallCount
    return self.uglySide.call(
        'ritual_get_20QCPainterRhiRenderer20logFillDrawCallCount',
    )

  @logStrokeDrawCallCount.GET
  def _getLogStrokeDrawCallCount(self) -> int:
    """
    Reads Qt's data member 'int
    QCPainterRhiRenderer::logStrokeDrawCallCount'.
    """
    #  reads the data member int QCPainterRhiRenderer::logStrokeDrawCallCount
    return self.uglySide.call(
        'ritual_get_20QCPainterRhiRenderer22logStrokeDrawCallCount',
    )

  @logTextDrawCallCount.GET
  def _getLogTextDrawCallCount(self) -> int:
    """
    Reads Qt's data member 'int QCPainterRhiRenderer::logTextDrawCallCount'.
    """
    #  reads the data member int QCPainterRhiRenderer::logTextDrawCallCount
    return self.uglySide.call(
        'ritual_get_20QCPainterRhiRenderer20logTextDrawCallCount',
    )

  @logFillTriCount.GET
  def _getLogFillTriCount(self) -> int:
    """
    Reads Qt's data member 'int QCPainterRhiRenderer::logFillTriCount'.
    """
    #  reads the data member int QCPainterRhiRenderer::logFillTriCount
    return self.uglySide.call(
        'ritual_get_20QCPainterRhiRenderer15logFillTriCount',
    )

  @logStrokeTriCount.GET
  def _getLogStrokeTriCount(self) -> int:
    """
    Reads Qt's data member 'int QCPainterRhiRenderer::logStrokeTriCount'.
    """
    #  reads the data member int QCPainterRhiRenderer::logStrokeTriCount
    return self.uglySide.call(
        'ritual_get_20QCPainterRhiRenderer17logStrokeTriCount',
    )

  @logTextTriCount.GET
  def _getLogTextTriCount(self) -> int:
    """
    Reads Qt's data member 'int QCPainterRhiRenderer::logTextTriCount'.
    """
    #  reads the data member int QCPainterRhiRenderer::logTextTriCount
    return self.uglySide.call(
        'ritual_get_20QCPainterRhiRenderer15logTextTriCount',
    )

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QCPainterRhiRenderer::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcpainterrhirenderer.html#isValid
    """
    #  bool QCPainterRhiRenderer::isValid() const
    return self.uglySide.call('ritual_ZNK20QCPainterRhiRenderer7isValidEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ctx.SET
  def _setCtx(self, value: QCContext) -> None:
    """
    Writes Qt's data member 'QCContext * QCPainterRhiRenderer::ctx'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QCContext
    if not isinstance(value, (QCContext, NoneType)):
      raise TypeException('ctx', value, QCContext, NoneType)
    #  writes the data member QCContext * QCPainterRhiRenderer::ctx
    self.uglySide.call(
        'ritual_set_20QCPainterRhiRenderer3ctx', self._addressOf(value),
    )

  @m_painter.SET
  def _setM_painter(self, value: QCanvasPainter) -> None:
    """
    Writes Qt's data member 'QCanvasPainter *
    QCPainterRhiRenderer::m_painter'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QCanvasPainter
    if not isinstance(value, (QCanvasPainter, NoneType)):
      raise TypeException('m_painter', value, QCanvasPainter, NoneType)
    #  writes the data member QCanvasPainter *
    #      QCPainterRhiRenderer::m_painter
    self.uglySide.call(
        'ritual_set_20QCPainterRhiRenderer9m_painter',
        self._addressOf(value),
    )

  @m_e.SET
  def _setM_e(self, value: QCPainterEngine) -> None:
    """
    Writes Qt's data member 'QCPainterEngine * QCPainterRhiRenderer::m_e'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QCPainterEngine
    if not isinstance(value, (QCPainterEngine, NoneType)):
      raise TypeException('m_e', value, QCPainterEngine, NoneType)
    #  writes the data member QCPainterEngine * QCPainterRhiRenderer::m_e
    self.uglySide.call(
        'ritual_set_20QCPainterRhiRenderer3m_e', self._addressOf(value),
    )

  @m_canvases.SET
  def _setM_canvases(self, value: QList[QCRhiCanvas]) -> None:
    """
    Writes Qt's data member 'QVector<QCRhiCanvas>
    QCPainterRhiRenderer::m_canvases'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QCRhiCanvas
    if isinstance(value, (list, tuple)):
      value = QList[QCRhiCanvas](value)
    if not isinstance(value, QList[QCRhiCanvas]):
      raise TypeException('m_canvases', value, QList[QCRhiCanvas])
    #  writes the data member QVector<QCRhiCanvas>
    #      QCPainterRhiRenderer::m_canvases
    self.uglySide.call(
        'ritual_set_20QCPainterRhiRenderer10m_canvases',
        self._valueOf(value),
    )

  @logFillDrawCallCount.SET
  def _setLogFillDrawCallCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCPainterRhiRenderer::logFillDrawCallCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('logFillDrawCallCount', value, int)
    #  writes the data member int QCPainterRhiRenderer::logFillDrawCallCount
    self.uglySide.call(
        'ritual_set_20QCPainterRhiRenderer20logFillDrawCallCount', value,
    )

  @logStrokeDrawCallCount.SET
  def _setLogStrokeDrawCallCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QCPainterRhiRenderer::logStrokeDrawCallCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('logStrokeDrawCallCount', value, int)
    #  writes the data member int
    #      QCPainterRhiRenderer::logStrokeDrawCallCount
    self.uglySide.call(
        'ritual_set_20QCPainterRhiRenderer22logStrokeDrawCallCount', value,
    )

  @logTextDrawCallCount.SET
  def _setLogTextDrawCallCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCPainterRhiRenderer::logTextDrawCallCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('logTextDrawCallCount', value, int)
    #  writes the data member int QCPainterRhiRenderer::logTextDrawCallCount
    self.uglySide.call(
        'ritual_set_20QCPainterRhiRenderer20logTextDrawCallCount', value,
    )

  @logFillTriCount.SET
  def _setLogFillTriCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCPainterRhiRenderer::logFillTriCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('logFillTriCount', value, int)
    #  writes the data member int QCPainterRhiRenderer::logFillTriCount
    self.uglySide.call(
        'ritual_set_20QCPainterRhiRenderer15logFillTriCount', value,
    )

  @logStrokeTriCount.SET
  def _setLogStrokeTriCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCPainterRhiRenderer::logStrokeTriCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('logStrokeTriCount', value, int)
    #  writes the data member int QCPainterRhiRenderer::logStrokeTriCount
    self.uglySide.call(
        'ritual_set_20QCPainterRhiRenderer17logStrokeTriCount', value,
    )

  @logTextTriCount.SET
  def _setLogTextTriCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCPainterRhiRenderer::logTextTriCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('logTextTriCount', value, int)
    #  writes the data member int QCPainterRhiRenderer::logTextTriCount
    self.uglySide.call(
        'ritual_set_20QCPainterRhiRenderer15logTextTriCount', value,
    )

  @overload(QMatrix4x4)
  def setCustomMatrix(self, matrix: QMatrix4x4) -> None:
    """
    Calls Qt's 'void QCPainterRhiRenderer::setCustomMatrix(const QMatrix4x4
    &matrix)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcpainterrhirenderer.html#setCustomMatrix

    Parameters
    ----------

    matrix : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.
    """
    #  void QCPainterRhiRenderer::setCustomMatrix(const QMatrix4x4 &matrix)
    self.uglySide.call(
        'ritual_ZN20QCPainterRhiRenderer15setCustomMatrixERK10QMatrix4x4',
        self._valueOf(matrix),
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
    'QCPainterRhiRenderer::QCPainterRhiRenderer()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcpainterrhirenderer.html#QCPainterRhiRenderer
    """
    #  QCPainterRhiRenderer::QCPainterRhiRenderer()
    self._noteCreation(QCPainterRhiRenderer, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN20QCPainterRhiRendererC1Ev',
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

  def engine(self) -> Optional[QCPainterEngine]:
    """
    Calls Qt's 'QCPainterEngine *QCPainterRhiRenderer::engine()'.

    Qt's own words: https://doc.qt.io/qt-6/qcpainterrhirenderer.html#engine

    Returns
    -------

    Optional[QCPainterEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCPainterEngine *QCPainterRhiRenderer::engine()
    address = self.uglySide.call('ritual_ZN20QCPainterRhiRenderer6engineEv')
    from . import QCPainterEngine
    return QCPainterEngine._cuteAt(address)

  def resetDebugCounters(self) -> None:
    """
    Calls Qt's 'void QCPainterRhiRenderer::resetDebugCounters()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcpainterrhirenderer.html#resetDebugCounters
    """
    #  void QCPainterRhiRenderer::resetDebugCounters()
    self.uglySide.call(
        'ritual_ZN20QCPainterRhiRenderer18resetDebugCountersEv',
    )

  @staticmethod
  def allocCall(*__, **_) -> Never:
    """
    Qt's 'QCRHICall *QCPainterRhiRenderer::allocCall()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: no viable overloaded '='.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.allocCall' has no cute function yet. Qt's "
        "'QCRHICall *QCPainterRhiRenderer::allocCall()': Qt's library has "
        "no name for it, and its code in Qt's source does not compile apart "
        "from its file: no viable overloaded '='.")

  @staticmethod
  def allocCommonUniforms(*__, **_) -> Never:
    """
    Qt's 'int QCPainterRhiRenderer::allocCommonUniforms(int count)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: member access into incomplete type 'QCRHIContext'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.allocCommonUniforms' has no cute function "
        "yet. Qt's 'int QCPainterRhiRenderer::allocCommonUniforms(int "
        "count)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: member access into "
        "incomplete type 'QCRHIContext'.")

  @staticmethod
  def allocIndices(*__, **_) -> Never:
    """
    Qt's 'int QCPainterRhiRenderer::allocIndices(int count)': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: member access into incomplete type 'QCRHIContext'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.allocIndices' has no cute function yet. Qt's "
        "'int QCPainterRhiRenderer::allocIndices(int count)': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: member access into incomplete type "
        "'QCRHIContext'.")

  @staticmethod
  def allocPaths(*__, **_) -> Never:
    """
    Qt's 'int QCPainterRhiRenderer::allocPaths(int count)': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: member access into incomplete type 'QCRHIContext'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.allocPaths' has no cute function yet. Qt's "
        "'int QCPainterRhiRenderer::allocPaths(int count)': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: member access into incomplete type "
        "'QCRHIContext'.")

  @staticmethod
  def allocTexture(*__, **_) -> Never:
    """
    Qt's 'QCRHITexture *QCPainterRhiRenderer::allocTexture()': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: member access into incomplete type 'QCRHIContext'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.allocTexture' has no cute function yet. Qt's "
        "'QCRHITexture *QCPainterRhiRenderer::allocTexture()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: member access into incomplete type "
        "'QCRHIContext'.")

  @staticmethod
  def allocVerts(*__, **_) -> Never:
    """
    Qt's 'int QCPainterRhiRenderer::allocVerts(int count)': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: member access into incomplete type 'QCRHIContext'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.allocVerts' has no cute function yet. Qt's "
        "'int QCPainterRhiRenderer::allocVerts(int count)': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: member access into incomplete type "
        "'QCRHIContext'.")

  @staticmethod
  def beginPrepare(*__, **_) -> Never:
    """
    Qt's 'void QCPainterRhiRenderer::beginPrepare(QRhiCommandBuffer *cb,
    QRhiRenderTarget *rt, float devicePixelRatio)': Qt's library has no name
    for it, and its code in Qt's source does not compile apart from its file:
    member access into incomplete type 'QCRHIContext'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.beginPrepare' has no cute function yet. Qt's "
        "'void QCPainterRhiRenderer::beginPrepare(QRhiCommandBuffer *cb, "
        "QRhiRenderTarget *rt, float devicePixelRatio)': Qt's library has "
        "no name for it, and its code in Qt's source does not compile apart "
        "from its file: member access into incomplete type 'QCRHIContext'.")

  @staticmethod
  def beginPrepareAndPaint(*__, **_) -> Never:
    """
    - Qt's 'void QCPainterRhiRenderer::beginPrepareAndPaint(QRhiCommandBuffer
      *cb, QRhiRenderTarget *rt)': leans on
      'QCPainterRhiRenderer::beginPrepare(QRhiCommandBuffer*,
      QRhiRenderTarget*, float)', which Qt's source does not mark for use
      from outside Qt and has no code for that could be taken.
    - Qt's 'void QCPainterRhiRenderer::beginPrepareAndPaint(QRhiCommandBuffer
      *cb, QRhiRenderTarget *rt, float logicalWidth, float logicalHeight,
      float dpr)': leans on
      'QCPainterRhiRenderer::beginPrepare(QRhiCommandBuffer*,
      QRhiRenderTarget*, float)', which Qt's source does not mark for use
      from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.beginPrepareAndPaint' has no cute function "
        "yet. Qt's 'void "
        "QCPainterRhiRenderer::beginPrepareAndPaint(QRhiCommandBuffer *cb, "
        "QRhiRenderTarget *rt)': leans on "
        "'QCPainterRhiRenderer::beginPrepare(QRhiCommandBuffer*, "
        "QRhiRenderTarget*, float)', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken. Qt's "
        "'void QCPainterRhiRenderer::beginPrepareAndPaint(QRhiCommandBuffer "
        "*cb, QRhiRenderTarget *rt, float logicalWidth, float "
        "logicalHeight, float dpr)': leans on "
        "'QCPainterRhiRenderer::beginPrepare(QRhiCommandBuffer*, "
        "QRhiRenderTarget*, float)', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def bindPipeline(*__, **_) -> Never:
    """
    Qt's 'void QCPainterRhiRenderer::bindPipeline(QCRHICall *call, int
    pipelineIndex, int srbIndex, const QRhiCommandBuffer::DynamicOffset
    &vertDynamicOffset, const QRhiCommandBuffer::DynamicOffset
    &dynamicOffset, bool indexedDraw, bool *needsViewport)': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: unknown type name 'QCRhiCachedPathGroup'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.bindPipeline' has no cute function yet. Qt's "
        "'void QCPainterRhiRenderer::bindPipeline(QCRHICall *call, int "
        "pipelineIndex, int srbIndex, const "
        "QRhiCommandBuffer::DynamicOffset &vertDynamicOffset, const "
        "QRhiCommandBuffer::DynamicOffset &dynamicOffset, bool indexedDraw, "
        "bool *needsViewport)': Qt's library has no name for it, and its "
        "code in Qt's source does not compile apart from its file: unknown "
        "type name 'QCRhiCachedPathGroup'.")

  @staticmethod
  def canvasRenderTarget(*__, **_) -> Never:
    """
    Qt's 'QRhiRenderTarget *QCPainterRhiRenderer::canvasRenderTarget(const
    QCanvasOffscreenCanvas &canvas)': Qt's library has no name for it, and
    its code in Qt's source does not compile apart from its file: incomplete
    type 'QCanvasOffscreenCanvasPrivate' named in nested name specifier.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.canvasRenderTarget' has no cute function "
        "yet. Qt's 'QRhiRenderTarget "
        "*QCPainterRhiRenderer::canvasRenderTarget(const "
        "QCanvasOffscreenCanvas &canvas)': Qt's library has no name for it, "
        "and its code in Qt's source does not compile apart from its file: "
        "incomplete type 'QCanvasOffscreenCanvasPrivate' named in nested "
        "name specifier.")

  @staticmethod
  def clearStencil(*__, **_) -> Never:
    """
    Qt's 'void QCPainterRhiRenderer::clearStencil(const QCState &state)':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: member access into incomplete type
    'QCRHIContext'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.clearStencil' has no cute function yet. Qt's "
        "'void QCPainterRhiRenderer::clearStencil(const QCState &state)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: member access into incomplete "
        "type 'QCRHIContext'.")

  @staticmethod
  def commitResourceUpdates(*__, **_) -> Never:
    """
    Qt's 'void QCPainterRhiRenderer::commitResourceUpdates()': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: member access into incomplete type 'QCRHIContext'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.commitResourceUpdates' has no cute function "
        "yet. Qt's 'void QCPainterRhiRenderer::commitResourceUpdates()': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: member access into incomplete "
        "type 'QCRHIContext'.")

  @staticmethod
  def create(*__, **_) -> Never:
    """
    Qt's 'void QCPainterRhiRenderer::create(QRhi *rhi, QCanvasPainter
    *painter)': leans on 'QCPainterRhiRenderer::renderDelete()', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.create' has no cute function yet. Qt's 'void "
        "QCPainterRhiRenderer::create(QRhi *rhi, QCanvasPainter *painter)': "
        "leans on 'QCPainterRhiRenderer::renderDelete()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def createCanvas(*__, **_) -> Never:
    """
    Qt's 'QCanvasOffscreenCanvas QCPainterRhiRenderer::createCanvas(QSize
    pixelSize, int sampleCount, QCanvasOffscreenCanvas::Flags flags)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: incomplete type 'QCanvasOffscreenCanvasPrivate'
    named in nested name specifier.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.createCanvas' has no cute function yet. Qt's "
        "'QCanvasOffscreenCanvas QCPainterRhiRenderer::createCanvas(QSize "
        "pixelSize, int sampleCount, QCanvasOffscreenCanvas::Flags flags)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: incomplete type "
        "'QCanvasOffscreenCanvasPrivate' named in nested name specifier.")

  @staticmethod
  def createRhiContext(*__, **_) -> Never:
    """
    Qt's 'QCContext *QCPainterRhiRenderer::createRhiContext(QRhi *rhi)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: allocation of incomplete type 'QCRHIContext'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.createRhiContext' has no cute function yet. "
        "Qt's 'QCContext *QCPainterRhiRenderer::createRhiContext(QRhi "
        "*rhi)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: allocation of "
        "incomplete type 'QCRHIContext'.")

  @staticmethod
  def createSrb(*__, **_) -> Never:
    """
    Qt's 'QRhiShaderResourceBindings *QCPainterRhiRenderer::createSrb(int
    brushImage, int fontImage)': Qt's library has no name for it, and its
    code in Qt's source does not compile apart from its file: member access
    into incomplete type 'QCRHIContext'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.createSrb' has no cute function yet. Qt's "
        "'QRhiShaderResourceBindings *QCPainterRhiRenderer::createSrb(int "
        "brushImage, int fontImage)': Qt's library has no name for it, and "
        "its code in Qt's source does not compile apart from its file: "
        "member access into incomplete type 'QCRHIContext'.")

  @staticmethod
  def customUniformPtr(*__, **_) -> Never:
    """
    Qt's 'QCanvasCustomBrushPrivate::CommonUniforms
    *QCPainterRhiRenderer::customUniformPtr(int i) const': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: member access into incomplete type 'QCRHIContext'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.customUniformPtr' has no cute function yet. "
        "Qt's 'QCanvasCustomBrushPrivate::CommonUniforms "
        "*QCPainterRhiRenderer::customUniformPtr(int i) const': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: member access into incomplete type "
        "'QCRHIContext'.")

  @staticmethod
  def destroy(*__, **_) -> Never:
    """
    Qt's 'void QCPainterRhiRenderer::destroy()': leans on
    'QCPainterRhiRenderer::renderDelete()', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.destroy' has no cute function yet. Qt's "
        "'void QCPainterRhiRenderer::destroy()': leans on "
        "'QCPainterRhiRenderer::renderDelete()', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def destroyCanvas(*__, **_) -> Never:
    """
    Qt's 'void QCPainterRhiRenderer::destroyCanvas(QCanvasOffscreenCanvas
    &canvas)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: incomplete type
    'QCanvasOffscreenCanvasPrivate' named in nested name specifier.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.destroyCanvas' has no cute function yet. "
        "Qt's 'void "
        "QCPainterRhiRenderer::destroyCanvas(QCanvasOffscreenCanvas "
        "&canvas)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: incomplete type "
        "'QCanvasOffscreenCanvasPrivate' named in nested name specifier.")

  @staticmethod
  def endPrepare(*__, **_) -> Never:
    """
    Qt's 'void QCPainterRhiRenderer::endPrepare()': Qt's library has no name
    for it, and its code in Qt's source does not compile apart from its file:
    unknown type name 'QCRhiCachedPathFillData'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.endPrepare' has no cute function yet. Qt's "
        "'void QCPainterRhiRenderer::endPrepare()': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: unknown type name 'QCRhiCachedPathFillData'.")

  @staticmethod
  def endPrepareAndPaint(*__, **_) -> Never:
    """
    Qt's 'void QCPainterRhiRenderer::endPrepareAndPaint()': leans on
    'QCPainterRhiRenderer::endPrepare()', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.endPrepareAndPaint' has no cute function "
        "yet. Qt's 'void QCPainterRhiRenderer::endPrepareAndPaint()': leans "
        "on 'QCPainterRhiRenderer::endPrepare()', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def findTexture(*__, **_) -> Never:
    """
    - Qt's 'QCRHITexture *QCPainterRhiRenderer::findTexture(QRhiTexture
      *texture) const': Qt's library has no name for it, and its code in Qt's
      source does not compile apart from its file: member access into
      incomplete type 'QCRHIContext'.
    - Qt's 'QCRHITexture *QCPainterRhiRenderer::findTexture(int id) const':
      Qt's library has no name for it, and its code in Qt's source does not
      compile apart from its file: member access into incomplete type
      'QCRHIContext'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.findTexture' has no cute function yet. Qt's "
        "'QCRHITexture *QCPainterRhiRenderer::findTexture(QRhiTexture "
        "*texture) const': Qt's library has no name for it, and its code in "
        "Qt's source does not compile apart from its file: member access "
        "into incomplete type 'QCRHIContext'. Qt's 'QCRHITexture "
        "*QCPainterRhiRenderer::findTexture(int id) const': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: member access into incomplete type "
        "'QCRHIContext'.")

  @staticmethod
  def flags(*__, **_) -> Never:
    """
    Qt's 'RenderFlags QCPainterRhiRenderer::flags() const': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: member access into incomplete type 'QCRHIContext'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.flags' has no cute function yet. Qt's "
        "'RenderFlags QCPainterRhiRenderer::flags() const': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: member access into incomplete type "
        "'QCRHIContext'.")

  @staticmethod
  def flagsCacheProps(*__, **_) -> Never:
    """
    Qt's 'int QCPainterRhiRenderer::flagsCacheProps() const': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: member access into incomplete type 'QCRHIContext'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.flagsCacheProps' has no cute function yet. "
        "Qt's 'int QCPainterRhiRenderer::flagsCacheProps() const': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: member access into incomplete type "
        "'QCRHIContext'.")

  @staticmethod
  def grabCanvas(*__, **_) -> Never:
    """
    Qt's 'void QCPainterRhiRenderer::grabCanvas(const QCanvasOffscreenCanvas
    &canvas, const QObject *context, QtPrivate::SlotObjUniquePtr callback,
    QRhiCommandBuffer *maybeCb)': the compiler refuses its ritual as it would
    be written here: call to deleted constructor of
    'QtPrivate::SlotObjUniquePtr' (aka 'std::unique_ptr<QSlotObjectBase,
    QSlotObjectBase::Deleter>').
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.grabCanvas' has no cute function yet. Qt's "
        "'void QCPainterRhiRenderer::grabCanvas(const "
        "QCanvasOffscreenCanvas &canvas, const QObject *context, "
        "QtPrivate::SlotObjUniquePtr callback, QRhiCommandBuffer "
        "*maybeCb)': the compiler refuses its ritual as it would be written "
        "here: call to deleted constructor of 'QtPrivate::SlotObjUniquePtr' "
        "(aka 'std::unique_ptr<QSlotObjectBase, QSlotObjectBase::Deleter>')."
    )

  @staticmethod
  def hasDrawCalls(*__, **_) -> Never:
    """
    Qt's 'bool QCPainterRhiRenderer::hasDrawCalls() const': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: member access into incomplete type 'QCRHIContext'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.hasDrawCalls' has no cute function yet. Qt's "
        "'bool QCPainterRhiRenderer::hasDrawCalls() const': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: member access into incomplete type "
        "'QCRHIContext'.")

  @staticmethod
  def isOffscreenCanvasYUp(*__, **_) -> Never:
    """
    Qt's 'bool QCPainterRhiRenderer::isOffscreenCanvasYUp() const': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: member access into incomplete type 'QCRHIContext'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.isOffscreenCanvasYUp' has no cute function "
        "yet. Qt's 'bool QCPainterRhiRenderer::isOffscreenCanvasYUp() "
        "const': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: member access into "
        "incomplete type 'QCRHIContext'.")

  @staticmethod
  def isPathCachedForFill(*__, **_) -> Never:
    """
    Qt's 'bool QCPainterRhiRenderer::isPathCachedForFill(QCanvasPath *path,
    int pathGroup, const QCState &state)': Qt's library has no name for it,
    and its code in Qt's source does not compile apart from its file:
    incomplete type 'QCanvasPathPrivate' named in nested name specifier.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.isPathCachedForFill' has no cute function "
        "yet. Qt's 'bool "
        "QCPainterRhiRenderer::isPathCachedForFill(QCanvasPath *path, int "
        "pathGroup, const QCState &state)': Qt's library has no name for "
        "it, and its code in Qt's source does not compile apart from its "
        "file: incomplete type 'QCanvasPathPrivate' named in nested name "
        "specifier.")

  @staticmethod
  def isPathCachedForStroke(*__, **_) -> Never:
    """
    Qt's 'bool QCPainterRhiRenderer::isPathCachedForStroke(QCanvasPath *path,
    int pathGroup, const QCState &state)': Qt's library has no name for it,
    and its code in Qt's source does not compile apart from its file:
    incomplete type 'QCanvasPathPrivate' named in nested name specifier.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.isPathCachedForStroke' has no cute function "
        "yet. Qt's 'bool "
        "QCPainterRhiRenderer::isPathCachedForStroke(QCanvasPath *path, int "
        "pathGroup, const QCState &state)': Qt's library has no name for "
        "it, and its code in Qt's source does not compile apart from its "
        "file: incomplete type 'QCanvasPathPrivate' named in nested name "
        "specifier.")

  @staticmethod
  def isYUpInNDC(*__, **_) -> Never:
    """
    Qt's 'bool QCPainterRhiRenderer::isYUpInNDC() const': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: member access into incomplete type 'QCRHIContext'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.isYUpInNDC' has no cute function yet. Qt's "
        "'bool QCPainterRhiRenderer::isYUpInNDC() const': Qt's library has "
        "no name for it, and its code in Qt's source does not compile apart "
        "from its file: member access into incomplete type 'QCRHIContext'.")

  @staticmethod
  def pipeline(*__, **_) -> Never:
    """
    Qt's 'QRhiGraphicsPipeline *QCPainterRhiRenderer::pipeline(const
    QCRHIPipelineStateKey &key, QRhiRenderPassDescriptor *rpDesc,
    QRhiShaderResourceBindings *srb)': Qt's library has no name for it, and
    its code in Qt's source does not compile apart from its file: static
    assertion failed due to requirement
    'QtPrivate::type_dependent_false<QCRHIPipelineStateKey>()': The key type
    must have a qHash overload or a std::hash specialization.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.pipeline' has no cute function yet. Qt's "
        "'QRhiGraphicsPipeline *QCPainterRhiRenderer::pipeline(const "
        "QCRHIPipelineStateKey &key, QRhiRenderPassDescriptor *rpDesc, "
        "QRhiShaderResourceBindings *srb)': Qt's library has no name for "
        "it, and its code in Qt's source does not compile apart from its "
        "file: static assertion failed due to requirement "
        "'QtPrivate::type_dependent_false<QCRHIPipelineStateKey>()': The "
        "key type must have a qHash overload or a std::hash specialization.")

  @staticmethod
  def populateColorFont(*__, **_) -> Never:
    """
    Qt's 'int
    QCPainterRhiRenderer::populateColorFont(QCRhiDistanceFieldGlyphCache::
    VertexList &vertices, QCRhiDistanceFieldGlyphCache::IndexList &indices)':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: member access into incomplete type
    'QCRHIContext'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.populateColorFont' has no cute function yet. "
        "Qt's 'int "
        "QCPainterRhiRenderer::populateColorFont(QCRhiDistanceFieldGlyphCach"
        "e::VertexList &vertices, QCRhiDistanceFieldGlyphCache::IndexList "
        "&indices)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: member access into "
        "incomplete type 'QCRHIContext'.")

  @staticmethod
  def populateFont(*__, **_) -> Never:
    """
    Qt's 'int QCPainterRhiRenderer::populateFont(const QFont &font, const
    QRectF &rect, const QString &text,
    QCRhiDistanceFieldGlyphCache::VertexList &vertices,
    QCRhiDistanceFieldGlyphCache::IndexList &indices)': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: member access into incomplete type 'QCRHIContext'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.populateFont' has no cute function yet. Qt's "
        "'int QCPainterRhiRenderer::populateFont(const QFont &font, const "
        "QRectF &rect, const QString &text, "
        "QCRhiDistanceFieldGlyphCache::VertexList &vertices, "
        "QCRhiDistanceFieldGlyphCache::IndexList &indices)': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: member access into incomplete type "
        "'QCRHIContext'.")

  @staticmethod
  def populateFontFromShapedText(*__, **_) -> Never:
    """
    - Qt's 'int QCPainterRhiRenderer::populateFontFromShapedText(QFontEngine
      *fontEngine, const quint32 *glyphIndexes, const QList<QFixedPoint>
      &glyphPositions, QCRhiDistanceFieldGlyphCache::VertexList &vertices,
      QCRhiDistanceFieldGlyphCache::IndexList &indices)': cannot be called
      and cannot be called through the meta-object and cannot be copied: no
      header file has its code, Qt's source does not mark it or its class for
      use from outside Qt or writes it 'inline' or nowhere, and it is no
      signal, slot or invokable function giving back nothing, of a class
      built on QObject, and Qt's source has no code for it that could be told
      from the rest.
    - Qt's 'int QCPainterRhiRenderer::populateFontFromShapedText(QFontEngine
      *fontEngine, const quint32 *glyphIndexes, const QFixedPoint
      *glyphPositions, int glyphCount,
      QCRhiDistanceFieldGlyphCache::VertexList &vertices,
      QCRhiDistanceFieldGlyphCache::IndexList &indices)': Qt's library has no
      name for it, and its code in Qt's source does not compile apart from
      its file: member access into incomplete type 'QCRHIContext'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.populateFontFromShapedText' has no cute "
        "function yet. Qt's 'int "
        "QCPainterRhiRenderer::populateFontFromShapedText(QFontEngine "
        "*fontEngine, const quint32 *glyphIndexes, const QList<QFixedPoint> "
        "&glyphPositions, QCRhiDistanceFieldGlyphCache::VertexList "
        "&vertices, QCRhiDistanceFieldGlyphCache::IndexList &indices)': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest. "
        "Qt's 'int "
        "QCPainterRhiRenderer::populateFontFromShapedText(QFontEngine "
        "*fontEngine, const quint32 *glyphIndexes, const QFixedPoint "
        "*glyphPositions, int glyphCount, "
        "QCRhiDistanceFieldGlyphCache::VertexList &vertices, "
        "QCRhiDistanceFieldGlyphCache::IndexList &indices)': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: member access into incomplete type "
        "'QCRHIContext'.")

  @staticmethod
  def prepareCustomPaint(*__, **_) -> Never:
    """
    Qt's 'void
    QCPainterRhiRenderer::prepareCustomPaint(QCanvasCustomBrushPrivate::
    CommonUniforms *frag, const QCPaint &paint, QCanvasCustomBrushPrivate
    *privBrush, const QCState &state, float width, float aa, float strokeThr,
    float fontAlphaMin, float fontAlphaMax)': Qt's library has no name for
    it, and its code in Qt's source does not compile apart from its file:
    member access into incomplete type 'QCRHIContext'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.prepareCustomPaint' has no cute function "
        "yet. Qt's 'void "
        "QCPainterRhiRenderer::prepareCustomPaint(QCanvasCustomBrushPrivate:"
        ":CommonUniforms *frag, const QCPaint &paint, "
        "QCanvasCustomBrushPrivate *privBrush, const QCState &state, float "
        "width, float aa, float strokeThr, float fontAlphaMin, float "
        "fontAlphaMax)': Qt's library has no name for it, and its code in "
        "Qt's source does not compile apart from its file: member access "
        "into incomplete type 'QCRHIContext'.")

  @staticmethod
  def preparePaint(*__, **_) -> Never:
    """
    Qt's 'void QCPainterRhiRenderer::preparePaint(QCRHICommonUniforms *frag,
    const QCPaint &paint, const QCState &state, float width, float aa, float
    strokeThr, float fontAlphaMin, float fontAlphaMax)': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: member access into incomplete type 'QCRHIContext'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.preparePaint' has no cute function yet. Qt's "
        "'void QCPainterRhiRenderer::preparePaint(QCRHICommonUniforms "
        "*frag, const QCPaint &paint, const QCState &state, float width, "
        "float aa, float strokeThr, float fontAlphaMin, float "
        "fontAlphaMax)': Qt's library has no name for it, and its code in "
        "Qt's source does not compile apart from its file: member access "
        "into incomplete type 'QCRHIContext'.")

  @staticmethod
  def recordCanvasRenderPass(*__, **_) -> Never:
    """
    Qt's 'void QCPainterRhiRenderer::recordCanvasRenderPass(QRhiCommandBuffer
    *cb, const QCanvasOffscreenCanvas &canvas)': leans on
    'QCPainterRhiRenderer::canvasRenderTarget(QCanvasOffscreenCanvas
    const&)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.recordCanvasRenderPass' has no cute function "
        "yet. Qt's 'void "
        "QCPainterRhiRenderer::recordCanvasRenderPass(QRhiCommandBuffer "
        "*cb, const QCanvasOffscreenCanvas &canvas)': leans on "
        "'QCPainterRhiRenderer::canvasRenderTarget(QCanvasOffscreenCanvas "
        "const&)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def recordRenderPass(*__, **_) -> Never:
    """
    Qt's 'void QCPainterRhiRenderer::recordRenderPass(QRhiCommandBuffer *cb,
    QRhiRenderTarget *rt, QColor clearColor)': leans on
    'QCPainterRhiRenderer::render()', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.recordRenderPass' has no cute function yet. "
        "Qt's 'void "
        "QCPainterRhiRenderer::recordRenderPass(QRhiCommandBuffer *cb, "
        "QRhiRenderTarget *rt, QColor clearColor)': leans on "
        "'QCPainterRhiRenderer::render()', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def removePathGroup(*__, **_) -> Never:
    """
    Qt's 'void QCPainterRhiRenderer::removePathGroup(int pathGroup)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: member access into incomplete type 'QCRHIContext'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.removePathGroup' has no cute function yet. "
        "Qt's 'void QCPainterRhiRenderer::removePathGroup(int pathGroup)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: member access into incomplete "
        "type 'QCRHIContext'.")

  @staticmethod
  def render(*__, **_) -> Never:
    """
    Qt's 'void QCPainterRhiRenderer::render()': Qt's library has no name for
    it, and its code in Qt's source does not compile apart from its file:
    unknown type name 'QCRhiCachedPathGroup'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.render' has no cute function yet. Qt's 'void "
        "QCPainterRhiRenderer::render()': Qt's library has no name for it, "
        "and its code in Qt's source does not compile apart from its file: "
        "unknown type name 'QCRhiCachedPathGroup'.")

  @staticmethod
  def renderCreate(*__, **_) -> Never:
    """
    Qt's 'bool QCPainterRhiRenderer::renderCreate()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: member access into incomplete type 'QCRHIContext'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.renderCreate' has no cute function yet. Qt's "
        "'bool QCPainterRhiRenderer::renderCreate()': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: member access into incomplete type 'QCRHIContext'.")

  @staticmethod
  def renderCreateNativeTexture(*__, **_) -> Never:
    """
    Qt's 'QCRHITexture
    *QCPainterRhiRenderer::renderCreateNativeTexture(QRhiTexture *texture,
    QCanvasPainter::ImageFlags flags)': Qt's library has no name for it, and
    its code in Qt's source does not compile apart from its file: member
    access into incomplete type 'QCRHIContext'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.renderCreateNativeTexture' has no cute "
        "function yet. Qt's 'QCRHITexture "
        "*QCPainterRhiRenderer::renderCreateNativeTexture(QRhiTexture "
        "*texture, QCanvasPainter::ImageFlags flags)': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: member access into incomplete type 'QCRHIContext'.")

  @staticmethod
  def renderCreateTexture(*__, **_) -> Never:
    """
    Qt's 'int QCPainterRhiRenderer::renderCreateTexture(QCTextureFormat type,
    int w, int h, QCanvasPainter::ImageFlags imageFlags, const uchar *data)':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: member access into incomplete type
    'QCRHIContext'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.renderCreateTexture' has no cute function "
        "yet. Qt's 'int "
        "QCPainterRhiRenderer::renderCreateTexture(QCTextureFormat type, "
        "int w, int h, QCanvasPainter::ImageFlags imageFlags, const uchar "
        "*data)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: member access into "
        "incomplete type 'QCRHIContext'.")

  @staticmethod
  def renderDelete(*__, **_) -> Never:
    """
    Qt's 'void QCPainterRhiRenderer::renderDelete()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: member access into incomplete type 'QCRHIContext'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.renderDelete' has no cute function yet. Qt's "
        "'void QCPainterRhiRenderer::renderDelete()': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: member access into incomplete type 'QCRHIContext'.")

  @staticmethod
  def renderDeleteTexture(*__, **_) -> Never:
    """
    Qt's 'bool QCPainterRhiRenderer::renderDeleteTexture(int image)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: static assertion failed due to requirement
    'QtPrivate::type_dependent_false<QCRHISrbKey>()': The key type must have
    a qHash overload or a std::hash specialization.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.renderDeleteTexture' has no cute function "
        "yet. Qt's 'bool QCPainterRhiRenderer::renderDeleteTexture(int "
        "image)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: static assertion "
        "failed due to requirement "
        "'QtPrivate::type_dependent_false<QCRHISrbKey>()': The key type "
        "must have a qHash overload or a std::hash specialization.")

  @staticmethod
  def renderFill(*__, **_) -> Never:
    """
    Qt's 'void QCPainterRhiRenderer::renderFill(const QCPaint &paint, const
    QCState &state, const QRectF &bounds,
    std::optional<QCRhiUncachedPathDrawArgs> uncachedPathInfo,
    std::optional<QCRhiCachedPathDrawArgs> cachedPathInfo,
    QCanvasPainter::FillRule fillRule)': Qt's library has no name for it, and
    its code in Qt's source does not compile apart from its file: unknown
    type name 'QCRhiCachedPath'; did you mean 'QCCachedPath'?.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.renderFill' has no cute function yet. Qt's "
        "'void QCPainterRhiRenderer::renderFill(const QCPaint &paint, const "
        "QCState &state, const QRectF &bounds, "
        "std::optional<QCRhiUncachedPathDrawArgs> uncachedPathInfo, "
        "std::optional<QCRhiCachedPathDrawArgs> cachedPathInfo, "
        "QCanvasPainter::FillRule fillRule)': Qt's library has no name for "
        "it, and its code in Qt's source does not compile apart from its "
        "file: unknown type name 'QCRhiCachedPath'; did you mean "
        "'QCCachedPath'?.")

  @staticmethod
  def renderStencil(*__, **_) -> Never:
    """
    - Qt's 'void QCPainterRhiRenderer::renderStencil(const QCState &state,
      const QList<QRectF> &rects)': Qt's library has no name for it, and its
      code in Qt's source does not compile apart from its file: member access
      into incomplete type 'QCRHIContext'.
    - Qt's 'void QCPainterRhiRenderer::renderStencil(const QCState &state,
      const QVectorPath &clipPath)': Qt's library has no name for it, and its
      code in Qt's source does not compile apart from its file: member access
      into incomplete type 'QCRHIContext'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.renderStencil' has no cute function yet. "
        "Qt's 'void QCPainterRhiRenderer::renderStencil(const QCState "
        "&state, const QList<QRectF> &rects)': Qt's library has no name for "
        "it, and its code in Qt's source does not compile apart from its "
        "file: member access into incomplete type 'QCRHIContext'. Qt's "
        "'void QCPainterRhiRenderer::renderStencil(const QCState &state, "
        "const QVectorPath &clipPath)': Qt's library has no name for it, "
        "and its code in Qt's source does not compile apart from its file: "
        "member access into incomplete type 'QCRHIContext'.")

  @staticmethod
  def renderStroke(*__, **_) -> Never:
    """
    Qt's 'void QCPainterRhiRenderer::renderStroke(const QCPaint &paint, const
    QCState &state, float strokeWidth,
    std::optional<QCRhiUncachedPathDrawArgs> uncachedPathInfo,
    std::optional<QCRhiCachedPathDrawArgs> cachedPathInfo)': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: unknown type name 'QCRhiCachedPath'; did you mean
    'QCCachedPath'?.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.renderStroke' has no cute function yet. Qt's "
        "'void QCPainterRhiRenderer::renderStroke(const QCPaint &paint, "
        "const QCState &state, float strokeWidth, "
        "std::optional<QCRhiUncachedPathDrawArgs> uncachedPathInfo, "
        "std::optional<QCRhiCachedPathDrawArgs> cachedPathInfo)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: unknown type name 'QCRhiCachedPath'; "
        "did you mean 'QCCachedPath'?.")

  @staticmethod
  def renderTextFill(*__, **_) -> Never:
    """
    Qt's 'void QCPainterRhiRenderer::renderTextFill(const QCPaint &paint,
    const QCState &state, const QCRhiDistanceFieldGlyphCache::VertexList
    &verts, const QCRhiDistanceFieldGlyphCache::IndexList &indices, bool
    colorGlyphs)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: member access into
    incomplete type 'QCRHIContext'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.renderTextFill' has no cute function yet. "
        "Qt's 'void QCPainterRhiRenderer::renderTextFill(const QCPaint "
        "&paint, const QCState &state, const "
        "QCRhiDistanceFieldGlyphCache::VertexList &verts, const "
        "QCRhiDistanceFieldGlyphCache::IndexList &indices, bool "
        "colorGlyphs)': Qt's library has no name for it, and its code in "
        "Qt's source does not compile apart from its file: member access "
        "into incomplete type 'QCRHIContext'.")

  @staticmethod
  def renderTextFillCustom(*__, **_) -> Never:
    """
    Qt's 'void QCPainterRhiRenderer::renderTextFillCustom(const QCPaint
    &paint, const QCState &state, QCanvasCustomBrushPrivate *privBrush, const
    QCRhiDistanceFieldGlyphCache::VertexList &verts, const
    QCRhiDistanceFieldGlyphCache::IndexList &indices)': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: member access into incomplete type 'QCRHIContext'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.renderTextFillCustom' has no cute function "
        "yet. Qt's 'void QCPainterRhiRenderer::renderTextFillCustom(const "
        "QCPaint &paint, const QCState &state, QCanvasCustomBrushPrivate "
        "*privBrush, const QCRhiDistanceFieldGlyphCache::VertexList &verts, "
        "const QCRhiDistanceFieldGlyphCache::IndexList &indices)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: member access into incomplete type "
        "'QCRHIContext'.")

  @staticmethod
  def renderUpdateNativeTexture(*__, **_) -> Never:
    """
    Qt's 'QCRHITexture
    *QCPainterRhiRenderer::renderUpdateNativeTexture(QRhiTexture *oldTexture,
    QRhiTexture *texture)': Qt's library has no name for it, and its code in
    Qt's source does not compile apart from its file: static assertion failed
    due to requirement 'QtPrivate::type_dependent_false<QCRHISrbKey>()': The
    key type must have a qHash overload or a std::hash specialization.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.renderUpdateNativeTexture' has no cute "
        "function yet. Qt's 'QCRHITexture "
        "*QCPainterRhiRenderer::renderUpdateNativeTexture(QRhiTexture "
        "*oldTexture, QRhiTexture *texture)': Qt's library has no name for "
        "it, and its code in Qt's source does not compile apart from its "
        "file: static assertion failed due to requirement "
        "'QtPrivate::type_dependent_false<QCRHISrbKey>()': The key type "
        "must have a qHash overload or a std::hash specialization.")

  @staticmethod
  def renderUpdateTexture(*__, **_) -> Never:
    """
    Qt's 'bool QCPainterRhiRenderer::renderUpdateTexture(int image, int x,
    int y, int w, int h, const uchar *data)': leans on
    'QCPainterRhiRenderer::resourceUpdateBatch()', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.renderUpdateTexture' has no cute function "
        "yet. Qt's 'bool QCPainterRhiRenderer::renderUpdateTexture(int "
        "image, int x, int y, int w, int h, const uchar *data)': leans on "
        "'QCPainterRhiRenderer::resourceUpdateBatch()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def resetForNewFrame(*__, **_) -> Never:
    """
    Qt's 'void QCPainterRhiRenderer::resetForNewFrame()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: member access into incomplete type 'QCRHIContext'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.resetForNewFrame' has no cute function yet. "
        "Qt's 'void QCPainterRhiRenderer::resetForNewFrame()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: member access into incomplete type "
        "'QCRHIContext'.")

  @staticmethod
  def resetForPass(*__, **_) -> Never:
    """
    Qt's 'void QCPainterRhiRenderer::resetForPass()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: member access into incomplete type 'QCRHIContext'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.resetForPass' has no cute function yet. Qt's "
        "'void QCPainterRhiRenderer::resetForPass()': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: member access into incomplete type 'QCRHIContext'.")

  @staticmethod
  def resourceUpdateBatch(*__, **_) -> Never:
    """
    Qt's 'QRhiResourceUpdateBatch
    *QCPainterRhiRenderer::resourceUpdateBatch()': Qt's library has no name
    for it, and its code in Qt's source does not compile apart from its file:
    member access into incomplete type 'QCRHIContext'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.resourceUpdateBatch' has no cute function "
        "yet. Qt's 'QRhiResourceUpdateBatch "
        "*QCPainterRhiRenderer::resourceUpdateBatch()': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: member access into incomplete type 'QCRHIContext'.")

  @staticmethod
  def sampler(*__, **_) -> Never:
    """
    Qt's 'QRhiSampler *QCPainterRhiRenderer::sampler(const QCRHISamplerDesc
    &samplerDescription)': Qt's library has no name for it, and its code in
    Qt's source does not compile apart from its file: invalid operands to
    binary expression ('const QCRHISamplerDesc' and 'const
    QCRHISamplerDesc').
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.sampler' has no cute function yet. Qt's "
        "'QRhiSampler *QCPainterRhiRenderer::sampler(const QCRHISamplerDesc "
        "&samplerDescription)': Qt's library has no name for it, and its "
        "code in Qt's source does not compile apart from its file: invalid "
        "operands to binary expression ('const QCRHISamplerDesc' and 'const "
        "QCRHISamplerDesc').")

  @staticmethod
  def setFlag(*__, **_) -> Never:
    """
    Qt's 'void QCPainterRhiRenderer::setFlag(RenderFlags flag, bool enable)':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: member access into incomplete type
    'QCRHIContext'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.setFlag' has no cute function yet. Qt's "
        "'void QCPainterRhiRenderer::setFlag(RenderFlags flag, bool "
        "enable)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: member access into "
        "incomplete type 'QCRHIContext'.")

  @staticmethod
  def setViewport(*__, **_) -> Never:
    """
    Qt's 'void QCPainterRhiRenderer::setViewport(float x, float y, float
    width, float height)': Qt's library has no name for it, and its code in
    Qt's source does not compile apart from its file: member access into
    incomplete type 'QCRHIContext'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.setViewport' has no cute function yet. Qt's "
        "'void QCPainterRhiRenderer::setViewport(float x, float y, float "
        "width, float height)': Qt's library has no name for it, and its "
        "code in Qt's source does not compile apart from its file: member "
        "access into incomplete type 'QCRHIContext'.")

  @staticmethod
  def syncDebugCounters(*__, **_) -> Never:
    """
    Qt's 'void QCPainterRhiRenderer::syncDebugCounters()': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: member access into incomplete type 'QCRHIContext'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.syncDebugCounters' has no cute function yet. "
        "Qt's 'void QCPainterRhiRenderer::syncDebugCounters()': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: member access into incomplete type "
        "'QCRHIContext'.")

  @staticmethod
  def testFlag(*__, **_) -> Never:
    """
    Qt's 'bool QCPainterRhiRenderer::testFlag(RenderFlag flag) const': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: member access into incomplete type 'QCRHIContext'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.testFlag' has no cute function yet. Qt's "
        "'bool QCPainterRhiRenderer::testFlag(RenderFlag flag) const': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: member access into incomplete type "
        "'QCRHIContext'.")

  @staticmethod
  def transferFillGeom(*__, **_) -> Never:
    """
    - Qt's 'int QCPainterRhiRenderer::transferFillGeom(QCRHICall *call, int
      vertexCount, const QList<QCVertex> &vertices, int pathCount, const
      QCPath *pathInfos)': cannot be called and cannot be called through the
      meta-object and cannot be copied: no header file has its code, Qt's
      source does not mark it or its class for use from outside Qt or writes
      it 'inline' or nowhere, and it is no signal, slot or invokable function
      giving back nothing, of a class built on QObject, and Qt's source has
      no code for it that could be told from the rest.
    - Qt's 'int QCPainterRhiRenderer::transferFillGeom(QCRHICall *call, int
      vertexCount, const QCVertex *vertices, int indexCount, int pathCount,
      const QCPath *pathInfos)': Qt's library has no name for it, and its
      code in Qt's source does not compile apart from its file: member access
      into incomplete type 'QCRHIContext'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.transferFillGeom' has no cute function yet. "
        "Qt's 'int QCPainterRhiRenderer::transferFillGeom(QCRHICall *call, "
        "int vertexCount, const QList<QCVertex> &vertices, int pathCount, "
        "const QCPath *pathInfos)': cannot be called and cannot be called "
        "through the meta-object and cannot be copied: no header file has "
        "its code, Qt's source does not mark it or its class for use from "
        "outside Qt or writes it 'inline' or nowhere, and it is no signal, "
        "slot or invokable function giving back nothing, of a class built "
        "on QObject, and Qt's source has no code for it that could be told "
        "from the rest. Qt's 'int "
        "QCPainterRhiRenderer::transferFillGeom(QCRHICall *call, int "
        "vertexCount, const QCVertex *vertices, int indexCount, int "
        "pathCount, const QCPath *pathInfos)': Qt's library has no name for "
        "it, and its code in Qt's source does not compile apart from its "
        "file: member access into incomplete type 'QCRHIContext'.")

  @staticmethod
  def transferPathsFromCachedPathGroup(*__, **_) -> Never:
    """
    Qt's 'void
    QCPainterRhiRenderer::transferPathsFromCachedPathGroup(QCRHICall *call,
    int pathCount, const QCRHIPath *paths)': Qt's library has no name for it,
    and its code in Qt's source does not compile apart from its file: member
    access into incomplete type 'QCRHIContext'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.transferPathsFromCachedPathGroup' has no "
        "cute function yet. Qt's 'void "
        "QCPainterRhiRenderer::transferPathsFromCachedPathGroup(QCRHICall "
        "*call, int pathCount, const QCRHIPath *paths)': Qt's library has "
        "no name for it, and its code in Qt's source does not compile apart "
        "from its file: member access into incomplete type 'QCRHIContext'.")

  @staticmethod
  def transferStrokeGeom(*__, **_) -> Never:
    """
    - Qt's 'void QCPainterRhiRenderer::transferStrokeGeom(QCRHICall *call,
      int vertexCount, const QList<QCVertex> &vertices, const QCPath
      *pathInfos)': cannot be called and cannot be called through the
      meta-object and cannot be copied: no header file has its code, Qt's
      source does not mark it or its class for use from outside Qt or writes
      it 'inline' or nowhere, and it is no signal, slot or invokable function
      giving back nothing, of a class built on QObject, and Qt's source has
      no code for it that could be told from the rest.
    - Qt's 'void QCPainterRhiRenderer::transferStrokeGeom(QCRHICall *call,
      int vertexCount, const QCVertex *vertices, int pathCount, const QCPath
      *pathInfos)': Qt's library has no name for it, and its code in Qt's
      source does not compile apart from its file: member access into
      incomplete type 'QCRHIContext'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.transferStrokeGeom' has no cute function "
        "yet. Qt's 'void QCPainterRhiRenderer::transferStrokeGeom(QCRHICall "
        "*call, int vertexCount, const QList<QCVertex> &vertices, const "
        "QCPath *pathInfos)': cannot be called and cannot be called through "
        "the meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest. Qt's 'void "
        "QCPainterRhiRenderer::transferStrokeGeom(QCRHICall *call, int "
        "vertexCount, const QCVertex *vertices, int pathCount, const QCPath "
        "*pathInfos)': Qt's library has no name for it, and its code in "
        "Qt's source does not compile apart from its file: member access "
        "into incomplete type 'QCRHIContext'.")

  @staticmethod
  def uniformPtr(*__, **_) -> Never:
    """
    Qt's 'QCRHICommonUniforms *QCPainterRhiRenderer::uniformPtr(int i)
    const': Qt's library has no name for it, and its code in Qt's source does
    not compile apart from its file: member access into incomplete type
    'QCRHIContext'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.uniformPtr' has no cute function yet. Qt's "
        "'QCRHICommonUniforms *QCPainterRhiRenderer::uniformPtr(int i) "
        "const': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: member access into "
        "incomplete type 'QCRHIContext'.")

  @staticmethod
  def updateVertUniforms(*__, **_) -> Never:
    """
    Qt's 'void QCPainterRhiRenderer::updateVertUniforms(QCRHICall *call,
    const QTransform &transform)': Qt's library has no name for it, and its
    code in Qt's source does not compile apart from its file: member access
    into incomplete type 'QCRHIContext'.
    """
    raise NotImplementedError(
        "'QCPainterRhiRenderer.updateVertUniforms' has no cute function "
        "yet. Qt's 'void QCPainterRhiRenderer::updateVertUniforms(QCRHICall "
        "*call, const QTransform &transform)': Qt's library has no name for "
        "it, and its code in Qt's source does not compile apart from its "
        "file: member access into incomplete type 'QCRHIContext'.")
