"""
QSGCurveFillNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgcurvefillnode_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSGCurveFillNode to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject
from ..QtGui import QGradient
from . import QSGCurveAbstractNode, QSGGeometry, QSGGradientCache

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QColor, QVector2D, QVector3D
  from . import QSGTextureProvider, QSGTransform
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QColor = WAIT['QColor']
  QSGTextureProvider = WAIT['QSGTextureProvider']
  QSGTransform = WAIT['QSGTransform']
  QVector2D = WAIT['QVector2D']
  QVector3D = WAIT['QVector3D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGCurveFillNode(QObject, QSGCurveAbstractNode):
  """
  The cute side of Qt's QSGCurveFillNode: a plain Python object standing in
  front of one C++ QSGCurveFillNode.

  It is built on the cute 'QObject', as Qt's QSGCurveFillNode is built on
  Qt's QObject, and has everything that class has. It is built on the cute
  'QSGCurveAbstractNode' as well, as Qt's QSGCurveFillNode is built on Qt's
  QSGCurveAbstractNode too, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGCurveFillNode that has a ritual and that Python
  can call so far, 27 names in all: 'metaObject', 'tr', 'setColor', 'color',
  'setFillTextureProvider', 'fillTextureProvider', 'setFillGradient',
  'fillGradient', 'setGradientType', 'gradientType', 'setFillTransform',
  'fillTransform', 'debug', 'setDebug', 'appendTriangle', 'uncookedIndexes',
  'cookGeometry', 'reserve', 'preprocess', 'boundsSize', 'setBoundsSize',
  'useStandardDerivatives', 'setUseStandardDerivatives',
  'handleTextureChanged', 'handleTextureProviderDestroyed', 'updateMaterial',
  'attributes'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's QSGCurveFillNode that Python can read are attributes,
  10 in all: 'm_uncookedVertexes', 'm_uncookedIndexes', 'm_fillGradient',
  'm_textureProvider', 'm_boundsSize', 'm_fillTransform', 'm_color',
  'm_gradientType', 'm_debug', 'm_useStandardDerivatives'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QSGCurveFillNode::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QSGCurveFillNode::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'void QSGCurveFillNode::appendTriangle(const std::array<QVector2D,
    3> &v, const std::array<QVector2D, 3> &n, std::function<QVector3D
    (QVector2D)> uvForPoint)': names 'std::array<QVector2D, 3>', which has no
    cute class yet.
  - Qt's 'void QSGCurveFillNode::appendTriangle(const QVector2D &v1, const
    QVector2D &v2, const QVector2D &v3, std::function<QVector3D (QVector2D)>
    uvForPoint)': takes a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 34 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QSGCurveFillNode is created at the first use, not by
    'QSGCurveFillNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGCurveFillNode.
  - Qt tells when it has removed the C++ QSGCurveFillNode. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The classes Qt writes inside QSGCurveFillNode, each a class in here as
  #  in C++.

  class CurveNodeVertex(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGCurveFillNode::CurveNodeVertex: a plain Python
    object standing in front of one C++ QSGCurveFillNode::CurveNodeVertex.

    C++ hands a QSGCurveFillNode::CurveNodeVertex around as a copy, so every
    C++ QSGCurveFillNode::CurveNodeVertex behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QSGCurveFillNode::CurveNodeVertex yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSGCurveFillNode::CurveNodeVertex that Python can read are attributes, 11
    in all: 'x', 'y', 'u', 'v', 'w', 'dudx', 'dvdx', 'dudy', 'dvdy', 'nx',
    'ny'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSGCurveFillNode::CurveNodeVertex::~CurveNodeVertex()': the
      destructor: Python removes its C++ QSGCurveFillNode::CurveNodeVertex by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QSGCurveFillNode::CurveNodeVertex is created at the first use,
      not by 'QSGCurveFillNode::CurveNodeVertex(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGCurveFillNode::CurveNodeVertex back gives a copy
      the ritual made for Python, in a new cute
      QSGCurveFillNode::CurveNodeVertex.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSGCurveFillNode::CurveNodeVertex'

    #  Qt's '~QSGCurveFillNode::CurveNodeVertex()'. Naming it makes this a
    #  value class: Python owns every C++ QSGCurveFillNode::CurveNodeVertex
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN16QSGCurveFillNode15CurveNodeVertexD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSGCurveFillNode::CurveNodeVertex, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    x = Field()
    y = Field()
    u = Field()
    v = Field()
    w = Field()
    dudx = Field()
    dvdx = Field()
    dudy = Field()
    dvdy = Field()
    nx = Field()
    ny = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @x.GET
    def _getX(self) -> float:
      """
      Reads Qt's data member 'float QSGCurveFillNode::CurveNodeVertex::x'.
      """
      #  reads the data member float QSGCurveFillNode::CurveNodeVertex::x
      return self.uglySide.call(
          'ritual_get_16QSGCurveFillNode15CurveNodeVertex1x',
      )

    @y.GET
    def _getY(self) -> float:
      """
      Reads Qt's data member 'float QSGCurveFillNode::CurveNodeVertex::y'.
      """
      #  reads the data member float QSGCurveFillNode::CurveNodeVertex::y
      return self.uglySide.call(
          'ritual_get_16QSGCurveFillNode15CurveNodeVertex1y',
      )

    @u.GET
    def _getU(self) -> float:
      """
      Reads Qt's data member 'float QSGCurveFillNode::CurveNodeVertex::u'.
      """
      #  reads the data member float QSGCurveFillNode::CurveNodeVertex::u
      return self.uglySide.call(
          'ritual_get_16QSGCurveFillNode15CurveNodeVertex1u',
      )

    @v.GET
    def _getV(self) -> float:
      """
      Reads Qt's data member 'float QSGCurveFillNode::CurveNodeVertex::v'.
      """
      #  reads the data member float QSGCurveFillNode::CurveNodeVertex::v
      return self.uglySide.call(
          'ritual_get_16QSGCurveFillNode15CurveNodeVertex1v',
      )

    @w.GET
    def _getW(self) -> float:
      """
      Reads Qt's data member 'float QSGCurveFillNode::CurveNodeVertex::w'.
      """
      #  reads the data member float QSGCurveFillNode::CurveNodeVertex::w
      return self.uglySide.call(
          'ritual_get_16QSGCurveFillNode15CurveNodeVertex1w',
      )

    @dudx.GET
    def _getDudx(self) -> float:
      """
      Reads Qt's data member 'float QSGCurveFillNode::CurveNodeVertex::dudx'.
      """
      #  reads the data member float QSGCurveFillNode::CurveNodeVertex::dudx
      return self.uglySide.call(
          'ritual_get_16QSGCurveFillNode15CurveNodeVertex4dudx',
      )

    @dvdx.GET
    def _getDvdx(self) -> float:
      """
      Reads Qt's data member 'float QSGCurveFillNode::CurveNodeVertex::dvdx'.
      """
      #  reads the data member float QSGCurveFillNode::CurveNodeVertex::dvdx
      return self.uglySide.call(
          'ritual_get_16QSGCurveFillNode15CurveNodeVertex4dvdx',
      )

    @dudy.GET
    def _getDudy(self) -> float:
      """
      Reads Qt's data member 'float QSGCurveFillNode::CurveNodeVertex::dudy'.
      """
      #  reads the data member float QSGCurveFillNode::CurveNodeVertex::dudy
      return self.uglySide.call(
          'ritual_get_16QSGCurveFillNode15CurveNodeVertex4dudy',
      )

    @dvdy.GET
    def _getDvdy(self) -> float:
      """
      Reads Qt's data member 'float QSGCurveFillNode::CurveNodeVertex::dvdy'.
      """
      #  reads the data member float QSGCurveFillNode::CurveNodeVertex::dvdy
      return self.uglySide.call(
          'ritual_get_16QSGCurveFillNode15CurveNodeVertex4dvdy',
      )

    @nx.GET
    def _getNx(self) -> float:
      """
      Reads Qt's data member 'float QSGCurveFillNode::CurveNodeVertex::nx'.
      """
      #  reads the data member float QSGCurveFillNode::CurveNodeVertex::nx
      return self.uglySide.call(
          'ritual_get_16QSGCurveFillNode15CurveNodeVertex2nx',
      )

    @ny.GET
    def _getNy(self) -> float:
      """
      Reads Qt's data member 'float QSGCurveFillNode::CurveNodeVertex::ny'.
      """
      #  reads the data member float QSGCurveFillNode::CurveNodeVertex::ny
      return self.uglySide.call(
          'ritual_get_16QSGCurveFillNode15CurveNodeVertex2ny',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @x.SET
    def _setX(self, value: float) -> None:
      """
      Writes Qt's data member 'float QSGCurveFillNode::CurveNodeVertex::x'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('x', value, int, float)
      #  writes the data member float QSGCurveFillNode::CurveNodeVertex::x
      self.uglySide.call(
          'ritual_set_16QSGCurveFillNode15CurveNodeVertex1x', value,
      )

    @y.SET
    def _setY(self, value: float) -> None:
      """
      Writes Qt's data member 'float QSGCurveFillNode::CurveNodeVertex::y'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('y', value, int, float)
      #  writes the data member float QSGCurveFillNode::CurveNodeVertex::y
      self.uglySide.call(
          'ritual_set_16QSGCurveFillNode15CurveNodeVertex1y', value,
      )

    @u.SET
    def _setU(self, value: float) -> None:
      """
      Writes Qt's data member 'float QSGCurveFillNode::CurveNodeVertex::u'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('u', value, int, float)
      #  writes the data member float QSGCurveFillNode::CurveNodeVertex::u
      self.uglySide.call(
          'ritual_set_16QSGCurveFillNode15CurveNodeVertex1u', value,
      )

    @v.SET
    def _setV(self, value: float) -> None:
      """
      Writes Qt's data member 'float QSGCurveFillNode::CurveNodeVertex::v'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('v', value, int, float)
      #  writes the data member float QSGCurveFillNode::CurveNodeVertex::v
      self.uglySide.call(
          'ritual_set_16QSGCurveFillNode15CurveNodeVertex1v', value,
      )

    @w.SET
    def _setW(self, value: float) -> None:
      """
      Writes Qt's data member 'float QSGCurveFillNode::CurveNodeVertex::w'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('w', value, int, float)
      #  writes the data member float QSGCurveFillNode::CurveNodeVertex::w
      self.uglySide.call(
          'ritual_set_16QSGCurveFillNode15CurveNodeVertex1w', value,
      )

    @dudx.SET
    def _setDudx(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QSGCurveFillNode::CurveNodeVertex::dudx'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('dudx', value, int, float)
      #  writes the data member float QSGCurveFillNode::CurveNodeVertex::dudx
      self.uglySide.call(
          'ritual_set_16QSGCurveFillNode15CurveNodeVertex4dudx', value,
      )

    @dvdx.SET
    def _setDvdx(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QSGCurveFillNode::CurveNodeVertex::dvdx'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('dvdx', value, int, float)
      #  writes the data member float QSGCurveFillNode::CurveNodeVertex::dvdx
      self.uglySide.call(
          'ritual_set_16QSGCurveFillNode15CurveNodeVertex4dvdx', value,
      )

    @dudy.SET
    def _setDudy(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QSGCurveFillNode::CurveNodeVertex::dudy'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('dudy', value, int, float)
      #  writes the data member float QSGCurveFillNode::CurveNodeVertex::dudy
      self.uglySide.call(
          'ritual_set_16QSGCurveFillNode15CurveNodeVertex4dudy', value,
      )

    @dvdy.SET
    def _setDvdy(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QSGCurveFillNode::CurveNodeVertex::dvdy'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('dvdy', value, int, float)
      #  writes the data member float QSGCurveFillNode::CurveNodeVertex::dvdy
      self.uglySide.call(
          'ritual_set_16QSGCurveFillNode15CurveNodeVertex4dvdy', value,
      )

    @nx.SET
    def _setNx(self, value: float) -> None:
      """
      Writes Qt's data member 'float QSGCurveFillNode::CurveNodeVertex::nx'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('nx', value, int, float)
      #  writes the data member float QSGCurveFillNode::CurveNodeVertex::nx
      self.uglySide.call(
          'ritual_set_16QSGCurveFillNode15CurveNodeVertex2nx', value,
      )

    @ny.SET
    def _setNy(self, value: float) -> None:
      """
      Writes Qt's data member 'float QSGCurveFillNode::CurveNodeVertex::ny'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('ny', value, int, float)
      #  writes the data member float QSGCurveFillNode::CurveNodeVertex::ny
      self.uglySide.call(
          'ritual_set_16QSGCurveFillNode15CurveNodeVertex2ny', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> CurveNodeVertex:
      """
      Gives a new QSGCurveFillNode::CurveNodeVertex made by Qt's copy
      constructor: a C++ QSGCurveFillNode::CurveNodeVertex of its own, which
      Python owns, holding what this one holds.
      """
      return QSGCurveFillNode.CurveNodeVertex(self)

    def __deepcopy__(self, memo: dict) -> CurveNodeVertex:
      """As '__copy__': C++ copies a QSGCurveFillNode::CurveNodeVertex whole."""
      return QSGCurveFillNode.CurveNodeVertex(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSGCurveFillNode::CurveNodeVertex::CurveNodeVertex()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgcurvefillnode-curvenodevertex.html
      """
      #  QSGCurveFillNode::CurveNodeVertex::CurveNodeVertex()
      self._noteCreation(
          QSGCurveFillNode.CurveNodeVertex, lambda: Rituals.callFrom(
              'QtQuick', 'ritual_ZN16QSGCurveFillNode15CurveNodeVertexC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSGCurveFillNode.CurveNodeVertex) -> None:
      """
      Notes what was given, for Qt's
      'QSGCurveFillNode::CurveNodeVertex::CurveNodeVertex(const
      QSGCurveFillNode::CurveNodeVertex &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgcurvefillnode-curvenodevertex.html

      Parameters
      ----------

      other : QSGCurveFillNode.CurveNodeVertex
        Passed on as a value: Qt reads the C++
        QSGCurveFillNode::CurveNodeVertex, which stays Python's own.
      """
      #  QSGCurveFillNode::CurveNodeVertex::CurveNodeVertex(const
      #      QSGCurveFillNode::CurveNodeVertex &other)
      self._noteCreation(
          QSGCurveFillNode.CurveNodeVertex, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN16QSGCurveFillNode15CurveNodeVertexC1ERKS0_',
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

  #  Qt's 'QList<QSGCurveFillNode::CurveNodeVertex>': the list of
  #  QSGCurveFillNode::CurveNodeVertex, which 'QList[CurveNodeVertex]' gives.
  #  It is made here, so that there is one as soon as there can be a
  #  QSGCurveFillNode::CurveNodeVertex.
  QList.createSpecialization(
      CurveNodeVertex, 'value',
      make='ritual_list_make_QSGCurveFillNode__CurveNodeVertex',
      add='ritual_list_add_QSGCurveFillNode__CurveNodeVertex',
      size='ritual_list_size_QSGCurveFillNode__CurveNodeVertex',
      at='ritual_list_at_QSGCurveFillNode__CurveNodeVertex',
      drop='ritual_list_drop_QSGCurveFillNode__CurveNodeVertex',
  )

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
    Calls Qt's 'QString QSGCurveFillNode::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgcurvefillnode.html#tr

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
    #  QString QSGCurveFillNode::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QSGCurveFillNode2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  def attributes() -> QSGGeometry.AttributeSet:
    """
    Calls Qt's 'const QSGGeometry::AttributeSet
    &QSGCurveFillNode::attributes()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgcurvefillnode.html#attributes

    Returns
    -------

    QSGGeometry.AttributeSet
      A new cute QSGGeometry::AttributeSet around the copy Qt gave back.
      Python owns it.
    """
    #  const QSGGeometry::AttributeSet &QSGCurveFillNode::attributes()
    address = Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QSGCurveFillNode10attributesEv',
    )
    return QSGGeometry.AttributeSet._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGCurveFillNode'

  #  Qt's QSGCurveFillNode is built on more than one class. The part of a C++
  #  QSGCurveFillNode that belongs to a class after the first begins
  #  somewhere inside the object, and the ritual named for that class gives
  #  where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QSGCurveAbstractNode':
          'ritual_cast_QSGCurveFillNode_QSGCurveAbstractNode',
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGCurveFillNode, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_uncookedVertexes = Field()
  m_uncookedIndexes = Field()
  m_fillGradient = Field()
  m_textureProvider = Field()
  m_boundsSize = Field()
  m_fillTransform = Field()
  m_color = Field()
  m_gradientType = Field()
  m_debug = Field()
  m_useStandardDerivatives = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_uncookedVertexes.GET
  def _getM_uncookedVertexes(self) -> QList[CurveNodeVertex]:
    """
    Reads Qt's data member 'QList<QSGCurveFillNode::CurveNodeVertex>
    QSGCurveFillNode::m_uncookedVertexes' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSGCurveFillNode. It keeps this object alive while it is held.
    """
    #  reads the data member QList<CurveNodeVertex>
    #      QSGCurveFillNode::m_uncookedVertexes
    address = self.uglySide.call(
        'ritual_get_16QSGCurveFillNode18m_uncookedVertexes',
    )
    return QList[QSGCurveFillNode.CurveNodeVertex]._cuteInside(address, self)

  @m_uncookedIndexes.GET
  def _getM_uncookedIndexes(self) -> QList['quint32']:
    """
    Reads Qt's data member 'QList<quint32>
    QSGCurveFillNode::m_uncookedIndexes' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSGCurveFillNode. It keeps this object alive while it is held.
    """
    #  reads the data member QList<quint32>
    #      QSGCurveFillNode::m_uncookedIndexes
    address = self.uglySide.call(
        'ritual_get_16QSGCurveFillNode17m_uncookedIndexes',
    )
    return QList['quint32']._cuteInside(address, self)

  @m_fillGradient.GET
  def _getM_fillGradient(self) -> QSGGradientCache.GradientDesc:
    """
    Reads Qt's data member 'QSGGradientCache::GradientDesc
    QSGCurveFillNode::m_fillGradient' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSGCurveFillNode. It keeps this object alive while it is held.
    """
    #  reads the data member QSGGradientCache::GradientDesc
    #      QSGCurveFillNode::m_fillGradient
    address = self.uglySide.call(
        'ritual_get_16QSGCurveFillNode14m_fillGradient',
    )
    return QSGGradientCache.GradientDesc._cuteInside(address, self)

  @m_textureProvider.GET
  def _getM_textureProvider(self) -> Optional[QSGTextureProvider]:
    """
    Reads Qt's data member 'QSGTextureProvider *
    QSGCurveFillNode::m_textureProvider'.
    """
    #  reads the data member QSGTextureProvider *
    #      QSGCurveFillNode::m_textureProvider
    address = self.uglySide.call(
        'ritual_get_16QSGCurveFillNode17m_textureProvider',
    )
    from . import QSGTextureProvider
    return QSGTextureProvider._cuteAt(address)

  @m_boundsSize.GET
  def _getM_boundsSize(self) -> QVector2D:
    """
    Reads Qt's data member 'QVector2D QSGCurveFillNode::m_boundsSize' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSGCurveFillNode. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector2D QSGCurveFillNode::m_boundsSize
    address = self.uglySide.call(
        'ritual_get_16QSGCurveFillNode12m_boundsSize',
    )
    from ..QtGui import QVector2D
    return QVector2D._cuteInside(address, self)

  @m_fillTransform.GET
  def _getM_fillTransform(self) -> QSGTransform:
    """
    Reads Qt's data member 'QSGTransform QSGCurveFillNode::m_fillTransform'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSGCurveFillNode. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSGTransform QSGCurveFillNode::m_fillTransform
    address = self.uglySide.call(
        'ritual_get_16QSGCurveFillNode15m_fillTransform',
    )
    from . import QSGTransform
    return QSGTransform._cuteInside(address, self)

  @m_color.GET
  def _getM_color(self) -> QColor:
    """
    Reads Qt's data member 'QColor QSGCurveFillNode::m_color' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QSGCurveFillNode. It keeps this object alive while it is
    held.
    """
    #  reads the data member QColor QSGCurveFillNode::m_color
    address = self.uglySide.call('ritual_get_16QSGCurveFillNode7m_color')
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_gradientType.GET
  def _getM_gradientType(self) -> QGradient.Type:
    """
    Reads Qt's data member 'QGradient::Type
    QSGCurveFillNode::m_gradientType'.
    """
    #  reads the data member QGradient::Type QSGCurveFillNode::m_gradientType
    return QGradient.Type(self.uglySide.call(
        'ritual_get_16QSGCurveFillNode14m_gradientType',
    ))

  @m_debug.GET
  def _getM_debug(self) -> float:
    """
    Reads Qt's data member 'float QSGCurveFillNode::m_debug'.
    """
    #  reads the data member float QSGCurveFillNode::m_debug
    return self.uglySide.call('ritual_get_16QSGCurveFillNode7m_debug')

  @m_useStandardDerivatives.GET
  def _getM_useStandardDerivatives(self) -> bool:
    """
    Reads Qt's data member 'bool QSGCurveFillNode::m_useStandardDerivatives'.
    """
    #  reads the data member bool QSGCurveFillNode::m_useStandardDerivatives
    return self.uglySide.call(
        'ritual_get_16QSGCurveFillNode24m_useStandardDerivatives',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QSGCurveFillNode::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgcurvefillnode.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QSGCurveFillNode::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK16QSGCurveFillNode10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def color(self) -> QColor:
    """
    Calls Qt's 'QColor QSGCurveFillNode::color() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgcurvefillnode.html#color

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QSGCurveFillNode::color() const
    address = self.uglySide.call('ritual_ZNK16QSGCurveFillNode5colorEv')
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  def fillTextureProvider(self) -> Optional[QSGTextureProvider]:
    """
    Calls Qt's 'QSGTextureProvider *QSGCurveFillNode::fillTextureProvider()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgcurvefillnode.html#fillTextureProvider

    Returns
    -------

    Optional[QSGTextureProvider]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGTextureProvider *QSGCurveFillNode::fillTextureProvider() const
    address = self.uglySide.call(
        'ritual_ZNK16QSGCurveFillNode19fillTextureProviderEv',
    )
    from . import QSGTextureProvider
    return QSGTextureProvider._cuteAt(address)

  def fillGradient(self) -> Optional[QSGGradientCache.GradientDesc]:
    """
    Calls Qt's 'const QSGGradientCache::GradientDesc
    *QSGCurveFillNode::fillGradient() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgcurvefillnode.html#fillGradient

    Returns
    -------

    Optional[QSGGradientCache.GradientDesc]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QSGGradientCache::GradientDesc *QSGCurveFillNode::fillGradient()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK16QSGCurveFillNode12fillGradientEv',
    )
    return QSGGradientCache.GradientDesc._cuteAt(address)

  def gradientType(self) -> QGradient.Type:
    """
    Calls Qt's 'QGradient::Type QSGCurveFillNode::gradientType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgcurvefillnode.html#gradientType

    Returns
    -------

    QGradient.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QGradient.Type(number)'
      gives.
    """
    #  QGradient::Type QSGCurveFillNode::gradientType() const
    return QGradient.Type(self.uglySide.call(
        'ritual_ZNK16QSGCurveFillNode12gradientTypeEv',
    ))

  def fillTransform(self) -> Optional[QSGTransform]:
    """
    Calls Qt's 'const QSGTransform *QSGCurveFillNode::fillTransform() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgcurvefillnode.html#fillTransform

    Returns
    -------

    Optional[QSGTransform]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QSGTransform *QSGCurveFillNode::fillTransform() const
    address = self.uglySide.call(
        'ritual_ZNK16QSGCurveFillNode13fillTransformEv',
    )
    from . import QSGTransform
    return QSGTransform._cuteAt(address)

  def debug(self) -> float:
    """
    Calls Qt's 'float QSGCurveFillNode::debug() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgcurvefillnode.html#debug
    """
    #  float QSGCurveFillNode::debug() const
    return self.uglySide.call('ritual_ZNK16QSGCurveFillNode5debugEv')

  def uncookedIndexes(self) -> QList['quint32']:
    """
    Calls Qt's 'QList<quint32> QSGCurveFillNode::uncookedIndexes() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgcurvefillnode.html#uncookedIndexes

    Returns
    -------

    QList['quint32']
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<quint32> QSGCurveFillNode::uncookedIndexes() const
    address = self.uglySide.call(
        'ritual_ZNK16QSGCurveFillNode15uncookedIndexesEv',
    )
    return QList['quint32']._cuteOwning(address)

  def boundsSize(self) -> QVector2D:
    """
    Calls Qt's 'QVector2D QSGCurveFillNode::boundsSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgcurvefillnode.html#boundsSize

    Returns
    -------

    QVector2D
      A new cute QVector2D around the copy Qt gave back. Python owns it.
    """
    #  QVector2D QSGCurveFillNode::boundsSize() const
    address = self.uglySide.call(
        'ritual_ZNK16QSGCurveFillNode10boundsSizeEv',
    )
    from ..QtGui import QVector2D
    return QVector2D._cuteOwning(address)

  def useStandardDerivatives(self) -> bool:
    """
    Calls Qt's 'bool QSGCurveFillNode::useStandardDerivatives() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgcurvefillnode.html#useStandardDerivatives
    """
    #  bool QSGCurveFillNode::useStandardDerivatives() const
    return self.uglySide.call(
        'ritual_ZNK16QSGCurveFillNode22useStandardDerivativesEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_uncookedVertexes.SET
  def _setM_uncookedVertexes(self, value: QList[CurveNodeVertex]) -> None:
    """
    Writes Qt's data member 'QList<QSGCurveFillNode::CurveNodeVertex>
    QSGCurveFillNode::m_uncookedVertexes'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QSGCurveFillNode.CurveNodeVertex](value)
    if not isinstance(value, QList[QSGCurveFillNode.CurveNodeVertex]):
      raise TypeException(
          'm_uncookedVertexes', value, QList[QSGCurveFillNode.CurveNodeVertex])
    #  writes the data member QList<CurveNodeVertex>
    #      QSGCurveFillNode::m_uncookedVertexes
    self.uglySide.call(
        'ritual_set_16QSGCurveFillNode18m_uncookedVertexes',
        self._valueOf(value),
    )

  @m_uncookedIndexes.SET
  def _setM_uncookedIndexes(self, value: QList['quint32']) -> None:
    """
    Writes Qt's data member 'QList<quint32>
    QSGCurveFillNode::m_uncookedIndexes'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['quint32'](value)
    if not isinstance(value, QList['quint32']):
      raise TypeException('m_uncookedIndexes', value, QList['quint32'])
    #  writes the data member QList<quint32>
    #      QSGCurveFillNode::m_uncookedIndexes
    self.uglySide.call(
        'ritual_set_16QSGCurveFillNode17m_uncookedIndexes',
        self._valueOf(value),
    )

  @m_fillGradient.SET
  def _setM_fillGradient(self, value: QSGGradientCache.GradientDesc) -> None:
    """
    Writes Qt's data member 'QSGGradientCache::GradientDesc
    QSGCurveFillNode::m_fillGradient'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSGGradientCache.GradientDesc):
      raise TypeException(
          'm_fillGradient', value, QSGGradientCache.GradientDesc)
    #  writes the data member QSGGradientCache::GradientDesc
    #      QSGCurveFillNode::m_fillGradient
    self.uglySide.call(
        'ritual_set_16QSGCurveFillNode14m_fillGradient',
        self._valueOf(value),
    )

  @m_textureProvider.SET
  def _setM_textureProvider(self, value: QSGTextureProvider) -> None:
    """
    Writes Qt's data member 'QSGTextureProvider *
    QSGCurveFillNode::m_textureProvider'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSGTextureProvider
    if not isinstance(value, (QSGTextureProvider, NoneType)):
      raise TypeException(
          'm_textureProvider', value, QSGTextureProvider, NoneType)
    #  writes the data member QSGTextureProvider *
    #      QSGCurveFillNode::m_textureProvider
    self.uglySide.call(
        'ritual_set_16QSGCurveFillNode17m_textureProvider',
        self._addressOf(value),
    )

  @m_boundsSize.SET
  def _setM_boundsSize(self, value: QVector2D) -> None:
    """
    Writes Qt's data member 'QVector2D QSGCurveFillNode::m_boundsSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector2D
    if not isinstance(value, QVector2D):
      raise TypeException('m_boundsSize', value, QVector2D)
    #  writes the data member QVector2D QSGCurveFillNode::m_boundsSize
    self.uglySide.call(
        'ritual_set_16QSGCurveFillNode12m_boundsSize', self._valueOf(value),
    )

  @m_fillTransform.SET
  def _setM_fillTransform(self, value: QSGTransform) -> None:
    """
    Writes Qt's data member 'QSGTransform QSGCurveFillNode::m_fillTransform'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSGTransform
    if not isinstance(value, QSGTransform):
      raise TypeException('m_fillTransform', value, QSGTransform)
    #  writes the data member QSGTransform QSGCurveFillNode::m_fillTransform
    self.uglySide.call(
        'ritual_set_16QSGCurveFillNode15m_fillTransform',
        self._valueOf(value),
    )

  @m_color.SET
  def _setM_color(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QSGCurveFillNode::m_color'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_color', value, QColor)
    #  writes the data member QColor QSGCurveFillNode::m_color
    self.uglySide.call(
        'ritual_set_16QSGCurveFillNode7m_color', self._valueOf(value),
    )

  @m_gradientType.SET
  def _setM_gradientType(self, value: QGradient.Type) -> None:
    """
    Writes Qt's data member 'QGradient::Type
    QSGCurveFillNode::m_gradientType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QGradient.Type):
      raise TypeException('m_gradientType', value, QGradient.Type)
    #  writes the data member QGradient::Type
    #      QSGCurveFillNode::m_gradientType
    self.uglySide.call(
        'ritual_set_16QSGCurveFillNode14m_gradientType', value.value,
    )

  @m_debug.SET
  def _setM_debug(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSGCurveFillNode::m_debug'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_debug', value, int, float)
    #  writes the data member float QSGCurveFillNode::m_debug
    self.uglySide.call('ritual_set_16QSGCurveFillNode7m_debug', value)

  @m_useStandardDerivatives.SET
  def _setM_useStandardDerivatives(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSGCurveFillNode::m_useStandardDerivatives'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_useStandardDerivatives', value, bool)
    #  writes the data member bool QSGCurveFillNode::m_useStandardDerivatives
    self.uglySide.call(
        'ritual_set_16QSGCurveFillNode24m_useStandardDerivatives', value,
    )

  @overload(QColor)
  def setColor(self, col: QColor) -> None:
    """
    Calls Qt's 'void QSGCurveFillNode::setColor(QColor col)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgcurvefillnode.html#setColor

    Parameters
    ----------

    col : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QSGCurveFillNode::setColor(QColor col)
    ritual = 'ritual_ZN16QSGCurveFillNode8setColorE6QColor'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QSGCurveFillNode8setColorE6QColor'
    self.uglySide.call(ritual, self._valueOf(col))

  @overload(QSGTextureProvider)
  @overload(NoneType)
  def setFillTextureProvider(
      self,
      provider: Optional[QSGTextureProvider],
  ) -> None:
    """
    Calls Qt's 'void
    QSGCurveFillNode::setFillTextureProvider(QSGTextureProvider *provider)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgcurvefillnode.html#setFillTextureProvider

    Parameters
    ----------

    provider : Optional[QSGTextureProvider]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGCurveFillNode::setFillTextureProvider(QSGTextureProvider
    #      *provider)
    self.uglySide.call(
        'ritual_ZN16QSGCurveFillNode22setFillTextureProviderEP18QSGTextureP'
        'rovider',
        self._addressOf(provider),
    )

  @overload(QSGGradientCache.GradientDesc)
  def setFillGradient(
      self,
      fillGradient: QSGGradientCache.GradientDesc,
  ) -> None:
    """
    Calls Qt's 'void QSGCurveFillNode::setFillGradient(const
    QSGGradientCache::GradientDesc &fillGradient)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgcurvefillnode.html#setFillGradient

    Parameters
    ----------

    fillGradient : QSGGradientCache.GradientDesc
      Passed on as a value: Qt reads the C++ QSGGradientCache::GradientDesc,
      which stays Python's own.
    """
    #  void QSGCurveFillNode::setFillGradient(const
    #      QSGGradientCache::GradientDesc &fillGradient)
    self.uglySide.call(
        'ritual_ZN16QSGCurveFillNode15setFillGradientERKN16QSGGradientCache'
        '12GradientDescE',
        self._valueOf(fillGradient),
    )

  @overload(QGradient.Type)
  def setGradientType(self, type: QGradient.Type) -> None:
    """
    Calls Qt's 'void QSGCurveFillNode::setGradientType(QGradient::Type
    type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgcurvefillnode.html#setGradientType

    Parameters
    ----------

    type : QGradient.Type
      Passed on as its number.
    """
    #  void QSGCurveFillNode::setGradientType(QGradient::Type type)
    self.uglySide.call(
        'ritual_ZN16QSGCurveFillNode15setGradientTypeEN9QGradient4TypeE',
        type.value,
    )

  @overload(QSGTransform)
  def setFillTransform(self, transform: QSGTransform) -> None:
    """
    Calls Qt's 'void QSGCurveFillNode::setFillTransform(const QSGTransform
    &transform)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgcurvefillnode.html#setFillTransform

    Parameters
    ----------

    transform : QSGTransform
      Passed on as a value: Qt reads the C++ QSGTransform, which stays
      Python's own.
    """
    #  void QSGCurveFillNode::setFillTransform(const QSGTransform &transform)
    self.uglySide.call(
        'ritual_ZN16QSGCurveFillNode16setFillTransformERK12QSGTransform',
        self._valueOf(transform),
    )

  @overload(float)
  def setDebug(self, newDebug: float) -> None:
    """
    Calls Qt's 'void QSGCurveFillNode::setDebug(float newDebug)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgcurvefillnode.html#setDebug

    Parameters
    ----------

    newDebug : float
      Passed on as it is.
    """
    #  void QSGCurveFillNode::setDebug(float newDebug)
    self.uglySide.call('ritual_ZN16QSGCurveFillNode8setDebugEf', newDebug)

  @overload(QVector2D)
  def setBoundsSize(self, boundsSize: QVector2D) -> None:
    """
    Calls Qt's 'void QSGCurveFillNode::setBoundsSize(const QVector2D
    &boundsSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgcurvefillnode.html#setBoundsSize

    Parameters
    ----------

    boundsSize : QVector2D
      Passed on as a value: Qt reads the C++ QVector2D, which stays Python's
      own.
    """
    #  void QSGCurveFillNode::setBoundsSize(const QVector2D &boundsSize)
    self.uglySide.call(
        'ritual_ZN16QSGCurveFillNode13setBoundsSizeERK9QVector2D',
        self._valueOf(boundsSize),
    )

  @overload(bool)
  def setUseStandardDerivatives(self, useStandardDerivatives: bool) -> None:
    """
    Calls Qt's 'void QSGCurveFillNode::setUseStandardDerivatives(bool
    useStandardDerivatives)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgcurvefillnode.html#setUseStandardDerivatives

    Parameters
    ----------

    useStandardDerivatives : bool
      Passed on as it is.
    """
    #  void QSGCurveFillNode::setUseStandardDerivatives(bool
    #      useStandardDerivatives)
    ritual = 'ritual_ZN16QSGCurveFillNode25setUseStandardDerivativesEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QSGCurveFillNode25setUseStandardDerivativesEb'
    self.uglySide.call(ritual, useStandardDerivatives)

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
    Notes what was given, for Qt's 'QSGCurveFillNode::QSGCurveFillNode()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgcurvefillnode.html#QSGCurveFillNode
    """
    #  QSGCurveFillNode::QSGCurveFillNode()
    self._noteCreation(QSGCurveFillNode, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QSGCurveFillNodeC1Ev',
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
      QVector2D, QVector2D, QVector2D, QVector3D, QVector3D, QVector3D,
      QVector2D, QVector2D, QVector2D, QVector2D, QVector2D,
  )
  def appendTriangle(
      self,
      v1: QVector2D,
      v2: QVector2D,
      v3: QVector2D,
      uv1: QVector3D,
      uv2: QVector3D,
      uv3: QVector3D,
      n1: QVector2D,
      n2: QVector2D,
      n3: QVector2D,
      duvdx: QVector2D,
      duvdy: QVector2D,
  ) -> None:
    """
    Calls Qt's 'void QSGCurveFillNode::appendTriangle(const QVector2D &v1,
    const QVector2D &v2, const QVector2D &v3, const QVector3D &uv1, const
    QVector3D &uv2, const QVector3D &uv3, const QVector2D &n1, const
    QVector2D &n2, const QVector2D &n3, const QVector2D &duvdx, const
    QVector2D &duvdy)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgcurvefillnode.html#appendTriangle

    Parameters
    ----------

    v1 : QVector2D
      Passed on as a value: Qt reads the C++ QVector2D, which stays Python's
      own.

    v2 : QVector2D
      Passed on as a value: Qt reads the C++ QVector2D, which stays Python's
      own.

    v3 : QVector2D
      Passed on as a value: Qt reads the C++ QVector2D, which stays Python's
      own.

    uv1 : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    uv2 : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    uv3 : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    n1 : QVector2D
      Passed on as a value: Qt reads the C++ QVector2D, which stays Python's
      own.

    n2 : QVector2D
      Passed on as a value: Qt reads the C++ QVector2D, which stays Python's
      own.

    n3 : QVector2D
      Passed on as a value: Qt reads the C++ QVector2D, which stays Python's
      own.

    duvdx : QVector2D
      Passed on as a value: Qt reads the C++ QVector2D, which stays Python's
      own.

    duvdy : QVector2D
      Passed on as a value: Qt reads the C++ QVector2D, which stays Python's
      own.
    """
    #  void QSGCurveFillNode::appendTriangle(const QVector2D &v1, const
    #      QVector2D &v2, const QVector2D &v3, const QVector3D &uv1, const
    #      QVector3D &uv2, const QVector3D &uv3, const QVector2D &n1, const
    #      QVector2D &n2, const QVector2D &n3, const QVector2D &duvdx, const
    #      QVector2D &duvdy)
    self.uglySide.call(
        'ritual_ZN16QSGCurveFillNode14appendTriangleERK9QVector2DS2_S2_RK9Q'
        'Vector3DS5_S5_S2_S2_S2_S2_S2_',
        self._valueOf(v1), self._valueOf(v2), self._valueOf(v3),
        self._valueOf(uv1), self._valueOf(uv2), self._valueOf(uv3),
        self._valueOf(n1), self._valueOf(n2), self._valueOf(n3),
        self._valueOf(duvdx), self._valueOf(duvdy),
    )

  def cookGeometry(self) -> None:
    """
    Calls Qt's 'void QSGCurveFillNode::cookGeometry()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgcurvefillnode.html#cookGeometry
    """
    #  void QSGCurveFillNode::cookGeometry()
    ritual = 'ritual_ZN16QSGCurveFillNode12cookGeometryEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QSGCurveFillNode12cookGeometryEv'
    self.uglySide.call(ritual)

  @overload(int)
  def reserve(self, size: int) -> None:
    """
    Calls Qt's 'void QSGCurveFillNode::reserve(qsizetype size)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgcurvefillnode.html#reserve

    Parameters
    ----------

    size : int
      Passed on as it is.
    """
    #  void QSGCurveFillNode::reserve(qsizetype size)
    self.uglySide.call('ritual_ZN16QSGCurveFillNode7reserveEx', size)

  def preprocess(self) -> None:
    """
    Calls Qt's 'void QSGCurveFillNode::preprocess()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgcurvefillnode.html#preprocess
    """
    #  void QSGCurveFillNode::preprocess()
    ritual = 'ritual_ZN16QSGCurveFillNode10preprocessEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QSGCurveFillNode10preprocessEv'
    self.uglySide.call(ritual)

  def handleTextureChanged(self) -> None:
    """
    Calls Qt's 'void QSGCurveFillNode::handleTextureChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgcurvefillnode.html#handleTextureChanged
    """
    #  void QSGCurveFillNode::handleTextureChanged()
    self.uglySide.call('ritual_ZN16QSGCurveFillNode20handleTextureChangedEv')

  def handleTextureProviderDestroyed(self) -> None:
    """
    Calls Qt's 'void QSGCurveFillNode::handleTextureProviderDestroyed()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgcurvefillnode.html
    """
    #  void QSGCurveFillNode::handleTextureProviderDestroyed()
    self.uglySide.call(
        'ritual_ZN16QSGCurveFillNode30handleTextureProviderDestroyedEv',
    )

  def updateMaterial(self) -> None:
    """
    Calls Qt's 'void QSGCurveFillNode::updateMaterial()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgcurvefillnode.html#updateMaterial
    """
    #  void QSGCurveFillNode::updateMaterial()
    self.uglySide.call('ritual_ZN16QSGCurveFillNode14updateMaterialEv')
