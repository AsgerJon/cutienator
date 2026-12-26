"""
QPlatformSurface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-14, whole, with 'screen', '_cuteAt' and
#  '_getUglySide' on 2026-12-15, and '__said_by_address__', written by hand
#  on 2026-12-26 (the ledger's P343), and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares it in 'qpa/qplatformsurface.h', a
#  folder of headers ClassGenerator writes no class file for.
from __future__ import annotations

import weakref
from typing import TYPE_CHECKING

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional

  from . import QPlatformScreen, QSurface, QSurfaceFormat


class QPlatformSurface(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPlatformSurface: what the platform of Qt has
  behind a QSurface, a window or an offscreen surface.

  An eldritch class: a program cannot make one, and Qt hands them out, by
  its public 'QSurface.surfaceHandle()', each as a 'QPlatformWindow' or a
  'QPlatformOffscreenSurface', the two classes built on this one. A class
  of a program built on QSurface gives one back from its own
  'surfaceHandle', one it has from the QWindow or QOffscreenSurface it
  draws through. Python never removes the C++ QPlatformSurface: it is Qt's
  own, and goes with its surface.

  What exists
  -----------

  Every function Qt's QPlatformSurface offers a program, 3 in all:
  'format', 'surface' and 'screen'.

  What to expect
  --------------

  - Qt removes it with its surface, and before that when 'destroy()' is
    called on the surface or Qt makes its window anew. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - The cute object holds its cute surface, which lives as long as it is
    held.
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

  #  C++ writes one into a QDebug by its address: the package that knows the
  #  type of that, and the class; see 'QDebug._byAddress'. By hand on
  #  2026-12-26 (the ledger's P343).
  __said_by_address__ = ('QtGui', 'QPlatformSurface')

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

  @classmethod
  def _cuteAt(cls, address: Optional[int]) -> Optional[Any]:
    """
    Gives the cute object standing for the C++ object at an address that a
    ritual gave back, as 'CuteMixin._cuteAt', of the class it is of:
    QPlatformWindow or QPlatformOffscreenSurface. Qt hands both out as the
    class they are built on, and C++ alone knows which one it is.

    It is found by its QWindow or QOffscreenSurface, which notes the one
    made for it, and never by its address alone: Qt says nothing when it
    removes one, and soon has another object at the same address.

    Parameters
    ----------

    address : Optional[int]
      What the ritual gave back: an address, or None.

    Returns
    -------

    Optional[Any]
      The cute object, which holds its QWindow or QOffscreenSurface, or
      None.
    """
    if address is None:
      return None
    from . import QPlatformOffscreenSurface, QPlatformWindow
    #  which class built on QPlatformSurface an object is of
    kind = Rituals.callFrom(
        'QtGui', 'ritual_cute_platform_surface_kind', address)
    if not kind:
      return super()._cuteAt(address)
    found = QPlatformWindow if kind == 1 else QPlatformOffscreenSurface
    surface = found._surfaceOf(address)
    noted = surface.__platform_side__
    cuteSide = None if noted is None else noted()
    if cuteSide is not None:
      if cuteSide.__ugly_side__.getAddress() == address:
        return cuteSide
    cuteSide = found._cuteInside(address, surface)
    surface.__platform_side__ = weakref.ref(cuteSide)
    return cuteSide

  def _getUglySide(self, **kwargs) -> Any:
    """
    Gives the Ugly, as 'CuteMixin._getUglySide', which every call and every
    use as an argument asks for, once the QWindow or QOffscreenSurface has
    said that it still has the C++ object this stands for: Qt removes it
    without a word, and reading it then ends the program.

    Raises
    ------

    RuntimeError
      Qt has removed the C++ object.
    """
    ugly = super()._getUglySide(**kwargs)
    surface = self.__held_inside__
    if surface is None:
      return ugly
    if not surface.uglySide.isGone():
      if self._addressBehind(surface) == ugly.getAddress():
        return ugly
    infoSpec = """Qt has removed the %s this stood for: its %s is gone, was
    closed, 'destroy()' was called on it, or Qt made it anew, as for another
    screen. 'handle()' of the %s gives what there is now."""
    name = type(surface).__name__
    info = infoSpec % (type(self).__name__, name, name)
    raise RuntimeError(' '.join(info.split()))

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
