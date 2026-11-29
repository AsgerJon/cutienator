"""
QWingedEdge binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qpathclipper_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QWingedEdge to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QPathEdge

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QPointF
  from . import QPathVertex
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPathVertex = WAIT['QPathVertex']
  QPointF = WAIT['QPointF']


class QWingedEdge(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QWingedEdge: a plain Python object standing in front
  of one C++ QWingedEdge.

  What exists
  -----------

  Every function of Qt's QWingedEdge that has a ritual and that Python can
  call so far, 14 names in all: 'simplify', 'edgeCount', 'edge',
  'vertexCount', 'addVertex', 'vertex', 'next', 'addEdge', 'isInside',
  'flip', 'removeEdge', 'insert', 'findInsertStatus', 'delta'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's QWingedEdge
  that Python can read are attributes, 1 in all: 'm_splitPoints'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QPathEdge *QWingedEdge::edge(int edge) const': takes in
    Python what 'QPathEdge *QWingedEdge::edge(int edge)' takes.
  - Qt's 'const QPathVertex *QWingedEdge::vertex(int vertex) const': takes in
    Python what 'QPathVertex *QWingedEdge::vertex(int vertex)' takes.

  What has no ritual
  ------------------

  4 of the 23 functions Qt declares: 2 leans on 'QPathSegments; 1 not a gap;
  1 Qt's library has no name for it, and its code in Qt's source does not
  compile apart from its file.

  What to expect
  --------------

  - The C++ QWingedEdge is created at the first use, not by
    'QWingedEdge(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWingedEdge.
  - Each name of Qt's QWingedEdge that has no cute function yet,
    'intersectAndAdd', 'toPath', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QWingedEdge, each a class in here as in
  #  C++.

  class TraversalStatus(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QWingedEdge::TraversalStatus: a plain Python object
    standing in front of one C++ QWingedEdge::TraversalStatus.

    C++ hands a QWingedEdge::TraversalStatus around as a copy, so every C++
    QWingedEdge::TraversalStatus behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QWingedEdge::TraversalStatus that has a ritual and
    that Python can call so far, 3 names in all: 'flipDirection',
    'flipTraversal', 'flip'. It can be made from Python, in 2 ways; see
    '__init__'. The data members of Qt's QWingedEdge::TraversalStatus that
    Python can read are attributes, 3 in all: 'edge', 'traversal',
    'direction'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QWingedEdge::TraversalStatus::~TraversalStatus()': the
      destructor: Python removes its C++ QWingedEdge::TraversalStatus by it,
      and has no other use for it.

    What to expect
    --------------

    - The C++ QWingedEdge::TraversalStatus is created at the first use, not
      by 'QWingedEdge::TraversalStatus(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QWingedEdge::TraversalStatus back gives a copy the
      ritual made for Python, in a new cute QWingedEdge::TraversalStatus.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWingedEdge::TraversalStatus'

    #  Qt's '~QWingedEdge::TraversalStatus()'. Naming it makes this a value
    #  class: Python owns every C++ QWingedEdge::TraversalStatus behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN11QWingedEdge15TraversalStatusD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QWingedEdge::TraversalStatus, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    edge = Field()
    traversal = Field()
    direction = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @edge.GET
    def _getEdge(self) -> int:
      """
      Reads Qt's data member 'int QWingedEdge::TraversalStatus::edge'.
      """
      #  reads the data member int QWingedEdge::TraversalStatus::edge
      return self.uglySide.call(
          'ritual_get_11QWingedEdge15TraversalStatus4edge',
      )

    @traversal.GET
    def _getTraversal(self) -> QPathEdge.Traversal:
      """
      Reads Qt's data member 'QPathEdge::Traversal
      QWingedEdge::TraversalStatus::traversal'.
      """
      #  reads the data member QPathEdge::Traversal
      #      QWingedEdge::TraversalStatus::traversal
      return QPathEdge.Traversal(self.uglySide.call(
          'ritual_get_11QWingedEdge15TraversalStatus9traversal',
      ))

    @direction.GET
    def _getDirection(self) -> QPathEdge.Direction:
      """
      Reads Qt's data member 'QPathEdge::Direction
      QWingedEdge::TraversalStatus::direction'.
      """
      #  reads the data member QPathEdge::Direction
      #      QWingedEdge::TraversalStatus::direction
      return QPathEdge.Direction(self.uglySide.call(
          'ritual_get_11QWingedEdge15TraversalStatus9direction',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @edge.SET
    def _setEdge(self, value: int) -> None:
      """
      Writes Qt's data member 'int QWingedEdge::TraversalStatus::edge'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('edge', value, int)
      #  writes the data member int QWingedEdge::TraversalStatus::edge
      self.uglySide.call(
          'ritual_set_11QWingedEdge15TraversalStatus4edge', value,
      )

    @traversal.SET
    def _setTraversal(self, value: QPathEdge.Traversal) -> None:
      """
      Writes Qt's data member 'QPathEdge::Traversal
      QWingedEdge::TraversalStatus::traversal'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, QPathEdge.Traversal):
        raise TypeException('traversal', value, QPathEdge.Traversal)
      #  writes the data member QPathEdge::Traversal
      #      QWingedEdge::TraversalStatus::traversal
      self.uglySide.call(
          'ritual_set_11QWingedEdge15TraversalStatus9traversal', value.value,
      )

    @direction.SET
    def _setDirection(self, value: QPathEdge.Direction) -> None:
      """
      Writes Qt's data member 'QPathEdge::Direction
      QWingedEdge::TraversalStatus::direction'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, QPathEdge.Direction):
        raise TypeException('direction', value, QPathEdge.Direction)
      #  writes the data member QPathEdge::Direction
      #      QWingedEdge::TraversalStatus::direction
      self.uglySide.call(
          'ritual_set_11QWingedEdge15TraversalStatus9direction', value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TraversalStatus:
      """
      Gives a new QWingedEdge::TraversalStatus made by Qt's copy constructor:
      a C++ QWingedEdge::TraversalStatus of its own, which Python owns,
      holding what this one holds.
      """
      return QWingedEdge.TraversalStatus(self)

    def __deepcopy__(self, memo: dict) -> TraversalStatus:
      """As '__copy__': C++ copies a QWingedEdge::TraversalStatus whole."""
      return QWingedEdge.TraversalStatus(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QWingedEdge::TraversalStatus::TraversalStatus()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwingededge-traversalstatus.html#TraversalStatus
      """
      #  QWingedEdge::TraversalStatus::TraversalStatus()
      self._noteCreation(QWingedEdge.TraversalStatus, lambda: Rituals.call(
          'ritual_ZN11QWingedEdge15TraversalStatusC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QWingedEdge.TraversalStatus) -> None:
      """
      Notes what was given, for Qt's
      'QWingedEdge::TraversalStatus::TraversalStatus(const
      QWingedEdge::TraversalStatus &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwingededge-traversalstatus.html#TraversalStatus

      Parameters
      ----------

      other : QWingedEdge.TraversalStatus
        Passed on as a value: Qt reads the C++ QWingedEdge::TraversalStatus,
        which stays Python's own.
      """
      #  QWingedEdge::TraversalStatus::TraversalStatus(const
      #      QWingedEdge::TraversalStatus &other)
      self._noteCreation(QWingedEdge.TraversalStatus, lambda: Rituals.call(
          'ritual_ZN11QWingedEdge15TraversalStatusC1ERKS0_',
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

    def flipDirection(self) -> None:
      """
      Calls Qt's 'void QWingedEdge::TraversalStatus::flipDirection()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qwingededge-traversalstatus.html#flipDirection
      """
      #  void QWingedEdge::TraversalStatus::flipDirection()
      self.uglySide.call(
          'ritual_ZN11QWingedEdge15TraversalStatus13flipDirectionEv',
      )

    def flipTraversal(self) -> None:
      """
      Calls Qt's 'void QWingedEdge::TraversalStatus::flipTraversal()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qwingededge-traversalstatus.html#flipTraversal
      """
      #  void QWingedEdge::TraversalStatus::flipTraversal()
      self.uglySide.call(
          'ritual_ZN11QWingedEdge15TraversalStatus13flipTraversalEv',
      )

    def flip(self) -> None:
      """
      Calls Qt's 'void QWingedEdge::TraversalStatus::flip()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qwingededge-traversalstatus.html#flip
      """
      #  void QWingedEdge::TraversalStatus::flip()
      self.uglySide.call('ritual_ZN11QWingedEdge15TraversalStatus4flipEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QPathEdge.Traversal)
  def flip(traversal: QPathEdge.Traversal) -> QPathEdge.Traversal:
    """
    Calls Qt's 'QPathEdge::Traversal QWingedEdge::flip(QPathEdge::Traversal
    traversal)'.

    Qt's own words: https://doc.qt.io/qt-6/qwingededge.html#flip

    Parameters
    ----------

    traversal : QPathEdge.Traversal
      Passed on as its number.

    Returns
    -------

    QPathEdge.Traversal
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QPathEdge.Traversal(number)' gives.
    """
    #  QPathEdge::Traversal QWingedEdge::flip(QPathEdge::Traversal traversal)
    return QPathEdge.Traversal(Rituals.call(
        'ritual_ZN11QWingedEdge4flipEN9QPathEdge9TraversalE',
        traversal.value,
    ))

  @staticmethod
  @overload(QPathEdge.Direction)
  def flip(direction: QPathEdge.Direction) -> QPathEdge.Direction:
    """
    Calls Qt's 'QPathEdge::Direction QWingedEdge::flip(QPathEdge::Direction
    direction)'.

    Qt's own words: https://doc.qt.io/qt-6/qwingededge.html#flip

    Parameters
    ----------

    direction : QPathEdge.Direction
      Passed on as its number.

    Returns
    -------

    QPathEdge.Direction
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QPathEdge.Direction(number)' gives.
    """
    #  QPathEdge::Direction QWingedEdge::flip(QPathEdge::Direction direction)
    return QPathEdge.Direction(Rituals.call(
        'ritual_ZN11QWingedEdge4flipEN9QPathEdge9DirectionE',
        direction.value,
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWingedEdge'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWingedEdge, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_splitPoints = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_splitPoints.GET
  def _getM_splitPoints(self) -> QList[float]:
    """
    Reads Qt's data member 'QList<qreal> QWingedEdge::m_splitPoints' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QWingedEdge. It keeps this object alive while it
    is held.
    """
    #  reads the data member QList<qreal> QWingedEdge::m_splitPoints
    address = self.uglySide.call('ritual_get_11QWingedEdge13m_splitPoints')
    return QList[float]._cuteInside(address, self)

  def edgeCount(self) -> int:
    """
    Calls Qt's 'int QWingedEdge::edgeCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwingededge.html#edgeCount
    """
    #  int QWingedEdge::edgeCount() const
    return self.uglySide.call('ritual_ZNK11QWingedEdge9edgeCountEv')

  def vertexCount(self) -> int:
    """
    Calls Qt's 'int QWingedEdge::vertexCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwingededge.html#vertexCount
    """
    #  int QWingedEdge::vertexCount() const
    return self.uglySide.call('ritual_ZNK11QWingedEdge11vertexCountEv')

  @overload(TraversalStatus)
  def next(self, status: TraversalStatus) -> TraversalStatus:
    """
    Calls Qt's 'TraversalStatus QWingedEdge::next(const TraversalStatus
    &status) const'.

    Qt's own words: https://doc.qt.io/qt-6/qwingededge.html#next

    Parameters
    ----------

    status : TraversalStatus
      Passed on as a value: Qt reads the C++ QWingedEdge::TraversalStatus,
      which stays Python's own.

    Returns
    -------

    TraversalStatus
      A new cute QWingedEdge::TraversalStatus around the copy Qt gave back.
      Python owns it.
    """
    #  TraversalStatus QWingedEdge::next(const TraversalStatus &status) const
    address = self.uglySide.call(
        'ritual_ZNK11QWingedEdge4nextERKNS_15TraversalStatusE',
        self._valueOf(status),
    )
    return QWingedEdge.TraversalStatus._cuteOwning(address)

  @overload(float, float)
  def isInside(self, x: float, y: float) -> bool:
    """
    Calls Qt's 'bool QWingedEdge::isInside(qreal x, qreal y) const'.

    Qt's own words: https://doc.qt.io/qt-6/qwingededge.html#isInside

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  bool QWingedEdge::isInside(qreal x, qreal y) const
    return self.uglySide.call('ritual_ZNK11QWingedEdge8isInsideEdd', x, y)

  @overload(int, int)
  def findInsertStatus(self, vertex: int, edge: int) -> TraversalStatus:
    """
    Calls Qt's 'TraversalStatus QWingedEdge::findInsertStatus(int vertex, int
    edge) const'.

    Qt's own words: https://doc.qt.io/qt-6/qwingededge.html#findInsertStatus

    Parameters
    ----------

    vertex : int
      Passed on as it is.

    edge : int
      Passed on as it is.

    Returns
    -------

    TraversalStatus
      A new cute QWingedEdge::TraversalStatus around the copy Qt gave back.
      Python owns it.
    """
    #  TraversalStatus QWingedEdge::findInsertStatus(int vertex, int edge)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK11QWingedEdge16findInsertStatusEii', vertex, edge,
    )
    return QWingedEdge.TraversalStatus._cuteOwning(address)

  @overload(int, int, int)
  def delta(self, vertex: int, a: int, b: int) -> float:
    """
    Calls Qt's 'qreal QWingedEdge::delta(int vertex, int a, int b) const'.

    Qt's own words: https://doc.qt.io/qt-6/qwingededge.html#delta

    Parameters
    ----------

    vertex : int
      Passed on as it is.

    a : int
      Passed on as it is.

    b : int
      Passed on as it is.
    """
    #  qreal QWingedEdge::delta(int vertex, int a, int b) const
    return self.uglySide.call(
        'ritual_ZNK11QWingedEdge5deltaEiii', vertex, a, b,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_splitPoints.SET
  def _setM_splitPoints(self, value: QList[float]) -> None:
    """
    Writes Qt's data member 'QList<qreal> QWingedEdge::m_splitPoints'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[float](value)
    if not isinstance(value, QList[float]):
      raise TypeException('m_splitPoints', value, QList[float])
    #  writes the data member QList<qreal> QWingedEdge::m_splitPoints
    self.uglySide.call(
        'ritual_set_11QWingedEdge13m_splitPoints', self._valueOf(value),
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
    Notes what was given, for Qt's 'QWingedEdge::QWingedEdge()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qwingededge.html#QWingedEdge
    """
    #  QWingedEdge::QWingedEdge()
    self._noteCreation(QWingedEdge, lambda: Rituals.call(
        'ritual_ZN11QWingedEdgeC1Ev',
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

  def simplify(self) -> None:
    """
    Calls Qt's 'void QWingedEdge::simplify()'.

    Qt's own words: https://doc.qt.io/qt-6/qwingededge.html#simplify
    """
    #  void QWingedEdge::simplify()
    self.uglySide.call('ritual_ZN11QWingedEdge8simplifyEv')

  @overload(int)
  def edge(self, edge: int) -> Optional[QPathEdge]:
    """
    Calls Qt's 'QPathEdge *QWingedEdge::edge(int edge)'.

    Qt's own words: https://doc.qt.io/qt-6/qwingededge.html#edge

    Parameters
    ----------

    edge : int
      Passed on as it is.

    Returns
    -------

    Optional[QPathEdge]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPathEdge *QWingedEdge::edge(int edge)
    address = self.uglySide.call('ritual_ZN11QWingedEdge4edgeEi', edge)
    return QPathEdge._cuteAt(address)

  @overload(QPointF)
  def addVertex(self, p: QPointF) -> int:
    """
    Calls Qt's 'int QWingedEdge::addVertex(const QPointF &p)'.

    Qt's own words: https://doc.qt.io/qt-6/qwingededge.html#addVertex

    Parameters
    ----------

    p : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  int QWingedEdge::addVertex(const QPointF &p)
    return self.uglySide.call(
        'ritual_ZN11QWingedEdge9addVertexERK7QPointF',
        self._valueOf(p, 'QPointF'),
    )

  @overload(int)
  def vertex(self, vertex: int) -> Optional[QPathVertex]:
    """
    Calls Qt's 'QPathVertex *QWingedEdge::vertex(int vertex)'.

    Qt's own words: https://doc.qt.io/qt-6/qwingededge.html#vertex

    Parameters
    ----------

    vertex : int
      Passed on as it is.

    Returns
    -------

    Optional[QPathVertex]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPathVertex *QWingedEdge::vertex(int vertex)
    address = self.uglySide.call('ritual_ZN11QWingedEdge6vertexEi', vertex)
    from . import QPathVertex
    return QPathVertex._cuteAt(address)

  @overload(QPointF, QPointF)
  def addEdge(self, a: QPointF, b: QPointF) -> int:
    """
    Calls Qt's 'int QWingedEdge::addEdge(const QPointF &a, const QPointF
    &b)'.

    Qt's own words: https://doc.qt.io/qt-6/qwingededge.html#addEdge

    Parameters
    ----------

    a : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    b : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  int QWingedEdge::addEdge(const QPointF &a, const QPointF &b)
    return self.uglySide.call(
        'ritual_ZN11QWingedEdge7addEdgeERK7QPointFS2_',
        self._valueOf(a, 'QPointF'), self._valueOf(b, 'QPointF'),
    )

  @overload(int, int)
  def addEdge(self, vertexA: int, vertexB: int) -> int:
    """
    Calls Qt's 'int QWingedEdge::addEdge(int vertexA, int vertexB)'.

    Qt's own words: https://doc.qt.io/qt-6/qwingededge.html#addEdge

    Parameters
    ----------

    vertexA : int
      Passed on as it is.

    vertexB : int
      Passed on as it is.
    """
    #  int QWingedEdge::addEdge(int vertexA, int vertexB)
    return self.uglySide.call(
        'ritual_ZN11QWingedEdge7addEdgeEii', vertexA, vertexB,
    )

  @overload(int)
  def removeEdge(self, ei: int) -> None:
    """
    Calls Qt's 'void QWingedEdge::removeEdge(int ei)'.

    Qt's own words: https://doc.qt.io/qt-6/qwingededge.html#removeEdge

    Parameters
    ----------

    ei : int
      Passed on as it is.
    """
    #  void QWingedEdge::removeEdge(int ei)
    self.uglySide.call('ritual_ZN11QWingedEdge10removeEdgeEi', ei)

  @overload(QPathVertex)
  def insert(self, vertex: QPathVertex) -> int:
    """
    Calls Qt's 'int QWingedEdge::insert(const QPathVertex &vertex)'.

    Qt's own words: https://doc.qt.io/qt-6/qwingededge.html#insert

    Parameters
    ----------

    vertex : QPathVertex
      Passed on as a value: Qt reads the C++ QPathVertex, which stays
      Python's own.
    """
    #  int QWingedEdge::insert(const QPathVertex &vertex)
    return self.uglySide.call(
        'ritual_ZN11QWingedEdge6insertERK11QPathVertex',
        self._valueOf(vertex),
    )

  @staticmethod
  def intersectAndAdd(*__, **_) -> Never:
    """
    Qt's 'void QWingedEdge::intersectAndAdd()': leans on
    'QPathSegments::mergePoints()', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QWingedEdge.intersectAndAdd' has no cute function yet. Qt's 'void "
        "QWingedEdge::intersectAndAdd()': leans on "
        "'QPathSegments::mergePoints()', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def toPath(*__, **_) -> Never:
    """
    Qt's 'QPainterPath QWingedEdge::toPath() const': Qt's library has no name
    for it, and its code in Qt's source does not compile apart from its file:
    use of undeclared identifier 'add'.
    """
    raise NotImplementedError(
        "'QWingedEdge.toPath' has no cute function yet. Qt's 'QPainterPath "
        "QWingedEdge::toPath() const': Qt's library has no name for it, and "
        "its code in Qt's source does not compile apart from its file: use "
        "of undeclared identifier 'add'.")
