"""
Qt3DRender::Render::LightSource binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/lightsource_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::Render::LightSource to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class LightSource(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::Render::LightSource: a plain Python
  object standing in front of one C++ Qt3DRender::Render::LightSource.

  C++ hands a Qt3DRender::Render::LightSource around as a copy, so every C++
  Qt3DRender::Render::LightSource behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's Qt3DRender::Render::LightSource yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DRender::Render::LightSource that Python can read are attributes, 1 in
  all: 'entity'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::LightSource::LightSource(const Entity *entity,
    const std::vector<Light *> &lights)': names
    'std::vector<Qt3DRender::Render::Light *>', which has no cute class yet.
  - Qt's 'Qt3DRender::Render::LightSource::~LightSource()': the destructor:
    Python removes its C++ Qt3DRender::Render::LightSource by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::LightSource is created at the first use, not
    by 'Qt3DRender::Render::LightSource(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::Render::LightSource back gives a copy the
    ritual made for Python, in a new cute Qt3DRender::Render::LightSource.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::LightSource'

  #  Qt's '~Qt3DRender::Render::LightSource()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DRender::Render::LightSource behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender6Render11LightSourceD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::LightSource, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  entity = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @entity.GET
  def _getEntity(self) -> Optional[Qt3DRender.Render.Entity]:
    """
    Reads Qt's data member 'const Qt3DRender::Render::Entity *
    Qt3DRender::Render::LightSource::entity'.
    """
    #  reads the data member const Entity *
    #      Qt3DRender::Render::LightSource::entity
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render11LightSource6entity',
    )
    return Qt3DRender.Render.Entity._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @entity.SET
  def _setEntity(self, value: Qt3DRender.Render.Entity) -> None:
    """
    Writes Qt's data member 'const Qt3DRender::Render::Entity *
    Qt3DRender::Render::LightSource::entity'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.Entity, NoneType)):
      raise TypeException(
          'entity', value, Qt3DRender.Render.Entity, NoneType)
    #  writes the data member const Entity *
    #      Qt3DRender::Render::LightSource::entity
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render11LightSource6entity',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> LightSource:
    """
    Gives a new Qt3DRender::Render::LightSource made by Qt's copy
    constructor: a C++ Qt3DRender::Render::LightSource of its own, which
    Python owns, holding what this one holds.
    """
    return LightSource(self)

  def __deepcopy__(self, memo: dict) -> LightSource:
    """As '__copy__': C++ copies a Qt3DRender::Render::LightSource whole."""
    return LightSource(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::LightSource::LightSource()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-lightsource.html#LightSource
    """
    #  Qt3DRender::Render::LightSource::LightSource()
    self._noteCreation(LightSource, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render11LightSourceC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: LightSource) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::LightSource::LightSource(const
    Qt3DRender::Render::LightSource &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-lightsource.html#LightSource

    Parameters
    ----------

    other : LightSource
      Passed on as a value: Qt reads the C++ Qt3DRender::Render::LightSource,
      which stays Python's own.
    """
    #  Qt3DRender::Render::LightSource::LightSource(const
    #      Qt3DRender::Render::LightSource &other)
    self._noteCreation(LightSource, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render11LightSourceC1ERKS1_',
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
