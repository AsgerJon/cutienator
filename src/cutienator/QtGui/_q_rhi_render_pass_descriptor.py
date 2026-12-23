"""
QRhiRenderPassDescriptor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-14, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiRenderPassDescriptor in
#  'rhi/qrhi.h', a folder of headers ClassGenerator writes no class file
#  for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from . import QRhiResource

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QList
  from . import QRhiVulkanRenderPassNativeHandles


class QRhiRenderPassDescriptor(QRhiResource):
  """
  The cute side of Qt's QRhiRenderPassDescriptor: what a pass draws
  into, as far as a pipeline has to know it: how many color attachments
  there are, of which formats, and whether there is depth and stencil.
  A pipeline is made for one, and draws into every render target whose
  descriptor is compatible with it.

  It is built on the cute 'QRhiResource', as Qt's
  QRhiRenderPassDescriptor is built on Qt's QRhiResource, and has
  everything that class has.

  An eldritch class: a program cannot make one. Qt hands them out, as
  'QRhiRenderTarget.renderPassDescriptor()', and makes them, by
  'QRhiTextureRenderTarget.newCompatibleRenderPassDescriptor()' and by the
  function of the same name here. Python never removes the C++ object by
  itself; see 'QRhiResource'.

  What exists
  -----------

  'isCompatible', 'newCompatibleRenderPassDescriptor', 'serializedFormat'
  and 'nativeHandles'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiRenderPassDescriptor'

  #  A program may use a QRhiRenderPassDescriptor and may not make one:
  #  Qt alone makes them. So calling the class raises 'EldritchError';
  #  see 'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def serializedFormat(self) -> QList['quint32']:
    """
    Calls Qt's 'QVector<quint32>
    QRhiRenderPassDescriptor::serializedFormat() const': numbers that
    are the same for two descriptors exactly when the two are
    compatible, to tell them apart by without the objects.

    Returns
    -------

    QList['quint32']
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QVector<quint32> QRhiRenderPassDescriptor::serializedFormat() const
    address = self.uglySide.call(
        'ritual_cute_rhi_render_pass_serialized_format')
    from ..QtCore import QList
    return QList['quint32']._cuteOwning(address)

  def nativeHandles(self) -> Optional[QRhiVulkanRenderPassNativeHandles]:
    """
    Calls Qt's 'const QRhiNativeHandles
    *QRhiRenderPassDescriptor::nativeHandles()': what the graphics API
    itself knows the pass by.

    Returns
    -------

    Optional[QRhiVulkanRenderPassNativeHandles]
      With Vulkan a cute object that stands for the struct inside this
      descriptor. It keeps this cute object alive while it is held, and is
      for reading alone, as in C++. None with every other backend, which
      have nothing of the sort.
    """
    #  const QRhiNativeHandles *QRhiRenderPassDescriptor::nativeHandles()
    address = self.uglySide.call(
        'ritual_cute_rhi_render_pass_native_handles')
    if address is None:
      return None
    from . import QRhiVulkanRenderPassNativeHandles
    return QRhiVulkanRenderPassNativeHandles._cuteInside(address, self)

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def isCompatible(self, other: QRhiRenderPassDescriptor) -> bool:
    """
    Calls Qt's 'bool QRhiRenderPassDescriptor::isCompatible(const
    QRhiRenderPassDescriptor *other) const': whether a pipeline made for
    one of the two draws into a render target of the other.

    Parameters
    ----------

    other : QRhiRenderPassDescriptor
      Passed on as the address of its C++ object.
    """
    #  bool QRhiRenderPassDescriptor::isCompatible(const
    #      QRhiRenderPassDescriptor *other) const
    return self.uglySide.call(
        'ritual_cute_rhi_render_pass_is_compatible', self._addressOf(other))

  def newCompatibleRenderPassDescriptor(self) -> QRhiRenderPassDescriptor:
    """
    Calls Qt's 'QRhiRenderPassDescriptor
    *QRhiRenderPassDescriptor::newCompatibleRenderPassDescriptor()
    const': a descriptor of its own that is compatible with this one,
    for a pipeline that is to outlive the render target this one
    belongs to.

    Returns
    -------

    QRhiRenderPassDescriptor
      A new cute QRhiRenderPassDescriptor around the descriptor Qt made.
      As in C++, the program says when it goes, with 'deleteLater()'. It
      holds the cute QRhi this descriptor holds.
    """
    #  QRhiRenderPassDescriptor
    #      *QRhiRenderPassDescriptor::newCompatibleRenderPassDescriptor()
    #      const
    address = self.uglySide.call(
        'ritual_cute_rhi_render_pass_new_compatible')
    return QRhiRenderPassDescriptor._cuteMade(address)

  @classmethod
  def _cuteMade(cls, address: int) -> QRhiRenderPassDescriptor:
    """Gives the new cute object around a descriptor Qt made for the program,
    which removes it. Qt counts it among what the QRhi has made from the
    start, and lets go of the QRhi in it as that goes."""
    descriptor = cls._cuteAnew(address)
    descriptor.__of_program__ = True
    descriptor._noteMade(True)
    return descriptor
