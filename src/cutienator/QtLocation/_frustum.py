"""
Frustum binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qgeocameratiles_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Frustum to be private: it declares the class in a header it calls
#  private. cutienator does not care. Qt hands objects of the class out all
#  the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class Frustum(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Frustum: a plain Python object standing in front of
  one C++ Frustum.

  C++ hands a Frustum around as a copy, so every C++ Frustum behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's Frustum yet. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's Frustum that Python can read are
  attributes, 9 in all: 'apex', 'topLeftNear', 'topLeftFar', 'topRightNear',
  'topRightFar', 'bottomLeftNear', 'bottomLeftFar', 'bottomRightNear',
  'bottomRightFar'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Frustum::~Frustum()': the destructor: Python removes its C++
    Frustum by it, and has no other use for it.

  What to expect
  --------------

  - The C++ Frustum is created at the first use, not by 'Frustum(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Frustum back gives a copy the ritual made for Python,
    in a new cute Frustum.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Frustum'

  #  Qt's '~Frustum()'. Naming it makes this a value class: Python owns every
  #  C++ Frustum behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN7FrustumD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Frustum, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  apex = Field()
  topLeftNear = Field()
  topLeftFar = Field()
  topRightNear = Field()
  topRightFar = Field()
  bottomLeftNear = Field()
  bottomLeftFar = Field()
  bottomRightNear = Field()
  bottomRightFar = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @apex.GET
  def _getApex(self) -> QDoubleVector3D:
    """
    Reads Qt's data member 'QDoubleVector3D Frustum::apex' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Frustum. It keeps this object alive while it is held.
    """
    #  reads the data member QDoubleVector3D Frustum::apex
    address = self.uglySide.call('ritual_get_7Frustum4apex')
    from ..QtPositioning import QDoubleVector3D
    return QDoubleVector3D._cuteInside(address, self)

  @topLeftNear.GET
  def _getTopLeftNear(self) -> QDoubleVector3D:
    """
    Reads Qt's data member 'QDoubleVector3D Frustum::topLeftNear' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Frustum. It keeps this object alive while it is held.
    """
    #  reads the data member QDoubleVector3D Frustum::topLeftNear
    address = self.uglySide.call('ritual_get_7Frustum11topLeftNear')
    from ..QtPositioning import QDoubleVector3D
    return QDoubleVector3D._cuteInside(address, self)

  @topLeftFar.GET
  def _getTopLeftFar(self) -> QDoubleVector3D:
    """
    Reads Qt's data member 'QDoubleVector3D Frustum::topLeftFar' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Frustum. It keeps this object alive while it is held.
    """
    #  reads the data member QDoubleVector3D Frustum::topLeftFar
    address = self.uglySide.call('ritual_get_7Frustum10topLeftFar')
    from ..QtPositioning import QDoubleVector3D
    return QDoubleVector3D._cuteInside(address, self)

  @topRightNear.GET
  def _getTopRightNear(self) -> QDoubleVector3D:
    """
    Reads Qt's data member 'QDoubleVector3D Frustum::topRightNear' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Frustum. It keeps this object alive while it is held.
    """
    #  reads the data member QDoubleVector3D Frustum::topRightNear
    address = self.uglySide.call('ritual_get_7Frustum12topRightNear')
    from ..QtPositioning import QDoubleVector3D
    return QDoubleVector3D._cuteInside(address, self)

  @topRightFar.GET
  def _getTopRightFar(self) -> QDoubleVector3D:
    """
    Reads Qt's data member 'QDoubleVector3D Frustum::topRightFar' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Frustum. It keeps this object alive while it is held.
    """
    #  reads the data member QDoubleVector3D Frustum::topRightFar
    address = self.uglySide.call('ritual_get_7Frustum11topRightFar')
    from ..QtPositioning import QDoubleVector3D
    return QDoubleVector3D._cuteInside(address, self)

  @bottomLeftNear.GET
  def _getBottomLeftNear(self) -> QDoubleVector3D:
    """
    Reads Qt's data member 'QDoubleVector3D Frustum::bottomLeftNear' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Frustum. It keeps this object alive while it is
    held.
    """
    #  reads the data member QDoubleVector3D Frustum::bottomLeftNear
    address = self.uglySide.call('ritual_get_7Frustum14bottomLeftNear')
    from ..QtPositioning import QDoubleVector3D
    return QDoubleVector3D._cuteInside(address, self)

  @bottomLeftFar.GET
  def _getBottomLeftFar(self) -> QDoubleVector3D:
    """
    Reads Qt's data member 'QDoubleVector3D Frustum::bottomLeftFar' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Frustum. It keeps this object alive while it is held.
    """
    #  reads the data member QDoubleVector3D Frustum::bottomLeftFar
    address = self.uglySide.call('ritual_get_7Frustum13bottomLeftFar')
    from ..QtPositioning import QDoubleVector3D
    return QDoubleVector3D._cuteInside(address, self)

  @bottomRightNear.GET
  def _getBottomRightNear(self) -> QDoubleVector3D:
    """
    Reads Qt's data member 'QDoubleVector3D Frustum::bottomRightNear' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Frustum. It keeps this object alive while it is
    held.
    """
    #  reads the data member QDoubleVector3D Frustum::bottomRightNear
    address = self.uglySide.call('ritual_get_7Frustum15bottomRightNear')
    from ..QtPositioning import QDoubleVector3D
    return QDoubleVector3D._cuteInside(address, self)

  @bottomRightFar.GET
  def _getBottomRightFar(self) -> QDoubleVector3D:
    """
    Reads Qt's data member 'QDoubleVector3D Frustum::bottomRightFar' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Frustum. It keeps this object alive while it is
    held.
    """
    #  reads the data member QDoubleVector3D Frustum::bottomRightFar
    address = self.uglySide.call('ritual_get_7Frustum14bottomRightFar')
    from ..QtPositioning import QDoubleVector3D
    return QDoubleVector3D._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @apex.SET
  def _setApex(self, value: QDoubleVector3D) -> None:
    """
    Writes Qt's data member 'QDoubleVector3D Frustum::apex'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtPositioning import QDoubleVector3D
    if not isinstance(value, QDoubleVector3D):
      raise TypeException('apex', value, QDoubleVector3D)
    #  writes the data member QDoubleVector3D Frustum::apex
    self.uglySide.call('ritual_set_7Frustum4apex', self._valueOf(value))

  @topLeftNear.SET
  def _setTopLeftNear(self, value: QDoubleVector3D) -> None:
    """
    Writes Qt's data member 'QDoubleVector3D Frustum::topLeftNear'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtPositioning import QDoubleVector3D
    if not isinstance(value, QDoubleVector3D):
      raise TypeException('topLeftNear', value, QDoubleVector3D)
    #  writes the data member QDoubleVector3D Frustum::topLeftNear
    self.uglySide.call(
        'ritual_set_7Frustum11topLeftNear', self._valueOf(value),
    )

  @topLeftFar.SET
  def _setTopLeftFar(self, value: QDoubleVector3D) -> None:
    """
    Writes Qt's data member 'QDoubleVector3D Frustum::topLeftFar'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtPositioning import QDoubleVector3D
    if not isinstance(value, QDoubleVector3D):
      raise TypeException('topLeftFar', value, QDoubleVector3D)
    #  writes the data member QDoubleVector3D Frustum::topLeftFar
    self.uglySide.call(
        'ritual_set_7Frustum10topLeftFar', self._valueOf(value),
    )

  @topRightNear.SET
  def _setTopRightNear(self, value: QDoubleVector3D) -> None:
    """
    Writes Qt's data member 'QDoubleVector3D Frustum::topRightNear'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtPositioning import QDoubleVector3D
    if not isinstance(value, QDoubleVector3D):
      raise TypeException('topRightNear', value, QDoubleVector3D)
    #  writes the data member QDoubleVector3D Frustum::topRightNear
    self.uglySide.call(
        'ritual_set_7Frustum12topRightNear', self._valueOf(value),
    )

  @topRightFar.SET
  def _setTopRightFar(self, value: QDoubleVector3D) -> None:
    """
    Writes Qt's data member 'QDoubleVector3D Frustum::topRightFar'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtPositioning import QDoubleVector3D
    if not isinstance(value, QDoubleVector3D):
      raise TypeException('topRightFar', value, QDoubleVector3D)
    #  writes the data member QDoubleVector3D Frustum::topRightFar
    self.uglySide.call(
        'ritual_set_7Frustum11topRightFar', self._valueOf(value),
    )

  @bottomLeftNear.SET
  def _setBottomLeftNear(self, value: QDoubleVector3D) -> None:
    """
    Writes Qt's data member 'QDoubleVector3D Frustum::bottomLeftNear'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtPositioning import QDoubleVector3D
    if not isinstance(value, QDoubleVector3D):
      raise TypeException('bottomLeftNear', value, QDoubleVector3D)
    #  writes the data member QDoubleVector3D Frustum::bottomLeftNear
    self.uglySide.call(
        'ritual_set_7Frustum14bottomLeftNear', self._valueOf(value),
    )

  @bottomLeftFar.SET
  def _setBottomLeftFar(self, value: QDoubleVector3D) -> None:
    """
    Writes Qt's data member 'QDoubleVector3D Frustum::bottomLeftFar'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtPositioning import QDoubleVector3D
    if not isinstance(value, QDoubleVector3D):
      raise TypeException('bottomLeftFar', value, QDoubleVector3D)
    #  writes the data member QDoubleVector3D Frustum::bottomLeftFar
    self.uglySide.call(
        'ritual_set_7Frustum13bottomLeftFar', self._valueOf(value),
    )

  @bottomRightNear.SET
  def _setBottomRightNear(self, value: QDoubleVector3D) -> None:
    """
    Writes Qt's data member 'QDoubleVector3D Frustum::bottomRightNear'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtPositioning import QDoubleVector3D
    if not isinstance(value, QDoubleVector3D):
      raise TypeException('bottomRightNear', value, QDoubleVector3D)
    #  writes the data member QDoubleVector3D Frustum::bottomRightNear
    self.uglySide.call(
        'ritual_set_7Frustum15bottomRightNear', self._valueOf(value),
    )

  @bottomRightFar.SET
  def _setBottomRightFar(self, value: QDoubleVector3D) -> None:
    """
    Writes Qt's data member 'QDoubleVector3D Frustum::bottomRightFar'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtPositioning import QDoubleVector3D
    if not isinstance(value, QDoubleVector3D):
      raise TypeException('bottomRightFar', value, QDoubleVector3D)
    #  writes the data member QDoubleVector3D Frustum::bottomRightFar
    self.uglySide.call(
        'ritual_set_7Frustum14bottomRightFar', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Frustum:
    """
    Gives a new Frustum made by Qt's copy constructor: a C++ Frustum of its
    own, which Python owns, holding what this one holds.
    """
    return Frustum(self)

  def __deepcopy__(self, memo: dict) -> Frustum:
    """As '__copy__': C++ copies a Frustum whole."""
    return Frustum(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'Frustum::Frustum()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/frustum.html#Frustum
    """
    #  Frustum::Frustum()
    self._noteCreation(Frustum, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN7FrustumC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Frustum) -> None:
    """
    Notes what was given, for Qt's 'Frustum::Frustum(const Frustum &other)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/frustum.html#Frustum

    Parameters
    ----------

    other : Frustum
      Passed on as a value: Qt reads the C++ Frustum, which stays Python's
      own.
    """
    #  Frustum::Frustum(const Frustum &other)
    self._noteCreation(Frustum, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN7FrustumC1ERKS_', self._valueOf(other),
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
