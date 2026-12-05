"""
QSGRootNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/qsgnode.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QList
from . import QSGNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGRootNode(QSGNode):
  """
  The cute side of Qt's QSGRootNode: a plain Python object standing in front
  of one C++ QSGRootNode.

  It is built on the cute 'QSGNode', as Qt's QSGRootNode is built on Qt's
  QSGNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGRootNode that has a ritual and that Python can
  call so far, 1 name in all: 'notifyNodeChange'. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's QSGRootNode that Python
  can read are attributes, 1 in all: 'm_renderers'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGRootNode::~QSGRootNode()': the destructor: Python never removes
    a C++ QSGRootNode.

  What to expect
  --------------

  - The C++ QSGRootNode is created at the first use, not by
    'QSGRootNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGRootNode.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGRootNode'

  #  A C++ QSGRootNode Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGRootNode'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGRootNode, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_renderers = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_renderers.GET
  def _getM_renderers(self) -> QList[QSGAbstractRenderer]:
    """
    Reads Qt's data member 'QList<QSGAbstractRenderer *>
    QSGRootNode::m_renderers' in place: what it gives stands for the member
    itself, and a change made through it changes this QSGRootNode. It keeps
    this object alive while it is held.
    """
    #  reads the data member QList<QSGAbstractRenderer *>
    #      QSGRootNode::m_renderers
    address = self._callAs(
        'QSGRootNode', 'ritual_get_11QSGRootNode11m_renderers',
    )
    from . import QSGAbstractRenderer
    return QList[QSGAbstractRenderer]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_renderers.SET
  def _setM_renderers(self, value: QList[QSGAbstractRenderer]) -> None:
    """
    Writes Qt's data member 'QList<QSGAbstractRenderer *>
    QSGRootNode::m_renderers'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QSGAbstractRenderer
    if isinstance(value, (list, tuple)):
      value = QList[QSGAbstractRenderer](value)
    if not isinstance(value, QList[QSGAbstractRenderer]):
      raise TypeException('m_renderers', value, QList[QSGAbstractRenderer])
    #  writes the data member QList<QSGAbstractRenderer *>
    #      QSGRootNode::m_renderers
    self._callAs(
        'QSGRootNode', 'ritual_set_11QSGRootNode11m_renderers',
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
    Notes what was given, for Qt's 'QSGRootNode::QSGRootNode()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsgrootnode.html#QSGRootNode
    """
    #  QSGRootNode::QSGRootNode()
    self._noteCreation(QSGRootNode, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN11QSGRootNodeC1Ev',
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

  @overload(QSGNode, QSGNode.DirtyState)
  @overload(NoneType, QSGNode.DirtyState)
  def notifyNodeChange(
      self,
      node: Optional[QSGNode],
      state: QSGNode.DirtyState,
  ) -> None:
    """
    Calls Qt's 'void QSGRootNode::notifyNodeChange(QSGNode *node, DirtyState
    state)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrootnode.html#notifyNodeChange

    Parameters
    ----------

    node : Optional[QSGNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    state : QSGNode.DirtyState
      Passed on as its number.
    """
    #  void QSGRootNode::notifyNodeChange(QSGNode *node, DirtyState state)
    self._callAs(
        'QSGRootNode',
        'ritual_ZN11QSGRootNode16notifyNodeChangeEP7QSGNode6QFlagsINS0_13Di'
        'rtyStateBitEE',
        self._addressOf(node, 'QSGNode'), state.value,
    )
