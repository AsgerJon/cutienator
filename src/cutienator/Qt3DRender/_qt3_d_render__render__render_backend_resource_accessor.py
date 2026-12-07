"""
Qt3DRender::Render::RenderBackendResourceAccessor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/resourceaccessor_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::Render::RenderBackendResourceAccessor to be private:
#  it declares the class in a header it calls private. cutienator does not
#  care. Qt hands objects of the class out all the same, and a class we are
#  handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..Qt3DCore import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class RenderBackendResourceAccessor(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::Render::RenderBackendResourceAccessor: a
  plain Python object standing in front of one C++
  Qt3DRender::Render::RenderBackendResourceAccessor.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::RenderBackendResourceAccessor
  that has a ritual and that Python can call so far, 1 name in all:
  'accessResource'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::RenderBackendResourceAccessor::
    ~RenderBackendResourceAccessor()': the destructor: Python never removes a
    C++ Qt3DRender::Render::RenderBackendResourceAccessor.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::RenderBackendResourceAccessor is created at
    the first use, not by
    'Qt3DRender::Render::RenderBackendResourceAccessor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++
    Qt3DRender::Render::RenderBackendResourceAccessor.
  - A class of a program built on
    Qt3DRender::Render::RenderBackendResourceAccessor writes a function of
    '__virtual_functions__' in the shape of the cute function of its name.
    Where Qt hands text as C has it, it is handed a 'str'; where Qt hands
    memory, an address as a whole number, bytes as 'bytes', or memory to fill
    as a memoryview for the call alone; a number Qt takes back through its
    address it gives back after its result. See 'CuteMixin._turnHanded'.
  """

  #  The enums Qt writes inside
  #  Qt3DRender::Render::RenderBackendResourceAccessor, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class ResourceType(CuteNum):
    """
    The enum
    'Qt3DRender::Render::RenderBackendResourceAccessor::ResourceType' of Qt,
    with the 4 names Qt gives in it.
    """

    OGLTextureWrite = Kee[int](0)
    OGLTextureRead = Kee[int](1)
    OutputAttachment = Kee[int](2)
    EntityHandle = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::RenderBackendResourceAccessor'

  #  A C++ Qt3DRender::Render::RenderBackendResourceAccessor Python makes is
  #  of a Cute++ class, in which Python can take functions over. This ritual
  #  hands one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_Render_RenderBackendResourceAccessor'

  #  The functions Qt calls itself that
  #  Qt3DRender::Render::RenderBackendResourceAccessor is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'accessResource': (
          ('_ZN10Qt3DRender6Render29RenderBackendResourceAccessor14accessRe'
           'sourceENS1_12ResourceTypeEN8Qt3DCore7QNodeIdEPPvPP6QMutex',
           ('bool', 'number', ''),
           (
               ('int', 'enum',
                'Qt3DRender:Qt3DRender.Render.RenderBackendResourceAccessor.ResourceType'),
               ('address', 'value', 'Qt3DCore:Qt3DCore.QNodeId'),
               ('address', 'memory', ''),
               ('address', 'memory', ''),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::RenderBackendResourceAccessor::
    RenderBackendResourceAccessor()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-renderbackendresourceaccessor.html
    """
    #  Qt3DRender::Render::RenderBackendResourceAccessor::
    #      RenderBackendResourceAccessor()
    self._noteCreation(
        RenderBackendResourceAccessor, lambda: Rituals.callFrom(
            'Qt3DRender',
            'ritual_ZN10Qt3DRender6Render29RenderBackendResourceAccessorC1E'
            'v',
        ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(ResourceType, WAIT['Qt3DCore.QNodeId'], object, object)
  @abstract
  def accessResource(
      self,
      type: ResourceType,
      nodeId: Qt3DCore.QNodeId,
      handle: Optional[int],
      lock: Optional[int],
  ) -> bool:
    """
    Qt's 'bool
    Qt3DRender::Render::RenderBackendResourceAccessor::accessResource(
    ResourceType type, Qt3DCore::QNodeId nodeId, void **handle, QMutex
    **lock)', an abstract method: a class built on
    RenderBackendResourceAccessor writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-renderbackendresourceaccessor.html

    Parameters
    ----------

    type : ResourceType
      Passed on as its number.

    nodeId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.

    handle : Optional[int]
      The address Qt hands, a whole number, as a 'c_void_p' of ctypes holds
      it. None where Qt hands no address.

    lock : Optional[int]
      The address Qt hands, a whole number, as a 'c_void_p' of ctypes holds
      it. None where Qt hands no address.
    """
