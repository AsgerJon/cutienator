"""
Qt3DRender::Render::TextureParameters binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/texture_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means Qt3DRender::Render::TextureParameters to be private: it declares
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


class TextureParameters(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::Render::TextureParameters: a plain Python
  object standing in front of one C++ Qt3DRender::Render::TextureParameters.

  C++ hands a Qt3DRender::Render::TextureParameters around as a copy, so
  every C++ Qt3DRender::Render::TextureParameters behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::TextureParameters that has a
  ritual and that Python can call so far, 2 names in all: '__eq__', '__ne__'.
  It can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's Qt3DRender::Render::TextureParameters that Python can read are
  attributes, 8 in all: 'magnificationFilter', 'minificationFilter',
  'wrapModeX', 'wrapModeY', 'wrapModeZ', 'maximumAnisotropy',
  'comparisonFunction', 'comparisonMode'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::TextureParameters::~TextureParameters()': the
    destructor: Python removes its C++ Qt3DRender::Render::TextureParameters
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::TextureParameters is created at the first
    use, not by 'Qt3DRender::Render::TextureParameters(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::Render::TextureParameters back gives a
    copy the ritual made for Python, in a new cute
    Qt3DRender::Render::TextureParameters.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::TextureParameters'

  #  Qt's '~Qt3DRender::Render::TextureParameters()'. Naming it makes this a
  #  value class: Python owns every C++ Qt3DRender::Render::TextureParameters
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender6Render17TextureParametersD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::TextureParameters, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  magnificationFilter = Field()
  minificationFilter = Field()
  wrapModeX = Field()
  wrapModeY = Field()
  wrapModeZ = Field()
  maximumAnisotropy = Field()
  comparisonFunction = Field()
  comparisonMode = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @magnificationFilter.GET
  def _getMagnificationFilter(self) -> Qt3DRender.QAbstractTexture.Filter:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractTexture::Filter
    Qt3DRender::Render::TextureParameters::magnificationFilter'.
    """
    #  reads the data member QAbstractTexture::Filter
    #      Qt3DRender::Render::TextureParameters::magnificationFilter
    return Qt3DRender.QAbstractTexture.Filter(self.uglySide.call(
        'ritual_get_10Qt3DRender6Render17TextureParameters19magnificationFi'
        'lter',
    ))

  @minificationFilter.GET
  def _getMinificationFilter(self) -> Qt3DRender.QAbstractTexture.Filter:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractTexture::Filter
    Qt3DRender::Render::TextureParameters::minificationFilter'.
    """
    #  reads the data member QAbstractTexture::Filter
    #      Qt3DRender::Render::TextureParameters::minificationFilter
    return Qt3DRender.QAbstractTexture.Filter(self.uglySide.call(
        'ritual_get_10Qt3DRender6Render17TextureParameters18minificationFil'
        'ter',
    ))

  @wrapModeX.GET
  def _getWrapModeX(self) -> Qt3DRender.QTextureWrapMode.WrapMode:
    """
    Reads Qt's data member 'Qt3DRender::QTextureWrapMode::WrapMode
    Qt3DRender::Render::TextureParameters::wrapModeX'.
    """
    #  reads the data member QTextureWrapMode::WrapMode
    #      Qt3DRender::Render::TextureParameters::wrapModeX
    return Qt3DRender.QTextureWrapMode.WrapMode(self.uglySide.call(
        'ritual_get_10Qt3DRender6Render17TextureParameters9wrapModeX',
    ))

  @wrapModeY.GET
  def _getWrapModeY(self) -> Qt3DRender.QTextureWrapMode.WrapMode:
    """
    Reads Qt's data member 'Qt3DRender::QTextureWrapMode::WrapMode
    Qt3DRender::Render::TextureParameters::wrapModeY'.
    """
    #  reads the data member QTextureWrapMode::WrapMode
    #      Qt3DRender::Render::TextureParameters::wrapModeY
    return Qt3DRender.QTextureWrapMode.WrapMode(self.uglySide.call(
        'ritual_get_10Qt3DRender6Render17TextureParameters9wrapModeY',
    ))

  @wrapModeZ.GET
  def _getWrapModeZ(self) -> Qt3DRender.QTextureWrapMode.WrapMode:
    """
    Reads Qt's data member 'Qt3DRender::QTextureWrapMode::WrapMode
    Qt3DRender::Render::TextureParameters::wrapModeZ'.
    """
    #  reads the data member QTextureWrapMode::WrapMode
    #      Qt3DRender::Render::TextureParameters::wrapModeZ
    return Qt3DRender.QTextureWrapMode.WrapMode(self.uglySide.call(
        'ritual_get_10Qt3DRender6Render17TextureParameters9wrapModeZ',
    ))

  @maximumAnisotropy.GET
  def _getMaximumAnisotropy(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DRender::Render::TextureParameters::maximumAnisotropy'.
    """
    #  reads the data member float
    #      Qt3DRender::Render::TextureParameters::maximumAnisotropy
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render17TextureParameters17maximumAnisotro'
        'py',
    )

  @comparisonFunction.GET
  def _getComparisonFunction(
      self,
  ) -> Qt3DRender.QAbstractTexture.ComparisonFunction:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractTexture::ComparisonFunction
    Qt3DRender::Render::TextureParameters::comparisonFunction'.
    """
    #  reads the data member QAbstractTexture::ComparisonFunction
    #      Qt3DRender::Render::TextureParameters::comparisonFunction
    return Qt3DRender.QAbstractTexture.ComparisonFunction(self.uglySide.call(
        'ritual_get_10Qt3DRender6Render17TextureParameters18comparisonFunct'
        'ion',
    ))

  @comparisonMode.GET
  def _getComparisonMode(self) -> Qt3DRender.QAbstractTexture.ComparisonMode:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractTexture::ComparisonMode
    Qt3DRender::Render::TextureParameters::comparisonMode'.
    """
    #  reads the data member QAbstractTexture::ComparisonMode
    #      Qt3DRender::Render::TextureParameters::comparisonMode
    return Qt3DRender.QAbstractTexture.ComparisonMode(self.uglySide.call(
        'ritual_get_10Qt3DRender6Render17TextureParameters14comparisonMode',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @magnificationFilter.SET
  def _setMagnificationFilter(
      self,
      value: Qt3DRender.QAbstractTexture.Filter,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractTexture::Filter
    Qt3DRender::Render::TextureParameters::magnificationFilter'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QAbstractTexture.Filter):
      raise TypeException(
          'magnificationFilter', value, Qt3DRender.QAbstractTexture.Filter)
    #  writes the data member QAbstractTexture::Filter
    #      Qt3DRender::Render::TextureParameters::magnificationFilter
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render17TextureParameters19magnificationFi'
        'lter',
        value.value,
    )

  @minificationFilter.SET
  def _setMinificationFilter(
      self,
      value: Qt3DRender.QAbstractTexture.Filter,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractTexture::Filter
    Qt3DRender::Render::TextureParameters::minificationFilter'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QAbstractTexture.Filter):
      raise TypeException(
          'minificationFilter', value, Qt3DRender.QAbstractTexture.Filter)
    #  writes the data member QAbstractTexture::Filter
    #      Qt3DRender::Render::TextureParameters::minificationFilter
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render17TextureParameters18minificationFil'
        'ter',
        value.value,
    )

  @wrapModeX.SET
  def _setWrapModeX(
      self,
      value: Qt3DRender.QTextureWrapMode.WrapMode,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTextureWrapMode::WrapMode
    Qt3DRender::Render::TextureParameters::wrapModeX'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QTextureWrapMode.WrapMode):
      raise TypeException(
          'wrapModeX', value, Qt3DRender.QTextureWrapMode.WrapMode)
    #  writes the data member QTextureWrapMode::WrapMode
    #      Qt3DRender::Render::TextureParameters::wrapModeX
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render17TextureParameters9wrapModeX',
        value.value,
    )

  @wrapModeY.SET
  def _setWrapModeY(
      self,
      value: Qt3DRender.QTextureWrapMode.WrapMode,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTextureWrapMode::WrapMode
    Qt3DRender::Render::TextureParameters::wrapModeY'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QTextureWrapMode.WrapMode):
      raise TypeException(
          'wrapModeY', value, Qt3DRender.QTextureWrapMode.WrapMode)
    #  writes the data member QTextureWrapMode::WrapMode
    #      Qt3DRender::Render::TextureParameters::wrapModeY
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render17TextureParameters9wrapModeY',
        value.value,
    )

  @wrapModeZ.SET
  def _setWrapModeZ(
      self,
      value: Qt3DRender.QTextureWrapMode.WrapMode,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QTextureWrapMode::WrapMode
    Qt3DRender::Render::TextureParameters::wrapModeZ'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QTextureWrapMode.WrapMode):
      raise TypeException(
          'wrapModeZ', value, Qt3DRender.QTextureWrapMode.WrapMode)
    #  writes the data member QTextureWrapMode::WrapMode
    #      Qt3DRender::Render::TextureParameters::wrapModeZ
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render17TextureParameters9wrapModeZ',
        value.value,
    )

  @maximumAnisotropy.SET
  def _setMaximumAnisotropy(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DRender::Render::TextureParameters::maximumAnisotropy'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('maximumAnisotropy', value, int, float)
    #  writes the data member float
    #      Qt3DRender::Render::TextureParameters::maximumAnisotropy
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render17TextureParameters17maximumAnisotro'
        'py',
        value,
    )

  @comparisonFunction.SET
  def _setComparisonFunction(
      self,
      value: Qt3DRender.QAbstractTexture.ComparisonFunction,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractTexture::ComparisonFunction
    Qt3DRender::Render::TextureParameters::comparisonFunction'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QAbstractTexture.ComparisonFunction):
      raise TypeException(
          'comparisonFunction', value, Qt3DRender.QAbstractTexture.ComparisonFunction)
    #  writes the data member QAbstractTexture::ComparisonFunction
    #      Qt3DRender::Render::TextureParameters::comparisonFunction
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render17TextureParameters18comparisonFunct'
        'ion',
        value.value,
    )

  @comparisonMode.SET
  def _setComparisonMode(
      self,
      value: Qt3DRender.QAbstractTexture.ComparisonMode,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractTexture::ComparisonMode
    Qt3DRender::Render::TextureParameters::comparisonMode'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QAbstractTexture.ComparisonMode):
      raise TypeException(
          'comparisonMode', value, Qt3DRender.QAbstractTexture.ComparisonMode)
    #  writes the data member QAbstractTexture::ComparisonMode
    #      Qt3DRender::Render::TextureParameters::comparisonMode
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render17TextureParameters14comparisonMode',
        value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> TextureParameters:
    """
    Gives a new Qt3DRender::Render::TextureParameters made by Qt's copy
    constructor: a C++ Qt3DRender::Render::TextureParameters of its own,
    which Python owns, holding what this one holds.
    """
    return TextureParameters(self)

  def __deepcopy__(self, memo: dict) -> TextureParameters:
    """As '__copy__': C++ copies a Qt3DRender::Render::TextureParameters whole."""
    return TextureParameters(self)

  @overload(THIS)
  def __eq__(self, o: TextureParameters) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::Render::TextureParameters::operator==(const
    TextureParameters &o) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-textureparameters.html

    Parameters
    ----------

    o : TextureParameters
      Passed on as a value: Qt reads the C++
      Qt3DRender::Render::TextureParameters, which stays Python's own.
    """
    #  bool Qt3DRender::Render::TextureParameters::operator==(const
    #      TextureParameters &o) const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render17TextureParameterseqERKS1_',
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
  def __ne__(self, o: TextureParameters) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::Render::TextureParameters::operator!=(const
    TextureParameters &o) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-textureparameters.html

    Parameters
    ----------

    o : TextureParameters
      Passed on as a value: Qt reads the C++
      Qt3DRender::Render::TextureParameters, which stays Python's own.
    """
    #  bool Qt3DRender::Render::TextureParameters::operator!=(const
    #      TextureParameters &o) const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render17TextureParametersneERKS1_',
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
    'Qt3DRender::Render::TextureParameters::TextureParameters()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-textureparameters.html
    """
    #  Qt3DRender::Render::TextureParameters::TextureParameters()
    self._noteCreation(TextureParameters, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render17TextureParametersC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: TextureParameters) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::TextureParameters::TextureParameters(const
    Qt3DRender::Render::TextureParameters &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-textureparameters.html

    Parameters
    ----------

    other : TextureParameters
      Passed on as a value: Qt reads the C++
      Qt3DRender::Render::TextureParameters, which stays Python's own.
    """
    #  Qt3DRender::Render::TextureParameters::TextureParameters(const
    #      Qt3DRender::Render::TextureParameters &other)
    self._noteCreation(TextureParameters, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render17TextureParametersC1ERKS1_',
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
