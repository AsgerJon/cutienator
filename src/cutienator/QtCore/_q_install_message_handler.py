"""
Qt's function 'qInstallMessageHandler', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ..cute import MetaCute
from ..occult import Rituals
from ._message_handling import MessageHandling

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, Optional


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(object)
  def qInstallMessageHandler(handler: object) -> Optional[Callable]:
    """
    Calls Qt's 'QtMessageHandler qInstallMessageHandler(QtMessageHandler
    handler)': has every message of Qt go to a function.

    The function is handed the level of the message, a QtMsgType, where it
    came from, a QMessageLogContext, and the text:

      def note(type: QtMsgType, context: QMessageLogContext, text: str):
        log.append((type, context.category, text))

      qInstallMessageHandler(note)

    The messages of 'qDebug' and its like come there, and Qt's own warnings.
    Qt calls it on whatever thread the message is made. What it raises is
    raised where Python next comes back from Qt. A message made inside of it
    goes the way Qt sends them by itself. 'qInstallMessageHandler(None)'
    takes it away, and so does the end of Python.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlogging.html#qInstallMessageHandler

    Parameters
    ----------

    handler : object
      The function, or None.

    Returns
    -------

    Optional[Callable]
      The function that was there before, or None where the messages went the
      way Qt sends them by itself.

    Raises
    ------

    TypeException
      'handler' can not be called and is not None.
    """
    #  QtMessageHandler qInstallMessageHandler(QtMessageHandler handler)
    return MessageHandling.install(handler)


qInstallMessageHandler = _Function.qInstallMessageHandler
