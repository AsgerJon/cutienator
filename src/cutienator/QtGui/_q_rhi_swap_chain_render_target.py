"""
QRhiSwapChainRenderTarget binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiSwapChainRenderTarget in
#  'rhi/qrhi.h', a folder of headers ClassGenerator writes no class file
#  for.
from __future__ import annotations

from typing import TYPE_CHECKING

from . import QRhiRenderTarget

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional

  from . import QRhiSwapChain


class QRhiSwapChainRenderTarget(QRhiRenderTarget):
  """
  The cute side of Qt's QRhiSwapChainRenderTarget: the render target of a
  swap chain, so that a pass draws into a window.

  It is built on the cute 'QRhiRenderTarget', as Qt's
  QRhiSwapChainRenderTarget is built on Qt's QRhiRenderTarget, and has
  everything that class has.

  An eldritch class: a program cannot make one. Qt hands them out, by
  'QRhiSwapChain.currentFrameRenderTarget()', each good for one frame. It
  is part of its swap chain, and goes with it: Python never removes it, and
  the program does not either.

  What exists
  -----------

  'swapChain'. Every function Qt's QRhiSwapChainRenderTarget has is here.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiSwapChainRenderTarget'

  #  A program may use a QRhiSwapChainRenderTarget and may not make one: Qt
  #  alone makes them. So calling the class raises 'EldritchError'; see
  #  'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Fallback Variables

  #  Private Variables
  #  The cute QRhiSwapChain this target is part of, once that gave it.
  __kept_swap_chain__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def swapChain(self) -> QRhiSwapChain:
    """
    Calls Qt's 'QRhiSwapChain *QRhiSwapChainRenderTarget::swapChain()
    const'.

    Returns
    -------

    QRhiSwapChain
      The cute QRhiSwapChain standing for the swap chain this target is
      part of.
    """
    #  QRhiSwapChain *QRhiSwapChainRenderTarget::swapChain() const
    address = self.uglySide.call(
        'ritual_cute_rhi_swap_chain_target_swap_chain')
    from . import QRhiSwapChain
    return QRhiSwapChain._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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

  def _giveHanded(
      self, name: str, wanted: type, address: Optional[int]) -> Any:
    """As in every cute object: the descriptor of this target is also the
    one its swap chain was made with, which Qt puts here."""
    chain = self.__kept_swap_chain__
    given = None if chain is None else chain.__made_descriptor__
    if given is not None and given.uglySide.__cpp_address__ == address:
      return given
    return super()._giveHanded(name, wanted, address)

  def _lookAtHanded(self) -> None:
    """As in every cute object, and at what its swap chain was handed: a
    pass into the window reads that."""
    super()._lookAtHanded()
    chain = self.__kept_swap_chain__
    if chain is not None:
      chain._lookAtHanded()
      if chain.__made_descriptor__ is not None:
        chain.__made_descriptor__.uglySide.getAddress()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
