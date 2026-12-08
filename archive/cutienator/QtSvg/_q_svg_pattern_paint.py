"""
QSvgPatternPaint binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSvg/6.12.0/QtSvg/private/qsvgpaintserver_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QSvgPatternPaint to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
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

  from ..QtGui import QBrush, QPainter
  from . import QSvgExtraStates, QSvgNode, QSvgPattern
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainter = WAIT['QPainter']
  QSvgExtraStates = WAIT['QSvgExtraStates']
  QSvgNode = WAIT['QSvgNode']
  QSvgPattern = WAIT['QSvgPattern']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSvgPatternPaint(QSvgPaintServer):
  """
  The cute side of Qt's QSvgPatternPaint: a plain Python object standing in
  front of one C++ QSvgPatternPaint.

  It is built on the cute 'QSvgPaintServer', as Qt's QSvgPatternPaint is
  built on Qt's QSvgPaintServer, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSvgPatternPaint that has a ritual and that Python
  can call so far, 3 names in all: 'type', 'brush', 'patternNode'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QSvgPatternPaint that Python can read are attributes, 2 in all:
  'm_pattern', 'm_parentBound'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSvgPatternPaint::~QSvgPatternPaint()': the destructor: Python
    never removes a C++ QSvgPatternPaint.

  What to expect
  --------------

  - The C++ QSvgPatternPaint is created at the first use, not by
    'QSvgPatternPaint(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSvgPatternPaint.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSvgPatternPaint'

  #  What C++ makes a QSvgPatternPaint of, unasked, where a QSvgPatternPaint
  #  is taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QSvgPatternPaint is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QSvgPattern',)

  #  A C++ QSvgPatternPaint Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSvgPatternPaint'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSvgPatternPaint, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_pattern = Field()
  m_parentBound = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_pattern.GET
  def _getM_pattern(self) -> Optional[QSvgPattern]:
    """
    Reads Qt's data member 'QSvgPattern * QSvgPatternPaint::m_pattern'.
    """
    #  reads the data member QSvgPattern * QSvgPatternPaint::m_pattern
    address = self.uglySide.call('ritual_get_16QSvgPatternPaint9m_pattern')
    from . import QSvgPattern
    return QSvgPattern._cuteAt(address)

  @m_parentBound.GET
  def _getM_parentBound(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QSvgPatternPaint::m_parentBound' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSvgPatternPaint. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRectF QSvgPatternPaint::m_parentBound
    address = self.uglySide.call(
        'ritual_get_16QSvgPatternPaint13m_parentBound',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  def type(self) -> QSvgPaintServer.Type:
    """
    Calls Qt's 'Type QSvgPatternPaint::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgpatternpaint.html#type

    Returns
    -------

    QSvgPaintServer.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSvgPaintServer.Type(number)' gives.
    """
    #  Type QSvgPatternPaint::type() const
    ritual = 'ritual_ZNK16QSvgPatternPaint4typeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QSvgPatternPaint4typeEv'
    return QSvgPaintServer.Type(self.uglySide.call(ritual))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_pattern.SET
  def _setM_pattern(self, value: QSvgPattern) -> None:
    """
    Writes Qt's data member 'QSvgPattern * QSvgPatternPaint::m_pattern'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSvgPattern
    if not isinstance(value, (QSvgPattern, NoneType)):
      raise TypeException('m_pattern', value, QSvgPattern, NoneType)
    #  writes the data member QSvgPattern * QSvgPatternPaint::m_pattern
    self.uglySide.call(
        'ritual_set_16QSvgPatternPaint9m_pattern', self._addressOf(value),
    )

  @m_parentBound.SET
  def _setM_parentBound(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QSvgPatternPaint::m_parentBound'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_parentBound', value, QRectF)
    #  writes the data member QRectF QSvgPatternPaint::m_parentBound
    self.uglySide.call(
        'ritual_set_16QSvgPatternPaint13m_parentBound', self._valueOf(value),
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

  @overload(QSvgPattern)
  @overload(NoneType)
  def __init__(self, pattern: Optional[QSvgPattern]) -> None:
    """
    Notes what was given, for Qt's
    'QSvgPatternPaint::QSvgPatternPaint(QSvgPattern *pattern)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgpatternpaint.html#QSvgPatternPaint

    Parameters
    ----------

    pattern : Optional[QSvgPattern]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QSvgPatternPaint::QSvgPatternPaint(QSvgPattern *pattern)
    self._noteCreation(QSvgPatternPaint, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN16QSvgPatternPaintC1EP11QSvgPattern',
        self._addressOf(pattern),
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
    Calls Qt's 'QBrush QSvgPatternPaint::brush(QPainter *a0, const QSvgNode
    *a1, QSvgExtraStates &a2)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgpatternpaint.html#brush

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
    #  QBrush QSvgPatternPaint::brush(QPainter *a0, const QSvgNode *a1,
    #      QSvgExtraStates &a2)
    ritual = (
        'ritual_ZN16QSvgPatternPaint5brushEP8QPainterPK8QSvgNodeR15QSvgExtr'
        'aStates')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QSvgPatternPaint5brushEP8QPainterPK8QSvgNodeR15QS'
          'vgExtraStates')
    address = self.uglySide.call(
        ritual,
        self._addressOf(p), self._addressOf(node), self._addressOf(states),
    )
    from ..QtGui import QBrush
    return QBrush._cuteOwning(address)

  def patternNode(self) -> Optional[QSvgPattern]:
    """
    Calls Qt's 'QSvgPattern *QSvgPatternPaint::patternNode()'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgpatternpaint.html#patternNode

    Returns
    -------

    Optional[QSvgPattern]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSvgPattern *QSvgPatternPaint::patternNode()
    address = self.uglySide.call(
        'ritual_ZN16QSvgPatternPaint11patternNodeEv',
    )
    from . import QSvgPattern
    return QSvgPattern._cuteAt(address)
