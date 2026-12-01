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

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..Qt3DCore import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class RenderBackendResourceAccessor(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::Render::RenderBackendResourceAccessor: a
  plain Python object standing in front of one C++
  Qt3DRender::Render::RenderBackendResourceAccessor.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::RenderBackendResourceAccessor
  that has a ritual and that Python can call so far, 1 name in all:
  'accessResource'. None can be made from Python: one comes out of a function
  of another class that gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::RenderBackendResourceAccessor::
    ~RenderBackendResourceAccessor()': the destructor: Python never removes a
    C++ Qt3DRender::Render::RenderBackendResourceAccessor.

  What has no ritual
  ------------------

  1 of the 3 functions Qt declares: 1 the class is abstract, so C++ cannot
  make one, and the C++ class of ours does not fill in every function it
  leaves open.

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
  - Each name of Qt's Qt3DRender::Render::RenderBackendResourceAccessor that
    has no cute function yet, '__init__', holds a function that raises
    'NotImplementedError', and its docstring says why.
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

  #  The functions Qt calls itself that
  #  Qt3DRender::Render::RenderBackendResourceAccessor is the first to
  #  declare and that cannot be handed to Python yet, each as Qt declares it.
  #  A class of a program that writes one of them anew is refused, since Qt
  #  would never call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'accessResource': (
          'bool '
          'Qt3DRender::Render::RenderBackendResourceAccessor::accessResourc'
          'e(ResourceType, Qt3DCore::QNodeId, void **, QMutex **)',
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'Qt3DRender::Render::RenderBackendResourceAccessor::
    RenderBackendResourceAccessor()': the class is abstract, so C++ cannot
    make one, and the C++ class of ours does not fill in every function it
    leaves open.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.RenderBackendResourceAccessor.__init__' has no "
        "cute function yet. Qt's "
        "'Qt3DRender::Render::RenderBackendResourceAccessor::RenderBackendRe"
        "sourceAccessor()': the class is abstract, so C++ cannot make one, "
        "and the C++ class of ours does not fill in every function it "
        "leaves open.")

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
  def accessResource(
      self,
      type: ResourceType,
      nodeId: Qt3DCore.QNodeId,
      handle: object,
      lock: object,
  ) -> bool:
    """
    Calls Qt's 'bool
    Qt3DRender::Render::RenderBackendResourceAccessor::accessResource(
    ResourceType type, Qt3DCore::QNodeId nodeId, void **handle, QMutex
    **lock)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-renderbackendresourceaccessor.html

    Parameters
    ----------

    type : ResourceType
      Passed on as its number.

    nodeId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.

    handle : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    lock : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  bool
    #      Qt3DRender::Render::RenderBackendResourceAccessor::accessResource(
    #      ResourceType type, Qt3DCore::QNodeId nodeId, void **handle, QMutex
    #      **lock)
    handle = self._memoryOf(handle, ctypes.c_void_p, True)
    lock = self._memoryOf(lock, ctypes.c_void_p, True)
    return self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render29RenderBackendResourceAccessor14acces'
        'sResourceENS1_12ResourceTypeEN8Qt3DCore7QNodeIdEPPvPP6QMutex',
        type.value, self._valueOf(nodeId), handle[0], lock[0],
    )
