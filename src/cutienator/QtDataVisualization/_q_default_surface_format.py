"""
Qt's function 'qDefaultSurfaceFormat', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import sys

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ..cute import MetaCute
from ..occult import Rituals
from ..QtGui import QGuiApplication, QSurfaceFormat


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(bool)
  def qDefaultSurfaceFormat(antialias: bool) -> QSurfaceFormat:
    """
    Calls Qt's 'QSurfaceFormat qDefaultSurfaceFormat(bool antialias)', of
    'QtDataVisualization/qutils.h': the format of the surface a graph draws
    on, as 'Q3DBars(qDefaultSurfaceFormat(True))' takes it. Qt makes a
    context of OpenGL for the time of the call to ask which OpenGL there
    is.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dgraph.html#qDefaultSurfaceFormat

    Parameters
    ----------

    antialias : bool
      Whether edges are smoothed, by 8 samples for each point. Passed on as
      it is. OpenGL ES smooths none.

    Returns
    -------

    QSurfaceFormat
      A new cute QSurfaceFormat around the copy Qt gave back. Python owns it.

    Raises
    ------

    RuntimeError
      There is no QGuiApplication. Or, on Windows, no OpenGL, whose version
      Qt reads there without a look.
    """
    #  QSurfaceFormat qDefaultSurfaceFormat(bool antialias)
    QGuiApplication._refuseMissing('qDefaultSurfaceFormat')
    if sys.platform == 'win32':
      from . import QCustom3DLabel
      QCustom3DLabel._refuseNoOpenGL('qDefaultSurfaceFormat')
    return QSurfaceFormat._cuteOwning(Rituals.callFrom(
        'QtDataVisualization', 'ritual_cute_default_surface_format',
        antialias,
    ))


qDefaultSurfaceFormat = _Function.qDefaultSurfaceFormat
