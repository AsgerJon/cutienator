"""
Qt3DRender::Render::TextureProperties binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/texture_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means Qt3DRender::Render::TextureProperties to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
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
from . import Qt3DRender


class TextureProperties(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::Render::TextureProperties: a plain Python
  object standing in front of one C++ Qt3DRender::Render::TextureProperties.

  C++ hands a Qt3DRender::Render::TextureProperties around as a copy, so
  every C++ Qt3DRender::Render::TextureProperties behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::TextureProperties that has a
  ritual and that Python can call so far, 2 names in all: '__eq__', '__ne__'.
  It can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's Qt3DRender::Render::TextureProperties that Python can read are
  attributes, 10 in all: 'width', 'height', 'depth', 'layers', 'mipLevels',
  'samples', 'target', 'format', 'generateMipMaps', 'status'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::TextureProperties::~TextureProperties()': the
    destructor: Python removes its C++ Qt3DRender::Render::TextureProperties
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::TextureProperties is created at the first
    use, not by 'Qt3DRender::Render::TextureProperties(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::Render::TextureProperties back gives a
    copy the ritual made for Python, in a new cute
    Qt3DRender::Render::TextureProperties.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::TextureProperties'

  #  Qt's '~Qt3DRender::Render::TextureProperties()'. Naming it makes this a
  #  value class: Python owns every C++ Qt3DRender::Render::TextureProperties
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender6Render17TexturePropertiesD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::TextureProperties, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  width = Field()
  height = Field()
  depth = Field()
  layers = Field()
  mipLevels = Field()
  samples = Field()
  target = Field()
  format = Field()
  generateMipMaps = Field()
  status = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @width.GET
  def _getWidth(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::Render::TextureProperties::width'.
    """
    #  reads the data member int Qt3DRender::Render::TextureProperties::width
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render17TextureProperties5width',
    )

  @height.GET
  def _getHeight(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::Render::TextureProperties::height'.
    """
    #  reads the data member int
    #      Qt3DRender::Render::TextureProperties::height
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render17TextureProperties6height',
    )

  @depth.GET
  def _getDepth(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::Render::TextureProperties::depth'.
    """
    #  reads the data member int Qt3DRender::Render::TextureProperties::depth
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render17TextureProperties5depth',
    )

  @layers.GET
  def _getLayers(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::Render::TextureProperties::layers'.
    """
    #  reads the data member int
    #      Qt3DRender::Render::TextureProperties::layers
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render17TextureProperties6layers',
    )

  @mipLevels.GET
  def _getMipLevels(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::Render::TextureProperties::mipLevels'.
    """
    #  reads the data member int
    #      Qt3DRender::Render::TextureProperties::mipLevels
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render17TextureProperties9mipLevels',
    )

  @samples.GET
  def _getSamples(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::Render::TextureProperties::samples'.
    """
    #  reads the data member int
    #      Qt3DRender::Render::TextureProperties::samples
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render17TextureProperties7samples',
    )

  @target.GET
  def _getTarget(self) -> Qt3DRender.QAbstractTexture.Target:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractTexture::Target
    Qt3DRender::Render::TextureProperties::target'.
    """
    #  reads the data member QAbstractTexture::Target
    #      Qt3DRender::Render::TextureProperties::target
    return Qt3DRender.QAbstractTexture.Target(self.uglySide.call(
        'ritual_get_10Qt3DRender6Render17TextureProperties6target',
    ))

  @format.GET
  def _getFormat(self) -> Qt3DRender.QAbstractTexture.TextureFormat:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractTexture::TextureFormat
    Qt3DRender::Render::TextureProperties::format'.
    """
    #  reads the data member QAbstractTexture::TextureFormat
    #      Qt3DRender::Render::TextureProperties::format
    return Qt3DRender.QAbstractTexture.TextureFormat(self.uglySide.call(
        'ritual_get_10Qt3DRender6Render17TextureProperties6format',
    ))

  @generateMipMaps.GET
  def _getGenerateMipMaps(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Render::TextureProperties::generateMipMaps'.
    """
    #  reads the data member bool
    #      Qt3DRender::Render::TextureProperties::generateMipMaps
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render17TextureProperties15generateMipMaps',
    )

  @status.GET
  def _getStatus(self) -> Qt3DRender.QAbstractTexture.Status:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractTexture::Status
    Qt3DRender::Render::TextureProperties::status'.
    """
    #  reads the data member QAbstractTexture::Status
    #      Qt3DRender::Render::TextureProperties::status
    return Qt3DRender.QAbstractTexture.Status(self.uglySide.call(
        'ritual_get_10Qt3DRender6Render17TextureProperties6status',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @width.SET
  def _setWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::Render::TextureProperties::width'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('width', value, int)
    #  writes the data member int
    #      Qt3DRender::Render::TextureProperties::width
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render17TextureProperties5width', value,
    )

  @height.SET
  def _setHeight(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::Render::TextureProperties::height'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('height', value, int)
    #  writes the data member int
    #      Qt3DRender::Render::TextureProperties::height
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render17TextureProperties6height', value,
    )

  @depth.SET
  def _setDepth(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::Render::TextureProperties::depth'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('depth', value, int)
    #  writes the data member int
    #      Qt3DRender::Render::TextureProperties::depth
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render17TextureProperties5depth', value,
    )

  @layers.SET
  def _setLayers(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::Render::TextureProperties::layers'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('layers', value, int)
    #  writes the data member int
    #      Qt3DRender::Render::TextureProperties::layers
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render17TextureProperties6layers', value,
    )

  @mipLevels.SET
  def _setMipLevels(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::Render::TextureProperties::mipLevels'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('mipLevels', value, int)
    #  writes the data member int
    #      Qt3DRender::Render::TextureProperties::mipLevels
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render17TextureProperties9mipLevels', value,
    )

  @samples.SET
  def _setSamples(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::Render::TextureProperties::samples'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('samples', value, int)
    #  writes the data member int
    #      Qt3DRender::Render::TextureProperties::samples
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render17TextureProperties7samples', value,
    )

  @target.SET
  def _setTarget(self, value: Qt3DRender.QAbstractTexture.Target) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractTexture::Target
    Qt3DRender::Render::TextureProperties::target'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QAbstractTexture.Target):
      raise TypeException(
          'target', value, Qt3DRender.QAbstractTexture.Target)
    #  writes the data member QAbstractTexture::Target
    #      Qt3DRender::Render::TextureProperties::target
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render17TextureProperties6target',
        value.value,
    )

  @format.SET
  def _setFormat(
      self,
      value: Qt3DRender.QAbstractTexture.TextureFormat,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractTexture::TextureFormat
    Qt3DRender::Render::TextureProperties::format'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QAbstractTexture.TextureFormat):
      raise TypeException(
          'format', value, Qt3DRender.QAbstractTexture.TextureFormat)
    #  writes the data member QAbstractTexture::TextureFormat
    #      Qt3DRender::Render::TextureProperties::format
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render17TextureProperties6format',
        value.value,
    )

  @generateMipMaps.SET
  def _setGenerateMipMaps(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Render::TextureProperties::generateMipMaps'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('generateMipMaps', value, bool)
    #  writes the data member bool
    #      Qt3DRender::Render::TextureProperties::generateMipMaps
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render17TextureProperties15generateMipMaps',
        value,
    )

  @status.SET
  def _setStatus(self, value: Qt3DRender.QAbstractTexture.Status) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractTexture::Status
    Qt3DRender::Render::TextureProperties::status'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QAbstractTexture.Status):
      raise TypeException(
          'status', value, Qt3DRender.QAbstractTexture.Status)
    #  writes the data member QAbstractTexture::Status
    #      Qt3DRender::Render::TextureProperties::status
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render17TextureProperties6status',
        value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> TextureProperties:
    """
    Gives a new Qt3DRender::Render::TextureProperties made by Qt's copy
    constructor: a C++ Qt3DRender::Render::TextureProperties of its own,
    which Python owns, holding what this one holds.
    """
    return TextureProperties(self)

  def __deepcopy__(self, memo: dict) -> TextureProperties:
    """As '__copy__': C++ copies a Qt3DRender::Render::TextureProperties whole."""
    return TextureProperties(self)

  @overload(THIS)
  def __eq__(self, o: TextureProperties) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::Render::TextureProperties::operator==(const
    TextureProperties &o) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-textureproperties.html

    Parameters
    ----------

    o : TextureProperties
      Passed on as a value: Qt reads the C++
      Qt3DRender::Render::TextureProperties, which stays Python's own.
    """
    #  bool Qt3DRender::Render::TextureProperties::operator==(const
    #      TextureProperties &o) const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render17TexturePropertieseqERKS1_',
        self._valueOf(o),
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
  def __ne__(self, o: TextureProperties) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::Render::TextureProperties::operator!=(const
    TextureProperties &o) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-textureproperties.html

    Parameters
    ----------

    o : TextureProperties
      Passed on as a value: Qt reads the C++
      Qt3DRender::Render::TextureProperties, which stays Python's own.
    """
    #  bool Qt3DRender::Render::TextureProperties::operator!=(const
    #      TextureProperties &o) const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render17TexturePropertiesneERKS1_',
        self._valueOf(o),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::TextureProperties::TextureProperties()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-textureproperties.html
    """
    #  Qt3DRender::Render::TextureProperties::TextureProperties()
    self._noteCreation(TextureProperties, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render17TexturePropertiesC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: TextureProperties) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::TextureProperties::TextureProperties(const
    Qt3DRender::Render::TextureProperties &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-textureproperties.html

    Parameters
    ----------

    other : TextureProperties
      Passed on as a value: Qt reads the C++
      Qt3DRender::Render::TextureProperties, which stays Python's own.
    """
    #  Qt3DRender::Render::TextureProperties::TextureProperties(const
    #      Qt3DRender::Render::TextureProperties &other)
    self._noteCreation(TextureProperties, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render17TexturePropertiesC1ERKS1_',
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
