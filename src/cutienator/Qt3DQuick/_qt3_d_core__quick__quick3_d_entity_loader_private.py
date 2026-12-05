"""
Qt3DCore::Quick::Quick3DEntityLoaderPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuick/6.12.0/Qt3DQuick/private/quick3dentityloader_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DCore::Quick::Quick3DEntityLoaderPrivate to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtQml import QQmlComponent
from ..Qt3DCore import Qt3DCore
from . import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QUrl
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Quick3DEntityLoaderPrivate(Qt3DCore.QEntityPrivate):
  """
  The cute side of Qt's Qt3DCore::Quick::Quick3DEntityLoaderPrivate: a plain
  Python object standing in front of one C++
  Qt3DCore::Quick::Quick3DEntityLoaderPrivate.

  It is built on the cute 'Qt3DCore::QEntityPrivate', as Qt's
  Qt3DCore::Quick::Quick3DEntityLoaderPrivate is built on Qt's
  Qt3DCore::QEntityPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DCore::Quick::Quick3DEntityLoaderPrivate that has
  a ritual and that Python can call so far, 7 names in all: 'q_func',
  'clear', 'loadFromSource', 'loadComponent', '_q_componentStatusChanged',
  'setStatus', 'get'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's Qt3DCore::Quick::Quick3DEntityLoaderPrivate that
  Python can read are attributes, 6 in all: 'm_source', 'm_context',
  'm_component', 'm_sourceComponent', 'm_entity', 'm_status'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const Quick3DEntityLoader
    *Qt3DCore::Quick::Quick3DEntityLoaderPrivate::q_func() const': takes in
    Python what 'Quick3DEntityLoader
    *Qt3DCore::Quick::Quick3DEntityLoaderPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DCore::Quick::Quick3DEntityLoaderPrivate is created at the
    first use, not by 'Qt3DCore::Quick::Quick3DEntityLoaderPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DCore::Quick::Quick3DEntityLoaderPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(WAIT['Qt3DCore.Quick.Quick3DEntityLoader'])
  @overload(NoneType)
  def get(
      q: Optional[Qt3DCore.Quick.Quick3DEntityLoader],
  ) -> Optional[Quick3DEntityLoaderPrivate]:
    """
    Calls Qt's 'Quick3DEntityLoaderPrivate
    *Qt3DCore::Quick::Quick3DEntityLoaderPrivate::get(Quick3DEntityLoader
    *q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-quick3dentityloaderprivate.html#get

    Parameters
    ----------

    q : Optional[Qt3DCore.Quick.Quick3DEntityLoader]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[Quick3DEntityLoaderPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Quick3DEntityLoaderPrivate
    #      *Qt3DCore::Quick::Quick3DEntityLoaderPrivate::get(
    #      Quick3DEntityLoader *q)
    address = Rituals.callFrom(
        'Qt3DQuick',
        'ritual_ZN8Qt3DCore5Quick26Quick3DEntityLoaderPrivate3getEPNS0_19Qu'
        'ick3DEntityLoaderE',
        CuteMixin._addressOf(q),
    )
    return Quick3DEntityLoaderPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::Quick::Quick3DEntityLoaderPrivate'

  #  A C++ Qt3DCore::Quick::Quick3DEntityLoaderPrivate Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DCore_Quick_Quick3DEntityLoaderPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DCore::Quick::Quick3DEntityLoaderPrivate,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_source = Field()
  m_context = Field()
  m_component = Field()
  m_sourceComponent = Field()
  m_entity = Field()
  m_status = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_source.GET
  def _getM_source(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl
    Qt3DCore::Quick::Quick3DEntityLoaderPrivate::m_source' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DCore::Quick::Quick3DEntityLoaderPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QUrl
    #      Qt3DCore::Quick::Quick3DEntityLoaderPrivate::m_source
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore5Quick26Quick3DEntityLoaderPrivate8m_source',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @m_context.GET
  def _getM_context(self) -> Optional[QQmlContext]:
    """
    Reads Qt's data member 'QQmlContext *
    Qt3DCore::Quick::Quick3DEntityLoaderPrivate::m_context'.
    """
    #  reads the data member QQmlContext *
    #      Qt3DCore::Quick::Quick3DEntityLoaderPrivate::m_context
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore5Quick26Quick3DEntityLoaderPrivate9m_context',
    )
    from ..QtQml import QQmlContext
    return QQmlContext._cuteAt(address)

  @m_component.GET
  def _getM_component(self) -> Optional[QQmlComponent]:
    """
    Reads Qt's data member 'QQmlComponent *
    Qt3DCore::Quick::Quick3DEntityLoaderPrivate::m_component'.
    """
    #  reads the data member QQmlComponent *
    #      Qt3DCore::Quick::Quick3DEntityLoaderPrivate::m_component
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore5Quick26Quick3DEntityLoaderPrivate11m_componen'
        't',
    )
    return QQmlComponent._cuteAt(address)

  @m_sourceComponent.GET
  def _getM_sourceComponent(self) -> Optional[QQmlComponent]:
    """
    Reads Qt's data member 'QQmlComponent *
    Qt3DCore::Quick::Quick3DEntityLoaderPrivate::m_sourceComponent'.
    """
    #  reads the data member QQmlComponent *
    #      Qt3DCore::Quick::Quick3DEntityLoaderPrivate::m_sourceComponent
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore5Quick26Quick3DEntityLoaderPrivate17m_sourceCo'
        'mponent',
    )
    return QQmlComponent._cuteAt(address)

  @m_entity.GET
  def _getM_entity(self) -> Optional[Qt3DCore.QEntity]:
    """
    Reads Qt's data member 'Qt3DCore::QEntity *
    Qt3DCore::Quick::Quick3DEntityLoaderPrivate::m_entity'.
    """
    #  reads the data member QEntity *
    #      Qt3DCore::Quick::Quick3DEntityLoaderPrivate::m_entity
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore5Quick26Quick3DEntityLoaderPrivate8m_entity',
    )
    return Qt3DCore.QEntity._cuteAt(address)

  @m_status.GET
  def _getM_status(self) -> Qt3DCore.Quick.Quick3DEntityLoader.Status:
    """
    Reads Qt's data member 'Qt3DCore::Quick::Quick3DEntityLoader::Status
    Qt3DCore::Quick::Quick3DEntityLoaderPrivate::m_status'.
    """
    #  reads the data member Quick3DEntityLoader::Status
    #      Qt3DCore::Quick::Quick3DEntityLoaderPrivate::m_status
    return Qt3DCore.Quick.Quick3DEntityLoader.Status(self.uglySide.call(
        'ritual_get_8Qt3DCore5Quick26Quick3DEntityLoaderPrivate8m_status',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_source.SET
  def _setM_source(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl
    Qt3DCore::Quick::Quick3DEntityLoaderPrivate::m_source'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_source', value, QUrl)
    #  writes the data member QUrl
    #      Qt3DCore::Quick::Quick3DEntityLoaderPrivate::m_source
    self.uglySide.call(
        'ritual_set_8Qt3DCore5Quick26Quick3DEntityLoaderPrivate8m_source',
        self._valueOf(value),
    )

  @m_context.SET
  def _setM_context(self, value: QQmlContext) -> None:
    """
    Writes Qt's data member 'QQmlContext *
    Qt3DCore::Quick::Quick3DEntityLoaderPrivate::m_context'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtQml import QQmlContext
    if not isinstance(value, (QQmlContext, NoneType)):
      raise TypeException('m_context', value, QQmlContext, NoneType)
    #  writes the data member QQmlContext *
    #      Qt3DCore::Quick::Quick3DEntityLoaderPrivate::m_context
    self.uglySide.call(
        'ritual_set_8Qt3DCore5Quick26Quick3DEntityLoaderPrivate9m_context',
        self._addressOf(value),
    )

  @m_component.SET
  def _setM_component(self, value: QQmlComponent) -> None:
    """
    Writes Qt's data member 'QQmlComponent *
    Qt3DCore::Quick::Quick3DEntityLoaderPrivate::m_component'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlComponent, NoneType)):
      raise TypeException('m_component', value, QQmlComponent, NoneType)
    #  writes the data member QQmlComponent *
    #      Qt3DCore::Quick::Quick3DEntityLoaderPrivate::m_component
    self.uglySide.call(
        'ritual_set_8Qt3DCore5Quick26Quick3DEntityLoaderPrivate11m_componen'
        't',
        self._addressOf(value),
    )

  @m_sourceComponent.SET
  def _setM_sourceComponent(self, value: QQmlComponent) -> None:
    """
    Writes Qt's data member 'QQmlComponent *
    Qt3DCore::Quick::Quick3DEntityLoaderPrivate::m_sourceComponent'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlComponent, NoneType)):
      raise TypeException(
          'm_sourceComponent', value, QQmlComponent, NoneType)
    #  writes the data member QQmlComponent *
    #      Qt3DCore::Quick::Quick3DEntityLoaderPrivate::m_sourceComponent
    self.uglySide.call(
        'ritual_set_8Qt3DCore5Quick26Quick3DEntityLoaderPrivate17m_sourceCo'
        'mponent',
        self._addressOf(value),
    )

  @m_entity.SET
  def _setM_entity(self, value: Qt3DCore.QEntity) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QEntity *
    Qt3DCore::Quick::Quick3DEntityLoaderPrivate::m_entity'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QEntity, NoneType)):
      raise TypeException('m_entity', value, Qt3DCore.QEntity, NoneType)
    #  writes the data member QEntity *
    #      Qt3DCore::Quick::Quick3DEntityLoaderPrivate::m_entity
    self.uglySide.call(
        'ritual_set_8Qt3DCore5Quick26Quick3DEntityLoaderPrivate8m_entity',
        self._addressOf(value),
    )

  @m_status.SET
  def _setM_status(
      self,
      value: Qt3DCore.Quick.Quick3DEntityLoader.Status,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DCore::Quick::Quick3DEntityLoader::Status
    Qt3DCore::Quick::Quick3DEntityLoaderPrivate::m_status'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.Quick.Quick3DEntityLoader.Status):
      raise TypeException(
          'm_status', value, Qt3DCore.Quick.Quick3DEntityLoader.Status)
    #  writes the data member Quick3DEntityLoader::Status
    #      Qt3DCore::Quick::Quick3DEntityLoaderPrivate::m_status
    self.uglySide.call(
        'ritual_set_8Qt3DCore5Quick26Quick3DEntityLoaderPrivate8m_status',
        value.value,
    )

  @overload(Qt3DCore.Quick.Quick3DEntityLoader.Status)
  def setStatus(
      self,
      status: Qt3DCore.Quick.Quick3DEntityLoader.Status,
  ) -> None:
    """
    Calls Qt's 'void Qt3DCore::Quick::Quick3DEntityLoaderPrivate::setStatus(
    Quick3DEntityLoader::Status status)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-quick3dentityloaderprivate.html

    Parameters
    ----------

    status : Qt3DCore.Quick.Quick3DEntityLoader.Status
      Passed on as its number.
    """
    #  void Qt3DCore::Quick::Quick3DEntityLoaderPrivate::setStatus(
    #      Quick3DEntityLoader::Status status)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore5Quick26Quick3DEntityLoaderPrivate9setStatusENS0'
        '_19Quick3DEntityLoader6StatusE',
        status.value,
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
    'Qt3DCore::Quick::Quick3DEntityLoaderPrivate::Quick3DEntityLoaderPrivate(
    )', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-quick3dentityloaderprivate.html
    """
    #  Qt3DCore::Quick::Quick3DEntityLoaderPrivate::
    #      Quick3DEntityLoaderPrivate()
    self._noteCreation(Quick3DEntityLoaderPrivate, lambda: Rituals.callFrom(
        'Qt3DQuick',
        'ritual_ZN8Qt3DCore5Quick26Quick3DEntityLoaderPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DCore.Quick.Quick3DEntityLoader]:
    """
    Calls Qt's 'Quick3DEntityLoader
    *Qt3DCore::Quick::Quick3DEntityLoaderPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-quick3dentityloaderprivate.html

    Returns
    -------

    Optional[Qt3DCore.Quick.Quick3DEntityLoader]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Quick3DEntityLoader
    #      *Qt3DCore::Quick::Quick3DEntityLoaderPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN8Qt3DCore5Quick26Quick3DEntityLoaderPrivate6q_funcEv',
    )
    return Qt3DCore.Quick.Quick3DEntityLoader._cuteAt(address)

  def clear(self) -> None:
    """
    Calls Qt's 'void Qt3DCore::Quick::Quick3DEntityLoaderPrivate::clear()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-quick3dentityloaderprivate.html
    """
    #  void Qt3DCore::Quick::Quick3DEntityLoaderPrivate::clear()
    self.uglySide.call(
        'ritual_ZN8Qt3DCore5Quick26Quick3DEntityLoaderPrivate5clearEv',
    )

  def loadFromSource(self) -> None:
    """
    Calls Qt's 'void
    Qt3DCore::Quick::Quick3DEntityLoaderPrivate::loadFromSource()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-quick3dentityloaderprivate.html
    """
    #  void Qt3DCore::Quick::Quick3DEntityLoaderPrivate::loadFromSource()
    self.uglySide.call(
        'ritual_ZN8Qt3DCore5Quick26Quick3DEntityLoaderPrivate14loadFromSour'
        'ceEv',
    )

  @overload(QUrl)
  def loadComponent(self, source: QUrl) -> None:
    """
    Calls Qt's 'void
    Qt3DCore::Quick::Quick3DEntityLoaderPrivate::loadComponent(const QUrl
    &source)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-quick3dentityloaderprivate.html

    Parameters
    ----------

    source : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void Qt3DCore::Quick::Quick3DEntityLoaderPrivate::loadComponent(const
    #      QUrl &source)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore5Quick26Quick3DEntityLoaderPrivate13loadComponen'
        'tERK4QUrl',
        self._valueOf(source),
    )

  @overload(QQmlComponent)
  @overload(NoneType)
  def loadComponent(self, component: Optional[QQmlComponent]) -> None:
    """
    Calls Qt's 'void
    Qt3DCore::Quick::Quick3DEntityLoaderPrivate::loadComponent(QQmlComponent
    *component)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-quick3dentityloaderprivate.html

    Parameters
    ----------

    component : Optional[QQmlComponent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DCore::Quick::Quick3DEntityLoaderPrivate::loadComponent(
    #      QQmlComponent *component)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore5Quick26Quick3DEntityLoaderPrivate13loadComponen'
        'tEP13QQmlComponent',
        self._addressOf(component),
    )

  @overload(QQmlComponent.Status)
  def _q_componentStatusChanged(self, status: QQmlComponent.Status) -> None:
    """
    Calls Qt's 'void
    Qt3DCore::Quick::Quick3DEntityLoaderPrivate::_q_componentStatusChanged(
    QQmlComponent::Status status)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-quick-quick3dentityloaderprivate.html

    Parameters
    ----------

    status : QQmlComponent.Status
      Passed on as its number.
    """
    #  void Qt3DCore::Quick::Quick3DEntityLoaderPrivate::
    #      _q_componentStatusChanged(QQmlComponent::Status status)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore5Quick26Quick3DEntityLoaderPrivate25_q_component'
        'StatusChangedEN13QQmlComponent6StatusE',
        status.value,
    )
