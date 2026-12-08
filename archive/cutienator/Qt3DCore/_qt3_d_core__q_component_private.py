"""
Qt3DCore::QComponentPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/6.12.0/Qt3DCore/private/qcomponent_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means Qt3DCore::QComponentPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QComponentPrivate(Qt3DCore.QNodePrivate):
  """
  The cute side of Qt's Qt3DCore::QComponentPrivate: a plain Python object
  standing in front of one C++ Qt3DCore::QComponentPrivate.

  It is built on the cute 'Qt3DCore::QNodePrivate', as Qt's
  Qt3DCore::QComponentPrivate is built on Qt's Qt3DCore::QNodePrivate, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DCore::QComponentPrivate that has a ritual and
  that Python can call so far, 3 names in all: 'addEntity', 'removeEntity',
  'q_func'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's Qt3DCore::QComponentPrivate that Python can read are
  attributes, 2 in all: 'm_shareable', 'm_entities'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DCore::QComponentPrivate::~QComponentPrivate()': the destructor:
    Python never removes a C++ Qt3DCore::QComponentPrivate.
  - Qt's 'const QComponent *Qt3DCore::QComponentPrivate::q_func() const':
    takes in Python what 'QComponent *Qt3DCore::QComponentPrivate::q_func()'
    takes.

  What to expect
  --------------

  - The C++ Qt3DCore::QComponentPrivate is created at the first use, not by
    'Qt3DCore::QComponentPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DCore::QComponentPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::QComponentPrivate'

  #  A C++ Qt3DCore::QComponentPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DCore_QComponentPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DCore::QComponentPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_shareable = Field()
  m_entities = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_shareable.GET
  def _getM_shareable(self) -> bool:
    """
    Reads Qt's data member 'bool Qt3DCore::QComponentPrivate::m_shareable'.
    """
    #  reads the data member bool Qt3DCore::QComponentPrivate::m_shareable
    return self.uglySide.call(
        'ritual_get_8Qt3DCore17QComponentPrivate11m_shareable',
    )

  @m_entities.GET
  def _getM_entities(self) -> QList[Qt3DCore.QEntity]:
    """
    Reads Qt's data member 'QList<Qt3DCore::QEntity *>
    Qt3DCore::QComponentPrivate::m_entities' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DCore::QComponentPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QEntity *>
    #      Qt3DCore::QComponentPrivate::m_entities
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore17QComponentPrivate10m_entities',
    )
    return QList[Qt3DCore.QEntity]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_shareable.SET
  def _setM_shareable(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Qt3DCore::QComponentPrivate::m_shareable'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_shareable', value, bool)
    #  writes the data member bool Qt3DCore::QComponentPrivate::m_shareable
    self.uglySide.call(
        'ritual_set_8Qt3DCore17QComponentPrivate11m_shareable', value,
    )

  @m_entities.SET
  def _setM_entities(self, value: QList[Qt3DCore.QEntity]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::QEntity *>
    Qt3DCore::QComponentPrivate::m_entities'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QEntity](value)
    if not isinstance(value, QList[Qt3DCore.QEntity]):
      raise TypeException('m_entities', value, QList[Qt3DCore.QEntity])
    #  writes the data member QList<QEntity *>
    #      Qt3DCore::QComponentPrivate::m_entities
    self.uglySide.call(
        'ritual_set_8Qt3DCore17QComponentPrivate10m_entities',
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
    'Qt3DCore::QComponentPrivate::QComponentPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qcomponentprivate.html#QComponentPrivate
    """
    #  Qt3DCore::QComponentPrivate::QComponentPrivate()
    self._noteCreation(QComponentPrivate, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore17QComponentPrivateC1Ev',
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

  @overload(WAIT['Qt3DCore.QEntity'])
  @overload(NoneType)
  def addEntity(self, entity: Optional[Qt3DCore.QEntity]) -> None:
    """
    Calls Qt's 'void Qt3DCore::QComponentPrivate::addEntity(QEntity
    *entity)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qcomponentprivate.html#addEntity

    Parameters
    ----------

    entity : Optional[Qt3DCore.QEntity]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DCore::QComponentPrivate::addEntity(QEntity *entity)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore17QComponentPrivate9addEntityEPNS_7QEntityE',
        self._addressOf(entity),
    )

  @overload(WAIT['Qt3DCore.QEntity'])
  @overload(NoneType)
  def removeEntity(self, entity: Optional[Qt3DCore.QEntity]) -> None:
    """
    Calls Qt's 'void Qt3DCore::QComponentPrivate::removeEntity(QEntity
    *entity)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qcomponentprivate.html#removeEntity

    Parameters
    ----------

    entity : Optional[Qt3DCore.QEntity]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DCore::QComponentPrivate::removeEntity(QEntity *entity)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore17QComponentPrivate12removeEntityEPNS_7QEntityE',
        self._addressOf(entity),
    )

  def q_func(self) -> Optional[Qt3DCore.QComponent]:
    """
    Calls Qt's 'QComponent *Qt3DCore::QComponentPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qcomponentprivate.html#q_func

    Returns
    -------

    Optional[Qt3DCore.QComponent]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QComponent *Qt3DCore::QComponentPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN8Qt3DCore17QComponentPrivate6q_funcEv',
    )
    return Qt3DCore.QComponent._cuteAt(address)
