"""
Qt3DCore::CoreSettingsFunctor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/6.12.0/Qt3DCore/private/coresettings_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means Qt3DCore::CoreSettingsFunctor to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class CoreSettingsFunctor(Qt3DCore.QBackendNodeMapper):
  """
  The cute side of Qt's Qt3DCore::CoreSettingsFunctor: a plain Python object
  standing in front of one C++ Qt3DCore::CoreSettingsFunctor.

  It is built on the cute 'Qt3DCore::QBackendNodeMapper', as Qt's
  Qt3DCore::CoreSettingsFunctor is built on Qt's
  Qt3DCore::QBackendNodeMapper, and has everything that class has.

  C++ hands a Qt3DCore::CoreSettingsFunctor around as a copy, so every C++
  Qt3DCore::CoreSettingsFunctor behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's Qt3DCore::CoreSettingsFunctor that has a ritual and
  that Python can call so far, 3 names in all: 'create', 'get', 'destroy'. It
  can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's Qt3DCore::CoreSettingsFunctor that Python can read are attributes, 2
  in all: 'm_aspect', 'm_settings'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DCore::CoreSettingsFunctor::~CoreSettingsFunctor()': the
    destructor: Python removes its C++ Qt3DCore::CoreSettingsFunctor by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DCore::CoreSettingsFunctor is created at the first use, not by
    'Qt3DCore::CoreSettingsFunctor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DCore::CoreSettingsFunctor back gives a copy the
    ritual made for Python, in a new cute Qt3DCore::CoreSettingsFunctor.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::CoreSettingsFunctor'

  #  Qt's '~Qt3DCore::CoreSettingsFunctor()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DCore::CoreSettingsFunctor behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8Qt3DCore19CoreSettingsFunctorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DCore::CoreSettingsFunctor, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_aspect = Field()
  m_settings = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_aspect.GET
  def _getM_aspect(self) -> Optional[Qt3DCore.QCoreAspect]:
    """
    Reads Qt's data member 'Qt3DCore::QCoreAspect *
    Qt3DCore::CoreSettingsFunctor::m_aspect'.
    """
    #  reads the data member QCoreAspect *
    #      Qt3DCore::CoreSettingsFunctor::m_aspect
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore19CoreSettingsFunctor8m_aspect',
    )
    return Qt3DCore.QCoreAspect._cuteAt(address)

  @m_settings.GET
  def _getM_settings(self) -> Optional[Qt3DCore.CoreSettings]:
    """
    Reads Qt's data member 'Qt3DCore::CoreSettings *
    Qt3DCore::CoreSettingsFunctor::m_settings'.
    """
    #  reads the data member CoreSettings *
    #      Qt3DCore::CoreSettingsFunctor::m_settings
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore19CoreSettingsFunctor10m_settings',
    )
    return Qt3DCore.CoreSettings._cuteAt(address)

  @overload(WAIT['Qt3DCore.QNodeId'])
  def create(self, id: Qt3DCore.QNodeId) -> Optional[Qt3DCore.QBackendNode]:
    """
    Calls Qt's 'Qt3DCore::QBackendNode
    *Qt3DCore::CoreSettingsFunctor::create(Qt3DCore::QNodeId id) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-coresettingsfunctor.html#create

    Parameters
    ----------

    id : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.

    Returns
    -------

    Optional[Qt3DCore.QBackendNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Qt3DCore::QBackendNode
    #      *Qt3DCore::CoreSettingsFunctor::create(Qt3DCore::QNodeId id) const
    ritual = 'ritual_ZNK8Qt3DCore19CoreSettingsFunctor6createENS_7QNodeIdE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK8Qt3DCore19CoreSettingsFunctor6createENS_7QNodeIdE')
    address = self.uglySide.call(ritual, self._valueOf(id))
    return Qt3DCore.QBackendNode._cuteAt(address)

  @overload(WAIT['Qt3DCore.QNodeId'])
  def get(self, id: Qt3DCore.QNodeId) -> Optional[Qt3DCore.QBackendNode]:
    """
    Calls Qt's 'Qt3DCore::QBackendNode
    *Qt3DCore::CoreSettingsFunctor::get(Qt3DCore::QNodeId id) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-coresettingsfunctor.html#get

    Parameters
    ----------

    id : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.

    Returns
    -------

    Optional[Qt3DCore.QBackendNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Qt3DCore::QBackendNode
    #      *Qt3DCore::CoreSettingsFunctor::get(Qt3DCore::QNodeId id) const
    ritual = 'ritual_ZNK8Qt3DCore19CoreSettingsFunctor3getENS_7QNodeIdE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK8Qt3DCore19CoreSettingsFunctor3getENS_7QNodeIdE')
    address = self.uglySide.call(ritual, self._valueOf(id))
    return Qt3DCore.QBackendNode._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_aspect.SET
  def _setM_aspect(self, value: Qt3DCore.QCoreAspect) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QCoreAspect *
    Qt3DCore::CoreSettingsFunctor::m_aspect'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QCoreAspect, NoneType)):
      raise TypeException('m_aspect', value, Qt3DCore.QCoreAspect, NoneType)
    #  writes the data member QCoreAspect *
    #      Qt3DCore::CoreSettingsFunctor::m_aspect
    self.uglySide.call(
        'ritual_set_8Qt3DCore19CoreSettingsFunctor8m_aspect',
        self._addressOf(value),
    )

  @m_settings.SET
  def _setM_settings(self, value: Qt3DCore.CoreSettings) -> None:
    """
    Writes Qt's data member 'Qt3DCore::CoreSettings *
    Qt3DCore::CoreSettingsFunctor::m_settings'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.CoreSettings, NoneType)):
      raise TypeException(
          'm_settings', value, Qt3DCore.CoreSettings, NoneType)
    #  writes the data member CoreSettings *
    #      Qt3DCore::CoreSettingsFunctor::m_settings
    self.uglySide.call(
        'ritual_set_8Qt3DCore19CoreSettingsFunctor10m_settings',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> CoreSettingsFunctor:
    """
    Gives a new Qt3DCore::CoreSettingsFunctor made by Qt's copy constructor:
    a C++ Qt3DCore::CoreSettingsFunctor of its own, which Python owns,
    holding what this one holds.
    """
    return CoreSettingsFunctor(self)

  def __deepcopy__(self, memo: dict) -> CoreSettingsFunctor:
    """As '__copy__': C++ copies a Qt3DCore::CoreSettingsFunctor whole."""
    return CoreSettingsFunctor(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['Qt3DCore.QCoreAspect'])
  @overload(NoneType)
  def __init__(self, aspect: Optional[Qt3DCore.QCoreAspect]) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::CoreSettingsFunctor::CoreSettingsFunctor(QCoreAspect
    *aspect)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-coresettingsfunctor.html

    Parameters
    ----------

    aspect : Optional[Qt3DCore.QCoreAspect]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  Qt3DCore::CoreSettingsFunctor::CoreSettingsFunctor(QCoreAspect
    #      *aspect)
    self._noteCreation(CoreSettingsFunctor, lambda: Rituals.callFrom(
        'Qt3DCore',
        'ritual_ZN8Qt3DCore19CoreSettingsFunctorC1EPNS_11QCoreAspectE',
        self._addressOf(aspect),
    ))

  @overload(THIS)
  def __init__(self, other: CoreSettingsFunctor) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::CoreSettingsFunctor::CoreSettingsFunctor(const
    Qt3DCore::CoreSettingsFunctor &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-coresettingsfunctor.html

    Parameters
    ----------

    other : CoreSettingsFunctor
      Passed on as a value: Qt reads the C++ Qt3DCore::CoreSettingsFunctor,
      which stays Python's own.
    """
    #  Qt3DCore::CoreSettingsFunctor::CoreSettingsFunctor(const
    #      Qt3DCore::CoreSettingsFunctor &other)
    self._noteCreation(CoreSettingsFunctor, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore19CoreSettingsFunctorC1ERKS0_',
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

  @overload(WAIT['Qt3DCore.QNodeId'])
  def destroy(self, id: Qt3DCore.QNodeId) -> None:
    """
    Calls Qt's 'void Qt3DCore::CoreSettingsFunctor::destroy(Qt3DCore::QNodeId
    id) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-coresettingsfunctor.html#destroy

    Parameters
    ----------

    id : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DCore::CoreSettingsFunctor::destroy(Qt3DCore::QNodeId id)
    #      const
    ritual = 'ritual_ZNK8Qt3DCore19CoreSettingsFunctor7destroyENS_7QNodeIdE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK8Qt3DCore19CoreSettingsFunctor7destroyENS_7QNodeId'
          'E')
    self.uglySide.call(ritual, self._valueOf(id))
