"""
QSSGParticleAnimated binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderparticles_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGParticleAnimated to be private: it declares the class in a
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


class QSSGParticleAnimated(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGParticleAnimated: a plain Python object standing
  in front of one C++ QSSGParticleAnimated.

  C++ hands a QSSGParticleAnimated around as a copy, so every C++
  QSSGParticleAnimated behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGParticleAnimated yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QSSGParticleAnimated
  that Python can read are attributes, 7 in all: 'position', 'size',
  'rotation', 'age', 'color', 'animationFrame', 'unusedPadding'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGParticleAnimated::~QSSGParticleAnimated()': the destructor:
    Python removes its C++ QSSGParticleAnimated by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QSSGParticleAnimated is created at the first use, not by
    'QSSGParticleAnimated(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGParticleAnimated back gives a copy the ritual
    made for Python, in a new cute QSSGParticleAnimated.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGParticleAnimated'

  #  Qt's '~QSSGParticleAnimated()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGParticleAnimated behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QSSGParticleAnimatedD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGParticleAnimated, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  position = Field()
  size = Field()
  rotation = Field()
  age = Field()
  color = Field()
  animationFrame = Field()
  unusedPadding = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @position.GET
  def _getPosition(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QSSGParticleAnimated::position' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGParticleAnimated. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector3D QSSGParticleAnimated::position
    address = self.uglySide.call(
        'ritual_get_20QSSGParticleAnimated8position',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @size.GET
  def _getSize(self) -> float:
    """
    Reads Qt's data member 'float QSSGParticleAnimated::size'.
    """
    #  reads the data member float QSSGParticleAnimated::size
    return self.uglySide.call('ritual_get_20QSSGParticleAnimated4size')

  @rotation.GET
  def _getRotation(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QSSGParticleAnimated::rotation' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGParticleAnimated. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector3D QSSGParticleAnimated::rotation
    address = self.uglySide.call(
        'ritual_get_20QSSGParticleAnimated8rotation',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @age.GET
  def _getAge(self) -> float:
    """
    Reads Qt's data member 'float QSSGParticleAnimated::age'.
    """
    #  reads the data member float QSSGParticleAnimated::age
    return self.uglySide.call('ritual_get_20QSSGParticleAnimated3age')

  @color.GET
  def _getColor(self) -> QVector4D:
    """
    Reads Qt's data member 'QVector4D QSSGParticleAnimated::color' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSSGParticleAnimated. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector4D QSSGParticleAnimated::color
    address = self.uglySide.call('ritual_get_20QSSGParticleAnimated5color')
    from ..QtGui import QVector4D
    return QVector4D._cuteInside(address, self)

  @animationFrame.GET
  def _getAnimationFrame(self) -> float:
    """
    Reads Qt's data member 'float QSSGParticleAnimated::animationFrame'.
    """
    #  reads the data member float QSSGParticleAnimated::animationFrame
    return self.uglySide.call(
        'ritual_get_20QSSGParticleAnimated14animationFrame',
    )

  @unusedPadding.GET
  def _getUnusedPadding(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QSSGParticleAnimated::unusedPadding' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGParticleAnimated. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector3D QSSGParticleAnimated::unusedPadding
    address = self.uglySide.call(
        'ritual_get_20QSSGParticleAnimated13unusedPadding',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @position.SET
  def _setPosition(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QSSGParticleAnimated::position'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('position', value, QVector3D)
    #  writes the data member QVector3D QSSGParticleAnimated::position
    self.uglySide.call(
        'ritual_set_20QSSGParticleAnimated8position', self._valueOf(value),
    )

  @size.SET
  def _setSize(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGParticleAnimated::size'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('size', value, int, float)
    #  writes the data member float QSSGParticleAnimated::size
    self.uglySide.call('ritual_set_20QSSGParticleAnimated4size', value)

  @rotation.SET
  def _setRotation(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QSSGParticleAnimated::rotation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('rotation', value, QVector3D)
    #  writes the data member QVector3D QSSGParticleAnimated::rotation
    self.uglySide.call(
        'ritual_set_20QSSGParticleAnimated8rotation', self._valueOf(value),
    )

  @age.SET
  def _setAge(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGParticleAnimated::age'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('age', value, int, float)
    #  writes the data member float QSSGParticleAnimated::age
    self.uglySide.call('ritual_set_20QSSGParticleAnimated3age', value)

  @color.SET
  def _setColor(self, value: QVector4D) -> None:
    """
    Writes Qt's data member 'QVector4D QSSGParticleAnimated::color'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector4D
    if not isinstance(value, QVector4D):
      raise TypeException('color', value, QVector4D)
    #  writes the data member QVector4D QSSGParticleAnimated::color
    self.uglySide.call(
        'ritual_set_20QSSGParticleAnimated5color', self._valueOf(value),
    )

  @animationFrame.SET
  def _setAnimationFrame(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGParticleAnimated::animationFrame'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('animationFrame', value, int, float)
    #  writes the data member float QSSGParticleAnimated::animationFrame
    self.uglySide.call(
        'ritual_set_20QSSGParticleAnimated14animationFrame', value,
    )

  @unusedPadding.SET
  def _setUnusedPadding(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QSSGParticleAnimated::unusedPadding'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('unusedPadding', value, QVector3D)
    #  writes the data member QVector3D QSSGParticleAnimated::unusedPadding
    self.uglySide.call(
        'ritual_set_20QSSGParticleAnimated13unusedPadding',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGParticleAnimated:
    """
    Gives a new QSSGParticleAnimated made by Qt's copy constructor: a C++
    QSSGParticleAnimated of its own, which Python owns, holding what this one
    holds.
    """
    return QSSGParticleAnimated(self)

  def __deepcopy__(self, memo: dict) -> QSSGParticleAnimated:
    """As '__copy__': C++ copies a QSSGParticleAnimated whole."""
    return QSSGParticleAnimated(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGParticleAnimated::QSSGParticleAnimated()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgparticleanimated.html#QSSGParticleAnimated
    """
    #  QSSGParticleAnimated::QSSGParticleAnimated()
    self._noteCreation(QSSGParticleAnimated, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN20QSSGParticleAnimatedC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGParticleAnimated) -> None:
    """
    Notes what was given, for Qt's
    'QSSGParticleAnimated::QSSGParticleAnimated(const QSSGParticleAnimated
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgparticleanimated.html#QSSGParticleAnimated

    Parameters
    ----------

    other : QSSGParticleAnimated
      Passed on as a value: Qt reads the C++ QSSGParticleAnimated, which
      stays Python's own.
    """
    #  QSSGParticleAnimated::QSSGParticleAnimated(const QSSGParticleAnimated
    #      &other)
    self._noteCreation(QSSGParticleAnimated, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN20QSSGParticleAnimatedC1ERKS_',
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
