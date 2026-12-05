"""
QQuickShapeGenericNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickShapes/6.12.0/QtQuickShapes/private/qquickshapegenericrenderer_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickShapeGenericNode to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickShapeGenericNode(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickShapeGenericNode: a plain Python object
  standing in front of one C++ QQuickShapeGenericNode.

  What exists
  -----------

  No function of Qt's QQuickShapeGenericNode yet. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's QQuickShapeGenericNode
  that Python can read are attributes, 3 in all: 'm_fillNode',
  'm_strokeNode', 'm_next'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQuickShapeGenericNode is created at the first use, not by
    'QQuickShapeGenericNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickShapeGenericNode.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickShapeGenericNode'

  #  A C++ QQuickShapeGenericNode Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickShapeGenericNode'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickShapeGenericNode, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_fillNode = Field()
  m_strokeNode = Field()
  m_next = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_fillNode.GET
  def _getM_fillNode(self) -> Optional[QQuickShapeGenericStrokeFillNode]:
    """
    Reads Qt's data member 'QQuickShapeGenericStrokeFillNode *
    QQuickShapeGenericNode::m_fillNode'.
    """
    #  reads the data member QQuickShapeGenericStrokeFillNode *
    #      QQuickShapeGenericNode::m_fillNode
    address = self.uglySide.call(
        'ritual_get_22QQuickShapeGenericNode10m_fillNode',
    )
    from . import QQuickShapeGenericStrokeFillNode
    return QQuickShapeGenericStrokeFillNode._cuteAt(address)

  @m_strokeNode.GET
  def _getM_strokeNode(self) -> Optional[QQuickShapeGenericStrokeFillNode]:
    """
    Reads Qt's data member 'QQuickShapeGenericStrokeFillNode *
    QQuickShapeGenericNode::m_strokeNode'.
    """
    #  reads the data member QQuickShapeGenericStrokeFillNode *
    #      QQuickShapeGenericNode::m_strokeNode
    address = self.uglySide.call(
        'ritual_get_22QQuickShapeGenericNode12m_strokeNode',
    )
    from . import QQuickShapeGenericStrokeFillNode
    return QQuickShapeGenericStrokeFillNode._cuteAt(address)

  @m_next.GET
  def _getM_next(self) -> Optional[QQuickShapeGenericNode]:
    """
    Reads Qt's data member 'QQuickShapeGenericNode *
    QQuickShapeGenericNode::m_next'.
    """
    #  reads the data member QQuickShapeGenericNode *
    #      QQuickShapeGenericNode::m_next
    address = self.uglySide.call(
        'ritual_get_22QQuickShapeGenericNode6m_next',
    )
    return QQuickShapeGenericNode._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_fillNode.SET
  def _setM_fillNode(self, value: QQuickShapeGenericStrokeFillNode) -> None:
    """
    Writes Qt's data member 'QQuickShapeGenericStrokeFillNode *
    QQuickShapeGenericNode::m_fillNode'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickShapeGenericStrokeFillNode
    if not isinstance(value, (QQuickShapeGenericStrokeFillNode, NoneType)):
      raise TypeException(
          'm_fillNode', value, QQuickShapeGenericStrokeFillNode, NoneType)
    #  writes the data member QQuickShapeGenericStrokeFillNode *
    #      QQuickShapeGenericNode::m_fillNode
    self.uglySide.call(
        'ritual_set_22QQuickShapeGenericNode10m_fillNode',
        self._addressOf(value),
    )

  @m_strokeNode.SET
  def _setM_strokeNode(
      self,
      value: QQuickShapeGenericStrokeFillNode,
  ) -> None:
    """
    Writes Qt's data member 'QQuickShapeGenericStrokeFillNode *
    QQuickShapeGenericNode::m_strokeNode'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickShapeGenericStrokeFillNode
    if not isinstance(value, (QQuickShapeGenericStrokeFillNode, NoneType)):
      raise TypeException(
          'm_strokeNode', value, QQuickShapeGenericStrokeFillNode, NoneType)
    #  writes the data member QQuickShapeGenericStrokeFillNode *
    #      QQuickShapeGenericNode::m_strokeNode
    self.uglySide.call(
        'ritual_set_22QQuickShapeGenericNode12m_strokeNode',
        self._addressOf(value),
    )

  @m_next.SET
  def _setM_next(self, value: QQuickShapeGenericNode) -> None:
    """
    Writes Qt's data member 'QQuickShapeGenericNode *
    QQuickShapeGenericNode::m_next'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QQuickShapeGenericNode, NoneType)):
      raise TypeException('m_next', value, QQuickShapeGenericNode, NoneType)
    #  writes the data member QQuickShapeGenericNode *
    #      QQuickShapeGenericNode::m_next
    self.uglySide.call(
        'ritual_set_22QQuickShapeGenericNode6m_next', self._addressOf(value),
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
    Notes what was given, for Qt's
    'QQuickShapeGenericNode::QQuickShapeGenericNode()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapegenericnode.html#QQuickShapeGenericNode
    """
    #  QQuickShapeGenericNode::QQuickShapeGenericNode()
    self._noteCreation(QQuickShapeGenericNode, lambda: Rituals.callFrom(
        'QtQuickShapes', 'ritual_ZN22QQuickShapeGenericNodeC1Ev',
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
