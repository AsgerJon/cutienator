"""
QSvgSolidColorPaint binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSvg/6.12.0/QtSvg/private/qsvgpaintserver_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QSvgSolidColorPaint to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QSvgPaintServer

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QBrush, QColor, QPainter
  from . import QSvgExtraStates, QSvgNode
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QColor = WAIT['QColor']
  QPainter = WAIT['QPainter']
  QSvgExtraStates = WAIT['QSvgExtraStates']
  QSvgNode = WAIT['QSvgNode']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSvgSolidColorPaint(QSvgPaintServer):
  """
  The cute side of Qt's QSvgSolidColorPaint: a plain Python object standing
  in front of one C++ QSvgSolidColorPaint.

  It is built on the cute 'QSvgPaintServer', as Qt's QSvgSolidColorPaint is
  built on Qt's QSvgPaintServer, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSvgSolidColorPaint that has a ritual and that
  Python can call so far, 3 names in all: 'type', 'qcolor', 'brush'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QSvgSolidColorPaint that Python can read are attributes, 3 in all:
  'm_solidColor', 'm_oldFill', 'm_oldStroke'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSvgSolidColorPaint::~QSvgSolidColorPaint()': the destructor:
    Python never removes a C++ QSvgSolidColorPaint.

  What to expect
  --------------

  - The C++ QSvgSolidColorPaint is created at the first use, not by
    'QSvgSolidColorPaint(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSvgSolidColorPaint.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSvgSolidColorPaint'

  #  What C++ makes a QSvgSolidColorPaint of, unasked, where a
  #  QSvgSolidColorPaint is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QSvgSolidColorPaint is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QColor',)

  #  A C++ QSvgSolidColorPaint Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSvgSolidColorPaint'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSvgSolidColorPaint, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_solidColor = Field()
  m_oldFill = Field()
  m_oldStroke = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_solidColor.GET
  def _getM_solidColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QSvgSolidColorPaint::m_solidColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSvgSolidColorPaint. It keeps this object alive
    while it is held.
    """
    #  reads the data member QColor QSvgSolidColorPaint::m_solidColor
    address = self.uglySide.call(
        'ritual_get_19QSvgSolidColorPaint12m_solidColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_oldFill.GET
  def _getM_oldFill(self) -> QBrush:
    """
    Reads Qt's data member 'QBrush QSvgSolidColorPaint::m_oldFill' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSvgSolidColorPaint. It keeps this object alive while it is
    held.
    """
    #  reads the data member QBrush QSvgSolidColorPaint::m_oldFill
    address = self.uglySide.call(
        'ritual_get_19QSvgSolidColorPaint9m_oldFill',
    )
    from ..QtGui import QBrush
    return QBrush._cuteInside(address, self)

  @m_oldStroke.GET
  def _getM_oldStroke(self) -> QPen:
    """
    Reads Qt's data member 'QPen QSvgSolidColorPaint::m_oldStroke' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSvgSolidColorPaint. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPen QSvgSolidColorPaint::m_oldStroke
    address = self.uglySide.call(
        'ritual_get_19QSvgSolidColorPaint11m_oldStroke',
    )
    from ..QtGui import QPen
    return QPen._cuteInside(address, self)

  def type(self) -> QSvgPaintServer.Type:
    """
    Calls Qt's 'Type QSvgSolidColorPaint::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgsolidcolorpaint.html#type

    Returns
    -------

    QSvgPaintServer.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSvgPaintServer.Type(number)' gives.
    """
    #  Type QSvgSolidColorPaint::type() const
    ritual = 'ritual_ZNK19QSvgSolidColorPaint4typeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK19QSvgSolidColorPaint4typeEv'
    return QSvgPaintServer.Type(self.uglySide.call(ritual))

  def qcolor(self) -> QColor:
    """
    Calls Qt's 'const QColor &QSvgSolidColorPaint::qcolor() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgsolidcolorpaint.html#qcolor

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  const QColor &QSvgSolidColorPaint::qcolor() const
    address = self.uglySide.call('ritual_ZNK19QSvgSolidColorPaint6qcolorEv')
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_solidColor.SET
  def _setM_solidColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QSvgSolidColorPaint::m_solidColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_solidColor', value, QColor)
    #  writes the data member QColor QSvgSolidColorPaint::m_solidColor
    self.uglySide.call(
        'ritual_set_19QSvgSolidColorPaint12m_solidColor',
        self._valueOf(value),
    )

  @m_oldFill.SET
  def _setM_oldFill(self, value: QBrush) -> None:
    """
    Writes Qt's data member 'QBrush QSvgSolidColorPaint::m_oldFill'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QBrush
    if not isinstance(value, QBrush):
      raise TypeException('m_oldFill', value, QBrush)
    #  writes the data member QBrush QSvgSolidColorPaint::m_oldFill
    self.uglySide.call(
        'ritual_set_19QSvgSolidColorPaint9m_oldFill', self._valueOf(value),
    )

  @m_oldStroke.SET
  def _setM_oldStroke(self, value: QPen) -> None:
    """
    Writes Qt's data member 'QPen QSvgSolidColorPaint::m_oldStroke'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPen
    if not isinstance(value, QPen):
      raise TypeException('m_oldStroke', value, QPen)
    #  writes the data member QPen QSvgSolidColorPaint::m_oldStroke
    self.uglySide.call(
        'ritual_set_19QSvgSolidColorPaint11m_oldStroke',
        self._valueOf(value),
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

  @overload(QColor)
  def __init__(self, color: QColor) -> None:
    """
    Notes what was given, for Qt's
    'QSvgSolidColorPaint::QSvgSolidColorPaint(const QColor &color)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgsolidcolorpaint.html#QSvgSolidColorPaint

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  QSvgSolidColorPaint::QSvgSolidColorPaint(const QColor &color)
    self._noteCreation(QSvgSolidColorPaint, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN19QSvgSolidColorPaintC1ERK6QColor',
        self._valueOf(color),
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

  @overload(QPainter, QSvgNode, QSvgExtraStates)
  @overload(QPainter, NoneType, QSvgExtraStates)
  @overload(NoneType, QSvgNode, QSvgExtraStates)
  @overload(NoneType, NoneType, QSvgExtraStates)
  def brush(
      self,
      p: Optional[QPainter],
      node: Optional[QSvgNode],
      states: QSvgExtraStates,
  ) -> QBrush:
    """
    Calls Qt's 'QBrush QSvgSolidColorPaint::brush(QPainter *a0, const
    QSvgNode *a1, QSvgExtraStates &a2)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgsolidcolorpaint.html#brush

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    node : Optional[QSvgNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  QBrush QSvgSolidColorPaint::brush(QPainter *a0, const QSvgNode *a1,
    #      QSvgExtraStates &a2)
    ritual = (
        'ritual_ZN19QSvgSolidColorPaint5brushEP8QPainterPK8QSvgNodeR15QSvgE'
        'xtraStates')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QSvgSolidColorPaint5brushEP8QPainterPK8QSvgNodeR1'
          '5QSvgExtraStates')
    address = self.uglySide.call(
        ritual,
        self._addressOf(p), self._addressOf(node), self._addressOf(states),
    )
    from ..QtGui import QBrush
    return QBrush._cuteOwning(address)
