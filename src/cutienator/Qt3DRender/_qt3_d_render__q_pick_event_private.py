"""
Qt3DRender::QPickEventPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qpickevent_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::QPickEventPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObjectPrivate
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPickEventPrivate(QObjectPrivate):
  """
  The cute side of Qt's Qt3DRender::QPickEventPrivate: a plain Python object
  standing in front of one C++ Qt3DRender::QPickEventPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's
  Qt3DRender::QPickEventPrivate is built on Qt's QObjectPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QPickEventPrivate that has a ritual and
  that Python can call so far, 1 name in all: 'get'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::QPickEventPrivate that Python can read are attributes, 11 in
  all: 'm_accepted', 'm_position', 'm_worldIntersection',
  'm_localIntersection', 'm_distance', 'm_button', 'm_buttons',
  'm_modifiers', 'm_entity', 'm_entityPtr', 'm_viewport'; see the section
  'NAMESPACE'.

  What to expect
  --------------

  - The C++ Qt3DRender::QPickEventPrivate is created at the first use, not by
    'Qt3DRender::QPickEventPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QPickEventPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(WAIT['Qt3DRender.QPickEvent'])
  @overload(NoneType)
  def get(
      object: Optional[Qt3DRender.QPickEvent],
  ) -> Optional[QPickEventPrivate]:
    """
    Calls Qt's 'QPickEventPrivate
    *Qt3DRender::QPickEventPrivate::get(QPickEvent *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qpickeventprivate.html#get

    Parameters
    ----------

    object : Optional[Qt3DRender.QPickEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QPickEventPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPickEventPrivate *Qt3DRender::QPickEventPrivate::get(QPickEvent
    #      *object)
    address = Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender17QPickEventPrivate3getEPNS_10QPickEventE',
        CuteMixin._addressOf(object),
    )
    return QPickEventPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QPickEventPrivate'

  #  A C++ Qt3DRender::QPickEventPrivate Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QPickEventPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QPickEventPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_accepted = Field()
  m_position = Field()
  m_worldIntersection = Field()
  m_localIntersection = Field()
  m_distance = Field()
  m_button = Field()
  m_buttons = Field()
  m_modifiers = Field()
  m_entity = Field()
  m_entityPtr = Field()
  m_viewport = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_accepted.GET
  def _getM_accepted(self) -> bool:
    """
    Reads Qt's data member 'bool Qt3DRender::QPickEventPrivate::m_accepted'.
    """
    #  reads the data member bool Qt3DRender::QPickEventPrivate::m_accepted
    return self.uglySide.call(
        'ritual_get_10Qt3DRender17QPickEventPrivate10m_accepted',
    )

  @m_position.GET
  def _getM_position(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF
    Qt3DRender::QPickEventPrivate::m_position' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DRender::QPickEventPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPointF
    #      Qt3DRender::QPickEventPrivate::m_position
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender17QPickEventPrivate10m_position',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_worldIntersection.GET
  def _getM_worldIntersection(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    Qt3DRender::QPickEventPrivate::m_worldIntersection' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::QPickEventPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QVector3D
    #      Qt3DRender::QPickEventPrivate::m_worldIntersection
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender17QPickEventPrivate19m_worldIntersection',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_localIntersection.GET
  def _getM_localIntersection(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    Qt3DRender::QPickEventPrivate::m_localIntersection' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::QPickEventPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QVector3D
    #      Qt3DRender::QPickEventPrivate::m_localIntersection
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender17QPickEventPrivate19m_localIntersection',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_distance.GET
  def _getM_distance(self) -> float:
    """
    Reads Qt's data member 'float Qt3DRender::QPickEventPrivate::m_distance'.
    """
    #  reads the data member float Qt3DRender::QPickEventPrivate::m_distance
    return self.uglySide.call(
        'ritual_get_10Qt3DRender17QPickEventPrivate10m_distance',
    )

  @m_button.GET
  def _getM_button(self) -> Qt3DRender.QPickEvent.Buttons:
    """
    Reads Qt's data member 'Qt3DRender::QPickEvent::Buttons
    Qt3DRender::QPickEventPrivate::m_button'.
    """
    #  reads the data member QPickEvent::Buttons
    #      Qt3DRender::QPickEventPrivate::m_button
    return Qt3DRender.QPickEvent.Buttons(self.uglySide.call(
        'ritual_get_10Qt3DRender17QPickEventPrivate8m_button',
    ))

  @m_buttons.GET
  def _getM_buttons(self) -> int:
    """
    Reads Qt's data member 'int Qt3DRender::QPickEventPrivate::m_buttons'.
    """
    #  reads the data member int Qt3DRender::QPickEventPrivate::m_buttons
    return self.uglySide.call(
        'ritual_get_10Qt3DRender17QPickEventPrivate9m_buttons',
    )

  @m_modifiers.GET
  def _getM_modifiers(self) -> int:
    """
    Reads Qt's data member 'int Qt3DRender::QPickEventPrivate::m_modifiers'.
    """
    #  reads the data member int Qt3DRender::QPickEventPrivate::m_modifiers
    return self.uglySide.call(
        'ritual_get_10Qt3DRender17QPickEventPrivate11m_modifiers',
    )

  @m_entity.GET
  def _getM_entity(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::QPickEventPrivate::m_entity' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DRender::QPickEventPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::QPickEventPrivate::m_entity
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender17QPickEventPrivate8m_entity',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @m_entityPtr.GET
  def _getM_entityPtr(self) -> Optional[Qt3DCore.QEntity]:
    """
    Reads Qt's data member 'Qt3DCore::QEntity *
    Qt3DRender::QPickEventPrivate::m_entityPtr'.
    """
    #  reads the data member Qt3DCore::QEntity *
    #      Qt3DRender::QPickEventPrivate::m_entityPtr
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender17QPickEventPrivate11m_entityPtr',
    )
    return Qt3DCore.QEntity._cuteAt(address)

  @m_viewport.GET
  def _getM_viewport(self) -> Optional[Qt3DRender.QViewport]:
    """
    Reads Qt's data member 'Qt3DRender::QViewport *
    Qt3DRender::QPickEventPrivate::m_viewport'.
    """
    #  reads the data member QViewport *
    #      Qt3DRender::QPickEventPrivate::m_viewport
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender17QPickEventPrivate10m_viewport',
    )
    return Qt3DRender.QViewport._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_accepted.SET
  def _setM_accepted(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Qt3DRender::QPickEventPrivate::m_accepted'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_accepted', value, bool)
    #  writes the data member bool Qt3DRender::QPickEventPrivate::m_accepted
    self.uglySide.call(
        'ritual_set_10Qt3DRender17QPickEventPrivate10m_accepted', value,
    )

  @m_position.SET
  def _setM_position(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF
    Qt3DRender::QPickEventPrivate::m_position'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_position', value, QPointF)
    #  writes the data member QPointF
    #      Qt3DRender::QPickEventPrivate::m_position
    self.uglySide.call(
        'ritual_set_10Qt3DRender17QPickEventPrivate10m_position',
        self._valueOf(value, 'QPointF'),
    )

  @m_worldIntersection.SET
  def _setM_worldIntersection(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    Qt3DRender::QPickEventPrivate::m_worldIntersection'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_worldIntersection', value, QVector3D)
    #  writes the data member QVector3D
    #      Qt3DRender::QPickEventPrivate::m_worldIntersection
    self.uglySide.call(
        'ritual_set_10Qt3DRender17QPickEventPrivate19m_worldIntersection',
        self._valueOf(value),
    )

  @m_localIntersection.SET
  def _setM_localIntersection(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    Qt3DRender::QPickEventPrivate::m_localIntersection'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_localIntersection', value, QVector3D)
    #  writes the data member QVector3D
    #      Qt3DRender::QPickEventPrivate::m_localIntersection
    self.uglySide.call(
        'ritual_set_10Qt3DRender17QPickEventPrivate19m_localIntersection',
        self._valueOf(value),
    )

  @m_distance.SET
  def _setM_distance(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DRender::QPickEventPrivate::m_distance'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_distance', value, int, float)
    #  writes the data member float Qt3DRender::QPickEventPrivate::m_distance
    self.uglySide.call(
        'ritual_set_10Qt3DRender17QPickEventPrivate10m_distance', value,
    )

  @m_button.SET
  def _setM_button(self, value: Qt3DRender.QPickEvent.Buttons) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QPickEvent::Buttons
    Qt3DRender::QPickEventPrivate::m_button'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QPickEvent.Buttons):
      raise TypeException('m_button', value, Qt3DRender.QPickEvent.Buttons)
    #  writes the data member QPickEvent::Buttons
    #      Qt3DRender::QPickEventPrivate::m_button
    self.uglySide.call(
        'ritual_set_10Qt3DRender17QPickEventPrivate8m_button', value.value,
    )

  @m_buttons.SET
  def _setM_buttons(self, value: int) -> None:
    """
    Writes Qt's data member 'int Qt3DRender::QPickEventPrivate::m_buttons'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_buttons', value, int)
    #  writes the data member int Qt3DRender::QPickEventPrivate::m_buttons
    self.uglySide.call(
        'ritual_set_10Qt3DRender17QPickEventPrivate9m_buttons', value,
    )

  @m_modifiers.SET
  def _setM_modifiers(self, value: int) -> None:
    """
    Writes Qt's data member 'int Qt3DRender::QPickEventPrivate::m_modifiers'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_modifiers', value, int)
    #  writes the data member int Qt3DRender::QPickEventPrivate::m_modifiers
    self.uglySide.call(
        'ritual_set_10Qt3DRender17QPickEventPrivate11m_modifiers', value,
    )

  @m_entity.SET
  def _setM_entity(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::QPickEventPrivate::m_entity'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('m_entity', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::QPickEventPrivate::m_entity
    self.uglySide.call(
        'ritual_set_10Qt3DRender17QPickEventPrivate8m_entity',
        self._valueOf(value),
    )

  @m_entityPtr.SET
  def _setM_entityPtr(self, value: Qt3DCore.QEntity) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QEntity *
    Qt3DRender::QPickEventPrivate::m_entityPtr'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QEntity, NoneType)):
      raise TypeException('m_entityPtr', value, Qt3DCore.QEntity, NoneType)
    #  writes the data member Qt3DCore::QEntity *
    #      Qt3DRender::QPickEventPrivate::m_entityPtr
    self.uglySide.call(
        'ritual_set_10Qt3DRender17QPickEventPrivate11m_entityPtr',
        self._addressOf(value),
    )

  @m_viewport.SET
  def _setM_viewport(self, value: Qt3DRender.QViewport) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QViewport *
    Qt3DRender::QPickEventPrivate::m_viewport'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QViewport, NoneType)):
      raise TypeException(
          'm_viewport', value, Qt3DRender.QViewport, NoneType)
    #  writes the data member QViewport *
    #      Qt3DRender::QPickEventPrivate::m_viewport
    self.uglySide.call(
        'ritual_set_10Qt3DRender17QPickEventPrivate10m_viewport',
        self._addressOf(value),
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
    'Qt3DRender::QPickEventPrivate::QPickEventPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qpickeventprivate.html
    """
    #  Qt3DRender::QPickEventPrivate::QPickEventPrivate()
    self._noteCreation(QPickEventPrivate, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender17QPickEventPrivateC1Ev',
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
