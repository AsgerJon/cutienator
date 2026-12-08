"""
QGles2SwapChain binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qrhigles2_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QGles2SwapChain to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QRhiSwapChain

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QSize
  from . import QGles2SwapChainRenderTarget, QRhiCommandBuffer
  from . import QRhiImplementation, QRhiRenderPassDescriptor
  from . import QRhiRenderTarget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGles2SwapChainRenderTarget = WAIT['QGles2SwapChainRenderTarget']
  QRhiImplementation = WAIT['QRhiImplementation']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGles2SwapChain(QRhiSwapChain):
  """
  The cute side of Qt's QGles2SwapChain: a plain Python object standing in
  front of one C++ QGles2SwapChain.

  It is built on the cute 'QRhiSwapChain', as Qt's QGles2SwapChain is built
  on Qt's QRhiSwapChain, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QGles2SwapChain that has a ritual and that Python
  can call so far, 8 names in all: 'destroy', 'currentFrameCommandBuffer',
  'currentFrameRenderTarget', 'surfacePixelSize', 'isFormatSupported',
  'newCompatibleRenderPassDescriptor', 'createOrResize',
  'initSwapChainRenderTarget'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QGles2SwapChain that Python can read
  are attributes, 4 in all: 'surface', 'pixelSize', 'timestamps',
  'currentTimestampPairIndex'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGles2SwapChain::~QGles2SwapChain()': the destructor: Python never
    removes a C++ QGles2SwapChain.

  What to expect
  --------------

  - The C++ QGles2SwapChain is created at the first use, not by
    'QGles2SwapChain(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGles2SwapChain.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGles2SwapChain'

  #  What C++ makes a QGles2SwapChain of, unasked, where a QGles2SwapChain is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QGles2SwapChain is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QRhiImplementation',)

  #  A C++ QGles2SwapChain Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGles2SwapChain'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGles2SwapChain, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  surface = Field()
  pixelSize = Field()
  timestamps = Field()
  currentTimestampPairIndex = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @surface.GET
  def _getSurface(self) -> Optional[QSurface]:
    """
    Reads Qt's data member 'QSurface * QGles2SwapChain::surface'.
    """
    #  reads the data member QSurface * QGles2SwapChain::surface
    address = self.uglySide.call('ritual_get_15QGles2SwapChain7surface')
    from . import QSurface
    return QSurface._cuteAt(address)

  @pixelSize.GET
  def _getPixelSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QGles2SwapChain::pixelSize' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QGles2SwapChain. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSize QGles2SwapChain::pixelSize
    address = self.uglySide.call('ritual_get_15QGles2SwapChain9pixelSize')
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @timestamps.GET
  def _getTimestamps(self) -> QGles2SwapChainTimestamps:
    """
    Reads Qt's data member 'QGles2SwapChainTimestamps
    QGles2SwapChain::timestamps' in place: what it gives stands for the
    member itself, and a change made through it changes this QGles2SwapChain.
    It keeps this object alive while it is held.
    """
    #  reads the data member QGles2SwapChainTimestamps
    #      QGles2SwapChain::timestamps
    address = self.uglySide.call('ritual_get_15QGles2SwapChain10timestamps')
    from . import QGles2SwapChainTimestamps
    return QGles2SwapChainTimestamps._cuteInside(address, self)

  @currentTimestampPairIndex.GET
  def _getCurrentTimestampPairIndex(self) -> int:
    """
    Reads Qt's data member 'int QGles2SwapChain::currentTimestampPairIndex'.
    """
    #  reads the data member int QGles2SwapChain::currentTimestampPairIndex
    return self.uglySide.call(
        'ritual_get_15QGles2SwapChain25currentTimestampPairIndex',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @surface.SET
  def _setSurface(self, value: QSurface) -> None:
    """
    Writes Qt's data member 'QSurface * QGles2SwapChain::surface'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QSurface
    if not isinstance(value, (QSurface, NoneType)):
      raise TypeException('surface', value, QSurface, NoneType)
    #  writes the data member QSurface * QGles2SwapChain::surface
    self.uglySide.call(
        'ritual_set_15QGles2SwapChain7surface',
        self._addressOf(value, 'QSurface'),
    )

  @pixelSize.SET
  def _setPixelSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QGles2SwapChain::pixelSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('pixelSize', value, QSize)
    #  writes the data member QSize QGles2SwapChain::pixelSize
    self.uglySide.call(
        'ritual_set_15QGles2SwapChain9pixelSize', self._valueOf(value),
    )

  @timestamps.SET
  def _setTimestamps(self, value: QGles2SwapChainTimestamps) -> None:
    """
    Writes Qt's data member 'QGles2SwapChainTimestamps
    QGles2SwapChain::timestamps'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QGles2SwapChainTimestamps
    if not isinstance(value, QGles2SwapChainTimestamps):
      raise TypeException('timestamps', value, QGles2SwapChainTimestamps)
    #  writes the data member QGles2SwapChainTimestamps
    #      QGles2SwapChain::timestamps
    self.uglySide.call(
        'ritual_set_15QGles2SwapChain10timestamps', self._valueOf(value),
    )

  @currentTimestampPairIndex.SET
  def _setCurrentTimestampPairIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGles2SwapChain::currentTimestampPairIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentTimestampPairIndex', value, int)
    #  writes the data member int QGles2SwapChain::currentTimestampPairIndex
    self.uglySide.call(
        'ritual_set_15QGles2SwapChain25currentTimestampPairIndex', value,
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

  @overload(QRhiImplementation)
  @overload(NoneType)
  def __init__(self, rhi: Optional[QRhiImplementation]) -> None:
    """
    Notes what was given, for Qt's
    'QGles2SwapChain::QGles2SwapChain(QRhiImplementation *rhi)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgles2swapchain.html#QGles2SwapChain

    Parameters
    ----------

    rhi : Optional[QRhiImplementation]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QGles2SwapChain::QGles2SwapChain(QRhiImplementation *rhi)
    self._noteCreation(QGles2SwapChain, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN15QGles2SwapChainC1EP18QRhiImplementation',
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

  def destroy(self) -> None:
    """
    Calls Qt's 'void QGles2SwapChain::destroy()'.

    Qt's own words: https://doc.qt.io/qt-6/qgles2swapchain.html#destroy
    """
    #  void QGles2SwapChain::destroy()
    ritual = 'ritual_ZN15QGles2SwapChain7destroyEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN15QGles2SwapChain7destroyEv'
    self.uglySide.call(ritual)

  def currentFrameCommandBuffer(self) -> Optional[QRhiCommandBuffer]:
    """
    Calls Qt's 'QRhiCommandBuffer
    *QGles2SwapChain::currentFrameCommandBuffer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgles2swapchain.html#currentFrameCommandBuffer

    Returns
    -------

    Optional[QRhiCommandBuffer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiCommandBuffer *QGles2SwapChain::currentFrameCommandBuffer()
    ritual = 'ritual_ZN15QGles2SwapChain25currentFrameCommandBufferEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN15QGles2SwapChain25currentFrameCommandBufferEv'
    address = self.uglySide.call(ritual)
    from . import QRhiCommandBuffer
    return QRhiCommandBuffer._cuteAt(address)

  @overload()
  def currentFrameRenderTarget(self) -> Optional[QRhiRenderTarget]:
    """
    Calls Qt's 'QRhiRenderTarget
    *QGles2SwapChain::currentFrameRenderTarget()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgles2swapchain.html#currentFrameRenderTarget

    Returns
    -------

    Optional[QRhiRenderTarget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiRenderTarget *QGles2SwapChain::currentFrameRenderTarget()
    ritual = 'ritual_ZN15QGles2SwapChain24currentFrameRenderTargetEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN15QGles2SwapChain24currentFrameRenderTargetEv'
    address = self.uglySide.call(ritual)
    from . import QRhiRenderTarget
    return QRhiRenderTarget._cuteAt(address)

  @overload(QRhiSwapChain.StereoTargetBuffer)
  def currentFrameRenderTarget(
      self,
      targetBuffer: QRhiSwapChain.StereoTargetBuffer,
  ) -> Optional[QRhiRenderTarget]:
    """
    Calls Qt's 'QRhiRenderTarget
    *QGles2SwapChain::currentFrameRenderTarget(StereoTargetBuffer
    targetBuffer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgles2swapchain.html#currentFrameRenderTarget

    Parameters
    ----------

    targetBuffer : QRhiSwapChain.StereoTargetBuffer
      Passed on as its number.

    Returns
    -------

    Optional[QRhiRenderTarget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiRenderTarget
    #      *QGles2SwapChain::currentFrameRenderTarget(StereoTargetBuffer
    #      targetBuffer)
    ritual = (
        'ritual_ZN15QGles2SwapChain24currentFrameRenderTargetEN13QRhiSwapCh'
        'ain18StereoTargetBufferE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15QGles2SwapChain24currentFrameRenderTargetEN13QRhi'
          'SwapChain18StereoTargetBufferE')
    address = self.uglySide.call(ritual, targetBuffer.value)
    from . import QRhiRenderTarget
    return QRhiRenderTarget._cuteAt(address)

  def surfacePixelSize(self) -> QSize:
    """
    Calls Qt's 'QSize QGles2SwapChain::surfacePixelSize()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgles2swapchain.html#surfacePixelSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QGles2SwapChain::surfacePixelSize()
    ritual = 'ritual_ZN15QGles2SwapChain16surfacePixelSizeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN15QGles2SwapChain16surfacePixelSizeEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  @overload(QRhiSwapChain.Format)
  def isFormatSupported(self, f: QRhiSwapChain.Format) -> bool:
    """
    Calls Qt's 'bool QGles2SwapChain::isFormatSupported(Format f)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgles2swapchain.html#isFormatSupported

    Parameters
    ----------

    f : QRhiSwapChain.Format
      Passed on as its number.
    """
    #  bool QGles2SwapChain::isFormatSupported(Format f)
    ritual = (
        'ritual_ZN15QGles2SwapChain17isFormatSupportedEN13QRhiSwapChain6For'
        'matE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15QGles2SwapChain17isFormatSupportedEN13QRhiSwapCha'
          'in6FormatE')
    return self.uglySide.call(ritual, f.value)

  def newCompatibleRenderPassDescriptor(
      self,
  ) -> Optional[QRhiRenderPassDescriptor]:
    """
    Calls Qt's 'QRhiRenderPassDescriptor
    *QGles2SwapChain::newCompatibleRenderPassDescriptor()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgles2swapchain.html

    Returns
    -------

    Optional[QRhiRenderPassDescriptor]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiRenderPassDescriptor
    #      *QGles2SwapChain::newCompatibleRenderPassDescriptor()
    ritual = (
        'ritual_ZN15QGles2SwapChain33newCompatibleRenderPassDescriptorEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15QGles2SwapChain33newCompatibleRenderPassDescripto'
          'rEv')
    address = self.uglySide.call(ritual)
    from . import QRhiRenderPassDescriptor
    return QRhiRenderPassDescriptor._cuteAt(address)

  def createOrResize(self) -> bool:
    """
    Calls Qt's 'bool QGles2SwapChain::createOrResize()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgles2swapchain.html#createOrResize
    """
    #  bool QGles2SwapChain::createOrResize()
    ritual = 'ritual_ZN15QGles2SwapChain14createOrResizeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN15QGles2SwapChain14createOrResizeEv'
    return self.uglySide.call(ritual)

  @overload(QGles2SwapChainRenderTarget)
  @overload(NoneType)
  def initSwapChainRenderTarget(
      self,
      rt: Optional[QGles2SwapChainRenderTarget],
  ) -> None:
    """
    Calls Qt's 'void
    QGles2SwapChain::initSwapChainRenderTarget(QGles2SwapChainRenderTarget
    *rt)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgles2swapchain.html#initSwapChainRenderTarget

    Parameters
    ----------

    rt : Optional[QGles2SwapChainRenderTarget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGles2SwapChain::initSwapChainRenderTarget(
    #      QGles2SwapChainRenderTarget *rt)
    self.uglySide.call(
        'ritual_ZN15QGles2SwapChain25initSwapChainRenderTargetEP27QGles2Swa'
        'pChainRenderTarget',
        self._addressOf(rt),
    )
