"""
ZPrePassPass binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderpass_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means ZPrePassPass to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..QtCore import QList
from . import QSSGRenderPass

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class ZPrePassPass(QSSGRenderPass):
  """
  The cute side of Qt's ZPrePassPass: a plain Python object standing in front
  of one C++ ZPrePassPass.

  It is built on the cute 'QSSGRenderPass', as Qt's ZPrePassPass is built on
  Qt's QSSGRenderPass, and has everything that class has.

  C++ hands a ZPrePassPass around as a copy, so every C++ ZPrePassPass behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's ZPrePassPass that has a ritual and that Python can
  call so far, 2 names in all: 'passType', 'resetForFrame'. None can be made
  from Python: one comes out of a function of another class that gives one
  back. The data members of Qt's ZPrePassPass that Python can read are
  attributes, 4 in all: 'renderedDepthWriteObjects',
  'renderedOpaqueDepthPrepassObjects', 'ps', 'active'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'ZPrePassPass::~ZPrePassPass()': the destructor: Python removes its
    C++ ZPrePassPass by it, and has no other use for it.

  What has no ritual
  ------------------

  4 of the 7 functions Qt declares: 2 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 2 leans on
  'vtable for ZPrePassPass', which Qt's source does not mark for use from
  outside Qt and has no code for that could be taken.

  What to expect
  --------------

  - The C++ ZPrePassPass is created at the first use, not by
    'ZPrePassPass(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a ZPrePassPass back gives a copy the ritual made for
    Python, in a new cute ZPrePassPass.
  - Each name of Qt's ZPrePassPass that has no cute function yet, '__init__',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'ZPrePassPass'

  #  Qt's '~ZPrePassPass()'. Naming it makes this a value class: Python owns
  #  every C++ ZPrePassPass behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12ZPrePassPassD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's ZPrePassPass, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  renderedDepthWriteObjects = Field()
  renderedOpaqueDepthPrepassObjects = Field()
  ps = Field()
  active = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @renderedDepthWriteObjects.GET
  def _getRenderedDepthWriteObjects(
      self,
  ) -> QList[QSSGRenderableObjectHandle]:
    """
    Reads Qt's data member 'QSSGRenderableObjectList
    ZPrePassPass::renderedDepthWriteObjects' in place: what it gives stands
    for the member itself, and a change made through it changes this
    ZPrePassPass. It keeps this object alive while it is held.
    """
    #  reads the data member QSSGRenderableObjectList
    #      ZPrePassPass::renderedDepthWriteObjects
    address = self.uglySide.call(
        'ritual_get_12ZPrePassPass25renderedDepthWriteObjects',
    )
    from . import QSSGRenderableObjectHandle
    return QList[QSSGRenderableObjectHandle]._cuteInside(address, self)

  @renderedOpaqueDepthPrepassObjects.GET
  def _getRenderedOpaqueDepthPrepassObjects(
      self,
  ) -> QList[QSSGRenderableObjectHandle]:
    """
    Reads Qt's data member 'QSSGRenderableObjectList
    ZPrePassPass::renderedOpaqueDepthPrepassObjects' in place: what it gives
    stands for the member itself, and a change made through it changes this
    ZPrePassPass. It keeps this object alive while it is held.
    """
    #  reads the data member QSSGRenderableObjectList
    #      ZPrePassPass::renderedOpaqueDepthPrepassObjects
    address = self.uglySide.call(
        'ritual_get_12ZPrePassPass33renderedOpaqueDepthPrepassObjects',
    )
    from . import QSSGRenderableObjectHandle
    return QList[QSSGRenderableObjectHandle]._cuteInside(address, self)

  @ps.GET
  def _getPs(self) -> QSSGRhiGraphicsPipelineState:
    """
    Reads Qt's data member 'QSSGRhiGraphicsPipelineState ZPrePassPass::ps' in
    place: what it gives stands for the member itself, and a change made
    through it changes this ZPrePassPass. It keeps this object alive while it
    is held.
    """
    #  reads the data member QSSGRhiGraphicsPipelineState ZPrePassPass::ps
    address = self.uglySide.call('ritual_get_12ZPrePassPass2ps')
    from . import QSSGRhiGraphicsPipelineState
    return QSSGRhiGraphicsPipelineState._cuteInside(address, self)

  @active.GET
  def _getActive(self) -> bool:
    """
    Reads Qt's data member 'bool ZPrePassPass::active'.
    """
    #  reads the data member bool ZPrePassPass::active
    return self.uglySide.call('ritual_get_12ZPrePassPass6active')

  def passType(self) -> QSSGRenderPass.Type:
    """
    Calls Qt's 'Type ZPrePassPass::passType() const'.

    Qt's own words: https://doc.qt.io/qt-6/zprepasspass.html#passType

    Returns
    -------

    QSSGRenderPass.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSSGRenderPass.Type(number)' gives.
    """
    #  Type ZPrePassPass::passType() const
    return QSSGRenderPass.Type(self.uglySide.call(
        'ritual_ZNK12ZPrePassPass8passTypeEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @renderedDepthWriteObjects.SET
  def _setRenderedDepthWriteObjects(
      self,
      value: QList[QSSGRenderableObjectHandle],
  ) -> None:
    """
    Writes Qt's data member 'QSSGRenderableObjectList
    ZPrePassPass::renderedDepthWriteObjects'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSSGRenderableObjectHandle
    if isinstance(value, (list, tuple)):
      value = QList[QSSGRenderableObjectHandle](value)
    if not isinstance(value, QList[QSSGRenderableObjectHandle]):
      raise TypeException(
          'renderedDepthWriteObjects', value, QList[QSSGRenderableObjectHandle])
    #  writes the data member QSSGRenderableObjectList
    #      ZPrePassPass::renderedDepthWriteObjects
    self.uglySide.call(
        'ritual_set_12ZPrePassPass25renderedDepthWriteObjects',
        self._valueOf(value),
    )

  @renderedOpaqueDepthPrepassObjects.SET
  def _setRenderedOpaqueDepthPrepassObjects(
      self,
      value: QList[QSSGRenderableObjectHandle],
  ) -> None:
    """
    Writes Qt's data member 'QSSGRenderableObjectList
    ZPrePassPass::renderedOpaqueDepthPrepassObjects'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QSSGRenderableObjectHandle
    if isinstance(value, (list, tuple)):
      value = QList[QSSGRenderableObjectHandle](value)
    if not isinstance(value, QList[QSSGRenderableObjectHandle]):
      raise TypeException(
          'renderedOpaqueDepthPrepassObjects', value, QList[QSSGRenderableObjectHandle])
    #  writes the data member QSSGRenderableObjectList
    #      ZPrePassPass::renderedOpaqueDepthPrepassObjects
    self.uglySide.call(
        'ritual_set_12ZPrePassPass33renderedOpaqueDepthPrepassObjects',
        self._valueOf(value),
    )

  @ps.SET
  def _setPs(self, value: QSSGRhiGraphicsPipelineState) -> None:
    """
    Writes Qt's data member 'QSSGRhiGraphicsPipelineState ZPrePassPass::ps'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGRhiGraphicsPipelineState
    if not isinstance(value, QSSGRhiGraphicsPipelineState):
      raise TypeException('ps', value, QSSGRhiGraphicsPipelineState)
    #  writes the data member QSSGRhiGraphicsPipelineState ZPrePassPass::ps
    self.uglySide.call('ritual_set_12ZPrePassPass2ps', self._valueOf(value))

  @active.SET
  def _setActive(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool ZPrePassPass::active'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('active', value, bool)
    #  writes the data member bool ZPrePassPass::active
    self.uglySide.call('ritual_set_12ZPrePassPass6active', value)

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
    - Qt's 'ZPrePassPass::ZPrePassPass()': leans on 'vtable for
      ZPrePassPass', which Qt's source does not mark for use from outside Qt
      and has no code for that could be taken.
    - Qt's 'ZPrePassPass::ZPrePassPass(const ZPrePassPass &other)': leans on
      'vtable for ZPrePassPass', which Qt's source does not mark for use from
      outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'ZPrePassPass.__init__' has no cute function yet. Qt's "
        "'ZPrePassPass::ZPrePassPass()': leans on 'vtable for "
        "ZPrePassPass', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken. Qt's "
        "'ZPrePassPass::ZPrePassPass(const ZPrePassPass &other)': leans on "
        "'vtable for ZPrePassPass', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken.")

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

  def resetForFrame(self) -> None:
    """
    Calls Qt's 'void ZPrePassPass::resetForFrame()'.

    Qt's own words: https://doc.qt.io/qt-6/zprepasspass.html#resetForFrame
    """
    #  void ZPrePassPass::resetForFrame()
    self.uglySide.call('ritual_ZN12ZPrePassPass13resetForFrameEv')
