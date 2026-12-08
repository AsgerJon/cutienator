"""
QWaylandShellSurfacePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWaylandCompositor/6.12.0/QtWaylandCompositor/private/qwaylandshellsurface_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QWaylandShellSurfacePrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QWaylandCompositorExtensionPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QWaylandShellSurface


class QWaylandShellSurfacePrivate(QWaylandCompositorExtensionPrivate):
  """
  The cute side of Qt's QWaylandShellSurfacePrivate: a plain Python object
  standing in front of one C++ QWaylandShellSurfacePrivate.

  It is built on the cute 'QWaylandCompositorExtensionPrivate', as Qt's
  QWaylandShellSurfacePrivate is built on Qt's
  QWaylandCompositorExtensionPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QWaylandShellSurfacePrivate that has a ritual and
  that Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QWaylandShellSurfacePrivate that Python can read are attributes, 1 in all:
  'modal'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QWaylandShellSurface *QWaylandShellSurfacePrivate::q_func()
    const': takes in Python what 'QWaylandShellSurface
    *QWaylandShellSurfacePrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QWaylandShellSurfacePrivate is created at the first use, not by
    'QWaylandShellSurfacePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWaylandShellSurfacePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWaylandShellSurfacePrivate'

  #  A C++ QWaylandShellSurfacePrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWaylandShellSurfacePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWaylandShellSurfacePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  modal = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @modal.GET
  def _getModal(self) -> bool:
    """
    Reads Qt's data member 'bool QWaylandShellSurfacePrivate::modal'.
    """
    #  reads the data member bool QWaylandShellSurfacePrivate::modal
    return self.uglySide.call(
        'ritual_get_27QWaylandShellSurfacePrivate5modal',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @modal.SET
  def _setModal(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWaylandShellSurfacePrivate::modal'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('modal', value, bool)
    #  writes the data member bool QWaylandShellSurfacePrivate::modal
    self.uglySide.call(
        'ritual_set_27QWaylandShellSurfacePrivate5modal', value,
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
    'QWaylandShellSurfacePrivate::QWaylandShellSurfacePrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandshellsurfaceprivate.html
    """
    #  QWaylandShellSurfacePrivate::QWaylandShellSurfacePrivate()
    self._noteCreation(QWaylandShellSurfacePrivate, lambda: Rituals.callFrom(
        'QtWaylandCompositor', 'ritual_ZN27QWaylandShellSurfacePrivateC1Ev',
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

  def q_func(self) -> Optional[QWaylandShellSurface]:
    """
    Calls Qt's 'QWaylandShellSurface *QWaylandShellSurfacePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandshellsurfaceprivate.html#q_func

    Returns
    -------

    Optional[QWaylandShellSurface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWaylandShellSurface *QWaylandShellSurfacePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN27QWaylandShellSurfacePrivate6q_funcEv',
    )
    from . import QWaylandShellSurface
    return QWaylandShellSurface._cuteAt(address)
