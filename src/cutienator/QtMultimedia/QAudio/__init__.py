"""
The namespace 'QAudio' of Qt, a package of 'cutienator.QtMultimedia':
what Qt writes inside it, under the names C++ has for it.

  from cutienator.QtMultimedia import QAudio
  QAudio.Error

A class is brought in the first time it is asked for.

Qt's function 'convertVolume', which belongs to no class, is
written by hand on 2026-12-16, and brought in as a class is.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.PackageGenerator. Changes made here are
#  lost.
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

__all__ = (
    'convertVolume',
    'Error',
    'State',
    'VolumeScale',
    'NoError',
    'OpenError',
    'IOError',
    'UnderrunError',
    'FatalError',
    'ActiveState',
    'SuspendedState',
    'StoppedState',
    'IdleState',
    'LinearVolumeScale',
    'CubicVolumeScale',
    'LogarithmicVolumeScale',
    'DecibelVolumeScale',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._error import Error
  from ._state import State
  from ._volume_scale import VolumeScale
  from ._convert_volume import convertVolume

  NoError = Error.NoError
  OpenError = Error.OpenError
  IOError = Error.IOError
  UnderrunError = Error.UnderrunError
  FatalError = Error.FatalError
  ActiveState = State.ActiveState
  SuspendedState = State.SuspendedState
  StoppedState = State.StoppedState
  IdleState = State.IdleState
  LinearVolumeScale = VolumeScale.LinearVolumeScale
  CubicVolumeScale = VolumeScale.CubicVolumeScale
  LogarithmicVolumeScale = VolumeScale.LogarithmicVolumeScale
  DecibelVolumeScale = VolumeScale.DecibelVolumeScale
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = 'QAudio'
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {
      'convertVolume': '_convert_volume',
  }
  #  Where each enumerating class is, the same way, and each name Qt has for
  #  the combinations of one.
  __enumerating_files__ = {
      'Error': '_error',
      'State': '_state',
      'VolumeScale': '_volume_scale',
  }
  #  The enumerating class of each member that C++ has as a name of this
  #  package itself, as 'Qt::AlignLeft' is the 'AlignLeft' of
  #  'Qt::AlignmentFlag'.
  __member_classes__ = {
      'NoError': 'Error',
      'OpenError': 'Error',
      'IOError': 'Error',
      'UnderrunError': 'Error',
      'FatalError': 'Error',
      'ActiveState': 'State',
      'SuspendedState': 'State',
      'StoppedState': 'State',
      'IdleState': 'State',
      'LinearVolumeScale': 'VolumeScale',
      'CubicVolumeScale': 'VolumeScale',
      'LogarithmicVolumeScale': 'VolumeScale',
      'DecibelVolumeScale': 'VolumeScale',
  }
  #  The namespaces right inside this package, each a package of its own.
  __space_packages__ = ()
  #  The same namespace in the other parts of Qt that write in it: a name
  #  this package does not hold is asked of theirs.
  __also_in__ = ()
  #  The name each class of the package goes by where it is not the name of
  #  its class statement, by its file and its qualified name, as a 'WAIT'
  #  names it; see 'MetaCute.getLateName'.
  __late_names__ = {}


  def __getattr__(name: str) -> Any:
    """
    Brings in a name of this package the first time it is asked for, as by
    'from cutienator.QtMultimedia.QAudio import Error'. Python calls this for
    a name the package does not hold yet. A class is brought in with its
    file, which brings in the files that class needs and no others. A
    namespace is a package of its own. A member of an enumerating class is
    taken from that class: C++ has it as a name of the package itself. What
    this gives is kept here for the next time.

    Raises
    ------

    AttributeError
      The package has nothing of that name.
    """
    if name in __space_packages__:
      value = importlib.import_module('.%s' % name, __name__)
    elif name in __class_files__:
      fileName = __class_files__[name]
      module = importlib.import_module('.%s' % fileName, __name__)
      value = getattr(module, name)
    elif name in __enumerating_files__:
      fileName = __enumerating_files__[name]
      module = importlib.import_module('.%s' % fileName, __name__)
      value = getattr(module, name)
    elif name in __member_classes__:
      value = getattr(__getattr__(__member_classes__[name]), name)
    else:
      #  The same namespace in another part may hold it.
      for other in __also_in__:
        space = importlib.import_module(other, __name__)
        if name in space.__dir__():
          value = getattr(space, name)
          break
      else:
        infoSpec = """module '%s' has no attribute '%s'"""
        raise AttributeError(infoSpec % (__name__, name)) from None
    globals()[name] = value
    return value


  def __dir__() -> List[str]:
    """Names everything of the package, brought in or not."""
    return [*__all__]
