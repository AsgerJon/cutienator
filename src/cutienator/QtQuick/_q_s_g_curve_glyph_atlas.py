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
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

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
  can call so far, 3 names in all: 'populate', 'addGlyph', 'fontSize'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QSGCurveGlyphAtlas that Python can read are attributes, 1 in all: 'm_font';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGCurveGlyphAtlas::~QSGCurveGlyphAtlas()': the destructor: Python
    removes its C++ QSGCurveGlyphAtlas by it, and has no other use for it.
  - Qt's 'void QSGCurveGlyphAtlas::addStroke(QSGCurveStrokeNode *node,
    glyph_t glyph, const QPointF &position) const': names
    'QSGCurveStrokeNode', which has no cute class yet.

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
  - Each name of Qt's QSGCurveGlyphAtlas that has no cute function yet,
    'addStroke', holds a function that raises 'NotImplementedError', and its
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
    self._noteCreation(QSGCurveGlyphAtlas, lambda: Rituals.call(
        'ritual_ZN18QSGCurveGlyphAtlasC1ERK8QRawFont', self._valueOf(font),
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
    self._noteCreation(QSGCurveGlyphAtlas, lambda: Rituals.call(
        'ritual_ZN18QSGCurveGlyphAtlasC1ERKS_', self._valueOf(other),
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

  @staticmethod
  def addStroke(*__, **_) -> Never:
    """
    Qt's 'void QSGCurveGlyphAtlas::addStroke(QSGCurveStrokeNode *node,
    glyph_t glyph, const QPointF &position) const': names
    'QSGCurveStrokeNode', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSGCurveGlyphAtlas.addStroke' has no cute function yet. Qt's "
        "'void QSGCurveGlyphAtlas::addStroke(QSGCurveStrokeNode *node, "
        "glyph_t glyph, const QPointF &position) const': names "
        "'QSGCurveStrokeNode', which has no cute class yet.")
