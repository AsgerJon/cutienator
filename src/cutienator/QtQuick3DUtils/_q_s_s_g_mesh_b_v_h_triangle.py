"""
QSSGMeshBVHTriangle binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgmeshbvh_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QSSGMeshBVHTriangle to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QSSGMeshBVHTriangle(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGMeshBVHTriangle: a plain Python object standing
  in front of one C++ QSSGMeshBVHTriangle.

  C++ hands a QSSGMeshBVHTriangle around as a copy, so every C++
  QSSGMeshBVHTriangle behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGMeshBVHTriangle yet. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QSSGMeshBVHTriangle that
  Python can read are attributes, 7 in all: 'bounds', 'vertex1', 'vertex2',
  'vertex3', 'uvCoord1', 'uvCoord2', 'uvCoord3'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGMeshBVHTriangle::~QSSGMeshBVHTriangle()': the destructor:
    Python removes its C++ QSSGMeshBVHTriangle by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QSSGMeshBVHTriangle is created at the first use, not by
    'QSSGMeshBVHTriangle(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGMeshBVHTriangle back gives a copy the ritual made
    for Python, in a new cute QSSGMeshBVHTriangle.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGMeshBVHTriangle'

  #  Qt's '~QSSGMeshBVHTriangle()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGMeshBVHTriangle behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QSSGMeshBVHTriangleD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGMeshBVHTriangle, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  bounds = Field()
  vertex1 = Field()
  vertex2 = Field()
  vertex3 = Field()
  uvCoord1 = Field()
  uvCoord2 = Field()
  uvCoord3 = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @bounds.GET
  def _getBounds(self) -> QSSGBounds3:
    """
    Reads Qt's data member 'QSSGBounds3 QSSGMeshBVHTriangle::bounds' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGMeshBVHTriangle. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSSGBounds3 QSSGMeshBVHTriangle::bounds
    address = self.uglySide.call('ritual_get_19QSSGMeshBVHTriangle6bounds')
    from . import QSSGBounds3
    return QSSGBounds3._cuteInside(address, self)

  @vertex1.GET
  def _getVertex1(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QSSGMeshBVHTriangle::vertex1' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSSGMeshBVHTriangle. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector3D QSSGMeshBVHTriangle::vertex1
    address = self.uglySide.call('ritual_get_19QSSGMeshBVHTriangle7vertex1')
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @vertex2.GET
  def _getVertex2(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QSSGMeshBVHTriangle::vertex2' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSSGMeshBVHTriangle. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector3D QSSGMeshBVHTriangle::vertex2
    address = self.uglySide.call('ritual_get_19QSSGMeshBVHTriangle7vertex2')
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @vertex3.GET
  def _getVertex3(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QSSGMeshBVHTriangle::vertex3' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSSGMeshBVHTriangle. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector3D QSSGMeshBVHTriangle::vertex3
    address = self.uglySide.call('ritual_get_19QSSGMeshBVHTriangle7vertex3')
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @uvCoord1.GET
  def _getUvCoord1(self) -> QVector2D:
    """
    Reads Qt's data member 'QVector2D QSSGMeshBVHTriangle::uvCoord1' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGMeshBVHTriangle. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector2D QSSGMeshBVHTriangle::uvCoord1
    address = self.uglySide.call('ritual_get_19QSSGMeshBVHTriangle8uvCoord1')
    from ..QtGui import QVector2D
    return QVector2D._cuteInside(address, self)

  @uvCoord2.GET
  def _getUvCoord2(self) -> QVector2D:
    """
    Reads Qt's data member 'QVector2D QSSGMeshBVHTriangle::uvCoord2' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGMeshBVHTriangle. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector2D QSSGMeshBVHTriangle::uvCoord2
    address = self.uglySide.call('ritual_get_19QSSGMeshBVHTriangle8uvCoord2')
    from ..QtGui import QVector2D
    return QVector2D._cuteInside(address, self)

  @uvCoord3.GET
  def _getUvCoord3(self) -> QVector2D:
    """
    Reads Qt's data member 'QVector2D QSSGMeshBVHTriangle::uvCoord3' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGMeshBVHTriangle. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector2D QSSGMeshBVHTriangle::uvCoord3
    address = self.uglySide.call('ritual_get_19QSSGMeshBVHTriangle8uvCoord3')
    from ..QtGui import QVector2D
    return QVector2D._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @bounds.SET
  def _setBounds(self, value: QSSGBounds3) -> None:
    """
    Writes Qt's data member 'QSSGBounds3 QSSGMeshBVHTriangle::bounds'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGBounds3
    if not isinstance(value, QSSGBounds3):
      raise TypeException('bounds', value, QSSGBounds3)
    #  writes the data member QSSGBounds3 QSSGMeshBVHTriangle::bounds
    self.uglySide.call(
        'ritual_set_19QSSGMeshBVHTriangle6bounds', self._valueOf(value),
    )

  @vertex1.SET
  def _setVertex1(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QSSGMeshBVHTriangle::vertex1'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('vertex1', value, QVector3D)
    #  writes the data member QVector3D QSSGMeshBVHTriangle::vertex1
    self.uglySide.call(
        'ritual_set_19QSSGMeshBVHTriangle7vertex1', self._valueOf(value),
    )

  @vertex2.SET
  def _setVertex2(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QSSGMeshBVHTriangle::vertex2'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('vertex2', value, QVector3D)
    #  writes the data member QVector3D QSSGMeshBVHTriangle::vertex2
    self.uglySide.call(
        'ritual_set_19QSSGMeshBVHTriangle7vertex2', self._valueOf(value),
    )

  @vertex3.SET
  def _setVertex3(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QSSGMeshBVHTriangle::vertex3'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('vertex3', value, QVector3D)
    #  writes the data member QVector3D QSSGMeshBVHTriangle::vertex3
    self.uglySide.call(
        'ritual_set_19QSSGMeshBVHTriangle7vertex3', self._valueOf(value),
    )

  @uvCoord1.SET
  def _setUvCoord1(self, value: QVector2D) -> None:
    """
    Writes Qt's data member 'QVector2D QSSGMeshBVHTriangle::uvCoord1'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector2D
    if not isinstance(value, QVector2D):
      raise TypeException('uvCoord1', value, QVector2D)
    #  writes the data member QVector2D QSSGMeshBVHTriangle::uvCoord1
    self.uglySide.call(
        'ritual_set_19QSSGMeshBVHTriangle8uvCoord1', self._valueOf(value),
    )

  @uvCoord2.SET
  def _setUvCoord2(self, value: QVector2D) -> None:
    """
    Writes Qt's data member 'QVector2D QSSGMeshBVHTriangle::uvCoord2'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector2D
    if not isinstance(value, QVector2D):
      raise TypeException('uvCoord2', value, QVector2D)
    #  writes the data member QVector2D QSSGMeshBVHTriangle::uvCoord2
    self.uglySide.call(
        'ritual_set_19QSSGMeshBVHTriangle8uvCoord2', self._valueOf(value),
    )

  @uvCoord3.SET
  def _setUvCoord3(self, value: QVector2D) -> None:
    """
    Writes Qt's data member 'QVector2D QSSGMeshBVHTriangle::uvCoord3'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector2D
    if not isinstance(value, QVector2D):
      raise TypeException('uvCoord3', value, QVector2D)
    #  writes the data member QVector2D QSSGMeshBVHTriangle::uvCoord3
    self.uglySide.call(
        'ritual_set_19QSSGMeshBVHTriangle8uvCoord3', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGMeshBVHTriangle:
    """
    Gives a new QSSGMeshBVHTriangle made by Qt's copy constructor: a C++
    QSSGMeshBVHTriangle of its own, which Python owns, holding what this one
    holds.
    """
    return QSSGMeshBVHTriangle(self)

  def __deepcopy__(self, memo: dict) -> QSSGMeshBVHTriangle:
    """As '__copy__': C++ copies a QSSGMeshBVHTriangle whole."""
    return QSSGMeshBVHTriangle(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGMeshBVHTriangle::QSSGMeshBVHTriangle()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmeshbvhtriangle.html#QSSGMeshBVHTriangle
    """
    #  QSSGMeshBVHTriangle::QSSGMeshBVHTriangle()
    self._noteCreation(QSSGMeshBVHTriangle, lambda: Rituals.callFrom(
        'QtQuick3DUtils', 'ritual_ZN19QSSGMeshBVHTriangleC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGMeshBVHTriangle) -> None:
    """
    Notes what was given, for Qt's
    'QSSGMeshBVHTriangle::QSSGMeshBVHTriangle(const QSSGMeshBVHTriangle
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmeshbvhtriangle.html#QSSGMeshBVHTriangle

    Parameters
    ----------

    other : QSSGMeshBVHTriangle
      Passed on as a value: Qt reads the C++ QSSGMeshBVHTriangle, which stays
      Python's own.
    """
    #  QSSGMeshBVHTriangle::QSSGMeshBVHTriangle(const QSSGMeshBVHTriangle
    #      &other)
    self._noteCreation(QSSGMeshBVHTriangle, lambda: Rituals.callFrom(
        'QtQuick3DUtils', 'ritual_ZN19QSSGMeshBVHTriangleC1ERKS_',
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
