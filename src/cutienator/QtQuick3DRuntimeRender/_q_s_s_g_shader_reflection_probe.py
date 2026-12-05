"""
QSSGShaderReflectionProbe binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderableobjects_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGShaderReflectionProbe to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QSSGShaderReflectionProbe(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGShaderReflectionProbe: a plain Python object
  standing in front of one C++ QSSGShaderReflectionProbe.

  C++ hands a QSSGShaderReflectionProbe around as a copy, so every C++
  QSSGShaderReflectionProbe behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGShaderReflectionProbe yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGShaderReflectionProbe that Python can read are attributes, 5 in all:
  'probeCubeMapCenter', 'probeBoxMax', 'probeBoxMin', 'enabled',
  'parallaxCorrection'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGShaderReflectionProbe::~QSSGShaderReflectionProbe()': the
    destructor: Python removes its C++ QSSGShaderReflectionProbe by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QSSGShaderReflectionProbe is created at the first use, not by
    'QSSGShaderReflectionProbe(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGShaderReflectionProbe back gives a copy the
    ritual made for Python, in a new cute QSSGShaderReflectionProbe.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGShaderReflectionProbe'

  #  Qt's '~QSSGShaderReflectionProbe()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGShaderReflectionProbe behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN25QSSGShaderReflectionProbeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGShaderReflectionProbe, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  probeCubeMapCenter = Field()
  probeBoxMax = Field()
  probeBoxMin = Field()
  enabled = Field()
  parallaxCorrection = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @probeCubeMapCenter.GET
  def _getProbeCubeMapCenter(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    QSSGShaderReflectionProbe::probeCubeMapCenter' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSSGShaderReflectionProbe. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D
    #      QSSGShaderReflectionProbe::probeCubeMapCenter
    address = self.uglySide.call(
        'ritual_get_25QSSGShaderReflectionProbe18probeCubeMapCenter',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @probeBoxMax.GET
  def _getProbeBoxMax(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QSSGShaderReflectionProbe::probeBoxMax'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSSGShaderReflectionProbe. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVector3D QSSGShaderReflectionProbe::probeBoxMax
    address = self.uglySide.call(
        'ritual_get_25QSSGShaderReflectionProbe11probeBoxMax',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @probeBoxMin.GET
  def _getProbeBoxMin(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QSSGShaderReflectionProbe::probeBoxMin'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSSGShaderReflectionProbe. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVector3D QSSGShaderReflectionProbe::probeBoxMin
    address = self.uglySide.call(
        'ritual_get_25QSSGShaderReflectionProbe11probeBoxMin',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @enabled.GET
  def _getEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGShaderReflectionProbe::enabled'.
    """
    #  reads the data member bool QSSGShaderReflectionProbe::enabled
    return self.uglySide.call(
        'ritual_get_25QSSGShaderReflectionProbe7enabled',
    )

  @parallaxCorrection.GET
  def _getParallaxCorrection(self) -> int:
    """
    Reads Qt's data member 'int
    QSSGShaderReflectionProbe::parallaxCorrection'.
    """
    #  reads the data member int
    #      QSSGShaderReflectionProbe::parallaxCorrection
    return self.uglySide.call(
        'ritual_get_25QSSGShaderReflectionProbe18parallaxCorrection',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @probeCubeMapCenter.SET
  def _setProbeCubeMapCenter(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QSSGShaderReflectionProbe::probeCubeMapCenter'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('probeCubeMapCenter', value, QVector3D)
    #  writes the data member QVector3D
    #      QSSGShaderReflectionProbe::probeCubeMapCenter
    self.uglySide.call(
        'ritual_set_25QSSGShaderReflectionProbe18probeCubeMapCenter',
        self._valueOf(value),
    )

  @probeBoxMax.SET
  def _setProbeBoxMax(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QSSGShaderReflectionProbe::probeBoxMax'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('probeBoxMax', value, QVector3D)
    #  writes the data member QVector3D
    #      QSSGShaderReflectionProbe::probeBoxMax
    self.uglySide.call(
        'ritual_set_25QSSGShaderReflectionProbe11probeBoxMax',
        self._valueOf(value),
    )

  @probeBoxMin.SET
  def _setProbeBoxMin(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QSSGShaderReflectionProbe::probeBoxMin'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('probeBoxMin', value, QVector3D)
    #  writes the data member QVector3D
    #      QSSGShaderReflectionProbe::probeBoxMin
    self.uglySide.call(
        'ritual_set_25QSSGShaderReflectionProbe11probeBoxMin',
        self._valueOf(value),
    )

  @enabled.SET
  def _setEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGShaderReflectionProbe::enabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('enabled', value, bool)
    #  writes the data member bool QSSGShaderReflectionProbe::enabled
    self.uglySide.call(
        'ritual_set_25QSSGShaderReflectionProbe7enabled', value,
    )

  @parallaxCorrection.SET
  def _setParallaxCorrection(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSSGShaderReflectionProbe::parallaxCorrection'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('parallaxCorrection', value, int)
    #  writes the data member int
    #      QSSGShaderReflectionProbe::parallaxCorrection
    self.uglySide.call(
        'ritual_set_25QSSGShaderReflectionProbe18parallaxCorrection', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGShaderReflectionProbe:
    """
    Gives a new QSSGShaderReflectionProbe made by Qt's copy constructor: a
    C++ QSSGShaderReflectionProbe of its own, which Python owns, holding what
    this one holds.
    """
    return QSSGShaderReflectionProbe(self)

  def __deepcopy__(self, memo: dict) -> QSSGShaderReflectionProbe:
    """As '__copy__': C++ copies a QSSGShaderReflectionProbe whole."""
    return QSSGShaderReflectionProbe(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGShaderReflectionProbe::QSSGShaderReflectionProbe()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderreflectionprobe.html
    """
    #  QSSGShaderReflectionProbe::QSSGShaderReflectionProbe()
    self._noteCreation(QSSGShaderReflectionProbe, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN25QSSGShaderReflectionProbeC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGShaderReflectionProbe) -> None:
    """
    Notes what was given, for Qt's
    'QSSGShaderReflectionProbe::QSSGShaderReflectionProbe(const
    QSSGShaderReflectionProbe &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgshaderreflectionprobe.html

    Parameters
    ----------

    other : QSSGShaderReflectionProbe
      Passed on as a value: Qt reads the C++ QSSGShaderReflectionProbe, which
      stays Python's own.
    """
    #  QSSGShaderReflectionProbe::QSSGShaderReflectionProbe(const
    #      QSSGShaderReflectionProbe &other)
    self._noteCreation(QSSGShaderReflectionProbe, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN25QSSGShaderReflectionProbeC1ERKS_',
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
