"""
QSSGRhiSamplerDescription binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrhicontext.h,
#  Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtGui import QRhiSampler


class QSSGRhiSamplerDescription(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRhiSamplerDescription: a plain Python object
  standing in front of one C++ QSSGRhiSamplerDescription.

  C++ hands a QSSGRhiSamplerDescription around as a copy, so every C++
  QSSGRhiSamplerDescription behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGRhiSamplerDescription yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGRhiSamplerDescription that Python can read are attributes, 6 in all:
  'minFilter', 'magFilter', 'mipmap', 'hTiling', 'vTiling', 'zTiling'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRhiSamplerDescription::~QSSGRhiSamplerDescription()': the
    destructor: Python removes its C++ QSSGRhiSamplerDescription by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QSSGRhiSamplerDescription is created at the first use, not by
    'QSSGRhiSamplerDescription(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGRhiSamplerDescription back gives a copy the
    ritual made for Python, in a new cute QSSGRhiSamplerDescription.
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

  #  Qt's '~QSSGRhiSamplerDescription()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGRhiSamplerDescription behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN25QSSGRhiSamplerDescriptionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRhiSamplerDescription, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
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
    QSSGRhiSamplerDescription::minFilter'.
    """
    #  reads the data member QRhiSampler::Filter
    #      QSSGRhiSamplerDescription::minFilter
    return QRhiSampler.Filter(self.uglySide.call(
        'ritual_get_25QSSGRhiSamplerDescription9minFilter',
    ))

  @magFilter.GET
  def _getMagFilter(self) -> QRhiSampler.Filter:
    """
    Reads Qt's data member 'QRhiSampler::Filter
    QSSGRhiSamplerDescription::magFilter'.
    """
    #  reads the data member QRhiSampler::Filter
    #      QSSGRhiSamplerDescription::magFilter
    return QRhiSampler.Filter(self.uglySide.call(
        'ritual_get_25QSSGRhiSamplerDescription9magFilter',
    ))

  @mipmap.GET
  def _getMipmap(self) -> QRhiSampler.Filter:
    """
    Reads Qt's data member 'QRhiSampler::Filter
    QSSGRhiSamplerDescription::mipmap'.
    """
    #  reads the data member QRhiSampler::Filter
    #      QSSGRhiSamplerDescription::mipmap
    return QRhiSampler.Filter(self.uglySide.call(
        'ritual_get_25QSSGRhiSamplerDescription6mipmap',
    ))

  @hTiling.GET
  def _getHTiling(self) -> QRhiSampler.AddressMode:
    """
    Reads Qt's data member 'QRhiSampler::AddressMode
    QSSGRhiSamplerDescription::hTiling'.
    """
    #  reads the data member QRhiSampler::AddressMode
    #      QSSGRhiSamplerDescription::hTiling
    return QRhiSampler.AddressMode(self.uglySide.call(
        'ritual_get_25QSSGRhiSamplerDescription7hTiling',
    ))

  @vTiling.GET
  def _getVTiling(self) -> QRhiSampler.AddressMode:
    """
    Reads Qt's data member 'QRhiSampler::AddressMode
    QSSGRhiSamplerDescription::vTiling'.
    """
    #  reads the data member QRhiSampler::AddressMode
    #      QSSGRhiSamplerDescription::vTiling
    return QRhiSampler.AddressMode(self.uglySide.call(
        'ritual_get_25QSSGRhiSamplerDescription7vTiling',
    ))

  @zTiling.GET
  def _getZTiling(self) -> QRhiSampler.AddressMode:
    """
    Reads Qt's data member 'QRhiSampler::AddressMode
    QSSGRhiSamplerDescription::zTiling'.
    """
    #  reads the data member QRhiSampler::AddressMode
    #      QSSGRhiSamplerDescription::zTiling
    return QRhiSampler.AddressMode(self.uglySide.call(
        'ritual_get_25QSSGRhiSamplerDescription7zTiling',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @minFilter.SET
  def _setMinFilter(self, value: QRhiSampler.Filter) -> None:
    """
    Writes Qt's data member 'QRhiSampler::Filter
    QSSGRhiSamplerDescription::minFilter'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiSampler.Filter):
      raise TypeException('minFilter', value, QRhiSampler.Filter)
    #  writes the data member QRhiSampler::Filter
    #      QSSGRhiSamplerDescription::minFilter
    self.uglySide.call(
        'ritual_set_25QSSGRhiSamplerDescription9minFilter', value.value,
    )

  @magFilter.SET
  def _setMagFilter(self, value: QRhiSampler.Filter) -> None:
    """
    Writes Qt's data member 'QRhiSampler::Filter
    QSSGRhiSamplerDescription::magFilter'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiSampler.Filter):
      raise TypeException('magFilter', value, QRhiSampler.Filter)
    #  writes the data member QRhiSampler::Filter
    #      QSSGRhiSamplerDescription::magFilter
    self.uglySide.call(
        'ritual_set_25QSSGRhiSamplerDescription9magFilter', value.value,
    )

  @mipmap.SET
  def _setMipmap(self, value: QRhiSampler.Filter) -> None:
    """
    Writes Qt's data member 'QRhiSampler::Filter
    QSSGRhiSamplerDescription::mipmap'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QRhiSampler.Filter):
      raise TypeException('mipmap', value, QRhiSampler.Filter)
    #  writes the data member QRhiSampler::Filter
    #      QSSGRhiSamplerDescription::mipmap
    self.uglySide.call(
        'ritual_set_25QSSGRhiSamplerDescription6mipmap', value.value,
    )

  @hTiling.SET
  def _setHTiling(self, value: QRhiSampler.AddressMode) -> None:
    """
    Writes Qt's data member 'QRhiSampler::AddressMode
    QSSGRhiSamplerDescription::hTiling'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiSampler.AddressMode):
      raise TypeException('hTiling', value, QRhiSampler.AddressMode)
    #  writes the data member QRhiSampler::AddressMode
    #      QSSGRhiSamplerDescription::hTiling
    self.uglySide.call(
        'ritual_set_25QSSGRhiSamplerDescription7hTiling', value.value,
    )

  @vTiling.SET
  def _setVTiling(self, value: QRhiSampler.AddressMode) -> None:
    """
    Writes Qt's data member 'QRhiSampler::AddressMode
    QSSGRhiSamplerDescription::vTiling'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiSampler.AddressMode):
      raise TypeException('vTiling', value, QRhiSampler.AddressMode)
    #  writes the data member QRhiSampler::AddressMode
    #      QSSGRhiSamplerDescription::vTiling
    self.uglySide.call(
        'ritual_set_25QSSGRhiSamplerDescription7vTiling', value.value,
    )

  @zTiling.SET
  def _setZTiling(self, value: QRhiSampler.AddressMode) -> None:
    """
    Writes Qt's data member 'QRhiSampler::AddressMode
    QSSGRhiSamplerDescription::zTiling'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiSampler.AddressMode):
      raise TypeException('zTiling', value, QRhiSampler.AddressMode)
    #  writes the data member QRhiSampler::AddressMode
    #      QSSGRhiSamplerDescription::zTiling
    self.uglySide.call(
        'ritual_set_25QSSGRhiSamplerDescription7zTiling', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGRhiSamplerDescription:
    """
    Gives a new QSSGRhiSamplerDescription made by Qt's copy constructor: a
    C++ QSSGRhiSamplerDescription of its own, which Python owns, holding what
    this one holds.
    """
    return QSSGRhiSamplerDescription(self)

  def __deepcopy__(self, memo: dict) -> QSSGRhiSamplerDescription:
    """As '__copy__': C++ copies a QSSGRhiSamplerDescription whole."""
    return QSSGRhiSamplerDescription(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRhiSamplerDescription::QSSGRhiSamplerDescription()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhisamplerdescription.html
    """
    #  QSSGRhiSamplerDescription::QSSGRhiSamplerDescription()
    self._noteCreation(QSSGRhiSamplerDescription, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN25QSSGRhiSamplerDescriptionC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGRhiSamplerDescription) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRhiSamplerDescription::QSSGRhiSamplerDescription(const
    QSSGRhiSamplerDescription &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhisamplerdescription.html

    Parameters
    ----------

    other : QSSGRhiSamplerDescription
      Passed on as a value: Qt reads the C++ QSSGRhiSamplerDescription, which
      stays Python's own.
    """
    #  QSSGRhiSamplerDescription::QSSGRhiSamplerDescription(const
    #      QSSGRhiSamplerDescription &other)
    self._noteCreation(QSSGRhiSamplerDescription, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN25QSSGRhiSamplerDescriptionC1ERKS_',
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
