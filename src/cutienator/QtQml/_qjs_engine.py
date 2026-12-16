"""
Qt's function 'qjsEngine', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QObject
from . import QJSEngine

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(QObject)
  def qjsEngine(object: QObject) -> Optional[QJSEngine]:
    """
    Calls Qt's 'QJSEngine *qjsEngine(const QObject *object)': the engine of
    JavaScript an object belongs to.

    Qt's own words:
    https://doc.qt.io/qt-6/qjsengine.html#qjsEngine

    Parameters
    ----------

    object : QObject
      Any object. None is refused: Qt reads it without looking. Passed on as
      the address of its C++ object, which Qt uses for the call alone.

    Returns
    -------

    Optional[QJSEngine]
      The cute object standing for it, or None where the object belongs to
      none, as one a program made.
    """
    #  QJSEngine *qjsEngine(const QObject *object)
    return QJSEngine._cuteAt(Rituals.callFrom(
        'QtQml', 'ritual_cute_qjs_engine', CuteMixin._lentAddressOf(object),
    ))


qjsEngine = _Function.qjsEngine
