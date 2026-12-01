"""
The namespace 'QtPrivate' of Qt, a package of 'cutienator.QtMultimedia':
what Qt writes inside it, under the names C++ has for it.

  from cutienator.QtMultimedia import QtPrivate
  QtPrivate.ScopedRTSanDisabler

A class is brought in the first time it is asked for.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.PackageGenerator. Changes made here are
#  lost.
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

from .._qt_private import QtPrivate as _Enums

#  The enums of the namespace, and the names of their
#  members, as names of the package itself, where C++ has
#  them: 'Qt.AlignLeft'.
globals().update({
    name: value for name, value in _Enums.__dict__.items()
    if not name.startswith('_')})

__all__ = (
    'ScopedRTSanDisabler',
    'QAutoResetEventEventFD',
    'QAutoResetEventPipe',
    'QDequeIODevice',
    'QIODeviceRingBufferWriterBase',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from .._qt_private__scoped_r_t_san_disabler import ScopedRTSanDisabler
  from .._qt_private__q_auto_reset_event_event_f_d import QAutoResetEventEventFD
  from .._qt_private__q_auto_reset_event_pipe import QAutoResetEventPipe
  from .._qt_private__q_deque_i_o_device import QDequeIODevice
  from .._qt_private__q_i_o_device_ring_buffer_writer_base import QIODeviceRingBufferWriterBase
else:
  #  Where each class is: the file in the folder of the part
  #  that is brought in the first time the class is asked for.
  __class_files__ = {
      'ScopedRTSanDisabler': '_qt_private__scoped_r_t_san_disabler',
      'QAutoResetEventEventFD': '_qt_private__q_auto_reset_event_event_f_d',
      'QAutoResetEventPipe': '_qt_private__q_auto_reset_event_pipe',
      'QDequeIODevice': '_qt_private__q_deque_i_o_device',
      'QIODeviceRingBufferWriterBase': '_qt_private__q_i_o_device_ring_buffer_writer_base',
  }
  #  The namespaces right inside this one, each a package.
  __space_packages__ = ()
  #  The same namespace in the other parts that write in it.
  __also_in__ = (
      '...QtConcurrent.QtPrivate',
      '...QtCore.QtPrivate',
      '...QtQuick.QtPrivate',
      '...QtRemoteObjects.QtPrivate',
  )


  def __getattr__(name: str) -> Any:
    """
    Brings in a class or a namespace of this namespace the first time it is
    asked for, as by 'QtPrivate.ScopedRTSanDisabler'. Python calls this for a
    name the package does not hold yet, and what it gives is kept here for
    the next time.

    Raises
    ------

    AttributeError
      The namespace has nothing of that name.
    """
    if name in __space_packages__:
      value = importlib.import_module('.%s' % name, __name__)
    elif name in __class_files__:
      module = importlib.import_module('..%s' % __class_files__[name], __name__)
      value = getattr(module, name)
    else:
      #  The same namespace in another part may hold it.
      for other in __also_in__:
        space = importlib.import_module(other, __name__)
        if name in space.__dir__():
          value = getattr(space, name)
          break
      else:
        infoSpec = """module '%s' has no attribute '%s'"""
        raise AttributeError(infoSpec % (__name__, name))
    globals()[name] = value
    return value


  def __dir__() -> List[str]:
    """Names everything of the namespace, brought in or not."""
    return [*__all__, *(
        name for name in _Enums.__dict__ if not name.startswith('_'))]
