"""
QRhiSampler binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-14, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiSampler in 'rhi/qrhi.h', a
#  folder of headers ClassGenerator writes no class file for.
from __future__ import annotations

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteNum
from . import QRhiResource


class QRhiSampler(QRhiResource):
  """
  The cute side of Qt's QRhiSampler: how a shader reads a texture:
  what it gets between two pixels (the filters) and past the edges (the
  address modes).

  It is built on the cute 'QRhiResource', as Qt's QRhiSampler is built
  on Qt's QRhiResource, and has everything that class has.

  An eldritch class: a program cannot make one by calling the class. Qt
  makes them, by 'QRhi.newSampler(...)'. Python never removes the C++
  object by itself; see 'QRhiResource'. A filter, an address mode or a
  comparison Qt has no name for is refused with 'ValueError', and so is
  'Filter.NULL' for 'magFilter' and 'minFilter'.

  What exists
  -----------

  Every function of Qt's QRhiSampler: 'magFilter', 'setMagFilter',
  'minFilter', 'setMinFilter', 'mipmapMode', 'setMipmapMode', 'addressU',
  'setAddressU', 'addressV', 'setAddressV', 'addressW', 'setAddressW',
  'textureCompareOp', 'setTextureCompareOp' and 'create', and the enums
  'Filter', 'AddressMode' and 'CompareOp'.
  """

  class Filter(CuteNum):
    """
    The enum 'QRhiSampler::Filter' of Qt, with the 3 names Qt gives in
    it.
    """

    NULL = Kee[int](0)
    Nearest = Kee[int](1)
    Linear = Kee[int](2)

  class AddressMode(CuteNum):
    """
    The enum 'QRhiSampler::AddressMode' of Qt, with the 3 names Qt gives
    in it.
    """

    Repeat = Kee[int](0)
    ClampToEdge = Kee[int](1)
    Mirror = Kee[int](2)

  class CompareOp(CuteNum):
    """
    The enum 'QRhiSampler::CompareOp' of Qt, with the 8 names Qt gives in
    it.
    """

    Never = Kee[int](0)
    Less = Kee[int](1)
    Equal = Kee[int](2)
    LessOrEqual = Kee[int](3)
    Greater = Kee[int](4)
    NotEqual = Kee[int](5)
    GreaterOrEqual = Kee[int](6)
    Always = Kee[int](7)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiSampler'

  #  A program may use a QRhiSampler and may not make one: Qt's QRhi
  #  alone makes them. So calling the class raises 'EldritchError'; see
  #  'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def magFilter(self) -> Filter:
    """Calls Qt's 'Filter QRhiSampler::magFilter() const'."""
    #  Filter QRhiSampler::magFilter() const
    return QRhiSampler.Filter(self.uglySide.call(
        'ritual_cute_rhi_sampler_mag_filter',
    ))

  def minFilter(self) -> Filter:
    """Calls Qt's 'Filter QRhiSampler::minFilter() const'."""
    #  Filter QRhiSampler::minFilter() const
    return QRhiSampler.Filter(self.uglySide.call(
        'ritual_cute_rhi_sampler_min_filter',
    ))

  def mipmapMode(self) -> Filter:
    """Calls Qt's 'Filter QRhiSampler::mipmapMode() const'."""
    #  Filter QRhiSampler::mipmapMode() const
    return QRhiSampler.Filter(self.uglySide.call(
        'ritual_cute_rhi_sampler_mipmap_mode',
    ))

  def addressU(self) -> AddressMode:
    """Calls Qt's 'AddressMode QRhiSampler::addressU() const'."""
    #  AddressMode QRhiSampler::addressU() const
    return QRhiSampler.AddressMode(self.uglySide.call(
        'ritual_cute_rhi_sampler_address_u',
    ))

  def addressV(self) -> AddressMode:
    """Calls Qt's 'AddressMode QRhiSampler::addressV() const'."""
    #  AddressMode QRhiSampler::addressV() const
    return QRhiSampler.AddressMode(self.uglySide.call(
        'ritual_cute_rhi_sampler_address_v',
    ))

  def addressW(self) -> AddressMode:
    """Calls Qt's 'AddressMode QRhiSampler::addressW() const'."""
    #  AddressMode QRhiSampler::addressW() const
    return QRhiSampler.AddressMode(self.uglySide.call(
        'ritual_cute_rhi_sampler_address_w',
    ))

  def textureCompareOp(self) -> CompareOp:
    """Calls Qt's 'CompareOp QRhiSampler::textureCompareOp() const'."""
    #  CompareOp QRhiSampler::textureCompareOp() const
    return QRhiSampler.CompareOp(self.uglySide.call(
        'ritual_cute_rhi_sampler_texture_compare_op',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Filter)
  def setMagFilter(self, f: Filter) -> None:
    """Calls Qt's 'void QRhiSampler::setMagFilter(Filter f)'."""
    #  void QRhiSampler::setMagFilter(Filter f)
    self._checkFilter('magFilter', f)
    self.uglySide.call(
        'ritual_cute_rhi_sampler_set_mag_filter', self._namedNumber('f', f))

  @overload(Filter)
  def setMinFilter(self, f: Filter) -> None:
    """Calls Qt's 'void QRhiSampler::setMinFilter(Filter f)'."""
    #  void QRhiSampler::setMinFilter(Filter f)
    self._checkFilter('minFilter', f)
    self.uglySide.call(
        'ritual_cute_rhi_sampler_set_min_filter', self._namedNumber('f', f))

  @overload(Filter)
  def setMipmapMode(self, f: Filter) -> None:
    """Calls Qt's 'void QRhiSampler::setMipmapMode(Filter f)'."""
    #  void QRhiSampler::setMipmapMode(Filter f)
    self.uglySide.call(
        'ritual_cute_rhi_sampler_set_mipmap_mode', self._namedNumber('f', f))

  @overload(AddressMode)
  def setAddressU(self, mode: AddressMode) -> None:
    """Calls Qt's 'void QRhiSampler::setAddressU(AddressMode mode)'."""
    #  void QRhiSampler::setAddressU(AddressMode mode)
    self.uglySide.call(
        'ritual_cute_rhi_sampler_set_address_u',
        self._namedNumber('mode', mode))

  @overload(AddressMode)
  def setAddressV(self, mode: AddressMode) -> None:
    """Calls Qt's 'void QRhiSampler::setAddressV(AddressMode mode)'."""
    #  void QRhiSampler::setAddressV(AddressMode mode)
    self.uglySide.call(
        'ritual_cute_rhi_sampler_set_address_v',
        self._namedNumber('mode', mode))

  @overload(AddressMode)
  def setAddressW(self, mode: AddressMode) -> None:
    """Calls Qt's 'void QRhiSampler::setAddressW(AddressMode mode)'."""
    #  void QRhiSampler::setAddressW(AddressMode mode)
    self.uglySide.call(
        'ritual_cute_rhi_sampler_set_address_w',
        self._namedNumber('mode', mode))

  @overload(CompareOp)
  def setTextureCompareOp(self, op: CompareOp) -> None:
    """Calls Qt's 'void QRhiSampler::setTextureCompareOp(CompareOp
    op)'."""
    #  void QRhiSampler::setTextureCompareOp(CompareOp op)
    self.uglySide.call(
        'ritual_cute_rhi_sampler_set_texture_compare_op',
        self._namedNumber('op', op))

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

  @staticmethod
  def _checkFilter(name: str, filter: Filter) -> None:
    """
    Refuses a filter Qt has for 'mipmapMode' alone where the texture itself
    is read by one: a backend that draws does something undefined with it.

    Raises
    ------

    ValueError
      It is 'Filter.NULL'.
    """
    if filter is QRhiSampler.Filter.NULL:
      infoSpec = """'%s' is 'Filter.Nearest' or 'Filter.Linear': Qt has
      'Filter.NULL' for 'mipmapMode' alone, where it says that no smaller
      copies are read."""
      raise ValueError(' '.join((infoSpec % name).split()))

  def create(self) -> bool:
    """
    Calls Qt's 'bool QRhiSampler::create()': makes what the sampler has
    on the graphics card, of the filters and address modes it has now.

    Returns
    -------

    bool
      Whether Qt made it.
    """
    #  bool QRhiSampler::create()
    return self._noteMade(self.uglySide.call(
        'ritual_cute_rhi_sampler_create'))
