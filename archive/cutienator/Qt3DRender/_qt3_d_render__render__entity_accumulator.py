"""
Qt3DRender::Render::EntityAccumulator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/entityaccumulator_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::Render::EntityAccumulator to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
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
from ..QtCore import QList
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class EntityAccumulator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::Render::EntityAccumulator: a plain Python
  object standing in front of one C++ Qt3DRender::Render::EntityAccumulator.

  C++ hands a Qt3DRender::Render::EntityAccumulator around as a copy, so
  every C++ Qt3DRender::Render::EntityAccumulator behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::EntityAccumulator that has a
  ritual and that Python can call so far, 1 name in all: 'apply'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DRender::Render::EntityAccumulator that Python can read are attributes,
  1 in all: 'm_manager'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::EntityAccumulator::EntityAccumulator(std::
    function<bool (Entity *)> predicate, NodeManagers *manager)': takes a
    type Python has no way to hand over yet.
  - Qt's 'Qt3DRender::Render::EntityAccumulator::~EntityAccumulator()': the
    destructor: Python removes its C++ Qt3DRender::Render::EntityAccumulator
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::EntityAccumulator is created at the first
    use, not by 'Qt3DRender::Render::EntityAccumulator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::Render::EntityAccumulator back gives a
    copy the ritual made for Python, in a new cute
    Qt3DRender::Render::EntityAccumulator.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::EntityAccumulator'

  #  What C++ makes a Qt3DRender::Render::EntityAccumulator of, unasked,
  #  where a Qt3DRender::Render::EntityAccumulator is taken: the one argument
  #  of each constructor Qt does not declare 'explicit'. A call given one of
  #  these where a Qt3DRender::Render::EntityAccumulator is taken makes one
  #  of it; see 'CuteSpace'.
  __implicit_from__ = ('Qt3DRender.Render.NodeManagers',)

  #  Qt's '~Qt3DRender::Render::EntityAccumulator()'. Naming it makes this a
  #  value class: Python owns every C++ Qt3DRender::Render::EntityAccumulator
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender6Render17EntityAccumulatorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::EntityAccumulator, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_manager = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_manager.GET
  def _getM_manager(self) -> Optional[Qt3DRender.Render.NodeManagers]:
    """
    Reads Qt's data member 'Qt3DRender::Render::NodeManagers *
    Qt3DRender::Render::EntityAccumulator::m_manager'.
    """
    #  reads the data member NodeManagers *
    #      Qt3DRender::Render::EntityAccumulator::m_manager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render17EntityAccumulator9m_manager',
    )
    return Qt3DRender.Render.NodeManagers._cuteAt(address)

  @overload(WAIT['Qt3DRender.Render.Entity'])
  @overload(NoneType)
  def apply(
      self,
      root: Optional[Qt3DRender.Render.Entity],
  ) -> QList[Qt3DRender.Render.Entity]:
    """
    Calls Qt's 'QList<Entity *>
    Qt3DRender::Render::EntityAccumulator::apply(Entity *root) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-entityaccumulator.html#apply

    Parameters
    ----------

    root : Optional[Qt3DRender.Render.Entity]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QList[Qt3DRender.Render.Entity]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<Entity *> Qt3DRender::Render::EntityAccumulator::apply(Entity
    #      *root) const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render17EntityAccumulator5applyEPNS0_6Entit'
        'yE',
        self._addressOf(root),
    )
    return QList[Qt3DRender.Render.Entity]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_manager.SET
  def _setM_manager(self, value: Qt3DRender.Render.NodeManagers) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::NodeManagers *
    Qt3DRender::Render::EntityAccumulator::m_manager'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.NodeManagers, NoneType)):
      raise TypeException(
          'm_manager', value, Qt3DRender.Render.NodeManagers, NoneType)
    #  writes the data member NodeManagers *
    #      Qt3DRender::Render::EntityAccumulator::m_manager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render17EntityAccumulator9m_manager',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> EntityAccumulator:
    """
    Gives a new Qt3DRender::Render::EntityAccumulator made by Qt's copy
    constructor: a C++ Qt3DRender::Render::EntityAccumulator of its own,
    which Python owns, holding what this one holds.
    """
    return EntityAccumulator(self)

  def __deepcopy__(self, memo: dict) -> EntityAccumulator:
    """As '__copy__': C++ copies a Qt3DRender::Render::EntityAccumulator whole."""
    return EntityAccumulator(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['Qt3DRender.Render.NodeManagers'])
  @overload(NoneType)
  def __init__(
      self,
      manager: Optional[Qt3DRender.Render.NodeManagers],
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::EntityAccumulator::EntityAccumulator(NodeManagers
    *manager)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-entityaccumulator.html

    Parameters
    ----------

    manager : Optional[Qt3DRender.Render.NodeManagers]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  Qt3DRender::Render::EntityAccumulator::EntityAccumulator(NodeManagers
    #      *manager)
    self._noteCreation(EntityAccumulator, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render17EntityAccumulatorC1EPNS0_12NodeManag'
        'ersE',
        self._addressOf(manager),
    ))

  @overload(THIS)
  def __init__(self, other: EntityAccumulator) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::EntityAccumulator::EntityAccumulator(const
    Qt3DRender::Render::EntityAccumulator &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-entityaccumulator.html

    Parameters
    ----------

    other : EntityAccumulator
      Passed on as a value: Qt reads the C++
      Qt3DRender::Render::EntityAccumulator, which stays Python's own.
    """
    #  Qt3DRender::Render::EntityAccumulator::EntityAccumulator(const
    #      Qt3DRender::Render::EntityAccumulator &other)
    self._noteCreation(EntityAccumulator, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render17EntityAccumulatorC1ERKS1_',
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
