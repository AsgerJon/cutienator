"""
GraphUgly is the Ugly of a graph of QtDataVisualization: it asks nothing of a
graph that got no OpenGL.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-23, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. No class of Qt.
from __future__ import annotations

from typing import TYPE_CHECKING

from . import Rituals, Ugly

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class GraphUgly(Ugly):
  """
  Stands for one Q3DBars, Q3DScatter or Q3DSurface.

  Qt's constructor of these asks for OpenGL, and where there is none, as on a
  remote desktop, it gives up halfway: 'hasContext' says False then, and
  every other function of the graph reads what was never made, which ends the
  program. Qt says so in its own words of 'hasContext'. Here each raises
  'RuntimeError' before anything reaches C++; what the graph has of QWindow
  goes on.

    graph = Q3DSurface()
    if not graph.hasContext():
      ...

  A cute class says in '__ugly_class__' that its objects are stood for by
  one of these; see 'CuteMixin._createUgly'. Written by hand on 2026-12-23
  (the ledger's P230).
  """

  #  Class Variables
  #  The classes whose functions need it, as the name of a ritual has them,
  #  and the functions of these that do not.
  __graph_classes__ = (
      '7Q3DBars', '10Q3DScatter', '10Q3DSurface', '16QAbstract3DGraph')
  __always_there__ = ('10hasContextEv', '10metaObjectEv')

  #  Private Variables
  #  Whether the graph has its OpenGL, which it never loses.
  __has_context__ = False  # type: bool

  @staticmethod
  def lookAtFormat(format: Any) -> None:
    """
    Looks whether a graph can be made with a format, or None: Qt draws the
    graphs with functions of OpenGL 2.1, which a context of the core profile
    does not have, and its constructor ended the program there. Written by
    hand on 2026-12-24 (the ledger's P260).

    Raises
    ------

    RuntimeError
      It cannot.
    """
    address = None if format is None else format.uglySide.getAddress()
    if Rituals.callFrom(
        'QtDataVisualization', 'ritual_cute_graph_can_draw', address):
      return
    if format is None:
      infoSpec = """Qt draws this graph with functions of OpenGL 2.1, and
      Qt's platform '%s' gives a context without them where no format is
      asked for: Qt would end the program here. Hand over a QSurfaceFormat
      with the version 2.1, or run on another platform."""
      from ..QtGui import QGuiApplication
      infoSpec = infoSpec % QGuiApplication.platformName()
    else:
      infoSpec = """Qt draws this graph with functions of OpenGL 2.1, and
      the format gives a context without them, as one of the core profile,
      where Qt would end the program. Ask for the
      'QSurfaceFormat.OpenGLContextProfile.CompatibilityProfile', or for no
      version and no profile."""
    raise RuntimeError(' '.join(infoSpec.split()))

  def call(self, ritualName: str, *args: Any) -> Any:
    """
    Runs one ritual on the graph, as 'Ugly.call'.

    Raises
    ------

    RuntimeError
      The graph has no OpenGL. Or as 'Ugly.call' raises it.
    """
    if not self.__has_context__ and any(
        name in ritualName for name in self.__graph_classes__) and (
        not ritualName.endswith(self.__always_there__)):
      self.__has_context__ = Ugly.call(
          self, 'ritual_ZNK16QAbstract3DGraph10hasContextEv')
      if not self.__has_context__:
        infoSpec = """Qt found no OpenGL for this graph as it was made, and
        left it half made: any function of it would end the program. It
        needs OpenGL 2.1 or newer; 'hasContext()' says whether it has it,
        and the graphs of QtGraphs need none."""
        raise RuntimeError(' '.join(infoSpec.split()))
    return Ugly.call(self, ritualName, *args)
