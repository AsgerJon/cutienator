"""
QRhiResource binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-14, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiResource in 'rhi/qrhi.h',
#  a folder of headers ClassGenerator writes no class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute
from ..QtCore import QByteArray

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Optional

  from . import QRhi


class QRhiResource(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiResource: what every resource of Qt's
  rendering layer is built on, as a texture, 'QRhiTexture'.

  An eldritch class: a program cannot make one. Qt makes them, as
  'QRhi.newTexture(...)', and hands them out, as 'QSGTexture.rhiTexture()'.
  Python never removes the C++ object by itself: as in C++, the program
  says when a resource it had made goes, with 'deleteLater()', and before
  its QRhi goes.

  What exists
  -----------

  Every function of Qt's QRhiResource: 'resourceType', 'destroy',
  'deleteLater', 'name', 'setName', 'globalResourceId', 'rhi'.
  """

  class Type(CuteNum):
    """
    The enum 'QRhiResource::Type' of Qt, with the 13 names Qt gives in it.
    """

    Buffer = Kee[int](0)
    Texture = Kee[int](1)
    Sampler = Kee[int](2)
    RenderBuffer = Kee[int](3)
    RenderPassDescriptor = Kee[int](4)
    SwapChainRenderTarget = Kee[int](5)
    TextureRenderTarget = Kee[int](6)
    ShaderResourceBindings = Kee[int](7)
    GraphicsPipeline = Kee[int](8)
    SwapChain = Kee[int](9)
    ComputePipeline = Kee[int](10)
    CommandBuffer = Kee[int](11)
    ShadingRateMap = Kee[int](12)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiResource'

  #  A program may use a QRhiResource and may not make one: Qt's QRhi
  #  alone makes them. So calling the class raises 'EldritchError'; see
  #  'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Fallback Variables

  #  Private Variables
  #  What is called before a resource is removed or emptied, by its address:
  #  for one Qt was told to go on reading, as the texture an extension of Qt
  #  Quick 3D registers; see 'QSSGRenderExtensionHelpers'.
  __removal_calls__: Dict[int, Any] = dict()

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def resourceType(self) -> Type:
    """Calls Qt's 'Type QRhiResource::resourceType() const'."""
    #  Type QRhiResource::resourceType() const
    return QRhiResource.Type(self.uglySide.call(
        'ritual_cute_rhi_resource_resource_type',
    ))

  def name(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QRhiResource::name() const'.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QRhiResource::name() const
    address = self.uglySide.call('ritual_cute_rhi_resource_name')
    return QByteArray._cuteOwning(address)

  def globalResourceId(self) -> int:
    """Calls Qt's 'quint64 QRhiResource::globalResourceId() const'."""
    #  quint64 QRhiResource::globalResourceId() const
    return self.uglySide.call(
        'ritual_cute_rhi_resource_global_resource_id')

  def rhi(self) -> Optional[QRhi]:
    """
    Calls Qt's 'QRhi *QRhiResource::rhi() const'.

    Returns
    -------

    Optional[QRhi]
      The cute QRhi standing for the one the resource belongs to, or
      None.
    """
    #  QRhi *QRhiResource::rhi() const
    address = self.uglySide.call('ritual_cute_rhi_resource_rhi')
    from . import QRhi
    return QRhi._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _endReading(self) -> None:
    """
    Has whoever was told to read this resource by its address let go of it,
    before it is removed or emptied; see '__removal_calls__'. Written by hand
    on 2026-12-22.
    """
    calls = QRhiResource.__removal_calls__
    if calls:
      call = calls.pop(self.uglySide.getAddress(), None)
      if call is not None:
        call()

  @overload(QByteArray)
  def setName(self, name: QByteArray) -> None:
    """
    Calls Qt's 'void QRhiResource::setName(const QByteArray &name)'.

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays
      Python's own.
    """
    #  void QRhiResource::setName(const QByteArray &name)
    self.uglySide.call(
        'ritual_cute_rhi_resource_set_name', self._valueOf(name))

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def destroy(self) -> None:
    """
    Calls Qt's 'void QRhiResource::destroy()': what the resource has on
    the graphics card goes, and the C++ object stays and can be made
    anew, as by 'QRhiTexture.create()'.
    """
    self._endReading()
    #  void QRhiResource::destroy()
    self.uglySide.call('ritual_cute_rhi_resource_destroy')

  def deleteLater(self) -> None:
    """
    Calls Qt's 'void QRhiResource::deleteLater()': Qt removes the C++
    object, at once or when the frame being recorded is done. The cute
    object holds nothing from then on, and refuses every call.
    """
    self._endReading()
    #  void QRhiResource::deleteLater()
    self.uglySide.call('ritual_cute_rhi_resource_delete_later')
    self.uglySide.setEmptied("Qt removes it: 'deleteLater()' was called")
