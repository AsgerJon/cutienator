"""
What the classes of Qt Quick 3D's extensions share to look before Qt does:
an id of Qt Quick 3D is the address of an object of the scene, and Qt reads
what is there without a look. So each id a program hands over is asked for
first, among the nodes of the scene Qt is drawing and of the objects of the
program ids were asked of. And a whole number for a data member of a struct
is looked at, as C++ would cut it down.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException

from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any

#  The part of Qt whose target file has the rituals.
PART = 'QtQuick3DRuntimeRender'

#  The bits of the type of an object of a scene that say what it is, the
#  numbers of 'QSSGRenderGraphObject.BaseType'.
NODE = 0x1000
CAMERA = 0x4000
RESOURCE = 0x10000
MATERIAL = 0x20000

#  Qt's type 'Skin', which has the bit of a material and is none: Qt draws
#  nothing with one, and reads what it made for it all the same.
_SKIN = 0x30004

#  What each bit says, for the words of an error.
_CALLED = {
    NODE: 'node', CAMERA: 'camera', RESOURCE: 'resource',
    MATERIAL: 'material',
}


def dataAddress(frameData: Any) -> int:
  """
  Gives the address of the C++ object of a QSSGFrameData, where Qt is in the
  call it was handed for, on this thread.

  Raises
  ------

  RuntimeError
    The call is over, or another thread asks: Qt draws on, and what the
    frame data names may be gone at any time.
  """
  address = frameData.uglySide.getAddress()
  if Rituals.callFrom(PART, 'ritual_cute_frame_data_is_here', address):
    return address
  infoSpec = """This QSSGFrameData is Qt's for one call of an extension, on
  the thread Qt draws on, and is used by another thread."""
  raise RuntimeError(' '.join(infoSpec.split()))


def sceneNumber(function: str, identifier: Any, bit: int) -> int:
  """
  Gives the number of an id of an object of a scene, once that object is
  known to be there. 'Invalid' passes: Qt looks for that one itself.

  Parameters
  ----------

  function : str
    The function the id is for, for the words of the error.

  identifier : Any
    The id: a member of QSSGNodeId, QSSGCameraId or QSSGResourceId.

  bit : int
    What the object has to be, one of the numbers above.

  Raises
  ------

  ValueError
    No object of a scene has the id now, or one of another sort has it.
  """
  number = identifier.value
  if not number:
    return number
  found = Rituals.callFrom(PART, 'ritual_cute_render_id_type', number)
  if found & bit and not (bit == MATERIAL and found == _SKIN):
    return number
  name = type(identifier).__name__
  if found:
    infoSpec = """%s takes the id of a %s, and the %s it was handed is of
    something else."""
    info = infoSpec % (function, _CALLED[bit], name)
  else:
    infoSpec = """%s was handed a %s that nothing in the scene has now. Qt
    gives an object a new one as it draws it anew, so ask for it in each
    call: 'QQuick3DExtensionHelpers' gives that of an object of the
    program, and 'QSSGFrameData' those of the scene."""
    info = infoSpec % (function, name)
  raise ValueError(' '.join(info.split()))


def wholeNumber(name: str, value: Any) -> int:
  """
  Gives a number for a data member of the type 'int' of C++, once it is known
  to hold it.

  Parameters
  ----------

  name : str
    The name of the data member, for the words of the error.

  value : Any
    What the program gives.

  Raises
  ------

  TypeException
    It is no 'int'.

  ValueError
    C++ would read it as another number, 2 ** 31 as -2 ** 31.
  """
  if isinstance(value, bool) or not isinstance(value, int):
    raise TypeException(name, value, int)
  if -2147483648 <= value <= 2147483647:
    return value
  infoSpec = "'%s' is from -2147483648 to 2147483647, and cannot be %d."
  raise ValueError(infoSpec % (name, value))


def preparedNumber(function: str, identifier: Any, address: int) -> int:
  """
  Gives the number of an id of a preparation, once Qt is known to have given
  it in this frame. 'Invalid' passes: Qt looks for that one itself.

  Parameters
  ----------

  function : str
    The function the id is for, for the words of the error.

  identifier : Any
    The id: a member of QSSGPrepContextId, QSSGRenderablesId or
    QSSGPrepResultId.

  address : int
    The address of the frame data the id is used with.

  Raises
  ------

  ValueError
    Qt gave no such id in this frame for this scene.
  """
  number = identifier.value
  if not number:
    return number
  if Rituals.callFrom(
      PART, 'ritual_cute_render_is_prepared', number, address):
    return number
  infoSpec = """%s was handed a %s of another frame or another scene. Each is
  good for the frame it was given in: begin with
  'QSSGRenderHelpers.prepareForRender' in every 'prepareData'."""
  info = infoSpec % (function, type(identifier).__name__)
  raise ValueError(' '.join(info.split()))
