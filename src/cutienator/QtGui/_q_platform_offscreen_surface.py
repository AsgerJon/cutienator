"""
QPlatformOffscreenSurface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QPlatformOffscreenSurface in
#  'qpa/qplatformoffscreensurface.h', a folder of headers ClassGenerator
#  writes no class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from ..occult import Rituals
from . import QPlatformSurface

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QOffscreenSurface


class QPlatformOffscreenSurface(QPlatformSurface):
  """
  The cute side of Qt's QPlatformOffscreenSurface: what the platform of Qt
  (the part of it that talks to X11, Wayland, macOS or Windows) has behind a
  QOffscreenSurface, a place OpenGL draws with no window.

  It is built on the cute 'QPlatformSurface', as Qt's
  QPlatformOffscreenSurface is built on Qt's QPlatformSurface, and has
  everything that class has: 'format', 'surface' and 'screen'.

  An eldritch class: a program cannot make one, and Qt hands them out, by
  its public 'QOffscreenSurface.handle()' and 'QSurface.surfaceHandle()'.
  Python never removes the C++ QPlatformOffscreenSurface: it is Qt's own.

  What exists
  -----------

  Every function Qt's QPlatformOffscreenSurface offers a program, 4 in all.
  Besides 'format' and 'screen', which the cute 'QPlatformSurface' has:
  'offscreenSurface' and 'isValid'.

  What to expect
  --------------

  - Many a platform of Qt has no such object: Qt then puts a hidden window
    behind the surface. 'QOffscreenSurface.handle()' gives None there, and
    'QOffscreenSurface.surfaceHandle()' the QPlatformWindow of that window.
  - Qt removes it with its surface, and before that when
    'QOffscreenSurface.destroy()' is called. Every call on the cute object,
    and every use of it as an argument, then raises 'RuntimeError', and
    nothing reaches C++.
  - The cute object holds the cute QOffscreenSurface: the surface lives as
    long as it is held.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlatformOffscreenSurface'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def offscreenSurface(self) -> QOffscreenSurface:
    """
    Calls Qt's 'QOffscreenSurface
    *QPlatformOffscreenSurface::offscreenSurface() const'.

    Returns
    -------

    QOffscreenSurface
      The cute QOffscreenSurface this is behind.
    """
    #  QOffscreenSurface *QPlatformOffscreenSurface::offscreenSurface() const
    address = self.uglySide.call(
        'ritual_cute_platform_offscreen_surface_offscreen_surface')
    from . import QOffscreenSurface
    return QOffscreenSurface._cuteAt(address)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QPlatformOffscreenSurface::isValid() const': whether the
    system gave what the surface needs, so that OpenGL can draw with it.
    """
    #  bool QPlatformOffscreenSurface::isValid() const
    return self.uglySide.call(
        'ritual_cute_platform_offscreen_surface_is_valid')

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

  @classmethod
  def _surfaceOf(cls, address: int) -> QOffscreenSurface:
    """
    Gives the cute QOffscreenSurface a C++ QPlatformOffscreenSurface is
    behind; see 'QPlatformSurface._cuteAt'.
    """
    #  QOffscreenSurface *QPlatformOffscreenSurface::offscreenSurface() const
    surface = Rituals.callFrom(
        'QtGui', 'ritual_cute_platform_offscreen_surface_offscreen_surface',
        address)
    from . import QOffscreenSurface
    return QOffscreenSurface._cuteAt(surface)

  @classmethod
  def _addressBehind(cls, surface: QOffscreenSurface) -> Optional[int]:
    """
    Gives the address of the C++ QPlatformOffscreenSurface a
    QOffscreenSurface has now, or None; see
    'QPlatformSurface._getUglySide'.
    """
    #  QPlatformOffscreenSurface *QOffscreenSurface::handle() const
    return surface.uglySide.call('ritual_cute_offscreen_surface_handle')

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
