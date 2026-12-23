"""
QRhiSwapChainHdrInfo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiSwapChainHdrInfo in
#  'rhi/qrhi.h', a folder of headers ClassGenerator writes no class file
#  for.
from __future__ import annotations

from collections import namedtuple

from worktoy.core.sentinels import THIS
from worktoy.desc import Field
from worktoy.dispatch import overload
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals

#  What 'QRhiSwapChainHdrInfo.limits' gives. In C++ it is a union of two
#  structs, none of which has a name, so the three are named here after the
#  data members.
Limits = namedtuple('Limits', ('luminanceInNits', 'colorComponentValue'))
LuminanceInNits = namedtuple(
    'LuminanceInNits', ('minLuminance', 'maxLuminance'))
ColorComponentValue = namedtuple(
    'ColorComponentValue',
    ('maxColorComponentValue', 'maxPotentialColorComponentValue'))


class QRhiSwapChainHdrInfo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiSwapChainHdrInfo: how bright the screen of a
  window gets, for a program that draws brighter than plain white.
  'QRhiSwapChain.hdrInfo()' gives one:

    info = swapChain.hdrInfo()
    if info.limitsType is info.LimitsType.LuminanceInNits:
      brightest = info.limits.luminanceInNits.maxLuminance
    else:
      brightest = info.limits.colorComponentValue.maxColorComponentValue

  A struct of C++ with data members alone, which a program can make as
  well. C++ hands one around as a copy, so every C++ object behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  The data members of Qt's struct are attributes, 4 in all, named here with
  what each holds in one just made: 'limitsType'
  ('LimitsType.LuminanceInNits'), 'limits' (twice 0.0),
  'luminanceBehavior' ('LuminanceBehavior.SceneReferred'), 'sdrWhiteLevel'
  (0.0); see the section 'NAMESPACE'. The enumerating classes 'LimitsType'
  and 'LuminanceBehavior' are here too. It can be made from Python, in 2
  ways; see '__init__'.

  What to expect
  --------------

  - 'limits' is read alone: Qt fills it and takes it nowhere. Every other
    attribute is read and written in the C++ object at once. Anything but
    what the member holds is refused with 'TypeException', and never
    reaches C++.
  - 'limits' holds two pairs of numbers, 'luminanceInNits' and
    'colorComponentValue', of which 'limitsType' names the one that is
    set. The other one is None here. In C++ the two lie in the same place,
    and reading the wrong one gives the numbers of the other.
  - macOS and iOS set 'colorComponentValue', everything else
    'luminanceInNits'. Where Qt has no way to ask, as with Vulkan and the
    Null backend, it gives 0 to 1000 nits and a white of 200.
  - Qt writes no '==' for the struct: two cute objects are equal where they
    are one object, as Python has it.
  """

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

  #  The destructor the compiler writes for the struct. Naming it makes
  #  this a value class: Python owns every C++ object behind a cute one,
  #  and removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_rhi_hdr_info_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of the struct, each read where the C++ object is, and
  #  each but 'limits' written there.
  limitsType = Field()
  limits = Field()
  luminanceBehavior = Field()
  sdrWhiteLevel = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @limitsType.GET
  def _getLimitsType(self) -> LimitsType:
    """
    Reads Qt's data member 'LimitsType QRhiSwapChainHdrInfo::limitsType':
    which of the two pairs of numbers in 'limits' is set.
    """
    #  reads the data member LimitsType QRhiSwapChainHdrInfo::limitsType
    return QRhiSwapChainHdrInfo.LimitsType(self.uglySide.call(
        'ritual_cute_rhi_hdr_info_limits_type',
    ))

  @limits.GET
  def _getLimits(self) -> Limits:
    """
    Reads Qt's data member 'QRhiSwapChainHdrInfo::limits', a union.

    Returns
    -------

    Limits
      A tuple with names, as of now: 'luminanceInNits', with
      'minLuminance' and 'maxLuminance', and 'colorComponentValue', with
      'maxColorComponentValue' and 'maxPotentialColorComponentValue'. The
      one 'limitsType' does not name is None.
    """
    if self.limitsType is self.LimitsType.LuminanceInNits:
      #  reads the data members float
      #      QRhiSwapChainHdrInfo::limits.luminanceInNits.minLuminance and
      #      maxLuminance
      return Limits(LuminanceInNits(
          self.uglySide.call('ritual_cute_rhi_hdr_info_min_luminance'),
          self.uglySide.call('ritual_cute_rhi_hdr_info_max_luminance'),
      ), None)
    #  reads the data members float
    #      QRhiSwapChainHdrInfo::limits.colorComponentValue.
    #      maxColorComponentValue and maxPotentialColorComponentValue
    return Limits(None, ColorComponentValue(
        self.uglySide.call(
            'ritual_cute_rhi_hdr_info_max_color_component_value'),
        self.uglySide.call(
            'ritual_cute_rhi_hdr_info_max_potential_color_component_value'),
    ))

  @luminanceBehavior.GET
  def _getLuminanceBehavior(self) -> LuminanceBehavior:
    """
    Reads Qt's data member 'LuminanceBehavior
    QRhiSwapChainHdrInfo::luminanceBehavior': whether a color of 1.0 is
    shown as 80 nits ('SceneReferred', as on Windows) or as the white of
    the screen ('DisplayReferred', as on macOS).
    """
    #  reads the data member LuminanceBehavior
    #      QRhiSwapChainHdrInfo::luminanceBehavior
    return QRhiSwapChainHdrInfo.LuminanceBehavior(self.uglySide.call(
        'ritual_cute_rhi_hdr_info_luminance_behavior',
    ))

  @sdrWhiteLevel.GET
  def _getSdrWhiteLevel(self) -> float:
    """
    Reads Qt's data member 'float QRhiSwapChainHdrInfo::sdrWhiteLevel': how
    bright plain white is, in nits. Windows says it, and everywhere else
    Qt gives 200.
    """
    #  reads the data member float QRhiSwapChainHdrInfo::sdrWhiteLevel
    return self.uglySide.call('ritual_cute_rhi_hdr_info_sdr_white_level')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @limitsType.SET
  def _setLimitsType(self, value: LimitsType) -> None:
    """
    Writes Qt's data member 'LimitsType QRhiSwapChainHdrInfo::limitsType'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiSwapChainHdrInfo.LimitsType):
      raise TypeException(
          'limitsType', value, QRhiSwapChainHdrInfo.LimitsType)
    #  writes the data member LimitsType QRhiSwapChainHdrInfo::limitsType
    self.uglySide.call(
        'ritual_cute_rhi_hdr_info_set_limits_type',
        self._namedNumber('limitsType', value),
    )

  @luminanceBehavior.SET
  def _setLuminanceBehavior(self, value: LuminanceBehavior) -> None:
    """
    Writes Qt's data member 'LuminanceBehavior
    QRhiSwapChainHdrInfo::luminanceBehavior'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiSwapChainHdrInfo.LuminanceBehavior):
      raise TypeException(
          'luminanceBehavior', value, QRhiSwapChainHdrInfo.LuminanceBehavior)
    #  writes the data member LuminanceBehavior
    #      QRhiSwapChainHdrInfo::luminanceBehavior
    self.uglySide.call(
        'ritual_cute_rhi_hdr_info_set_luminance_behavior',
        self._namedNumber('luminanceBehavior', value),
    )

  @sdrWhiteLevel.SET
  def _setSdrWhiteLevel(self, value: float) -> None:
    """
    Writes Qt's data member 'float QRhiSwapChainHdrInfo::sdrWhiteLevel', as
    one of C's 'float'. Anything but what the member holds is refused with
    'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('sdrWhiteLevel', value, int, float)
    #  writes the data member float QRhiSwapChainHdrInfo::sdrWhiteLevel
    self.uglySide.call(
        'ritual_cute_rhi_hdr_info_set_sdr_white_level', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiSwapChainHdrInfo:
    """
    Gives a new QRhiSwapChainHdrInfo made by C++'s copy constructor: a C++
    object of its own, which Python owns, holding what this one holds.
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
    first use: every data member is zero then, as the docstring of the
    class has it.
    """
    #  QRhiSwapChainHdrInfo::QRhiSwapChainHdrInfo()
    self._noteCreation(
        QRhiSwapChainHdrInfo, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_hdr_info_new',
        ))

  @overload(THIS)
  def __init__(self, other: QRhiSwapChainHdrInfo) -> None:
    """
    Calls C++'s copy constructor of QRhiSwapChainHdrInfo at once, as C++
    does: it reads what it is handed as it is now.

    Parameters
    ----------

    other : QRhiSwapChainHdrInfo
      Passed on as a value: C++ reads the object, which stays Python's own.
    """
    #  QRhiSwapChainHdrInfo::QRhiSwapChainHdrInfo(const
    #      QRhiSwapChainHdrInfo &other)
    self._noteCreation(
        QRhiSwapChainHdrInfo, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_hdr_info_copy', self._valueOf(other),
        ))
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
