"""
QVkRenderTargetData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qrhivulkan_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QVkRenderTargetData to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QVkRenderTargetData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QVkRenderTargetData: a plain Python object standing
  in front of one C++ QVkRenderTargetData.

  C++ hands a QVkRenderTargetData around as a copy, so every C++
  QVkRenderTargetData behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QVkRenderTargetData yet. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QVkRenderTargetData that
  Python can read are attributes, 11 in all: 'fb', 'rp', 'pixelSize', 'dpr',
  'sampleCount', 'colorAttCount', 'dsAttCount', 'resolveAttCount',
  'dsResolveAttCount', 'shadingRateAttCount', 'multiViewCount'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QVkRenderTargetData::~QVkRenderTargetData()': the destructor:
    Python removes its C++ QVkRenderTargetData by it, and has no other use
    for it.
  - Qt's 'writes the data member VkFramebuffer QVkRenderTargetData::fb': a
    data member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QVkRenderTargetData is created at the first use, not by
    'QVkRenderTargetData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QVkRenderTargetData back gives a copy the ritual made
    for Python, in a new cute QVkRenderTargetData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QVkRenderTargetData'

  #  Qt's '~QVkRenderTargetData()'. Naming it makes this a value class:
  #  Python owns every C++ QVkRenderTargetData behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QVkRenderTargetDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QVkRenderTargetData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  fb = Field()
  rp = Field()
  pixelSize = Field()
  dpr = Field()
  sampleCount = Field()
  colorAttCount = Field()
  dsAttCount = Field()
  resolveAttCount = Field()
  dsResolveAttCount = Field()
  shadingRateAttCount = Field()
  multiViewCount = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fb.GET
  def _getFb(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkFramebuffer QVkRenderTargetData::fb'.
    """
    #  reads the data member VkFramebuffer QVkRenderTargetData::fb
    return self.uglySide.call('ritual_get_19QVkRenderTargetData2fb')

  @rp.GET
  def _getRp(self) -> Optional[QVkRenderPassDescriptor]:
    """
    Reads Qt's data member 'QVkRenderPassDescriptor *
    QVkRenderTargetData::rp'.
    """
    #  reads the data member QVkRenderPassDescriptor *
    #      QVkRenderTargetData::rp
    address = self.uglySide.call('ritual_get_19QVkRenderTargetData2rp')
    from . import QVkRenderPassDescriptor
    return QVkRenderPassDescriptor._cuteAt(address)

  @pixelSize.GET
  def _getPixelSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QVkRenderTargetData::pixelSize' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QVkRenderTargetData. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSize QVkRenderTargetData::pixelSize
    address = self.uglySide.call(
        'ritual_get_19QVkRenderTargetData9pixelSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @dpr.GET
  def _getDpr(self) -> float:
    """
    Reads Qt's data member 'float QVkRenderTargetData::dpr'.
    """
    #  reads the data member float QVkRenderTargetData::dpr
    return self.uglySide.call('ritual_get_19QVkRenderTargetData3dpr')

  @sampleCount.GET
  def _getSampleCount(self) -> int:
    """
    Reads Qt's data member 'int QVkRenderTargetData::sampleCount'.
    """
    #  reads the data member int QVkRenderTargetData::sampleCount
    return self.uglySide.call(
        'ritual_get_19QVkRenderTargetData11sampleCount',
    )

  @colorAttCount.GET
  def _getColorAttCount(self) -> int:
    """
    Reads Qt's data member 'int QVkRenderTargetData::colorAttCount'.
    """
    #  reads the data member int QVkRenderTargetData::colorAttCount
    return self.uglySide.call(
        'ritual_get_19QVkRenderTargetData13colorAttCount',
    )

  @dsAttCount.GET
  def _getDsAttCount(self) -> int:
    """
    Reads Qt's data member 'int QVkRenderTargetData::dsAttCount'.
    """
    #  reads the data member int QVkRenderTargetData::dsAttCount
    return self.uglySide.call('ritual_get_19QVkRenderTargetData10dsAttCount')

  @resolveAttCount.GET
  def _getResolveAttCount(self) -> int:
    """
    Reads Qt's data member 'int QVkRenderTargetData::resolveAttCount'.
    """
    #  reads the data member int QVkRenderTargetData::resolveAttCount
    return self.uglySide.call(
        'ritual_get_19QVkRenderTargetData15resolveAttCount',
    )

  @dsResolveAttCount.GET
  def _getDsResolveAttCount(self) -> int:
    """
    Reads Qt's data member 'int QVkRenderTargetData::dsResolveAttCount'.
    """
    #  reads the data member int QVkRenderTargetData::dsResolveAttCount
    return self.uglySide.call(
        'ritual_get_19QVkRenderTargetData17dsResolveAttCount',
    )

  @shadingRateAttCount.GET
  def _getShadingRateAttCount(self) -> int:
    """
    Reads Qt's data member 'int QVkRenderTargetData::shadingRateAttCount'.
    """
    #  reads the data member int QVkRenderTargetData::shadingRateAttCount
    return self.uglySide.call(
        'ritual_get_19QVkRenderTargetData19shadingRateAttCount',
    )

  @multiViewCount.GET
  def _getMultiViewCount(self) -> int:
    """
    Reads Qt's data member 'int QVkRenderTargetData::multiViewCount'.
    """
    #  reads the data member int QVkRenderTargetData::multiViewCount
    return self.uglySide.call(
        'ritual_get_19QVkRenderTargetData14multiViewCount',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rp.SET
  def _setRp(self, value: QVkRenderPassDescriptor) -> None:
    """
    Writes Qt's data member 'QVkRenderPassDescriptor *
    QVkRenderTargetData::rp'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QVkRenderPassDescriptor
    if not isinstance(value, (QVkRenderPassDescriptor, NoneType)):
      raise TypeException('rp', value, QVkRenderPassDescriptor, NoneType)
    #  writes the data member QVkRenderPassDescriptor *
    #      QVkRenderTargetData::rp
    self.uglySide.call(
        'ritual_set_19QVkRenderTargetData2rp', self._addressOf(value),
    )

  @pixelSize.SET
  def _setPixelSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QVkRenderTargetData::pixelSize'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('pixelSize', value, QSize)
    #  writes the data member QSize QVkRenderTargetData::pixelSize
    self.uglySide.call(
        'ritual_set_19QVkRenderTargetData9pixelSize', self._valueOf(value),
    )

  @dpr.SET
  def _setDpr(self, value: float) -> None:
    """
    Writes Qt's data member 'float QVkRenderTargetData::dpr'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('dpr', value, int, float)
    #  writes the data member float QVkRenderTargetData::dpr
    self.uglySide.call('ritual_set_19QVkRenderTargetData3dpr', value)

  @sampleCount.SET
  def _setSampleCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QVkRenderTargetData::sampleCount'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sampleCount', value, int)
    #  writes the data member int QVkRenderTargetData::sampleCount
    self.uglySide.call(
        'ritual_set_19QVkRenderTargetData11sampleCount', value,
    )

  @colorAttCount.SET
  def _setColorAttCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QVkRenderTargetData::colorAttCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('colorAttCount', value, int)
    #  writes the data member int QVkRenderTargetData::colorAttCount
    self.uglySide.call(
        'ritual_set_19QVkRenderTargetData13colorAttCount', value,
    )

  @dsAttCount.SET
  def _setDsAttCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QVkRenderTargetData::dsAttCount'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('dsAttCount', value, int)
    #  writes the data member int QVkRenderTargetData::dsAttCount
    self.uglySide.call('ritual_set_19QVkRenderTargetData10dsAttCount', value)

  @resolveAttCount.SET
  def _setResolveAttCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QVkRenderTargetData::resolveAttCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('resolveAttCount', value, int)
    #  writes the data member int QVkRenderTargetData::resolveAttCount
    self.uglySide.call(
        'ritual_set_19QVkRenderTargetData15resolveAttCount', value,
    )

  @dsResolveAttCount.SET
  def _setDsResolveAttCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QVkRenderTargetData::dsResolveAttCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('dsResolveAttCount', value, int)
    #  writes the data member int QVkRenderTargetData::dsResolveAttCount
    self.uglySide.call(
        'ritual_set_19QVkRenderTargetData17dsResolveAttCount', value,
    )

  @shadingRateAttCount.SET
  def _setShadingRateAttCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QVkRenderTargetData::shadingRateAttCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('shadingRateAttCount', value, int)
    #  writes the data member int QVkRenderTargetData::shadingRateAttCount
    self.uglySide.call(
        'ritual_set_19QVkRenderTargetData19shadingRateAttCount', value,
    )

  @multiViewCount.SET
  def _setMultiViewCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QVkRenderTargetData::multiViewCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('multiViewCount', value, int)
    #  writes the data member int QVkRenderTargetData::multiViewCount
    self.uglySide.call(
        'ritual_set_19QVkRenderTargetData14multiViewCount', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QVkRenderTargetData:
    """
    Gives a new QVkRenderTargetData made by Qt's copy constructor: a C++
    QVkRenderTargetData of its own, which Python owns, holding what this one
    holds.
    """
    return QVkRenderTargetData(self)

  def __deepcopy__(self, memo: dict) -> QVkRenderTargetData:
    """As '__copy__': C++ copies a QVkRenderTargetData whole."""
    return QVkRenderTargetData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QVkRenderTargetData::QVkRenderTargetData()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qvkrendertargetdata.html#QVkRenderTargetData
    """
    #  QVkRenderTargetData::QVkRenderTargetData()
    self._noteCreation(QVkRenderTargetData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN19QVkRenderTargetDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QVkRenderTargetData) -> None:
    """
    Notes what was given, for Qt's
    'QVkRenderTargetData::QVkRenderTargetData(const QVkRenderTargetData
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qvkrendertargetdata.html#QVkRenderTargetData

    Parameters
    ----------

    other : QVkRenderTargetData
      Passed on as a value: Qt reads the C++ QVkRenderTargetData, which stays
      Python's own.
    """
    #  QVkRenderTargetData::QVkRenderTargetData(const QVkRenderTargetData
    #      &other)
    self._noteCreation(QVkRenderTargetData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN19QVkRenderTargetDataC1ERKS_',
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
