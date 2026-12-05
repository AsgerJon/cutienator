"""
VertexIndexer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/vertexindexer_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means VertexIndexer to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class VertexIndexer(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's VertexIndexer: a plain Python object standing in
  front of one C++ VertexIndexer.

  C++ hands a VertexIndexer around as a copy, so every C++ VertexIndexer
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's VertexIndexer yet. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'bool VertexIndexer::getSimilarVertexIndex_fast(const PackedVertex
    &packed, QMap<PackedVertex, GLuint> &VertexToOutIndex, GLuint &result)':
    names 'QMap<VertexIndexer::PackedVertex, GLuint>', which has no cute
    class yet.
  - Qt's 'VertexIndexer::~VertexIndexer()': the destructor: Python removes
    its C++ VertexIndexer by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ VertexIndexer is created at the first use, not by
    'VertexIndexer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a VertexIndexer back gives a copy the ritual made for
    Python, in a new cute VertexIndexer.
  - Each name of Qt's VertexIndexer that has no cute function yet,
    'getSimilarVertexIndex_fast', 'indexVBO', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside VertexIndexer, each a class in here as in
  #  C++.

  class PackedVertex(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's VertexIndexer::PackedVertex: a plain Python object
    standing in front of one C++ VertexIndexer::PackedVertex.

    C++ hands a VertexIndexer::PackedVertex around as a copy, so every C++
    VertexIndexer::PackedVertex behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's VertexIndexer::PackedVertex that has a ritual and
    that Python can call so far, 1 name in all: '__lt__'. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    VertexIndexer::PackedVertex that Python can read are attributes, 3 in
    all: 'position', 'uv', 'normal'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'VertexIndexer::PackedVertex::~PackedVertex()': the destructor:
      Python removes its C++ VertexIndexer::PackedVertex by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ VertexIndexer::PackedVertex is created at the first use, not by
      'VertexIndexer::PackedVertex(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a VertexIndexer::PackedVertex back gives a copy the
      ritual made for Python, in a new cute VertexIndexer::PackedVertex.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'VertexIndexer::PackedVertex'

    #  Qt's '~VertexIndexer::PackedVertex()'. Naming it makes this a value
    #  class: Python owns every C++ VertexIndexer::PackedVertex behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN13VertexIndexer12PackedVertexD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's VertexIndexer::PackedVertex, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    position = Field()
    uv = Field()
    normal = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @position.GET
    def _getPosition(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D
      VertexIndexer::PackedVertex::position' in place: what it gives stands
      for the member itself, and a change made through it changes this
      VertexIndexer::PackedVertex. It keeps this object alive while it is
      held.
      """
      #  reads the data member QVector3D
      #      VertexIndexer::PackedVertex::position
      address = self.uglySide.call(
          'ritual_get_13VertexIndexer12PackedVertex8position',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteInside(address, self)

    @uv.GET
    def _getUv(self) -> QVector2D:
      """
      Reads Qt's data member 'QVector2D VertexIndexer::PackedVertex::uv' in
      place: what it gives stands for the member itself, and a change made
      through it changes this VertexIndexer::PackedVertex. It keeps this
      object alive while it is held.
      """
      #  reads the data member QVector2D VertexIndexer::PackedVertex::uv
      address = self.uglySide.call(
          'ritual_get_13VertexIndexer12PackedVertex2uv',
      )
      from ..QtGui import QVector2D
      return QVector2D._cuteInside(address, self)

    @normal.GET
    def _getNormal(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D VertexIndexer::PackedVertex::normal'
      in place: what it gives stands for the member itself, and a change made
      through it changes this VertexIndexer::PackedVertex. It keeps this
      object alive while it is held.
      """
      #  reads the data member QVector3D VertexIndexer::PackedVertex::normal
      address = self.uglySide.call(
          'ritual_get_13VertexIndexer12PackedVertex6normal',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @position.SET
    def _setPosition(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D
      VertexIndexer::PackedVertex::position'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('position', value, QVector3D)
      #  writes the data member QVector3D
      #      VertexIndexer::PackedVertex::position
      self.uglySide.call(
          'ritual_set_13VertexIndexer12PackedVertex8position',
          self._valueOf(value),
      )

    @uv.SET
    def _setUv(self, value: QVector2D) -> None:
      """
      Writes Qt's data member 'QVector2D VertexIndexer::PackedVertex::uv'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector2D
      if not isinstance(value, QVector2D):
        raise TypeException('uv', value, QVector2D)
      #  writes the data member QVector2D VertexIndexer::PackedVertex::uv
      self.uglySide.call(
          'ritual_set_13VertexIndexer12PackedVertex2uv',
          self._valueOf(value),
      )

    @normal.SET
    def _setNormal(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D
      VertexIndexer::PackedVertex::normal'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('normal', value, QVector3D)
      #  writes the data member QVector3D VertexIndexer::PackedVertex::normal
      self.uglySide.call(
          'ritual_set_13VertexIndexer12PackedVertex6normal',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> PackedVertex:
      """
      Gives a new VertexIndexer::PackedVertex made by Qt's copy constructor:
      a C++ VertexIndexer::PackedVertex of its own, which Python owns,
      holding what this one holds.
      """
      return VertexIndexer.PackedVertex(self)

    def __deepcopy__(self, memo: dict) -> PackedVertex:
      """As '__copy__': C++ copies a VertexIndexer::PackedVertex whole."""
      return VertexIndexer.PackedVertex(self)

    @overload(THIS)
    def __lt__(self, that: VertexIndexer.PackedVertex) -> bool:
      """
      Calls Qt's 'bool VertexIndexer::PackedVertex::operator<(const
      PackedVertex that) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/vertexindexer-packedvertex.html#operator<

      Parameters
      ----------

      that : VertexIndexer.PackedVertex
        Passed on as a value: Qt reads the C++ VertexIndexer::PackedVertex,
        which stays Python's own.
      """
      #  bool VertexIndexer::PackedVertex::operator<(const PackedVertex that)
      #      const
      return self.uglySide.call(
          'ritual_ZNK13VertexIndexer12PackedVertexltES0_',
          self._valueOf(that),
      )

    @overload.fallback
    def __lt__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'VertexIndexer::PackedVertex::PackedVertex()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/vertexindexer-packedvertex.html#PackedVertex
      """
      #  VertexIndexer::PackedVertex::PackedVertex()
      self._noteCreation(
          VertexIndexer.PackedVertex, lambda: Rituals.callFrom(
              'QtDataVisualization',
              'ritual_ZN13VertexIndexer12PackedVertexC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: VertexIndexer.PackedVertex) -> None:
      """
      Notes what was given, for Qt's
      'VertexIndexer::PackedVertex::PackedVertex(const
      VertexIndexer::PackedVertex &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/vertexindexer-packedvertex.html#PackedVertex

      Parameters
      ----------

      other : VertexIndexer.PackedVertex
        Passed on as a value: Qt reads the C++ VertexIndexer::PackedVertex,
        which stays Python's own.
      """
      #  VertexIndexer::PackedVertex::PackedVertex(const
      #      VertexIndexer::PackedVertex &other)
      self._noteCreation(
          VertexIndexer.PackedVertex, lambda: Rituals.callFrom(
              'QtDataVisualization',
              'ritual_ZN13VertexIndexer12PackedVertexC1ERKS0_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'VertexIndexer'

  #  Qt's '~VertexIndexer()'. Naming it makes this a value class: Python owns
  #  every C++ VertexIndexer behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13VertexIndexerD1Ev'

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

  def __copy__(self) -> VertexIndexer:
    """
    Gives a new VertexIndexer made by Qt's copy constructor: a C++
    VertexIndexer of its own, which Python owns, holding what this one holds.
    """
    return VertexIndexer(self)

  def __deepcopy__(self, memo: dict) -> VertexIndexer:
    """As '__copy__': C++ copies a VertexIndexer whole."""
    return VertexIndexer(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'VertexIndexer::VertexIndexer()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/vertexindexer.html#VertexIndexer
    """
    #  VertexIndexer::VertexIndexer()
    self._noteCreation(VertexIndexer, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN13VertexIndexerC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: VertexIndexer) -> None:
    """
    Notes what was given, for Qt's 'VertexIndexer::VertexIndexer(const
    VertexIndexer &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/vertexindexer.html#VertexIndexer

    Parameters
    ----------

    other : VertexIndexer
      Passed on as a value: Qt reads the C++ VertexIndexer, which stays
      Python's own.
    """
    #  VertexIndexer::VertexIndexer(const VertexIndexer &other)
    self._noteCreation(VertexIndexer, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN13VertexIndexerC1ERKS_',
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

  @staticmethod
  def getSimilarVertexIndex_fast(*__, **_) -> Never:
    """
    Qt's 'bool VertexIndexer::getSimilarVertexIndex_fast(const PackedVertex
    &packed, QMap<PackedVertex, GLuint> &VertexToOutIndex, GLuint &result)':
    names 'QMap<VertexIndexer::PackedVertex, GLuint>', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'VertexIndexer.getSimilarVertexIndex_fast' has no cute function "
        "yet. Qt's 'bool VertexIndexer::getSimilarVertexIndex_fast(const "
        "PackedVertex &packed, QMap<PackedVertex, GLuint> "
        "&VertexToOutIndex, GLuint &result)': names "
        "'QMap<VertexIndexer::PackedVertex, GLuint>', which has no cute "
        "class yet.")

  @staticmethod
  def indexVBO(*__, **_) -> Never:
    """
    Qt's 'void VertexIndexer::indexVBO(const QList<QVector3D> &in_vertices,
    const QList<QVector2D> &in_uvs, const QList<QVector3D> &in_normals,
    QList<GLuint> &out_indices, QList<QVector3D> &out_vertices,
    QList<QVector2D> &out_uvs, QList<QVector3D> &out_normals)': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: use of undeclared identifier 'unique_vertices'.
    """
    raise NotImplementedError(
        "'VertexIndexer.indexVBO' has no cute function yet. Qt's 'void "
        "VertexIndexer::indexVBO(const QList<QVector3D> &in_vertices, const "
        "QList<QVector2D> &in_uvs, const QList<QVector3D> &in_normals, "
        "QList<GLuint> &out_indices, QList<QVector3D> &out_vertices, "
        "QList<QVector2D> &out_uvs, QList<QVector3D> &out_normals)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'unique_vertices'.")
