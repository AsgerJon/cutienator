"""
QSGBatchRenderer::Element binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSGBatchRenderer::Element to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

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


class Element(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSGBatchRenderer::Element: a plain Python object
  standing in front of one C++ QSGBatchRenderer::Element.

  C++ hands a QSGBatchRenderer::Element around as a copy, so every C++
  QSGBatchRenderer::Element behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSGBatchRenderer::Element that has a ritual and that
  Python can call so far, 3 names in all: 'setNode', 'ensureBoundsValid',
  'computeBounds'. It can be made from Python, in 2 ways; see '__init__'. The
  data members of Qt's QSGBatchRenderer::Element that Python can read are
  attributes, 17 in all: 'node', 'batch', 'nextInBatch', 'root', 'bounds',
  'order', 'srb', 'ps', 'depthPostPassPs', 'boundsComputed',
  'boundsOutsideFloatRange', 'translateOnlyToRoot', 'removed', 'orphaned',
  'isRenderNode', 'isMaterialBlended', 'mutabilityGroup'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGBatchRenderer::Element::~Element()': the destructor: Python
    removes its C++ QSGBatchRenderer::Element by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ QSGBatchRenderer::Element is created at the first use, not by
    'QSGBatchRenderer::Element(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSGBatchRenderer::Element back gives a copy the
    ritual made for Python, in a new cute QSGBatchRenderer::Element.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGBatchRenderer::Element'

  #  Qt's '~QSGBatchRenderer::Element()'. Naming it makes this a value class:
  #  Python owns every C++ QSGBatchRenderer::Element behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN16QSGBatchRenderer7ElementD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGBatchRenderer::Element, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  node = Field()
  batch = Field()
  nextInBatch = Field()
  root = Field()
  bounds = Field()
  order = Field()
  srb = Field()
  ps = Field()
  depthPostPassPs = Field()
  boundsComputed = Field()
  boundsOutsideFloatRange = Field()
  translateOnlyToRoot = Field()
  removed = Field()
  orphaned = Field()
  isRenderNode = Field()
  isMaterialBlended = Field()
  mutabilityGroup = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @node.GET
  def _getNode(self) -> Optional[QSGGeometryNode]:
    """
    Reads Qt's data member 'QSGGeometryNode *
    QSGBatchRenderer::Element::node'.
    """
    #  reads the data member QSGGeometryNode *
    #      QSGBatchRenderer::Element::node
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer7Element4node',
    )
    from . import QSGGeometryNode
    return QSGGeometryNode._cuteAt(address)

  @batch.GET
  def _getBatch(self) -> Optional[QSGBatchRenderer.Batch]:
    """
    Reads Qt's data member 'QSGBatchRenderer::Batch *
    QSGBatchRenderer::Element::batch'.
    """
    #  reads the data member Batch * QSGBatchRenderer::Element::batch
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer7Element5batch',
    )
    return QSGBatchRenderer.Batch._cuteAt(address)

  @nextInBatch.GET
  def _getNextInBatch(self) -> Optional[Element]:
    """
    Reads Qt's data member 'QSGBatchRenderer::Element *
    QSGBatchRenderer::Element::nextInBatch'.
    """
    #  reads the data member Element * QSGBatchRenderer::Element::nextInBatch
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer7Element11nextInBatch',
    )
    return Element._cuteAt(address)

  @root.GET
  def _getRoot(self) -> Optional[QSGBatchRenderer.Node]:
    """
    Reads Qt's data member 'QSGBatchRenderer::Node *
    QSGBatchRenderer::Element::root'.
    """
    #  reads the data member Node * QSGBatchRenderer::Element::root
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer7Element4root',
    )
    return QSGBatchRenderer.Node._cuteAt(address)

  @bounds.GET
  def _getBounds(self) -> QSGBatchRenderer.Rect:
    """
    Reads Qt's data member 'QSGBatchRenderer::Rect
    QSGBatchRenderer::Element::bounds' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSGBatchRenderer::Element. It keeps this object alive while it is held.
    """
    #  reads the data member Rect QSGBatchRenderer::Element::bounds
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer7Element6bounds',
    )
    return QSGBatchRenderer.Rect._cuteInside(address, self)

  @order.GET
  def _getOrder(self) -> int:
    """
    Reads Qt's data member 'int QSGBatchRenderer::Element::order'.
    """
    #  reads the data member int QSGBatchRenderer::Element::order
    return self.uglySide.call('ritual_get_16QSGBatchRenderer7Element5order')

  @srb.GET
  def _getSrb(self) -> Optional[QRhiShaderResourceBindings]:
    """
    Reads Qt's data member 'QRhiShaderResourceBindings *
    QSGBatchRenderer::Element::srb'.
    """
    #  reads the data member QRhiShaderResourceBindings *
    #      QSGBatchRenderer::Element::srb
    address = self.uglySide.call('ritual_get_16QSGBatchRenderer7Element3srb')
    from ..QtGui import QRhiShaderResourceBindings
    return QRhiShaderResourceBindings._cuteAt(address)

  @ps.GET
  def _getPs(self) -> Optional[QRhiGraphicsPipeline]:
    """
    Reads Qt's data member 'QRhiGraphicsPipeline *
    QSGBatchRenderer::Element::ps'.
    """
    #  reads the data member QRhiGraphicsPipeline *
    #      QSGBatchRenderer::Element::ps
    address = self.uglySide.call('ritual_get_16QSGBatchRenderer7Element2ps')
    from ..QtGui import QRhiGraphicsPipeline
    return QRhiGraphicsPipeline._cuteAt(address)

  @depthPostPassPs.GET
  def _getDepthPostPassPs(self) -> Optional[QRhiGraphicsPipeline]:
    """
    Reads Qt's data member 'QRhiGraphicsPipeline *
    QSGBatchRenderer::Element::depthPostPassPs'.
    """
    #  reads the data member QRhiGraphicsPipeline *
    #      QSGBatchRenderer::Element::depthPostPassPs
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer7Element15depthPostPassPs',
    )
    from ..QtGui import QRhiGraphicsPipeline
    return QRhiGraphicsPipeline._cuteAt(address)

  @boundsComputed.GET
  def _getBoundsComputed(self) -> int:
    """
    Reads Qt's data member 'uint QSGBatchRenderer::Element::boundsComputed'.
    """
    #  reads the data member uint QSGBatchRenderer::Element::boundsComputed
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer7Element14boundsComputed',
    )

  @boundsOutsideFloatRange.GET
  def _getBoundsOutsideFloatRange(self) -> int:
    """
    Reads Qt's data member 'uint
    QSGBatchRenderer::Element::boundsOutsideFloatRange'.
    """
    #  reads the data member uint
    #      QSGBatchRenderer::Element::boundsOutsideFloatRange
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer7Element23boundsOutsideFloatRange',
    )

  @translateOnlyToRoot.GET
  def _getTranslateOnlyToRoot(self) -> int:
    """
    Reads Qt's data member 'uint
    QSGBatchRenderer::Element::translateOnlyToRoot'.
    """
    #  reads the data member uint
    #      QSGBatchRenderer::Element::translateOnlyToRoot
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer7Element19translateOnlyToRoot',
    )

  @removed.GET
  def _getRemoved(self) -> int:
    """
    Reads Qt's data member 'uint QSGBatchRenderer::Element::removed'.
    """
    #  reads the data member uint QSGBatchRenderer::Element::removed
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer7Element7removed',
    )

  @orphaned.GET
  def _getOrphaned(self) -> int:
    """
    Reads Qt's data member 'uint QSGBatchRenderer::Element::orphaned'.
    """
    #  reads the data member uint QSGBatchRenderer::Element::orphaned
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer7Element8orphaned',
    )

  @isRenderNode.GET
  def _getIsRenderNode(self) -> int:
    """
    Reads Qt's data member 'uint QSGBatchRenderer::Element::isRenderNode'.
    """
    #  reads the data member uint QSGBatchRenderer::Element::isRenderNode
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer7Element12isRenderNode',
    )

  @isMaterialBlended.GET
  def _getIsMaterialBlended(self) -> int:
    """
    Reads Qt's data member 'uint
    QSGBatchRenderer::Element::isMaterialBlended'.
    """
    #  reads the data member uint
    #      QSGBatchRenderer::Element::isMaterialBlended
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer7Element17isMaterialBlended',
    )

  @mutabilityGroup.GET
  def _getMutabilityGroup(self) -> int:
    """
    Reads Qt's data member 'uint QSGBatchRenderer::Element::mutabilityGroup'.
    """
    #  reads the data member uint QSGBatchRenderer::Element::mutabilityGroup
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer7Element15mutabilityGroup',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @node.SET
  def _setNode(self, value: QSGGeometryNode) -> None:
    """
    Writes Qt's data member 'QSGGeometryNode *
    QSGBatchRenderer::Element::node'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSGGeometryNode
    if not isinstance(value, (QSGGeometryNode, NoneType)):
      raise TypeException('node', value, QSGGeometryNode, NoneType)
    #  writes the data member QSGGeometryNode *
    #      QSGBatchRenderer::Element::node
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer7Element4node',
        self._addressOf(value, 'QSGGeometryNode'),
    )

  @batch.SET
  def _setBatch(self, value: QSGBatchRenderer.Batch) -> None:
    """
    Writes Qt's data member 'QSGBatchRenderer::Batch *
    QSGBatchRenderer::Element::batch'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QSGBatchRenderer.Batch, NoneType)):
      raise TypeException('batch', value, QSGBatchRenderer.Batch, NoneType)
    #  writes the data member Batch * QSGBatchRenderer::Element::batch
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer7Element5batch',
        self._addressOf(value),
    )

  @nextInBatch.SET
  def _setNextInBatch(self, value: Element) -> None:
    """
    Writes Qt's data member 'QSGBatchRenderer::Element *
    QSGBatchRenderer::Element::nextInBatch'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Element, NoneType)):
      raise TypeException('nextInBatch', value, Element, NoneType)
    #  writes the data member Element *
    #      QSGBatchRenderer::Element::nextInBatch
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer7Element11nextInBatch',
        self._addressOf(value),
    )

  @root.SET
  def _setRoot(self, value: QSGBatchRenderer.Node) -> None:
    """
    Writes Qt's data member 'QSGBatchRenderer::Node *
    QSGBatchRenderer::Element::root'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QSGBatchRenderer.Node, NoneType)):
      raise TypeException('root', value, QSGBatchRenderer.Node, NoneType)
    #  writes the data member Node * QSGBatchRenderer::Element::root
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer7Element4root', self._addressOf(value),
    )

  @bounds.SET
  def _setBounds(self, value: QSGBatchRenderer.Rect) -> None:
    """
    Writes Qt's data member 'QSGBatchRenderer::Rect
    QSGBatchRenderer::Element::bounds'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSGBatchRenderer.Rect):
      raise TypeException('bounds', value, QSGBatchRenderer.Rect)
    #  writes the data member Rect QSGBatchRenderer::Element::bounds
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer7Element6bounds', self._valueOf(value),
    )

  @order.SET
  def _setOrder(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSGBatchRenderer::Element::order'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('order', value, int)
    #  writes the data member int QSGBatchRenderer::Element::order
    self.uglySide.call('ritual_set_16QSGBatchRenderer7Element5order', value)

  @srb.SET
  def _setSrb(self, value: QRhiShaderResourceBindings) -> None:
    """
    Writes Qt's data member 'QRhiShaderResourceBindings *
    QSGBatchRenderer::Element::srb'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QRhiShaderResourceBindings
    if not isinstance(value, (QRhiShaderResourceBindings, NoneType)):
      raise TypeException('srb', value, QRhiShaderResourceBindings, NoneType)
    #  writes the data member QRhiShaderResourceBindings *
    #      QSGBatchRenderer::Element::srb
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer7Element3srb', self._addressOf(value),
    )

  @ps.SET
  def _setPs(self, value: QRhiGraphicsPipeline) -> None:
    """
    Writes Qt's data member 'QRhiGraphicsPipeline *
    QSGBatchRenderer::Element::ps'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QRhiGraphicsPipeline
    if not isinstance(value, (QRhiGraphicsPipeline, NoneType)):
      raise TypeException('ps', value, QRhiGraphicsPipeline, NoneType)
    #  writes the data member QRhiGraphicsPipeline *
    #      QSGBatchRenderer::Element::ps
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer7Element2ps', self._addressOf(value),
    )

  @depthPostPassPs.SET
  def _setDepthPostPassPs(self, value: QRhiGraphicsPipeline) -> None:
    """
    Writes Qt's data member 'QRhiGraphicsPipeline *
    QSGBatchRenderer::Element::depthPostPassPs'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiGraphicsPipeline
    if not isinstance(value, (QRhiGraphicsPipeline, NoneType)):
      raise TypeException(
          'depthPostPassPs', value, QRhiGraphicsPipeline, NoneType)
    #  writes the data member QRhiGraphicsPipeline *
    #      QSGBatchRenderer::Element::depthPostPassPs
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer7Element15depthPostPassPs',
        self._addressOf(value),
    )

  @boundsComputed.SET
  def _setBoundsComputed(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGBatchRenderer::Element::boundsComputed'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('boundsComputed', value, int)
    #  writes the data member uint QSGBatchRenderer::Element::boundsComputed
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer7Element14boundsComputed', value,
    )

  @boundsOutsideFloatRange.SET
  def _setBoundsOutsideFloatRange(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QSGBatchRenderer::Element::boundsOutsideFloatRange'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('boundsOutsideFloatRange', value, int)
    #  writes the data member uint
    #      QSGBatchRenderer::Element::boundsOutsideFloatRange
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer7Element23boundsOutsideFloatRange',
        value,
    )

  @translateOnlyToRoot.SET
  def _setTranslateOnlyToRoot(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QSGBatchRenderer::Element::translateOnlyToRoot'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('translateOnlyToRoot', value, int)
    #  writes the data member uint
    #      QSGBatchRenderer::Element::translateOnlyToRoot
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer7Element19translateOnlyToRoot', value,
    )

  @removed.SET
  def _setRemoved(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGBatchRenderer::Element::removed'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('removed', value, int)
    #  writes the data member uint QSGBatchRenderer::Element::removed
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer7Element7removed', value,
    )

  @orphaned.SET
  def _setOrphaned(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGBatchRenderer::Element::orphaned'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('orphaned', value, int)
    #  writes the data member uint QSGBatchRenderer::Element::orphaned
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer7Element8orphaned', value,
    )

  @isRenderNode.SET
  def _setIsRenderNode(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGBatchRenderer::Element::isRenderNode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isRenderNode', value, int)
    #  writes the data member uint QSGBatchRenderer::Element::isRenderNode
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer7Element12isRenderNode', value,
    )

  @isMaterialBlended.SET
  def _setIsMaterialBlended(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QSGBatchRenderer::Element::isMaterialBlended'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isMaterialBlended', value, int)
    #  writes the data member uint
    #      QSGBatchRenderer::Element::isMaterialBlended
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer7Element17isMaterialBlended', value,
    )

  @mutabilityGroup.SET
  def _setMutabilityGroup(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QSGBatchRenderer::Element::mutabilityGroup'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('mutabilityGroup', value, int)
    #  writes the data member uint QSGBatchRenderer::Element::mutabilityGroup
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer7Element15mutabilityGroup', value,
    )

  @overload(QSGGeometryNode)
  @overload(NoneType)
  def setNode(self, n: Optional[QSGGeometryNode]) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Element::setNode(QSGGeometryNode *n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-element.html#setNode

    Parameters
    ----------

    n : Optional[QSGGeometryNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGBatchRenderer::Element::setNode(QSGGeometryNode *n)
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer7Element7setNodeEP15QSGGeometryNode',
        self._addressOf(n, 'QSGGeometryNode'),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Element:
    """
    Gives a new QSGBatchRenderer::Element made by Qt's copy constructor: a
    C++ QSGBatchRenderer::Element of its own, which Python owns, holding what
    this one holds.
    """
    return Element(self)

  def __deepcopy__(self, memo: dict) -> Element:
    """As '__copy__': C++ copies a QSGBatchRenderer::Element whole."""
    return Element(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSGBatchRenderer::Element::Element()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-element.html#Element
    """
    #  QSGBatchRenderer::Element::Element()
    self._noteCreation(Element, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QSGBatchRenderer7ElementC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Element) -> None:
    """
    Notes what was given, for Qt's 'QSGBatchRenderer::Element::Element(const
    QSGBatchRenderer::Element &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-element.html#Element

    Parameters
    ----------

    other : Element
      Passed on as a value: Qt reads the C++ QSGBatchRenderer::Element, which
      stays Python's own.
    """
    #  QSGBatchRenderer::Element::Element(const QSGBatchRenderer::Element
    #      &other)
    self._noteCreation(Element, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QSGBatchRenderer7ElementC1ERKS0_',
        self._valueOf(other),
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

  def ensureBoundsValid(self) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Element::ensureBoundsValid()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-element.html#ensureBoundsValid
    """
    #  void QSGBatchRenderer::Element::ensureBoundsValid()
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer7Element17ensureBoundsValidEv',
    )

  def computeBounds(self) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Element::computeBounds()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-element.html#computeBounds
    """
    #  void QSGBatchRenderer::Element::computeBounds()
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer7Element13computeBoundsEv',
    )
