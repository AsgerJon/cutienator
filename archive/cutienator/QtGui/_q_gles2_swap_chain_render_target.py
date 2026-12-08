"""
QGles2SwapChainRenderTarget binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qrhigles2_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QGles2SwapChainRenderTarget to be private: it declares the class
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
from . import QRhiSwapChainRenderTarget

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QSize
  from . import QRhiImplementation, QRhiSwapChain
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhiImplementation = WAIT['QRhiImplementation']
  QRhiSwapChain = WAIT['QRhiSwapChain']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGles2SwapChainRenderTarget(QRhiSwapChainRenderTarget):
  """
  The cute side of Qt's QGles2SwapChainRenderTarget: a plain Python object
  standing in front of one C++ QGles2SwapChainRenderTarget.

  It is built on the cute 'QRhiSwapChainRenderTarget', as Qt's
  QGles2SwapChainRenderTarget is built on Qt's QRhiSwapChainRenderTarget, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QGles2SwapChainRenderTarget that has a ritual and
  that Python can call so far, 4 names in all: 'destroy', 'pixelSize',
  'devicePixelRatio', 'sampleCount'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's QGles2SwapChainRenderTarget that
  Python can read are attributes, 1 in all: 'd'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGles2SwapChainRenderTarget::~QGles2SwapChainRenderTarget()': the
    destructor: Python never removes a C++ QGles2SwapChainRenderTarget.

  What to expect
  --------------

  - The C++ QGles2SwapChainRenderTarget is created at the first use, not by
    'QGles2SwapChainRenderTarget(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGles2SwapChainRenderTarget.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGles2SwapChainRenderTarget'

  #  A C++ QGles2SwapChainRenderTarget Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGles2SwapChainRenderTarget'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGles2SwapChainRenderTarget, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> QGles2RenderTargetData:
    """
    Reads Qt's data member 'QGles2RenderTargetData
    QGles2SwapChainRenderTarget::d' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QGles2SwapChainRenderTarget. It keeps this object alive while it is held.
    """
    #  reads the data member QGles2RenderTargetData
    #      QGles2SwapChainRenderTarget::d
    address = self.uglySide.call(
        'ritual_get_27QGles2SwapChainRenderTarget1d',
    )
    from . import QGles2RenderTargetData
    return QGles2RenderTargetData._cuteInside(address, self)

  def pixelSize(self) -> QSize:
    """
    Calls Qt's 'QSize QGles2SwapChainRenderTarget::pixelSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgles2swapchainrendertarget.html#pixelSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QGles2SwapChainRenderTarget::pixelSize() const
    ritual = 'ritual_ZNK27QGles2SwapChainRenderTarget9pixelSizeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK27QGles2SwapChainRenderTarget9pixelSizeEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def devicePixelRatio(self) -> float:
    """
    Calls Qt's 'float QGles2SwapChainRenderTarget::devicePixelRatio() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgles2swapchainrendertarget.html#devicePixelRatio
    """
    #  float QGles2SwapChainRenderTarget::devicePixelRatio() const
    ritual = 'ritual_ZNK27QGles2SwapChainRenderTarget16devicePixelRatioEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK27QGles2SwapChainRenderTarget16devicePixelRatioEv')
    return self.uglySide.call(ritual)

  def sampleCount(self) -> int:
    """
    Calls Qt's 'int QGles2SwapChainRenderTarget::sampleCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgles2swapchainrendertarget.html#sampleCount
    """
    #  int QGles2SwapChainRenderTarget::sampleCount() const
    ritual = 'ritual_ZNK27QGles2SwapChainRenderTarget11sampleCountEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK27QGles2SwapChainRenderTarget11sampleCountEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.SET
  def _setD(self, value: QGles2RenderTargetData) -> None:
    """
    Writes Qt's data member 'QGles2RenderTargetData
    QGles2SwapChainRenderTarget::d'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QGles2RenderTargetData
    if not isinstance(value, QGles2RenderTargetData):
      raise TypeException('d', value, QGles2RenderTargetData)
    #  writes the data member QGles2RenderTargetData
    #      QGles2SwapChainRenderTarget::d
    self.uglySide.call(
        'ritual_set_27QGles2SwapChainRenderTarget1d', self._valueOf(value),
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

  @overload(QRhiImplementation, QRhiSwapChain)
  @overload(QRhiImplementation, NoneType)
  @overload(NoneType, QRhiSwapChain)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      rhi: Optional[QRhiImplementation],
      swapchain: Optional[QRhiSwapChain],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QGles2SwapChainRenderTarget::QGles2SwapChainRenderTarget(
    QRhiImplementation *rhi, QRhiSwapChain *swapchain)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgles2swapchainrendertarget.html

    Parameters
    ----------

    rhi : Optional[QRhiImplementation]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    swapchain : Optional[QRhiSwapChain]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QGles2SwapChainRenderTarget::QGles2SwapChainRenderTarget(
    #      QRhiImplementation *rhi, QRhiSwapChain *swapchain)
    self._noteCreation(QGles2SwapChainRenderTarget, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN27QGles2SwapChainRenderTargetC1EP18QRhiImplementationP13Q'
        'RhiSwapChain',
        self._addressOf(rhi), self._addressOf(swapchain),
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
    Calls Qt's 'void QGles2SwapChainRenderTarget::destroy()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgles2swapchainrendertarget.html#destroy
    """
    #  void QGles2SwapChainRenderTarget::destroy()
    ritual = 'ritual_ZN27QGles2SwapChainRenderTarget7destroyEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN27QGles2SwapChainRenderTarget7destroyEv'
    self.uglySide.call(ritual)
