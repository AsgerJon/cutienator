"""
Qt's function 'qDefaultSurfaceFormat', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ..cute import MetaCute
from ..QtGui import QGuiApplication, QSurfaceFormat


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(bool)
  def qDefaultSurfaceFormat(antialias: bool) -> QSurfaceFormat:
    """
    Qt's 'QSurfaceFormat qDefaultSurfaceFormat(bool antialias)', of
    'QtGraphs/qutils.h': the format of the surface a graph draws on, for
    'QSurfaceFormat.setDefaultFormat'. Qt writes it in its header: it is
    'QQuick3D::idealSurfaceFormat(8)', or without the 8, and so it is here.
    Qt's documentation has called it deprecated since 6.9, for
    'QQuick3D.idealSurfaceFormat' itself.

    Qt's own words:
    https://doc.qt.io/qt-6/qtgraphs3d.html#qDefaultSurfaceFormat

    Parameters
    ----------

    antialias : bool
      Whether edges are smoothed, by 8 samples for each point.

    Returns
    -------

    QSurfaceFormat
      A new cute QSurfaceFormat around the copy Qt gave back. Python owns it.

    Raises
    ------

    RuntimeError
      There is no QGuiApplication, which Qt asks without a look.
    """
    #  QSurfaceFormat qDefaultSurfaceFormat(bool antialias)
    from ..QtQuick3D import QQuick3D
    QGuiApplication._refuseMissing('qDefaultSurfaceFormat')
    if antialias:
      return QQuick3D.idealSurfaceFormat(8)
    return QQuick3D.idealSurfaceFormat()


qDefaultSurfaceFormat = _Function.qDefaultSurfaceFormat
