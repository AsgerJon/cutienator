"""
QtWayland::ServerBufferIntegrationFactory binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWaylandCompositor/6.12.0/QtWaylandCompositor/private/qwlserverbufferintegrationfactory_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QtWayland::ServerBufferIntegrationFactory to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QStringList
from . import QtWayland

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class ServerBufferIntegrationFactory(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtWayland::ServerBufferIntegrationFactory: a plain
  Python object standing in front of one C++
  QtWayland::ServerBufferIntegrationFactory.

  C++ hands a QtWayland::ServerBufferIntegrationFactory around as a copy, so
  every C++ QtWayland::ServerBufferIntegrationFactory behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QtWayland::ServerBufferIntegrationFactory that has a
  ritual and that Python can call so far, 2 names in all: 'keys', 'create'.
  It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtWayland::ServerBufferIntegrationFactory::
    ~ServerBufferIntegrationFactory()': the destructor: Python removes its
    C++ QtWayland::ServerBufferIntegrationFactory by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QtWayland::ServerBufferIntegrationFactory is created at the first
    use, not by 'QtWayland::ServerBufferIntegrationFactory(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtWayland::ServerBufferIntegrationFactory back gives
    a copy the ritual made for Python, in a new cute
    QtWayland::ServerBufferIntegrationFactory.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def keys() -> QStringList:
    """
    Calls Qt's 'QStringList
    QtWayland::ServerBufferIntegrationFactory::keys()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-serverbufferintegrationfactory.html#keys

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QtWayland::ServerBufferIntegrationFactory::keys()
    address = Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN9QtWayland30ServerBufferIntegrationFactory4keysEv',
    )
    return QStringList._cuteOwning(address)

  @staticmethod
  @overload(str, QStringList)
  def create(
      name: str,
      args: QStringList,
  ) -> Optional[QtWayland.ServerBufferIntegration]:
    """
    Calls Qt's 'ServerBufferIntegration
    *QtWayland::ServerBufferIntegrationFactory::create(const QString &name,
    const QStringList &args)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-serverbufferintegrationfactory.html

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    args : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    Optional[QtWayland.ServerBufferIntegration]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ServerBufferIntegration
    #      *QtWayland::ServerBufferIntegrationFactory::create(const QString
    #      &name, const QStringList &args)
    address = Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN9QtWayland30ServerBufferIntegrationFactory6createERK7QStr'
        'ingRK5QListIS1_E',
        name, CuteMixin._valueOf(args),
    )
    return QtWayland.ServerBufferIntegration._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtWayland::ServerBufferIntegrationFactory'

  #  Qt's '~QtWayland::ServerBufferIntegrationFactory()'. Naming it makes
  #  this a value class: Python owns every C++
  #  QtWayland::ServerBufferIntegrationFactory behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN9QtWayland30ServerBufferIntegrationFactoryD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ServerBufferIntegrationFactory:
    """
    Gives a new QtWayland::ServerBufferIntegrationFactory made by Qt's copy
    constructor: a C++ QtWayland::ServerBufferIntegrationFactory of its own,
    which Python owns, holding what this one holds.
    """
    return ServerBufferIntegrationFactory(self)

  def __deepcopy__(self, memo: dict) -> ServerBufferIntegrationFactory:
    """As '__copy__': C++ copies a QtWayland::ServerBufferIntegrationFactory whole."""
    return ServerBufferIntegrationFactory(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtWayland::ServerBufferIntegrationFactory::
    ServerBufferIntegrationFactory()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-serverbufferintegrationfactory.html
    """
    #  QtWayland::ServerBufferIntegrationFactory::
    #      ServerBufferIntegrationFactory()
    self._noteCreation(
        ServerBufferIntegrationFactory, lambda: Rituals.callFrom(
            'QtWaylandCompositor',
            'ritual_ZN9QtWayland30ServerBufferIntegrationFactoryC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: ServerBufferIntegrationFactory) -> None:
    """
    Notes what was given, for Qt's
    'QtWayland::ServerBufferIntegrationFactory::
    ServerBufferIntegrationFactory(const
    QtWayland::ServerBufferIntegrationFactory &other)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-serverbufferintegrationfactory.html

    Parameters
    ----------

    other : ServerBufferIntegrationFactory
      Passed on as a value: Qt reads the C++
      QtWayland::ServerBufferIntegrationFactory, which stays Python's own.
    """
    #  QtWayland::ServerBufferIntegrationFactory::
    #      ServerBufferIntegrationFactory(const
    #      QtWayland::ServerBufferIntegrationFactory &other)
    self._noteCreation(
        ServerBufferIntegrationFactory, lambda: Rituals.callFrom(
            'QtWaylandCompositor',
            'ritual_ZN9QtWayland30ServerBufferIntegrationFactoryC1ERKS0_',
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
