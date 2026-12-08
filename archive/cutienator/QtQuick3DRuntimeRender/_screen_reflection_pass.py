"""
ScreenReflectionPass binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderpass_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means ScreenReflectionPass to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QList
from . import QSSGRenderPass

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QSSGLayerRenderData, QSSGRenderer
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSSGLayerRenderData = WAIT['QSSGLayerRenderData']
  QSSGRenderer = WAIT['QSSGRenderer']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ScreenReflectionPass(QSSGRenderPass):
  """
  The cute side of Qt's ScreenReflectionPass: a plain Python object standing
  in front of one C++ ScreenReflectionPass.

  It is built on the cute 'QSSGRenderPass', as Qt's ScreenReflectionPass is
  built on Qt's QSSGRenderPass, and has everything that class has.

  C++ hands a ScreenReflectionPass around as a copy, so every C++
  ScreenReflectionPass behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's ScreenReflectionPass that has a ritual and that
  Python can call so far, 3 names in all: 'renderPrep', 'passType',
  'resetForFrame'. None can be made from Python: one comes out of a function
  of another class that gives one back. The data members of Qt's
  ScreenReflectionPass that Python can read are attributes, 3 in all:
  'sortedScreenTextureObjects', 'rhiScreenTexture', 'ps'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'ScreenReflectionPass::~ScreenReflectionPass()': the destructor:
    Python removes its C++ ScreenReflectionPass by it, and has no other use
    for it.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 2 leans on 'ScreenReflectionPass; 1 Qt's
  library has no name for it, and its code in Qt's source does not compile
  apart from its file.

  What to expect
  --------------

  - The C++ ScreenReflectionPass is created at the first use, not by
    'ScreenReflectionPass(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a ScreenReflectionPass back gives a copy the ritual
    made for Python, in a new cute ScreenReflectionPass.
  - Each name of Qt's ScreenReflectionPass that has no cute function yet,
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
  __qt_class__ = 'ScreenReflectionPass'

  #  Qt's '~ScreenReflectionPass()'. Naming it makes this a value class:
  #  Python owns every C++ ScreenReflectionPass behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20ScreenReflectionPassD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's ScreenReflectionPass, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  sortedScreenTextureObjects = Field()
  rhiScreenTexture = Field()
  ps = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sortedScreenTextureObjects.GET
  def _getSortedScreenTextureObjects(
      self,
  ) -> QList[QSSGRenderableObjectHandle]:
    """
    Reads Qt's data member 'QSSGRenderableObjectList
    ScreenReflectionPass::sortedScreenTextureObjects' in place: what it gives
    stands for the member itself, and a change made through it changes this
    ScreenReflectionPass. It keeps this object alive while it is held.
    """
    #  reads the data member QSSGRenderableObjectList
    #      ScreenReflectionPass::sortedScreenTextureObjects
    address = self.uglySide.call(
        'ritual_get_20ScreenReflectionPass26sortedScreenTextureObjects',
    )
    from . import QSSGRenderableObjectHandle
    return QList[QSSGRenderableObjectHandle]._cuteInside(address, self)

  @rhiScreenTexture.GET
  def _getRhiScreenTexture(self) -> Optional[QSSGRhiRenderableTexture]:
    """
    Reads Qt's data member 'const QSSGRhiRenderableTexture *
    ScreenReflectionPass::rhiScreenTexture'.
    """
    #  reads the data member const QSSGRhiRenderableTexture *
    #      ScreenReflectionPass::rhiScreenTexture
    address = self.uglySide.call(
        'ritual_get_20ScreenReflectionPass16rhiScreenTexture',
    )
    from . import QSSGRhiRenderableTexture
    return QSSGRhiRenderableTexture._cuteAt(address)

  @ps.GET
  def _getPs(self) -> QSSGRhiGraphicsPipelineState:
    """
    Reads Qt's data member 'QSSGRhiGraphicsPipelineState
    ScreenReflectionPass::ps' in place: what it gives stands for the member
    itself, and a change made through it changes this ScreenReflectionPass.
    It keeps this object alive while it is held.
    """
    #  reads the data member QSSGRhiGraphicsPipelineState
    #      ScreenReflectionPass::ps
    address = self.uglySide.call('ritual_get_20ScreenReflectionPass2ps')
    from . import QSSGRhiGraphicsPipelineState
    return QSSGRhiGraphicsPipelineState._cuteInside(address, self)

  def passType(self) -> QSSGRenderPass.Type:
    """
    Calls Qt's 'Type ScreenReflectionPass::passType() const'.

    Qt's own words: https://doc.qt.io/qt-6/screenreflectionpass.html#passType

    Returns
    -------

    QSSGRenderPass.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSSGRenderPass.Type(number)' gives.
    """
    #  Type ScreenReflectionPass::passType() const
    return QSSGRenderPass.Type(self.uglySide.call(
        'ritual_ZNK20ScreenReflectionPass8passTypeEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sortedScreenTextureObjects.SET
  def _setSortedScreenTextureObjects(
      self,
      value: QList[QSSGRenderableObjectHandle],
  ) -> None:
    """
    Writes Qt's data member 'QSSGRenderableObjectList
    ScreenReflectionPass::sortedScreenTextureObjects'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QSSGRenderableObjectHandle
    if isinstance(value, (list, tuple)):
      value = QList[QSSGRenderableObjectHandle](value)
    if not isinstance(value, QList[QSSGRenderableObjectHandle]):
      raise TypeException(
          'sortedScreenTextureObjects', value, QList[QSSGRenderableObjectHandle])
    #  writes the data member QSSGRenderableObjectList
    #      ScreenReflectionPass::sortedScreenTextureObjects
    self.uglySide.call(
        'ritual_set_20ScreenReflectionPass26sortedScreenTextureObjects',
        self._valueOf(value),
    )

  @rhiScreenTexture.SET
  def _setRhiScreenTexture(self, value: QSSGRhiRenderableTexture) -> None:
    """
    Writes Qt's data member 'const QSSGRhiRenderableTexture *
    ScreenReflectionPass::rhiScreenTexture'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSSGRhiRenderableTexture
    if not isinstance(value, (QSSGRhiRenderableTexture, NoneType)):
      raise TypeException(
          'rhiScreenTexture', value, QSSGRhiRenderableTexture, NoneType)
    #  writes the data member const QSSGRhiRenderableTexture *
    #      ScreenReflectionPass::rhiScreenTexture
    self.uglySide.call(
        'ritual_set_20ScreenReflectionPass16rhiScreenTexture',
        self._addressOf(value),
    )

  @ps.SET
  def _setPs(self, value: QSSGRhiGraphicsPipelineState) -> None:
    """
    Writes Qt's data member 'QSSGRhiGraphicsPipelineState
    ScreenReflectionPass::ps'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QSSGRhiGraphicsPipelineState
    if not isinstance(value, QSSGRhiGraphicsPipelineState):
      raise TypeException('ps', value, QSSGRhiGraphicsPipelineState)
    #  writes the data member QSSGRhiGraphicsPipelineState
    #      ScreenReflectionPass::ps
    self.uglySide.call(
        'ritual_set_20ScreenReflectionPass2ps', self._valueOf(value),
    )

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
    - Qt's 'ScreenReflectionPass::ScreenReflectionPass()': leans on
      'ScreenReflectionPass::renderPass(QSSGRenderer&)', which Qt's source
      does not mark for use from outside Qt and has no code for that could be
      taken.
    - Qt's 'ScreenReflectionPass::ScreenReflectionPass(const
      ScreenReflectionPass &other)': leans on
      'ScreenReflectionPass::renderPass(QSSGRenderer&)', which Qt's source
      does not mark for use from outside Qt and has no code for that could be
      taken.
    """
    raise NotImplementedError(
        "'ScreenReflectionPass.__init__' has no cute function yet. Qt's "
        "'ScreenReflectionPass::ScreenReflectionPass()': leans on "
        "'ScreenReflectionPass::renderPass(QSSGRenderer&)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken. Qt's "
        "'ScreenReflectionPass::ScreenReflectionPass(const "
        "ScreenReflectionPass &other)': leans on "
        "'ScreenReflectionPass::renderPass(QSSGRenderer&)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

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
    Calls Qt's 'void ScreenReflectionPass::renderPrep(QSSGRenderer &renderer,
    QSSGLayerRenderData &data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/screenreflectionpass.html#renderPrep

    Parameters
    ----------

    renderer : QSSGRenderer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    data : QSSGLayerRenderData
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void ScreenReflectionPass::renderPrep(QSSGRenderer &renderer,
    #      QSSGLayerRenderData &data)
    self.uglySide.call(
        'ritual_ZN20ScreenReflectionPass10renderPrepER12QSSGRendererR19QSSG'
        'LayerRenderData',
        self._addressOf(renderer), self._addressOf(data),
    )

  def resetForFrame(self) -> None:
    """
    Calls Qt's 'void ScreenReflectionPass::resetForFrame()'.

    Qt's own words:
    https://doc.qt.io/qt-6/screenreflectionpass.html#resetForFrame
    """
    #  void ScreenReflectionPass::resetForFrame()
    self.uglySide.call('ritual_ZN20ScreenReflectionPass13resetForFrameEv')
