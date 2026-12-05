"""
QQuick3DParticleDataCurrent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DParticles/6.12.0/QtQuick3DParticles/private/qquick3dparticledata_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuick3DParticleDataCurrent to be private: it declares the class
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


class QQuick3DParticleDataCurrent(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuick3DParticleDataCurrent: a plain Python object
  standing in front of one C++ QQuick3DParticleDataCurrent.

  C++ hands a QQuick3DParticleDataCurrent around as a copy, so every C++
  QQuick3DParticleDataCurrent behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QQuick3DParticleDataCurrent yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QQuick3DParticleDataCurrent that Python can read are attributes, 5 in all:
  'position', 'velocity', 'rotation', 'scale', 'color'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuick3DParticleDataCurrent::~QQuick3DParticleDataCurrent()': the
    destructor: Python removes its C++ QQuick3DParticleDataCurrent by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QQuick3DParticleDataCurrent is created at the first use, not by
    'QQuick3DParticleDataCurrent(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuick3DParticleDataCurrent back gives a copy the
    ritual made for Python, in a new cute QQuick3DParticleDataCurrent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DParticleDataCurrent'

  #  Qt's '~QQuick3DParticleDataCurrent()'. Naming it makes this a value
  #  class: Python owns every C++ QQuick3DParticleDataCurrent behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN27QQuick3DParticleDataCurrentD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DParticleDataCurrent, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  position = Field()
  velocity = Field()
  rotation = Field()
  scale = Field()
  color = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @position.GET
  def _getPosition(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QQuick3DParticleDataCurrent::position'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuick3DParticleDataCurrent. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVector3D QQuick3DParticleDataCurrent::position
    address = self.uglySide.call(
        'ritual_get_27QQuick3DParticleDataCurrent8position',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @velocity.GET
  def _getVelocity(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QQuick3DParticleDataCurrent::velocity'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuick3DParticleDataCurrent. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVector3D QQuick3DParticleDataCurrent::velocity
    address = self.uglySide.call(
        'ritual_get_27QQuick3DParticleDataCurrent8velocity',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @rotation.GET
  def _getRotation(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QQuick3DParticleDataCurrent::rotation'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuick3DParticleDataCurrent. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVector3D QQuick3DParticleDataCurrent::rotation
    address = self.uglySide.call(
        'ritual_get_27QQuick3DParticleDataCurrent8rotation',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @scale.GET
  def _getScale(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QQuick3DParticleDataCurrent::scale' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuick3DParticleDataCurrent. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVector3D QQuick3DParticleDataCurrent::scale
    address = self.uglySide.call(
        'ritual_get_27QQuick3DParticleDataCurrent5scale',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @color.GET
  def _getColor(self) -> Color4ub:
    """
    Reads Qt's data member 'Color4ub QQuick3DParticleDataCurrent::color' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuick3DParticleDataCurrent. It keeps this object
    alive while it is held.
    """
    #  reads the data member Color4ub QQuick3DParticleDataCurrent::color
    address = self.uglySide.call(
        'ritual_get_27QQuick3DParticleDataCurrent5color',
    )
    from . import Color4ub
    return Color4ub._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @position.SET
  def _setPosition(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QQuick3DParticleDataCurrent::position'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('position', value, QVector3D)
    #  writes the data member QVector3D QQuick3DParticleDataCurrent::position
    self.uglySide.call(
        'ritual_set_27QQuick3DParticleDataCurrent8position',
        self._valueOf(value),
    )

  @velocity.SET
  def _setVelocity(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QQuick3DParticleDataCurrent::velocity'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('velocity', value, QVector3D)
    #  writes the data member QVector3D QQuick3DParticleDataCurrent::velocity
    self.uglySide.call(
        'ritual_set_27QQuick3DParticleDataCurrent8velocity',
        self._valueOf(value),
    )

  @rotation.SET
  def _setRotation(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QQuick3DParticleDataCurrent::rotation'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('rotation', value, QVector3D)
    #  writes the data member QVector3D QQuick3DParticleDataCurrent::rotation
    self.uglySide.call(
        'ritual_set_27QQuick3DParticleDataCurrent8rotation',
        self._valueOf(value),
    )

  @scale.SET
  def _setScale(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QQuick3DParticleDataCurrent::scale'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('scale', value, QVector3D)
    #  writes the data member QVector3D QQuick3DParticleDataCurrent::scale
    self.uglySide.call(
        'ritual_set_27QQuick3DParticleDataCurrent5scale',
        self._valueOf(value),
    )

  @color.SET
  def _setColor(self, value: Color4ub) -> None:
    """
    Writes Qt's data member 'Color4ub QQuick3DParticleDataCurrent::color'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import Color4ub
    if not isinstance(value, Color4ub):
      raise TypeException('color', value, Color4ub)
    #  writes the data member Color4ub QQuick3DParticleDataCurrent::color
    self.uglySide.call(
        'ritual_set_27QQuick3DParticleDataCurrent5color',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuick3DParticleDataCurrent:
    """
    Gives a new QQuick3DParticleDataCurrent made by Qt's copy constructor: a
    C++ QQuick3DParticleDataCurrent of its own, which Python owns, holding
    what this one holds.
    """
    return QQuick3DParticleDataCurrent(self)

  def __deepcopy__(self, memo: dict) -> QQuick3DParticleDataCurrent:
    """As '__copy__': C++ copies a QQuick3DParticleDataCurrent whole."""
    return QQuick3DParticleDataCurrent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DParticleDataCurrent::QQuick3DParticleDataCurrent()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticledatacurrent.html
    """
    #  QQuick3DParticleDataCurrent::QQuick3DParticleDataCurrent()
    self._noteCreation(QQuick3DParticleDataCurrent, lambda: Rituals.callFrom(
        'QtQuick3DParticles', 'ritual_ZN27QQuick3DParticleDataCurrentC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuick3DParticleDataCurrent) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DParticleDataCurrent::QQuick3DParticleDataCurrent(const
    QQuick3DParticleDataCurrent &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticledatacurrent.html

    Parameters
    ----------

    other : QQuick3DParticleDataCurrent
      Passed on as a value: Qt reads the C++ QQuick3DParticleDataCurrent,
      which stays Python's own.
    """
    #  QQuick3DParticleDataCurrent::QQuick3DParticleDataCurrent(const
    #      QQuick3DParticleDataCurrent &other)
    self._noteCreation(QQuick3DParticleDataCurrent, lambda: Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN27QQuick3DParticleDataCurrentC1ERKS_',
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
