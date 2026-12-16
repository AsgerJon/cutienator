"""
MessageHandling holds the function the messages of Qt go to.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import atexit
import ctypes
from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QMessageLogContext, QtMsgType

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Optional


class MessageHandling:
  """
  MessageHandling holds the one function of the program that
  'qInstallMessageHandler' was handed last, and the function of 'ctypes' C++
  calls for each message. You never use it: 'qInstallMessageHandler' does.

  C++ calls nothing of Python once Python ends: 'stop' runs before that.
  """

  #  The function of the program, or None.
  __message_handler__ = None  # type: Optional[Callable]
  #  What C++ calls, made as the first function is installed.
  __call_function__ = None  # type: Any

  @classmethod
  def install(cls, handler: Optional[Callable]) -> Optional[Callable]:
    """
    Puts a function in the place of the one there, and gives that.

    Parameters
    ----------

    handler : Optional[Callable]
      The function, or None for the way Qt writes messages by itself.

    Raises
    ------

    TypeException
      'handler' can not be called and is not None.
    """
    if handler is not None and not callable(handler):
      raise TypeException('handler', handler, type(None))
    before, cls.__message_handler__ = cls.__message_handler__, handler
    if handler is None:
      cls.stop()
    elif before is None:
      Rituals.callFrom(
          'QtCore', 'ritual_cute_q_install_message_handler',
          cls._getCallAddress())
    return before

  @classmethod
  def stop(cls) -> None:
    """Has the messages go the way Qt writes them by itself."""
    cls.__message_handler__ = None
    Rituals.callFrom('QtCore', 'ritual_cute_q_install_message_handler', None)

  @classmethod
  def _getCallAddress(cls) -> int:
    """Gives the address of the function C++ calls."""
    if cls.__call_function__ is None:
      text = ctypes.c_char_p
      cls.__call_function__ = ctypes.CFUNCTYPE(
          None, ctypes.c_int, text, ctypes.c_int, text, text,
          ctypes.c_void_p, ctypes.c_longlong)(cls._hear)
      atexit.register(cls.stop)
    return ctypes.cast(cls.__call_function__, ctypes.c_void_p).value

  @classmethod
  def _hear(
      cls,
      level: int,
      file: Optional[bytes],
      line: int,
      function: Optional[bytes],
      category: Optional[bytes],
      message: int,
      size: int,
  ) -> None:
    """What C++ calls with each message, on the thread it is made on. The
    texts are good for the length of the call, and copied. What the
    function of the program raises is kept for where Python next comes back
    from Qt."""
    handler = cls.__message_handler__
    if handler is None:
      return
    try:
      words = [None if one is None else one.decode('utf-8', 'replace')
               for one in (file, function, category)]
      context = QMessageLogContext(words[0], line, words[1], words[2])
      text = ctypes.string_at(message, size).decode('utf-8', 'replace')
      handler(QtMsgType(level), context, text)
    except BaseException as exception:
      Rituals.keepException(exception)
