"""
QSSGRhiSamplerDescription binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QSSGRhiSamplerDescription in
#  'ssg/qssgrhicontext.h', a folder of headers ClassGenerator writes no class
#  file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.desc import Field
from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtGui import QRhiSampler

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class QSSGRhiSamplerDescription(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRhiSamplerDescription: how a shader reads a
  texture, which 'QSSGRhiContext.sampler' gives a QRhiSampler for.

  A program makes one, as in C++. C++ copies one whole, so every C++ object
  behind a cute one is Python's own.

  What exists
  -----------

  The attributes 'minFilter', 'magFilter' and 'mipmap', each a
  'QRhiSampler.Filter', and 'hTiling', 'vTiling' and 'zTiling', each a
  'QRhiSampler.AddressMode'. It can be made from Python, in 3 ways; see
  '__init__'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRhiSamplerDescription'

  #  The destructor the compiler writes for the struct. Naming it makes this
  #  a value class: Python owns every C++ object behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_sampler_description_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  minFilter = Field()
  magFilter = Field()
  mipmap = Field()
  hTiling = Field()
  vTiling = Field()
  zTiling = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @minFilter.GET
  def _getMinFilter(self) -> QRhiSampler.Filter:
    """
    Reads Qt's data member 'QRhiSampler::Filter
    QSSGRhiSamplerDescription::minFilter': how a texture drawn smaller is
    read.
    """
    #  reads the data member QRhiSampler::Filter
    #      QSSGRhiSamplerDescription::minFilter
    return QRhiSampler.Filter(self.uglySide.call(
        'ritual_cute_sampler_description_get', 0))

  @magFilter.GET
  def _getMagFilter(self) -> QRhiSampler.Filter:
    """
    Reads Qt's data member 'QRhiSampler::Filter
    QSSGRhiSamplerDescription::magFilter': how a texture drawn larger is
    read.
    """
    #  reads the data member QRhiSampler::Filter
    #      QSSGRhiSamplerDescription::magFilter
    return QRhiSampler.Filter(self.uglySide.call(
        'ritual_cute_sampler_description_get', 1))

  @mipmap.GET
  def _getMipmap(self) -> QRhiSampler.Filter:
    """
    Reads Qt's data member 'QRhiSampler::Filter
    QSSGRhiSamplerDescription::mipmap': how its smaller copies are read.
    """
    #  reads the data member QRhiSampler::Filter
    #      QSSGRhiSamplerDescription::mipmap
    return QRhiSampler.Filter(self.uglySide.call(
        'ritual_cute_sampler_description_get', 2))

  @hTiling.GET
  def _getHTiling(self) -> QRhiSampler.AddressMode:
    """
    Reads Qt's data member 'QRhiSampler::AddressMode
    QSSGRhiSamplerDescription::hTiling': what is beside it from left to
    right.
    """
    #  reads the data member QRhiSampler::AddressMode
    #      QSSGRhiSamplerDescription::hTiling
    return QRhiSampler.AddressMode(self.uglySide.call(
        'ritual_cute_sampler_description_get', 3))

  @vTiling.GET
  def _getVTiling(self) -> QRhiSampler.AddressMode:
    """
    Reads Qt's data member 'QRhiSampler::AddressMode
    QSSGRhiSamplerDescription::vTiling': what is beside it from top to
    bottom.
    """
    #  reads the data member QRhiSampler::AddressMode
    #      QSSGRhiSamplerDescription::vTiling
    return QRhiSampler.AddressMode(self.uglySide.call(
        'ritual_cute_sampler_description_get', 4))

  @zTiling.GET
  def _getZTiling(self) -> QRhiSampler.AddressMode:
    """
    Reads Qt's data member 'QRhiSampler::AddressMode
    QSSGRhiSamplerDescription::zTiling': what is beside it in depth.
    """
    #  reads the data member QRhiSampler::AddressMode
    #      QSSGRhiSamplerDescription::zTiling
    return QRhiSampler.AddressMode(self.uglySide.call(
        'ritual_cute_sampler_description_get', 5))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _numberOf(name: str, value: Any, wanted: type) -> int:
    """
    Gives the number of what a data member is to hold.

    Raises
    ------

    TypeException
      What is given is not of the enumerating class of the data member.

    ValueError
      It is a member without a name, which stands for nothing in Qt.
    """
    if not isinstance(value, wanted):
      raise TypeException(name, value, wanted)
    return CuteMixin._namedNumber(name, value)

  def _write(self, name: str, place: int, value: Any, wanted: type) -> None:
    """Writes the data member at a place. Raises what '_numberOf' does."""
    number = self._numberOf(name, value, wanted)
    self.uglySide.call('ritual_cute_sampler_description_set', place, number)

  @minFilter.SET
  def _setMinFilter(self, value: QRhiSampler.Filter) -> None:
    """
    Writes Qt's data member 'QRhiSampler::Filter
    QSSGRhiSamplerDescription::minFilter'.
    """
    #  writes the data member QRhiSampler::Filter
    #      QSSGRhiSamplerDescription::minFilter
    self._write('minFilter', 0, value, QRhiSampler.Filter)

  @magFilter.SET
  def _setMagFilter(self, value: QRhiSampler.Filter) -> None:
    """
    Writes Qt's data member 'QRhiSampler::Filter
    QSSGRhiSamplerDescription::magFilter'.
    """
    #  writes the data member QRhiSampler::Filter
    #      QSSGRhiSamplerDescription::magFilter
    self._write('magFilter', 1, value, QRhiSampler.Filter)

  @mipmap.SET
  def _setMipmap(self, value: QRhiSampler.Filter) -> None:
    """
    Writes Qt's data member 'QRhiSampler::Filter
    QSSGRhiSamplerDescription::mipmap'.
    """
    #  writes the data member QRhiSampler::Filter
    #      QSSGRhiSamplerDescription::mipmap
    self._write('mipmap', 2, value, QRhiSampler.Filter)

  @hTiling.SET
  def _setHTiling(self, value: QRhiSampler.AddressMode) -> None:
    """
    Writes Qt's data member 'QRhiSampler::AddressMode
    QSSGRhiSamplerDescription::hTiling'.
    """
    #  writes the data member QRhiSampler::AddressMode
    #      QSSGRhiSamplerDescription::hTiling
    self._write('hTiling', 3, value, QRhiSampler.AddressMode)

  @vTiling.SET
  def _setVTiling(self, value: QRhiSampler.AddressMode) -> None:
    """
    Writes Qt's data member 'QRhiSampler::AddressMode
    QSSGRhiSamplerDescription::vTiling'.
    """
    #  writes the data member QRhiSampler::AddressMode
    #      QSSGRhiSamplerDescription::vTiling
    self._write('vTiling', 4, value, QRhiSampler.AddressMode)

  @zTiling.SET
  def _setZTiling(self, value: QRhiSampler.AddressMode) -> None:
    """
    Writes Qt's data member 'QRhiSampler::AddressMode
    QSSGRhiSamplerDescription::zTiling'.
    """
    #  writes the data member QRhiSampler::AddressMode
    #      QSSGRhiSamplerDescription::zTiling
    self._write('zTiling', 5, value, QRhiSampler.AddressMode)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGRhiSamplerDescription:
    """Gives a new QSSGRhiSamplerDescription made by C++'s copy constructor,
    holding what this one holds."""
    return QSSGRhiSamplerDescription(self)

  def __deepcopy__(self, memo: dict) -> QSSGRhiSamplerDescription:
    """As '__copy__': C++ copies a QSSGRhiSamplerDescription whole."""
    return QSSGRhiSamplerDescription(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """Makes a description of all zeros, as C++'s
    'QSSGRhiSamplerDescription{}': no filter, and 'Repeat' on every side."""
    self._noteCreation(
        QSSGRhiSamplerDescription, lambda: Rituals.callFrom(
            'QtQuick3DRuntimeRender', 'ritual_cute_sampler_description_make',
            0, 0, 0, 0, 0, 0))

  @overload(
      QRhiSampler.Filter, QRhiSampler.Filter, QRhiSampler.Filter,
      QRhiSampler.AddressMode, QRhiSampler.AddressMode,
      QRhiSampler.AddressMode)
  def __init__(
      self,
      minFilter: QRhiSampler.Filter,
      magFilter: QRhiSampler.Filter,
      mipmap: QRhiSampler.Filter,
      hTiling: QRhiSampler.AddressMode,
      vTiling: QRhiSampler.AddressMode,
      zTiling: QRhiSampler.AddressMode,
  ) -> None:
    """Makes a description of six values, as C++'s
    'QSSGRhiSamplerDescription{...}'; see the attributes of these names. A
    value without a name in Qt is refused with 'ValueError', as there."""
    Filter, Mode = QRhiSampler.Filter, QRhiSampler.AddressMode
    numbers = (
        self._numberOf('minFilter', minFilter, Filter),
        self._numberOf('magFilter', magFilter, Filter),
        self._numberOf('mipmap', mipmap, Filter),
        self._numberOf('hTiling', hTiling, Mode),
        self._numberOf('vTiling', vTiling, Mode),
        self._numberOf('zTiling', zTiling, Mode))
    self._noteCreation(
        QSSGRhiSamplerDescription, lambda: Rituals.callFrom(
            'QtQuick3DRuntimeRender', 'ritual_cute_sampler_description_make',
            *numbers))

  @overload(THIS)
  def __init__(self, other: QSSGRhiSamplerDescription) -> None:
    """Makes a copy of what another description holds now."""
    self._noteCreation(
        QSSGRhiSamplerDescription, lambda: Rituals.callFrom(
            'QtQuick3DRuntimeRender', 'ritual_cute_sampler_description_copy',
            self._valueOf(other)))
    self._getUglySide()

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
