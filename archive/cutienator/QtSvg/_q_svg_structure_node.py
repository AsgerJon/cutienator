"""
QSvgStructureNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSvg/6.12.0/QtSvg/private/qsvgstructure_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QSvgStructureNode to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QSvgNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QRectF
  from ..QtGui import QPainter
  from . import QSvgDocument, QSvgExtraStates
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainter = WAIT['QPainter']
  QSvgDocument = WAIT['QSvgDocument']
  QSvgExtraStates = WAIT['QSvgExtraStates']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSvgStructureNode(QSvgNode):
  """
  The cute side of Qt's QSvgStructureNode: a plain Python object standing in
  front of one C++ QSvgStructureNode.

  It is built on the cute 'QSvgNode', as Qt's QSvgStructureNode is built on
  Qt's QSvgNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSvgStructureNode that has a ritual and that Python
  can call so far, 5 names in all: 'addChild', 'internalBounds',
  'decoratedInternalBounds', 'previousSiblingNode', 'releaseDescendants'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QSvgStructureNode that Python can read are attributes, 1 in all:
  'm_recursing'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSvgStructureNode::~QSvgStructureNode()': the destructor: Python
    never removes a C++ QSvgStructureNode.
  - Qt's 'const std::list<std::unique_ptr<QSvgNode>>
    &QSvgStructureNode::renderers() const': gives
    'std::list<std::unique_ptr<QSvgNode>>', which has no cute class yet.

  What to expect
  --------------

  - The C++ QSvgStructureNode is created at the first use, not by
    'QSvgStructureNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSvgStructureNode.
  - Each name of Qt's QSvgStructureNode that has no cute function yet,
    'renderers', holds a function that raises 'NotImplementedError', and its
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
  __qt_class__ = 'QSvgStructureNode'

  #  What C++ makes a QSvgStructureNode of, unasked, where a
  #  QSvgStructureNode is taken: the one argument of each constructor Qt does
  #  not declare 'explicit'. A call given one of these where a
  #  QSvgStructureNode is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QSvgNode',)

  #  A C++ QSvgStructureNode Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSvgStructureNode'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSvgStructureNode, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_recursing = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_recursing.GET
  def _getM_recursing(self) -> bool:
    """
    Reads Qt's data member 'bool QSvgStructureNode::m_recursing'.
    """
    #  reads the data member bool QSvgStructureNode::m_recursing
    return self.uglySide.call('ritual_get_17QSvgStructureNode11m_recursing')

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def internalBounds(
      self,
      p: Optional[QPainter],
      states: QSvgExtraStates,
  ) -> QRectF:
    """
    Calls Qt's 'QRectF QSvgStructureNode::internalBounds(QPainter *p,
    QSvgExtraStates &states) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgstructurenode.html#internalBounds

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QSvgStructureNode::internalBounds(QPainter *p, QSvgExtraStates
    #      &states) const
    ritual = (
        'ritual_ZNK17QSvgStructureNode14internalBoundsEP8QPainterR15QSvgExt'
        'raStates')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK17QSvgStructureNode14internalBoundsEP8QPainterR15Q'
          'SvgExtraStates')
    address = self.uglySide.call(
        ritual, self._addressOf(p), self._addressOf(states),
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def decoratedInternalBounds(
      self,
      p: Optional[QPainter],
      states: QSvgExtraStates,
  ) -> QRectF:
    """
    Calls Qt's 'QRectF QSvgStructureNode::decoratedInternalBounds(QPainter
    *p, QSvgExtraStates &states) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgstructurenode.html#decoratedInternalBounds

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QSvgStructureNode::decoratedInternalBounds(QPainter *p,
    #      QSvgExtraStates &states) const
    ritual = (
        'ritual_ZNK17QSvgStructureNode23decoratedInternalBoundsEP8QPainterR'
        '15QSvgExtraStates')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK17QSvgStructureNode23decoratedInternalBoundsEP8QPa'
          'interR15QSvgExtraStates')
    address = self.uglySide.call(
        ritual, self._addressOf(p), self._addressOf(states),
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  @overload(QSvgNode)
  @overload(NoneType)
  def previousSiblingNode(self, n: Optional[QSvgNode]) -> Optional[QSvgNode]:
    """
    Calls Qt's 'QSvgNode *QSvgStructureNode::previousSiblingNode(QSvgNode *n)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgstructurenode.html#previousSiblingNode

    Parameters
    ----------

    n : Optional[QSvgNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSvgNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSvgNode *QSvgStructureNode::previousSiblingNode(QSvgNode *n) const
    address = self.uglySide.call(
        'ritual_ZNK17QSvgStructureNode19previousSiblingNodeEP8QSvgNode',
        self._addressOf(n),
    )
    return QSvgNode._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_recursing.SET
  def _setM_recursing(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSvgStructureNode::m_recursing'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_recursing', value, bool)
    #  writes the data member bool QSvgStructureNode::m_recursing
    self.uglySide.call('ritual_set_17QSvgStructureNode11m_recursing', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSvgNode)
  @overload(NoneType)
  def __init__(self, parent: Optional[QSvgNode]) -> None:
    """
    Notes what was given, for Qt's
    'QSvgStructureNode::QSvgStructureNode(QSvgNode *parent)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgstructurenode.html#QSvgStructureNode

    Parameters
    ----------

    parent : Optional[QSvgNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QSvgStructureNode::QSvgStructureNode(QSvgNode *parent)
    self._noteCreation(QSvgStructureNode, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN17QSvgStructureNodeC1EP8QSvgNode',
        self._addressOf(parent),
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

  @overload(QSvgDocument, QSvgNode, str)
  @overload(QSvgDocument, NoneType, str)
  @overload(NoneType, QSvgNode, str)
  @overload(NoneType, NoneType, str)
  def addChild(
      self,
      doc: Optional[QSvgDocument],
      child: Optional[QSvgNode],
      id: str,
  ) -> None:
    """
    Calls Qt's 'void QSvgStructureNode::addChild(QSvgDocument *doc,
    std::unique_ptr<QSvgNode> child, const QString &id)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgstructurenode.html#addChild

    Parameters
    ----------

    doc : Optional[QSvgDocument]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    child : Optional[QSvgNode]
      Handed over to Qt, which owns the object from here on, as a
      std::unique_ptr<QSvgNode> of C++; Python must have owned it alone. None
      is passed on as no object.

    id : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QSvgStructureNode::addChild(QSvgDocument *doc,
    #      std::unique_ptr<QSvgNode> child, const QString &id)
    self.uglySide.call(
        'ritual_ZN17QSvgStructureNode8addChildEP12QSvgDocumentSt10unique_pt'
        'rI8QSvgNodeSt14default_deleteIS3_EERK7QString',
        self._addressOf(doc), self._addressOf(child), id,
    )

  def releaseDescendants(self) -> None:
    """
    Calls Qt's 'void QSvgStructureNode::releaseDescendants()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgstructurenode.html#releaseDescendants
    """
    #  void QSvgStructureNode::releaseDescendants()
    self.uglySide.call('ritual_ZN17QSvgStructureNode18releaseDescendantsEv')

  @staticmethod
  def renderers(*__, **_) -> Never:
    """
    Qt's 'const std::list<std::unique_ptr<QSvgNode>>
    &QSvgStructureNode::renderers() const': gives
    'std::list<std::unique_ptr<QSvgNode>>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSvgStructureNode.renderers' has no cute function yet. Qt's "
        "'const std::list<std::unique_ptr<QSvgNode>> "
        "&QSvgStructureNode::renderers() const': gives "
        "'std::list<std::unique_ptr<QSvgNode>>', which has no cute class "
        "yet.")
