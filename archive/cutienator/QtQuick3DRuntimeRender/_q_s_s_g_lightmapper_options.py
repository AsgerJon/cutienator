"""
QSSGLightmapperOptions binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssglightmapper.h,
#  Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QSSGLightmapperOptions(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGLightmapperOptions: a plain Python object
  standing in front of one C++ QSSGLightmapperOptions.

  C++ hands a QSSGLightmapperOptions around as a copy, so every C++
  QSSGLightmapperOptions behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGLightmapperOptions yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QSSGLightmapperOptions
  that Python can read are attributes, 11 in all: 'opacityThreshold', 'bias',
  'useAdaptiveBias', 'indirectLightEnabled', 'indirectLightSamples',
  'indirectLightWorkgroupSize', 'indirectLightBounces',
  'indirectLightFactor', 'source', 'sigma', 'texelsPerUnit'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGLightmapperOptions::~QSSGLightmapperOptions()': the destructor:
    Python removes its C++ QSSGLightmapperOptions by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QSSGLightmapperOptions is created at the first use, not by
    'QSSGLightmapperOptions(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGLightmapperOptions back gives a copy the ritual
    made for Python, in a new cute QSSGLightmapperOptions.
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

  #  Qt's '~QSSGLightmapperOptions()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGLightmapperOptions behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QSSGLightmapperOptionsD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGLightmapperOptions, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  opacityThreshold = Field()
  bias = Field()
  useAdaptiveBias = Field()
  indirectLightEnabled = Field()
  indirectLightSamples = Field()
  indirectLightWorkgroupSize = Field()
  indirectLightBounces = Field()
  indirectLightFactor = Field()
  source = Field()
  sigma = Field()
  texelsPerUnit = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @opacityThreshold.GET
  def _getOpacityThreshold(self) -> float:
    """
    Reads Qt's data member 'float QSSGLightmapperOptions::opacityThreshold'.
    """
    #  reads the data member float QSSGLightmapperOptions::opacityThreshold
    return self.uglySide.call(
        'ritual_get_22QSSGLightmapperOptions16opacityThreshold',
    )

  @bias.GET
  def _getBias(self) -> float:
    """
    Reads Qt's data member 'float QSSGLightmapperOptions::bias'.
    """
    #  reads the data member float QSSGLightmapperOptions::bias
    return self.uglySide.call('ritual_get_22QSSGLightmapperOptions4bias')

  @useAdaptiveBias.GET
  def _getUseAdaptiveBias(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGLightmapperOptions::useAdaptiveBias'.
    """
    #  reads the data member bool QSSGLightmapperOptions::useAdaptiveBias
    return self.uglySide.call(
        'ritual_get_22QSSGLightmapperOptions15useAdaptiveBias',
    )

  @indirectLightEnabled.GET
  def _getIndirectLightEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGLightmapperOptions::indirectLightEnabled'.
    """
    #  reads the data member bool
    #      QSSGLightmapperOptions::indirectLightEnabled
    return self.uglySide.call(
        'ritual_get_22QSSGLightmapperOptions20indirectLightEnabled',
    )

  @indirectLightSamples.GET
  def _getIndirectLightSamples(self) -> int:
    """
    Reads Qt's data member 'int
    QSSGLightmapperOptions::indirectLightSamples'.
    """
    #  reads the data member int QSSGLightmapperOptions::indirectLightSamples
    return self.uglySide.call(
        'ritual_get_22QSSGLightmapperOptions20indirectLightSamples',
    )

  @indirectLightWorkgroupSize.GET
  def _getIndirectLightWorkgroupSize(self) -> int:
    """
    Reads Qt's data member 'int
    QSSGLightmapperOptions::indirectLightWorkgroupSize'.
    """
    #  reads the data member int
    #      QSSGLightmapperOptions::indirectLightWorkgroupSize
    return self.uglySide.call(
        'ritual_get_22QSSGLightmapperOptions26indirectLightWorkgroupSize',
    )

  @indirectLightBounces.GET
  def _getIndirectLightBounces(self) -> int:
    """
    Reads Qt's data member 'int
    QSSGLightmapperOptions::indirectLightBounces'.
    """
    #  reads the data member int QSSGLightmapperOptions::indirectLightBounces
    return self.uglySide.call(
        'ritual_get_22QSSGLightmapperOptions20indirectLightBounces',
    )

  @indirectLightFactor.GET
  def _getIndirectLightFactor(self) -> float:
    """
    Reads Qt's data member 'float
    QSSGLightmapperOptions::indirectLightFactor'.
    """
    #  reads the data member float
    #      QSSGLightmapperOptions::indirectLightFactor
    return self.uglySide.call(
        'ritual_get_22QSSGLightmapperOptions19indirectLightFactor',
    )

  @source.GET
  def _getSource(self) -> str:
    """
    Reads Qt's data member 'QString QSSGLightmapperOptions::source'.
    """
    #  reads the data member QString QSSGLightmapperOptions::source
    return self.uglySide.call('ritual_get_22QSSGLightmapperOptions6source')

  @sigma.GET
  def _getSigma(self) -> float:
    """
    Reads Qt's data member 'float QSSGLightmapperOptions::sigma'.
    """
    #  reads the data member float QSSGLightmapperOptions::sigma
    return self.uglySide.call('ritual_get_22QSSGLightmapperOptions5sigma')

  @texelsPerUnit.GET
  def _getTexelsPerUnit(self) -> float:
    """
    Reads Qt's data member 'float QSSGLightmapperOptions::texelsPerUnit'.
    """
    #  reads the data member float QSSGLightmapperOptions::texelsPerUnit
    return self.uglySide.call(
        'ritual_get_22QSSGLightmapperOptions13texelsPerUnit',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @opacityThreshold.SET
  def _setOpacityThreshold(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGLightmapperOptions::opacityThreshold'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('opacityThreshold', value, int, float)
    #  writes the data member float QSSGLightmapperOptions::opacityThreshold
    self.uglySide.call(
        'ritual_set_22QSSGLightmapperOptions16opacityThreshold', value,
    )

  @bias.SET
  def _setBias(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGLightmapperOptions::bias'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('bias', value, int, float)
    #  writes the data member float QSSGLightmapperOptions::bias
    self.uglySide.call('ritual_set_22QSSGLightmapperOptions4bias', value)

  @useAdaptiveBias.SET
  def _setUseAdaptiveBias(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGLightmapperOptions::useAdaptiveBias'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('useAdaptiveBias', value, bool)
    #  writes the data member bool QSSGLightmapperOptions::useAdaptiveBias
    self.uglySide.call(
        'ritual_set_22QSSGLightmapperOptions15useAdaptiveBias', value,
    )

  @indirectLightEnabled.SET
  def _setIndirectLightEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGLightmapperOptions::indirectLightEnabled'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('indirectLightEnabled', value, bool)
    #  writes the data member bool
    #      QSSGLightmapperOptions::indirectLightEnabled
    self.uglySide.call(
        'ritual_set_22QSSGLightmapperOptions20indirectLightEnabled', value,
    )

  @indirectLightSamples.SET
  def _setIndirectLightSamples(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSSGLightmapperOptions::indirectLightSamples'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('indirectLightSamples', value, int)
    #  writes the data member int
    #      QSSGLightmapperOptions::indirectLightSamples
    self.uglySide.call(
        'ritual_set_22QSSGLightmapperOptions20indirectLightSamples', value,
    )

  @indirectLightWorkgroupSize.SET
  def _setIndirectLightWorkgroupSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSSGLightmapperOptions::indirectLightWorkgroupSize'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('indirectLightWorkgroupSize', value, int)
    #  writes the data member int
    #      QSSGLightmapperOptions::indirectLightWorkgroupSize
    self.uglySide.call(
        'ritual_set_22QSSGLightmapperOptions26indirectLightWorkgroupSize',
        value,
    )

  @indirectLightBounces.SET
  def _setIndirectLightBounces(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSSGLightmapperOptions::indirectLightBounces'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('indirectLightBounces', value, int)
    #  writes the data member int
    #      QSSGLightmapperOptions::indirectLightBounces
    self.uglySide.call(
        'ritual_set_22QSSGLightmapperOptions20indirectLightBounces', value,
    )

  @indirectLightFactor.SET
  def _setIndirectLightFactor(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QSSGLightmapperOptions::indirectLightFactor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('indirectLightFactor', value, int, float)
    #  writes the data member float
    #      QSSGLightmapperOptions::indirectLightFactor
    self.uglySide.call(
        'ritual_set_22QSSGLightmapperOptions19indirectLightFactor', value,
    )

  @source.SET
  def _setSource(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSSGLightmapperOptions::source'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('source', value, str)
    #  writes the data member QString QSSGLightmapperOptions::source
    self.uglySide.call('ritual_set_22QSSGLightmapperOptions6source', value)

  @sigma.SET
  def _setSigma(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGLightmapperOptions::sigma'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('sigma', value, int, float)
    #  writes the data member float QSSGLightmapperOptions::sigma
    self.uglySide.call('ritual_set_22QSSGLightmapperOptions5sigma', value)

  @texelsPerUnit.SET
  def _setTexelsPerUnit(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGLightmapperOptions::texelsPerUnit'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('texelsPerUnit', value, int, float)
    #  writes the data member float QSSGLightmapperOptions::texelsPerUnit
    self.uglySide.call(
        'ritual_set_22QSSGLightmapperOptions13texelsPerUnit', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGLightmapperOptions:
    """
    Gives a new QSSGLightmapperOptions made by Qt's copy constructor: a C++
    QSSGLightmapperOptions of its own, which Python owns, holding what this
    one holds.
    """
    return QSSGLightmapperOptions(self)

  def __deepcopy__(self, memo: dict) -> QSSGLightmapperOptions:
    """As '__copy__': C++ copies a QSSGLightmapperOptions whole."""
    return QSSGLightmapperOptions(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGLightmapperOptions::QSSGLightmapperOptions()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglightmapperoptions.html#QSSGLightmapperOptions
    """
    #  QSSGLightmapperOptions::QSSGLightmapperOptions()
    self._noteCreation(QSSGLightmapperOptions, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN22QSSGLightmapperOptionsC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGLightmapperOptions) -> None:
    """
    Notes what was given, for Qt's
    'QSSGLightmapperOptions::QSSGLightmapperOptions(const
    QSSGLightmapperOptions &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglightmapperoptions.html#QSSGLightmapperOptions

    Parameters
    ----------

    other : QSSGLightmapperOptions
      Passed on as a value: Qt reads the C++ QSSGLightmapperOptions, which
      stays Python's own.
    """
    #  QSSGLightmapperOptions::QSSGLightmapperOptions(const
    #      QSSGLightmapperOptions &other)
    self._noteCreation(QSSGLightmapperOptions, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN22QSSGLightmapperOptionsC1ERKS_',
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
