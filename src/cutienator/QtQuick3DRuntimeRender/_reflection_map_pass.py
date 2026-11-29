"""
ReflectionMapPass binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderpass_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means ReflectionMapPass to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from . import QSSGRenderPass

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from . import QSSGLayerRenderData, QSSGRenderer
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSSGLayerRenderData = WAIT['QSSGLayerRenderData']
  QSSGRenderer = WAIT['QSSGRenderer']


class ReflectionMapPass(QSSGRenderPass):
  """
  The cute side of Qt's ReflectionMapPass: a plain Python object standing in
  front of one C++ ReflectionMapPass.

  It is built on the cute 'QSSGRenderPass', as Qt's ReflectionMapPass is
  built on Qt's QSSGRenderPass, and has everything that class has.

  C++ hands a ReflectionMapPass around as a copy, so every C++
  ReflectionMapPass behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's ReflectionMapPass that has a ritual and that Python
  can call so far, 3 names in all: 'renderPrep', 'passType', 'resetForFrame'.
  None can be made from Python: one comes out of a function of another class
  that gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'ReflectionMapPass::~ReflectionMapPass()': the destructor: Python
    removes its C++ ReflectionMapPass by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 6 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 leans on
  'ReflectionMapPass.

  What to expect
  --------------

  - The C++ ReflectionMapPass is created at the first use, not by
    'ReflectionMapPass(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a ReflectionMapPass back gives a copy the ritual made
    for Python, in a new cute ReflectionMapPass.
  - Each name of Qt's ReflectionMapPass that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'ReflectionMapPass'

  #  Qt's '~ReflectionMapPass()'. Naming it makes this a value class: Python
  #  owns every C++ ReflectionMapPass behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17ReflectionMapPassD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def passType(self) -> QSSGRenderPass.Type:
    """
    Calls Qt's 'Type ReflectionMapPass::passType() const'.

    Qt's own words: https://doc.qt.io/qt-6/reflectionmappass.html#passType

    Returns
    -------

    QSSGRenderPass.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSSGRenderPass.Type(number)' gives.
    """
    #  Type ReflectionMapPass::passType() const
    return QSSGRenderPass.Type(self.uglySide.call(
        'ritual_ZNK17ReflectionMapPass8passTypeEv',
    ))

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
    Qt's 'ReflectionMapPass::ReflectionMapPass()': leans on
    'ReflectionMapPass::renderPass(QSSGRenderer&)', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'ReflectionMapPass.__init__' has no cute function yet. Qt's "
        "'ReflectionMapPass::ReflectionMapPass()': leans on "
        "'ReflectionMapPass::renderPass(QSSGRenderer&)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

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

  @overload(QSSGRenderer, QSSGLayerRenderData)
  def renderPrep(
      self,
      renderer: QSSGRenderer,
      data: QSSGLayerRenderData,
  ) -> None:
    """
    Calls Qt's 'void ReflectionMapPass::renderPrep(QSSGRenderer &renderer,
    QSSGLayerRenderData &data)'.

    Qt's own words: https://doc.qt.io/qt-6/reflectionmappass.html#renderPrep

    Parameters
    ----------

    renderer : QSSGRenderer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    data : QSSGLayerRenderData
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void ReflectionMapPass::renderPrep(QSSGRenderer &renderer,
    #      QSSGLayerRenderData &data)
    self.uglySide.call(
        'ritual_ZN17ReflectionMapPass10renderPrepER12QSSGRendererR19QSSGLay'
        'erRenderData',
        self._addressOf(renderer), self._addressOf(data),
    )

  def resetForFrame(self) -> None:
    """
    Calls Qt's 'void ReflectionMapPass::resetForFrame()'.

    Qt's own words:
    https://doc.qt.io/qt-6/reflectionmappass.html#resetForFrame
    """
    #  void ReflectionMapPass::resetForFrame()
    self.uglySide.call('ritual_ZN17ReflectionMapPass13resetForFrameEv')
