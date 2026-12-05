"""
QCustomVolumeDirtyBitField binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/qcustom3dvolume_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QCustomVolumeDirtyBitField to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QCustomVolumeDirtyBitField(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCustomVolumeDirtyBitField: a plain Python object
  standing in front of one C++ QCustomVolumeDirtyBitField.

  C++ hands a QCustomVolumeDirtyBitField around as a copy, so every C++
  QCustomVolumeDirtyBitField behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QCustomVolumeDirtyBitField yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QCustomVolumeDirtyBitField that Python can read are attributes, 7 in all:
  'textureDimensionsDirty', 'slicesDirty', 'colorTableDirty',
  'textureDataDirty', 'textureFormatDirty', 'alphaDirty', 'shaderDirty'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCustomVolumeDirtyBitField::~QCustomVolumeDirtyBitField()': the
    destructor: Python removes its C++ QCustomVolumeDirtyBitField by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QCustomVolumeDirtyBitField is created at the first use, not by
    'QCustomVolumeDirtyBitField(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCustomVolumeDirtyBitField back gives a copy the
    ritual made for Python, in a new cute QCustomVolumeDirtyBitField.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCustomVolumeDirtyBitField'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtDataVisualization'

  #  Qt's '~QCustomVolumeDirtyBitField()'. Naming it makes this a value
  #  class: Python owns every C++ QCustomVolumeDirtyBitField behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QCustomVolumeDirtyBitFieldD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCustomVolumeDirtyBitField, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  textureDimensionsDirty = Field()
  slicesDirty = Field()
  colorTableDirty = Field()
  textureDataDirty = Field()
  textureFormatDirty = Field()
  alphaDirty = Field()
  shaderDirty = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @textureDimensionsDirty.GET
  def _getTextureDimensionsDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    QCustomVolumeDirtyBitField::textureDimensionsDirty'.
    """
    #  reads the data member bool
    #      QCustomVolumeDirtyBitField::textureDimensionsDirty
    return self.uglySide.call(
        'ritual_get_26QCustomVolumeDirtyBitField22textureDimensionsDirty',
    )

  @slicesDirty.GET
  def _getSlicesDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QCustomVolumeDirtyBitField::slicesDirty'.
    """
    #  reads the data member bool QCustomVolumeDirtyBitField::slicesDirty
    return self.uglySide.call(
        'ritual_get_26QCustomVolumeDirtyBitField11slicesDirty',
    )

  @colorTableDirty.GET
  def _getColorTableDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    QCustomVolumeDirtyBitField::colorTableDirty'.
    """
    #  reads the data member bool QCustomVolumeDirtyBitField::colorTableDirty
    return self.uglySide.call(
        'ritual_get_26QCustomVolumeDirtyBitField15colorTableDirty',
    )

  @textureDataDirty.GET
  def _getTextureDataDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    QCustomVolumeDirtyBitField::textureDataDirty'.
    """
    #  reads the data member bool
    #      QCustomVolumeDirtyBitField::textureDataDirty
    return self.uglySide.call(
        'ritual_get_26QCustomVolumeDirtyBitField16textureDataDirty',
    )

  @textureFormatDirty.GET
  def _getTextureFormatDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    QCustomVolumeDirtyBitField::textureFormatDirty'.
    """
    #  reads the data member bool
    #      QCustomVolumeDirtyBitField::textureFormatDirty
    return self.uglySide.call(
        'ritual_get_26QCustomVolumeDirtyBitField18textureFormatDirty',
    )

  @alphaDirty.GET
  def _getAlphaDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QCustomVolumeDirtyBitField::alphaDirty'.
    """
    #  reads the data member bool QCustomVolumeDirtyBitField::alphaDirty
    return self.uglySide.call(
        'ritual_get_26QCustomVolumeDirtyBitField10alphaDirty',
    )

  @shaderDirty.GET
  def _getShaderDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QCustomVolumeDirtyBitField::shaderDirty'.
    """
    #  reads the data member bool QCustomVolumeDirtyBitField::shaderDirty
    return self.uglySide.call(
        'ritual_get_26QCustomVolumeDirtyBitField11shaderDirty',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @textureDimensionsDirty.SET
  def _setTextureDimensionsDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QCustomVolumeDirtyBitField::textureDimensionsDirty'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('textureDimensionsDirty', value, bool)
    #  writes the data member bool
    #      QCustomVolumeDirtyBitField::textureDimensionsDirty
    self.uglySide.call(
        'ritual_set_26QCustomVolumeDirtyBitField22textureDimensionsDirty',
        value,
    )

  @slicesDirty.SET
  def _setSlicesDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCustomVolumeDirtyBitField::slicesDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('slicesDirty', value, bool)
    #  writes the data member bool QCustomVolumeDirtyBitField::slicesDirty
    self.uglySide.call(
        'ritual_set_26QCustomVolumeDirtyBitField11slicesDirty', value,
    )

  @colorTableDirty.SET
  def _setColorTableDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QCustomVolumeDirtyBitField::colorTableDirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('colorTableDirty', value, bool)
    #  writes the data member bool
    #      QCustomVolumeDirtyBitField::colorTableDirty
    self.uglySide.call(
        'ritual_set_26QCustomVolumeDirtyBitField15colorTableDirty', value,
    )

  @textureDataDirty.SET
  def _setTextureDataDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QCustomVolumeDirtyBitField::textureDataDirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('textureDataDirty', value, bool)
    #  writes the data member bool
    #      QCustomVolumeDirtyBitField::textureDataDirty
    self.uglySide.call(
        'ritual_set_26QCustomVolumeDirtyBitField16textureDataDirty', value,
    )

  @textureFormatDirty.SET
  def _setTextureFormatDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QCustomVolumeDirtyBitField::textureFormatDirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('textureFormatDirty', value, bool)
    #  writes the data member bool
    #      QCustomVolumeDirtyBitField::textureFormatDirty
    self.uglySide.call(
        'ritual_set_26QCustomVolumeDirtyBitField18textureFormatDirty', value,
    )

  @alphaDirty.SET
  def _setAlphaDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCustomVolumeDirtyBitField::alphaDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('alphaDirty', value, bool)
    #  writes the data member bool QCustomVolumeDirtyBitField::alphaDirty
    self.uglySide.call(
        'ritual_set_26QCustomVolumeDirtyBitField10alphaDirty', value,
    )

  @shaderDirty.SET
  def _setShaderDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCustomVolumeDirtyBitField::shaderDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('shaderDirty', value, bool)
    #  writes the data member bool QCustomVolumeDirtyBitField::shaderDirty
    self.uglySide.call(
        'ritual_set_26QCustomVolumeDirtyBitField11shaderDirty', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCustomVolumeDirtyBitField:
    """
    Gives a new QCustomVolumeDirtyBitField made by Qt's copy constructor: a
    C++ QCustomVolumeDirtyBitField of its own, which Python owns, holding
    what this one holds.
    """
    return QCustomVolumeDirtyBitField(self)

  def __deepcopy__(self, memo: dict) -> QCustomVolumeDirtyBitField:
    """As '__copy__': C++ copies a QCustomVolumeDirtyBitField whole."""
    return QCustomVolumeDirtyBitField(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QCustomVolumeDirtyBitField::QCustomVolumeDirtyBitField()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustomvolumedirtybitfield.html
    """
    #  QCustomVolumeDirtyBitField::QCustomVolumeDirtyBitField()
    self._noteCreation(QCustomVolumeDirtyBitField, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN26QCustomVolumeDirtyBitFieldC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QCustomVolumeDirtyBitField) -> None:
    """
    Notes what was given, for Qt's
    'QCustomVolumeDirtyBitField::QCustomVolumeDirtyBitField(const
    QCustomVolumeDirtyBitField &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustomvolumedirtybitfield.html

    Parameters
    ----------

    other : QCustomVolumeDirtyBitField
      Passed on as a value: Qt reads the C++ QCustomVolumeDirtyBitField,
      which stays Python's own.
    """
    #  QCustomVolumeDirtyBitField::QCustomVolumeDirtyBitField(const
    #      QCustomVolumeDirtyBitField &other)
    self._noteCreation(QCustomVolumeDirtyBitField, lambda: Rituals.callFrom(
        'QtDataVisualization',
        'ritual_ZN26QCustomVolumeDirtyBitFieldC1ERKS_',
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
