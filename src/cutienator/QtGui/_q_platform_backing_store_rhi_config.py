"""
QPlatformBackingStoreRhiConfig binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QPlatformBackingStoreRhiConfig in
#  'qpa/qplatformbackingstore.h', a folder of headers ClassGenerator writes
#  no class file for.
from __future__ import annotations

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals


class QPlatformBackingStoreRhiConfig(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPlatformBackingStoreRhiConfig: by which graphics API
  a QPlatformBackingStore is to bring the picture of a window to the window.
  'QPlatformBackingStore.createRhi' takes one:

    config = QPlatformBackingStoreRhiConfig(
        QPlatformBackingStoreRhiConfig.Api.OpenGL)
    store.handle().createRhi(window, config)

  C++ hands one around as a copy, so every C++ object behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function Qt's QPlatformBackingStoreRhiConfig offers a program, 8 in
  all: 'isEnabled', 'setEnabled', 'api', 'setApi', 'isDebugLayerEnabled',
  'setDebugLayer', '__eq__' and '__ne__', and the enumerating class 'Api'. It
  can be made from Python, in 3 ways; see '__init__'.

  What to expect
  --------------

  - One made with an 'Api' is enabled, one made with nothing is not, and
    'createRhi' does nothing with one that is not.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  """

  class Api(CuteNum):
    """
    Qt's 'QPlatformBackingStoreRhiConfig::Api', with the 6 names Qt gives in
    it: the graphics APIs, and 'Null', which draws nothing.
    """

    OpenGL = Kee[int](0)
    Metal = Kee[int](1)
    Vulkan = Kee[int](2)
    D3D11 = Kee[int](3)
    D3D12 = Kee[int](4)
    Null = Kee[int](5)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlatformBackingStoreRhiConfig'

  #  The destructor the compiler writes for the struct. Naming it makes this
  #  a value class: Python owns every C++ object behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_store_rhi_config_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isEnabled(self) -> bool:
    """
    Calls Qt's 'bool QPlatformBackingStoreRhiConfig::isEnabled() const':
    whether a graphics API is to be used at all.
    """
    #  bool QPlatformBackingStoreRhiConfig::isEnabled() const
    return self.uglySide.call('ritual_cute_store_rhi_config_is_enabled')

  def api(self) -> Api:
    """
    Calls Qt's 'Api QPlatformBackingStoreRhiConfig::api() const'.

    Returns
    -------

    Api
      The member standing for the number Qt gave back, 'Api.Null' at first.
    """
    #  Api QPlatformBackingStoreRhiConfig::api() const
    return QPlatformBackingStoreRhiConfig.Api(self.uglySide.call(
        'ritual_cute_store_rhi_config_api',
    ))

  def isDebugLayerEnabled(self) -> bool:
    """
    Calls Qt's 'bool QPlatformBackingStoreRhiConfig::isDebugLayerEnabled()
    const': whether the graphics API is to look for mistakes in how it is
    used and write of them, which takes time. Vulkan and Direct 3D do that.
    False at first.
    """
    #  bool QPlatformBackingStoreRhiConfig::isDebugLayerEnabled() const
    return self.uglySide.call(
        'ritual_cute_store_rhi_config_is_debug_layer_enabled')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(bool)
  def setEnabled(self, enable: bool) -> None:
    """
    Calls Qt's 'void QPlatformBackingStoreRhiConfig::setEnabled(bool
    enable)'.

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QPlatformBackingStoreRhiConfig::setEnabled(bool enable)
    self.uglySide.call('ritual_cute_store_rhi_config_set_enabled', enable)

  @overload(Api)
  def setApi(self, api: Api) -> None:
    """
    Calls Qt's 'void QPlatformBackingStoreRhiConfig::setApi(Api api)'. It
    does not enable one that is not.

    Parameters
    ----------

    api : Api
      Passed on as its number.
    """
    #  void QPlatformBackingStoreRhiConfig::setApi(Api api)
    self.uglySide.call('ritual_cute_store_rhi_config_set_api', api.value)

  @overload(bool)
  def setDebugLayer(self, enable: bool) -> None:
    """
    Calls Qt's 'void QPlatformBackingStoreRhiConfig::setDebugLayer(bool
    enable)'; see 'isDebugLayerEnabled'.

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QPlatformBackingStoreRhiConfig::setDebugLayer(bool enable)
    self.uglySide.call(
        'ritual_cute_store_rhi_config_set_debug_layer', enable)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __eq__(self, rhs: QPlatformBackingStoreRhiConfig) -> bool:
    """
    Calls Qt's 'bool operator==(const QPlatformBackingStoreRhiConfig &a,
    const QPlatformBackingStoreRhiConfig &b)': whether both name the same
    graphics API, are enabled or not alike, and have the debug layer alike.
    """
    #  bool operator==(const QPlatformBackingStoreRhiConfig &a, const
    #      QPlatformBackingStoreRhiConfig &b)
    return Rituals.callFrom(
        'QtGui', 'ritual_cute_store_rhi_config_equal',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, rhs: QPlatformBackingStoreRhiConfig) -> bool:
    """
    Calls Qt's 'bool operator!=(const QPlatformBackingStoreRhiConfig &a,
    const QPlatformBackingStoreRhiConfig &b)', which is Qt's '==' turned
    round.
    """
    #  bool operator!=(const QPlatformBackingStoreRhiConfig &a, const
    #      QPlatformBackingStoreRhiConfig &b)
    return not Rituals.callFrom(
        'QtGui', 'ritual_cute_store_rhi_config_equal',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  def __copy__(self) -> QPlatformBackingStoreRhiConfig:
    """
    Gives a new QPlatformBackingStoreRhiConfig made by C++'s copy
    constructor: a C++ object of its own, which Python owns, holding what
    this one holds.
    """
    return QPlatformBackingStoreRhiConfig(self)

  def __deepcopy__(self, memo: dict) -> QPlatformBackingStoreRhiConfig:
    """As '__copy__': C++ copies a QPlatformBackingStoreRhiConfig whole."""
    return QPlatformBackingStoreRhiConfig(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QPlatformBackingStoreRhiConfig::QPlatformBackingStoreRhiConfig()', which
    is called at the first use: not enabled, 'Api.Null' and no debug layer.
    """
    #  QPlatformBackingStoreRhiConfig::QPlatformBackingStoreRhiConfig()
    self._noteCreation(
        QPlatformBackingStoreRhiConfig, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_store_rhi_config_new',
        ))

  @overload(Api)
  def __init__(self, api: Api) -> None:
    """
    Notes what was given, for Qt's
    'QPlatformBackingStoreRhiConfig::QPlatformBackingStoreRhiConfig(Api
    api)', which is called at the first use: enabled, and no debug layer.

    Parameters
    ----------

    api : Api
      Passed on as its number.
    """
    #  QPlatformBackingStoreRhiConfig::QPlatformBackingStoreRhiConfig(Api
    #      api)
    self._noteCreation(
        QPlatformBackingStoreRhiConfig, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_store_rhi_config_new_of_api', api.value,
        ))

  @overload(THIS)
  def __init__(self, other: QPlatformBackingStoreRhiConfig) -> None:
    """
    Calls Qt's
    'QPlatformBackingStoreRhiConfig::QPlatformBackingStoreRhiConfig(const
    QPlatformBackingStoreRhiConfig &other)' at once, as C++ does: Qt reads
    what it is handed as it is now.

    Parameters
    ----------

    other : QPlatformBackingStoreRhiConfig
      Passed on as a value: Qt reads the C++ object, which stays Python's
      own.
    """
    #  QPlatformBackingStoreRhiConfig::QPlatformBackingStoreRhiConfig(const
    #      QPlatformBackingStoreRhiConfig &other)
    self._noteCreation(
        QPlatformBackingStoreRhiConfig, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_store_rhi_config_copy',
            self._valueOf(other),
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
