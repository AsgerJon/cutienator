"""
Qt's function 'qFormatLogMessage', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QMessageLogContext, QtMsgType


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(QtMsgType, QMessageLogContext, str)
  def qFormatLogMessage(
      type: QtMsgType,
      context: QMessageLogContext,
      message: str,
  ) -> str:
    """
    Calls Qt's 'QString qFormatLogMessage(QtMsgType type, const
    QMessageLogContext &context, const QString &message)': gives a message in
    the form 'qSetMessagePattern' set, for a function
    'qInstallMessageHandler' was handed.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlogging.html#qFormatLogMessage

    Parameters
    ----------

    type : QtMsgType
      Passed on as its number.

    context : QMessageLogContext
      Passed on as a value: Qt reads the C++ QMessageLogContext, which stays
      Python's own.

    message : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      What Qt would write.
    """
    #  QString qFormatLogMessage(QtMsgType type, const QMessageLogContext
    #      &context, const QString &message)
    return Rituals.callFrom(
        'QtCore', 'ritual_cute_q_format_log_message', type.value,
        CuteMixin._valueOf(context), message,
    )


qFormatLogMessage = _Function.qFormatLogMessage
