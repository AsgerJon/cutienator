"""
QSSGDebugDrawSystem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QSSGDebugDrawSystem in the
#  private header 'qssgdebugdrawsystem_p.h', and hands it out by
#  'QSSGRenderContextInterface::debugDrawSystem()'.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtGui import QColor, QVector3D
  from ..QtQuick3DUtils import QSSGBounds3
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QColor = WAIT['QColor']
  QSSGBounds3 = WAIT['QSSGBounds3']
  QVector3D = WAIT['QVector3D']


class QSSGDebugDrawSystem(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGDebugDrawSystem: what draws lines, boxes and
  points into a 3D scene of Qt Quick 3D, for a program to see where things
  are. 'QSSGRenderContextInterface.debugDrawSystem()' gives the one of the
  window a scene is in, good for the call of the extension it was asked in.

    class Axes(QSSGRenderExtension):

      def prepareData(self, data: QSSGFrameData) -> bool:
        debug = data.contextInterface().debugDrawSystem()
        debug.setEnabled(True)
        debug.drawLine(QVector3D(0, 0, 0), QVector3D(100, 0, 0), 'red')
        return False

  What exists
  -----------

  'drawLine', 'drawBounds', 'drawPoint', 'hasContent', 'setEnabled' and
  'isEnabled'. A program makes none: Qt makes one for each window.

  What is left out
  ----------------

  'prepareGeometry' and 'recordRenderDebugObjects', by which Qt draws what
  it was handed, in a pass of its own over the scene. The constructor, as
  one that Qt does not draw is of no use.

  What to expect
  --------------

  - Qt draws nothing of it until 'setEnabled(True)'. From then on it draws
    for every scene of the window, each with its own camera, and it goes on
    until 'setEnabled(False)'.
  - The places are those of the scene, and what stands in front hides what
    is behind. A line and a point are one dot of the screen wide, or what the
    graphics card makes of it.
  - Draw in 'prepareData', in every frame: Qt draws it in that same frame and
    forgets it then. What is drawn with 'isPersistent' stays for as long as
    the window lives, as Qt has no function to take it back.
  - What is drawn while it is not enabled is kept until it is.
  - After the call of the extension a use of it raises RuntimeError.
  """

# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
#  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
#  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGDebugDrawSystem'

  #  Qt makes one for each window, and a program none; see 'EldritchError'.
  __eldritch_class__ = True

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
#  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def hasContent(self) -> bool:
    """
    Calls Qt's 'bool QSSGDebugDrawSystem::hasContent() const': whether it
    holds anything to draw.
    """
    #  bool QSSGDebugDrawSystem::hasContent() const
    return self.uglySide.call('ritual_cute_debug_draw_has_content')

  def isEnabled(self) -> bool:
    """
    Calls Qt's 'bool QSSGDebugDrawSystem::isEnabled() const': whether Qt
    draws what it is handed.
    """
    #  bool QSSGDebugDrawSystem::isEnabled() const
    return self.uglySide.call('ritual_cute_debug_draw_is_enabled')

# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
#  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(bool)
  def setEnabled(self, v: bool) -> None:
    """
    Calls Qt's 'void QSSGDebugDrawSystem::setEnabled(bool v)'.

    Parameters
    ----------

    v : bool
      Whether Qt draws what it is handed. In 'prepareData' it is in time for
      the frame that is drawn.
    """
    #  void QSSGDebugDrawSystem::setEnabled(bool v)
    self.uglySide.call('ritual_cute_debug_draw_set_enabled', v)

# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
#  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
#  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
#  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
#  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
#  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
#  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
#  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
#  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QVector3D, QVector3D, QColor)
  @overload(QVector3D, QVector3D, QColor, bool)
  def drawLine(
      self,
      startPoint: QVector3D,
      endPoint: QVector3D,
      color: QColor,
      isPersistent: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QSSGDebugDrawSystem::drawLine(const QVector3D
    &startPoint, const QVector3D &endPoint, const QColor &color, bool
    isPersistent)'.

    Parameters
    ----------

    startPoint : QVector3D
      Where it begins, in the scene.

    endPoint : QVector3D
      Where it ends.

    color : QColor
      Its color. How far one sees through it is not looked at.

    isPersistent : bool
      Whether it is drawn in every frame from now on. May be left out, as in
      Qt: it is then drawn in one.
    """
    #  void QSSGDebugDrawSystem::drawLine(const QVector3D &startPoint,
    #      const QVector3D &endPoint, const QColor &color, bool isPersistent)
    self.uglySide.call(
        'ritual_cute_debug_draw_line', self._valueOf(startPoint),
        self._valueOf(endPoint), self._valueOf(color), isPersistent)

  @overload(QSSGBounds3, QColor)
  @overload(QSSGBounds3, QColor, bool)
  def drawBounds(
      self,
      bounds: QSSGBounds3,
      color: QColor,
      isPersistent: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QSSGDebugDrawSystem::drawBounds(const QSSGBounds3
    &bounds, const QColor &color, bool isPersistent)': the twelve edges of a
    box.

    Parameters
    ----------

    bounds : QSSGBounds3
      The box. An empty one is drawn as a dot at the middle of the scene.

    color : QColor
      Its color.

    isPersistent : bool
      As that of 'drawLine'.
    """
    #  void QSSGDebugDrawSystem::drawBounds(const QSSGBounds3 &bounds,
    #      const QColor &color, bool isPersistent)
    self.uglySide.call(
        'ritual_cute_debug_draw_bounds', self._valueOf(bounds),
        self._valueOf(color), isPersistent)

  @overload(QVector3D, QColor)
  @overload(QVector3D, QColor, bool)
  def drawPoint(
      self,
      vertex: QVector3D,
      color: QColor,
      isPersistent: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QSSGDebugDrawSystem::drawPoint(const QVector3D &vertex,
    const QColor &color, bool isPersistent)'.

    Parameters
    ----------

    vertex : QVector3D
      Where it is, in the scene.

    color : QColor
      Its color.

    isPersistent : bool
      As that of 'drawLine'.
    """
    #  void QSSGDebugDrawSystem::drawPoint(const QVector3D &vertex, const
    #      QColor &color, bool isPersistent)
    self.uglySide.call(
        'ritual_cute_debug_draw_point', self._valueOf(vertex),
        self._valueOf(color), isPersistent)
