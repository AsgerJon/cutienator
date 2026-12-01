"""
QVideoWindowPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qvideowindow_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QVideoWindowPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..QtCore import Qt
from ..QtGui import QRhi

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QSize
  from ..QtGui import QRhiGraphicsPipeline, QRhiResourceUpdateBatch
  from ..QtGui import QRhiShaderResourceBindings
  from . import QVideoFrameFormat
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhiGraphicsPipeline = WAIT['QRhiGraphicsPipeline']
  QRhiResourceUpdateBatch = WAIT['QRhiResourceUpdateBatch']
  QRhiShaderResourceBindings = WAIT['QRhiShaderResourceBindings']
  QSize = WAIT['QSize']
  QVideoFrameFormat = WAIT['QVideoFrameFormat']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QVideoWindowPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QVideoWindowPrivate: a plain Python object standing
  in front of one C++ QVideoWindowPrivate.

  What exists
  -----------

  Every function of Qt's QVideoWindowPrivate that has a ritual and that
  Python can call so far, 10 names in all: 'canRender', 'rhi', 'init',
  'render', 'initRhi', 'resizeSwapChain', 'releaseSwapChain',
  'updateTextures', 'updateSubtitle', 'setupGraphicsPipeline'. None can be
  made from Python: one comes out of a function of another class that gives
  one back. The data members of Qt's QVideoWindowPrivate that Python can read
  are attributes, 12 in all: 'q', 'aspectRatioMode', 'backingStore',
  'm_vertexBufReady', 'm_graphicsApi', 'initialized', 'isExposed',
  'm_useRhi', 'm_hasSwapChain', 'm_subtitleDirty', 'm_hasSubtitle', 'format';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QVideoWindowPrivate::~QVideoWindowPrivate()': the destructor:
    Python never removes a C++ QVideoWindowPrivate.

  What has no ritual
  ------------------

  1 of the 12 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QVideoWindowPrivate is created at the first use, not by
    'QVideoWindowPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QVideoWindowPrivate.
  - Each name of Qt's QVideoWindowPrivate that has no cute function yet,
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
  __qt_class__ = 'QVideoWindowPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QVideoWindowPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  q = Field()
  aspectRatioMode = Field()
  backingStore = Field()
  m_vertexBufReady = Field()
  m_graphicsApi = Field()
  initialized = Field()
  isExposed = Field()
  m_useRhi = Field()
  m_hasSwapChain = Field()
  m_subtitleDirty = Field()
  m_hasSubtitle = Field()
  format = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q.GET
  def _getQ(self) -> Optional[QVideoWindow]:
    """
    Reads Qt's data member 'QVideoWindow * QVideoWindowPrivate::q'.
    """
    #  reads the data member QVideoWindow * QVideoWindowPrivate::q
    address = self.uglySide.call('ritual_get_19QVideoWindowPrivate1q')
    from . import QVideoWindow
    return QVideoWindow._cuteAt(address)

  @aspectRatioMode.GET
  def _getAspectRatioMode(self) -> Qt.AspectRatioMode:
    """
    Reads Qt's data member 'Qt::AspectRatioMode
    QVideoWindowPrivate::aspectRatioMode'.
    """
    #  reads the data member Qt::AspectRatioMode
    #      QVideoWindowPrivate::aspectRatioMode
    return Qt.AspectRatioMode(self.uglySide.call(
        'ritual_get_19QVideoWindowPrivate15aspectRatioMode',
    ))

  @backingStore.GET
  def _getBackingStore(self) -> Optional[QBackingStore]:
    """
    Reads Qt's data member 'QBackingStore *
    QVideoWindowPrivate::backingStore'.
    """
    #  reads the data member QBackingStore *
    #      QVideoWindowPrivate::backingStore
    address = self.uglySide.call(
        'ritual_get_19QVideoWindowPrivate12backingStore',
    )
    from ..QtGui import QBackingStore
    return QBackingStore._cuteAt(address)

  @m_vertexBufReady.GET
  def _getM_vertexBufReady(self) -> bool:
    """
    Reads Qt's data member 'bool QVideoWindowPrivate::m_vertexBufReady'.
    """
    #  reads the data member bool QVideoWindowPrivate::m_vertexBufReady
    return self.uglySide.call(
        'ritual_get_19QVideoWindowPrivate16m_vertexBufReady',
    )

  @m_graphicsApi.GET
  def _getM_graphicsApi(self) -> QRhi.Implementation:
    """
    Reads Qt's data member 'QRhi::Implementation
    QVideoWindowPrivate::m_graphicsApi'.
    """
    #  reads the data member QRhi::Implementation
    #      QVideoWindowPrivate::m_graphicsApi
    return QRhi.Implementation(self.uglySide.call(
        'ritual_get_19QVideoWindowPrivate13m_graphicsApi',
    ))

  @initialized.GET
  def _getInitialized(self) -> bool:
    """
    Reads Qt's data member 'bool QVideoWindowPrivate::initialized'.
    """
    #  reads the data member bool QVideoWindowPrivate::initialized
    return self.uglySide.call(
        'ritual_get_19QVideoWindowPrivate11initialized',
    )

  @isExposed.GET
  def _getIsExposed(self) -> bool:
    """
    Reads Qt's data member 'bool QVideoWindowPrivate::isExposed'.
    """
    #  reads the data member bool QVideoWindowPrivate::isExposed
    return self.uglySide.call('ritual_get_19QVideoWindowPrivate9isExposed')

  @m_useRhi.GET
  def _getM_useRhi(self) -> bool:
    """
    Reads Qt's data member 'bool QVideoWindowPrivate::m_useRhi'.
    """
    #  reads the data member bool QVideoWindowPrivate::m_useRhi
    return self.uglySide.call('ritual_get_19QVideoWindowPrivate8m_useRhi')

  @m_hasSwapChain.GET
  def _getM_hasSwapChain(self) -> bool:
    """
    Reads Qt's data member 'bool QVideoWindowPrivate::m_hasSwapChain'.
    """
    #  reads the data member bool QVideoWindowPrivate::m_hasSwapChain
    return self.uglySide.call(
        'ritual_get_19QVideoWindowPrivate14m_hasSwapChain',
    )

  @m_subtitleDirty.GET
  def _getM_subtitleDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QVideoWindowPrivate::m_subtitleDirty'.
    """
    #  reads the data member bool QVideoWindowPrivate::m_subtitleDirty
    return self.uglySide.call(
        'ritual_get_19QVideoWindowPrivate15m_subtitleDirty',
    )

  @m_hasSubtitle.GET
  def _getM_hasSubtitle(self) -> bool:
    """
    Reads Qt's data member 'bool QVideoWindowPrivate::m_hasSubtitle'.
    """
    #  reads the data member bool QVideoWindowPrivate::m_hasSubtitle
    return self.uglySide.call(
        'ritual_get_19QVideoWindowPrivate13m_hasSubtitle',
    )

  @format.GET
  def _getFormat(self) -> QVideoFrameFormat:
    """
    Reads Qt's data member 'QVideoFrameFormat QVideoWindowPrivate::format' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QVideoWindowPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVideoFrameFormat QVideoWindowPrivate::format
    address = self.uglySide.call('ritual_get_19QVideoWindowPrivate6format')
    from . import QVideoFrameFormat
    return QVideoFrameFormat._cuteInside(address, self)

  def canRender(self) -> bool:
    """
    Calls Qt's 'bool QVideoWindowPrivate::canRender() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvideowindowprivate.html#canRender
    """
    #  bool QVideoWindowPrivate::canRender() const
    return self.uglySide.call('ritual_ZNK19QVideoWindowPrivate9canRenderEv')

  def rhi(self) -> Optional[QRhi]:
    """
    Calls Qt's 'QRhi *QVideoWindowPrivate::rhi() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvideowindowprivate.html#rhi

    Returns
    -------

    Optional[QRhi]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhi *QVideoWindowPrivate::rhi() const
    address = self.uglySide.call('ritual_ZNK19QVideoWindowPrivate3rhiEv')
    return QRhi._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q.SET
  def _setQ(self, value: QVideoWindow) -> None:
    """
    Writes Qt's data member 'QVideoWindow * QVideoWindowPrivate::q'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QVideoWindow
    if not isinstance(value, (QVideoWindow, NoneType)):
      raise TypeException('q', value, QVideoWindow, NoneType)
    #  writes the data member QVideoWindow * QVideoWindowPrivate::q
    self.uglySide.call(
        'ritual_set_19QVideoWindowPrivate1q', self._addressOf(value),
    )

  @aspectRatioMode.SET
  def _setAspectRatioMode(self, value: Qt.AspectRatioMode) -> None:
    """
    Writes Qt's data member 'Qt::AspectRatioMode
    QVideoWindowPrivate::aspectRatioMode'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.AspectRatioMode):
      raise TypeException('aspectRatioMode', value, Qt.AspectRatioMode)
    #  writes the data member Qt::AspectRatioMode
    #      QVideoWindowPrivate::aspectRatioMode
    self.uglySide.call(
        'ritual_set_19QVideoWindowPrivate15aspectRatioMode', value.value,
    )

  @backingStore.SET
  def _setBackingStore(self, value: QBackingStore) -> None:
    """
    Writes Qt's data member 'QBackingStore *
    QVideoWindowPrivate::backingStore'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QBackingStore
    if not isinstance(value, (QBackingStore, NoneType)):
      raise TypeException('backingStore', value, QBackingStore, NoneType)
    #  writes the data member QBackingStore *
    #      QVideoWindowPrivate::backingStore
    self.uglySide.call(
        'ritual_set_19QVideoWindowPrivate12backingStore',
        self._addressOf(value),
    )

  @m_vertexBufReady.SET
  def _setM_vertexBufReady(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QVideoWindowPrivate::m_vertexBufReady'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_vertexBufReady', value, bool)
    #  writes the data member bool QVideoWindowPrivate::m_vertexBufReady
    self.uglySide.call(
        'ritual_set_19QVideoWindowPrivate16m_vertexBufReady', value,
    )

  @m_graphicsApi.SET
  def _setM_graphicsApi(self, value: QRhi.Implementation) -> None:
    """
    Writes Qt's data member 'QRhi::Implementation
    QVideoWindowPrivate::m_graphicsApi'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QRhi.Implementation):
      raise TypeException('m_graphicsApi', value, QRhi.Implementation)
    #  writes the data member QRhi::Implementation
    #      QVideoWindowPrivate::m_graphicsApi
    self.uglySide.call(
        'ritual_set_19QVideoWindowPrivate13m_graphicsApi', value.value,
    )

  @initialized.SET
  def _setInitialized(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QVideoWindowPrivate::initialized'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('initialized', value, bool)
    #  writes the data member bool QVideoWindowPrivate::initialized
    self.uglySide.call(
        'ritual_set_19QVideoWindowPrivate11initialized', value,
    )

  @isExposed.SET
  def _setIsExposed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QVideoWindowPrivate::isExposed'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isExposed', value, bool)
    #  writes the data member bool QVideoWindowPrivate::isExposed
    self.uglySide.call('ritual_set_19QVideoWindowPrivate9isExposed', value)

  @m_useRhi.SET
  def _setM_useRhi(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QVideoWindowPrivate::m_useRhi'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_useRhi', value, bool)
    #  writes the data member bool QVideoWindowPrivate::m_useRhi
    self.uglySide.call('ritual_set_19QVideoWindowPrivate8m_useRhi', value)

  @m_hasSwapChain.SET
  def _setM_hasSwapChain(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QVideoWindowPrivate::m_hasSwapChain'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasSwapChain', value, bool)
    #  writes the data member bool QVideoWindowPrivate::m_hasSwapChain
    self.uglySide.call(
        'ritual_set_19QVideoWindowPrivate14m_hasSwapChain', value,
    )

  @m_subtitleDirty.SET
  def _setM_subtitleDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QVideoWindowPrivate::m_subtitleDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_subtitleDirty', value, bool)
    #  writes the data member bool QVideoWindowPrivate::m_subtitleDirty
    self.uglySide.call(
        'ritual_set_19QVideoWindowPrivate15m_subtitleDirty', value,
    )

  @m_hasSubtitle.SET
  def _setM_hasSubtitle(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QVideoWindowPrivate::m_hasSubtitle'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasSubtitle', value, bool)
    #  writes the data member bool QVideoWindowPrivate::m_hasSubtitle
    self.uglySide.call(
        'ritual_set_19QVideoWindowPrivate13m_hasSubtitle', value,
    )

  @format.SET
  def _setFormat(self, value: QVideoFrameFormat) -> None:
    """
    Writes Qt's data member 'QVideoFrameFormat QVideoWindowPrivate::format'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QVideoFrameFormat
    if not isinstance(value, QVideoFrameFormat):
      raise TypeException('format', value, QVideoFrameFormat)
    #  writes the data member QVideoFrameFormat QVideoWindowPrivate::format
    self.uglySide.call(
        'ritual_set_19QVideoWindowPrivate6format', self._valueOf(value),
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
    Qt's 'QVideoWindowPrivate::QVideoWindowPrivate(QVideoWindow *q)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: no member named 'platformSurfaceType' in the global
    namespace; did you mean 'QPlatformSurface'?.
    """
    raise NotImplementedError(
        "'QVideoWindowPrivate.__init__' has no cute function yet. Qt's "
        "'QVideoWindowPrivate::QVideoWindowPrivate(QVideoWindow *q)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: no member named 'platformSurfaceType' "
        "in the global namespace; did you mean 'QPlatformSurface'?.")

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

  def init(self) -> None:
    """
    Calls Qt's 'void QVideoWindowPrivate::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qvideowindowprivate.html#init
    """
    #  void QVideoWindowPrivate::init()
    self.uglySide.call('ritual_ZN19QVideoWindowPrivate4initEv')

  def render(self) -> None:
    """
    Calls Qt's 'void QVideoWindowPrivate::render()'.

    Qt's own words: https://doc.qt.io/qt-6/qvideowindowprivate.html#render
    """
    #  void QVideoWindowPrivate::render()
    self.uglySide.call('ritual_ZN19QVideoWindowPrivate6renderEv')

  def initRhi(self) -> None:
    """
    Calls Qt's 'void QVideoWindowPrivate::initRhi()'.

    Qt's own words: https://doc.qt.io/qt-6/qvideowindowprivate.html#initRhi
    """
    #  void QVideoWindowPrivate::initRhi()
    self.uglySide.call('ritual_ZN19QVideoWindowPrivate7initRhiEv')

  def resizeSwapChain(self) -> None:
    """
    Calls Qt's 'void QVideoWindowPrivate::resizeSwapChain()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvideowindowprivate.html#resizeSwapChain
    """
    #  void QVideoWindowPrivate::resizeSwapChain()
    self.uglySide.call('ritual_ZN19QVideoWindowPrivate15resizeSwapChainEv')

  def releaseSwapChain(self) -> None:
    """
    Calls Qt's 'void QVideoWindowPrivate::releaseSwapChain()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvideowindowprivate.html#releaseSwapChain
    """
    #  void QVideoWindowPrivate::releaseSwapChain()
    self.uglySide.call('ritual_ZN19QVideoWindowPrivate16releaseSwapChainEv')

  @overload(QRhiResourceUpdateBatch)
  @overload(NoneType)
  def updateTextures(self, rub: Optional[QRhiResourceUpdateBatch]) -> None:
    """
    Calls Qt's 'void
    QVideoWindowPrivate::updateTextures(QRhiResourceUpdateBatch *rub)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvideowindowprivate.html#updateTextures

    Parameters
    ----------

    rub : Optional[QRhiResourceUpdateBatch]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QVideoWindowPrivate::updateTextures(QRhiResourceUpdateBatch *rub)
    self.uglySide.call(
        'ritual_ZN19QVideoWindowPrivate14updateTexturesEP23QRhiResourceUpda'
        'teBatch',
        self._addressOf(rub),
    )

  @overload(QRhiResourceUpdateBatch, QSize)
  @overload(NoneType, QSize)
  def updateSubtitle(
      self,
      rub: Optional[QRhiResourceUpdateBatch],
      frameSize: QSize,
  ) -> None:
    """
    Calls Qt's 'void
    QVideoWindowPrivate::updateSubtitle(QRhiResourceUpdateBatch *rub, const
    QSize &frameSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvideowindowprivate.html#updateSubtitle

    Parameters
    ----------

    rub : Optional[QRhiResourceUpdateBatch]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    frameSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void QVideoWindowPrivate::updateSubtitle(QRhiResourceUpdateBatch *rub,
    #      const QSize &frameSize)
    self.uglySide.call(
        'ritual_ZN19QVideoWindowPrivate14updateSubtitleEP23QRhiResourceUpda'
        'teBatchRK5QSize',
        self._addressOf(rub), self._valueOf(frameSize),
    )

  @overload(
      QRhiGraphicsPipeline, QRhiShaderResourceBindings, QVideoFrameFormat,
  )
  @overload(QRhiGraphicsPipeline, NoneType, QVideoFrameFormat)
  @overload(NoneType, QRhiShaderResourceBindings, QVideoFrameFormat)
  @overload(NoneType, NoneType, QVideoFrameFormat)
  def setupGraphicsPipeline(
      self,
      pipeline: Optional[QRhiGraphicsPipeline],
      bindings: Optional[QRhiShaderResourceBindings],
      fmt: QVideoFrameFormat,
  ) -> None:
    """
    Calls Qt's 'void
    QVideoWindowPrivate::setupGraphicsPipeline(QRhiGraphicsPipeline
    *pipeline, QRhiShaderResourceBindings *bindings, const QVideoFrameFormat
    &fmt)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvideowindowprivate.html#setupGraphicsPipeline

    Parameters
    ----------

    pipeline : Optional[QRhiGraphicsPipeline]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    bindings : Optional[QRhiShaderResourceBindings]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    fmt : QVideoFrameFormat
      Passed on as a value: Qt reads the C++ QVideoFrameFormat, which stays
      Python's own.
    """
    #  void QVideoWindowPrivate::setupGraphicsPipeline(QRhiGraphicsPipeline
    #      *pipeline, QRhiShaderResourceBindings *bindings, const
    #      QVideoFrameFormat &fmt)
    self.uglySide.call(
        'ritual_ZN19QVideoWindowPrivate21setupGraphicsPipelineEP20QRhiGraph'
        'icsPipelineP26QRhiShaderResourceBindingsRK17QVideoFrameFormat',
        self._addressOf(pipeline), self._addressOf(bindings),
        self._valueOf(fmt),
    )
