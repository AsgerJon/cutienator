"""
QSSGMeshBVH binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgmeshbvh_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QSSGMeshBVH to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QSSGMeshBVHNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class QSSGMeshBVH(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGMeshBVH: a plain Python object standing in front
  of one C++ QSSGMeshBVH.

  C++ hands a QSSGMeshBVH around as a copy, so every C++ QSSGMeshBVH behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGMeshBVH that has a ritual and that Python can
  call so far, 4 names in all: 'newHandle', 'getNodeIndex', 'mutableValue',
  'value'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGMeshBVH::~QSSGMeshBVH()': the destructor: Python removes its
    C++ QSSGMeshBVH by it, and has no other use for it.
  - Qt's 'const QSSGMeshBVHTriangles &QSSGMeshBVH::triangles() const': gives
    'std::vector<QSSGMeshBVHTriangle>', which has no cute class yet.
  - Qt's 'const QSSGMeshBVHRoots &QSSGMeshBVH::roots() const': gives
    'std::vector<QSSGMeshBVHNode::Handle>', which has no cute class yet.
  - Qt's 'const QSSGMeshBVHNodes &QSSGMeshBVH::nodes() const': gives
    'std::vector<QSSGMeshBVHNode>', which has no cute class yet.

  What to expect
  --------------

  - The C++ QSSGMeshBVH is created at the first use, not by
    'QSSGMeshBVH(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGMeshBVH back gives a copy the ritual made for
    Python, in a new cute QSSGMeshBVH.
  - Each name of Qt's QSSGMeshBVH that has no cute function yet, 'nodes',
    'roots', 'triangles', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGMeshBVH'

  #  Qt's '~QSSGMeshBVH()'. Naming it makes this a value class: Python owns
  #  every C++ QSSGMeshBVH behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QSSGMeshBVHD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int, QSSGMeshBVHNode.FallbackIndex)
  def getNodeIndex(self, idx: int, op: QSSGMeshBVHNode.FallbackIndex) -> int:
    """
    Calls Qt's 'size_t QSSGMeshBVH::getNodeIndex(size_t idx, FallbackIndex
    op) const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgmeshbvh.html#getNodeIndex

    Parameters
    ----------

    idx : int
      Passed on as it is.

    op : QSSGMeshBVHNode.FallbackIndex
      Passed on as its number.
    """
    #  size_t QSSGMeshBVH::getNodeIndex(size_t idx, FallbackIndex op) const
    return self.uglySide.call(
        'ritual_ZNK11QSSGMeshBVH12getNodeIndexEmN15QSSGMeshBVHNode13Fallbac'
        'kIndexE',
        idx, op.value,
    )

  @overload(int)
  def value(self, idx: int) -> QSSGMeshBVHNode:
    """
    Calls Qt's 'const QSSGMeshBVHNode &QSSGMeshBVH::value(qsizetype idx)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgmeshbvh.html#value

    Parameters
    ----------

    idx : int
      Passed on as it is.

    Returns
    -------

    QSSGMeshBVHNode
      A new cute QSSGMeshBVHNode around the copy Qt gave back. Python owns
      it.
    """
    #  const QSSGMeshBVHNode &QSSGMeshBVH::value(qsizetype idx) const
    address = self.uglySide.call('ritual_ZNK11QSSGMeshBVH5valueEx', idx)
    return QSSGMeshBVHNode._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGMeshBVH:
    """
    Gives a new QSSGMeshBVH made by Qt's copy constructor: a C++ QSSGMeshBVH
    of its own, which Python owns, holding what this one holds.
    """
    return QSSGMeshBVH(self)

  def __deepcopy__(self, memo: dict) -> QSSGMeshBVH:
    """As '__copy__': C++ copies a QSSGMeshBVH whole."""
    return QSSGMeshBVH(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSSGMeshBVH::QSSGMeshBVH()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgmeshbvh.html#QSSGMeshBVH
    """
    #  QSSGMeshBVH::QSSGMeshBVH()
    self._noteCreation(QSSGMeshBVH, lambda: Rituals.callFrom(
        'QtQuick3DUtils', 'ritual_ZN11QSSGMeshBVHC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGMeshBVH) -> None:
    """
    Notes what was given, for Qt's 'QSSGMeshBVH::QSSGMeshBVH(const
    QSSGMeshBVH &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgmeshbvh.html#QSSGMeshBVH

    Parameters
    ----------

    other : QSSGMeshBVH
      Passed on as a value: Qt reads the C++ QSSGMeshBVH, which stays
      Python's own.
    """
    #  QSSGMeshBVH::QSSGMeshBVH(const QSSGMeshBVH &other)
    self._noteCreation(QSSGMeshBVH, lambda: Rituals.callFrom(
        'QtQuick3DUtils', 'ritual_ZN11QSSGMeshBVHC1ERKS_',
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

  def newHandle(self) -> QSSGMeshBVHNode.Handle:
    """
    Calls Qt's 'QSSGMeshBVHNode::Handle QSSGMeshBVH::newHandle()'.

    Qt's own words: https://doc.qt.io/qt-6/qssgmeshbvh.html#newHandle

    Returns
    -------

    QSSGMeshBVHNode.Handle
      A new cute QSSGMeshBVHNode::Handle around the copy Qt gave back. Python
      owns it.
    """
    #  QSSGMeshBVHNode::Handle QSSGMeshBVH::newHandle()
    address = self.uglySide.call('ritual_ZN11QSSGMeshBVH9newHandleEv')
    return QSSGMeshBVHNode.Handle._cuteOwning(address)

  @overload(int)
  def mutableValue(self, idx: int) -> Optional[QSSGMeshBVHNode]:
    """
    Calls Qt's 'QSSGMeshBVHNode &QSSGMeshBVH::mutableValue(qsizetype idx)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgmeshbvh.html#mutableValue

    Parameters
    ----------

    idx : int
      Passed on as it is.

    Returns
    -------

    Optional[QSSGMeshBVHNode]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QSSGMeshBVHNode &QSSGMeshBVH::mutableValue(qsizetype idx)
    address = self.uglySide.call(
        'ritual_ZN11QSSGMeshBVH12mutableValueEx', idx,
    )
    return QSSGMeshBVHNode._cuteAt(address)

  @staticmethod
  def nodes(*__, **_) -> Never:
    """
    Qt's 'const QSSGMeshBVHNodes &QSSGMeshBVH::nodes() const': gives
    'std::vector<QSSGMeshBVHNode>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGMeshBVH.nodes' has no cute function yet. Qt's 'const "
        "QSSGMeshBVHNodes &QSSGMeshBVH::nodes() const': gives "
        "'std::vector<QSSGMeshBVHNode>', which has no cute class yet.")

  @staticmethod
  def roots(*__, **_) -> Never:
    """
    Qt's 'const QSSGMeshBVHRoots &QSSGMeshBVH::roots() const': gives
    'std::vector<QSSGMeshBVHNode::Handle>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGMeshBVH.roots' has no cute function yet. Qt's 'const "
        "QSSGMeshBVHRoots &QSSGMeshBVH::roots() const': gives "
        "'std::vector<QSSGMeshBVHNode::Handle>', which has no cute class "
        "yet.")

  @staticmethod
  def triangles(*__, **_) -> Never:
    """
    Qt's 'const QSSGMeshBVHTriangles &QSSGMeshBVH::triangles() const': gives
    'std::vector<QSSGMeshBVHTriangle>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGMeshBVH.triangles' has no cute function yet. Qt's 'const "
        "QSSGMeshBVHTriangles &QSSGMeshBVH::triangles() const': gives "
        "'std::vector<QSSGMeshBVHTriangle>', which has no cute class yet.")
