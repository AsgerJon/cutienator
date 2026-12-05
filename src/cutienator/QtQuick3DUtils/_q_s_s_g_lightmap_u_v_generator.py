"""
QSSGLightmapUVGenerator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssglightmapuvgenerator_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGLightmapUVGenerator to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QSSGRenderComponentType

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from ..QtCore import QByteArray
  from . import QSSGLightmapUVGeneratorResult
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']


class QSSGLightmapUVGenerator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGLightmapUVGenerator: a plain Python object
  standing in front of one C++ QSSGLightmapUVGenerator.

  C++ hands a QSSGLightmapUVGenerator around as a copy, so every C++
  QSSGLightmapUVGenerator behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGLightmapUVGenerator that has a ritual and that
  Python can call so far, 1 name in all: 'run'. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGLightmapUVGenerator::~QSSGLightmapUVGenerator()': the
    destructor: Python removes its C++ QSSGLightmapUVGenerator by it, and has
    no other use for it.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QSSGLightmapUVGenerator is created at the first use, not by
    'QSSGLightmapUVGenerator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGLightmapUVGenerator back gives a copy the ritual
    made for Python, in a new cute QSSGLightmapUVGenerator.
  - Each name of Qt's QSSGLightmapUVGenerator that has no cute function yet,
    'remap', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGLightmapUVGenerator'

  #  Qt's '~QSSGLightmapUVGenerator()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGLightmapUVGenerator behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QSSGLightmapUVGeneratorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGLightmapUVGenerator:
    """
    Gives a new QSSGLightmapUVGenerator made by Qt's copy constructor: a C++
    QSSGLightmapUVGenerator of its own, which Python owns, holding what this
    one holds.
    """
    return QSSGLightmapUVGenerator(self)

  def __deepcopy__(self, memo: dict) -> QSSGLightmapUVGenerator:
    """As '__copy__': C++ copies a QSSGLightmapUVGenerator whole."""
    return QSSGLightmapUVGenerator(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGLightmapUVGenerator::QSSGLightmapUVGenerator()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglightmapuvgenerator.html
    """
    #  QSSGLightmapUVGenerator::QSSGLightmapUVGenerator()
    self._noteCreation(QSSGLightmapUVGenerator, lambda: Rituals.callFrom(
        'QtQuick3DUtils', 'ritual_ZN23QSSGLightmapUVGeneratorC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGLightmapUVGenerator) -> None:
    """
    Notes what was given, for Qt's
    'QSSGLightmapUVGenerator::QSSGLightmapUVGenerator(const
    QSSGLightmapUVGenerator &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssglightmapuvgenerator.html

    Parameters
    ----------

    other : QSSGLightmapUVGenerator
      Passed on as a value: Qt reads the C++ QSSGLightmapUVGenerator, which
      stays Python's own.
    """
    #  QSSGLightmapUVGenerator::QSSGLightmapUVGenerator(const
    #      QSSGLightmapUVGenerator &other)
    self._noteCreation(QSSGLightmapUVGenerator, lambda: Rituals.callFrom(
        'QtQuick3DUtils', 'ritual_ZN23QSSGLightmapUVGeneratorC1ERKS_',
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

  @overload(
      QByteArray, QByteArray, QByteArray, QByteArray,
      QSSGRenderComponentType, float,
  )
  def run(
      self,
      positions: QByteArray,
      normals: QByteArray,
      uv0: QByteArray,
      index: QByteArray,
      indexComponentType: QSSGRenderComponentType,
      texelsPerUnit: float,
  ) -> QSSGLightmapUVGeneratorResult:
    """
    Calls Qt's 'QSSGLightmapUVGeneratorResult
    QSSGLightmapUVGenerator::run(const QByteArray &positions, const
    QByteArray &normals, const QByteArray &uv0, const QByteArray &index,
    QSSGMesh::Mesh::ComponentType indexComponentType, float texelsPerUnit)'.

    Qt's own words: https://doc.qt.io/qt-6/qssglightmapuvgenerator.html#run

    Parameters
    ----------

    positions : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    normals : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    uv0 : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    index : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    indexComponentType : QSSGRenderComponentType
      Passed on as its number.

    texelsPerUnit : float
      Passed on as it is.

    Returns
    -------

    QSSGLightmapUVGeneratorResult
      A new cute QSSGLightmapUVGeneratorResult around the copy Qt gave back.
      Python owns it.
    """
    #  QSSGLightmapUVGeneratorResult QSSGLightmapUVGenerator::run(const
    #      QByteArray &positions, const QByteArray &normals, const QByteArray
    #      &uv0, const QByteArray &index, QSSGMesh::Mesh::ComponentType
    #      indexComponentType, float texelsPerUnit)
    address = self.uglySide.call(
        'ritual_ZN23QSSGLightmapUVGenerator3runERK10QByteArrayS2_S2_S2_23QS'
        'SGRenderComponentTypef',
        self._valueOf(positions), self._valueOf(normals), self._valueOf(uv0),
        self._valueOf(index), indexComponentType.value, texelsPerUnit,
    )
    from . import QSSGLightmapUVGeneratorResult
    return QSSGLightmapUVGeneratorResult._cuteOwning(address)

  @staticmethod
  def remap(*__, **_) -> Never:
    """
    Qt's 'QSSGLightmapUVGenerator::remap': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QSSGLightmapUVGenerator.remap' has no cute function yet. Qt's "
        "'QSSGLightmapUVGenerator::remap': a template: a pattern and no "
        "single function.")
