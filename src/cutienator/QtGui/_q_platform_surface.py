"""
QPlatformSurface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-14, whole, with 'screen' on 2026-12-15, and
#  kept by hand; see bin/dev_tooling/by_hand.txt. Qt declares it in
#  'qpa/qplatformsurface.h', a folder of headers ClassGenerator writes no
#  class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from ..cute import CuteMixin, MetaCute

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QPlatformScreen, QSurface, QSurfaceFormat


class QPlatformSurface(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPlatformSurface: what the platform of Qt has
  behind a QSurface, a window or an offscreen surface.

  An eldritch class: a program cannot make one, and Qt hands them out, by
  its public 'QSurface.surfaceHandle()'. A class of a program built on
  QSurface gives one back from its own 'surfaceHandle', one it has from
  the QWindow or QOffscreenSurface it draws through. Python never removes
  the C++ QPlatformSurface: it is Qt's own, and goes with its surface.

  What exists
  -----------

  Every function Qt's QPlatformSurface offers a program, 3 in all:
  'format', 'surface' and 'screen'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlatformSurface'

  #  A program may use a QPlatformSurface and may not make one: Qt's
  #  platform plugin alone makes them. So calling the class raises
  #  'EldritchError'; see 'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def format(self) -> QSurfaceFormat:
    """
    Calls Qt's 'QSurfaceFormat QPlatformSurface::format() const'.

    Returns
    -------

    QSurfaceFormat
      A new cute QSurfaceFormat around the copy Qt gave back. Python owns
      it.
    """
    #  QSurfaceFormat QPlatformSurface::format() const
    address = self.uglySide.call('ritual_cute_platform_surface_format')
    from . import QSurfaceFormat
    return QSurfaceFormat._cuteOwning(address)

  def surface(self) -> Optional[QSurface]:
    """
    Calls Qt's 'QSurface *QPlatformSurface::surface() const'.

    Returns
    -------

    Optional[QSurface]
      The cute QSurface standing for the surface Qt gave, or None.
    """
    #  QSurface *QPlatformSurface::surface() const
    address = self.uglySide.call('ritual_cute_platform_surface_surface')
    from . import QSurface
    return QSurface._cuteAt(address)

  def screen(self) -> Optional[QPlatformScreen]:
    """
    Calls Qt's 'QPlatformScreen *QPlatformSurface::screen() const'.

    Returns
    -------

    Optional[QPlatformScreen]
      The cute object standing for what Qt's platform has behind the screen
      the surface is on, or None.
    """
    #  QPlatformScreen *QPlatformSurface::screen() const
    address = self.uglySide.call('ritual_cute_platform_surface_screen')
    from . import QPlatformScreen
    return QPlatformScreen._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
