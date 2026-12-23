"""
Qt3DExtras::QSphereMesh binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DExtras/qspheremesh.h, Qt 6.12.0. Changes made here are lost, save
#  'setRings', 'setSlices', '__ugly_class__', written by hand on 2026-12-23,
#  and '__checked_reads__', '__checked_writes__', written by hand on
#  2026-12-23, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin
from ..occult import Rituals
from .. import Qt3DCore
from .. import Qt3DRender
from .. import Qt3DExtras
from ._shape_ugly import ShapeUgly

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSphereMesh(Qt3DRender.QGeometryRenderer):
  """
  The cute side of Qt's Qt3DExtras::QSphereMesh: a plain Python object
  standing in front of one C++ Qt3DExtras::QSphereMesh.

  It is built on the cute 'Qt3DRender::QGeometryRenderer', as Qt's
  Qt3DExtras::QSphereMesh is built on Qt's Qt3DRender::QGeometryRenderer, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DExtras::QSphereMesh that has a ritual and that
  Python can call so far, 14 names in all: 'metaObject', 'tr', 'rings',
  'slices', 'radius', 'generateTangents', 'setRings', 'setSlices',
  'setRadius', 'setGenerateTangents', 'radiusChanged', 'ringsChanged',
  'slicesChanged', 'generateTangentsChanged'. It can be made from Python, in
  1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *Qt3DExtras::QSphereMesh::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int Qt3DExtras::QSphereMesh::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'Qt3DExtras::QSphereMesh::~QSphereMesh()': the destructor: Python
    never removes a C++ Qt3DExtras::QSphereMesh.

  What has no ritual
  ------------------

  9 of the 27 functions Qt declares: 9 not a gap.

  What to expect
  --------------

  - The C++ Qt3DExtras::QSphereMesh is created by
    'Qt3DExtras::QSphereMesh(...)' at once, as Qt watches it from then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DExtras::QSphereMesh.
  - Qt tells when it has removed the C++ Qt3DExtras::QSphereMesh. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString Qt3DExtras::QSphereMesh::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dextras-qspheremesh.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString Qt3DExtras::QSphereMesh::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'Qt3DExtras', 'ritual_ZN10Qt3DExtras11QSphereMesh2trEPKcS2_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DExtras::QSphereMesh'
  #  What is looked at first where one of these properties is read or written
  #  by its name; see 'CheckedProperties'.
  __checked_reads__ = ('*',)
  __checked_writes__ = ('*',)
  #  Its functions read through the parts it was made with: what stands for
  #  one looks whether they are there; see 'ShapeUgly'.
  __ugly_class__ = ShapeUgly
  #  The signals Qt declares in Qt3DExtras::QSphereMesh, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'radiusChanged', 'ringsChanged', 'slicesChanged',
      'generateTangentsChanged',
  )

  #  A C++ Qt3DExtras::QSphereMesh Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DExtras_QSphereMesh'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *Qt3DExtras::QSphereMesh::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qspheremesh.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *Qt3DExtras::QSphereMesh::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DExtras11QSphereMesh10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def rings(self) -> int:
    """
    Calls Qt's 'int Qt3DExtras::QSphereMesh::rings() const'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dextras-qspheremesh.html#rings
    """
    #  int Qt3DExtras::QSphereMesh::rings() const
    return self.uglySide.call('ritual_ZNK10Qt3DExtras11QSphereMesh5ringsEv')

  def slices(self) -> int:
    """
    Calls Qt's 'int Qt3DExtras::QSphereMesh::slices() const'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dextras-qspheremesh.html#slices
    """
    #  int Qt3DExtras::QSphereMesh::slices() const
    return self.uglySide.call('ritual_ZNK10Qt3DExtras11QSphereMesh6slicesEv')

  def radius(self) -> float:
    """
    Calls Qt's 'float Qt3DExtras::QSphereMesh::radius() const'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dextras-qspheremesh.html#radius
    """
    #  float Qt3DExtras::QSphereMesh::radius() const
    return self.uglySide.call('ritual_ZNK10Qt3DExtras11QSphereMesh6radiusEv')

  def generateTangents(self) -> bool:
    """
    Calls Qt's 'bool Qt3DExtras::QSphereMesh::generateTangents() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qspheremesh.html#generateTangents
    """
    #  bool Qt3DExtras::QSphereMesh::generateTangents() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DExtras11QSphereMesh16generateTangentsEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def setRings(self, rings: int) -> None:
    """
    Calls Qt's 'void Qt3DExtras::QSphereMesh::setRings(int rings)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qspheremesh.html#setRings

    Parameters
    ----------

    rings : int
      Passed on as it is.

    Raises
    ------

    ValueError
      There are fewer than 2.
    """
    #  void Qt3DExtras::QSphereMesh::setRings(int rings)
    Qt3DExtras.QSphereGeometry._refuseTooFew(rings=rings)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras11QSphereMesh8setRingsEi', rings,
    )

  @overload(int)
  def setSlices(self, slices: int) -> None:
    """
    Calls Qt's 'void Qt3DExtras::QSphereMesh::setSlices(int slices)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qspheremesh.html#setSlices

    Parameters
    ----------

    slices : int
      Passed on as it is.

    Raises
    ------

    ValueError
      There are fewer than 1.
    """
    #  void Qt3DExtras::QSphereMesh::setSlices(int slices)
    Qt3DExtras.QSphereGeometry._refuseTooFew(slices=slices)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras11QSphereMesh9setSlicesEi', slices,
    )

  @overload(float)
  def setRadius(self, radius: float) -> None:
    """
    Calls Qt's 'void Qt3DExtras::QSphereMesh::setRadius(float radius)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qspheremesh.html#setRadius

    Parameters
    ----------

    radius : float
      Passed on as it is.
    """
    #  void Qt3DExtras::QSphereMesh::setRadius(float radius)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras11QSphereMesh9setRadiusEf', radius,
    )

  @overload(bool)
  def setGenerateTangents(self, gen: bool) -> None:
    """
    Calls Qt's 'void Qt3DExtras::QSphereMesh::setGenerateTangents(bool gen)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qspheremesh.html#setGenerateTangents

    Parameters
    ----------

    gen : bool
      Passed on as it is.
    """
    #  void Qt3DExtras::QSphereMesh::setGenerateTangents(bool gen)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras11QSphereMesh19setGenerateTangentsEb', gen,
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
  @overload(Qt3DCore.QNode)
  @overload(NoneType)
  def __init__(self, parent: Optional[Qt3DCore.QNode] = None) -> None:
    """
    Calls Qt's 'Qt3DExtras::QSphereMesh::QSphereMesh(Qt3DCore::QNode
    *parent)' at once: Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qspheremesh.html#QSphereMesh

    Parameters
    ----------

    parent : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  Qt3DExtras::QSphereMesh::QSphereMesh(Qt3DCore::QNode *parent)
    self._noteCreation(QSphereMesh, lambda: Rituals.callFrom(
        'Qt3DExtras',
        'ritual_ZN10Qt3DExtras11QSphereMeshC1EPN8Qt3DCore5QNodeE',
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

  @overload(float)
  def radiusChanged(self, radius: float) -> None:
    """
    Calls Qt's 'void Qt3DExtras::QSphereMesh::radiusChanged(float radius)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qspheremesh.html#radiusChanged

    Parameters
    ----------

    radius : float
      Passed on as it is.
    """
    #  void Qt3DExtras::QSphereMesh::radiusChanged(float radius)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras11QSphereMesh13radiusChangedEf', radius,
    )

  @overload(int)
  def ringsChanged(self, rings: int) -> None:
    """
    Calls Qt's 'void Qt3DExtras::QSphereMesh::ringsChanged(int rings)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qspheremesh.html#ringsChanged

    Parameters
    ----------

    rings : int
      Passed on as it is.
    """
    #  void Qt3DExtras::QSphereMesh::ringsChanged(int rings)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras11QSphereMesh12ringsChangedEi', rings,
    )

  @overload(int)
  def slicesChanged(self, slices: int) -> None:
    """
    Calls Qt's 'void Qt3DExtras::QSphereMesh::slicesChanged(int slices)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qspheremesh.html#slicesChanged

    Parameters
    ----------

    slices : int
      Passed on as it is.
    """
    #  void Qt3DExtras::QSphereMesh::slicesChanged(int slices)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras11QSphereMesh13slicesChangedEi', slices,
    )

  @overload(bool)
  def generateTangentsChanged(self, generateTangents: bool) -> None:
    """
    Calls Qt's 'void Qt3DExtras::QSphereMesh::generateTangentsChanged(bool
    generateTangents)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qspheremesh.html

    Parameters
    ----------

    generateTangents : bool
      Passed on as it is.
    """
    #  void Qt3DExtras::QSphereMesh::generateTangentsChanged(bool
    #      generateTangents)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras11QSphereMesh23generateTangentsChangedEb',
        generateTangents,
    )
