"""
QSSGLightmapperOptions binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QSSGLightmapperOptions in
#  'ssg/qssglightmapper.h', a folder of headers ClassGenerator writes no
#  class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.desc import Field
from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals



class QSSGLightmapperOptions(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGLightmapperOptions: how Qt Quick 3D bakes the
  light of a scene into maps. No function Qt declares for a program takes one
  or gives one: Qt reads the same settings from the 'Lightmapper' of QML.

  A program makes one, as in C++. C++ copies one whole, so every C++ object
  behind a cute one is Python's own.

  What exists
  -----------

  Every data member Qt declares, 11 attributes: 'opacityThreshold', 'bias',
  'useAdaptiveBias', 'indirectLightEnabled', 'indirectLightSamples',
  'indirectLightWorkgroupSize', 'indirectLightBounces',
  'indirectLightFactor', 'source', 'sigma' and 'texelsPerUnit'. It can be
  made from Python, in 2 ways; see '__init__'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGLightmapperOptions'

  #  The destructor the compiler writes for the struct. Naming it makes this
  #  a value class: Python owns every C++ object behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_lightmapper_options_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  opacityThreshold = Field()
  bias = Field()
  indirectLightFactor = Field()
  sigma = Field()
  texelsPerUnit = Field()
  indirectLightSamples = Field()
  indirectLightWorkgroupSize = Field()
  indirectLightBounces = Field()
  useAdaptiveBias = Field()
  indirectLightEnabled = Field()
  source = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @opacityThreshold.GET
  def _getOpacityThreshold(self) -> float:
    """
    Reads Qt's data member 'float QSSGLightmapperOptions::opacityThreshold':
    how opaque a surface has to be to be baked.
    """
    #  reads the data member float QSSGLightmapperOptions::opacityThreshold
    return self.uglySide.call(
        'ritual_cute_lightmapper_options_get_real', 0)

  @bias.GET
  def _getBias(self) -> float:
    """
    Reads Qt's data member 'float QSSGLightmapperOptions::bias': how far off
    a surface a ray of light begins.
    """
    #  reads the data member float QSSGLightmapperOptions::bias
    return self.uglySide.call(
        'ritual_cute_lightmapper_options_get_real', 1)

  @indirectLightFactor.GET
  def _getIndirectLightFactor(self) -> float:
    """
    Reads Qt's data member 'float
    QSSGLightmapperOptions::indirectLightFactor': what light thrown back is
    multiplied by.
    """
    #  reads the data member float
    #      QSSGLightmapperOptions::indirectLightFactor
    return self.uglySide.call(
        'ritual_cute_lightmapper_options_get_real', 2)

  @sigma.GET
  def _getSigma(self) -> float:
    """
    Reads Qt's data member 'float QSSGLightmapperOptions::sigma': how
    strongly noise is smoothed away.
    """
    #  reads the data member float QSSGLightmapperOptions::sigma
    return self.uglySide.call(
        'ritual_cute_lightmapper_options_get_real', 3)

  @texelsPerUnit.GET
  def _getTexelsPerUnit(self) -> float:
    """
    Reads Qt's data member 'float QSSGLightmapperOptions::texelsPerUnit': how
    fine the map is.
    """
    #  reads the data member float QSSGLightmapperOptions::texelsPerUnit
    return self.uglySide.call(
        'ritual_cute_lightmapper_options_get_real', 4)

  @indirectLightSamples.GET
  def _getIndirectLightSamples(self) -> int:
    """
    Reads Qt's data member 'int
    QSSGLightmapperOptions::indirectLightSamples': how many rays each point
    throws.
    """
    #  reads the data member int QSSGLightmapperOptions::indirectLightSamples
    return self.uglySide.call(
        'ritual_cute_lightmapper_options_get_whole', 0)

  @indirectLightWorkgroupSize.GET
  def _getIndirectLightWorkgroupSize(self) -> int:
    """
    Reads Qt's data member 'int
    QSSGLightmapperOptions::indirectLightWorkgroupSize': how many are
    followed at a time.
    """
    #  reads the data member int
    #      QSSGLightmapperOptions::indirectLightWorkgroupSize
    return self.uglySide.call(
        'ritual_cute_lightmapper_options_get_whole', 1)

  @indirectLightBounces.GET
  def _getIndirectLightBounces(self) -> int:
    """
    Reads Qt's data member 'int
    QSSGLightmapperOptions::indirectLightBounces': how often light is thrown
    back.
    """
    #  reads the data member int QSSGLightmapperOptions::indirectLightBounces
    return self.uglySide.call(
        'ritual_cute_lightmapper_options_get_whole', 2)

  @useAdaptiveBias.GET
  def _getUseAdaptiveBias(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGLightmapperOptions::useAdaptiveBias':
    whether 'bias' follows the surface.
    """
    #  reads the data member bool QSSGLightmapperOptions::useAdaptiveBias
    return self.uglySide.call(
        'ritual_cute_lightmapper_options_get_choice', 0)

  @indirectLightEnabled.GET
  def _getIndirectLightEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGLightmapperOptions::indirectLightEnabled': whether light thrown back
    counts.
    """
    #  reads the data member bool
    #      QSSGLightmapperOptions::indirectLightEnabled
    return self.uglySide.call(
        'ritual_cute_lightmapper_options_get_choice', 1)

  @source.GET
  def _getSource(self) -> str:
    """
    Reads Qt's data member 'QString QSSGLightmapperOptions::source': the file
    the maps are written into.
    """
    #  reads the data member QString QSSGLightmapperOptions::source
    return self.uglySide.call(
        'ritual_cute_lightmapper_options_source')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @opacityThreshold.SET
  def _setOpacityThreshold(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGLightmapperOptions::opacityThreshold'.
    """
    if isinstance(value, bool) or not isinstance(value, (int, float)):
      raise TypeException('opacityThreshold', value, float)
    #  writes the data member float QSSGLightmapperOptions::opacityThreshold
    self.uglySide.call(
        'ritual_cute_lightmapper_options_set_real', 0, float(value))

  @bias.SET
  def _setBias(self, value: float) -> None:
    """Writes Qt's data member 'float QSSGLightmapperOptions::bias'."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
      raise TypeException('bias', value, float)
    #  writes the data member float QSSGLightmapperOptions::bias
    self.uglySide.call(
        'ritual_cute_lightmapper_options_set_real', 1, float(value))

  @indirectLightFactor.SET
  def _setIndirectLightFactor(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QSSGLightmapperOptions::indirectLightFactor'.
    """
    if isinstance(value, bool) or not isinstance(value, (int, float)):
      raise TypeException('indirectLightFactor', value, float)
    #  writes the data member float
    #      QSSGLightmapperOptions::indirectLightFactor
    self.uglySide.call(
        'ritual_cute_lightmapper_options_set_real', 2, float(value))

  @sigma.SET
  def _setSigma(self, value: float) -> None:
    """Writes Qt's data member 'float QSSGLightmapperOptions::sigma'."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
      raise TypeException('sigma', value, float)
    #  writes the data member float QSSGLightmapperOptions::sigma
    self.uglySide.call(
        'ritual_cute_lightmapper_options_set_real', 3, float(value))

  @texelsPerUnit.SET
  def _setTexelsPerUnit(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGLightmapperOptions::texelsPerUnit'.
    """
    if isinstance(value, bool) or not isinstance(value, (int, float)):
      raise TypeException('texelsPerUnit', value, float)
    #  writes the data member float QSSGLightmapperOptions::texelsPerUnit
    self.uglySide.call(
        'ritual_cute_lightmapper_options_set_real', 4, float(value))

  @indirectLightSamples.SET
  def _setIndirectLightSamples(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSSGLightmapperOptions::indirectLightSamples'.
    """
    if isinstance(value, bool) or not isinstance(value, int):
      raise TypeException('indirectLightSamples', value, int)
    #  writes the data member int
    #      QSSGLightmapperOptions::indirectLightSamples
    self.uglySide.call(
        'ritual_cute_lightmapper_options_set_whole', 0, value)

  @indirectLightWorkgroupSize.SET
  def _setIndirectLightWorkgroupSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSSGLightmapperOptions::indirectLightWorkgroupSize'.
    """
    if isinstance(value, bool) or not isinstance(value, int):
      raise TypeException('indirectLightWorkgroupSize', value, int)
    #  writes the data member int
    #      QSSGLightmapperOptions::indirectLightWorkgroupSize
    self.uglySide.call(
        'ritual_cute_lightmapper_options_set_whole', 1, value)

  @indirectLightBounces.SET
  def _setIndirectLightBounces(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSSGLightmapperOptions::indirectLightBounces'.
    """
    if isinstance(value, bool) or not isinstance(value, int):
      raise TypeException('indirectLightBounces', value, int)
    #  writes the data member int
    #      QSSGLightmapperOptions::indirectLightBounces
    self.uglySide.call(
        'ritual_cute_lightmapper_options_set_whole', 2, value)

  @useAdaptiveBias.SET
  def _setUseAdaptiveBias(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGLightmapperOptions::useAdaptiveBias'.
    """
    if not isinstance(value, bool):
      raise TypeException('useAdaptiveBias', value, bool)
    #  writes the data member bool QSSGLightmapperOptions::useAdaptiveBias
    self.uglySide.call(
        'ritual_cute_lightmapper_options_set_choice', 0, value)

  @indirectLightEnabled.SET
  def _setIndirectLightEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGLightmapperOptions::indirectLightEnabled'.
    """
    if not isinstance(value, bool):
      raise TypeException('indirectLightEnabled', value, bool)
    #  writes the data member bool
    #      QSSGLightmapperOptions::indirectLightEnabled
    self.uglySide.call(
        'ritual_cute_lightmapper_options_set_choice', 1, value)

  @source.SET
  def _setSource(self, value: str) -> None:
    """Writes Qt's data member 'QString QSSGLightmapperOptions::source'."""
    if not isinstance(value, str):
      raise TypeException('source', value, str)
    #  writes the data member QString QSSGLightmapperOptions::source
    self.uglySide.call(
        'ritual_cute_lightmapper_options_set_source', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGLightmapperOptions:
    """Gives a new one made by C++'s copy constructor, holding what this one
    holds."""
    return QSSGLightmapperOptions(self)

  def __deepcopy__(self, memo: dict) -> QSSGLightmapperOptions:
    """As '__copy__': C++ copies it whole."""
    return QSSGLightmapperOptions(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """Notes the making of one as Qt begins it, which C++ makes at the
    first use."""
    #  QSSGLightmapperOptions::QSSGLightmapperOptions()
    self._noteCreation(QSSGLightmapperOptions, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_cute_lightmapper_options_make'))

  @overload(THIS)
  def __init__(self, other: QSSGLightmapperOptions) -> None:
    """Makes a copy of what another one holds now."""
    #  QSSGLightmapperOptions::QSSGLightmapperOptions(const
    #      QSSGLightmapperOptions &other)
    self._noteCreation(QSSGLightmapperOptions, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_cute_lightmapper_options_copy', self._valueOf(other)))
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
