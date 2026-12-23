"""
QSSGRenderContextInterface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QSSGRenderContextInterface in
#  'ssg/qssgrendercontextcore.h', a folder of headers ClassGenerator writes
#  no class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QRhi
  from . import QSSGDebugDrawSystem, QSSGRhiContext
else:
  #  The cute class this file names and is not built on. It is brought in by
  #  the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhi = WAIT['QRhi']


class QSSGRenderContextInterface(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRenderContextInterface: what Qt Quick 3D draws
  the scenes of one window with. 'QSSGFrameData.contextInterface()' gives the
  one of the scene being drawn, good for that call, and 'rhiContext()' of it
  is the way to the QRhi and the command buffer.

  A program can make one of its own for a QRhi, as in C++. Python then owns
  it, and removes it before the QRhi. Every use of one whose QRhi Qt has
  removed raises 'RuntimeError'.

  What exists
  -----------

  'rhiContext' and 'debugDrawSystem'. It can be made from Python, in 1 way;
  see '__init__'.

  What is left out
  ----------------

  'renderer', 'bufferManager', 'shaderCache', 'shaderLibraryManager',
  'customMaterialSystem' and 'shaderProgramGenerator', each of which gives an
  object of the inside of Qt Quick 3D, of a class cutienator does not have;
  and the two constructors that take such objects.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderContextInterface'

  #  Qt's '~QSSGRenderContextInterface()'. It removes the ones Python made,
  #  and those alone.
  __delete_ritual__ = 'ritual_cute_render_context_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def rhiContext(self) -> Optional[QSSGRhiContext]:
    """
    Calls Qt's 'const std::unique_ptr<QSSGRhiContext>
    &QSSGRenderContextInterface::rhiContext() const'.

    Returns
    -------

    Optional[QSSGRhiContext]
      The context of Qt's rendering layer, a part of this one and good for as
      long as this one is.
    """
    #  const std::unique_ptr<QSSGRhiContext>
    #      &QSSGRenderContextInterface::rhiContext() const
    address = self.uglySide.call('ritual_cute_render_context_rhi_context')
    if address is None:
      return None
    from . import QSSGRhiContext
    return QSSGRhiContext._cuteInside(address, self)

  def debugDrawSystem(self) -> Optional[QSSGDebugDrawSystem]:
    """
    Calls Qt's 'const std::unique_ptr<QSSGDebugDrawSystem>
    &QSSGRenderContextInterface::debugDrawSystem() const'.

    Returns
    -------

    Optional[QSSGDebugDrawSystem]
      What draws lines, boxes and points into the scenes of the window, a
      part of this one and good for as long as this one is.
    """
    #  const std::unique_ptr<QSSGDebugDrawSystem>
    #      &QSSGRenderContextInterface::debugDrawSystem() const
    address = self.uglySide.call(
        'ritual_cute_render_context_debug_draw_system')
    if address is None:
      return None
    from . import QSSGDebugDrawSystem
    return QSSGDebugDrawSystem._cuteInside(address, self)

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

  @overload(QRhi)
  def __init__(self, rhi: QRhi) -> None:
    """
    Calls Qt's
    'QSSGRenderContextInterface::QSSGRenderContextInterface(QRhi *rhi)' at
    once.

    Parameters
    ----------

    rhi : QRhi
      What it draws with. Qt goes on using it, so the object made holds it
      for as long as it lives itself.
    """
    #  QSSGRenderContextInterface::QSSGRenderContextInterface(QRhi *rhi)
    self._noteCreation(
        QSSGRenderContextInterface, lambda: Rituals.callFrom(
            'QtQuick3DRuntimeRender', 'ritual_cute_render_context_make',
            self._madeOnAddress(rhi)))
    self._getUglySide()
    rhi._noteContext(self)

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
