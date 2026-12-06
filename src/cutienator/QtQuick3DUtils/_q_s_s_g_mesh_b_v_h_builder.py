"""
QSSGMeshBVHBuilder binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgmeshbvhbuilder_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QSSGMeshBVHBuilder to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import QSSGRenderComponentType, QSSGMesh, QSSGMeshBVHNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray
  from . import QSSGBounds3, QSSGMeshBVH
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QSSGBounds3 = WAIT['QSSGBounds3']
  QSSGMeshBVH = WAIT['QSSGMeshBVH']


class QSSGMeshBVHBuilder(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGMeshBVHBuilder: a plain Python object standing in
  front of one C++ QSSGMeshBVHBuilder.

  C++ hands a QSSGMeshBVHBuilder around as a copy, so every C++
  QSSGMeshBVHBuilder behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGMeshBVHBuilder that has a ritual and that Python
  can call so far, 7 names in all: 'buildTree', 'splitNode', 'getBounds',
  'getOptimalSplit', 'getLongestDimension', 'getAverageValue', 'partition'.
  It can be made from Python, in 3 ways; see '__init__'. The data members of
  Qt's QSSGMeshBVHBuilder that Python can read are attributes, 10 in all:
  'm_mesh', 'm_indexBufferComponentType', 'm_indexBufferData',
  'm_vertexBufferData', 'm_vertexStride', 'm_hasPositionData',
  'm_vertexPosOffset', 'm_hasUVData', 'm_vertexUVOffset', 'm_hasIndexBuffer';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGMeshBVHTriangles
    QSSGMeshBVHBuilder::calculateTriangleBounds(quint32 indexOffset, quint32
    indexCount) const': gives a type Python has no way to take yet.
  - Qt's 'QSSGMeshBVHBuilder::~QSSGMeshBVHBuilder()': the destructor: Python
    removes its C++ QSSGMeshBVHBuilder by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGMeshBVHBuilder is created at the first use, not by
    'QSSGMeshBVHBuilder(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGMeshBVHBuilder back gives a copy the ritual made
    for Python, in a new cute QSSGMeshBVHBuilder.
  - Each name of Qt's QSSGMeshBVHBuilder that has no cute function yet,
    'calculateTriangleBounds', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QSSGMeshBVHBuilder, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class Axis(CuteNum, scoped=True):
    """
    The enum 'QSSGMeshBVHBuilder::Axis' of Qt, with the 4 names Qt gives in
    it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    NULL = Kee[int](-1)
    X = Kee[int](0)
    Y = Kee[int](1)
    Z = Kee[int](2)

  #  The classes Qt writes inside QSSGMeshBVHBuilder, each a class in here as
  #  in C++.

  class Split(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGMeshBVHBuilder::Split: a plain Python object
    standing in front of one C++ QSSGMeshBVHBuilder::Split.

    C++ hands a QSSGMeshBVHBuilder::Split around as a copy, so every C++
    QSSGMeshBVHBuilder::Split behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QSSGMeshBVHBuilder::Split yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGMeshBVHBuilder::Split that Python can read are attributes, 1 in all:
    'pos'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGMeshBVHBuilder::Split::~Split()': the destructor: Python
      removes its C++ QSSGMeshBVHBuilder::Split by it, and has no other use
      for it.
    - Qt's 'reads the data member Axis QSSGMeshBVHBuilder::Split::axis':
      gives the enum 'QSSGMeshBVHBuilder::Axis', whose class cannot be named
      here.

    What to expect
    --------------

    - The C++ QSSGMeshBVHBuilder::Split is created at the first use, not by
      'QSSGMeshBVHBuilder::Split(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGMeshBVHBuilder::Split back gives a copy the
      ritual made for Python, in a new cute QSSGMeshBVHBuilder::Split.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGMeshBVHBuilder::Split'

    #  Qt's '~QSSGMeshBVHBuilder::Split()'. Naming it makes this a value
    #  class: Python owns every C++ QSSGMeshBVHBuilder::Split behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN18QSSGMeshBVHBuilder5SplitD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGMeshBVHBuilder::Split, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    pos = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @pos.GET
    def _getPos(self) -> float:
      """
      Reads Qt's data member 'float QSSGMeshBVHBuilder::Split::pos'.
      """
      #  reads the data member float QSSGMeshBVHBuilder::Split::pos
      return self.uglySide.call('ritual_get_18QSSGMeshBVHBuilder5Split3pos')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @pos.SET
    def _setPos(self, value: float) -> None:
      """
      Writes Qt's data member 'float QSSGMeshBVHBuilder::Split::pos'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('pos', value, int, float)
      #  writes the data member float QSSGMeshBVHBuilder::Split::pos
      self.uglySide.call('ritual_set_18QSSGMeshBVHBuilder5Split3pos', value)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Split:
      """
      Gives a new QSSGMeshBVHBuilder::Split made by Qt's copy constructor: a
      C++ QSSGMeshBVHBuilder::Split of its own, which Python owns, holding
      what this one holds.
      """
      return QSSGMeshBVHBuilder.Split(self)

    def __deepcopy__(self, memo: dict) -> Split:
      """As '__copy__': C++ copies a QSSGMeshBVHBuilder::Split whole."""
      return QSSGMeshBVHBuilder.Split(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QSSGMeshBVHBuilder::Split::Split()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgmeshbvhbuilder-split.html#Split
      """
      #  QSSGMeshBVHBuilder::Split::Split()
      self._noteCreation(QSSGMeshBVHBuilder.Split, lambda: Rituals.callFrom(
          'QtQuick3DUtils', 'ritual_ZN18QSSGMeshBVHBuilder5SplitC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QSSGMeshBVHBuilder.Split) -> None:
      """
      Notes what was given, for Qt's 'QSSGMeshBVHBuilder::Split::Split(const
      QSSGMeshBVHBuilder::Split &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgmeshbvhbuilder-split.html#Split

      Parameters
      ----------

      other : QSSGMeshBVHBuilder.Split
        Passed on as a value: Qt reads the C++ QSSGMeshBVHBuilder::Split,
        which stays Python's own.
      """
      #  QSSGMeshBVHBuilder::Split::Split(const QSSGMeshBVHBuilder::Split
      #      &other)
      self._noteCreation(QSSGMeshBVHBuilder.Split, lambda: Rituals.callFrom(
          'QtQuick3DUtils', 'ritual_ZN18QSSGMeshBVHBuilder5SplitC1ERKS0_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QSSGMeshBVH, QSSGMeshBVHNode.Handle, int, int)
  @overload(QSSGMeshBVH, QSSGMeshBVHNode.Handle, int, int, int)
  def splitNode(
      bvh: QSSGMeshBVH,
      node: QSSGMeshBVHNode.Handle,
      offset: int,
      count: int,
      depth: int = 0,
  ) -> QSSGMeshBVHNode.Handle:
    """
    Calls Qt's 'QSSGMeshBVHNode::Handle
    QSSGMeshBVHBuilder::splitNode(QSSGMeshBVH &bvh, QSSGMeshBVHNode::Handle
    node, quint32 offset, quint32 count, quint32 depth)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgmeshbvhbuilder.html#splitNode

    Parameters
    ----------

    bvh : QSSGMeshBVH
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    node : QSSGMeshBVHNode.Handle
      Passed on as a value: Qt reads the C++ QSSGMeshBVHNode::Handle, which
      stays Python's own.

    offset : int
      Passed on as it is.

    count : int
      Passed on as it is.

    depth : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    Returns
    -------

    QSSGMeshBVHNode.Handle
      A new cute QSSGMeshBVHNode::Handle around the copy Qt gave back. Python
      owns it.
    """
    #  QSSGMeshBVHNode::Handle QSSGMeshBVHBuilder::splitNode(QSSGMeshBVH
    #      &bvh, QSSGMeshBVHNode::Handle node, quint32 offset, quint32 count,
    #      quint32 depth)
    address = Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN18QSSGMeshBVHBuilder9splitNodeER11QSSGMeshBVHN15QSSGMeshB'
        'VHNode6HandleEjjj',
        CuteMixin._addressOf(bvh), CuteMixin._valueOf(node), offset, count,
        depth,
    )
    return QSSGMeshBVHNode.Handle._cuteOwning(address)

  @staticmethod
  @overload(QSSGMeshBVH, int, int)
  def getBounds(bvh: QSSGMeshBVH, offset: int, count: int) -> QSSGBounds3:
    """
    Calls Qt's 'QSSGBounds3 QSSGMeshBVHBuilder::getBounds(const QSSGMeshBVH
    &bvh, quint32 offset, quint32 count)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgmeshbvhbuilder.html#getBounds

    Parameters
    ----------

    bvh : QSSGMeshBVH
      Passed on as a value: Qt reads the C++ QSSGMeshBVH, which stays
      Python's own.

    offset : int
      Passed on as it is.

    count : int
      Passed on as it is.

    Returns
    -------

    QSSGBounds3
      A new cute QSSGBounds3 around the copy Qt gave back. Python owns it.
    """
    #  QSSGBounds3 QSSGMeshBVHBuilder::getBounds(const QSSGMeshBVH &bvh,
    #      quint32 offset, quint32 count)
    address = Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN18QSSGMeshBVHBuilder9getBoundsERK11QSSGMeshBVHjj',
        CuteMixin._valueOf(bvh), offset, count,
    )
    from . import QSSGBounds3
    return QSSGBounds3._cuteOwning(address)

  @staticmethod
  @overload(QSSGMeshBVH, QSSGBounds3, int, int)
  def getOptimalSplit(
      bvh: QSSGMeshBVH,
      nodeBounds: QSSGBounds3,
      offset: int,
      count: int,
  ) -> Split:
    """
    Calls Qt's 'Split QSSGMeshBVHBuilder::getOptimalSplit(const QSSGMeshBVH
    &bvh, const QSSGBounds3 &nodeBounds, quint32 offset, quint32 count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmeshbvhbuilder.html#getOptimalSplit

    Parameters
    ----------

    bvh : QSSGMeshBVH
      Passed on as a value: Qt reads the C++ QSSGMeshBVH, which stays
      Python's own.

    nodeBounds : QSSGBounds3
      Passed on as a value: Qt reads the C++ QSSGBounds3, which stays
      Python's own.

    offset : int
      Passed on as it is.

    count : int
      Passed on as it is.

    Returns
    -------

    Split
      A new cute QSSGMeshBVHBuilder::Split around the copy Qt gave back.
      Python owns it.
    """
    #  Split QSSGMeshBVHBuilder::getOptimalSplit(const QSSGMeshBVH &bvh,
    #      const QSSGBounds3 &nodeBounds, quint32 offset, quint32 count)
    address = Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN18QSSGMeshBVHBuilder15getOptimalSplitERK11QSSGMeshBVHRK11'
        'QSSGBounds3jj',
        CuteMixin._valueOf(bvh), CuteMixin._valueOf(nodeBounds), offset,
        count,
    )
    return QSSGMeshBVHBuilder.Split._cuteOwning(address)

  @staticmethod
  @overload(QSSGBounds3)
  def getLongestDimension(nodeBounds: QSSGBounds3) -> Axis:
    """
    Calls Qt's 'Axis QSSGMeshBVHBuilder::getLongestDimension(const
    QSSGBounds3 &nodeBounds)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmeshbvhbuilder.html#getLongestDimension

    Parameters
    ----------

    nodeBounds : QSSGBounds3
      Passed on as a value: Qt reads the C++ QSSGBounds3, which stays
      Python's own.

    Returns
    -------

    Axis
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Axis(number)' gives.
    """
    #  Axis QSSGMeshBVHBuilder::getLongestDimension(const QSSGBounds3
    #      &nodeBounds)
    return QSSGMeshBVHBuilder.Axis(Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN18QSSGMeshBVHBuilder19getLongestDimensionERK11QSSGBounds3',
        CuteMixin._valueOf(nodeBounds),
    ))

  @staticmethod
  @overload(QSSGMeshBVH, int, int, Axis)
  def getAverageValue(
      bvh: QSSGMeshBVH,
      offset: int,
      count: int,
      axis: Axis,
  ) -> float:
    """
    Calls Qt's 'float QSSGMeshBVHBuilder::getAverageValue(const QSSGMeshBVH
    &bvh, quint32 offset, quint32 count, Axis axis)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmeshbvhbuilder.html#getAverageValue

    Parameters
    ----------

    bvh : QSSGMeshBVH
      Passed on as a value: Qt reads the C++ QSSGMeshBVH, which stays
      Python's own.

    offset : int
      Passed on as it is.

    count : int
      Passed on as it is.

    axis : Axis
      Passed on as its number.
    """
    #  float QSSGMeshBVHBuilder::getAverageValue(const QSSGMeshBVH &bvh,
    #      quint32 offset, quint32 count, Axis axis)
    return Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN18QSSGMeshBVHBuilder15getAverageValueERK11QSSGMeshBVHjjNS'
        '_4AxisE',
        CuteMixin._valueOf(bvh), offset, count, axis.value,
    )

  @staticmethod
  @overload(QSSGMeshBVH, int, int, Split)
  def partition(
      bvh: QSSGMeshBVH,
      offset: int,
      count: int,
      split: Split,
  ) -> int:
    """
    Calls Qt's 'quint32 QSSGMeshBVHBuilder::partition(QSSGMeshBVH &bvh,
    quint32 offset, quint32 count, const Split &split)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgmeshbvhbuilder.html#partition

    Parameters
    ----------

    bvh : QSSGMeshBVH
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    offset : int
      Passed on as it is.

    count : int
      Passed on as it is.

    split : Split
      Passed on as a value: Qt reads the C++ QSSGMeshBVHBuilder::Split, which
      stays Python's own.
    """
    #  quint32 QSSGMeshBVHBuilder::partition(QSSGMeshBVH &bvh, quint32
    #      offset, quint32 count, const Split &split)
    return Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN18QSSGMeshBVHBuilder9partitionER11QSSGMeshBVHjjRKNS_5Spli'
        'tE',
        CuteMixin._addressOf(bvh), offset, count, CuteMixin._valueOf(split),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGMeshBVHBuilder'

  #  What C++ makes a QSSGMeshBVHBuilder of, unasked, where a
  #  QSSGMeshBVHBuilder is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QSSGMeshBVHBuilder is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QSSGMesh.Mesh',)

  #  Qt's '~QSSGMeshBVHBuilder()'. Naming it makes this a value class: Python
  #  owns every C++ QSSGMeshBVHBuilder behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QSSGMeshBVHBuilderD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGMeshBVHBuilder, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_mesh = Field()
  m_indexBufferComponentType = Field()
  m_indexBufferData = Field()
  m_vertexBufferData = Field()
  m_vertexStride = Field()
  m_hasPositionData = Field()
  m_vertexPosOffset = Field()
  m_hasUVData = Field()
  m_vertexUVOffset = Field()
  m_hasIndexBuffer = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_mesh.GET
  def _getM_mesh(self) -> QSSGMesh.Mesh:
    """
    Reads Qt's data member 'QSSGMesh::Mesh QSSGMeshBVHBuilder::m_mesh' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGMeshBVHBuilder. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSSGMesh::Mesh QSSGMeshBVHBuilder::m_mesh
    address = self.uglySide.call('ritual_get_18QSSGMeshBVHBuilder6m_mesh')
    return QSSGMesh.Mesh._cuteInside(address, self)

  @m_indexBufferComponentType.GET
  def _getM_indexBufferComponentType(self) -> QSSGRenderComponentType:
    """
    Reads Qt's data member 'QSSGRenderComponentType
    QSSGMeshBVHBuilder::m_indexBufferComponentType'.
    """
    #  reads the data member QSSGRenderComponentType
    #      QSSGMeshBVHBuilder::m_indexBufferComponentType
    return QSSGRenderComponentType(self.uglySide.call(
        'ritual_get_18QSSGMeshBVHBuilder26m_indexBufferComponentType',
    ))

  @m_indexBufferData.GET
  def _getM_indexBufferData(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QSSGMeshBVHBuilder::m_indexBufferData'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSSGMeshBVHBuilder. It keeps this object alive
    while it is held.
    """
    #  reads the data member QByteArray QSSGMeshBVHBuilder::m_indexBufferData
    address = self.uglySide.call(
        'ritual_get_18QSSGMeshBVHBuilder17m_indexBufferData',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_vertexBufferData.GET
  def _getM_vertexBufferData(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QSSGMeshBVHBuilder::m_vertexBufferData' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSSGMeshBVHBuilder. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray
    #      QSSGMeshBVHBuilder::m_vertexBufferData
    address = self.uglySide.call(
        'ritual_get_18QSSGMeshBVHBuilder18m_vertexBufferData',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_vertexStride.GET
  def _getM_vertexStride(self) -> int:
    """
    Reads Qt's data member 'quint32 QSSGMeshBVHBuilder::m_vertexStride'.
    """
    #  reads the data member quint32 QSSGMeshBVHBuilder::m_vertexStride
    return self.uglySide.call(
        'ritual_get_18QSSGMeshBVHBuilder14m_vertexStride',
    )

  @m_hasPositionData.GET
  def _getM_hasPositionData(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGMeshBVHBuilder::m_hasPositionData'.
    """
    #  reads the data member bool QSSGMeshBVHBuilder::m_hasPositionData
    return self.uglySide.call(
        'ritual_get_18QSSGMeshBVHBuilder17m_hasPositionData',
    )

  @m_vertexPosOffset.GET
  def _getM_vertexPosOffset(self) -> int:
    """
    Reads Qt's data member 'quint32 QSSGMeshBVHBuilder::m_vertexPosOffset'.
    """
    #  reads the data member quint32 QSSGMeshBVHBuilder::m_vertexPosOffset
    return self.uglySide.call(
        'ritual_get_18QSSGMeshBVHBuilder17m_vertexPosOffset',
    )

  @m_hasUVData.GET
  def _getM_hasUVData(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGMeshBVHBuilder::m_hasUVData'.
    """
    #  reads the data member bool QSSGMeshBVHBuilder::m_hasUVData
    return self.uglySide.call('ritual_get_18QSSGMeshBVHBuilder11m_hasUVData')

  @m_vertexUVOffset.GET
  def _getM_vertexUVOffset(self) -> int:
    """
    Reads Qt's data member 'quint32 QSSGMeshBVHBuilder::m_vertexUVOffset'.
    """
    #  reads the data member quint32 QSSGMeshBVHBuilder::m_vertexUVOffset
    return self.uglySide.call(
        'ritual_get_18QSSGMeshBVHBuilder16m_vertexUVOffset',
    )

  @m_hasIndexBuffer.GET
  def _getM_hasIndexBuffer(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGMeshBVHBuilder::m_hasIndexBuffer'.
    """
    #  reads the data member bool QSSGMeshBVHBuilder::m_hasIndexBuffer
    return self.uglySide.call(
        'ritual_get_18QSSGMeshBVHBuilder16m_hasIndexBuffer',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_mesh.SET
  def _setM_mesh(self, value: QSSGMesh.Mesh) -> None:
    """
    Writes Qt's data member 'QSSGMesh::Mesh QSSGMeshBVHBuilder::m_mesh'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGMesh.Mesh):
      raise TypeException('m_mesh', value, QSSGMesh.Mesh)
    #  writes the data member QSSGMesh::Mesh QSSGMeshBVHBuilder::m_mesh
    self.uglySide.call(
        'ritual_set_18QSSGMeshBVHBuilder6m_mesh', self._valueOf(value),
    )

  @m_indexBufferComponentType.SET
  def _setM_indexBufferComponentType(
      self,
      value: QSSGRenderComponentType,
  ) -> None:
    """
    Writes Qt's data member 'QSSGRenderComponentType
    QSSGMeshBVHBuilder::m_indexBufferComponentType'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderComponentType):
      raise TypeException(
          'm_indexBufferComponentType', value, QSSGRenderComponentType)
    #  writes the data member QSSGRenderComponentType
    #      QSSGMeshBVHBuilder::m_indexBufferComponentType
    self.uglySide.call(
        'ritual_set_18QSSGMeshBVHBuilder26m_indexBufferComponentType',
        value.value,
    )

  @m_indexBufferData.SET
  def _setM_indexBufferData(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QSSGMeshBVHBuilder::m_indexBufferData'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_indexBufferData', value, QByteArray)
    #  writes the data member QByteArray
    #      QSSGMeshBVHBuilder::m_indexBufferData
    self.uglySide.call(
        'ritual_set_18QSSGMeshBVHBuilder17m_indexBufferData',
        self._valueOf(value),
    )

  @m_vertexBufferData.SET
  def _setM_vertexBufferData(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QSSGMeshBVHBuilder::m_vertexBufferData'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_vertexBufferData', value, QByteArray)
    #  writes the data member QByteArray
    #      QSSGMeshBVHBuilder::m_vertexBufferData
    self.uglySide.call(
        'ritual_set_18QSSGMeshBVHBuilder18m_vertexBufferData',
        self._valueOf(value),
    )

  @m_vertexStride.SET
  def _setM_vertexStride(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QSSGMeshBVHBuilder::m_vertexStride'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_vertexStride', value, int)
    #  writes the data member quint32 QSSGMeshBVHBuilder::m_vertexStride
    self.uglySide.call(
        'ritual_set_18QSSGMeshBVHBuilder14m_vertexStride', value,
    )

  @m_hasPositionData.SET
  def _setM_hasPositionData(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGMeshBVHBuilder::m_hasPositionData'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasPositionData', value, bool)
    #  writes the data member bool QSSGMeshBVHBuilder::m_hasPositionData
    self.uglySide.call(
        'ritual_set_18QSSGMeshBVHBuilder17m_hasPositionData', value,
    )

  @m_vertexPosOffset.SET
  def _setM_vertexPosOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QSSGMeshBVHBuilder::m_vertexPosOffset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_vertexPosOffset', value, int)
    #  writes the data member quint32 QSSGMeshBVHBuilder::m_vertexPosOffset
    self.uglySide.call(
        'ritual_set_18QSSGMeshBVHBuilder17m_vertexPosOffset', value,
    )

  @m_hasUVData.SET
  def _setM_hasUVData(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGMeshBVHBuilder::m_hasUVData'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasUVData', value, bool)
    #  writes the data member bool QSSGMeshBVHBuilder::m_hasUVData
    self.uglySide.call('ritual_set_18QSSGMeshBVHBuilder11m_hasUVData', value)

  @m_vertexUVOffset.SET
  def _setM_vertexUVOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QSSGMeshBVHBuilder::m_vertexUVOffset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_vertexUVOffset', value, int)
    #  writes the data member quint32 QSSGMeshBVHBuilder::m_vertexUVOffset
    self.uglySide.call(
        'ritual_set_18QSSGMeshBVHBuilder16m_vertexUVOffset', value,
    )

  @m_hasIndexBuffer.SET
  def _setM_hasIndexBuffer(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGMeshBVHBuilder::m_hasIndexBuffer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasIndexBuffer', value, bool)
    #  writes the data member bool QSSGMeshBVHBuilder::m_hasIndexBuffer
    self.uglySide.call(
        'ritual_set_18QSSGMeshBVHBuilder16m_hasIndexBuffer', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGMeshBVHBuilder:
    """
    Gives a new QSSGMeshBVHBuilder made by Qt's copy constructor: a C++
    QSSGMeshBVHBuilder of its own, which Python owns, holding what this one
    holds.
    """
    return QSSGMeshBVHBuilder(self)

  def __deepcopy__(self, memo: dict) -> QSSGMeshBVHBuilder:
    """As '__copy__': C++ copies a QSSGMeshBVHBuilder whole."""
    return QSSGMeshBVHBuilder(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['QSSGMesh.Mesh'])
  def __init__(self, mesh: QSSGMesh.Mesh) -> None:
    """
    Notes what was given, for Qt's
    'QSSGMeshBVHBuilder::QSSGMeshBVHBuilder(const QSSGMesh::Mesh &mesh)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmeshbvhbuilder.html#QSSGMeshBVHBuilder

    Parameters
    ----------

    mesh : QSSGMesh.Mesh
      Passed on as a value: Qt reads the C++ QSSGMesh::Mesh, which stays
      Python's own.
    """
    #  QSSGMeshBVHBuilder::QSSGMeshBVHBuilder(const QSSGMesh::Mesh &mesh)
    self._noteCreation(QSSGMeshBVHBuilder, lambda: Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN18QSSGMeshBVHBuilderC1ERKN8QSSGMesh4MeshE',
        self._valueOf(mesh),
    ))

  @overload(QByteArray, int, int)
  @overload(QByteArray, int, int, bool)
  @overload(QByteArray, int, int, bool, int)
  @overload(QByteArray, int, int, bool, int, bool)
  @overload(QByteArray, int, int, bool, int, bool, QByteArray)
  @overload(
      QByteArray, int, int, bool, int, bool, QByteArray,
      QSSGRenderComponentType,
  )
  def __init__(
      self,
      vertexBuffer: QByteArray,
      stride: int,
      posOffset: int,
      hasUV: bool = False,
      uvOffset: int = -1,
      hasIndexBuffer: bool = False,
      indexBuffer: Optional[QByteArray] = None,
      indexBufferType: QSSGRenderComponentType = (
          QSSGRenderComponentType.Int32),
  ) -> None:
    """
    Notes what was given, for Qt's
    'QSSGMeshBVHBuilder::QSSGMeshBVHBuilder(const QByteArray &vertexBuffer,
    int stride, int posOffset, bool hasUV, int uvOffset, bool hasIndexBuffer,
    const QByteArray &indexBuffer, QSSGRenderComponentType indexBufferType)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmeshbvhbuilder.html#QSSGMeshBVHBuilder

    Parameters
    ----------

    vertexBuffer : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    stride : int
      Passed on as it is.

    posOffset : int
      Passed on as it is.

    hasUV : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    uvOffset : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    hasIndexBuffer : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    indexBuffer : Optional[QByteArray]
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own. May be left out, as in Qt: a new 'QByteArray()' is then passed on.

    indexBufferType : QSSGRenderComponentType
      Passed on as its number. May be left out, as in Qt: it is then
      QSSGRenderComponentType.Int32.
    """
    #  QSSGMeshBVHBuilder::QSSGMeshBVHBuilder(const QByteArray &vertexBuffer,
    #      int stride, int posOffset, bool hasUV, int uvOffset, bool
    #      hasIndexBuffer, const QByteArray &indexBuffer,
    #      QSSGRenderComponentType indexBufferType)
    if indexBuffer is None:
      from ..QtCore import QByteArray
      indexBuffer = QByteArray()
    self._noteCreation(QSSGMeshBVHBuilder, lambda: Rituals.callFrom(
        'QtQuick3DUtils',
        'ritual_ZN18QSSGMeshBVHBuilderC1ERK10QByteArrayiibibS2_23QSSGRender'
        'ComponentType',
        self._valueOf(vertexBuffer), stride, posOffset, hasUV, uvOffset,
        hasIndexBuffer, self._valueOf(indexBuffer), indexBufferType.value,
    ))

  @overload(THIS)
  def __init__(self, other: QSSGMeshBVHBuilder) -> None:
    """
    Notes what was given, for Qt's
    'QSSGMeshBVHBuilder::QSSGMeshBVHBuilder(const QSSGMeshBVHBuilder
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmeshbvhbuilder.html#QSSGMeshBVHBuilder

    Parameters
    ----------

    other : QSSGMeshBVHBuilder
      Passed on as a value: Qt reads the C++ QSSGMeshBVHBuilder, which stays
      Python's own.
    """
    #  QSSGMeshBVHBuilder::QSSGMeshBVHBuilder(const QSSGMeshBVHBuilder
    #      &other)
    self._noteCreation(QSSGMeshBVHBuilder, lambda: Rituals.callFrom(
        'QtQuick3DUtils', 'ritual_ZN18QSSGMeshBVHBuilderC1ERKS_',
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

  def buildTree(self) -> Optional[QSSGMeshBVH]:
    """
    Calls Qt's 'std::unique_ptr<QSSGMeshBVH>
    QSSGMeshBVHBuilder::buildTree()'.

    Qt's own words: https://doc.qt.io/qt-6/qssgmeshbvhbuilder.html#buildTree

    Returns
    -------

    Optional[QSSGMeshBVH]
      The object Qt gave out of its std::unique_ptr<QSSGMeshBVH>, which
      Python owns from here on; None when there was none.
    """
    #  std::unique_ptr<QSSGMeshBVH> QSSGMeshBVHBuilder::buildTree()
    address = self.uglySide.call('ritual_ZN18QSSGMeshBVHBuilder9buildTreeEv')
    from . import QSSGMeshBVH
    return QSSGMeshBVH._cuteTaken(address)

  @staticmethod
  def calculateTriangleBounds(*__, **_) -> Never:
    """
    Qt's 'QSSGMeshBVHTriangles
    QSSGMeshBVHBuilder::calculateTriangleBounds(quint32 indexOffset, quint32
    indexCount) const': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QSSGMeshBVHBuilder.calculateTriangleBounds' has no cute function "
        "yet. Qt's 'QSSGMeshBVHTriangles "
        "QSSGMeshBVHBuilder::calculateTriangleBounds(quint32 indexOffset, "
        "quint32 indexCount) const': gives a type Python has no way to take "
        "yet.")
