"""
QGles2RenderTargetData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qrhigles2_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QGles2RenderTargetData to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QRhiSwapChain

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QRhiImplementation
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhiImplementation = WAIT['QRhiImplementation']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGles2RenderTargetData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGles2RenderTargetData: a plain Python object
  standing in front of one C++ QGles2RenderTargetData.

  C++ hands a QGles2RenderTargetData around as a copy, so every C++
  QGles2RenderTargetData behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QGles2RenderTargetData that has a ritual and that
  Python can call so far, 1 name in all: 'isValid'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QGles2RenderTargetData that Python can read are attributes, 8 in all: 'rp',
  'pixelSize', 'dpr', 'sampleCount', 'colorAttCount', 'dsAttCount',
  'srgbUpdateAndBlend', 'stereoTarget'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGles2RenderTargetData::~QGles2RenderTargetData()': the destructor:
    Python removes its C++ QGles2RenderTargetData by it, and has no other use
    for it.
  - Qt's 'writes the data member
    std::optional<QRhiSwapChain::StereoTargetBuffer>
    QGles2RenderTargetData::stereoTarget': a data member of a type Python has
    no way to hand over yet.

  What to expect
  --------------

  - The C++ QGles2RenderTargetData is created at the first use, not by
    'QGles2RenderTargetData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGles2RenderTargetData back gives a copy the ritual
    made for Python, in a new cute QGles2RenderTargetData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGles2RenderTargetData'

  #  What C++ makes a QGles2RenderTargetData of, unasked, where a
  #  QGles2RenderTargetData is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QGles2RenderTargetData is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QRhiImplementation',)

  #  Qt's '~QGles2RenderTargetData()'. Naming it makes this a value class:
  #  Python owns every C++ QGles2RenderTargetData behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QGles2RenderTargetDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGles2RenderTargetData, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  rp = Field()
  pixelSize = Field()
  dpr = Field()
  sampleCount = Field()
  colorAttCount = Field()
  dsAttCount = Field()
  srgbUpdateAndBlend = Field()
  stereoTarget = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rp.GET
  def _getRp(self) -> Optional[QGles2RenderPassDescriptor]:
    """
    Reads Qt's data member 'QGles2RenderPassDescriptor *
    QGles2RenderTargetData::rp'.
    """
    #  reads the data member QGles2RenderPassDescriptor *
    #      QGles2RenderTargetData::rp
    address = self.uglySide.call('ritual_get_22QGles2RenderTargetData2rp')
    from . import QGles2RenderPassDescriptor
    return QGles2RenderPassDescriptor._cuteAt(address)

  @pixelSize.GET
  def _getPixelSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QGles2RenderTargetData::pixelSize' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGles2RenderTargetData. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSize QGles2RenderTargetData::pixelSize
    address = self.uglySide.call(
        'ritual_get_22QGles2RenderTargetData9pixelSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @dpr.GET
  def _getDpr(self) -> float:
    """
    Reads Qt's data member 'float QGles2RenderTargetData::dpr'.
    """
    #  reads the data member float QGles2RenderTargetData::dpr
    return self.uglySide.call('ritual_get_22QGles2RenderTargetData3dpr')

  @sampleCount.GET
  def _getSampleCount(self) -> int:
    """
    Reads Qt's data member 'int QGles2RenderTargetData::sampleCount'.
    """
    #  reads the data member int QGles2RenderTargetData::sampleCount
    return self.uglySide.call(
        'ritual_get_22QGles2RenderTargetData11sampleCount',
    )

  @colorAttCount.GET
  def _getColorAttCount(self) -> int:
    """
    Reads Qt's data member 'int QGles2RenderTargetData::colorAttCount'.
    """
    #  reads the data member int QGles2RenderTargetData::colorAttCount
    return self.uglySide.call(
        'ritual_get_22QGles2RenderTargetData13colorAttCount',
    )

  @dsAttCount.GET
  def _getDsAttCount(self) -> int:
    """
    Reads Qt's data member 'int QGles2RenderTargetData::dsAttCount'.
    """
    #  reads the data member int QGles2RenderTargetData::dsAttCount
    return self.uglySide.call(
        'ritual_get_22QGles2RenderTargetData10dsAttCount',
    )

  @srgbUpdateAndBlend.GET
  def _getSrgbUpdateAndBlend(self) -> bool:
    """
    Reads Qt's data member 'bool QGles2RenderTargetData::srgbUpdateAndBlend'.
    """
    #  reads the data member bool QGles2RenderTargetData::srgbUpdateAndBlend
    return self.uglySide.call(
        'ritual_get_22QGles2RenderTargetData18srgbUpdateAndBlend',
    )

  @stereoTarget.GET
  def _getStereoTarget(self) -> Optional[QRhiSwapChain.StereoTargetBuffer]:
    """
    Reads Qt's data member 'std::optional<QRhiSwapChain::StereoTargetBuffer>
    QGles2RenderTargetData::stereoTarget'.
    """
    #  reads the data member std::optional<QRhiSwapChain::StereoTargetBuffer>
    #      QGles2RenderTargetData::stereoTarget
    address = self.uglySide.call(
        'ritual_get_22QGles2RenderTargetData12stereoTarget',
    )
    if address is None:
      return None
    found = ctypes.c_longlong.from_address(address).value
    return QRhiSwapChain.StereoTargetBuffer(found)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QGles2RenderTargetData::isValid() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgles2rendertargetdata.html#isValid
    """
    #  bool QGles2RenderTargetData::isValid() const
    return self.uglySide.call('ritual_ZNK22QGles2RenderTargetData7isValidEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rp.SET
  def _setRp(self, value: QGles2RenderPassDescriptor) -> None:
    """
    Writes Qt's data member 'QGles2RenderPassDescriptor *
    QGles2RenderTargetData::rp'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QGles2RenderPassDescriptor
    if not isinstance(value, (QGles2RenderPassDescriptor, NoneType)):
      raise TypeException('rp', value, QGles2RenderPassDescriptor, NoneType)
    #  writes the data member QGles2RenderPassDescriptor *
    #      QGles2RenderTargetData::rp
    self.uglySide.call(
        'ritual_set_22QGles2RenderTargetData2rp', self._addressOf(value),
    )

  @pixelSize.SET
  def _setPixelSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QGles2RenderTargetData::pixelSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('pixelSize', value, QSize)
    #  writes the data member QSize QGles2RenderTargetData::pixelSize
    self.uglySide.call(
        'ritual_set_22QGles2RenderTargetData9pixelSize',
        self._valueOf(value),
    )

  @dpr.SET
  def _setDpr(self, value: float) -> None:
    """
    Writes Qt's data member 'float QGles2RenderTargetData::dpr'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('dpr', value, int, float)
    #  writes the data member float QGles2RenderTargetData::dpr
    self.uglySide.call('ritual_set_22QGles2RenderTargetData3dpr', value)

  @sampleCount.SET
  def _setSampleCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGles2RenderTargetData::sampleCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sampleCount', value, int)
    #  writes the data member int QGles2RenderTargetData::sampleCount
    self.uglySide.call(
        'ritual_set_22QGles2RenderTargetData11sampleCount', value,
    )

  @colorAttCount.SET
  def _setColorAttCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGles2RenderTargetData::colorAttCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('colorAttCount', value, int)
    #  writes the data member int QGles2RenderTargetData::colorAttCount
    self.uglySide.call(
        'ritual_set_22QGles2RenderTargetData13colorAttCount', value,
    )

  @dsAttCount.SET
  def _setDsAttCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGles2RenderTargetData::dsAttCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('dsAttCount', value, int)
    #  writes the data member int QGles2RenderTargetData::dsAttCount
    self.uglySide.call(
        'ritual_set_22QGles2RenderTargetData10dsAttCount', value,
    )

  @srgbUpdateAndBlend.SET
  def _setSrgbUpdateAndBlend(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QGles2RenderTargetData::srgbUpdateAndBlend'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('srgbUpdateAndBlend', value, bool)
    #  writes the data member bool QGles2RenderTargetData::srgbUpdateAndBlend
    self.uglySide.call(
        'ritual_set_22QGles2RenderTargetData18srgbUpdateAndBlend', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGles2RenderTargetData:
    """
    Gives a new QGles2RenderTargetData made by Qt's copy constructor: a C++
    QGles2RenderTargetData of its own, which Python owns, holding what this
    one holds.
    """
    return QGles2RenderTargetData(self)

  def __deepcopy__(self, memo: dict) -> QGles2RenderTargetData:
    """As '__copy__': C++ copies a QGles2RenderTargetData whole."""
    return QGles2RenderTargetData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QRhiImplementation)
  @overload(NoneType)
  def __init__(self, a0: Optional[QRhiImplementation]) -> None:
    """
    Notes what was given, for Qt's
    'QGles2RenderTargetData::QGles2RenderTargetData(QRhiImplementation *a0)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgles2rendertargetdata.html#QGles2RenderTargetData

    Parameters
    ----------

    a0 : Optional[QRhiImplementation]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QGles2RenderTargetData::QGles2RenderTargetData(QRhiImplementation *a0)
    self._noteCreation(QGles2RenderTargetData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN22QGles2RenderTargetDataC1EP18QRhiImplementation',
        self._addressOf(a0),
    ))

  @overload(THIS)
  def __init__(self, other: QGles2RenderTargetData) -> None:
    """
    Notes what was given, for Qt's
    'QGles2RenderTargetData::QGles2RenderTargetData(const
    QGles2RenderTargetData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgles2rendertargetdata.html#QGles2RenderTargetData

    Parameters
    ----------

    other : QGles2RenderTargetData
      Passed on as a value: Qt reads the C++ QGles2RenderTargetData, which
      stays Python's own.
    """
    #  QGles2RenderTargetData::QGles2RenderTargetData(const
    #      QGles2RenderTargetData &other)
    self._noteCreation(QGles2RenderTargetData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN22QGles2RenderTargetDataC1ERKS_',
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
