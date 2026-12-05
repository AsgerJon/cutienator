"""
QRhiSwapChainHdrInfo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals


class QRhiSwapChainHdrInfo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiSwapChainHdrInfo: a plain Python object standing
  in front of one C++ QRhiSwapChainHdrInfo.

  C++ hands a QRhiSwapChainHdrInfo around as a copy, so every C++
  QRhiSwapChainHdrInfo behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QRhiSwapChainHdrInfo yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QRhiSwapChainHdrInfo
  that Python can read are attributes, 3 in all: 'limitsType',
  'luminanceBehavior', 'sdrWhiteLevel'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRhiSwapChainHdrInfo::~QRhiSwapChainHdrInfo()': the destructor:
    Python removes its C++ QRhiSwapChainHdrInfo by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QRhiSwapChainHdrInfo is created at the first use, not by
    'QRhiSwapChainHdrInfo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRhiSwapChainHdrInfo back gives a copy the ritual
    made for Python, in a new cute QRhiSwapChainHdrInfo.
  """

  #  The enums Qt writes inside QRhiSwapChainHdrInfo, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class LimitsType(CuteNum):
    """
    The enum 'QRhiSwapChainHdrInfo::LimitsType' of Qt, with the 2 names Qt
    gives in it.
    """

    LuminanceInNits = Kee[int](0)
    ColorComponentValue = Kee[int](1)

  class LuminanceBehavior(CuteNum):
    """
    The enum 'QRhiSwapChainHdrInfo::LuminanceBehavior' of Qt, with the 2
    names Qt gives in it.
    """

    SceneReferred = Kee[int](0)
    DisplayReferred = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiSwapChainHdrInfo'

  #  Qt's '~QRhiSwapChainHdrInfo()'. Naming it makes this a value class:
  #  Python owns every C++ QRhiSwapChainHdrInfo behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QRhiSwapChainHdrInfoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRhiSwapChainHdrInfo, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  limitsType = Field()
  luminanceBehavior = Field()
  sdrWhiteLevel = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @limitsType.GET
  def _getLimitsType(self) -> LimitsType:
    """
    Reads Qt's data member 'QRhiSwapChainHdrInfo::LimitsType
    QRhiSwapChainHdrInfo::limitsType'.
    """
    #  reads the data member LimitsType QRhiSwapChainHdrInfo::limitsType
    return QRhiSwapChainHdrInfo.LimitsType(self.uglySide.call(
        'ritual_get_20QRhiSwapChainHdrInfo10limitsType',
    ))

  @luminanceBehavior.GET
  def _getLuminanceBehavior(self) -> LuminanceBehavior:
    """
    Reads Qt's data member 'QRhiSwapChainHdrInfo::LuminanceBehavior
    QRhiSwapChainHdrInfo::luminanceBehavior'.
    """
    #  reads the data member LuminanceBehavior
    #      QRhiSwapChainHdrInfo::luminanceBehavior
    return QRhiSwapChainHdrInfo.LuminanceBehavior(self.uglySide.call(
        'ritual_get_20QRhiSwapChainHdrInfo17luminanceBehavior',
    ))

  @sdrWhiteLevel.GET
  def _getSdrWhiteLevel(self) -> float:
    """
    Reads Qt's data member 'float QRhiSwapChainHdrInfo::sdrWhiteLevel'.
    """
    #  reads the data member float QRhiSwapChainHdrInfo::sdrWhiteLevel
    return self.uglySide.call(
        'ritual_get_20QRhiSwapChainHdrInfo13sdrWhiteLevel',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @limitsType.SET
  def _setLimitsType(self, value: LimitsType) -> None:
    """
    Writes Qt's data member 'QRhiSwapChainHdrInfo::LimitsType
    QRhiSwapChainHdrInfo::limitsType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QRhiSwapChainHdrInfo.LimitsType):
      raise TypeException(
          'limitsType', value, QRhiSwapChainHdrInfo.LimitsType)
    #  writes the data member LimitsType QRhiSwapChainHdrInfo::limitsType
    self.uglySide.call(
        'ritual_set_20QRhiSwapChainHdrInfo10limitsType', value.value,
    )

  @luminanceBehavior.SET
  def _setLuminanceBehavior(self, value: LuminanceBehavior) -> None:
    """
    Writes Qt's data member 'QRhiSwapChainHdrInfo::LuminanceBehavior
    QRhiSwapChainHdrInfo::luminanceBehavior'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiSwapChainHdrInfo.LuminanceBehavior):
      raise TypeException(
          'luminanceBehavior', value, QRhiSwapChainHdrInfo.LuminanceBehavior)
    #  writes the data member LuminanceBehavior
    #      QRhiSwapChainHdrInfo::luminanceBehavior
    self.uglySide.call(
        'ritual_set_20QRhiSwapChainHdrInfo17luminanceBehavior', value.value,
    )

  @sdrWhiteLevel.SET
  def _setSdrWhiteLevel(self, value: float) -> None:
    """
    Writes Qt's data member 'float QRhiSwapChainHdrInfo::sdrWhiteLevel'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('sdrWhiteLevel', value, int, float)
    #  writes the data member float QRhiSwapChainHdrInfo::sdrWhiteLevel
    self.uglySide.call(
        'ritual_set_20QRhiSwapChainHdrInfo13sdrWhiteLevel', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiSwapChainHdrInfo:
    """
    Gives a new QRhiSwapChainHdrInfo made by Qt's copy constructor: a C++
    QRhiSwapChainHdrInfo of its own, which Python owns, holding what this one
    holds.
    """
    return QRhiSwapChainHdrInfo(self)

  def __deepcopy__(self, memo: dict) -> QRhiSwapChainHdrInfo:
    """As '__copy__': C++ copies a QRhiSwapChainHdrInfo whole."""
    return QRhiSwapChainHdrInfo(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRhiSwapChainHdrInfo::QRhiSwapChainHdrInfo()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiswapchainhdrinfo.html#QRhiSwapChainHdrInfo
    """
    #  QRhiSwapChainHdrInfo::QRhiSwapChainHdrInfo()
    self._noteCreation(QRhiSwapChainHdrInfo, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN20QRhiSwapChainHdrInfoC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QRhiSwapChainHdrInfo) -> None:
    """
    Notes what was given, for Qt's
    'QRhiSwapChainHdrInfo::QRhiSwapChainHdrInfo(const QRhiSwapChainHdrInfo
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiswapchainhdrinfo.html#QRhiSwapChainHdrInfo

    Parameters
    ----------

    other : QRhiSwapChainHdrInfo
      Passed on as a value: Qt reads the C++ QRhiSwapChainHdrInfo, which
      stays Python's own.
    """
    #  QRhiSwapChainHdrInfo::QRhiSwapChainHdrInfo(const QRhiSwapChainHdrInfo
    #      &other)
    self._noteCreation(QRhiSwapChainHdrInfo, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN20QRhiSwapChainHdrInfoC1ERKS_',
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
