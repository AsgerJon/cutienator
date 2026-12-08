"""
Qt3DCore::QTransformData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/6.12.0/Qt3DCore/private/qtransform_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means Qt3DCore::QTransformData to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QTransformData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DCore::QTransformData: a plain Python object
  standing in front of one C++ Qt3DCore::QTransformData.

  C++ hands a Qt3DCore::QTransformData around as a copy, so every C++
  Qt3DCore::QTransformData behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's Qt3DCore::QTransformData yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DCore::QTransformData that Python can read are attributes, 3 in all:
  'rotation', 'scale', 'translation'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DCore::QTransformData::~QTransformData()': the destructor:
    Python removes its C++ Qt3DCore::QTransformData by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ Qt3DCore::QTransformData is created at the first use, not by
    'Qt3DCore::QTransformData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DCore::QTransformData back gives a copy the ritual
    made for Python, in a new cute Qt3DCore::QTransformData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::QTransformData'

  #  Qt's '~Qt3DCore::QTransformData()'. Naming it makes this a value class:
  #  Python owns every C++ Qt3DCore::QTransformData behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8Qt3DCore14QTransformDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DCore::QTransformData, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  rotation = Field()
  scale = Field()
  translation = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rotation.GET
  def _getRotation(self) -> QQuaternion:
    """
    Reads Qt's data member 'QQuaternion Qt3DCore::QTransformData::rotation'
    in place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DCore::QTransformData. It keeps this object
    alive while it is held.
    """
    #  reads the data member QQuaternion Qt3DCore::QTransformData::rotation
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore14QTransformData8rotation',
    )
    from ..QtGui import QQuaternion
    return QQuaternion._cuteInside(address, self)

  @scale.GET
  def _getScale(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D Qt3DCore::QTransformData::scale' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DCore::QTransformData. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVector3D Qt3DCore::QTransformData::scale
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore14QTransformData5scale',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @translation.GET
  def _getTranslation(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D Qt3DCore::QTransformData::translation'
    in place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DCore::QTransformData. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVector3D Qt3DCore::QTransformData::translation
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore14QTransformData11translation',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rotation.SET
  def _setRotation(self, value: QQuaternion) -> None:
    """
    Writes Qt's data member 'QQuaternion Qt3DCore::QTransformData::rotation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QQuaternion
    if not isinstance(value, QQuaternion):
      raise TypeException('rotation', value, QQuaternion)
    #  writes the data member QQuaternion Qt3DCore::QTransformData::rotation
    self.uglySide.call(
        'ritual_set_8Qt3DCore14QTransformData8rotation',
        self._valueOf(value),
    )

  @scale.SET
  def _setScale(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D Qt3DCore::QTransformData::scale'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('scale', value, QVector3D)
    #  writes the data member QVector3D Qt3DCore::QTransformData::scale
    self.uglySide.call(
        'ritual_set_8Qt3DCore14QTransformData5scale', self._valueOf(value),
    )

  @translation.SET
  def _setTranslation(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    Qt3DCore::QTransformData::translation'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('translation', value, QVector3D)
    #  writes the data member QVector3D Qt3DCore::QTransformData::translation
    self.uglySide.call(
        'ritual_set_8Qt3DCore14QTransformData11translation',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTransformData:
    """
    Gives a new Qt3DCore::QTransformData made by Qt's copy constructor: a C++
    Qt3DCore::QTransformData of its own, which Python owns, holding what this
    one holds.
    """
    return QTransformData(self)

  def __deepcopy__(self, memo: dict) -> QTransformData:
    """As '__copy__': C++ copies a Qt3DCore::QTransformData whole."""
    return QTransformData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::QTransformData::QTransformData()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qtransformdata.html#QTransformData
    """
    #  Qt3DCore::QTransformData::QTransformData()
    self._noteCreation(QTransformData, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore14QTransformDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QTransformData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::QTransformData::QTransformData(const Qt3DCore::QTransformData
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qtransformdata.html#QTransformData

    Parameters
    ----------

    other : QTransformData
      Passed on as a value: Qt reads the C++ Qt3DCore::QTransformData, which
      stays Python's own.
    """
    #  Qt3DCore::QTransformData::QTransformData(const
    #      Qt3DCore::QTransformData &other)
    self._noteCreation(QTransformData, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore14QTransformDataC1ERKS0_',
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
