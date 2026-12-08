"""
QQuick3DInstancingPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dinstancing_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuick3DInstancingPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QQuick3DObjectPrivate


class QQuick3DInstancingPrivate(QQuick3DObjectPrivate):
  """
  The cute side of Qt's QQuick3DInstancingPrivate: a plain Python object
  standing in front of one C++ QQuick3DInstancingPrivate.

  It is built on the cute 'QQuick3DObjectPrivate', as Qt's
  QQuick3DInstancingPrivate is built on Qt's QQuick3DObjectPrivate, and has
  everything that class has.

  What exists
  -----------

  No function of Qt's QQuick3DInstancingPrivate yet. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQuick3DInstancingPrivate that Python can read are attributes, 8 in all:
  'm_instanceCountOverride', 'm_instanceCount', 'm_hasTransparency',
  'm_instanceDataChanged', 'm_instanceCountOverrideChanged',
  'm_depthSortingEnabled', 'm_shadowBoundsMinimum', 'm_shadowBoundsMaximum';
  see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQuick3DInstancingPrivate is created at the first use, not by
    'QQuick3DInstancingPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DInstancingPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DInstancingPrivate'

  #  A C++ QQuick3DInstancingPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuick3DInstancingPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DInstancingPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_instanceCountOverride = Field()
  m_instanceCount = Field()
  m_hasTransparency = Field()
  m_instanceDataChanged = Field()
  m_instanceCountOverrideChanged = Field()
  m_depthSortingEnabled = Field()
  m_shadowBoundsMinimum = Field()
  m_shadowBoundsMaximum = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_instanceCountOverride.GET
  def _getM_instanceCountOverride(self) -> int:
    """
    Reads Qt's data member 'int
    QQuick3DInstancingPrivate::m_instanceCountOverride'.
    """
    #  reads the data member int
    #      QQuick3DInstancingPrivate::m_instanceCountOverride
    return self.uglySide.call(
        'ritual_get_25QQuick3DInstancingPrivate23m_instanceCountOverride',
    )

  @m_instanceCount.GET
  def _getM_instanceCount(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DInstancingPrivate::m_instanceCount'.
    """
    #  reads the data member int QQuick3DInstancingPrivate::m_instanceCount
    return self.uglySide.call(
        'ritual_get_25QQuick3DInstancingPrivate15m_instanceCount',
    )

  @m_hasTransparency.GET
  def _getM_hasTransparency(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuick3DInstancingPrivate::m_hasTransparency'.
    """
    #  reads the data member bool
    #      QQuick3DInstancingPrivate::m_hasTransparency
    return self.uglySide.call(
        'ritual_get_25QQuick3DInstancingPrivate17m_hasTransparency',
    )

  @m_instanceDataChanged.GET
  def _getM_instanceDataChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuick3DInstancingPrivate::m_instanceDataChanged'.
    """
    #  reads the data member bool
    #      QQuick3DInstancingPrivate::m_instanceDataChanged
    return self.uglySide.call(
        'ritual_get_25QQuick3DInstancingPrivate21m_instanceDataChanged',
    )

  @m_instanceCountOverrideChanged.GET
  def _getM_instanceCountOverrideChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuick3DInstancingPrivate::m_instanceCountOverrideChanged'.
    """
    #  reads the data member bool
    #      QQuick3DInstancingPrivate::m_instanceCountOverrideChanged
    return self.uglySide.call(
        'ritual_get_25QQuick3DInstancingPrivate30m_instanceCountOverrideCha'
        'nged',
    )

  @m_depthSortingEnabled.GET
  def _getM_depthSortingEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuick3DInstancingPrivate::m_depthSortingEnabled'.
    """
    #  reads the data member bool
    #      QQuick3DInstancingPrivate::m_depthSortingEnabled
    return self.uglySide.call(
        'ritual_get_25QQuick3DInstancingPrivate21m_depthSortingEnabled',
    )

  @m_shadowBoundsMinimum.GET
  def _getM_shadowBoundsMinimum(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    QQuick3DInstancingPrivate::m_shadowBoundsMinimum' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuick3DInstancingPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D
    #      QQuick3DInstancingPrivate::m_shadowBoundsMinimum
    address = self.uglySide.call(
        'ritual_get_25QQuick3DInstancingPrivate21m_shadowBoundsMinimum',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_shadowBoundsMaximum.GET
  def _getM_shadowBoundsMaximum(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    QQuick3DInstancingPrivate::m_shadowBoundsMaximum' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuick3DInstancingPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D
    #      QQuick3DInstancingPrivate::m_shadowBoundsMaximum
    address = self.uglySide.call(
        'ritual_get_25QQuick3DInstancingPrivate21m_shadowBoundsMaximum',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_instanceCountOverride.SET
  def _setM_instanceCountOverride(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuick3DInstancingPrivate::m_instanceCountOverride'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_instanceCountOverride', value, int)
    #  writes the data member int
    #      QQuick3DInstancingPrivate::m_instanceCountOverride
    self.uglySide.call(
        'ritual_set_25QQuick3DInstancingPrivate23m_instanceCountOverride',
        value,
    )

  @m_instanceCount.SET
  def _setM_instanceCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DInstancingPrivate::m_instanceCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_instanceCount', value, int)
    #  writes the data member int QQuick3DInstancingPrivate::m_instanceCount
    self.uglySide.call(
        'ritual_set_25QQuick3DInstancingPrivate15m_instanceCount', value,
    )

  @m_hasTransparency.SET
  def _setM_hasTransparency(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuick3DInstancingPrivate::m_hasTransparency'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasTransparency', value, bool)
    #  writes the data member bool
    #      QQuick3DInstancingPrivate::m_hasTransparency
    self.uglySide.call(
        'ritual_set_25QQuick3DInstancingPrivate17m_hasTransparency', value,
    )

  @m_instanceDataChanged.SET
  def _setM_instanceDataChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuick3DInstancingPrivate::m_instanceDataChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_instanceDataChanged', value, bool)
    #  writes the data member bool
    #      QQuick3DInstancingPrivate::m_instanceDataChanged
    self.uglySide.call(
        'ritual_set_25QQuick3DInstancingPrivate21m_instanceDataChanged',
        value,
    )

  @m_instanceCountOverrideChanged.SET
  def _setM_instanceCountOverrideChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuick3DInstancingPrivate::m_instanceCountOverrideChanged'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_instanceCountOverrideChanged', value, bool)
    #  writes the data member bool
    #      QQuick3DInstancingPrivate::m_instanceCountOverrideChanged
    self.uglySide.call(
        'ritual_set_25QQuick3DInstancingPrivate30m_instanceCountOverrideCha'
        'nged',
        value,
    )

  @m_depthSortingEnabled.SET
  def _setM_depthSortingEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuick3DInstancingPrivate::m_depthSortingEnabled'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_depthSortingEnabled', value, bool)
    #  writes the data member bool
    #      QQuick3DInstancingPrivate::m_depthSortingEnabled
    self.uglySide.call(
        'ritual_set_25QQuick3DInstancingPrivate21m_depthSortingEnabled',
        value,
    )

  @m_shadowBoundsMinimum.SET
  def _setM_shadowBoundsMinimum(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QQuick3DInstancingPrivate::m_shadowBoundsMinimum'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_shadowBoundsMinimum', value, QVector3D)
    #  writes the data member QVector3D
    #      QQuick3DInstancingPrivate::m_shadowBoundsMinimum
    self.uglySide.call(
        'ritual_set_25QQuick3DInstancingPrivate21m_shadowBoundsMinimum',
        self._valueOf(value),
    )

  @m_shadowBoundsMaximum.SET
  def _setM_shadowBoundsMaximum(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QQuick3DInstancingPrivate::m_shadowBoundsMaximum'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_shadowBoundsMaximum', value, QVector3D)
    #  writes the data member QVector3D
    #      QQuick3DInstancingPrivate::m_shadowBoundsMaximum
    self.uglySide.call(
        'ritual_set_25QQuick3DInstancingPrivate21m_shadowBoundsMaximum',
        self._valueOf(value),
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
    'QQuick3DInstancingPrivate::QQuick3DInstancingPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinstancingprivate.html
    """
    #  QQuick3DInstancingPrivate::QQuick3DInstancingPrivate()
    self._noteCreation(QQuick3DInstancingPrivate, lambda: Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN25QQuick3DInstancingPrivateC1Ev',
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
