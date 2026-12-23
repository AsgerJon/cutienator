"""
QRhiShadingRateMap binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiShadingRateMap in
#  'rhi/qrhi.h', a folder of headers ClassGenerator writes no class file
#  for.
from __future__ import annotations

from worktoy.core.sentinels import THIS
from worktoy.desc import Field
from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QRhiResource, QRhiTexture


class QRhiShadingRateMap(QRhiResource):
  """
  The cute side of Qt's QRhiShadingRateMap: how finely each part of a
  picture is shaded, so that a program saves work where nobody looks
  closely, as at the rim of what a headset shows. The picture is parted
  into tiles, and the map says for each how many points are shaded as
  one.

  It is built on the cute 'QRhiResource', as Qt's QRhiShadingRateMap is
  built on Qt's QRhiResource, and has everything that class has.

  An eldritch class: a program cannot make one by calling the class. Qt
  makes them, by 'QRhi.newShadingRateMap()', and takes them in
  'QRhiTextureRenderTargetDescription.setShadingRateMap'. Python never
  removes the C++ object by itself; see 'QRhiResource'.

  What exists
  -----------

  'createFrom', in 2 ways, and the struct Qt writes inside the class,
  'NativeShadingRateMap', a class in here with Qt's data member as an
  attribute. Every function Qt's QRhiShadingRateMap has is here.

  What to expect
  --------------

  - Not every graphics card knows such a map:
    'QRhi.isFeatureSupported(QRhi.Feature.VariableRateShadingMap)' says
    whether this one does. The Null backend has none, and
    'QRhi.newShadingRateMap()' gives None there.
  """

  #  The struct Qt writes inside QRhiShadingRateMap, a class in here as in
  #  C++.

  class NativeShadingRateMap(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QRhiShadingRateMap::NativeShadingRateMap: what a
    map of shading rates another library made is to the graphics API under
    Qt's rendering layer. 'QRhiShadingRateMap.createFrom' takes one.

    A struct of C++ with one data member, which a program makes,
    'QRhiShadingRateMap.NativeShadingRateMap()', and whose attribute it then
    sets. C++ hands one around as a copy, so every C++ object behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    The data member of Qt's struct is an attribute, named here with what it
    holds in one just made: 'object' (0); see the section 'NAMESPACE'. It can
    be made from Python, in 2 ways; see '__init__'.

    What to expect
    --------------

    - The attribute is read and written in the C++ object at once. Anything
      but a whole number is refused with 'TypeException', and never reaches
      C++; a whole number it cannot hold, as one below 0, is refused with
      'OverflowError'.
    - 'object' is the address of an 'MTLRasterizationRateMap' with Metal, a
      whole number from 0 to 2**64 - 1. The other graphics APIs take the
      rates from a texture; see the other form of 'createFrom'.
    - Qt writes no '==' for the struct: two cute objects are equal where they
      are one object, as Python has it.
    - The map the number names stays whose it was: neither Qt nor Python
      removes it when the NativeShadingRateMap goes.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QRhiShadingRateMap::NativeShadingRateMap'

    #  The destructor the compiler writes for the struct. Naming it makes
    #  this a value class: Python owns every C++ object behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = 'ritual_cute_rhi_native_shading_rate_map_drop'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data member of Qt's QRhiShadingRateMap::NativeShadingRateMap, read
    #  and written by rituals of its own.
    object = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @object.GET
    def _getObject(self) -> int:
      """
      Reads Qt's data member 'quint64
      QRhiShadingRateMap::NativeShadingRateMap::object'.
      """
      #  reads the data member quint64
      #      QRhiShadingRateMap::NativeShadingRateMap::object
      return self.uglySide.call(
          'ritual_cute_rhi_native_shading_rate_map_object',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @object.SET
    def _setObject(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64
      QRhiShadingRateMap::NativeShadingRateMap::object'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('object', value, int)
      #  writes the data member quint64
      #      QRhiShadingRateMap::NativeShadingRateMap::object
      self.uglySide.call(
          'ritual_cute_rhi_native_shading_rate_map_set_object', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> NativeShadingRateMap:
      """
      Gives a new NativeShadingRateMap made by C++'s copy constructor: a C++
      object of its own, which Python owns, holding what this one holds.
      """
      return QRhiShadingRateMap.NativeShadingRateMap(self)

    def __deepcopy__(self, memo: dict) -> NativeShadingRateMap:
      """As '__copy__': C++ copies a NativeShadingRateMap whole."""
      return QRhiShadingRateMap.NativeShadingRateMap(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QRhiShadingRateMap::NativeShadingRateMap::NativeShadingRateMap()',
      which is called at the first use: the data member is zero then, as the
      docstring of the class has it.
      """
      #  QRhiShadingRateMap::NativeShadingRateMap::NativeShadingRateMap()
      self._noteCreation(
          QRhiShadingRateMap.NativeShadingRateMap, lambda: Rituals.callFrom(
              'QtGui', 'ritual_cute_rhi_native_shading_rate_map_new',
          ))

    @overload(THIS)
    def __init__(self, other: NativeShadingRateMap) -> None:
      """
      Calls Qt's
      'QRhiShadingRateMap::NativeShadingRateMap::NativeShadingRateMap(const
      QRhiShadingRateMap::NativeShadingRateMap &other)' at once, as C++ does:
      Qt reads what it is handed as it is now.

      Parameters
      ----------

      other : NativeShadingRateMap
        Passed on as a value: Qt reads the C++ object, which stays Python's
        own.
      """
      #  QRhiShadingRateMap::NativeShadingRateMap::NativeShadingRateMap(const
      #      QRhiShadingRateMap::NativeShadingRateMap &other)
      self._noteCreation(
          QRhiShadingRateMap.NativeShadingRateMap, lambda: Rituals.callFrom(
              'QtGui', 'ritual_cute_rhi_native_shading_rate_map_copy',
              self._valueOf(other),
          ))
      self._getUglySide()

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiShadingRateMap'

  #  A program may use a QRhiShadingRateMap and may not make one: Qt's
  #  QRhi alone makes them. So calling the class raises 'EldritchError';
  #  see 'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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

  @overload(NativeShadingRateMap)
  def createFrom(self, src: NativeShadingRateMap) -> bool:
    """
    Calls Qt's 'bool QRhiShadingRateMap::createFrom(NativeShadingRateMap
    src)': uses the map 'src' names, which another library made with the
    same graphics API.

    Parameters
    ----------

    src : NativeShadingRateMap
      Passed on as a value: Qt reads the C++ object, which stays Python's
      own. Qt does not check that the number names a map.

    Returns
    -------

    bool
      Whether Qt took the map: False with every graphics API but Metal,
      the others take a texture.
    """
    #  bool QRhiShadingRateMap::createFrom(NativeShadingRateMap src)
    return self._noteMade(self.uglySide.call(
        'ritual_cute_rhi_shading_rate_map_create_from', self._valueOf(src)))

  @overload(QRhiTexture)
  def createFrom(self, src: QRhiTexture) -> bool:
    """
    Calls Qt's 'bool QRhiShadingRateMap::createFrom(QRhiTexture *src)':
    takes the rates from a texture, a byte for each tile of the picture,
    0 where every point is shaded by itself.

    Parameters
    ----------

    src : QRhiTexture
      Passed on as the address of its C++ object, which the map does not
      keep alive. It has the format 'QRhiTexture.Format.R8UI' and the
      flag 'QRhiTexture.Flag.UsedAsShadingRateMap', and as many points as
      the picture has tiles, each tile
      'QRhi.resourceLimit(QRhi.ResourceLimit.ShadingRateImageTileSize)'
      points wide and high. Qt does not check its size.

    Returns
    -------

    bool
      Whether Qt took the texture: False wherever
      'QRhi.isFeatureSupported(
      QRhi.Feature.VariableRateShadingMapWithTexture)' does not hold.
    """
    #  bool QRhiShadingRateMap::createFrom(QRhiTexture *src)
    return self._noteMade(self.uglySide.call(
        'ritual_cute_rhi_shading_rate_map_create_from_texture',
        self._addressOf(src)))
