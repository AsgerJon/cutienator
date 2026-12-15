"""
QRhiAdapter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiAdapter in 'rhi/qrhi.h', a
#  folder of headers ClassGenerator writes no class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from ..cute import CuteMixin, MetaCute

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional

  from . import QRhiDriverInfo, QRhiInitParams, QVulkanInstance


class QRhiAdapter(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiAdapter: a graphics card, for a program on a
  computer with several that picks the one to draw with:

    cards = QRhi.enumerateAdapters(QRhi.Implementation.Vulkan, params)
    for card in cards:
      print(card.info().deviceName.data().decode())
    rhi = QRhi.create(
        QRhi.Implementation.Vulkan, params, QRhi.Flag.NULL, None, cards[0])

  An eldritch class: a program cannot make one. 'QRhi.enumerateAdapters'
  hands them out, one for each graphics card, and one for the processor
  where it can draw. Python removes the C++ object when the cute object
  goes, as Qt leaves that to who asked.

  What exists
  -----------

  'info', which is all Qt gives.

  What to expect
  --------------

  - 'QRhi.create' needs one until it returns, and no longer.
  - 'QQuickGraphicsDevice.fromRhiAdapter' hands one to Qt Quick, which goes
    on using it: from then on Python never removes it.
  - One is good for the graphics API it was asked of, and with Vulkan for
    the QVulkanInstance it was asked of too, which it holds. 'QRhi.create'
    raises ValueError for another.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiAdapter'

  #  A program may use a QRhiAdapter and may not make one: Qt alone makes
  #  them. So calling the class raises 'EldritchError'; see
  #  'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Fallback Variables

  #  Private Variables
  #  What 'QRhi.enumerateAdapters' was asked with: the backend, a member of
  #  'QRhi.Implementation', and with Vulkan the instance.
  __asked_backend__: Any = None
  __asked_instance__: Optional[QVulkanInstance] = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def info(self) -> QRhiDriverInfo:
    """
    Calls Qt's 'virtual QRhiDriverInfo QRhiAdapter::info() const': which
    graphics card it is. With Direct 3D and with Vulkan it has a name, two
    numbers and, with Vulkan, the kind of card; see 'QRhiDriverInfo'.

    Returns
    -------

    QRhiDriverInfo
      A new cute QRhiDriverInfo around the copy Qt gave back. Python owns
      it.
    """
    #  virtual QRhiDriverInfo QRhiAdapter::info() const
    address = self.uglySide.call('ritual_cute_rhi_adapter_info')
    from . import QRhiDriverInfo
    return QRhiDriverInfo._cuteOwning(address)

  @classmethod
  def _cuteAsked(
      cls,
      address: int,
      impl: Any,
      instance: Optional[QVulkanInstance],
  ) -> QRhiAdapter:
    """
    Gives a new cute QRhiAdapter for one 'QRhi.enumerateAdapters' got from
    Qt. Python owns it, and removes it when the cute object goes.

    Parameters
    ----------

    address : int
      Where the C++ object is.

    impl : QRhi.Implementation
      The backend that was asked.

    instance : Optional[QVulkanInstance]
      With Vulkan the instance that was asked, which the adapter holds.
    """
    adapter = cls._cuteAnew(address)
    adapter.uglySide.setDeleteRitual('ritual_cute_rhi_adapter_drop')
    adapter.__asked_backend__ = impl
    adapter.__asked_instance__ = instance
    return adapter

  def _checkFor(self, impl: Any, params: Optional[QRhiInitParams]) -> None:
    """
    Looks whether a QRhi of a backend, made with some parameters, can draw
    with this graphics card: 'QRhi.create' asks.

    Parameters
    ----------

    impl : QRhi.Implementation
      The backend.

    params : Optional[QRhiInitParams]
      The parameters, which are those of the backend.

    Raises
    ------

    ValueError
      The card was asked of another backend, and Qt would read it as one of
      this; or of another QVulkanInstance, and Qt would draw with the first
      card it finds without a word.
    """
    asked = self.__asked_backend__
    if impl is not asked:
      infoSpec = """This 'QRhiAdapter' was given by 'QRhi.enumerateAdapters'
      for '%s', and 'QRhi.create' was handed it for '%s'."""
      info = infoSpec % (asked.name, impl.name)
      raise ValueError(' '.join(info.split()))
    if self.__asked_instance__ is None:
      return
    if params.inst is not self.__asked_instance__:
      info = """This 'QRhiAdapter' belongs to the 'QVulkanInstance'
      'QRhi.enumerateAdapters' was asked with, and the parameters name
      another one."""
      raise ValueError(' '.join(info.split()))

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
