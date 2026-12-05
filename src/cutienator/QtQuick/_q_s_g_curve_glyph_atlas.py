"""
QSGCurveGlyphAtlas binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgcurveglyphatlas_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSGCurveGlyphAtlas to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPointF
  from ..QtGui import QRawFont
  from . import QSGCurveFillNode
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPointF = WAIT['QPointF']
  QRawFont = WAIT['QRawFont']
  QSGCurveFillNode = WAIT['QSGCurveFillNode']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGCurveGlyphAtlas(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSGCurveGlyphAtlas: a plain Python object standing in
  front of one C++ QSGCurveGlyphAtlas.

  C++ hands a QSGCurveGlyphAtlas around as a copy, so every C++
  QSGCurveGlyphAtlas behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSGCurveGlyphAtlas that has a ritual and that Python
  can call so far, 4 names in all: 'populate', 'addGlyph', 'addStroke',
  'fontSize'. It can be made from Python, in 2 ways; see '__init__'. The data
  members of Qt's QSGCurveGlyphAtlas that Python can read are attributes, 1
  in all: 'm_font'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGCurveGlyphAtlas::~QSGCurveGlyphAtlas()': the destructor: Python
    removes its C++ QSGCurveGlyphAtlas by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSGCurveGlyphAtlas is created at the first use, not by
    'QSGCurveGlyphAtlas(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSGCurveGlyphAtlas back gives a copy the ritual made
    for Python, in a new cute QSGCurveGlyphAtlas.
  """

  #  The classes Qt writes inside QSGCurveGlyphAtlas, each a class in here as
  #  in C++.

  class Glyph(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGCurveGlyphAtlas::Glyph: a plain Python object
    standing in front of one C++ QSGCurveGlyphAtlas::Glyph.

    C++ hands a QSGCurveGlyphAtlas::Glyph around as a copy, so every C++
    QSGCurveGlyphAtlas::Glyph behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QSGCurveGlyphAtlas::Glyph yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QSGCurveGlyphAtlas::Glyph that Python can read are attributes, 9 in all:
    'vertices', 'uvs', 'normals', 'duvdx', 'duvdy', 'strokeVertices',
    'strokeUvs', 'strokeNormals', 'strokeElementIsLine'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSGCurveGlyphAtlas::Glyph::~Glyph()': the destructor: Python
      removes its C++ QSGCurveGlyphAtlas::Glyph by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QSGCurveGlyphAtlas::Glyph is created at the first use, not by
      'QSGCurveGlyphAtlas::Glyph(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGCurveGlyphAtlas::Glyph back gives a copy the
      ritual made for Python, in a new cute QSGCurveGlyphAtlas::Glyph.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSGCurveGlyphAtlas::Glyph'

    #  Qt's '~QSGCurveGlyphAtlas::Glyph()'. Naming it makes this a value
    #  class: Python owns every C++ QSGCurveGlyphAtlas::Glyph behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN18QSGCurveGlyphAtlas5GlyphD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSGCurveGlyphAtlas::Glyph, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    vertices = Field()
    uvs = Field()
    normals = Field()
    duvdx = Field()
    duvdy = Field()
    strokeVertices = Field()
    strokeUvs = Field()
    strokeNormals = Field()
    strokeElementIsLine = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @vertices.GET
    def _getVertices(self) -> QList[QVector2D]:
      """
      Reads Qt's data member 'QList<QVector2D>
      QSGCurveGlyphAtlas::Glyph::vertices' in place: what it gives stands for
      the member itself, and a change made through it changes this
      QSGCurveGlyphAtlas::Glyph. It keeps this object alive while it is held.
      """
      #  reads the data member QList<QVector2D>
      #      QSGCurveGlyphAtlas::Glyph::vertices
      address = self.uglySide.call(
          'ritual_get_18QSGCurveGlyphAtlas5Glyph8vertices',
      )
      from ..QtGui import QVector2D
      return QList[QVector2D]._cuteInside(address, self)

    @uvs.GET
    def _getUvs(self) -> QList[QVector3D]:
      """
      Reads Qt's data member 'QList<QVector3D>
      QSGCurveGlyphAtlas::Glyph::uvs' in place: what it gives stands for the
      member itself, and a change made through it changes this
      QSGCurveGlyphAtlas::Glyph. It keeps this object alive while it is held.
      """
      #  reads the data member QList<QVector3D>
      #      QSGCurveGlyphAtlas::Glyph::uvs
      address = self.uglySide.call(
          'ritual_get_18QSGCurveGlyphAtlas5Glyph3uvs',
      )
      from ..QtGui import QVector3D
      return QList[QVector3D]._cuteInside(address, self)

    @normals.GET
    def _getNormals(self) -> QList[QVector2D]:
      """
      Reads Qt's data member 'QList<QVector2D>
      QSGCurveGlyphAtlas::Glyph::normals' in place: what it gives stands for
      the member itself, and a change made through it changes this
      QSGCurveGlyphAtlas::Glyph. It keeps this object alive while it is held.
      """
      #  reads the data member QList<QVector2D>
      #      QSGCurveGlyphAtlas::Glyph::normals
      address = self.uglySide.call(
          'ritual_get_18QSGCurveGlyphAtlas5Glyph7normals',
      )
      from ..QtGui import QVector2D
      return QList[QVector2D]._cuteInside(address, self)

    @duvdx.GET
    def _getDuvdx(self) -> QList[QVector2D]:
      """
      Reads Qt's data member 'QList<QVector2D>
      QSGCurveGlyphAtlas::Glyph::duvdx' in place: what it gives stands for
      the member itself, and a change made through it changes this
      QSGCurveGlyphAtlas::Glyph. It keeps this object alive while it is held.
      """
      #  reads the data member QList<QVector2D>
      #      QSGCurveGlyphAtlas::Glyph::duvdx
      address = self.uglySide.call(
          'ritual_get_18QSGCurveGlyphAtlas5Glyph5duvdx',
      )
      from ..QtGui import QVector2D
      return QList[QVector2D]._cuteInside(address, self)

    @duvdy.GET
    def _getDuvdy(self) -> QList[QVector2D]:
      """
      Reads Qt's data member 'QList<QVector2D>
      QSGCurveGlyphAtlas::Glyph::duvdy' in place: what it gives stands for
      the member itself, and a change made through it changes this
      QSGCurveGlyphAtlas::Glyph. It keeps this object alive while it is held.
      """
      #  reads the data member QList<QVector2D>
      #      QSGCurveGlyphAtlas::Glyph::duvdy
      address = self.uglySide.call(
          'ritual_get_18QSGCurveGlyphAtlas5Glyph5duvdy',
      )
      from ..QtGui import QVector2D
      return QList[QVector2D]._cuteInside(address, self)

    @strokeVertices.GET
    def _getStrokeVertices(self) -> QList[QVector2D]:
      """
      Reads Qt's data member 'QList<QVector2D>
      QSGCurveGlyphAtlas::Glyph::strokeVertices' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QSGCurveGlyphAtlas::Glyph. It keeps this object alive while it is held.
      """
      #  reads the data member QList<QVector2D>
      #      QSGCurveGlyphAtlas::Glyph::strokeVertices
      address = self.uglySide.call(
          'ritual_get_18QSGCurveGlyphAtlas5Glyph14strokeVertices',
      )
      from ..QtGui import QVector2D
      return QList[QVector2D]._cuteInside(address, self)

    @strokeUvs.GET
    def _getStrokeUvs(self) -> QList[QVector2D]:
      """
      Reads Qt's data member 'QList<QVector2D>
      QSGCurveGlyphAtlas::Glyph::strokeUvs' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QSGCurveGlyphAtlas::Glyph. It keeps this object alive while it is held.
      """
      #  reads the data member QList<QVector2D>
      #      QSGCurveGlyphAtlas::Glyph::strokeUvs
      address = self.uglySide.call(
          'ritual_get_18QSGCurveGlyphAtlas5Glyph9strokeUvs',
      )
      from ..QtGui import QVector2D
      return QList[QVector2D]._cuteInside(address, self)

    @strokeNormals.GET
    def _getStrokeNormals(self) -> QList[QVector2D]:
      """
      Reads Qt's data member 'QList<QVector2D>
      QSGCurveGlyphAtlas::Glyph::strokeNormals' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QSGCurveGlyphAtlas::Glyph. It keeps this object alive while it is held.
      """
      #  reads the data member QList<QVector2D>
      #      QSGCurveGlyphAtlas::Glyph::strokeNormals
      address = self.uglySide.call(
          'ritual_get_18QSGCurveGlyphAtlas5Glyph13strokeNormals',
      )
      from ..QtGui import QVector2D
      return QList[QVector2D]._cuteInside(address, self)

    @strokeElementIsLine.GET
    def _getStrokeElementIsLine(self) -> QList['bool']:
      """
      Reads Qt's data member 'QList<bool>
      QSGCurveGlyphAtlas::Glyph::strokeElementIsLine' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QSGCurveGlyphAtlas::Glyph. It keeps this object alive while it is held.
      """
      #  reads the data member QList<bool>
      #      QSGCurveGlyphAtlas::Glyph::strokeElementIsLine
      address = self.uglySide.call(
          'ritual_get_18QSGCurveGlyphAtlas5Glyph19strokeElementIsLine',
      )
      return QList['bool']._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @vertices.SET
    def _setVertices(self, value: QList[QVector2D]) -> None:
      """
      Writes Qt's data member 'QList<QVector2D>
      QSGCurveGlyphAtlas::Glyph::vertices'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector2D
      if isinstance(value, (list, tuple)):
        value = QList[QVector2D](value)
      if not isinstance(value, QList[QVector2D]):
        raise TypeException('vertices', value, QList[QVector2D])
      #  writes the data member QList<QVector2D>
      #      QSGCurveGlyphAtlas::Glyph::vertices
      self.uglySide.call(
          'ritual_set_18QSGCurveGlyphAtlas5Glyph8vertices',
          self._valueOf(value),
      )

    @uvs.SET
    def _setUvs(self, value: QList[QVector3D]) -> None:
      """
      Writes Qt's data member 'QList<QVector3D>
      QSGCurveGlyphAtlas::Glyph::uvs'. Anything but what the member holds is
      refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if isinstance(value, (list, tuple)):
        value = QList[QVector3D](value)
      if not isinstance(value, QList[QVector3D]):
        raise TypeException('uvs', value, QList[QVector3D])
      #  writes the data member QList<QVector3D>
      #      QSGCurveGlyphAtlas::Glyph::uvs
      self.uglySide.call(
          'ritual_set_18QSGCurveGlyphAtlas5Glyph3uvs', self._valueOf(value),
      )

    @normals.SET
    def _setNormals(self, value: QList[QVector2D]) -> None:
      """
      Writes Qt's data member 'QList<QVector2D>
      QSGCurveGlyphAtlas::Glyph::normals'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      from ..QtGui import QVector2D
      if isinstance(value, (list, tuple)):
        value = QList[QVector2D](value)
      if not isinstance(value, QList[QVector2D]):
        raise TypeException('normals', value, QList[QVector2D])
      #  writes the data member QList<QVector2D>
      #      QSGCurveGlyphAtlas::Glyph::normals
      self.uglySide.call(
          'ritual_set_18QSGCurveGlyphAtlas5Glyph7normals',
          self._valueOf(value),
      )

    @duvdx.SET
    def _setDuvdx(self, value: QList[QVector2D]) -> None:
      """
      Writes Qt's data member 'QList<QVector2D>
      QSGCurveGlyphAtlas::Glyph::duvdx'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      from ..QtGui import QVector2D
      if isinstance(value, (list, tuple)):
        value = QList[QVector2D](value)
      if not isinstance(value, QList[QVector2D]):
        raise TypeException('duvdx', value, QList[QVector2D])
      #  writes the data member QList<QVector2D>
      #      QSGCurveGlyphAtlas::Glyph::duvdx
      self.uglySide.call(
          'ritual_set_18QSGCurveGlyphAtlas5Glyph5duvdx',
          self._valueOf(value),
      )

    @duvdy.SET
    def _setDuvdy(self, value: QList[QVector2D]) -> None:
      """
      Writes Qt's data member 'QList<QVector2D>
      QSGCurveGlyphAtlas::Glyph::duvdy'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      from ..QtGui import QVector2D
      if isinstance(value, (list, tuple)):
        value = QList[QVector2D](value)
      if not isinstance(value, QList[QVector2D]):
        raise TypeException('duvdy', value, QList[QVector2D])
      #  writes the data member QList<QVector2D>
      #      QSGCurveGlyphAtlas::Glyph::duvdy
      self.uglySide.call(
          'ritual_set_18QSGCurveGlyphAtlas5Glyph5duvdy',
          self._valueOf(value),
      )

    @strokeVertices.SET
    def _setStrokeVertices(self, value: QList[QVector2D]) -> None:
      """
      Writes Qt's data member 'QList<QVector2D>
      QSGCurveGlyphAtlas::Glyph::strokeVertices'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector2D
      if isinstance(value, (list, tuple)):
        value = QList[QVector2D](value)
      if not isinstance(value, QList[QVector2D]):
        raise TypeException('strokeVertices', value, QList[QVector2D])
      #  writes the data member QList<QVector2D>
      #      QSGCurveGlyphAtlas::Glyph::strokeVertices
      self.uglySide.call(
          'ritual_set_18QSGCurveGlyphAtlas5Glyph14strokeVertices',
          self._valueOf(value),
      )

    @strokeUvs.SET
    def _setStrokeUvs(self, value: QList[QVector2D]) -> None:
      """
      Writes Qt's data member 'QList<QVector2D>
      QSGCurveGlyphAtlas::Glyph::strokeUvs'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector2D
      if isinstance(value, (list, tuple)):
        value = QList[QVector2D](value)
      if not isinstance(value, QList[QVector2D]):
        raise TypeException('strokeUvs', value, QList[QVector2D])
      #  writes the data member QList<QVector2D>
      #      QSGCurveGlyphAtlas::Glyph::strokeUvs
      self.uglySide.call(
          'ritual_set_18QSGCurveGlyphAtlas5Glyph9strokeUvs',
          self._valueOf(value),
      )

    @strokeNormals.SET
    def _setStrokeNormals(self, value: QList[QVector2D]) -> None:
      """
      Writes Qt's data member 'QList<QVector2D>
      QSGCurveGlyphAtlas::Glyph::strokeNormals'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector2D
      if isinstance(value, (list, tuple)):
        value = QList[QVector2D](value)
      if not isinstance(value, QList[QVector2D]):
        raise TypeException('strokeNormals', value, QList[QVector2D])
      #  writes the data member QList<QVector2D>
      #      QSGCurveGlyphAtlas::Glyph::strokeNormals
      self.uglySide.call(
          'ritual_set_18QSGCurveGlyphAtlas5Glyph13strokeNormals',
          self._valueOf(value),
      )

    @strokeElementIsLine.SET
    def _setStrokeElementIsLine(self, value: QList['bool']) -> None:
      """
      Writes Qt's data member 'QList<bool>
      QSGCurveGlyphAtlas::Glyph::strokeElementIsLine'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList['bool'](value)
      if not isinstance(value, QList['bool']):
        raise TypeException('strokeElementIsLine', value, QList['bool'])
      #  writes the data member QList<bool>
      #      QSGCurveGlyphAtlas::Glyph::strokeElementIsLine
      self.uglySide.call(
          'ritual_set_18QSGCurveGlyphAtlas5Glyph19strokeElementIsLine',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Glyph:
      """
      Gives a new QSGCurveGlyphAtlas::Glyph made by Qt's copy constructor: a
      C++ QSGCurveGlyphAtlas::Glyph of its own, which Python owns, holding
      what this one holds.
      """
      return QSGCurveGlyphAtlas.Glyph(self)

    def __deepcopy__(self, memo: dict) -> Glyph:
      """As '__copy__': C++ copies a QSGCurveGlyphAtlas::Glyph whole."""
      return QSGCurveGlyphAtlas.Glyph(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QSGCurveGlyphAtlas::Glyph::Glyph()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgcurveglyphatlas-glyph.html#Glyph
      """
      #  QSGCurveGlyphAtlas::Glyph::Glyph()
      self._noteCreation(QSGCurveGlyphAtlas.Glyph, lambda: Rituals.callFrom(
          'QtQuick', 'ritual_ZN18QSGCurveGlyphAtlas5GlyphC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QSGCurveGlyphAtlas.Glyph) -> None:
      """
      Notes what was given, for Qt's 'QSGCurveGlyphAtlas::Glyph::Glyph(const
      QSGCurveGlyphAtlas::Glyph &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgcurveglyphatlas-glyph.html#Glyph

      Parameters
      ----------

      other : QSGCurveGlyphAtlas.Glyph
        Passed on as a value: Qt reads the C++ QSGCurveGlyphAtlas::Glyph,
        which stays Python's own.
      """
      #  QSGCurveGlyphAtlas::Glyph::Glyph(const QSGCurveGlyphAtlas::Glyph
      #      &other)
      self._noteCreation(QSGCurveGlyphAtlas.Glyph, lambda: Rituals.callFrom(
          'QtQuick', 'ritual_ZN18QSGCurveGlyphAtlas5GlyphC1ERKS0_',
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
  __qt_class__ = 'QSGCurveGlyphAtlas'

  #  What C++ makes a QSGCurveGlyphAtlas of, unasked, where a
  #  QSGCurveGlyphAtlas is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QSGCurveGlyphAtlas is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QRawFont',)

  #  Qt's '~QSGCurveGlyphAtlas()'. Naming it makes this a value class: Python
  #  owns every C++ QSGCurveGlyphAtlas behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QSGCurveGlyphAtlasD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGCurveGlyphAtlas, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_font = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_font.GET
  def _getM_font(self) -> QRawFont:
    """
    Reads Qt's data member 'QRawFont QSGCurveGlyphAtlas::m_font' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSGCurveGlyphAtlas. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRawFont QSGCurveGlyphAtlas::m_font
    address = self.uglySide.call('ritual_get_18QSGCurveGlyphAtlas6m_font')
    from ..QtGui import QRawFont
    return QRawFont._cuteInside(address, self)

  def fontSize(self) -> float:
    """
    Calls Qt's 'qreal QSGCurveGlyphAtlas::fontSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgcurveglyphatlas.html#fontSize
    """
    #  qreal QSGCurveGlyphAtlas::fontSize() const
    return self.uglySide.call('ritual_ZNK18QSGCurveGlyphAtlas8fontSizeEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_font.SET
  def _setM_font(self, value: QRawFont) -> None:
    """
    Writes Qt's data member 'QRawFont QSGCurveGlyphAtlas::m_font'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRawFont
    if not isinstance(value, QRawFont):
      raise TypeException('m_font', value, QRawFont)
    #  writes the data member QRawFont QSGCurveGlyphAtlas::m_font
    self.uglySide.call(
        'ritual_set_18QSGCurveGlyphAtlas6m_font', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSGCurveGlyphAtlas:
    """
    Gives a new QSGCurveGlyphAtlas made by Qt's copy constructor: a C++
    QSGCurveGlyphAtlas of its own, which Python owns, holding what this one
    holds.
    """
    return QSGCurveGlyphAtlas(self)

  def __deepcopy__(self, memo: dict) -> QSGCurveGlyphAtlas:
    """As '__copy__': C++ copies a QSGCurveGlyphAtlas whole."""
    return QSGCurveGlyphAtlas(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QRawFont)
  def __init__(self, font: QRawFont) -> None:
    """
    Notes what was given, for Qt's
    'QSGCurveGlyphAtlas::QSGCurveGlyphAtlas(const QRawFont &font)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgcurveglyphatlas.html#QSGCurveGlyphAtlas

    Parameters
    ----------

    font : QRawFont
      Passed on as a value: Qt reads the C++ QRawFont, which stays Python's
      own.
    """
    #  QSGCurveGlyphAtlas::QSGCurveGlyphAtlas(const QRawFont &font)
    self._noteCreation(QSGCurveGlyphAtlas, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN18QSGCurveGlyphAtlasC1ERK8QRawFont',
        self._valueOf(font),
    ))

  @overload(THIS)
  def __init__(self, other: QSGCurveGlyphAtlas) -> None:
    """
    Notes what was given, for Qt's
    'QSGCurveGlyphAtlas::QSGCurveGlyphAtlas(const QSGCurveGlyphAtlas
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgcurveglyphatlas.html#QSGCurveGlyphAtlas

    Parameters
    ----------

    other : QSGCurveGlyphAtlas
      Passed on as a value: Qt reads the C++ QSGCurveGlyphAtlas, which stays
      Python's own.
    """
    #  QSGCurveGlyphAtlas::QSGCurveGlyphAtlas(const QSGCurveGlyphAtlas
    #      &other)
    self._noteCreation(QSGCurveGlyphAtlas, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN18QSGCurveGlyphAtlasC1ERKS_',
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

  @overload(QList['quint32'])
  def populate(self, glyphs: QList['quint32']) -> None:
    """
    Calls Qt's 'void QSGCurveGlyphAtlas::populate(const QList<glyph_t>
    &glyphs)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgcurveglyphatlas.html#populate

    Parameters
    ----------

    glyphs : QList['quint32']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QSGCurveGlyphAtlas::populate(const QList<glyph_t> &glyphs)
    self.uglySide.call(
        'ritual_ZN18QSGCurveGlyphAtlas8populateERK5QListIjE',
        self._valueOf(glyphs),
    )

  @overload(QSGCurveFillNode, int, QPointF, float)
  @overload(NoneType, int, QPointF, float)
  def addGlyph(
      self,
      node: Optional[QSGCurveFillNode],
      glyph: int,
      position: QPointF,
      pixelSize: float,
  ) -> None:
    """
    Calls Qt's 'void QSGCurveGlyphAtlas::addGlyph(QSGCurveFillNode *node,
    glyph_t glyph, const QPointF &position, qreal pixelSize) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgcurveglyphatlas.html#addGlyph

    Parameters
    ----------

    node : Optional[QSGCurveFillNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    glyph : int
      Passed on as it is.

    position : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    pixelSize : float
      Passed on as it is.
    """
    #  void QSGCurveGlyphAtlas::addGlyph(QSGCurveFillNode *node, glyph_t
    #      glyph, const QPointF &position, qreal pixelSize) const
    self.uglySide.call(
        'ritual_ZNK18QSGCurveGlyphAtlas8addGlyphEP16QSGCurveFillNodejRK7QPo'
        'intFd',
        self._addressOf(node), glyph, self._valueOf(position, 'QPointF'),
        pixelSize,
    )

  @overload(int, int, QPointF)
  @overload(NoneType, int, QPointF)
  def addStroke(
      self,
      node: Optional[int],
      glyph: int,
      position: QPointF,
  ) -> None:
    """
    Calls Qt's 'void QSGCurveGlyphAtlas::addStroke(QSGCurveStrokeNode *node,
    glyph_t glyph, const QPointF &position) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgcurveglyphatlas.html#addStroke

    Parameters
    ----------

    node : Optional[int]
      The address of a 'QSGCurveStrokeNode', which no cute class stands for,
      as a number: an int, passed on as it is. None is passed on as no
      address.

    glyph : int
      Passed on as it is.

    position : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QSGCurveGlyphAtlas::addStroke(QSGCurveStrokeNode *node, glyph_t
    #      glyph, const QPointF &position) const
    self.uglySide.call(
        'ritual_ZNK18QSGCurveGlyphAtlas9addStrokeEP18QSGCurveStrokeNodejRK7'
        'QPointF',
        node, glyph, self._valueOf(position, 'QPointF'),
    )
