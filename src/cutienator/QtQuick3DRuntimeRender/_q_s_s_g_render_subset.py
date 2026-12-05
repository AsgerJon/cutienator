"""
QSSGRenderSubset binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendermesh_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderSubset to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList
from ..QtQuick3DUtils import QSSGMeshBVHNode


class QSSGRenderSubset(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRenderSubset: a plain Python object standing in
  front of one C++ QSSGRenderSubset.

  C++ hands a QSSGRenderSubset around as a copy, so every C++
  QSSGRenderSubset behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGRenderSubset that has a ritual and that Python
  can call so far, 2 names in all: 'lodCount', 'lodOffset'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGRenderSubset that Python can read are attributes, 5 in all: 'count',
  'offset', 'bounds', 'bvhRoot', 'lods'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderSubset &QSSGRenderSubset::operator=(const
    QSSGRenderSubset &inOther)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QSSGRenderSubset::~QSSGRenderSubset()': the destructor: Python
    removes its C++ QSSGRenderSubset by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGRenderSubset is created at the first use, not by
    'QSSGRenderSubset(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGRenderSubset back gives a copy the ritual made
    for Python, in a new cute QSSGRenderSubset.
  """

  #  The classes Qt writes inside QSSGRenderSubset, each a class in here as
  #  in C++.

  class Lod(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGRenderSubset::Lod: a plain Python object
    standing in front of one C++ QSSGRenderSubset::Lod.

    C++ hands a QSSGRenderSubset::Lod around as a copy, so every C++
    QSSGRenderSubset::Lod behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QSSGRenderSubset::Lod yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGRenderSubset::Lod that Python can read are attributes, 3 in all:
    'count', 'offset', 'distance'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGRenderSubset::Lod::~Lod()': the destructor: Python removes
      its C++ QSSGRenderSubset::Lod by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QSSGRenderSubset::Lod is created at the first use, not by
      'QSSGRenderSubset::Lod(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGRenderSubset::Lod back gives a copy the ritual
      made for Python, in a new cute QSSGRenderSubset::Lod.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGRenderSubset::Lod'

    #  Qt's '~QSSGRenderSubset::Lod()'. Naming it makes this a value class:
    #  Python owns every C++ QSSGRenderSubset::Lod behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN16QSSGRenderSubset3LodD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGRenderSubset::Lod, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    count = Field()
    offset = Field()
    distance = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @count.GET
    def _getCount(self) -> int:
      """
      Reads Qt's data member 'quint32 QSSGRenderSubset::Lod::count'.
      """
      #  reads the data member quint32 QSSGRenderSubset::Lod::count
      return self.uglySide.call('ritual_get_16QSSGRenderSubset3Lod5count')

    @offset.GET
    def _getOffset(self) -> int:
      """
      Reads Qt's data member 'quint32 QSSGRenderSubset::Lod::offset'.
      """
      #  reads the data member quint32 QSSGRenderSubset::Lod::offset
      return self.uglySide.call('ritual_get_16QSSGRenderSubset3Lod6offset')

    @distance.GET
    def _getDistance(self) -> float:
      """
      Reads Qt's data member 'float QSSGRenderSubset::Lod::distance'.
      """
      #  reads the data member float QSSGRenderSubset::Lod::distance
      return self.uglySide.call('ritual_get_16QSSGRenderSubset3Lod8distance')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @count.SET
    def _setCount(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32 QSSGRenderSubset::Lod::count'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('count', value, int)
      #  writes the data member quint32 QSSGRenderSubset::Lod::count
      self.uglySide.call('ritual_set_16QSSGRenderSubset3Lod5count', value)

    @offset.SET
    def _setOffset(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32 QSSGRenderSubset::Lod::offset'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('offset', value, int)
      #  writes the data member quint32 QSSGRenderSubset::Lod::offset
      self.uglySide.call('ritual_set_16QSSGRenderSubset3Lod6offset', value)

    @distance.SET
    def _setDistance(self, value: float) -> None:
      """
      Writes Qt's data member 'float QSSGRenderSubset::Lod::distance'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('distance', value, int, float)
      #  writes the data member float QSSGRenderSubset::Lod::distance
      self.uglySide.call('ritual_set_16QSSGRenderSubset3Lod8distance', value)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Lod:
      """
      Gives a new QSSGRenderSubset::Lod made by Qt's copy constructor: a C++
      QSSGRenderSubset::Lod of its own, which Python owns, holding what this
      one holds.
      """
      return QSSGRenderSubset.Lod(self)

    def __deepcopy__(self, memo: dict) -> Lod:
      """As '__copy__': C++ copies a QSSGRenderSubset::Lod whole."""
      return QSSGRenderSubset.Lod(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QSSGRenderSubset::Lod::Lod()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qssgrendersubset-lod.html#Lod
      """
      #  QSSGRenderSubset::Lod::Lod()
      self._noteCreation(QSSGRenderSubset.Lod, lambda: Rituals.callFrom(
          'QtQuick3DRuntimeRender', 'ritual_ZN16QSSGRenderSubset3LodC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QSSGRenderSubset.Lod) -> None:
      """
      Notes what was given, for Qt's 'QSSGRenderSubset::Lod::Lod(const
      QSSGRenderSubset::Lod &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qssgrendersubset-lod.html#Lod

      Parameters
      ----------

      other : QSSGRenderSubset.Lod
        Passed on as a value: Qt reads the C++ QSSGRenderSubset::Lod, which
        stays Python's own.
      """
      #  QSSGRenderSubset::Lod::Lod(const QSSGRenderSubset::Lod &other)
      self._noteCreation(QSSGRenderSubset.Lod, lambda: Rituals.callFrom(
          'QtQuick3DRuntimeRender',
          'ritual_ZN16QSSGRenderSubset3LodC1ERKS0_',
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

  #  Qt's 'QList<QSSGRenderSubset::Lod>': the list of QSSGRenderSubset::Lod,
  #  which 'QList[Lod]' gives. It is made here, so that there is one as soon
  #  as there can be a QSSGRenderSubset::Lod.
  QList.createSpecialization(
      Lod, 'value',
      make='ritual_list_make_QSSGRenderSubset__Lod',
      add='ritual_list_add_QSSGRenderSubset__Lod',
      size='ritual_list_size_QSSGRenderSubset__Lod',
      at='ritual_list_at_QSSGRenderSubset__Lod',
      drop='ritual_list_drop_QSSGRenderSubset__Lod',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderSubset'

  #  Qt's '~QSSGRenderSubset()'. Naming it makes this a value class: Python
  #  owns every C++ QSSGRenderSubset behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QSSGRenderSubsetD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderSubset, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  count = Field()
  offset = Field()
  bounds = Field()
  bvhRoot = Field()
  lods = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @count.GET
  def _getCount(self) -> int:
    """
    Reads Qt's data member 'quint32 QSSGRenderSubset::count'.
    """
    #  reads the data member quint32 QSSGRenderSubset::count
    return self.uglySide.call('ritual_get_16QSSGRenderSubset5count')

  @offset.GET
  def _getOffset(self) -> int:
    """
    Reads Qt's data member 'quint32 QSSGRenderSubset::offset'.
    """
    #  reads the data member quint32 QSSGRenderSubset::offset
    return self.uglySide.call('ritual_get_16QSSGRenderSubset6offset')

  @bounds.GET
  def _getBounds(self) -> QSSGBounds3:
    """
    Reads Qt's data member 'QSSGBounds3 QSSGRenderSubset::bounds' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSSGRenderSubset. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSSGBounds3 QSSGRenderSubset::bounds
    address = self.uglySide.call('ritual_get_16QSSGRenderSubset6bounds')
    from ..QtQuick3DUtils import QSSGBounds3
    return QSSGBounds3._cuteInside(address, self)

  @bvhRoot.GET
  def _getBvhRoot(self) -> QSSGMeshBVHNode.Handle:
    """
    Reads Qt's data member 'QSSGMeshBVHNode::Handle
    QSSGRenderSubset::bvhRoot' in place: what it gives stands for the member
    itself, and a change made through it changes this QSSGRenderSubset. It
    keeps this object alive while it is held.
    """
    #  reads the data member QSSGMeshBVHNode::Handle
    #      QSSGRenderSubset::bvhRoot
    address = self.uglySide.call('ritual_get_16QSSGRenderSubset7bvhRoot')
    return QSSGMeshBVHNode.Handle._cuteInside(address, self)

  @lods.GET
  def _getLods(self) -> QList[Lod]:
    """
    Reads Qt's data member 'QVector<QSSGRenderSubset::Lod>
    QSSGRenderSubset::lods' in place: what it gives stands for the member
    itself, and a change made through it changes this QSSGRenderSubset. It
    keeps this object alive while it is held.
    """
    #  reads the data member QVector<Lod> QSSGRenderSubset::lods
    address = self.uglySide.call('ritual_get_16QSSGRenderSubset4lods')
    return QList[QSSGRenderSubset.Lod]._cuteInside(address, self)

  @overload(int)
  def lodCount(self, lodLevel: int) -> int:
    """
    Calls Qt's 'quint32 QSSGRenderSubset::lodCount(int lodLevel) const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrendersubset.html#lodCount

    Parameters
    ----------

    lodLevel : int
      Passed on as it is.
    """
    #  quint32 QSSGRenderSubset::lodCount(int lodLevel) const
    return self.uglySide.call(
        'ritual_ZNK16QSSGRenderSubset8lodCountEi', lodLevel,
    )

  @overload(int)
  def lodOffset(self, lodLevel: int) -> int:
    """
    Calls Qt's 'quint32 QSSGRenderSubset::lodOffset(int lodLevel) const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrendersubset.html#lodOffset

    Parameters
    ----------

    lodLevel : int
      Passed on as it is.
    """
    #  quint32 QSSGRenderSubset::lodOffset(int lodLevel) const
    return self.uglySide.call(
        'ritual_ZNK16QSSGRenderSubset9lodOffsetEi', lodLevel,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @count.SET
  def _setCount(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QSSGRenderSubset::count'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('count', value, int)
    #  writes the data member quint32 QSSGRenderSubset::count
    self.uglySide.call('ritual_set_16QSSGRenderSubset5count', value)

  @offset.SET
  def _setOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QSSGRenderSubset::offset'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('offset', value, int)
    #  writes the data member quint32 QSSGRenderSubset::offset
    self.uglySide.call('ritual_set_16QSSGRenderSubset6offset', value)

  @bounds.SET
  def _setBounds(self, value: QSSGBounds3) -> None:
    """
    Writes Qt's data member 'QSSGBounds3 QSSGRenderSubset::bounds'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick3DUtils import QSSGBounds3
    if not isinstance(value, QSSGBounds3):
      raise TypeException('bounds', value, QSSGBounds3)
    #  writes the data member QSSGBounds3 QSSGRenderSubset::bounds
    self.uglySide.call(
        'ritual_set_16QSSGRenderSubset6bounds', self._valueOf(value),
    )

  @bvhRoot.SET
  def _setBvhRoot(self, value: QSSGMeshBVHNode.Handle) -> None:
    """
    Writes Qt's data member 'QSSGMeshBVHNode::Handle
    QSSGRenderSubset::bvhRoot'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QSSGMeshBVHNode.Handle):
      raise TypeException('bvhRoot', value, QSSGMeshBVHNode.Handle)
    #  writes the data member QSSGMeshBVHNode::Handle
    #      QSSGRenderSubset::bvhRoot
    self.uglySide.call(
        'ritual_set_16QSSGRenderSubset7bvhRoot', self._valueOf(value),
    )

  @lods.SET
  def _setLods(self, value: QList[Lod]) -> None:
    """
    Writes Qt's data member 'QVector<QSSGRenderSubset::Lod>
    QSSGRenderSubset::lods'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QSSGRenderSubset.Lod](value)
    if not isinstance(value, QList[QSSGRenderSubset.Lod]):
      raise TypeException('lods', value, QList[QSSGRenderSubset.Lod])
    #  writes the data member QVector<Lod> QSSGRenderSubset::lods
    self.uglySide.call(
        'ritual_set_16QSSGRenderSubset4lods', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGRenderSubset:
    """
    Gives a new QSSGRenderSubset made by Qt's copy constructor: a C++
    QSSGRenderSubset of its own, which Python owns, holding what this one
    holds.
    """
    return QSSGRenderSubset(self)

  def __deepcopy__(self, memo: dict) -> QSSGRenderSubset:
    """As '__copy__': C++ copies a QSSGRenderSubset whole."""
    return QSSGRenderSubset(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSSGRenderSubset::QSSGRenderSubset()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendersubset.html#QSSGRenderSubset
    """
    #  QSSGRenderSubset::QSSGRenderSubset()
    self._noteCreation(QSSGRenderSubset, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN16QSSGRenderSubsetC1Ev',
    ))

  @overload(THIS)
  def __init__(self, inOther: QSSGRenderSubset) -> None:
    """
    Notes what was given, for Qt's 'QSSGRenderSubset::QSSGRenderSubset(const
    QSSGRenderSubset &inOther)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendersubset.html#QSSGRenderSubset

    Parameters
    ----------

    inOther : QSSGRenderSubset
      Passed on as a value: Qt reads the C++ QSSGRenderSubset, which stays
      Python's own.
    """
    #  QSSGRenderSubset::QSSGRenderSubset(const QSSGRenderSubset &inOther)
    self._noteCreation(QSSGRenderSubset, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN16QSSGRenderSubsetC1ERKS_',
        self._valueOf(inOther),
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


#  Qt's 'QList<QSSGRenderSubset>': the list of QSSGRenderSubset, which
#  'QList[QSSGRenderSubset]' gives. It is made here, so that there is one as
#  soon as there can be a QSSGRenderSubset.
QList.createSpecialization(
    QSSGRenderSubset, 'value',
    make='ritual_list_make_QSSGRenderSubset',
    add='ritual_list_add_QSSGRenderSubset',
    size='ritual_list_size_QSSGRenderSubset',
    at='ritual_list_at_QSSGRenderSubset',
    drop='ritual_list_drop_QSSGRenderSubset',
)
