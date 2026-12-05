"""
QSGBatchRenderer::Batch binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSGBatchRenderer::Batch to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QSGBatchRenderer

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QSGGeometryNode
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSGGeometryNode = WAIT['QSGGeometryNode']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Batch(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSGBatchRenderer::Batch: a plain Python object
  standing in front of one C++ QSGBatchRenderer::Batch.

  What exists
  -----------

  Every function of Qt's QSGBatchRenderer::Batch that has a ritual and that
  Python can call so far, 7 names in all: 'geometryWasChanged',
  'isMaterialCompatible', 'invalidate', 'cleanupRemovedElements',
  'isTranslateOnlyToRoot', 'isSafeToBatch', 'init'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QSGBatchRenderer::Batch that Python can read are attributes, 18 in all:
  'first', 'root', 'positionAttribute', 'vertexCount', 'indexCount',
  'lastOrderInBatch', 'isOpaque', 'needsUpload', 'merged', 'isRenderNode',
  'ubufDataValid', 'needsPurge', 'uploadedThisFrame', 'vbo', 'ibo', 'ubuf',
  'clipState', 'blendConstant'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QSGBatchRenderer::Batch is created at the first use, not by
    'QSGBatchRenderer::Batch(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGBatchRenderer::Batch.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGBatchRenderer::Batch'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGBatchRenderer::Batch, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  first = Field()
  root = Field()
  positionAttribute = Field()
  vertexCount = Field()
  indexCount = Field()
  lastOrderInBatch = Field()
  isOpaque = Field()
  needsUpload = Field()
  merged = Field()
  isRenderNode = Field()
  ubufDataValid = Field()
  needsPurge = Field()
  uploadedThisFrame = Field()
  vbo = Field()
  ibo = Field()
  ubuf = Field()
  clipState = Field()
  blendConstant = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @first.GET
  def _getFirst(self) -> Optional[QSGBatchRenderer.Element]:
    """
    Reads Qt's data member 'QSGBatchRenderer::Element *
    QSGBatchRenderer::Batch::first'.
    """
    #  reads the data member Element * QSGBatchRenderer::Batch::first
    address = self.uglySide.call('ritual_get_16QSGBatchRenderer5Batch5first')
    return QSGBatchRenderer.Element._cuteAt(address)

  @root.GET
  def _getRoot(self) -> Optional[QSGBatchRenderer.Node]:
    """
    Reads Qt's data member 'QSGBatchRenderer::Node *
    QSGBatchRenderer::Batch::root'.
    """
    #  reads the data member Node * QSGBatchRenderer::Batch::root
    address = self.uglySide.call('ritual_get_16QSGBatchRenderer5Batch4root')
    return QSGBatchRenderer.Node._cuteAt(address)

  @positionAttribute.GET
  def _getPositionAttribute(self) -> int:
    """
    Reads Qt's data member 'int QSGBatchRenderer::Batch::positionAttribute'.
    """
    #  reads the data member int QSGBatchRenderer::Batch::positionAttribute
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer5Batch17positionAttribute',
    )

  @vertexCount.GET
  def _getVertexCount(self) -> int:
    """
    Reads Qt's data member 'int QSGBatchRenderer::Batch::vertexCount'.
    """
    #  reads the data member int QSGBatchRenderer::Batch::vertexCount
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer5Batch11vertexCount',
    )

  @indexCount.GET
  def _getIndexCount(self) -> int:
    """
    Reads Qt's data member 'int QSGBatchRenderer::Batch::indexCount'.
    """
    #  reads the data member int QSGBatchRenderer::Batch::indexCount
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer5Batch10indexCount',
    )

  @lastOrderInBatch.GET
  def _getLastOrderInBatch(self) -> int:
    """
    Reads Qt's data member 'int QSGBatchRenderer::Batch::lastOrderInBatch'.
    """
    #  reads the data member int QSGBatchRenderer::Batch::lastOrderInBatch
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer5Batch16lastOrderInBatch',
    )

  @isOpaque.GET
  def _getIsOpaque(self) -> int:
    """
    Reads Qt's data member 'uint QSGBatchRenderer::Batch::isOpaque'.
    """
    #  reads the data member uint QSGBatchRenderer::Batch::isOpaque
    return self.uglySide.call('ritual_get_16QSGBatchRenderer5Batch8isOpaque')

  @needsUpload.GET
  def _getNeedsUpload(self) -> int:
    """
    Reads Qt's data member 'uint QSGBatchRenderer::Batch::needsUpload'.
    """
    #  reads the data member uint QSGBatchRenderer::Batch::needsUpload
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer5Batch11needsUpload',
    )

  @merged.GET
  def _getMerged(self) -> int:
    """
    Reads Qt's data member 'uint QSGBatchRenderer::Batch::merged'.
    """
    #  reads the data member uint QSGBatchRenderer::Batch::merged
    return self.uglySide.call('ritual_get_16QSGBatchRenderer5Batch6merged')

  @isRenderNode.GET
  def _getIsRenderNode(self) -> int:
    """
    Reads Qt's data member 'uint QSGBatchRenderer::Batch::isRenderNode'.
    """
    #  reads the data member uint QSGBatchRenderer::Batch::isRenderNode
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer5Batch12isRenderNode',
    )

  @ubufDataValid.GET
  def _getUbufDataValid(self) -> int:
    """
    Reads Qt's data member 'uint QSGBatchRenderer::Batch::ubufDataValid'.
    """
    #  reads the data member uint QSGBatchRenderer::Batch::ubufDataValid
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer5Batch13ubufDataValid',
    )

  @needsPurge.GET
  def _getNeedsPurge(self) -> int:
    """
    Reads Qt's data member 'uint QSGBatchRenderer::Batch::needsPurge'.
    """
    #  reads the data member uint QSGBatchRenderer::Batch::needsPurge
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer5Batch10needsPurge',
    )

  @uploadedThisFrame.GET
  def _getUploadedThisFrame(self) -> int:
    """
    Reads Qt's data member 'uint QSGBatchRenderer::Batch::uploadedThisFrame'.
    """
    #  reads the data member uint QSGBatchRenderer::Batch::uploadedThisFrame
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer5Batch17uploadedThisFrame',
    )

  @vbo.GET
  def _getVbo(self) -> QSGBatchRenderer.Buffer:
    """
    Reads Qt's data member 'QSGBatchRenderer::Buffer
    QSGBatchRenderer::Batch::vbo' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSGBatchRenderer::Batch. It keeps this object alive while it is held.
    """
    #  reads the data member Buffer QSGBatchRenderer::Batch::vbo
    address = self.uglySide.call('ritual_get_16QSGBatchRenderer5Batch3vbo')
    return QSGBatchRenderer.Buffer._cuteInside(address, self)

  @ibo.GET
  def _getIbo(self) -> QSGBatchRenderer.Buffer:
    """
    Reads Qt's data member 'QSGBatchRenderer::Buffer
    QSGBatchRenderer::Batch::ibo' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSGBatchRenderer::Batch. It keeps this object alive while it is held.
    """
    #  reads the data member Buffer QSGBatchRenderer::Batch::ibo
    address = self.uglySide.call('ritual_get_16QSGBatchRenderer5Batch3ibo')
    return QSGBatchRenderer.Buffer._cuteInside(address, self)

  @ubuf.GET
  def _getUbuf(self) -> Optional[QRhiBuffer]:
    """
    Reads Qt's data member 'QRhiBuffer * QSGBatchRenderer::Batch::ubuf'.
    """
    #  reads the data member QRhiBuffer * QSGBatchRenderer::Batch::ubuf
    address = self.uglySide.call('ritual_get_16QSGBatchRenderer5Batch4ubuf')
    from ..QtGui import QRhiBuffer
    return QRhiBuffer._cuteAt(address)

  @clipState.GET
  def _getClipState(self) -> QSGBatchRenderer.ClipState:
    """
    Reads Qt's data member 'QSGBatchRenderer::ClipState
    QSGBatchRenderer::Batch::clipState' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSGBatchRenderer::Batch. It keeps this object alive while it is held.
    """
    #  reads the data member ClipState QSGBatchRenderer::Batch::clipState
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer5Batch9clipState',
    )
    return QSGBatchRenderer.ClipState._cuteInside(address, self)

  @blendConstant.GET
  def _getBlendConstant(self) -> QColor:
    """
    Reads Qt's data member 'QColor QSGBatchRenderer::Batch::blendConstant' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSGBatchRenderer::Batch. It keeps this object
    alive while it is held.
    """
    #  reads the data member QColor QSGBatchRenderer::Batch::blendConstant
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer5Batch13blendConstant',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @overload(WAIT['QSGBatchRenderer.Element'])
  @overload(NoneType)
  def isMaterialCompatible(
      self,
      e: Optional[QSGBatchRenderer.Element],
  ) -> QSGBatchRenderer.BatchCompatibility:
    """
    Calls Qt's 'BatchCompatibility
    QSGBatchRenderer::Batch::isMaterialCompatible(Element *e) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-batch.html#isMaterialCompatible

    Parameters
    ----------

    e : Optional[QSGBatchRenderer.Element]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QSGBatchRenderer.BatchCompatibility
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSGBatchRenderer.BatchCompatibility(number)' gives.
    """
    #  BatchCompatibility
    #      QSGBatchRenderer::Batch::isMaterialCompatible(Element *e) const
    return QSGBatchRenderer.BatchCompatibility(self.uglySide.call(
        'ritual_ZNK16QSGBatchRenderer5Batch20isMaterialCompatibleEPNS_7Elem'
        'entE',
        self._addressOf(e),
    ))

  def isTranslateOnlyToRoot(self) -> bool:
    """
    Calls Qt's 'bool QSGBatchRenderer::Batch::isTranslateOnlyToRoot() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-batch.html#isTranslateOnlyToRoot
    """
    #  bool QSGBatchRenderer::Batch::isTranslateOnlyToRoot() const
    return self.uglySide.call(
        'ritual_ZNK16QSGBatchRenderer5Batch21isTranslateOnlyToRootEv',
    )

  def isSafeToBatch(self) -> bool:
    """
    Calls Qt's 'bool QSGBatchRenderer::Batch::isSafeToBatch() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-batch.html#isSafeToBatch
    """
    #  bool QSGBatchRenderer::Batch::isSafeToBatch() const
    return self.uglySide.call(
        'ritual_ZNK16QSGBatchRenderer5Batch13isSafeToBatchEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @first.SET
  def _setFirst(self, value: QSGBatchRenderer.Element) -> None:
    """
    Writes Qt's data member 'QSGBatchRenderer::Element *
    QSGBatchRenderer::Batch::first'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QSGBatchRenderer.Element, NoneType)):
      raise TypeException('first', value, QSGBatchRenderer.Element, NoneType)
    #  writes the data member Element * QSGBatchRenderer::Batch::first
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer5Batch5first', self._addressOf(value),
    )

  @root.SET
  def _setRoot(self, value: QSGBatchRenderer.Node) -> None:
    """
    Writes Qt's data member 'QSGBatchRenderer::Node *
    QSGBatchRenderer::Batch::root'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QSGBatchRenderer.Node, NoneType)):
      raise TypeException('root', value, QSGBatchRenderer.Node, NoneType)
    #  writes the data member Node * QSGBatchRenderer::Batch::root
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer5Batch4root', self._addressOf(value),
    )

  @positionAttribute.SET
  def _setPositionAttribute(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSGBatchRenderer::Batch::positionAttribute'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('positionAttribute', value, int)
    #  writes the data member int QSGBatchRenderer::Batch::positionAttribute
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer5Batch17positionAttribute', value,
    )

  @vertexCount.SET
  def _setVertexCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSGBatchRenderer::Batch::vertexCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('vertexCount', value, int)
    #  writes the data member int QSGBatchRenderer::Batch::vertexCount
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer5Batch11vertexCount', value,
    )

  @indexCount.SET
  def _setIndexCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSGBatchRenderer::Batch::indexCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('indexCount', value, int)
    #  writes the data member int QSGBatchRenderer::Batch::indexCount
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer5Batch10indexCount', value,
    )

  @lastOrderInBatch.SET
  def _setLastOrderInBatch(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSGBatchRenderer::Batch::lastOrderInBatch'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastOrderInBatch', value, int)
    #  writes the data member int QSGBatchRenderer::Batch::lastOrderInBatch
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer5Batch16lastOrderInBatch', value,
    )

  @isOpaque.SET
  def _setIsOpaque(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGBatchRenderer::Batch::isOpaque'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isOpaque', value, int)
    #  writes the data member uint QSGBatchRenderer::Batch::isOpaque
    self.uglySide.call('ritual_set_16QSGBatchRenderer5Batch8isOpaque', value)

  @needsUpload.SET
  def _setNeedsUpload(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGBatchRenderer::Batch::needsUpload'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('needsUpload', value, int)
    #  writes the data member uint QSGBatchRenderer::Batch::needsUpload
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer5Batch11needsUpload', value,
    )

  @merged.SET
  def _setMerged(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGBatchRenderer::Batch::merged'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('merged', value, int)
    #  writes the data member uint QSGBatchRenderer::Batch::merged
    self.uglySide.call('ritual_set_16QSGBatchRenderer5Batch6merged', value)

  @isRenderNode.SET
  def _setIsRenderNode(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGBatchRenderer::Batch::isRenderNode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isRenderNode', value, int)
    #  writes the data member uint QSGBatchRenderer::Batch::isRenderNode
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer5Batch12isRenderNode', value,
    )

  @ubufDataValid.SET
  def _setUbufDataValid(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGBatchRenderer::Batch::ubufDataValid'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('ubufDataValid', value, int)
    #  writes the data member uint QSGBatchRenderer::Batch::ubufDataValid
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer5Batch13ubufDataValid', value,
    )

  @needsPurge.SET
  def _setNeedsPurge(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGBatchRenderer::Batch::needsPurge'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('needsPurge', value, int)
    #  writes the data member uint QSGBatchRenderer::Batch::needsPurge
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer5Batch10needsPurge', value,
    )

  @uploadedThisFrame.SET
  def _setUploadedThisFrame(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QSGBatchRenderer::Batch::uploadedThisFrame'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('uploadedThisFrame', value, int)
    #  writes the data member uint QSGBatchRenderer::Batch::uploadedThisFrame
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer5Batch17uploadedThisFrame', value,
    )

  @vbo.SET
  def _setVbo(self, value: QSGBatchRenderer.Buffer) -> None:
    """
    Writes Qt's data member 'QSGBatchRenderer::Buffer
    QSGBatchRenderer::Batch::vbo'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSGBatchRenderer.Buffer):
      raise TypeException('vbo', value, QSGBatchRenderer.Buffer)
    #  writes the data member Buffer QSGBatchRenderer::Batch::vbo
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer5Batch3vbo', self._valueOf(value),
    )

  @ibo.SET
  def _setIbo(self, value: QSGBatchRenderer.Buffer) -> None:
    """
    Writes Qt's data member 'QSGBatchRenderer::Buffer
    QSGBatchRenderer::Batch::ibo'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSGBatchRenderer.Buffer):
      raise TypeException('ibo', value, QSGBatchRenderer.Buffer)
    #  writes the data member Buffer QSGBatchRenderer::Batch::ibo
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer5Batch3ibo', self._valueOf(value),
    )

  @ubuf.SET
  def _setUbuf(self, value: QRhiBuffer) -> None:
    """
    Writes Qt's data member 'QRhiBuffer * QSGBatchRenderer::Batch::ubuf'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiBuffer
    if not isinstance(value, (QRhiBuffer, NoneType)):
      raise TypeException('ubuf', value, QRhiBuffer, NoneType)
    #  writes the data member QRhiBuffer * QSGBatchRenderer::Batch::ubuf
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer5Batch4ubuf', self._addressOf(value),
    )

  @clipState.SET
  def _setClipState(self, value: QSGBatchRenderer.ClipState) -> None:
    """
    Writes Qt's data member 'QSGBatchRenderer::ClipState
    QSGBatchRenderer::Batch::clipState'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QSGBatchRenderer.ClipState):
      raise TypeException('clipState', value, QSGBatchRenderer.ClipState)
    #  writes the data member ClipState QSGBatchRenderer::Batch::clipState
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer5Batch9clipState',
        self._valueOf(value),
    )

  @blendConstant.SET
  def _setBlendConstant(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QSGBatchRenderer::Batch::blendConstant'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('blendConstant', value, QColor)
    #  writes the data member QColor QSGBatchRenderer::Batch::blendConstant
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer5Batch13blendConstant',
        self._valueOf(value),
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSGBatchRenderer::Batch::Batch()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsgbatchrenderer-batch.html#Batch
    """
    #  QSGBatchRenderer::Batch::Batch()
    self._noteCreation(Batch, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QSGBatchRenderer5BatchC1Ev',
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

  @overload(QSGGeometryNode)
  @overload(NoneType)
  def geometryWasChanged(self, gn: Optional[QSGGeometryNode]) -> bool:
    """
    Calls Qt's 'bool
    QSGBatchRenderer::Batch::geometryWasChanged(QSGGeometryNode *gn)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-batch.html#geometryWasChanged

    Parameters
    ----------

    gn : Optional[QSGGeometryNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QSGBatchRenderer::Batch::geometryWasChanged(QSGGeometryNode *gn)
    return self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer5Batch18geometryWasChangedEP15QSGGeomet'
        'ryNode',
        self._addressOf(gn, 'QSGGeometryNode'),
    )

  def invalidate(self) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Batch::invalidate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-batch.html#invalidate
    """
    #  void QSGBatchRenderer::Batch::invalidate()
    self.uglySide.call('ritual_ZN16QSGBatchRenderer5Batch10invalidateEv')

  def cleanupRemovedElements(self) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Batch::cleanupRemovedElements()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-batch.html#cleanupRemovedElements
    """
    #  void QSGBatchRenderer::Batch::cleanupRemovedElements()
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer5Batch22cleanupRemovedElementsEv',
    )

  def init(self) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Batch::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgbatchrenderer-batch.html#init
    """
    #  void QSGBatchRenderer::Batch::init()
    self.uglySide.call('ritual_ZN16QSGBatchRenderer5Batch4initEv')
