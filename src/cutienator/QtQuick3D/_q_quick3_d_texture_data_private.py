"""
QQuick3DTextureDataPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dtexturedata_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuick3DTextureDataPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QQuick3DObjectPrivate, QQuick3DTextureData


class QQuick3DTextureDataPrivate(QQuick3DObjectPrivate):
  """
  The cute side of Qt's QQuick3DTextureDataPrivate: a plain Python object
  standing in front of one C++ QQuick3DTextureDataPrivate.

  It is built on the cute 'QQuick3DObjectPrivate', as Qt's
  QQuick3DTextureDataPrivate is built on Qt's QQuick3DObjectPrivate, and has
  everything that class has.

  What exists
  -----------

  No function of Qt's QQuick3DTextureDataPrivate yet. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQuick3DTextureDataPrivate that Python can read are attributes, 6 in all:
  'textureData', 'size', 'depth', 'format', 'hasTransparency',
  'textureDataDirty'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQuick3DTextureDataPrivate is created at the first use, not by
    'QQuick3DTextureDataPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DTextureDataPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DTextureDataPrivate'

  #  A C++ QQuick3DTextureDataPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuick3DTextureDataPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DTextureDataPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  textureData = Field()
  size = Field()
  depth = Field()
  format = Field()
  hasTransparency = Field()
  textureDataDirty = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @textureData.GET
  def _getTextureData(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QQuick3DTextureDataPrivate::textureData' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuick3DTextureDataPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray
    #      QQuick3DTextureDataPrivate::textureData
    address = self.uglySide.call(
        'ritual_get_26QQuick3DTextureDataPrivate11textureData',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @size.GET
  def _getSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QQuick3DTextureDataPrivate::size' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuick3DTextureDataPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QSize QQuick3DTextureDataPrivate::size
    address = self.uglySide.call(
        'ritual_get_26QQuick3DTextureDataPrivate4size',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @depth.GET
  def _getDepth(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DTextureDataPrivate::depth'.
    """
    #  reads the data member int QQuick3DTextureDataPrivate::depth
    return self.uglySide.call(
        'ritual_get_26QQuick3DTextureDataPrivate5depth',
    )

  @format.GET
  def _getFormat(self) -> QQuick3DTextureData.Format:
    """
    Reads Qt's data member 'QQuick3DTextureData::Format
    QQuick3DTextureDataPrivate::format'.
    """
    #  reads the data member QQuick3DTextureData::Format
    #      QQuick3DTextureDataPrivate::format
    return QQuick3DTextureData.Format(self.uglySide.call(
        'ritual_get_26QQuick3DTextureDataPrivate6format',
    ))

  @hasTransparency.GET
  def _getHasTransparency(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuick3DTextureDataPrivate::hasTransparency'.
    """
    #  reads the data member bool QQuick3DTextureDataPrivate::hasTransparency
    return self.uglySide.call(
        'ritual_get_26QQuick3DTextureDataPrivate15hasTransparency',
    )

  @textureDataDirty.GET
  def _getTextureDataDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuick3DTextureDataPrivate::textureDataDirty'.
    """
    #  reads the data member bool
    #      QQuick3DTextureDataPrivate::textureDataDirty
    return self.uglySide.call(
        'ritual_get_26QQuick3DTextureDataPrivate16textureDataDirty',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @textureData.SET
  def _setTextureData(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QQuick3DTextureDataPrivate::textureData'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('textureData', value, QByteArray)
    #  writes the data member QByteArray
    #      QQuick3DTextureDataPrivate::textureData
    self.uglySide.call(
        'ritual_set_26QQuick3DTextureDataPrivate11textureData',
        self._valueOf(value),
    )

  @size.SET
  def _setSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QQuick3DTextureDataPrivate::size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('size', value, QSize)
    #  writes the data member QSize QQuick3DTextureDataPrivate::size
    self.uglySide.call(
        'ritual_set_26QQuick3DTextureDataPrivate4size', self._valueOf(value),
    )

  @depth.SET
  def _setDepth(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DTextureDataPrivate::depth'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('depth', value, int)
    #  writes the data member int QQuick3DTextureDataPrivate::depth
    self.uglySide.call(
        'ritual_set_26QQuick3DTextureDataPrivate5depth', value,
    )

  @format.SET
  def _setFormat(self, value: QQuick3DTextureData.Format) -> None:
    """
    Writes Qt's data member 'QQuick3DTextureData::Format
    QQuick3DTextureDataPrivate::format'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DTextureData.Format):
      raise TypeException('format', value, QQuick3DTextureData.Format)
    #  writes the data member QQuick3DTextureData::Format
    #      QQuick3DTextureDataPrivate::format
    self.uglySide.call(
        'ritual_set_26QQuick3DTextureDataPrivate6format', value.value,
    )

  @hasTransparency.SET
  def _setHasTransparency(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuick3DTextureDataPrivate::hasTransparency'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasTransparency', value, bool)
    #  writes the data member bool
    #      QQuick3DTextureDataPrivate::hasTransparency
    self.uglySide.call(
        'ritual_set_26QQuick3DTextureDataPrivate15hasTransparency', value,
    )

  @textureDataDirty.SET
  def _setTextureDataDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuick3DTextureDataPrivate::textureDataDirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('textureDataDirty', value, bool)
    #  writes the data member bool
    #      QQuick3DTextureDataPrivate::textureDataDirty
    self.uglySide.call(
        'ritual_set_26QQuick3DTextureDataPrivate16textureDataDirty', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DTextureDataPrivate::QQuick3DTextureDataPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dtexturedataprivate.html
    """
    #  QQuick3DTextureDataPrivate::QQuick3DTextureDataPrivate()
    self._noteCreation(QQuick3DTextureDataPrivate, lambda: Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN26QQuick3DTextureDataPrivateC1Ev',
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
