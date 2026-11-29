"""
QSGCurveGlyphNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgcurveglyphnode_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSGCurveGlyphNode to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QQuickText, QSGGlyphNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPointF
  from ..QtGui import QColor, QGlyphRun
  from . import QSGRenderContext
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QColor = WAIT['QColor']
  QGlyphRun = WAIT['QGlyphRun']
  QPointF = WAIT['QPointF']
  QSGRenderContext = WAIT['QSGRenderContext']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGCurveGlyphNode(QSGGlyphNode):
  """
  The cute side of Qt's QSGCurveGlyphNode: a plain Python object standing in
  front of one C++ QSGCurveGlyphNode.

  It is built on the cute 'QSGGlyphNode', as Qt's QSGCurveGlyphNode is built
  on Qt's QSGGlyphNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGCurveGlyphNode that has a ritual and that Python
  can call so far, 11 names in all: 'setGlyphs', 'update', 'preprocess',
  'setPreferredAntialiasingMode', 'updateGeometry', 'setColor', 'setStyle',
  'setStyleColor', 'baseLine', 'recycle', 'cleanup'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QSGCurveGlyphNode that Python can read are attributes, 11 in all:
  'm_context', 'm_color', 'm_dirtyGeometry', 'm_fontSize', 'm_glyphs',
  'm_style', 'm_styleColor', 'm_baseLine', 'm_position', 'm_glyphNode',
  'm_styleNode'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGCurveGlyphNode::~QSGCurveGlyphNode()': the destructor: Python
    never removes a C++ QSGCurveGlyphNode.

  What to expect
  --------------

  - The C++ QSGCurveGlyphNode is created at the first use, not by
    'QSGCurveGlyphNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGCurveGlyphNode.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGCurveGlyphNode'

  #  What C++ makes a QSGCurveGlyphNode of, unasked, where a
  #  QSGCurveGlyphNode is taken: the one argument of each constructor Qt does
  #  not declare 'explicit'. A call given one of these where a
  #  QSGCurveGlyphNode is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QSGRenderContext',)

  #  A C++ QSGCurveGlyphNode Python makes is of a C++ class of ours, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGCurveGlyphNode'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGCurveGlyphNode, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_context = Field()
  m_color = Field()
  m_dirtyGeometry = Field()
  m_fontSize = Field()
  m_glyphs = Field()
  m_style = Field()
  m_styleColor = Field()
  m_baseLine = Field()
  m_position = Field()
  m_glyphNode = Field()
  m_styleNode = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_context.GET
  def _getM_context(self) -> Optional[QSGRenderContext]:
    """
    Reads Qt's data member 'QSGRenderContext * QSGCurveGlyphNode::m_context'.
    """
    #  reads the data member QSGRenderContext * QSGCurveGlyphNode::m_context
    address = self.uglySide.call('ritual_get_17QSGCurveGlyphNode9m_context')
    from . import QSGRenderContext
    return QSGRenderContext._cuteAt(address)

  @m_color.GET
  def _getM_color(self) -> QColor:
    """
    Reads Qt's data member 'QColor QSGCurveGlyphNode::m_color' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QSGCurveGlyphNode. It keeps this object alive while it is
    held.
    """
    #  reads the data member QColor QSGCurveGlyphNode::m_color
    address = self.uglySide.call('ritual_get_17QSGCurveGlyphNode7m_color')
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_dirtyGeometry.GET
  def _getM_dirtyGeometry(self) -> int:
    """
    Reads Qt's data member 'uint QSGCurveGlyphNode::m_dirtyGeometry'.
    """
    #  reads the data member uint QSGCurveGlyphNode::m_dirtyGeometry
    return self.uglySide.call(
        'ritual_get_17QSGCurveGlyphNode15m_dirtyGeometry',
    )

  @m_fontSize.GET
  def _getM_fontSize(self) -> float:
    """
    Reads Qt's data member 'qreal QSGCurveGlyphNode::m_fontSize'.
    """
    #  reads the data member qreal QSGCurveGlyphNode::m_fontSize
    return self.uglySide.call('ritual_get_17QSGCurveGlyphNode10m_fontSize')

  @m_glyphs.GET
  def _getM_glyphs(self) -> QGlyphRun:
    """
    Reads Qt's data member 'QGlyphRun QSGCurveGlyphNode::m_glyphs' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSGCurveGlyphNode. It keeps this object alive while it is
    held.
    """
    #  reads the data member QGlyphRun QSGCurveGlyphNode::m_glyphs
    address = self.uglySide.call('ritual_get_17QSGCurveGlyphNode8m_glyphs')
    from ..QtGui import QGlyphRun
    return QGlyphRun._cuteInside(address, self)

  @m_style.GET
  def _getM_style(self) -> QQuickText.TextStyle:
    """
    Reads Qt's data member 'QQuickText::TextStyle
    QSGCurveGlyphNode::m_style'.
    """
    #  reads the data member QQuickText::TextStyle QSGCurveGlyphNode::m_style
    return QQuickText.TextStyle(self.uglySide.call(
        'ritual_get_17QSGCurveGlyphNode7m_style',
    ))

  @m_styleColor.GET
  def _getM_styleColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QSGCurveGlyphNode::m_styleColor' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSGCurveGlyphNode. It keeps this object alive while it is
    held.
    """
    #  reads the data member QColor QSGCurveGlyphNode::m_styleColor
    address = self.uglySide.call(
        'ritual_get_17QSGCurveGlyphNode12m_styleColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_baseLine.GET
  def _getM_baseLine(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QSGCurveGlyphNode::m_baseLine' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSGCurveGlyphNode. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPointF QSGCurveGlyphNode::m_baseLine
    address = self.uglySide.call(
        'ritual_get_17QSGCurveGlyphNode10m_baseLine',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_position.GET
  def _getM_position(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QSGCurveGlyphNode::m_position' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSGCurveGlyphNode. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPointF QSGCurveGlyphNode::m_position
    address = self.uglySide.call(
        'ritual_get_17QSGCurveGlyphNode10m_position',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_glyphNode.GET
  def _getM_glyphNode(self) -> Optional[QSGCurveFillNode]:
    """
    Reads Qt's data member 'QSGCurveFillNode *
    QSGCurveGlyphNode::m_glyphNode'.
    """
    #  reads the data member QSGCurveFillNode *
    #      QSGCurveGlyphNode::m_glyphNode
    address = self.uglySide.call(
        'ritual_get_17QSGCurveGlyphNode11m_glyphNode',
    )
    from . import QSGCurveFillNode
    return QSGCurveFillNode._cuteAt(address)

  @m_styleNode.GET
  def _getM_styleNode(self) -> Optional[QSGCurveAbstractNode]:
    """
    Reads Qt's data member 'QSGCurveAbstractNode *
    QSGCurveGlyphNode::m_styleNode'.
    """
    #  reads the data member QSGCurveAbstractNode *
    #      QSGCurveGlyphNode::m_styleNode
    address = self.uglySide.call(
        'ritual_get_17QSGCurveGlyphNode11m_styleNode',
    )
    from . import QSGCurveAbstractNode
    return QSGCurveAbstractNode._cuteAt(address)

  def baseLine(self) -> QPointF:
    """
    Calls Qt's 'QPointF QSGCurveGlyphNode::baseLine() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgcurveglyphnode.html#baseLine

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QSGCurveGlyphNode::baseLine() const
    ritual = 'ritual_ZNK17QSGCurveGlyphNode8baseLineEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK17QSGCurveGlyphNode8baseLineEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_context.SET
  def _setM_context(self, value: QSGRenderContext) -> None:
    """
    Writes Qt's data member 'QSGRenderContext *
    QSGCurveGlyphNode::m_context'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSGRenderContext
    if not isinstance(value, (QSGRenderContext, NoneType)):
      raise TypeException('m_context', value, QSGRenderContext, NoneType)
    #  writes the data member QSGRenderContext * QSGCurveGlyphNode::m_context
    self.uglySide.call(
        'ritual_set_17QSGCurveGlyphNode9m_context', self._addressOf(value),
    )

  @m_color.SET
  def _setM_color(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QSGCurveGlyphNode::m_color'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_color', value, QColor)
    #  writes the data member QColor QSGCurveGlyphNode::m_color
    self.uglySide.call(
        'ritual_set_17QSGCurveGlyphNode7m_color', self._valueOf(value),
    )

  @m_dirtyGeometry.SET
  def _setM_dirtyGeometry(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGCurveGlyphNode::m_dirtyGeometry'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_dirtyGeometry', value, int)
    #  writes the data member uint QSGCurveGlyphNode::m_dirtyGeometry
    self.uglySide.call(
        'ritual_set_17QSGCurveGlyphNode15m_dirtyGeometry', value,
    )

  @m_fontSize.SET
  def _setM_fontSize(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSGCurveGlyphNode::m_fontSize'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_fontSize', value, int, float)
    #  writes the data member qreal QSGCurveGlyphNode::m_fontSize
    self.uglySide.call('ritual_set_17QSGCurveGlyphNode10m_fontSize', value)

  @m_glyphs.SET
  def _setM_glyphs(self, value: QGlyphRun) -> None:
    """
    Writes Qt's data member 'QGlyphRun QSGCurveGlyphNode::m_glyphs'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QGlyphRun
    if not isinstance(value, QGlyphRun):
      raise TypeException('m_glyphs', value, QGlyphRun)
    #  writes the data member QGlyphRun QSGCurveGlyphNode::m_glyphs
    self.uglySide.call(
        'ritual_set_17QSGCurveGlyphNode8m_glyphs', self._valueOf(value),
    )

  @m_style.SET
  def _setM_style(self, value: QQuickText.TextStyle) -> None:
    """
    Writes Qt's data member 'QQuickText::TextStyle
    QSGCurveGlyphNode::m_style'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickText.TextStyle):
      raise TypeException('m_style', value, QQuickText.TextStyle)
    #  writes the data member QQuickText::TextStyle
    #      QSGCurveGlyphNode::m_style
    self.uglySide.call('ritual_set_17QSGCurveGlyphNode7m_style', value.value)

  @m_styleColor.SET
  def _setM_styleColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QSGCurveGlyphNode::m_styleColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_styleColor', value, QColor)
    #  writes the data member QColor QSGCurveGlyphNode::m_styleColor
    self.uglySide.call(
        'ritual_set_17QSGCurveGlyphNode12m_styleColor', self._valueOf(value),
    )

  @m_baseLine.SET
  def _setM_baseLine(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QSGCurveGlyphNode::m_baseLine'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_baseLine', value, QPointF)
    #  writes the data member QPointF QSGCurveGlyphNode::m_baseLine
    self.uglySide.call(
        'ritual_set_17QSGCurveGlyphNode10m_baseLine',
        self._valueOf(value, 'QPointF'),
    )

  @m_position.SET
  def _setM_position(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QSGCurveGlyphNode::m_position'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_position', value, QPointF)
    #  writes the data member QPointF QSGCurveGlyphNode::m_position
    self.uglySide.call(
        'ritual_set_17QSGCurveGlyphNode10m_position',
        self._valueOf(value, 'QPointF'),
    )

  @m_glyphNode.SET
  def _setM_glyphNode(self, value: QSGCurveFillNode) -> None:
    """
    Writes Qt's data member 'QSGCurveFillNode *
    QSGCurveGlyphNode::m_glyphNode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSGCurveFillNode
    if not isinstance(value, (QSGCurveFillNode, NoneType)):
      raise TypeException('m_glyphNode', value, QSGCurveFillNode, NoneType)
    #  writes the data member QSGCurveFillNode *
    #      QSGCurveGlyphNode::m_glyphNode
    self.uglySide.call(
        'ritual_set_17QSGCurveGlyphNode11m_glyphNode',
        self._addressOf(value),
    )

  @m_styleNode.SET
  def _setM_styleNode(self, value: QSGCurveAbstractNode) -> None:
    """
    Writes Qt's data member 'QSGCurveAbstractNode *
    QSGCurveGlyphNode::m_styleNode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSGCurveAbstractNode
    if not isinstance(value, (QSGCurveAbstractNode, NoneType)):
      raise TypeException(
          'm_styleNode', value, QSGCurveAbstractNode, NoneType)
    #  writes the data member QSGCurveAbstractNode *
    #      QSGCurveGlyphNode::m_styleNode
    self.uglySide.call(
        'ritual_set_17QSGCurveGlyphNode11m_styleNode',
        self._addressOf(value, 'QSGCurveAbstractNode'),
    )

  @overload(QPointF, QGlyphRun)
  def setGlyphs(self, position: QPointF, glyphs: QGlyphRun) -> None:
    """
    Calls Qt's 'void QSGCurveGlyphNode::setGlyphs(const QPointF &position,
    const QGlyphRun &glyphs)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgcurveglyphnode.html#setGlyphs

    Parameters
    ----------

    position : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    glyphs : QGlyphRun
      Passed on as a value: Qt reads the C++ QGlyphRun, which stays Python's
      own.
    """
    #  void QSGCurveGlyphNode::setGlyphs(const QPointF &position, const
    #      QGlyphRun &glyphs)
    ritual = 'ritual_ZN17QSGCurveGlyphNode9setGlyphsERK7QPointFRK9QGlyphRun'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QSGCurveGlyphNode9setGlyphsERK7QPointFRK9QGlyphRu'
          'n')
    self.uglySide.call(
        ritual, self._valueOf(position, 'QPointF'), self._valueOf(glyphs),
    )

  @overload(QSGGlyphNode.AntialiasingMode)
  def setPreferredAntialiasingMode(
      self,
      mode: QSGGlyphNode.AntialiasingMode,
  ) -> None:
    """
    Calls Qt's 'void
    QSGCurveGlyphNode::setPreferredAntialiasingMode(AntialiasingMode a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgcurveglyphnode.html

    Parameters
    ----------

    mode : QSGGlyphNode.AntialiasingMode
      Passed on as its number.
    """
    #  void QSGCurveGlyphNode::setPreferredAntialiasingMode(AntialiasingMode
    #      a0)
    ritual = (
        'ritual_ZN17QSGCurveGlyphNode28setPreferredAntialiasingModeEN12QSGG'
        'lyphNode16AntialiasingModeE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QSGCurveGlyphNode28setPreferredAntialiasingModeEN'
          '12QSGGlyphNode16AntialiasingModeE')
    self.uglySide.call(ritual, mode.value)

  @overload(QColor)
  def setColor(self, color: QColor) -> None:
    """
    Calls Qt's 'void QSGCurveGlyphNode::setColor(const QColor &color)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgcurveglyphnode.html#setColor

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QSGCurveGlyphNode::setColor(const QColor &color)
    ritual = 'ritual_ZN17QSGCurveGlyphNode8setColorERK6QColor'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QSGCurveGlyphNode8setColorERK6QColor'
    self.uglySide.call(ritual, self._valueOf(color))

  @overload(QQuickText.TextStyle)
  def setStyle(self, style: QQuickText.TextStyle) -> None:
    """
    Calls Qt's 'void QSGCurveGlyphNode::setStyle(QQuickText::TextStyle
    style)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgcurveglyphnode.html#setStyle

    Parameters
    ----------

    style : QQuickText.TextStyle
      Passed on as its number.
    """
    #  void QSGCurveGlyphNode::setStyle(QQuickText::TextStyle style)
    ritual = 'ritual_ZN17QSGCurveGlyphNode8setStyleEN10QQuickText9TextStyleE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QSGCurveGlyphNode8setStyleEN10QQuickText9TextStyl'
          'eE')
    self.uglySide.call(ritual, style.value)

  @overload(QColor)
  def setStyleColor(self, color: QColor) -> None:
    """
    Calls Qt's 'void QSGCurveGlyphNode::setStyleColor(const QColor &color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgcurveglyphnode.html#setStyleColor

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QSGCurveGlyphNode::setStyleColor(const QColor &color)
    ritual = 'ritual_ZN17QSGCurveGlyphNode13setStyleColorERK6QColor'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QSGCurveGlyphNode13setStyleColorERK6QColor'
    self.uglySide.call(ritual, self._valueOf(color))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSGRenderContext)
  @overload(NoneType)
  def __init__(self, context: Optional[QSGRenderContext]) -> None:
    """
    Notes what was given, for Qt's
    'QSGCurveGlyphNode::QSGCurveGlyphNode(QSGRenderContext *context)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgcurveglyphnode.html#QSGCurveGlyphNode

    Parameters
    ----------

    context : Optional[QSGRenderContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QSGCurveGlyphNode::QSGCurveGlyphNode(QSGRenderContext *context)
    self._noteCreation(QSGCurveGlyphNode, lambda: Rituals.call(
        'ritual_ZN17QSGCurveGlyphNodeC1EP16QSGRenderContext',
        self._addressOf(context),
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

  def update(self) -> None:
    """
    Calls Qt's 'void QSGCurveGlyphNode::update()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgcurveglyphnode.html#update
    """
    #  void QSGCurveGlyphNode::update()
    ritual = 'ritual_ZN17QSGCurveGlyphNode6updateEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QSGCurveGlyphNode6updateEv'
    self.uglySide.call(ritual)

  def preprocess(self) -> None:
    """
    Calls Qt's 'void QSGCurveGlyphNode::preprocess()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgcurveglyphnode.html#preprocess
    """
    #  void QSGCurveGlyphNode::preprocess()
    ritual = 'ritual_ZN17QSGCurveGlyphNode10preprocessEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QSGCurveGlyphNode10preprocessEv'
    self.uglySide.call(ritual)

  def updateGeometry(self) -> None:
    """
    Calls Qt's 'void QSGCurveGlyphNode::updateGeometry()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgcurveglyphnode.html#updateGeometry
    """
    #  void QSGCurveGlyphNode::updateGeometry()
    self.uglySide.call('ritual_ZN17QSGCurveGlyphNode14updateGeometryEv')

  def recycle(self) -> None:
    """
    Calls Qt's 'void QSGCurveGlyphNode::recycle()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgcurveglyphnode.html#recycle
    """
    #  void QSGCurveGlyphNode::recycle()
    ritual = 'ritual_ZN17QSGCurveGlyphNode7recycleEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QSGCurveGlyphNode7recycleEv'
    self.uglySide.call(ritual)

  def cleanup(self) -> None:
    """
    Calls Qt's 'void QSGCurveGlyphNode::cleanup()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgcurveglyphnode.html#cleanup
    """
    #  void QSGCurveGlyphNode::cleanup()
    self.uglySide.call('ritual_ZN17QSGCurveGlyphNode7cleanupEv')
