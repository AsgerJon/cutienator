"""
QVideoTextureHelper::UniformData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qvideotexturehelper_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QVideoTextureHelper::UniformData to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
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


class UniformData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QVideoTextureHelper::UniformData: a plain Python
  object standing in front of one C++ QVideoTextureHelper::UniformData.

  C++ hands a QVideoTextureHelper::UniformData around as a copy, so every C++
  QVideoTextureHelper::UniformData behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QVideoTextureHelper::UniformData yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QVideoTextureHelper::UniformData that Python can read are attributes, 5 in
  all: 'opacity', 'width', 'masteringWhite', 'maxLum', 'redOrAlphaIndex'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QVideoTextureHelper::UniformData::~UniformData()': the destructor:
    Python removes its C++ QVideoTextureHelper::UniformData by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ QVideoTextureHelper::UniformData is created at the first use, not
    by 'QVideoTextureHelper::UniformData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QVideoTextureHelper::UniformData back gives a copy
    the ritual made for Python, in a new cute
    QVideoTextureHelper::UniformData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QVideoTextureHelper::UniformData'

  #  Qt's '~QVideoTextureHelper::UniformData()'. Naming it makes this a value
  #  class: Python owns every C++ QVideoTextureHelper::UniformData behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QVideoTextureHelper11UniformDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QVideoTextureHelper::UniformData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  opacity = Field()
  width = Field()
  masteringWhite = Field()
  maxLum = Field()
  redOrAlphaIndex = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @opacity.GET
  def _getOpacity(self) -> float:
    """
    Reads Qt's data member 'float QVideoTextureHelper::UniformData::opacity'.
    """
    #  reads the data member float QVideoTextureHelper::UniformData::opacity
    return self.uglySide.call(
        'ritual_get_19QVideoTextureHelper11UniformData7opacity',
    )

  @width.GET
  def _getWidth(self) -> float:
    """
    Reads Qt's data member 'float QVideoTextureHelper::UniformData::width'.
    """
    #  reads the data member float QVideoTextureHelper::UniformData::width
    return self.uglySide.call(
        'ritual_get_19QVideoTextureHelper11UniformData5width',
    )

  @masteringWhite.GET
  def _getMasteringWhite(self) -> float:
    """
    Reads Qt's data member 'float
    QVideoTextureHelper::UniformData::masteringWhite'.
    """
    #  reads the data member float
    #      QVideoTextureHelper::UniformData::masteringWhite
    return self.uglySide.call(
        'ritual_get_19QVideoTextureHelper11UniformData14masteringWhite',
    )

  @maxLum.GET
  def _getMaxLum(self) -> float:
    """
    Reads Qt's data member 'float QVideoTextureHelper::UniformData::maxLum'.
    """
    #  reads the data member float QVideoTextureHelper::UniformData::maxLum
    return self.uglySide.call(
        'ritual_get_19QVideoTextureHelper11UniformData6maxLum',
    )

  @redOrAlphaIndex.GET
  def _getRedOrAlphaIndex(self) -> int:
    """
    Reads Qt's data member 'int
    QVideoTextureHelper::UniformData::redOrAlphaIndex'.
    """
    #  reads the data member int
    #      QVideoTextureHelper::UniformData::redOrAlphaIndex
    return self.uglySide.call(
        'ritual_get_19QVideoTextureHelper11UniformData15redOrAlphaIndex',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @opacity.SET
  def _setOpacity(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QVideoTextureHelper::UniformData::opacity'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('opacity', value, int, float)
    #  writes the data member float QVideoTextureHelper::UniformData::opacity
    self.uglySide.call(
        'ritual_set_19QVideoTextureHelper11UniformData7opacity', value,
    )

  @width.SET
  def _setWidth(self, value: float) -> None:
    """
    Writes Qt's data member 'float QVideoTextureHelper::UniformData::width'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('width', value, int, float)
    #  writes the data member float QVideoTextureHelper::UniformData::width
    self.uglySide.call(
        'ritual_set_19QVideoTextureHelper11UniformData5width', value,
    )

  @masteringWhite.SET
  def _setMasteringWhite(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QVideoTextureHelper::UniformData::masteringWhite'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('masteringWhite', value, int, float)
    #  writes the data member float
    #      QVideoTextureHelper::UniformData::masteringWhite
    self.uglySide.call(
        'ritual_set_19QVideoTextureHelper11UniformData14masteringWhite',
        value,
    )

  @maxLum.SET
  def _setMaxLum(self, value: float) -> None:
    """
    Writes Qt's data member 'float QVideoTextureHelper::UniformData::maxLum'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('maxLum', value, int, float)
    #  writes the data member float QVideoTextureHelper::UniformData::maxLum
    self.uglySide.call(
        'ritual_set_19QVideoTextureHelper11UniformData6maxLum', value,
    )

  @redOrAlphaIndex.SET
  def _setRedOrAlphaIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QVideoTextureHelper::UniformData::redOrAlphaIndex'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('redOrAlphaIndex', value, int)
    #  writes the data member int
    #      QVideoTextureHelper::UniformData::redOrAlphaIndex
    self.uglySide.call(
        'ritual_set_19QVideoTextureHelper11UniformData15redOrAlphaIndex',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> UniformData:
    """
    Gives a new QVideoTextureHelper::UniformData made by Qt's copy
    constructor: a C++ QVideoTextureHelper::UniformData of its own, which
    Python owns, holding what this one holds.
    """
    return UniformData(self)

  def __deepcopy__(self, memo: dict) -> UniformData:
    """As '__copy__': C++ copies a QVideoTextureHelper::UniformData whole."""
    return UniformData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QVideoTextureHelper::UniformData::UniformData()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qvideotexturehelper-uniformdata.html#UniformData
    """
    #  QVideoTextureHelper::UniformData::UniformData()
    self._noteCreation(UniformData, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN19QVideoTextureHelper11UniformDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: UniformData) -> None:
    """
    Notes what was given, for Qt's
    'QVideoTextureHelper::UniformData::UniformData(const
    QVideoTextureHelper::UniformData &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qvideotexturehelper-uniformdata.html#UniformData

    Parameters
    ----------

    other : UniformData
      Passed on as a value: Qt reads the C++
      QVideoTextureHelper::UniformData, which stays Python's own.
    """
    #  QVideoTextureHelper::UniformData::UniformData(const
    #      QVideoTextureHelper::UniformData &other)
    self._noteCreation(UniformData, lambda: Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN19QVideoTextureHelper11UniformDataC1ERKS0_',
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
