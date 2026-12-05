"""
Qt3DRender::QShaderGraph binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qshadergraph_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::QShaderGraph to be private: it declares the class in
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
from ..QtCore import QList, QStringList
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QUuid


class QShaderGraph(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::QShaderGraph: a plain Python object
  standing in front of one C++ Qt3DRender::QShaderGraph.

  C++ hands a Qt3DRender::QShaderGraph around as a copy, so every C++
  Qt3DRender::QShaderGraph behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QShaderGraph that has a ritual and that
  Python can call so far, 7 names in all: 'addNode', 'removeNode', 'nodes',
  'addEdge', 'removeEdge', 'edges', 'createStatements'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DRender::QShaderGraph that Python can read are attributes, 2 in all:
  'm_nodes', 'm_edges'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::QShaderGraph::~QShaderGraph()': the destructor: Python
    removes its C++ Qt3DRender::QShaderGraph by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ Qt3DRender::QShaderGraph is created at the first use, not by
    'Qt3DRender::QShaderGraph(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::QShaderGraph back gives a copy the ritual
    made for Python, in a new cute Qt3DRender::QShaderGraph.
  """

  #  The classes Qt writes inside Qt3DRender::QShaderGraph, each a class in
  #  here as in C++.

  class Edge(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's Qt3DRender::QShaderGraph::Edge: a plain Python
    object standing in front of one C++ Qt3DRender::QShaderGraph::Edge.

    C++ hands a Qt3DRender::QShaderGraph::Edge around as a copy, so every C++
    Qt3DRender::QShaderGraph::Edge behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's Qt3DRender::QShaderGraph::Edge yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    Qt3DRender::QShaderGraph::Edge that Python can read are attributes, 5 in
    all: 'layers', 'sourceNodeUuid', 'sourcePortName', 'targetNodeUuid',
    'targetPortName'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'Qt3DRender::QShaderGraph::Edge::~Edge()': the destructor: Python
      removes its C++ Qt3DRender::QShaderGraph::Edge by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ Qt3DRender::QShaderGraph::Edge is created at the first use, not
      by 'Qt3DRender::QShaderGraph::Edge(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a Qt3DRender::QShaderGraph::Edge back gives a copy
      the ritual made for Python, in a new cute
      Qt3DRender::QShaderGraph::Edge.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'Qt3DRender::QShaderGraph::Edge'

    #  Qt's '~Qt3DRender::QShaderGraph::Edge()'. Naming it makes this a value
    #  class: Python owns every C++ Qt3DRender::QShaderGraph::Edge behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN10Qt3DRender12QShaderGraph4EdgeD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's Qt3DRender::QShaderGraph::Edge, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    layers = Field()
    sourceNodeUuid = Field()
    sourcePortName = Field()
    targetNodeUuid = Field()
    targetPortName = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @layers.GET
    def _getLayers(self) -> QStringList:
      """
      Reads Qt's data member 'QStringList
      Qt3DRender::QShaderGraph::Edge::layers' in place: what it gives stands
      for the member itself, and a change made through it changes this
      Qt3DRender::QShaderGraph::Edge. It keeps this object alive while it is
      held.
      """
      #  reads the data member QStringList
      #      Qt3DRender::QShaderGraph::Edge::layers
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender12QShaderGraph4Edge6layers',
      )
      return QStringList._cuteInside(address, self)

    @sourceNodeUuid.GET
    def _getSourceNodeUuid(self) -> QUuid:
      """
      Reads Qt's data member 'QUuid
      Qt3DRender::QShaderGraph::Edge::sourceNodeUuid' in place: what it gives
      stands for the member itself, and a change made through it changes this
      Qt3DRender::QShaderGraph::Edge. It keeps this object alive while it is
      held.
      """
      #  reads the data member QUuid
      #      Qt3DRender::QShaderGraph::Edge::sourceNodeUuid
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender12QShaderGraph4Edge14sourceNodeUuid',
      )
      from ..QtCore import QUuid
      return QUuid._cuteInside(address, self)

    @sourcePortName.GET
    def _getSourcePortName(self) -> str:
      """
      Reads Qt's data member 'QString
      Qt3DRender::QShaderGraph::Edge::sourcePortName'.
      """
      #  reads the data member QString
      #      Qt3DRender::QShaderGraph::Edge::sourcePortName
      return self.uglySide.call(
          'ritual_get_10Qt3DRender12QShaderGraph4Edge14sourcePortName',
      )

    @targetNodeUuid.GET
    def _getTargetNodeUuid(self) -> QUuid:
      """
      Reads Qt's data member 'QUuid
      Qt3DRender::QShaderGraph::Edge::targetNodeUuid' in place: what it gives
      stands for the member itself, and a change made through it changes this
      Qt3DRender::QShaderGraph::Edge. It keeps this object alive while it is
      held.
      """
      #  reads the data member QUuid
      #      Qt3DRender::QShaderGraph::Edge::targetNodeUuid
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender12QShaderGraph4Edge14targetNodeUuid',
      )
      from ..QtCore import QUuid
      return QUuid._cuteInside(address, self)

    @targetPortName.GET
    def _getTargetPortName(self) -> str:
      """
      Reads Qt's data member 'QString
      Qt3DRender::QShaderGraph::Edge::targetPortName'.
      """
      #  reads the data member QString
      #      Qt3DRender::QShaderGraph::Edge::targetPortName
      return self.uglySide.call(
          'ritual_get_10Qt3DRender12QShaderGraph4Edge14targetPortName',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @layers.SET
    def _setLayers(self, value: QStringList) -> None:
      """
      Writes Qt's data member 'QStringList
      Qt3DRender::QShaderGraph::Edge::layers'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QStringList(value)
      if not isinstance(value, QStringList):
        raise TypeException('layers', value, QStringList)
      #  writes the data member QStringList
      #      Qt3DRender::QShaderGraph::Edge::layers
      self.uglySide.call(
          'ritual_set_10Qt3DRender12QShaderGraph4Edge6layers',
          self._valueOf(value),
      )

    @sourceNodeUuid.SET
    def _setSourceNodeUuid(self, value: QUuid) -> None:
      """
      Writes Qt's data member 'QUuid
      Qt3DRender::QShaderGraph::Edge::sourceNodeUuid'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QUuid
      if not isinstance(value, QUuid):
        raise TypeException('sourceNodeUuid', value, QUuid)
      #  writes the data member QUuid
      #      Qt3DRender::QShaderGraph::Edge::sourceNodeUuid
      self.uglySide.call(
          'ritual_set_10Qt3DRender12QShaderGraph4Edge14sourceNodeUuid',
          self._valueOf(value),
      )

    @sourcePortName.SET
    def _setSourcePortName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      Qt3DRender::QShaderGraph::Edge::sourcePortName'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('sourcePortName', value, str)
      #  writes the data member QString
      #      Qt3DRender::QShaderGraph::Edge::sourcePortName
      self.uglySide.call(
          'ritual_set_10Qt3DRender12QShaderGraph4Edge14sourcePortName',
          value,
      )

    @targetNodeUuid.SET
    def _setTargetNodeUuid(self, value: QUuid) -> None:
      """
      Writes Qt's data member 'QUuid
      Qt3DRender::QShaderGraph::Edge::targetNodeUuid'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QUuid
      if not isinstance(value, QUuid):
        raise TypeException('targetNodeUuid', value, QUuid)
      #  writes the data member QUuid
      #      Qt3DRender::QShaderGraph::Edge::targetNodeUuid
      self.uglySide.call(
          'ritual_set_10Qt3DRender12QShaderGraph4Edge14targetNodeUuid',
          self._valueOf(value),
      )

    @targetPortName.SET
    def _setTargetPortName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      Qt3DRender::QShaderGraph::Edge::targetPortName'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('targetPortName', value, str)
      #  writes the data member QString
      #      Qt3DRender::QShaderGraph::Edge::targetPortName
      self.uglySide.call(
          'ritual_set_10Qt3DRender12QShaderGraph4Edge14targetPortName',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Edge:
      """
      Gives a new Qt3DRender::QShaderGraph::Edge made by Qt's copy
      constructor: a C++ Qt3DRender::QShaderGraph::Edge of its own, which
      Python owns, holding what this one holds.
      """
      return QShaderGraph.Edge(self)

    def __deepcopy__(self, memo: dict) -> Edge:
      """As '__copy__': C++ copies a Qt3DRender::QShaderGraph::Edge whole."""
      return QShaderGraph.Edge(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DRender::QShaderGraph::Edge::Edge()', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-qshadergraph-edge.html#Edge
      """
      #  Qt3DRender::QShaderGraph::Edge::Edge()
      self._noteCreation(QShaderGraph.Edge, lambda: Rituals.callFrom(
          'Qt3DRender', 'ritual_ZN10Qt3DRender12QShaderGraph4EdgeC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QShaderGraph.Edge) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DRender::QShaderGraph::Edge::Edge(const
      Qt3DRender::QShaderGraph::Edge &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-qshadergraph-edge.html#Edge

      Parameters
      ----------

      other : QShaderGraph.Edge
        Passed on as a value: Qt reads the C++
        Qt3DRender::QShaderGraph::Edge, which stays Python's own.
      """
      #  Qt3DRender::QShaderGraph::Edge::Edge(const
      #      Qt3DRender::QShaderGraph::Edge &other)
      self._noteCreation(QShaderGraph.Edge, lambda: Rituals.callFrom(
          'Qt3DRender', 'ritual_ZN10Qt3DRender12QShaderGraph4EdgeC1ERKS1_',
          self._valueOf(other),
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Qt's 'QList<Qt3DRender::QShaderGraph::Edge>': the list of
  #  Qt3DRender::QShaderGraph::Edge, which 'QList[Edge]' gives. It is made
  #  here, so that there is one as soon as there can be a
  #  Qt3DRender::QShaderGraph::Edge.
  QList.createSpecialization(
      Edge, 'value',
      make='ritual_list_make_Qt3DRender__QShaderGraph__Edge',
      add='ritual_list_add_Qt3DRender__QShaderGraph__Edge',
      size='ritual_list_size_Qt3DRender__QShaderGraph__Edge',
      at='ritual_list_at_Qt3DRender__QShaderGraph__Edge',
      drop='ritual_list_drop_Qt3DRender__QShaderGraph__Edge',
  )

  class Statement(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's Qt3DRender::QShaderGraph::Statement: a plain Python
    object standing in front of one C++ Qt3DRender::QShaderGraph::Statement.

    C++ hands a Qt3DRender::QShaderGraph::Statement around as a copy, so
    every C++ Qt3DRender::QShaderGraph::Statement behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's Qt3DRender::QShaderGraph::Statement that has a
    ritual and that Python can call so far, 2 names in all: 'uuid',
    'portIndex'. It can be made from Python, in 2 ways; see '__init__'. The
    data members of Qt's Qt3DRender::QShaderGraph::Statement that Python can
    read are attributes, 3 in all: 'node', 'inputs', 'outputs'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'Qt3DRender::QShaderGraph::Statement::~Statement()': the
      destructor: Python removes its C++ Qt3DRender::QShaderGraph::Statement
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ Qt3DRender::QShaderGraph::Statement is created at the first
      use, not by 'Qt3DRender::QShaderGraph::Statement(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a Qt3DRender::QShaderGraph::Statement back gives a
      copy the ritual made for Python, in a new cute
      Qt3DRender::QShaderGraph::Statement.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'Qt3DRender::QShaderGraph::Statement'

    #  Qt's '~Qt3DRender::QShaderGraph::Statement()'. Naming it makes this a
    #  value class: Python owns every C++ Qt3DRender::QShaderGraph::Statement
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN10Qt3DRender12QShaderGraph9StatementD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's Qt3DRender::QShaderGraph::Statement, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    node = Field()
    inputs = Field()
    outputs = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @node.GET
    def _getNode(self) -> Qt3DRender.QShaderNode:
      """
      Reads Qt's data member 'Qt3DRender::QShaderNode
      Qt3DRender::QShaderGraph::Statement::node' in place: what it gives
      stands for the member itself, and a change made through it changes this
      Qt3DRender::QShaderGraph::Statement. It keeps this object alive while
      it is held.
      """
      #  reads the data member QShaderNode
      #      Qt3DRender::QShaderGraph::Statement::node
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender12QShaderGraph9Statement4node',
      )
      return Qt3DRender.QShaderNode._cuteInside(address, self)

    @inputs.GET
    def _getInputs(self) -> QList[int]:
      """
      Reads Qt's data member 'QList<int>
      Qt3DRender::QShaderGraph::Statement::inputs' in place: what it gives
      stands for the member itself, and a change made through it changes this
      Qt3DRender::QShaderGraph::Statement. It keeps this object alive while
      it is held.
      """
      #  reads the data member QList<int>
      #      Qt3DRender::QShaderGraph::Statement::inputs
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender12QShaderGraph9Statement6inputs',
      )
      return QList[int]._cuteInside(address, self)

    @outputs.GET
    def _getOutputs(self) -> QList[int]:
      """
      Reads Qt's data member 'QList<int>
      Qt3DRender::QShaderGraph::Statement::outputs' in place: what it gives
      stands for the member itself, and a change made through it changes this
      Qt3DRender::QShaderGraph::Statement. It keeps this object alive while
      it is held.
      """
      #  reads the data member QList<int>
      #      Qt3DRender::QShaderGraph::Statement::outputs
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender12QShaderGraph9Statement7outputs',
      )
      return QList[int]._cuteInside(address, self)

    def uuid(self) -> QUuid:
      """
      Calls Qt's 'QUuid Qt3DRender::QShaderGraph::Statement::uuid() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-qshadergraph-statement.html#uuid

      Returns
      -------

      QUuid
        A new cute QUuid around the copy Qt gave back. Python owns it.
      """
      #  QUuid Qt3DRender::QShaderGraph::Statement::uuid() const
      address = self.uglySide.call(
          'ritual_ZNK10Qt3DRender12QShaderGraph9Statement4uuidEv',
      )
      from ..QtCore import QUuid
      return QUuid._cuteOwning(address)

    @overload(Qt3DRender.QShaderNodePort.Direction, str)
    def portIndex(
        self,
        direction: Qt3DRender.QShaderNodePort.Direction,
        portName: str,
    ) -> int:
      """
      Calls Qt's 'int
      Qt3DRender::QShaderGraph::Statement::portIndex(QShaderNodePort::
      Direction direction, const QString &portName) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-qshadergraph-statement.html#portIndex

      Parameters
      ----------

      direction : Qt3DRender.QShaderNodePort.Direction
        Passed on as its number.

      portName : str
        Passed on as it is: a QString is made of it for the call.
      """
      #  int Qt3DRender::QShaderGraph::Statement::portIndex(
      #      QShaderNodePort::Direction direction, const QString &portName)
      #      const
      return self.uglySide.call(
          'ritual_ZNK10Qt3DRender12QShaderGraph9Statement9portIndexENS_15QS'
          'haderNodePort9DirectionERK7QString',
          direction.value, portName,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @node.SET
    def _setNode(self, value: Qt3DRender.QShaderNode) -> None:
      """
      Writes Qt's data member 'Qt3DRender::QShaderNode
      Qt3DRender::QShaderGraph::Statement::node'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt3DRender.QShaderNode):
        raise TypeException('node', value, Qt3DRender.QShaderNode)
      #  writes the data member QShaderNode
      #      Qt3DRender::QShaderGraph::Statement::node
      self.uglySide.call(
          'ritual_set_10Qt3DRender12QShaderGraph9Statement4node',
          self._valueOf(value),
      )

    @inputs.SET
    def _setInputs(self, value: QList[int]) -> None:
      """
      Writes Qt's data member 'QList<int>
      Qt3DRender::QShaderGraph::Statement::inputs'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList[int](value)
      if not isinstance(value, QList[int]):
        raise TypeException('inputs', value, QList[int])
      #  writes the data member QList<int>
      #      Qt3DRender::QShaderGraph::Statement::inputs
      self.uglySide.call(
          'ritual_set_10Qt3DRender12QShaderGraph9Statement6inputs',
          self._valueOf(value),
      )

    @outputs.SET
    def _setOutputs(self, value: QList[int]) -> None:
      """
      Writes Qt's data member 'QList<int>
      Qt3DRender::QShaderGraph::Statement::outputs'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList[int](value)
      if not isinstance(value, QList[int]):
        raise TypeException('outputs', value, QList[int])
      #  writes the data member QList<int>
      #      Qt3DRender::QShaderGraph::Statement::outputs
      self.uglySide.call(
          'ritual_set_10Qt3DRender12QShaderGraph9Statement7outputs',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Statement:
      """
      Gives a new Qt3DRender::QShaderGraph::Statement made by Qt's copy
      constructor: a C++ Qt3DRender::QShaderGraph::Statement of its own,
      which Python owns, holding what this one holds.
      """
      return QShaderGraph.Statement(self)

    def __deepcopy__(self, memo: dict) -> Statement:
      """As '__copy__': C++ copies a Qt3DRender::QShaderGraph::Statement whole."""
      return QShaderGraph.Statement(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DRender::QShaderGraph::Statement::Statement()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-qshadergraph-statement.html#Statement
      """
      #  Qt3DRender::QShaderGraph::Statement::Statement()
      self._noteCreation(QShaderGraph.Statement, lambda: Rituals.callFrom(
          'Qt3DRender', 'ritual_ZN10Qt3DRender12QShaderGraph9StatementC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QShaderGraph.Statement) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DRender::QShaderGraph::Statement::Statement(const
      Qt3DRender::QShaderGraph::Statement &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-qshadergraph-statement.html#Statement

      Parameters
      ----------

      other : QShaderGraph.Statement
        Passed on as a value: Qt reads the C++
        Qt3DRender::QShaderGraph::Statement, which stays Python's own.
      """
      #  Qt3DRender::QShaderGraph::Statement::Statement(const
      #      Qt3DRender::QShaderGraph::Statement &other)
      self._noteCreation(QShaderGraph.Statement, lambda: Rituals.callFrom(
          'Qt3DRender',
          'ritual_ZN10Qt3DRender12QShaderGraph9StatementC1ERKS1_',
          self._valueOf(other),
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Qt's 'QList<Qt3DRender::QShaderGraph::Statement>': the list of
  #  Qt3DRender::QShaderGraph::Statement, which 'QList[Statement]' gives. It
  #  is made here, so that there is one as soon as there can be a
  #  Qt3DRender::QShaderGraph::Statement.
  QList.createSpecialization(
      Statement, 'value',
      make='ritual_list_make_Qt3DRender__QShaderGraph__Statement',
      add='ritual_list_add_Qt3DRender__QShaderGraph__Statement',
      size='ritual_list_size_Qt3DRender__QShaderGraph__Statement',
      at='ritual_list_at_Qt3DRender__QShaderGraph__Statement',
      drop='ritual_list_drop_Qt3DRender__QShaderGraph__Statement',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QShaderGraph'

  #  Qt's '~Qt3DRender::QShaderGraph()'. Naming it makes this a value class:
  #  Python owns every C++ Qt3DRender::QShaderGraph behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender12QShaderGraphD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QShaderGraph, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_nodes = Field()
  m_edges = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_nodes.GET
  def _getM_nodes(self) -> QList[Qt3DRender.QShaderNode]:
    """
    Reads Qt's data member 'QList<Qt3DRender::QShaderNode>
    Qt3DRender::QShaderGraph::m_nodes' in place: what it gives stands for the
    member itself, and a change made through it changes this
    Qt3DRender::QShaderGraph. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QShaderNode>
    #      Qt3DRender::QShaderGraph::m_nodes
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender12QShaderGraph7m_nodes',
    )
    return QList[Qt3DRender.QShaderNode]._cuteInside(address, self)

  @m_edges.GET
  def _getM_edges(self) -> QList[Edge]:
    """
    Reads Qt's data member 'QList<Qt3DRender::QShaderGraph::Edge>
    Qt3DRender::QShaderGraph::m_edges' in place: what it gives stands for the
    member itself, and a change made through it changes this
    Qt3DRender::QShaderGraph. It keeps this object alive while it is held.
    """
    #  reads the data member QList<Edge> Qt3DRender::QShaderGraph::m_edges
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender12QShaderGraph7m_edges',
    )
    return QList[Qt3DRender.QShaderGraph.Edge]._cuteInside(address, self)

  def nodes(self) -> QList[Qt3DRender.QShaderNode]:
    """
    Calls Qt's 'QList<QShaderNode> Qt3DRender::QShaderGraph::nodes() const'.

    Qt's own words: https://doc.qt.io/qt-6/qt3drender-qshadergraph.html#nodes

    Returns
    -------

    QList[Qt3DRender.QShaderNode]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QShaderNode> Qt3DRender::QShaderGraph::nodes() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender12QShaderGraph5nodesEv',
    )
    return QList[Qt3DRender.QShaderNode]._cuteOwning(address)

  def edges(self) -> QList[Edge]:
    """
    Calls Qt's 'QList<Edge> Qt3DRender::QShaderGraph::edges() const'.

    Qt's own words: https://doc.qt.io/qt-6/qt3drender-qshadergraph.html#edges

    Returns
    -------

    QList[Edge]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<Edge> Qt3DRender::QShaderGraph::edges() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender12QShaderGraph5edgesEv',
    )
    return QList[Qt3DRender.QShaderGraph.Edge]._cuteOwning(address)

  @overload()
  @overload(QStringList)
  def createStatements(
      self,
      enabledLayers: Optional[QStringList] = None,
  ) -> QList[Statement]:
    """
    Calls Qt's 'QList<Statement>
    Qt3DRender::QShaderGraph::createStatements(const QStringList
    &enabledLayers) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qshadergraph.html#createStatements

    Parameters
    ----------

    enabledLayers : Optional[QStringList]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit. May be left out, as in Qt: a new
      'QStringList()' is then passed on.

    Returns
    -------

    QList[Statement]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<Statement> Qt3DRender::QShaderGraph::createStatements(const
    #      QStringList &enabledLayers) const
    if enabledLayers is None:
      enabledLayers = QStringList()
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender12QShaderGraph16createStatementsERK5QListI7Q'
        'StringE',
        self._valueOf(enabledLayers),
    )
    return QList[Qt3DRender.QShaderGraph.Statement]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_nodes.SET
  def _setM_nodes(self, value: QList[Qt3DRender.QShaderNode]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DRender::QShaderNode>
    Qt3DRender::QShaderGraph::m_nodes'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DRender.QShaderNode](value)
    if not isinstance(value, QList[Qt3DRender.QShaderNode]):
      raise TypeException('m_nodes', value, QList[Qt3DRender.QShaderNode])
    #  writes the data member QList<QShaderNode>
    #      Qt3DRender::QShaderGraph::m_nodes
    self.uglySide.call(
        'ritual_set_10Qt3DRender12QShaderGraph7m_nodes',
        self._valueOf(value),
    )

  @m_edges.SET
  def _setM_edges(self, value: QList[Edge]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DRender::QShaderGraph::Edge>
    Qt3DRender::QShaderGraph::m_edges'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DRender.QShaderGraph.Edge](value)
    if not isinstance(value, QList[Qt3DRender.QShaderGraph.Edge]):
      raise TypeException(
          'm_edges', value, QList[Qt3DRender.QShaderGraph.Edge])
    #  writes the data member QList<Edge> Qt3DRender::QShaderGraph::m_edges
    self.uglySide.call(
        'ritual_set_10Qt3DRender12QShaderGraph7m_edges',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QShaderGraph:
    """
    Gives a new Qt3DRender::QShaderGraph made by Qt's copy constructor: a C++
    Qt3DRender::QShaderGraph of its own, which Python owns, holding what this
    one holds.
    """
    return QShaderGraph(self)

  def __deepcopy__(self, memo: dict) -> QShaderGraph:
    """As '__copy__': C++ copies a Qt3DRender::QShaderGraph whole."""
    return QShaderGraph(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QShaderGraph::QShaderGraph()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qshadergraph.html#QShaderGraph
    """
    #  Qt3DRender::QShaderGraph::QShaderGraph()
    self._noteCreation(QShaderGraph, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender12QShaderGraphC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QShaderGraph) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QShaderGraph::QShaderGraph(const Qt3DRender::QShaderGraph
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qshadergraph.html#QShaderGraph

    Parameters
    ----------

    other : QShaderGraph
      Passed on as a value: Qt reads the C++ Qt3DRender::QShaderGraph, which
      stays Python's own.
    """
    #  Qt3DRender::QShaderGraph::QShaderGraph(const Qt3DRender::QShaderGraph
    #      &other)
    self._noteCreation(QShaderGraph, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender12QShaderGraphC1ERKS0_',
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

  @overload(WAIT['Qt3DRender.QShaderNode'])
  def addNode(self, node: Qt3DRender.QShaderNode) -> None:
    """
    Calls Qt's 'void Qt3DRender::QShaderGraph::addNode(const QShaderNode
    &node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qshadergraph.html#addNode

    Parameters
    ----------

    node : Qt3DRender.QShaderNode
      Passed on as a value: Qt reads the C++ Qt3DRender::QShaderNode, which
      stays Python's own.
    """
    #  void Qt3DRender::QShaderGraph::addNode(const QShaderNode &node)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender12QShaderGraph7addNodeERKNS_11QShaderNodeE',
        self._valueOf(node),
    )

  @overload(WAIT['Qt3DRender.QShaderNode'])
  def removeNode(self, node: Qt3DRender.QShaderNode) -> None:
    """
    Calls Qt's 'void Qt3DRender::QShaderGraph::removeNode(const QShaderNode
    &node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qshadergraph.html#removeNode

    Parameters
    ----------

    node : Qt3DRender.QShaderNode
      Passed on as a value: Qt reads the C++ Qt3DRender::QShaderNode, which
      stays Python's own.
    """
    #  void Qt3DRender::QShaderGraph::removeNode(const QShaderNode &node)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender12QShaderGraph10removeNodeERKNS_11QShaderNode'
        'E',
        self._valueOf(node),
    )

  @overload(Edge)
  def addEdge(self, edge: Edge) -> None:
    """
    Calls Qt's 'void Qt3DRender::QShaderGraph::addEdge(const Edge &edge)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qshadergraph.html#addEdge

    Parameters
    ----------

    edge : Edge
      Passed on as a value: Qt reads the C++ Qt3DRender::QShaderGraph::Edge,
      which stays Python's own.
    """
    #  void Qt3DRender::QShaderGraph::addEdge(const Edge &edge)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender12QShaderGraph7addEdgeERKNS0_4EdgeE',
        self._valueOf(edge),
    )

  @overload(Edge)
  def removeEdge(self, edge: Edge) -> None:
    """
    Calls Qt's 'void Qt3DRender::QShaderGraph::removeEdge(const Edge &edge)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qshadergraph.html#removeEdge

    Parameters
    ----------

    edge : Edge
      Passed on as a value: Qt reads the C++ Qt3DRender::QShaderGraph::Edge,
      which stays Python's own.
    """
    #  void Qt3DRender::QShaderGraph::removeEdge(const Edge &edge)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender12QShaderGraph10removeEdgeERKNS0_4EdgeE',
        self._valueOf(edge),
    )
