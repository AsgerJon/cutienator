"""
Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/pickboundingvolumeutils_p.h, Qt
#  6.12.0. Changes made here are lost, save 'computeHits', written by hand
#  on 2026-12-06, and 'pick', 'sortHits', '_takeCollisionHits', written by
#  hand on 2026-12-07 and kept by hand; see bin/dev_tooling/by_hand.txt.
#
#  Qt means
#  Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor to be
#  private: it declares the class in a header it calls private. cutienator
#  does not care. Qt hands objects of the class out all the same, and a class
#  we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class AbstractCollisionGathererFunctor(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's
  Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor: a plain
  Python object standing in front of one C++
  Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor.

  What exists
  -----------

  Every function of Qt's
  Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor that has
  a ritual and that Python can call so far, 4 names in all: 'computeHits',
  'pick', 'rayHitsEntity', 'sortHits'.
  None can be made from Python: one comes out of a function of another class
  that gives one back. The data members of Qt's
  Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor that
  Python can read are attributes, 3 in all: 'm_objectPickersRequired',
  'm_manager', 'm_ray'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor::
    ~AbstractCollisionGathererFunctor()': the destructor: Python never
    removes a C++
    Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor.
  - Qt's 'HitList
    Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor::
    operator()(const Entity *entity) const': gives a type Python has no way
    to take yet.

  What has no ritual
  ------------------

  1 of the 7 functions Qt declares: 1 the class is abstract, so C++ cannot
  make one, and the Cute++ class does not fill in every function it leaves
  open.

  What to expect
  --------------

  - The C++
    Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor is
    created at the first use, not by
    'Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor(
    ...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++
    Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor.
  - Each name of Qt's
    Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor that
    has no cute function yet, '__init__', holds a function that raises
    'NotImplementedError', and its docstring says why.
  - 'computeHits' is written by hand: the std::vector of entities is any
    iterable of Python, as 'computeHits([entity], mode)', and the HitList
    Qt gives back a list of
    Qt3DRender.RayCasting.QCollisionQueryResult.Hit.
  - 'pick' and 'sortHits' are written by hand: 'pick(entity)' gives the
    HitList as a list of hits, as 'computeHits' does, and refuses None,
    which every gatherer of Qt would read; 'sortHits(hits)' sorts a Python
    list of hits in place, nearest first, by Qt's code, as C++ sorts the
    std::vector it hands over by reference.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor'

  #  The functions Qt calls itself that
  #  Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor is
  #  the first to declare and that cannot be handed to Python yet, each as Qt
  #  declares it. A class of a program that writes one of them anew is
  #  refused, since Qt would never call what it wrote; see
  #  'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'computeHits': (
          'HitList '
          'Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunct'
          'or::computeHits(const std::vector<Entity *> &, '
          'Qt3DRender::QPickingSettings::PickResultMode)',
      ),
      'pick': (
          'HitList '
          'Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunct'
          'or::pick(const Entity *) const',
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's
  #  Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_objectPickersRequired = Field()
  m_manager = Field()
  m_ray = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_objectPickersRequired.GET
  def _getM_objectPickersRequired(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor::m_objectPickersRequired'.
    """
    #  reads the data member bool Qt3DRender::Render::PickingUtils::
    #      AbstractCollisionGathererFunctor::m_objectPickersRequired
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12PickingUtils32AbstractCollisionGat'
        'hererFunctor23m_objectPickersRequired',
    )

  @m_manager.GET
  def _getM_manager(self) -> Optional[Qt3DRender.Render.NodeManagers]:
    """
    Reads Qt's data member 'Qt3DRender::Render::NodeManagers *
    Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor::m_manager'.
    """
    #  reads the data member NodeManagers *
    #      Qt3DRender::Render::PickingUtils::
    #      AbstractCollisionGathererFunctor::m_manager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12PickingUtils32AbstractCollisionGat'
        'hererFunctor9m_manager',
    )
    return Qt3DRender.Render.NodeManagers._cuteAt(address)

  @m_ray.GET
  def _getM_ray(self) -> Qt3DRender.RayCasting.QRay3D:
    """
    Reads Qt's data member 'Qt3DRender::RayCasting::QRay3D
    Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor::m_ray'
    in place: what it gives stands for the member itself, and a change made
    through it changes this
    Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor. It
    keeps this object alive while it is held.
    """
    #  reads the data member RayCasting::QRay3D
    #      Qt3DRender::Render::PickingUtils::
    #      AbstractCollisionGathererFunctor::m_ray
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12PickingUtils32AbstractCollisionGat'
        'hererFunctor5m_ray',
    )
    return Qt3DRender.RayCasting.QRay3D._cuteInside(address, self)

  @overload(WAIT['Qt3DRender.Render.Entity'])
  @overload(NoneType)
  def rayHitsEntity(
      self,
      entity: Optional[Qt3DRender.Render.Entity],
  ) -> bool:
    """
    Calls Qt's 'bool
    Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor::
    rayHitsEntity(const Entity *entity) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-pickingutils-abstractcollisiongathererfunctor.html

    Parameters
    ----------

    entity : Optional[Qt3DRender.Render.Entity]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool Qt3DRender::Render::PickingUtils::
    #      AbstractCollisionGathererFunctor::rayHitsEntity(const Entity
    #      *entity) const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12PickingUtils32AbstractCollisionGath'
        'ererFunctor13rayHitsEntityEPKNS0_6EntityE',
        self._addressOf(entity),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_objectPickersRequired.SET
  def _setM_objectPickersRequired(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor::m_objectPickersRequired'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_objectPickersRequired', value, bool)
    #  writes the data member bool Qt3DRender::Render::PickingUtils::
    #      AbstractCollisionGathererFunctor::m_objectPickersRequired
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12PickingUtils32AbstractCollisionGat'
        'hererFunctor23m_objectPickersRequired',
        value,
    )

  @m_manager.SET
  def _setM_manager(self, value: Qt3DRender.Render.NodeManagers) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::NodeManagers *
    Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor::m_manager'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.NodeManagers, NoneType)):
      raise TypeException(
          'm_manager', value, Qt3DRender.Render.NodeManagers, NoneType)
    #  writes the data member NodeManagers *
    #      Qt3DRender::Render::PickingUtils::
    #      AbstractCollisionGathererFunctor::m_manager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12PickingUtils32AbstractCollisionGat'
        'hererFunctor9m_manager',
        self._addressOf(value),
    )

  @m_ray.SET
  def _setM_ray(self, value: Qt3DRender.RayCasting.QRay3D) -> None:
    """
    Writes Qt's data member 'Qt3DRender::RayCasting::QRay3D
    Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor::m_ray'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.RayCasting.QRay3D):
      raise TypeException('m_ray', value, Qt3DRender.RayCasting.QRay3D)
    #  writes the data member RayCasting::QRay3D
    #      Qt3DRender::Render::PickingUtils::
    #      AbstractCollisionGathererFunctor::m_ray
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12PickingUtils32AbstractCollisionGat'
        'hererFunctor5m_ray',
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's
    'Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor::
    AbstractCollisionGathererFunctor()': the class is abstract, so C++ cannot
    make one, and the Cute++ class does not fill in every function it leaves
    open.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.PickingUtils.AbstractCollisionGathererFunctor.__"
        "init__' has no cute function yet. Qt's "
        "'Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor"
        "::AbstractCollisionGathererFunctor()': the class is abstract, so "
        "C++ cannot make one, and the Cute++ class does not fill in every "
        "function it leaves open.")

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

  def computeHits(
      self,
      entities: Any,
      mode: Qt3DRender.QPickingSettings.PickResultMode,
  ) -> list:
    """
    Gives the hits of the ray of the gatherer on entities, Qt's 'HitList
    Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor::
    computeHits(const std::vector<Entity *> &entities,
    Qt3DRender::QPickingSettings::PickResultMode mode)'. Written by hand:
    the std::vector of C++ is any iterable of Python, as
    'computeHits([first, second], mode)', and the HitList Qt gives back, a
    std::vector of hits, is a Python list. A hand ritual makes the vector
    of the addresses of the entities, calls Qt's function, and copies out
    each hit.

    Qt's function is abstract here: the gatherers built on this class
    write it, each in its way, as
    'Qt3DRender.Render.PickingUtils.EntityCollisionGathererFunctor'.
    Each reads the ray, 'm_ray', and the bounding volumes of the entities,
    which the backend of an aspect engine fills in.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-pickingutils-abstractcollisiongathererfunctor.html

    Parameters
    ----------

    entities : Iterable[Optional[Qt3DRender.Render.Entity]]
      A list, a tuple, a generator or any other iterable of Python,
      holding Qt3DRender.Render.Entity objects, each passed on by its
      address. None is passed on as no entity, as C++ may pass one: Qt's
      gatherers read each entity without asking whether it is there, as
      in C++. An empty one gives no hits.

    mode : Qt3DRender.QPickingSettings.PickResultMode
      Which hits Qt keeps: the nearest, all, or the nearest of the highest
      priority.

    Returns
    -------

    list
      A list of Qt3DRender.RayCasting.QCollisionQueryResult.Hit, each a
      copy Python owns, in Qt's order.

    Raises
    ------

    TypeException
      'entities' is no iterable, or holds something that is no
      Qt3DRender.Render.Entity nor None, or 'mode' is no PickResultMode.
      Nothing reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in.
    import ctypes
    from collections.abc import Iterable
    from ..occult import Rituals
    entityClass = Qt3DRender.Render.Entity
    modeClass = Qt3DRender.QPickingSettings.PickResultMode
    if not isinstance(mode, modeClass):
      raise TypeException('mode', mode, modeClass)
    try:
      iterator = iter(entities)
    except TypeError as typeError:
      raise TypeException('entities', entities, Iterable) from typeError
    items = [*iterator]
    for index, item in enumerate(items):
      if not isinstance(item, (entityClass, NoneType)):
        raise TypeException(
            'entities[%d]' % index, item, entityClass, NoneType)
    #  The ritual takes the addresses of the entities, as an array, and
    #  their count. 'items' holds the entities until it has run.
    addresses = [self._addressOf(item) for item in items]
    array = (ctypes.c_void_p * len(items))(*addresses)
    hits = self.uglySide.call(
        'ritual_cute_collision_gatherer_compute_hits',
        ctypes.addressof(array), len(items), mode.value,
    )
    hitClass = Qt3DRender.RayCasting.QCollisionQueryResult.Hit
    try:
      count = Rituals.callFrom(
          'Qt3DRender', 'ritual_cute_collision_hit_list_size', hits)
      found = []
      for index in range(count):
        address = Rituals.callFrom(
            'Qt3DRender', 'ritual_cute_collision_hit_list_at', hits, index)
        found.append(hitClass._cuteOwning(address))
    finally:
      Rituals.callFrom(
          'Qt3DRender',
          'ritual_drop_Qt3DRender_Render_PickingUtils_AbstractCollisionGath'
          'ererFunctor__Qt3DRender_Render_PickingUtils_HitList', hits)
    return found

  def pick(self, entity: Qt3DRender.Render.Entity) -> list:
    """
    Gives the hits of the ray of the gatherer on one entity, Qt's 'HitList
    Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor::pick(
    const Entity *entity) const'. Written by hand on 2026-12-07: the
    HitList Qt gives back, a std::vector of hits, is a Python list, as
    'computeHits' gives it. The ritual RitualGenerator wrote for the
    function gives the list as a new C++ HitList; the hits are copied out
    of it by the hand rituals of 'computeHits', and it is removed.

    Qt's function is abstract here: the gatherers built on this class
    write it, each in its way, as
    'Qt3DRender.Render.PickingUtils.EntityCollisionGathererFunctor', which
    gives the one hit of the ray on the bounding sphere of the entity in
    the world, or none.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-pickingutils-abstractcollisiongathererfunctor.html

    Parameters
    ----------

    entity : Qt3DRender.Render.Entity
      Passed on as the address of its C++ object. Each gatherer of Qt reads
      the entity without asking whether it is there, so None is refused
      here: C++ handed no entity would read what is not there.

    Returns
    -------

    list
      A list of Qt3DRender.RayCasting.QCollisionQueryResult.Hit, each a
      copy Python owns, in Qt's order: nearest first where the gatherer
      sorts them.

    Raises
    ------

    TypeException
      'entity' is no Qt3DRender.Render.Entity. Nothing reaches C++ then.
    """
    entityClass = Qt3DRender.Render.Entity
    if not isinstance(entity, entityClass):
      raise TypeException('entity', entity, entityClass)
    #  HitList Qt3DRender::Render::PickingUtils::
    #      AbstractCollisionGathererFunctor::pick(const Entity *entity)
    #      const
    hits = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12PickingUtils32AbstractCollisionGath'
        'ererFunctor4pickEPKNS0_6EntityE',
        self._addressOf(entity),
    )
    return AbstractCollisionGathererFunctor._takeCollisionHits(hits)

  @staticmethod
  def sortHits(results: list) -> None:
    """
    Sorts hits, nearest first, as Qt's 'static void
    Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor::
    sortHits(HitList &results)' does: Qt orders them by 'm_distance'.
    Written by hand on 2026-12-07. C++ hands over the std::vector by
    reference and Qt sorts it in place; here the Python list is sorted in
    place, as 'list.sort' does, and the function gives back None. A hand
    ritual makes a HitList of copies of the hits, has Qt's code sort it,
    and the list is then filled with the sorted hits, each a new copy
    Python owns. The hits that were in the list are not changed.

    Qt sorts with 'std::sort', which keeps no order among hits of one
    distance, so neither does this.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-pickingutils-abstractcollisiongathererfunctor.html

    Parameters
    ----------

    results : list
      A Python list of Qt3DRender.RayCasting.QCollisionQueryResult.Hit,
      as 'computeHits' and 'pick' give. An empty list stays empty.

    Raises
    ------

    TypeException
      'results' is no list, or holds something that is no
      QCollisionQueryResult.Hit. Nothing reaches C++ then, and the list
      is left as it was.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in.
    import ctypes
    from ..occult import Rituals
    hitClass = Qt3DRender.RayCasting.QCollisionQueryResult.Hit
    if not isinstance(results, list):
      raise TypeException('results', results, list)
    for index, item in enumerate(results):
      if not isinstance(item, hitClass):
        raise TypeException('results[%d]' % index, item, hitClass)
    #  The ritual takes the addresses of the hits, as an array, and their
    #  count. 'held' holds the hits until it has run.
    held = [*results]
    addresses = [CuteMixin._addressOf(item) for item in held]
    array = (ctypes.c_void_p * len(held))(*addresses)
    #  void Qt3DRender::Render::PickingUtils::
    #      AbstractCollisionGathererFunctor::sortHits(HitList &results)
    hits = Rituals.callFrom(
        'Qt3DRender', 'ritual_cute_collision_hit_list_sorted',
        ctypes.addressof(array), len(held),
    )
    results[:] = AbstractCollisionGathererFunctor._takeCollisionHits(hits)

  @staticmethod
  def _takeCollisionHits(hits: int) -> list:
    """
    Gives the hits of a C++ HitList a ritual made for Python, as a Python
    list of Qt3DRender.RayCasting.QCollisionQueryResult.Hit, each a copy
    Python owns, and removes the HitList. Written by hand on 2026-12-07,
    for 'pick' and 'sortHits'.
    """
    from ..occult import Rituals
    hitClass = Qt3DRender.RayCasting.QCollisionQueryResult.Hit
    try:
      count = Rituals.callFrom(
          'Qt3DRender', 'ritual_cute_collision_hit_list_size', hits)
      found = []
      for index in range(count):
        address = Rituals.callFrom(
            'Qt3DRender', 'ritual_cute_collision_hit_list_at', hits, index)
        found.append(hitClass._cuteOwning(address))
    finally:
      Rituals.callFrom(
          'Qt3DRender',
          'ritual_drop_Qt3DRender_Render_PickingUtils_AbstractCollisionGath'
          'ererFunctor__Qt3DRender_Render_PickingUtils_HitList', hits)
    return found
