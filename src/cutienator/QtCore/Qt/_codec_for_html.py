"""
Qt's function 'Qt::codecForHtml', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ...cute import CuteMixin, MetaCute
from ...occult import Rituals
from .. import QByteArray

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ...QtCore5Compat import QTextCodec


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(QByteArray)
  def codecForHtml(ba: QByteArray) -> QTextCodec:
    """
    Calls Qt's 'QTextCodec *Qt::codecForHtml(const QByteArray &ba)' of
    QtCore5Compat: the codec an HTML page names in its 'meta' line or shows
    by its first bytes; the one for Latin-1 where it does neither.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextcodec.html#codecForHtml-1

    Parameters
    ----------

    ba : QByteArray
      The page, or its beginning. Passed on as a value: Qt reads the C++
      QByteArray, which stays Python's own.

    Returns
    -------

    QTextCodec
      The codec, which Qt keeps owning.
    """
    from ...QtCore5Compat import QTextCodec
    #  QTextCodec *Qt::codecForHtml(const QByteArray &ba)
    address = Rituals.callFrom(
        'QtCore5Compat', 'ritual_cute_codec_for_html',
        CuteMixin._valueOf(ba),
    )
    return QTextCodec._cuteAt(address)


codecForHtml = _Function.codecForHtml
