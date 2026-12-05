"""
QQuickParticleDataHeapNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickParticles/6.12.0/QtQuickParticles/private/qquickparticlesystem_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickParticleDataHeapNode to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList, QSet


class QQuickParticleDataHeapNode(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickParticleDataHeapNode: a plain Python object
  standing in front of one C++ QQuickParticleDataHeapNode.

  C++ hands a QQuickParticleDataHeapNode around as a copy, so every C++
  QQuickParticleDataHeapNode behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QQuickParticleDataHeapNode yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QQuickParticleDataHeapNode that Python can read are attributes, 2 in all:
  'time', 'data'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickParticleDataHeapNode::~QQuickParticleDataHeapNode()': the
    destructor: Python removes its C++ QQuickParticleDataHeapNode by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QQuickParticleDataHeapNode is created at the first use, not by
    'QQuickParticleDataHeapNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickParticleDataHeapNode back gives a copy the
    ritual made for Python, in a new cute QQuickParticleDataHeapNode.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickParticleDataHeapNode'

  #  Qt's '~QQuickParticleDataHeapNode()'. Naming it makes this a value
  #  class: Python owns every C++ QQuickParticleDataHeapNode behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QQuickParticleDataHeapNodeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickParticleDataHeapNode, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  time = Field()
  data = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @time.GET
  def _getTime(self) -> int:
    """
    Reads Qt's data member 'int QQuickParticleDataHeapNode::time'.
    """
    #  reads the data member int QQuickParticleDataHeapNode::time
    return self.uglySide.call('ritual_get_26QQuickParticleDataHeapNode4time')

  @data.GET
  def _getData(self) -> QSet[QQuickParticleData]:
    """
    Reads Qt's data member 'QSet<QQuickParticleData *>
    QQuickParticleDataHeapNode::data' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickParticleDataHeapNode. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QQuickParticleData *>
    #      QQuickParticleDataHeapNode::data
    address = self.uglySide.call(
        'ritual_get_26QQuickParticleDataHeapNode4data',
    )
    from . import QQuickParticleData
    return QSet[QQuickParticleData]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @time.SET
  def _setTime(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickParticleDataHeapNode::time'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('time', value, int)
    #  writes the data member int QQuickParticleDataHeapNode::time
    self.uglySide.call('ritual_set_26QQuickParticleDataHeapNode4time', value)

  @data.SET
  def _setData(self, value: QSet[QQuickParticleData]) -> None:
    """
    Writes Qt's data member 'QSet<QQuickParticleData *>
    QQuickParticleDataHeapNode::data'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickParticleData
    if isinstance(value, (list, tuple)):
      value = QSet[QQuickParticleData](value)
    if not isinstance(value, QSet[QQuickParticleData]):
      raise TypeException('data', value, QSet[QQuickParticleData])
    #  writes the data member QSet<QQuickParticleData *>
    #      QQuickParticleDataHeapNode::data
    self.uglySide.call(
        'ritual_set_26QQuickParticleDataHeapNode4data', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickParticleDataHeapNode:
    """
    Gives a new QQuickParticleDataHeapNode made by Qt's copy constructor: a
    C++ QQuickParticleDataHeapNode of its own, which Python owns, holding
    what this one holds.
    """
    return QQuickParticleDataHeapNode(self)

  def __deepcopy__(self, memo: dict) -> QQuickParticleDataHeapNode:
    """As '__copy__': C++ copies a QQuickParticleDataHeapNode whole."""
    return QQuickParticleDataHeapNode(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickParticleDataHeapNode::QQuickParticleDataHeapNode()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticledataheapnode.html
    """
    #  QQuickParticleDataHeapNode::QQuickParticleDataHeapNode()
    self._noteCreation(QQuickParticleDataHeapNode, lambda: Rituals.callFrom(
        'QtQuickParticles', 'ritual_ZN26QQuickParticleDataHeapNodeC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuickParticleDataHeapNode) -> None:
    """
    Notes what was given, for Qt's
    'QQuickParticleDataHeapNode::QQuickParticleDataHeapNode(const
    QQuickParticleDataHeapNode &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparticledataheapnode.html

    Parameters
    ----------

    other : QQuickParticleDataHeapNode
      Passed on as a value: Qt reads the C++ QQuickParticleDataHeapNode,
      which stays Python's own.
    """
    #  QQuickParticleDataHeapNode::QQuickParticleDataHeapNode(const
    #      QQuickParticleDataHeapNode &other)
    self._noteCreation(QQuickParticleDataHeapNode, lambda: Rituals.callFrom(
        'QtQuickParticles', 'ritual_ZN26QQuickParticleDataHeapNodeC1ERKS_',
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


#  Qt's 'QList<QQuickParticleDataHeapNode>': the list of
#  QQuickParticleDataHeapNode, which 'QList[QQuickParticleDataHeapNode]'
#  gives. It is made here, so that there is one as soon as there can be a
#  QQuickParticleDataHeapNode.
QList.createSpecialization(
    QQuickParticleDataHeapNode, 'value',
    make='ritual_list_make_QQuickParticleDataHeapNode',
    add='ritual_list_add_QQuickParticleDataHeapNode',
    size='ritual_list_size_QQuickParticleDataHeapNode',
    at='ritual_list_at_QQuickParticleDataHeapNode',
    drop='ritual_list_drop_QQuickParticleDataHeapNode',
)
