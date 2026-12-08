"""
QSSGSceneDesc::Mesh binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DAssetUtils/6.12.0/QtQuick3DAssetUtils/private/qssgscenedesc_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGSceneDesc::Mesh to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QSSGSceneDesc

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QByteArray
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']


class Mesh(QSSGSceneDesc.Node):
  """
  The cute side of Qt's QSSGSceneDesc::Mesh: a plain Python object standing
  in front of one C++ QSSGSceneDesc::Mesh.

  It is built on the cute 'QSSGSceneDesc::Node', as Qt's QSSGSceneDesc::Mesh
  is built on Qt's QSSGSceneDesc::Node, and has everything that class has.

  C++ hands a QSSGSceneDesc::Mesh around as a copy, so every C++
  QSSGSceneDesc::Mesh behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGSceneDesc::Mesh yet. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QSSGSceneDesc::Mesh that
  Python can read are attributes, 1 in all: 'idx'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGSceneDesc::Mesh::~Mesh()': the destructor: Python removes its
    C++ QSSGSceneDesc::Mesh by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGSceneDesc::Mesh is created at the first use, not by
    'QSSGSceneDesc::Mesh(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGSceneDesc::Mesh back gives a copy the ritual made
    for Python, in a new cute QSSGSceneDesc::Mesh.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGSceneDesc::Mesh'

  #  Qt's '~QSSGSceneDesc::Mesh()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGSceneDesc::Mesh behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN13QSSGSceneDesc4MeshD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGSceneDesc::Mesh, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  idx = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @idx.GET
  def _getIdx(self) -> int:
    """
    Reads Qt's data member 'qsizetype QSSGSceneDesc::Mesh::idx'.
    """
    #  reads the data member qsizetype QSSGSceneDesc::Mesh::idx
    return self.uglySide.call('ritual_get_13QSSGSceneDesc4Mesh3idx')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @idx.SET
  def _setIdx(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QSSGSceneDesc::Mesh::idx'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('idx', value, int)
    #  writes the data member qsizetype QSSGSceneDesc::Mesh::idx
    self.uglySide.call('ritual_set_13QSSGSceneDesc4Mesh3idx', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Mesh:
    """
    Gives a new QSSGSceneDesc::Mesh made by Qt's copy constructor: a C++
    QSSGSceneDesc::Mesh of its own, which Python owns, holding what this one
    holds.
    """
    return Mesh(self)

  def __deepcopy__(self, memo: dict) -> Mesh:
    """As '__copy__': C++ copies a QSSGSceneDesc::Mesh whole."""
    return Mesh(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QByteArray, int)
  def __init__(self, name: QByteArray, index: int) -> None:
    """
    Notes what was given, for Qt's 'QSSGSceneDesc::Mesh::Mesh(QByteArray
    name, qsizetype index)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgscenedesc-mesh.html#Mesh

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    index : int
      Passed on as it is.
    """
    #  QSSGSceneDesc::Mesh::Mesh(QByteArray name, qsizetype index)
    self._noteCreation(Mesh, lambda: Rituals.callFrom(
        'QtQuick3DAssetUtils',
        'ritual_ZN13QSSGSceneDesc4MeshC1E10QByteArrayx',
        self._valueOf(name), index,
    ))

  @overload(THIS)
  def __init__(self, other: Mesh) -> None:
    """
    Notes what was given, for Qt's 'QSSGSceneDesc::Mesh::Mesh(const
    QSSGSceneDesc::Mesh &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgscenedesc-mesh.html#Mesh

    Parameters
    ----------

    other : Mesh
      Passed on as a value: Qt reads the C++ QSSGSceneDesc::Mesh, which stays
      Python's own.
    """
    #  QSSGSceneDesc::Mesh::Mesh(const QSSGSceneDesc::Mesh &other)
    self._noteCreation(Mesh, lambda: Rituals.callFrom(
        'QtQuick3DAssetUtils', 'ritual_ZN13QSSGSceneDesc4MeshC1ERKS0_',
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
