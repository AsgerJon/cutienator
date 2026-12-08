"""
QSSGShaderDirectionalLightData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGShaderDirectionalLightData to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QSSGShaderDirectionalLightData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGShaderDirectionalLightData: a plain Python object
  standing in front of one C++ QSSGShaderDirectionalLightData.

  C++ hands a QSSGShaderDirectionalLightData around as a copy, so every C++
  QSSGShaderDirectionalLightData behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QSSGShaderDirectionalLightData yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGShaderDirectionalLightData that Python can read are attributes, 9 in
  all: 'shadowBias', 'shadowFactor', 'enableShadows', 'lightmapState',
  'shadowPcfSamples', 'csmNumSplits', 'shadowPcfFactor', 'shadowMapFar',
  'csmBlendRatio'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGShaderDirectionalLightData::~QSSGShaderDirectionalLightData()':
    the destructor: Python removes its C++ QSSGShaderDirectionalLightData by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGShaderDirectionalLightData is created at the first use, not
    by 'QSSGShaderDirectionalLightData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGShaderDirectionalLightData back gives a copy the
    ritual made for Python, in a new cute QSSGShaderDirectionalLightData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGShaderDirectionalLightData'

  #  Qt's '~QSSGShaderDirectionalLightData()'. Naming it makes this a value
  #  class: Python owns every C++ QSSGShaderDirectionalLightData behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN30QSSGShaderDirectionalLightDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGShaderDirectionalLightData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  shadowBias = Field()
  shadowFactor = Field()
  enableShadows = Field()
  lightmapState = Field()
  shadowPcfSamples = Field()
  csmNumSplits = Field()
  shadowPcfFactor = Field()
  shadowMapFar = Field()
  csmBlendRatio = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @shadowBias.GET
  def _getShadowBias(self) -> float:
    """
    Reads Qt's data member 'float
    QSSGShaderDirectionalLightData::shadowBias'.
    """
    #  reads the data member float QSSGShaderDirectionalLightData::shadowBias
    return self.uglySide.call(
        'ritual_get_30QSSGShaderDirectionalLightData10shadowBias',
    )

  @shadowFactor.GET
  def _getShadowFactor(self) -> float:
    """
    Reads Qt's data member 'float
    QSSGShaderDirectionalLightData::shadowFactor'.
    """
    #  reads the data member float
    #      QSSGShaderDirectionalLightData::shadowFactor
    return self.uglySide.call(
        'ritual_get_30QSSGShaderDirectionalLightData12shadowFactor',
    )

  @enableShadows.GET
  def _getEnableShadows(self) -> float:
    """
    Reads Qt's data member 'float
    QSSGShaderDirectionalLightData::enableShadows'.
    """
    #  reads the data member float
    #      QSSGShaderDirectionalLightData::enableShadows
    return self.uglySide.call(
        'ritual_get_30QSSGShaderDirectionalLightData13enableShadows',
    )

  @lightmapState.GET
  def _getLightmapState(self) -> int:
    """
    Reads Qt's data member 'quint32
    QSSGShaderDirectionalLightData::lightmapState'.
    """
    #  reads the data member quint32
    #      QSSGShaderDirectionalLightData::lightmapState
    return self.uglySide.call(
        'ritual_get_30QSSGShaderDirectionalLightData13lightmapState',
    )

  @shadowPcfSamples.GET
  def _getShadowPcfSamples(self) -> int:
    """
    Reads Qt's data member 'quint32
    QSSGShaderDirectionalLightData::shadowPcfSamples'.
    """
    #  reads the data member quint32
    #      QSSGShaderDirectionalLightData::shadowPcfSamples
    return self.uglySide.call(
        'ritual_get_30QSSGShaderDirectionalLightData16shadowPcfSamples',
    )

  @csmNumSplits.GET
  def _getCsmNumSplits(self) -> int:
    """
    Reads Qt's data member 'quint32
    QSSGShaderDirectionalLightData::csmNumSplits'.
    """
    #  reads the data member quint32
    #      QSSGShaderDirectionalLightData::csmNumSplits
    return self.uglySide.call(
        'ritual_get_30QSSGShaderDirectionalLightData12csmNumSplits',
    )

  @shadowPcfFactor.GET
  def _getShadowPcfFactor(self) -> float:
    """
    Reads Qt's data member 'float
    QSSGShaderDirectionalLightData::shadowPcfFactor'.
    """
    #  reads the data member float
    #      QSSGShaderDirectionalLightData::shadowPcfFactor
    return self.uglySide.call(
        'ritual_get_30QSSGShaderDirectionalLightData15shadowPcfFactor',
    )

  @shadowMapFar.GET
  def _getShadowMapFar(self) -> float:
    """
    Reads Qt's data member 'float
    QSSGShaderDirectionalLightData::shadowMapFar'.
    """
    #  reads the data member float
    #      QSSGShaderDirectionalLightData::shadowMapFar
    return self.uglySide.call(
        'ritual_get_30QSSGShaderDirectionalLightData12shadowMapFar',
    )

  @csmBlendRatio.GET
  def _getCsmBlendRatio(self) -> float:
    """
    Reads Qt's data member 'float
    QSSGShaderDirectionalLightData::csmBlendRatio'.
    """
    #  reads the data member float
    #      QSSGShaderDirectionalLightData::csmBlendRatio
    return self.uglySide.call(
        'ritual_get_30QSSGShaderDirectionalLightData13csmBlendRatio',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @shadowBias.SET
  def _setShadowBias(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QSSGShaderDirectionalLightData::shadowBias'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('shadowBias', value, int, float)
    #  writes the data member float
    #      QSSGShaderDirectionalLightData::shadowBias
    self.uglySide.call(
        'ritual_set_30QSSGShaderDirectionalLightData10shadowBias', value,
    )

  @shadowFactor.SET
  def _setShadowFactor(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QSSGShaderDirectionalLightData::shadowFactor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('shadowFactor', value, int, float)
    #  writes the data member float
    #      QSSGShaderDirectionalLightData::shadowFactor
    self.uglySide.call(
        'ritual_set_30QSSGShaderDirectionalLightData12shadowFactor', value,
    )

  @enableShadows.SET
  def _setEnableShadows(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QSSGShaderDirectionalLightData::enableShadows'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('enableShadows', value, int, float)
    #  writes the data member float
    #      QSSGShaderDirectionalLightData::enableShadows
    self.uglySide.call(
        'ritual_set_30QSSGShaderDirectionalLightData13enableShadows', value,
    )

  @lightmapState.SET
  def _setLightmapState(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QSSGShaderDirectionalLightData::lightmapState'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lightmapState', value, int)
    #  writes the data member quint32
    #      QSSGShaderDirectionalLightData::lightmapState
    self.uglySide.call(
        'ritual_set_30QSSGShaderDirectionalLightData13lightmapState', value,
    )

  @shadowPcfSamples.SET
  def _setShadowPcfSamples(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QSSGShaderDirectionalLightData::shadowPcfSamples'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('shadowPcfSamples', value, int)
    #  writes the data member quint32
    #      QSSGShaderDirectionalLightData::shadowPcfSamples
    self.uglySide.call(
        'ritual_set_30QSSGShaderDirectionalLightData16shadowPcfSamples',
        value,
    )

  @csmNumSplits.SET
  def _setCsmNumSplits(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QSSGShaderDirectionalLightData::csmNumSplits'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('csmNumSplits', value, int)
    #  writes the data member quint32
    #      QSSGShaderDirectionalLightData::csmNumSplits
    self.uglySide.call(
        'ritual_set_30QSSGShaderDirectionalLightData12csmNumSplits', value,
    )

  @shadowPcfFactor.SET
  def _setShadowPcfFactor(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QSSGShaderDirectionalLightData::shadowPcfFactor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('shadowPcfFactor', value, int, float)
    #  writes the data member float
    #      QSSGShaderDirectionalLightData::shadowPcfFactor
    self.uglySide.call(
        'ritual_set_30QSSGShaderDirectionalLightData15shadowPcfFactor',
        value,
    )

  @shadowMapFar.SET
  def _setShadowMapFar(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QSSGShaderDirectionalLightData::shadowMapFar'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('shadowMapFar', value, int, float)
    #  writes the data member float
    #      QSSGShaderDirectionalLightData::shadowMapFar
    self.uglySide.call(
        'ritual_set_30QSSGShaderDirectionalLightData12shadowMapFar', value,
    )

  @csmBlendRatio.SET
  def _setCsmBlendRatio(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QSSGShaderDirectionalLightData::csmBlendRatio'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('csmBlendRatio', value, int, float)
    #  writes the data member float
    #      QSSGShaderDirectionalLightData::csmBlendRatio
    self.uglySide.call(
        'ritual_set_30QSSGShaderDirectionalLightData13csmBlendRatio', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGShaderDirectionalLightData:
    """
    Gives a new QSSGShaderDirectionalLightData made by Qt's copy constructor:
    a C++ QSSGShaderDirectionalLightData of its own, which Python owns,
    holding what this one holds.
    """
    return QSSGShaderDirectionalLightData(self)

  def __deepcopy__(self, memo: dict) -> QSSGShaderDirectionalLightData:
    """As '__copy__': C++ copies a QSSGShaderDirectionalLightData whole."""
    return QSSGShaderDirectionalLightData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGShaderDirectionalLightData::QSSGShaderDirectionalLightData()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderdirectionallightdata.html
    """
    #  QSSGShaderDirectionalLightData::QSSGShaderDirectionalLightData()
    self._noteCreation(
        QSSGShaderDirectionalLightData, lambda: Rituals.callFrom(
            'QtQuick3DRuntimeRender',
            'ritual_ZN30QSSGShaderDirectionalLightDataC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QSSGShaderDirectionalLightData) -> None:
    """
    Notes what was given, for Qt's
    'QSSGShaderDirectionalLightData::QSSGShaderDirectionalLightData(const
    QSSGShaderDirectionalLightData &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderdirectionallightdata.html

    Parameters
    ----------

    other : QSSGShaderDirectionalLightData
      Passed on as a value: Qt reads the C++ QSSGShaderDirectionalLightData,
      which stays Python's own.
    """
    #  QSSGShaderDirectionalLightData::QSSGShaderDirectionalLightData(const
    #      QSSGShaderDirectionalLightData &other)
    self._noteCreation(
        QSSGShaderDirectionalLightData, lambda: Rituals.callFrom(
            'QtQuick3DRuntimeRender',
            'ritual_ZN30QSSGShaderDirectionalLightDataC1ERKS_',
            self._valueOf(other),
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
