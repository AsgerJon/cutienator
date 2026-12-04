"""
QGraphicsAnchorLayoutPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qgraphicsanchorlayout_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QGraphicsAnchorLayoutPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList
from . import QGraphicsLayoutPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QRectF
  from . import QGraphicsAnchor, QGraphicsAnchorLayout, QGraphicsLayoutItem
  from . import QLayoutStyleInfo
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGraphicsAnchorLayout = WAIT['QGraphicsAnchorLayout']
  QGraphicsLayoutItem = WAIT['QGraphicsLayoutItem']
  QRectF = WAIT['QRectF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGraphicsAnchorLayoutPrivate(QGraphicsLayoutPrivate):
  """
  The cute side of Qt's QGraphicsAnchorLayoutPrivate: a plain Python object
  standing in front of one C++ QGraphicsAnchorLayoutPrivate.

  It is built on the cute 'QGraphicsLayoutPrivate', as Qt's
  QGraphicsAnchorLayoutPrivate is built on Qt's QGraphicsLayoutPrivate, and
  has everything that class has.

  C++ hands a QGraphicsAnchorLayoutPrivate around as a copy, so every C++
  QGraphicsAnchorLayoutPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QGraphicsAnchorLayoutPrivate that has a ritual and
  that Python can call so far, 25 names in all: 'q_func', 'get',
  'oppositeEdge', 'edgeOrientation', 'pickEdge', 'removeCenterConstraints',
  'acquireGraphicsAnchor', 'getAnchor', 'styleInfo',
  'restoreSimplifiedGraph', 'restoreSimplifiedAnchor',
  'restoreSimplifiedConstraints', 'restoreVertices', 'findPaths',
  'updateAnchorSizes', 'getGraphParts', 'identifyNonFloatItems_helper',
  'internalVertex', 'changeLayoutVertex', 'addInternalVertex',
  'setItemsGeometries', 'calculateVertexPositions',
  'setupEdgesInterpolation', 'interpolateEdge', 'dumpGraph'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QGraphicsAnchorLayoutPrivate that Python can read are attributes, 4 in all:
  'items', 'calculateGraphCacheDirty', 'styleInfoDirty', 'cachedStyleInfo';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QGraphicsAnchorLayout *QGraphicsAnchorLayoutPrivate::q_func()
    const': takes in Python what 'QGraphicsAnchorLayout
    *QGraphicsAnchorLayoutPrivate::q_func()' takes.
  - Qt's 'bool QGraphicsAnchorLayoutPrivate::calculateTrunk(Qt::Orientation
    orientation, const GraphPath &trunkPath, const QList<QSimplexConstraint
    *> &constraints, const QList<AnchorData *> &variables)': names
    'GraphPath', which has no cute class yet.
  - Qt's 'bool QGraphicsAnchorLayoutPrivate::calculateNonTrunk(const
    QList<QSimplexConstraint *> &constraints, const QList<AnchorData *>
    &variables)': names 'QList<AnchorData *>', which has no cute class yet.
  - Qt's 'QList<QSimplexConstraint *>
    QGraphicsAnchorLayoutPrivate::constraintsFromSizeHints(const
    QList<AnchorData *> &anchors)': names 'QList<AnchorData *>', which has no
    cute class yet.
  - Qt's 'void QGraphicsAnchorLayoutPrivate::identifyFloatItems(const
    QSet<AnchorData *> &visited, Qt::Orientation orientation)': names
    'QSet<AnchorData *>', which has no cute class yet.
  - Qt's 'AnchorVertex *QGraphicsAnchorLayoutPrivate::internalVertex(const
    std::pair<QGraphicsLayoutItem *, Qt::AnchorPoint> &itemEdge) const':
    names 'std::pair<QGraphicsLayoutItem *, Qt::AnchorPoint>', which has no
    cute class yet.
  - Qt's 'bool QGraphicsAnchorLayoutPrivate::solveMinMax(const
    QList<QSimplexConstraint *> &constraints, const GraphPath &path, qreal
    *min, qreal *max)': names 'GraphPath', which has no cute class yet.
  - Qt's 'bool QGraphicsAnchorLayoutPrivate::solvePreferred(const
    QList<QSimplexConstraint *> &constraints, const QList<AnchorData *>
    &variables)': names 'QList<AnchorData *>', which has no cute class yet.
  - Qt's 'QGraphicsAnchorLayoutPrivate::~QGraphicsAnchorLayoutPrivate()': the
    destructor: Python removes its C++ QGraphicsAnchorLayoutPrivate by it,
    and has no other use for it.

  What has no ritual
  ------------------

  23 of the 59 functions Qt declares: 22 leans on 'QtGraphicsAnchorLayout; 1
  takes or gives a type that cannot be passed yet.

  What to expect
  --------------

  - The C++ QGraphicsAnchorLayoutPrivate is created at the first use, not by
    'QGraphicsAnchorLayoutPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGraphicsAnchorLayoutPrivate back gives a copy the
    ritual made for Python, in a new cute QGraphicsAnchorLayoutPrivate.
  - Each name of Qt's QGraphicsAnchorLayoutPrivate that has no cute function
    yet, 'addAnchor', 'addAnchorMaybeParallel', 'addAnchor_helper',
    'calculateGraphs', 'calculateNonTrunk', 'calculateTrunk',
    'constraintsFromPaths', 'constraintsFromSizeHints',
    'correctEdgeDirection', 'createCenterAnchors', 'createItemEdges',
    'createLayoutEdges', 'deleteLayoutEdges', 'hasConflicts',
    'identifyFloatItems', 'refreshAllSizeHints', 'removeAnchor',
    'removeAnchor_helper', 'removeAnchors', 'removeCenterAnchors',
    'removeInternalVertex', 'removeVertex', 'replaceVertex', 'simplifyGraph',
    'simplifyGraphIteration', 'simplifyVertices', 'solveMinMax',
    'solvePreferred', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  #  The enums Qt writes inside QGraphicsAnchorLayoutPrivate, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class Interval(CuteNum):
    """
    The enum 'QGraphicsAnchorLayoutPrivate::Interval' of Qt, with the 4 names
    Qt gives in it.
    """

    MinimumToMinPreferred = Kee[int](0)
    MinPreferredToPreferred = Kee[int](1)
    PreferredToMaxPreferred = Kee[int](2)
    MaxPreferredToMaximum = Kee[int](3)

  #  The classes Qt writes inside QGraphicsAnchorLayoutPrivate, each a class
  #  in here as in C++.

  class GraphParts(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QGraphicsAnchorLayoutPrivate::GraphParts: a plain
    Python object standing in front of one C++
    QGraphicsAnchorLayoutPrivate::GraphParts.

    C++ hands a QGraphicsAnchorLayoutPrivate::GraphParts around as a copy, so
    every C++ QGraphicsAnchorLayoutPrivate::GraphParts behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QGraphicsAnchorLayoutPrivate::GraphParts yet. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QGraphicsAnchorLayoutPrivate::GraphParts that Python can read are
    attributes, 2 in all: 'trunkConstraints', 'nonTrunkConstraints'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QGraphicsAnchorLayoutPrivate::GraphParts::~GraphParts()': the
      destructor: Python removes its C++
      QGraphicsAnchorLayoutPrivate::GraphParts by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QGraphicsAnchorLayoutPrivate::GraphParts is created at the
      first use, not by 'QGraphicsAnchorLayoutPrivate::GraphParts(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QGraphicsAnchorLayoutPrivate::GraphParts back gives
      a copy the ritual made for Python, in a new cute
      QGraphicsAnchorLayoutPrivate::GraphParts.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QGraphicsAnchorLayoutPrivate::GraphParts'

    #  Qt's '~QGraphicsAnchorLayoutPrivate::GraphParts()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QGraphicsAnchorLayoutPrivate::GraphParts behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN28QGraphicsAnchorLayoutPrivate10GraphPartsD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QGraphicsAnchorLayoutPrivate::GraphParts,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    trunkConstraints = Field()
    nonTrunkConstraints = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @trunkConstraints.GET
    def _getTrunkConstraints(self) -> QList[QSimplexConstraint]:
      """
      Reads Qt's data member 'QList<QSimplexConstraint *>
      QGraphicsAnchorLayoutPrivate::GraphParts::trunkConstraints' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QGraphicsAnchorLayoutPrivate::GraphParts. It keeps this
      object alive while it is held.
      """
      #  reads the data member QList<QSimplexConstraint *>
      #      QGraphicsAnchorLayoutPrivate::GraphParts::trunkConstraints
      address = self.uglySide.call(
          'ritual_get_28QGraphicsAnchorLayoutPrivate10GraphParts16trunkCons'
          'traints',
      )
      from . import QSimplexConstraint
      return QList[QSimplexConstraint]._cuteInside(address, self)

    @nonTrunkConstraints.GET
    def _getNonTrunkConstraints(self) -> QList[QSimplexConstraint]:
      """
      Reads Qt's data member 'QList<QSimplexConstraint *>
      QGraphicsAnchorLayoutPrivate::GraphParts::nonTrunkConstraints' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QGraphicsAnchorLayoutPrivate::GraphParts. It
      keeps this object alive while it is held.
      """
      #  reads the data member QList<QSimplexConstraint *>
      #      QGraphicsAnchorLayoutPrivate::GraphParts::nonTrunkConstraints
      address = self.uglySide.call(
          'ritual_get_28QGraphicsAnchorLayoutPrivate10GraphParts19nonTrunkC'
          'onstraints',
      )
      from . import QSimplexConstraint
      return QList[QSimplexConstraint]._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @trunkConstraints.SET
    def _setTrunkConstraints(self, value: QList[QSimplexConstraint]) -> None:
      """
      Writes Qt's data member 'QList<QSimplexConstraint *>
      QGraphicsAnchorLayoutPrivate::GraphParts::trunkConstraints'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      from . import QSimplexConstraint
      if isinstance(value, (list, tuple)):
        value = QList[QSimplexConstraint](value)
      if not isinstance(value, QList[QSimplexConstraint]):
        raise TypeException(
            'trunkConstraints', value, QList[QSimplexConstraint])
      #  writes the data member QList<QSimplexConstraint *>
      #      QGraphicsAnchorLayoutPrivate::GraphParts::trunkConstraints
      self.uglySide.call(
          'ritual_set_28QGraphicsAnchorLayoutPrivate10GraphParts16trunkCons'
          'traints',
          self._valueOf(value),
      )

    @nonTrunkConstraints.SET
    def _setNonTrunkConstraints(
        self,
        value: QList[QSimplexConstraint],
    ) -> None:
      """
      Writes Qt's data member 'QList<QSimplexConstraint *>
      QGraphicsAnchorLayoutPrivate::GraphParts::nonTrunkConstraints'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QSimplexConstraint
      if isinstance(value, (list, tuple)):
        value = QList[QSimplexConstraint](value)
      if not isinstance(value, QList[QSimplexConstraint]):
        raise TypeException(
            'nonTrunkConstraints', value, QList[QSimplexConstraint])
      #  writes the data member QList<QSimplexConstraint *>
      #      QGraphicsAnchorLayoutPrivate::GraphParts::nonTrunkConstraints
      self.uglySide.call(
          'ritual_set_28QGraphicsAnchorLayoutPrivate10GraphParts19nonTrunkC'
          'onstraints',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> GraphParts:
      """
      Gives a new QGraphicsAnchorLayoutPrivate::GraphParts made by Qt's copy
      constructor: a C++ QGraphicsAnchorLayoutPrivate::GraphParts of its own,
      which Python owns, holding what this one holds.
      """
      return QGraphicsAnchorLayoutPrivate.GraphParts(self)

    def __deepcopy__(self, memo: dict) -> GraphParts:
      """As '__copy__': C++ copies a QGraphicsAnchorLayoutPrivate::GraphParts whole."""
      return QGraphicsAnchorLayoutPrivate.GraphParts(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QGraphicsAnchorLayoutPrivate::GraphParts::GraphParts()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgraphicsanchorlayoutprivate-graphparts.html
      """
      #  QGraphicsAnchorLayoutPrivate::GraphParts::GraphParts()
      self._noteCreation(
          QGraphicsAnchorLayoutPrivate.GraphParts, lambda: Rituals.callFrom(
              'QtWidgets',
              'ritual_ZN28QGraphicsAnchorLayoutPrivate10GraphPartsC1Ev'))

    @overload(THIS)
    def __init__(
        self,
        other: QGraphicsAnchorLayoutPrivate.GraphParts,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QGraphicsAnchorLayoutPrivate::GraphParts::GraphParts(const
      QGraphicsAnchorLayoutPrivate::GraphParts &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgraphicsanchorlayoutprivate-graphparts.html

      Parameters
      ----------

      other : QGraphicsAnchorLayoutPrivate.GraphParts
        Passed on as a value: Qt reads the C++
        QGraphicsAnchorLayoutPrivate::GraphParts, which stays Python's own.
      """
      #  QGraphicsAnchorLayoutPrivate::GraphParts::GraphParts(const
      #      QGraphicsAnchorLayoutPrivate::GraphParts &other)
      self._noteCreation(
          QGraphicsAnchorLayoutPrivate.GraphParts, lambda: Rituals.callFrom(
              'QtWidgets',
              'ritual_ZN28QGraphicsAnchorLayoutPrivate10GraphPartsC1ERKS0_',
              self._valueOf(other)))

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QGraphicsAnchorLayout)
  @overload(NoneType)
  def get(
      q: Optional[QGraphicsAnchorLayout],
  ) -> Optional[QGraphicsAnchorLayoutPrivate]:
    """
    Calls Qt's 'QGraphicsAnchorLayoutPrivate
    *QGraphicsAnchorLayoutPrivate::get(QGraphicsAnchorLayout *q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsanchorlayoutprivate.html#get

    Parameters
    ----------

    q : Optional[QGraphicsAnchorLayout]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QGraphicsAnchorLayoutPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsAnchorLayoutPrivate
    #      *QGraphicsAnchorLayoutPrivate::get(QGraphicsAnchorLayout *q)
    address = Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN28QGraphicsAnchorLayoutPrivate3getEP21QGraphicsAnchorLayo'
        'ut', CuteMixin._addressOf(q))
    return QGraphicsAnchorLayoutPrivate._cuteAt(address)

  @staticmethod
  @overload(Qt.AnchorPoint)
  def oppositeEdge(edge: Qt.AnchorPoint) -> Qt.AnchorPoint:
    """
    Calls Qt's 'Qt::AnchorPoint
    QGraphicsAnchorLayoutPrivate::oppositeEdge(Qt::AnchorPoint edge)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsanchorlayoutprivate.html#oppositeEdge

    Parameters
    ----------

    edge : Qt.AnchorPoint
      Passed on as its number.

    Returns
    -------

    Qt.AnchorPoint
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.AnchorPoint(number)'
      gives.
    """
    #  Qt::AnchorPoint
    #      QGraphicsAnchorLayoutPrivate::oppositeEdge(Qt::AnchorPoint edge)
    return Qt.AnchorPoint(Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN28QGraphicsAnchorLayoutPrivate12oppositeEdgeEN2Qt11Anchor'
        'PointE', edge.value))

  @staticmethod
  @overload(Qt.AnchorPoint)
  def edgeOrientation(edge: Qt.AnchorPoint) -> Qt.Orientation:
    """
    Calls Qt's 'Qt::Orientation
    QGraphicsAnchorLayoutPrivate::edgeOrientation(Qt::AnchorPoint edge)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsanchorlayoutprivate.html#edgeOrientation

    Parameters
    ----------

    edge : Qt.AnchorPoint
      Passed on as its number.

    Returns
    -------

    Qt.Orientation
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.Orientation(number)'
      gives.
    """
    #  Qt::Orientation
    #      QGraphicsAnchorLayoutPrivate::edgeOrientation(Qt::AnchorPoint
    #      edge)
    return Qt.Orientation(Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN28QGraphicsAnchorLayoutPrivate15edgeOrientationEN2Qt11Anc'
        'horPointE', edge.value))

  @staticmethod
  @overload(Qt.AnchorPoint, Qt.Orientation)
  def pickEdge(
      edge: Qt.AnchorPoint,
      orientation: Qt.Orientation,
  ) -> Qt.AnchorPoint:
    """
    Calls Qt's 'Qt::AnchorPoint
    QGraphicsAnchorLayoutPrivate::pickEdge(Qt::AnchorPoint edge,
    Qt::Orientation orientation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsanchorlayoutprivate.html#pickEdge

    Parameters
    ----------

    edge : Qt.AnchorPoint
      Passed on as its number.

    orientation : Qt.Orientation
      Passed on as its number.

    Returns
    -------

    Qt.AnchorPoint
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.AnchorPoint(number)'
      gives.
    """
    #  Qt::AnchorPoint QGraphicsAnchorLayoutPrivate::pickEdge(Qt::AnchorPoint
    #      edge, Qt::Orientation orientation)
    return Qt.AnchorPoint(Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN28QGraphicsAnchorLayoutPrivate8pickEdgeEN2Qt11AnchorPoint'
        'ENS0_11OrientationE', edge.value, orientation.value))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGraphicsAnchorLayoutPrivate'

  #  Qt's '~QGraphicsAnchorLayoutPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QGraphicsAnchorLayoutPrivate behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN28QGraphicsAnchorLayoutPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGraphicsAnchorLayoutPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  items = Field()
  calculateGraphCacheDirty = Field()
  styleInfoDirty = Field()
  cachedStyleInfo = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @items.GET
  def _getItems(self) -> QList[QGraphicsLayoutItem]:
    """
    Reads Qt's data member 'QList<QGraphicsLayoutItem *>
    QGraphicsAnchorLayoutPrivate::items' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QGraphicsAnchorLayoutPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QGraphicsLayoutItem *>
    #      QGraphicsAnchorLayoutPrivate::items
    address = self.uglySide.call(
        'ritual_get_28QGraphicsAnchorLayoutPrivate5items',
    )
    from . import QGraphicsLayoutItem
    return QList[QGraphicsLayoutItem]._cuteInside(address, self)

  @calculateGraphCacheDirty.GET
  def _getCalculateGraphCacheDirty(self) -> int:
    """
    Reads Qt's data member 'uint
    QGraphicsAnchorLayoutPrivate::calculateGraphCacheDirty'.
    """
    #  reads the data member uint
    #      QGraphicsAnchorLayoutPrivate::calculateGraphCacheDirty
    return self.uglySide.call(
        'ritual_get_28QGraphicsAnchorLayoutPrivate24calculateGraphCacheDirt'
        'y',
    )

  @styleInfoDirty.GET
  def _getStyleInfoDirty(self) -> int:
    """
    Reads Qt's data member 'uint
    QGraphicsAnchorLayoutPrivate::styleInfoDirty'.
    """
    #  reads the data member uint
    #      QGraphicsAnchorLayoutPrivate::styleInfoDirty
    return self.uglySide.call(
        'ritual_get_28QGraphicsAnchorLayoutPrivate14styleInfoDirty',
    )

  @cachedStyleInfo.GET
  def _getCachedStyleInfo(self) -> QLayoutStyleInfo:
    """
    Reads Qt's data member 'QLayoutStyleInfo
    QGraphicsAnchorLayoutPrivate::cachedStyleInfo' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGraphicsAnchorLayoutPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QLayoutStyleInfo
    #      QGraphicsAnchorLayoutPrivate::cachedStyleInfo
    address = self.uglySide.call(
        'ritual_get_28QGraphicsAnchorLayoutPrivate15cachedStyleInfo',
    )
    from . import QLayoutStyleInfo
    return QLayoutStyleInfo._cuteInside(address, self)

  def styleInfo(self) -> Optional[QLayoutStyleInfo]:
    """
    Calls Qt's 'QLayoutStyleInfo &QGraphicsAnchorLayoutPrivate::styleInfo()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsanchorlayoutprivate.html#styleInfo

    Returns
    -------

    Optional[QLayoutStyleInfo]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QLayoutStyleInfo &QGraphicsAnchorLayoutPrivate::styleInfo() const
    address = self.uglySide.call(
        'ritual_ZNK28QGraphicsAnchorLayoutPrivate9styleInfoEv',
    )
    from . import QLayoutStyleInfo
    return QLayoutStyleInfo._cuteAt(address)

  @overload(QGraphicsLayoutItem, Qt.AnchorPoint)
  @overload(NoneType, Qt.AnchorPoint)
  def internalVertex(
      self,
      item: Optional[QGraphicsLayoutItem],
      edge: Qt.AnchorPoint,
  ) -> Optional[int]:
    """
    Calls Qt's 'AnchorVertex
    *QGraphicsAnchorLayoutPrivate::internalVertex(const QGraphicsLayoutItem
    *item, Qt::AnchorPoint edge) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsanchorlayoutprivate.html#internalVertex

    Parameters
    ----------

    item : Optional[QGraphicsLayoutItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    edge : Qt.AnchorPoint
      Passed on as its number.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'AnchorVertex *', as a number; None when Qt
      gave back no address.
    """
    #  AnchorVertex *QGraphicsAnchorLayoutPrivate::internalVertex(const
    #      QGraphicsLayoutItem *item, Qt::AnchorPoint edge) const
    return self.uglySide.call(
        'ritual_ZNK28QGraphicsAnchorLayoutPrivate14internalVertexEPK19QGrap'
        'hicsLayoutItemN2Qt11AnchorPointE',
        self._addressOf(item, 'QGraphicsLayoutItem'), edge.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @items.SET
  def _setItems(self, value: QList[QGraphicsLayoutItem]) -> None:
    """
    Writes Qt's data member 'QList<QGraphicsLayoutItem *>
    QGraphicsAnchorLayoutPrivate::items'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QGraphicsLayoutItem
    if isinstance(value, (list, tuple)):
      value = QList[QGraphicsLayoutItem](value)
    if not isinstance(value, QList[QGraphicsLayoutItem]):
      raise TypeException('items', value, QList[QGraphicsLayoutItem])
    #  writes the data member QList<QGraphicsLayoutItem *>
    #      QGraphicsAnchorLayoutPrivate::items
    self.uglySide.call(
        'ritual_set_28QGraphicsAnchorLayoutPrivate5items',
        self._valueOf(value),
    )

  @calculateGraphCacheDirty.SET
  def _setCalculateGraphCacheDirty(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QGraphicsAnchorLayoutPrivate::calculateGraphCacheDirty'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('calculateGraphCacheDirty', value, int)
    #  writes the data member uint
    #      QGraphicsAnchorLayoutPrivate::calculateGraphCacheDirty
    self.uglySide.call(
        'ritual_set_28QGraphicsAnchorLayoutPrivate24calculateGraphCacheDirt'
        'y',
        value,
    )

  @styleInfoDirty.SET
  def _setStyleInfoDirty(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QGraphicsAnchorLayoutPrivate::styleInfoDirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('styleInfoDirty', value, int)
    #  writes the data member uint
    #      QGraphicsAnchorLayoutPrivate::styleInfoDirty
    self.uglySide.call(
        'ritual_set_28QGraphicsAnchorLayoutPrivate14styleInfoDirty', value,
    )

  @cachedStyleInfo.SET
  def _setCachedStyleInfo(self, value: QLayoutStyleInfo) -> None:
    """
    Writes Qt's data member 'QLayoutStyleInfo
    QGraphicsAnchorLayoutPrivate::cachedStyleInfo'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QLayoutStyleInfo
    if not isinstance(value, QLayoutStyleInfo):
      raise TypeException('cachedStyleInfo', value, QLayoutStyleInfo)
    #  writes the data member QLayoutStyleInfo
    #      QGraphicsAnchorLayoutPrivate::cachedStyleInfo
    self.uglySide.call(
        'ritual_set_28QGraphicsAnchorLayoutPrivate15cachedStyleInfo',
        self._valueOf(value),
    )

  @overload(QRectF)
  def setItemsGeometries(self, geom: QRectF) -> None:
    """
    Calls Qt's 'void QGraphicsAnchorLayoutPrivate::setItemsGeometries(const
    QRectF &geom)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsanchorlayoutprivate.html

    Parameters
    ----------

    geom : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QGraphicsAnchorLayoutPrivate::setItemsGeometries(const QRectF
    #      &geom)
    self.uglySide.call(
        'ritual_ZN28QGraphicsAnchorLayoutPrivate18setItemsGeometriesERK6QRe'
        'ctF',
        self._valueOf(geom),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGraphicsAnchorLayoutPrivate:
    """
    Gives a new QGraphicsAnchorLayoutPrivate made by Qt's copy constructor: a
    C++ QGraphicsAnchorLayoutPrivate of its own, which Python owns, holding
    what this one holds.
    """
    return QGraphicsAnchorLayoutPrivate(self)

  def __deepcopy__(self, memo: dict) -> QGraphicsAnchorLayoutPrivate:
    """As '__copy__': C++ copies a QGraphicsAnchorLayoutPrivate whole."""
    return QGraphicsAnchorLayoutPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QGraphicsAnchorLayoutPrivate::QGraphicsAnchorLayoutPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsanchorlayoutprivate.html
    """
    #  QGraphicsAnchorLayoutPrivate::QGraphicsAnchorLayoutPrivate()
    self._noteCreation(
        QGraphicsAnchorLayoutPrivate, lambda: Rituals.callFrom(
            'QtWidgets', 'ritual_ZN28QGraphicsAnchorLayoutPrivateC1Ev'))

  @overload(THIS)
  def __init__(self, other: QGraphicsAnchorLayoutPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QGraphicsAnchorLayoutPrivate::QGraphicsAnchorLayoutPrivate(const
    QGraphicsAnchorLayoutPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsanchorlayoutprivate.html

    Parameters
    ----------

    other : QGraphicsAnchorLayoutPrivate
      Passed on as a value: Qt reads the C++ QGraphicsAnchorLayoutPrivate,
      which stays Python's own.
    """
    #  QGraphicsAnchorLayoutPrivate::QGraphicsAnchorLayoutPrivate(const
    #      QGraphicsAnchorLayoutPrivate &other)
    self._noteCreation(
        QGraphicsAnchorLayoutPrivate, lambda: Rituals.callFrom(
            'QtWidgets', 'ritual_ZN28QGraphicsAnchorLayoutPrivateC1ERKS_',
            self._valueOf(other)))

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

  def q_func(self) -> Optional[QGraphicsAnchorLayout]:
    """
    Calls Qt's 'QGraphicsAnchorLayout
    *QGraphicsAnchorLayoutPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsanchorlayoutprivate.html#q_func

    Returns
    -------

    Optional[QGraphicsAnchorLayout]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsAnchorLayout *QGraphicsAnchorLayoutPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN28QGraphicsAnchorLayoutPrivate6q_funcEv',
    )
    from . import QGraphicsAnchorLayout
    return QGraphicsAnchorLayout._cuteAt(address)

  @overload(QGraphicsLayoutItem, Qt.Orientation)
  @overload(NoneType, Qt.Orientation)
  def removeCenterConstraints(
      self,
      item: Optional[QGraphicsLayoutItem],
      orientation: Qt.Orientation,
  ) -> None:
    """
    Calls Qt's 'void
    QGraphicsAnchorLayoutPrivate::removeCenterConstraints(QGraphicsLayoutItem
    *item, Qt::Orientation orientation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsanchorlayoutprivate.html

    Parameters
    ----------

    item : Optional[QGraphicsLayoutItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    orientation : Qt.Orientation
      Passed on as its number.
    """
    #  void QGraphicsAnchorLayoutPrivate::removeCenterConstraints(
    #      QGraphicsLayoutItem *item, Qt::Orientation orientation)
    self.uglySide.call(
        'ritual_ZN28QGraphicsAnchorLayoutPrivate23removeCenterConstraintsEP'
        '19QGraphicsLayoutItemN2Qt11OrientationE',
        self._addressOf(item, 'QGraphicsLayoutItem'), orientation.value,
    )

  @overload(int)
  @overload(NoneType)
  def acquireGraphicsAnchor(
      self,
      data: Optional[int],
  ) -> Optional[QGraphicsAnchor]:
    """
    Calls Qt's 'QGraphicsAnchor
    *QGraphicsAnchorLayoutPrivate::acquireGraphicsAnchor(AnchorData *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsanchorlayoutprivate.html

    Parameters
    ----------

    data : Optional[int]
      The address of a 'AnchorData', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    Returns
    -------

    Optional[QGraphicsAnchor]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsAnchor
    #      *QGraphicsAnchorLayoutPrivate::acquireGraphicsAnchor(AnchorData
    #      *data)
    address = self.uglySide.call(
        'ritual_ZN28QGraphicsAnchorLayoutPrivate21acquireGraphicsAnchorEPN2'
        '2QtGraphicsAnchorLayout10AnchorDataE',
        data,
    )
    from . import QGraphicsAnchor
    return QGraphicsAnchor._cuteAt(address)

  @overload(
      QGraphicsLayoutItem, Qt.AnchorPoint, QGraphicsLayoutItem,
      Qt.AnchorPoint,
  )
  @overload(QGraphicsLayoutItem, Qt.AnchorPoint, NoneType, Qt.AnchorPoint)
  @overload(NoneType, Qt.AnchorPoint, QGraphicsLayoutItem, Qt.AnchorPoint)
  @overload(NoneType, Qt.AnchorPoint, NoneType, Qt.AnchorPoint)
  def getAnchor(
      self,
      firstItem: Optional[QGraphicsLayoutItem],
      firstEdge: Qt.AnchorPoint,
      secondItem: Optional[QGraphicsLayoutItem],
      secondEdge: Qt.AnchorPoint,
  ) -> Optional[QGraphicsAnchor]:
    """
    Calls Qt's 'QGraphicsAnchor
    *QGraphicsAnchorLayoutPrivate::getAnchor(QGraphicsLayoutItem *firstItem,
    Qt::AnchorPoint firstEdge, QGraphicsLayoutItem *secondItem,
    Qt::AnchorPoint secondEdge)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsanchorlayoutprivate.html#getAnchor

    Parameters
    ----------

    firstItem : Optional[QGraphicsLayoutItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    firstEdge : Qt.AnchorPoint
      Passed on as its number.

    secondItem : Optional[QGraphicsLayoutItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    secondEdge : Qt.AnchorPoint
      Passed on as its number.

    Returns
    -------

    Optional[QGraphicsAnchor]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsAnchor
    #      *QGraphicsAnchorLayoutPrivate::getAnchor(QGraphicsLayoutItem
    #      *firstItem, Qt::AnchorPoint firstEdge, QGraphicsLayoutItem
    #      *secondItem, Qt::AnchorPoint secondEdge)
    address = self.uglySide.call(
        'ritual_ZN28QGraphicsAnchorLayoutPrivate9getAnchorEP19QGraphicsLayo'
        'utItemN2Qt11AnchorPointES1_S3_',
        self._addressOf(firstItem, 'QGraphicsLayoutItem'), firstEdge.value,
        self._addressOf(secondItem, 'QGraphicsLayoutItem'), secondEdge.value,
    )
    from . import QGraphicsAnchor
    return QGraphicsAnchor._cuteAt(address)

  @overload(Qt.Orientation)
  def restoreSimplifiedGraph(self, orientation: Qt.Orientation) -> None:
    """
    Calls Qt's 'void
    QGraphicsAnchorLayoutPrivate::restoreSimplifiedGraph(Qt::Orientation
    orientation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsanchorlayoutprivate.html

    Parameters
    ----------

    orientation : Qt.Orientation
      Passed on as its number.
    """
    #  void QGraphicsAnchorLayoutPrivate::restoreSimplifiedGraph(Qt::
    #      Orientation orientation)
    self.uglySide.call(
        'ritual_ZN28QGraphicsAnchorLayoutPrivate22restoreSimplifiedGraphEN2'
        'Qt11OrientationE',
        orientation.value,
    )

  @overload(int)
  @overload(NoneType)
  def restoreSimplifiedAnchor(self, edge: Optional[int]) -> None:
    """
    Calls Qt's 'void
    QGraphicsAnchorLayoutPrivate::restoreSimplifiedAnchor(AnchorData *edge)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsanchorlayoutprivate.html

    Parameters
    ----------

    edge : Optional[int]
      The address of a 'AnchorData', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.
    """
    #  void QGraphicsAnchorLayoutPrivate::restoreSimplifiedAnchor(AnchorData
    #      *edge)
    self.uglySide.call(
        'ritual_ZN28QGraphicsAnchorLayoutPrivate23restoreSimplifiedAnchorEP'
        'N22QtGraphicsAnchorLayout10AnchorDataE',
        edge,
    )

  @overload(int)
  @overload(NoneType)
  def restoreSimplifiedConstraints(self, parallel: Optional[int]) -> None:
    """
    Calls Qt's 'void
    QGraphicsAnchorLayoutPrivate::restoreSimplifiedConstraints(
    ParallelAnchorData *parallel)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsanchorlayoutprivate.html

    Parameters
    ----------

    parallel : Optional[int]
      The address of a 'ParallelAnchorData', which no cute class stands for,
      as a number: an int, passed on as it is. None is passed on as no
      address.
    """
    #  void QGraphicsAnchorLayoutPrivate::restoreSimplifiedConstraints(
    #      ParallelAnchorData *parallel)
    self.uglySide.call(
        'ritual_ZN28QGraphicsAnchorLayoutPrivate28restoreSimplifiedConstrai'
        'ntsEPN22QtGraphicsAnchorLayout18ParallelAnchorDataE',
        parallel,
    )

  @overload(Qt.Orientation)
  def restoreVertices(self, orientation: Qt.Orientation) -> None:
    """
    Calls Qt's 'void
    QGraphicsAnchorLayoutPrivate::restoreVertices(Qt::Orientation
    orientation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsanchorlayoutprivate.html#restoreVertices

    Parameters
    ----------

    orientation : Qt.Orientation
      Passed on as its number.
    """
    #  void QGraphicsAnchorLayoutPrivate::restoreVertices(Qt::Orientation
    #      orientation)
    self.uglySide.call(
        'ritual_ZN28QGraphicsAnchorLayoutPrivate15restoreVerticesEN2Qt11Ori'
        'entationE',
        orientation.value,
    )

  @overload(Qt.Orientation)
  def findPaths(self, orientation: Qt.Orientation) -> None:
    """
    Calls Qt's 'void QGraphicsAnchorLayoutPrivate::findPaths(Qt::Orientation
    orientation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsanchorlayoutprivate.html#findPaths

    Parameters
    ----------

    orientation : Qt.Orientation
      Passed on as its number.
    """
    #  void QGraphicsAnchorLayoutPrivate::findPaths(Qt::Orientation
    #      orientation)
    self.uglySide.call(
        'ritual_ZN28QGraphicsAnchorLayoutPrivate9findPathsEN2Qt11Orientatio'
        'nE',
        orientation.value,
    )

  @overload(Qt.Orientation)
  def updateAnchorSizes(self, orientation: Qt.Orientation) -> None:
    """
    Calls Qt's 'void
    QGraphicsAnchorLayoutPrivate::updateAnchorSizes(Qt::Orientation
    orientation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsanchorlayoutprivate.html

    Parameters
    ----------

    orientation : Qt.Orientation
      Passed on as its number.
    """
    #  void QGraphicsAnchorLayoutPrivate::updateAnchorSizes(Qt::Orientation
    #      orientation)
    self.uglySide.call(
        'ritual_ZN28QGraphicsAnchorLayoutPrivate17updateAnchorSizesEN2Qt11O'
        'rientationE',
        orientation.value,
    )

  @overload(Qt.Orientation)
  def getGraphParts(self, orientation: Qt.Orientation) -> GraphParts:
    """
    Calls Qt's 'GraphParts
    QGraphicsAnchorLayoutPrivate::getGraphParts(Qt::Orientation
    orientation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsanchorlayoutprivate.html#getGraphParts

    Parameters
    ----------

    orientation : Qt.Orientation
      Passed on as its number.

    Returns
    -------

    GraphParts
      A new cute QGraphicsAnchorLayoutPrivate::GraphParts around the copy Qt
      gave back. Python owns it.
    """
    #  GraphParts QGraphicsAnchorLayoutPrivate::getGraphParts(Qt::Orientation
    #      orientation)
    address = self.uglySide.call(
        'ritual_ZN28QGraphicsAnchorLayoutPrivate13getGraphPartsEN2Qt11Orien'
        'tationE',
        orientation.value,
    )
    return QGraphicsAnchorLayoutPrivate.GraphParts._cuteOwning(address)

  @overload(int, object)
  @overload(NoneType, object)
  def identifyNonFloatItems_helper(
      self,
      ad: Optional[int],
      nonFloatingItemsIdentifiedSoFar: object,
  ) -> None:
    """
    Calls Qt's 'void
    QGraphicsAnchorLayoutPrivate::identifyNonFloatItems_helper(const
    AnchorData *ad, QSet<QGraphicsLayoutItem *>
    *nonFloatingItemsIdentifiedSoFar)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsanchorlayoutprivate.html

    Parameters
    ----------

    ad : Optional[int]
      The address of a 'AnchorData', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    nonFloatingItemsIdentifiedSoFar : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QGraphicsAnchorLayoutPrivate::identifyNonFloatItems_helper(const
    #      AnchorData *ad, QSet<QGraphicsLayoutItem *>
    #      *nonFloatingItemsIdentifiedSoFar)
    nonFloatingItemsIdentifiedSoFar = self._memoryOf(
        nonFloatingItemsIdentifiedSoFar, ctypes.c_void_p, True)
    self.uglySide.call(
        'ritual_ZN28QGraphicsAnchorLayoutPrivate28identifyNonFloatItems_hel'
        'perEPKN22QtGraphicsAnchorLayout10AnchorDataEP4QSetIP19QGraphicsLay'
        'outItemE',
        ad, nonFloatingItemsIdentifiedSoFar[0],
    )

  @overload(Qt.Orientation, int, int)
  @overload(Qt.Orientation, int, NoneType)
  @overload(Qt.Orientation, NoneType, int)
  @overload(Qt.Orientation, NoneType, NoneType)
  def changeLayoutVertex(
      self,
      orientation: Qt.Orientation,
      oldV: Optional[int],
      newV: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void
    QGraphicsAnchorLayoutPrivate::changeLayoutVertex(Qt::Orientation
    orientation, AnchorVertex *oldV, AnchorVertex *newV)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsanchorlayoutprivate.html

    Parameters
    ----------

    orientation : Qt.Orientation
      Passed on as its number.

    oldV : Optional[int]
      The address of a 'AnchorVertex', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    newV : Optional[int]
      The address of a 'AnchorVertex', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.
    """
    #  void QGraphicsAnchorLayoutPrivate::changeLayoutVertex(Qt::Orientation
    #      orientation, AnchorVertex *oldV, AnchorVertex *newV)
    self.uglySide.call(
        'ritual_ZN28QGraphicsAnchorLayoutPrivate18changeLayoutVertexEN2Qt11'
        'OrientationEPN22QtGraphicsAnchorLayout12AnchorVertexES4_',
        orientation.value, oldV, newV,
    )

  @overload(QGraphicsLayoutItem, Qt.AnchorPoint)
  @overload(NoneType, Qt.AnchorPoint)
  def addInternalVertex(
      self,
      item: Optional[QGraphicsLayoutItem],
      edge: Qt.AnchorPoint,
  ) -> Optional[int]:
    """
    Calls Qt's 'AnchorVertex
    *QGraphicsAnchorLayoutPrivate::addInternalVertex(QGraphicsLayoutItem
    *item, Qt::AnchorPoint edge)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsanchorlayoutprivate.html

    Parameters
    ----------

    item : Optional[QGraphicsLayoutItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    edge : Qt.AnchorPoint
      Passed on as its number.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'AnchorVertex *', as a number; None when Qt
      gave back no address.
    """
    #  AnchorVertex *QGraphicsAnchorLayoutPrivate::addInternalVertex(
    #      QGraphicsLayoutItem *item, Qt::AnchorPoint edge)
    return self.uglySide.call(
        'ritual_ZN28QGraphicsAnchorLayoutPrivate17addInternalVertexEP19QGra'
        'phicsLayoutItemN2Qt11AnchorPointE',
        self._addressOf(item, 'QGraphicsLayoutItem'), edge.value,
    )

  @overload(Qt.Orientation)
  def calculateVertexPositions(self, orientation: Qt.Orientation) -> None:
    """
    Calls Qt's 'void
    QGraphicsAnchorLayoutPrivate::calculateVertexPositions(Qt::Orientation
    orientation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsanchorlayoutprivate.html

    Parameters
    ----------

    orientation : Qt.Orientation
      Passed on as its number.
    """
    #  void QGraphicsAnchorLayoutPrivate::calculateVertexPositions(Qt::
    #      Orientation orientation)
    self.uglySide.call(
        'ritual_ZN28QGraphicsAnchorLayoutPrivate24calculateVertexPositionsE'
        'N2Qt11OrientationE',
        orientation.value,
    )

  @overload(Qt.Orientation)
  def setupEdgesInterpolation(self, orientation: Qt.Orientation) -> None:
    """
    Calls Qt's 'void
    QGraphicsAnchorLayoutPrivate::setupEdgesInterpolation(Qt::Orientation
    orientation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsanchorlayoutprivate.html

    Parameters
    ----------

    orientation : Qt.Orientation
      Passed on as its number.
    """
    #  void QGraphicsAnchorLayoutPrivate::setupEdgesInterpolation(Qt::
    #      Orientation orientation)
    self.uglySide.call(
        'ritual_ZN28QGraphicsAnchorLayoutPrivate23setupEdgesInterpolationEN'
        '2Qt11OrientationE',
        orientation.value,
    )

  @overload(int, int)
  @overload(int, NoneType)
  @overload(NoneType, int)
  @overload(NoneType, NoneType)
  def interpolateEdge(
      self,
      base: Optional[int],
      edge: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void
    QGraphicsAnchorLayoutPrivate::interpolateEdge(AnchorVertex *base,
    AnchorData *edge)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsanchorlayoutprivate.html#interpolateEdge

    Parameters
    ----------

    base : Optional[int]
      The address of a 'AnchorVertex', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    edge : Optional[int]
      The address of a 'AnchorData', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.
    """
    #  void QGraphicsAnchorLayoutPrivate::interpolateEdge(AnchorVertex *base,
    #      AnchorData *edge)
    self.uglySide.call(
        'ritual_ZN28QGraphicsAnchorLayoutPrivate15interpolateEdgeEPN22QtGra'
        'phicsAnchorLayout12AnchorVertexEPNS0_10AnchorDataE',
        base, edge,
    )

  @overload()
  @overload(str)
  def dumpGraph(self, name: str = '') -> None:
    """
    Calls Qt's 'void QGraphicsAnchorLayoutPrivate::dumpGraph(const QString
    &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsanchorlayoutprivate.html#dumpGraph

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void QGraphicsAnchorLayoutPrivate::dumpGraph(const QString &name)
    self.uglySide.call(
        'ritual_ZN28QGraphicsAnchorLayoutPrivate9dumpGraphERK7QString', name,
    )

  @staticmethod
  def addAnchor(*__, **_) -> Never:
    """
    Qt's 'QGraphicsAnchor
    *QGraphicsAnchorLayoutPrivate::addAnchor(QGraphicsLayoutItem *firstItem,
    Qt::AnchorPoint firstEdge, QGraphicsLayoutItem *secondItem,
    Qt::AnchorPoint secondEdge, qreal *spacing)': leans on
    'QtGraphicsAnchorLayout::AnchorData::refreshSizeHints(QLayoutStyleInfo
    const*)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsAnchorLayoutPrivate.addAnchor' has no cute function yet. "
        "Qt's 'QGraphicsAnchor "
        "*QGraphicsAnchorLayoutPrivate::addAnchor(QGraphicsLayoutItem "
        "*firstItem, Qt::AnchorPoint firstEdge, QGraphicsLayoutItem "
        "*secondItem, Qt::AnchorPoint secondEdge, qreal *spacing)': leans "
        "on "
        "'QtGraphicsAnchorLayout::AnchorData::refreshSizeHints(QLayoutStyleI"
        "nfo const*)', which Qt's source does not mark for use from outside "
        "Qt and has no code for that could be taken.")

  @staticmethod
  def addAnchorMaybeParallel(*__, **_) -> Never:
    """
    Qt's 'AnchorData
    *QGraphicsAnchorLayoutPrivate::addAnchorMaybeParallel(AnchorData
    *newAnchor, bool *feasible)': leans on
    'QtGraphicsAnchorLayout::ParallelAnchorData::calculateSizeHints()', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsAnchorLayoutPrivate.addAnchorMaybeParallel' has no cute "
        "function yet. Qt's 'AnchorData "
        "*QGraphicsAnchorLayoutPrivate::addAnchorMaybeParallel(AnchorData "
        "*newAnchor, bool *feasible)': leans on "
        "'QtGraphicsAnchorLayout::ParallelAnchorData::calculateSizeHints()',"
        " which Qt's source does not mark for use from outside Qt and has "
        "no code for that could be taken.")

  @staticmethod
  def addAnchor_helper(*__, **_) -> Never:
    """
    Qt's 'void
    QGraphicsAnchorLayoutPrivate::addAnchor_helper(QGraphicsLayoutItem
    *firstItem, Qt::AnchorPoint firstEdge, QGraphicsLayoutItem *secondItem,
    Qt::AnchorPoint secondEdge, AnchorData *data)': leans on
    'QtGraphicsAnchorLayout::AnchorData::refreshSizeHints(QLayoutStyleInfo
    const*)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsAnchorLayoutPrivate.addAnchor_helper' has no cute "
        "function yet. Qt's 'void "
        "QGraphicsAnchorLayoutPrivate::addAnchor_helper(QGraphicsLayoutItem "
        "*firstItem, Qt::AnchorPoint firstEdge, QGraphicsLayoutItem "
        "*secondItem, Qt::AnchorPoint secondEdge, AnchorData *data)': leans "
        "on "
        "'QtGraphicsAnchorLayout::AnchorData::refreshSizeHints(QLayoutStyleI"
        "nfo const*)', which Qt's source does not mark for use from outside "
        "Qt and has no code for that could be taken.")

  @staticmethod
  def calculateGraphs(*__, **_) -> Never:
    """
    - Qt's 'void QGraphicsAnchorLayoutPrivate::calculateGraphs()': leans on
      'QtGraphicsAnchorLayout::AnchorData::refreshSizeHints(QLayoutStyleInfo
      const*)', which Qt's source does not mark for use from outside Qt and
      has no code for that could be taken.
    - Qt's 'void
      QGraphicsAnchorLayoutPrivate::calculateGraphs(Qt::Orientation
      orientation)': leans on
      'QtGraphicsAnchorLayout::AnchorData::refreshSizeHints(QLayoutStyleInfo
      const*)', which Qt's source does not mark for use from outside Qt and
      has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsAnchorLayoutPrivate.calculateGraphs' has no cute "
        "function yet. Qt's 'void "
        "QGraphicsAnchorLayoutPrivate::calculateGraphs()': leans on "
        "'QtGraphicsAnchorLayout::AnchorData::refreshSizeHints(QLayoutStyleI"
        "nfo const*)', which Qt's source does not mark for use from outside "
        "Qt and has no code for that could be taken. Qt's 'void "
        "QGraphicsAnchorLayoutPrivate::calculateGraphs(Qt::Orientation "
        "orientation)': leans on "
        "'QtGraphicsAnchorLayout::AnchorData::refreshSizeHints(QLayoutStyleI"
        "nfo const*)', which Qt's source does not mark for use from outside "
        "Qt and has no code for that could be taken.")

  @staticmethod
  def calculateNonTrunk(*__, **_) -> Never:
    """
    Qt's 'bool QGraphicsAnchorLayoutPrivate::calculateNonTrunk(const
    QList<QSimplexConstraint *> &constraints, const QList<AnchorData *>
    &variables)': names 'QList<AnchorData *>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QGraphicsAnchorLayoutPrivate.calculateNonTrunk' has no cute "
        "function yet. Qt's 'bool "
        "QGraphicsAnchorLayoutPrivate::calculateNonTrunk(const "
        "QList<QSimplexConstraint *> &constraints, const QList<AnchorData "
        "*> &variables)': names 'QList<AnchorData *>', which has no cute "
        "class yet.")

  @staticmethod
  def calculateTrunk(*__, **_) -> Never:
    """
    Qt's 'bool QGraphicsAnchorLayoutPrivate::calculateTrunk(Qt::Orientation
    orientation, const GraphPath &trunkPath, const QList<QSimplexConstraint
    *> &constraints, const QList<AnchorData *> &variables)': names
    'GraphPath', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QGraphicsAnchorLayoutPrivate.calculateTrunk' has no cute function "
        "yet. Qt's 'bool "
        "QGraphicsAnchorLayoutPrivate::calculateTrunk(Qt::Orientation "
        "orientation, const GraphPath &trunkPath, const "
        "QList<QSimplexConstraint *> &constraints, const QList<AnchorData "
        "*> &variables)': names 'GraphPath', which has no cute class yet.")

  @staticmethod
  def constraintsFromPaths(*__, **_) -> Never:
    """
    Qt's 'void
    QGraphicsAnchorLayoutPrivate::constraintsFromPaths(Qt::Orientation
    orientation)': leans on
    'QtGraphicsAnchorLayout::GraphPath::constraint(QtGraphicsAnchorLayout::
    GraphPath const&) const', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsAnchorLayoutPrivate.constraintsFromPaths' has no cute "
        "function yet. Qt's 'void "
        "QGraphicsAnchorLayoutPrivate::constraintsFromPaths(Qt::Orientation "
        "orientation)': leans on "
        "'QtGraphicsAnchorLayout::GraphPath::constraint(QtGraphicsAnchorLayo"
        "ut::GraphPath const&) const', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def constraintsFromSizeHints(*__, **_) -> Never:
    """
    Qt's 'QList<QSimplexConstraint *>
    QGraphicsAnchorLayoutPrivate::constraintsFromSizeHints(const
    QList<AnchorData *> &anchors)': names 'QList<AnchorData *>', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QGraphicsAnchorLayoutPrivate.constraintsFromSizeHints' has no "
        "cute function yet. Qt's 'QList<QSimplexConstraint *> "
        "QGraphicsAnchorLayoutPrivate::constraintsFromSizeHints(const "
        "QList<AnchorData *> &anchors)': names 'QList<AnchorData *>', which "
        "has no cute class yet.")

  @staticmethod
  def correctEdgeDirection(*__, **_) -> Never:
    """
    Qt's 'void
    QGraphicsAnchorLayoutPrivate::correctEdgeDirection(QGraphicsLayoutItem
    *&firstItem, Qt::AnchorPoint &firstEdge, QGraphicsLayoutItem
    *&secondItem, Qt::AnchorPoint &secondEdge)': takes or gives a type that
    cannot be passed yet: QGraphicsLayoutItem *&.
    """
    raise NotImplementedError(
        "'QGraphicsAnchorLayoutPrivate.correctEdgeDirection' has no cute "
        "function yet. Qt's 'void "
        "QGraphicsAnchorLayoutPrivate::correctEdgeDirection(QGraphicsLayoutI"
        "tem *&firstItem, Qt::AnchorPoint &firstEdge, QGraphicsLayoutItem "
        "*&secondItem, Qt::AnchorPoint &secondEdge)': takes or gives a type "
        "that cannot be passed yet: QGraphicsLayoutItem *&.")

  @staticmethod
  def createCenterAnchors(*__, **_) -> Never:
    """
    Qt's 'void
    QGraphicsAnchorLayoutPrivate::createCenterAnchors(QGraphicsLayoutItem
    *item, Qt::AnchorPoint centerEdge)': leans on
    'QtGraphicsAnchorLayout::AnchorData::refreshSizeHints(QLayoutStyleInfo
    const*)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsAnchorLayoutPrivate.createCenterAnchors' has no cute "
        "function yet. Qt's 'void "
        "QGraphicsAnchorLayoutPrivate::createCenterAnchors(QGraphicsLayoutIt"
        "em *item, Qt::AnchorPoint centerEdge)': leans on "
        "'QtGraphicsAnchorLayout::AnchorData::refreshSizeHints(QLayoutStyleI"
        "nfo const*)', which Qt's source does not mark for use from outside "
        "Qt and has no code for that could be taken.")

  @staticmethod
  def createItemEdges(*__, **_) -> Never:
    """
    Qt's 'void
    QGraphicsAnchorLayoutPrivate::createItemEdges(QGraphicsLayoutItem
    *item)': leans on
    'QtGraphicsAnchorLayout::AnchorData::refreshSizeHints(QLayoutStyleInfo
    const*)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsAnchorLayoutPrivate.createItemEdges' has no cute "
        "function yet. Qt's 'void "
        "QGraphicsAnchorLayoutPrivate::createItemEdges(QGraphicsLayoutItem "
        "*item)': leans on "
        "'QtGraphicsAnchorLayout::AnchorData::refreshSizeHints(QLayoutStyleI"
        "nfo const*)', which Qt's source does not mark for use from outside "
        "Qt and has no code for that could be taken.")

  @staticmethod
  def createLayoutEdges(*__, **_) -> Never:
    """
    Qt's 'void QGraphicsAnchorLayoutPrivate::createLayoutEdges()': leans on
    'QtGraphicsAnchorLayout::AnchorData::refreshSizeHints(QLayoutStyleInfo
    const*)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsAnchorLayoutPrivate.createLayoutEdges' has no cute "
        "function yet. Qt's 'void "
        "QGraphicsAnchorLayoutPrivate::createLayoutEdges()': leans on "
        "'QtGraphicsAnchorLayout::AnchorData::refreshSizeHints(QLayoutStyleI"
        "nfo const*)', which Qt's source does not mark for use from outside "
        "Qt and has no code for that could be taken.")

  @staticmethod
  def deleteLayoutEdges(*__, **_) -> Never:
    """
    Qt's 'void QGraphicsAnchorLayoutPrivate::deleteLayoutEdges()': leans on
    'QtGraphicsAnchorLayout::AnchorData::refreshSizeHints(QLayoutStyleInfo
    const*)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsAnchorLayoutPrivate.deleteLayoutEdges' has no cute "
        "function yet. Qt's 'void "
        "QGraphicsAnchorLayoutPrivate::deleteLayoutEdges()': leans on "
        "'QtGraphicsAnchorLayout::AnchorData::refreshSizeHints(QLayoutStyleI"
        "nfo const*)', which Qt's source does not mark for use from outside "
        "Qt and has no code for that could be taken.")

  @staticmethod
  def hasConflicts(*__, **_) -> Never:
    """
    Qt's 'bool QGraphicsAnchorLayoutPrivate::hasConflicts() const': leans on
    'QtGraphicsAnchorLayout::AnchorData::refreshSizeHints(QLayoutStyleInfo
    const*)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsAnchorLayoutPrivate.hasConflicts' has no cute function "
        "yet. Qt's 'bool QGraphicsAnchorLayoutPrivate::hasConflicts() "
        "const': leans on "
        "'QtGraphicsAnchorLayout::AnchorData::refreshSizeHints(QLayoutStyleI"
        "nfo const*)', which Qt's source does not mark for use from outside "
        "Qt and has no code for that could be taken.")

  @staticmethod
  def identifyFloatItems(*__, **_) -> Never:
    """
    Qt's 'void QGraphicsAnchorLayoutPrivate::identifyFloatItems(const
    QSet<AnchorData *> &visited, Qt::Orientation orientation)': names
    'QSet<AnchorData *>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QGraphicsAnchorLayoutPrivate.identifyFloatItems' has no cute "
        "function yet. Qt's 'void "
        "QGraphicsAnchorLayoutPrivate::identifyFloatItems(const "
        "QSet<AnchorData *> &visited, Qt::Orientation orientation)': names "
        "'QSet<AnchorData *>', which has no cute class yet.")

  @staticmethod
  def refreshAllSizeHints(*__, **_) -> Never:
    """
    Qt's 'void
    QGraphicsAnchorLayoutPrivate::refreshAllSizeHints(Qt::Orientation
    orientation)': leans on
    'QtGraphicsAnchorLayout::AnchorData::refreshSizeHints(QLayoutStyleInfo
    const*)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsAnchorLayoutPrivate.refreshAllSizeHints' has no cute "
        "function yet. Qt's 'void "
        "QGraphicsAnchorLayoutPrivate::refreshAllSizeHints(Qt::Orientation "
        "orientation)': leans on "
        "'QtGraphicsAnchorLayout::AnchorData::refreshSizeHints(QLayoutStyleI"
        "nfo const*)', which Qt's source does not mark for use from outside "
        "Qt and has no code for that could be taken.")

  @staticmethod
  def removeAnchor(*__, **_) -> Never:
    """
    Qt's 'void QGraphicsAnchorLayoutPrivate::removeAnchor(AnchorVertex
    *firstVertex, AnchorVertex *secondVertex)': leans on
    'QtGraphicsAnchorLayout::AnchorData::refreshSizeHints(QLayoutStyleInfo
    const*)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsAnchorLayoutPrivate.removeAnchor' has no cute function "
        "yet. Qt's 'void "
        "QGraphicsAnchorLayoutPrivate::removeAnchor(AnchorVertex "
        "*firstVertex, AnchorVertex *secondVertex)': leans on "
        "'QtGraphicsAnchorLayout::AnchorData::refreshSizeHints(QLayoutStyleI"
        "nfo const*)', which Qt's source does not mark for use from outside "
        "Qt and has no code for that could be taken.")

  @staticmethod
  def removeAnchor_helper(*__, **_) -> Never:
    """
    Qt's 'void QGraphicsAnchorLayoutPrivate::removeAnchor_helper(AnchorVertex
    *v1, AnchorVertex *v2)': leans on
    'QtGraphicsAnchorLayout::AnchorData::refreshSizeHints(QLayoutStyleInfo
    const*)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsAnchorLayoutPrivate.removeAnchor_helper' has no cute "
        "function yet. Qt's 'void "
        "QGraphicsAnchorLayoutPrivate::removeAnchor_helper(AnchorVertex "
        "*v1, AnchorVertex *v2)': leans on "
        "'QtGraphicsAnchorLayout::AnchorData::refreshSizeHints(QLayoutStyleI"
        "nfo const*)', which Qt's source does not mark for use from outside "
        "Qt and has no code for that could be taken.")

  @staticmethod
  def removeAnchors(*__, **_) -> Never:
    """
    Qt's 'void
    QGraphicsAnchorLayoutPrivate::removeAnchors(QGraphicsLayoutItem *item)':
    leans on
    'QtGraphicsAnchorLayout::AnchorData::refreshSizeHints(QLayoutStyleInfo
    const*)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsAnchorLayoutPrivate.removeAnchors' has no cute function "
        "yet. Qt's 'void "
        "QGraphicsAnchorLayoutPrivate::removeAnchors(QGraphicsLayoutItem "
        "*item)': leans on "
        "'QtGraphicsAnchorLayout::AnchorData::refreshSizeHints(QLayoutStyleI"
        "nfo const*)', which Qt's source does not mark for use from outside "
        "Qt and has no code for that could be taken.")

  @staticmethod
  def removeCenterAnchors(*__, **_) -> Never:
    """
    Qt's 'void
    QGraphicsAnchorLayoutPrivate::removeCenterAnchors(QGraphicsLayoutItem
    *item, Qt::AnchorPoint centerEdge, bool substitute)': leans on
    'QtGraphicsAnchorLayout::AnchorData::refreshSizeHints(QLayoutStyleInfo
    const*)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsAnchorLayoutPrivate.removeCenterAnchors' has no cute "
        "function yet. Qt's 'void "
        "QGraphicsAnchorLayoutPrivate::removeCenterAnchors(QGraphicsLayoutIt"
        "em *item, Qt::AnchorPoint centerEdge, bool substitute)': leans on "
        "'QtGraphicsAnchorLayout::AnchorData::refreshSizeHints(QLayoutStyleI"
        "nfo const*)', which Qt's source does not mark for use from outside "
        "Qt and has no code for that could be taken.")

  @staticmethod
  def removeInternalVertex(*__, **_) -> Never:
    """
    Qt's 'void
    QGraphicsAnchorLayoutPrivate::removeInternalVertex(QGraphicsLayoutItem
    *item, Qt::AnchorPoint edge)': leans on
    'QtGraphicsAnchorLayout::AnchorData::refreshSizeHints(QLayoutStyleInfo
    const*)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsAnchorLayoutPrivate.removeInternalVertex' has no cute "
        "function yet. Qt's 'void "
        "QGraphicsAnchorLayoutPrivate::removeInternalVertex(QGraphicsLayoutI"
        "tem *item, Qt::AnchorPoint edge)': leans on "
        "'QtGraphicsAnchorLayout::AnchorData::refreshSizeHints(QLayoutStyleI"
        "nfo const*)', which Qt's source does not mark for use from outside "
        "Qt and has no code for that could be taken.")

  @staticmethod
  def removeVertex(*__, **_) -> Never:
    """
    Qt's 'void QGraphicsAnchorLayoutPrivate::removeVertex(QGraphicsLayoutItem
    *item, Qt::AnchorPoint edge)': leans on
    'QtGraphicsAnchorLayout::AnchorData::refreshSizeHints(QLayoutStyleInfo
    const*)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsAnchorLayoutPrivate.removeVertex' has no cute function "
        "yet. Qt's 'void "
        "QGraphicsAnchorLayoutPrivate::removeVertex(QGraphicsLayoutItem "
        "*item, Qt::AnchorPoint edge)': leans on "
        "'QtGraphicsAnchorLayout::AnchorData::refreshSizeHints(QLayoutStyleI"
        "nfo const*)', which Qt's source does not mark for use from outside "
        "Qt and has no code for that could be taken.")

  @staticmethod
  def replaceVertex(*__, **_) -> Never:
    """
    Qt's 'bool QGraphicsAnchorLayoutPrivate::replaceVertex(Qt::Orientation
    orientation, AnchorVertex *oldV, AnchorVertex *newV, const
    QList<AnchorData *> &edges)': leans on
    'QtGraphicsAnchorLayout::ParallelAnchorData::calculateSizeHints()', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsAnchorLayoutPrivate.replaceVertex' has no cute function "
        "yet. Qt's 'bool "
        "QGraphicsAnchorLayoutPrivate::replaceVertex(Qt::Orientation "
        "orientation, AnchorVertex *oldV, AnchorVertex *newV, const "
        "QList<AnchorData *> &edges)': leans on "
        "'QtGraphicsAnchorLayout::ParallelAnchorData::calculateSizeHints()',"
        " which Qt's source does not mark for use from outside Qt and has "
        "no code for that could be taken.")

  @staticmethod
  def simplifyGraph(*__, **_) -> Never:
    """
    Qt's 'bool QGraphicsAnchorLayoutPrivate::simplifyGraph(Qt::Orientation
    orientation)': leans on
    'QtGraphicsAnchorLayout::ParallelAnchorData::calculateSizeHints()', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsAnchorLayoutPrivate.simplifyGraph' has no cute function "
        "yet. Qt's 'bool "
        "QGraphicsAnchorLayoutPrivate::simplifyGraph(Qt::Orientation "
        "orientation)': leans on "
        "'QtGraphicsAnchorLayout::ParallelAnchorData::calculateSizeHints()',"
        " which Qt's source does not mark for use from outside Qt and has "
        "no code for that could be taken.")

  @staticmethod
  def simplifyGraphIteration(*__, **_) -> Never:
    """
    Qt's 'bool
    QGraphicsAnchorLayoutPrivate::simplifyGraphIteration(Qt::Orientation
    orientation, bool *feasible)': leans on
    'QtGraphicsAnchorLayout::ParallelAnchorData::calculateSizeHints()', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsAnchorLayoutPrivate.simplifyGraphIteration' has no cute "
        "function yet. Qt's 'bool "
        "QGraphicsAnchorLayoutPrivate::simplifyGraphIteration(Qt::Orientatio"
        "n orientation, bool *feasible)': leans on "
        "'QtGraphicsAnchorLayout::ParallelAnchorData::calculateSizeHints()',"
        " which Qt's source does not mark for use from outside Qt and has "
        "no code for that could be taken.")

  @staticmethod
  def simplifyVertices(*__, **_) -> Never:
    """
    Qt's 'bool QGraphicsAnchorLayoutPrivate::simplifyVertices(Qt::Orientation
    orientation)': leans on
    'QtGraphicsAnchorLayout::ParallelAnchorData::calculateSizeHints()', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsAnchorLayoutPrivate.simplifyVertices' has no cute "
        "function yet. Qt's 'bool "
        "QGraphicsAnchorLayoutPrivate::simplifyVertices(Qt::Orientation "
        "orientation)': leans on "
        "'QtGraphicsAnchorLayout::ParallelAnchorData::calculateSizeHints()',"
        " which Qt's source does not mark for use from outside Qt and has "
        "no code for that could be taken.")

  @staticmethod
  def solveMinMax(*__, **_) -> Never:
    """
    Qt's 'bool QGraphicsAnchorLayoutPrivate::solveMinMax(const
    QList<QSimplexConstraint *> &constraints, const GraphPath &path, qreal
    *min, qreal *max)': names 'GraphPath', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QGraphicsAnchorLayoutPrivate.solveMinMax' has no cute function "
        "yet. Qt's 'bool QGraphicsAnchorLayoutPrivate::solveMinMax(const "
        "QList<QSimplexConstraint *> &constraints, const GraphPath &path, "
        "qreal *min, qreal *max)': names 'GraphPath', which has no cute "
        "class yet.")

  @staticmethod
  def solvePreferred(*__, **_) -> Never:
    """
    Qt's 'bool QGraphicsAnchorLayoutPrivate::solvePreferred(const
    QList<QSimplexConstraint *> &constraints, const QList<AnchorData *>
    &variables)': names 'QList<AnchorData *>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QGraphicsAnchorLayoutPrivate.solvePreferred' has no cute function "
        "yet. Qt's 'bool QGraphicsAnchorLayoutPrivate::solvePreferred(const "
        "QList<QSimplexConstraint *> &constraints, const QList<AnchorData "
        "*> &variables)': names 'QList<AnchorData *>', which has no cute "
        "class yet.")
