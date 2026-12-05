"""
QSvgViewportFillStyle binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSvg/6.12.0/QtSvg/private/qsvgstyle_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QSvgViewportFillStyle to be private: it declares the class in a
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
from . import QSvgStyleProperty

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QBrush, QPainter
  from . import QSvgExtraStates, QSvgNode
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QBrush = WAIT['QBrush']
  QPainter = WAIT['QPainter']
  QSvgExtraStates = WAIT['QSvgExtraStates']
  QSvgNode = WAIT['QSvgNode']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSvgViewportFillStyle(QSvgStyleProperty):
  """
  The cute side of Qt's QSvgViewportFillStyle: a plain Python object standing
  in front of one C++ QSvgViewportFillStyle.

  It is built on the cute 'QSvgStyleProperty', as Qt's QSvgViewportFillStyle
  is built on Qt's QSvgStyleProperty, and has everything that class has.

  C++ hands a QSvgViewportFillStyle around as a copy, so every C++
  QSvgViewportFillStyle behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSvgViewportFillStyle that has a ritual and that
  Python can call so far, 4 names in all: 'apply', 'revert', 'type',
  'qbrush'. It can be made from Python, in 2 ways; see '__init__'. The data
  members of Qt's QSvgViewportFillStyle that Python can read are attributes,
  2 in all: 'm_viewportFill', 'm_oldFill'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSvgViewportFillStyle::~QSvgViewportFillStyle()': the destructor:
    Python removes its C++ QSvgViewportFillStyle by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QSvgViewportFillStyle is created at the first use, not by
    'QSvgViewportFillStyle(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSvgViewportFillStyle back gives a copy the ritual
    made for Python, in a new cute QSvgViewportFillStyle.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSvgViewportFillStyle'

  #  What C++ makes a QSvgViewportFillStyle of, unasked, where a
  #  QSvgViewportFillStyle is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QSvgViewportFillStyle is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QBrush',)

  #  A C++ QSvgViewportFillStyle Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSvgViewportFillStyle'

  #  Qt's '~QSvgViewportFillStyle()'. Naming it makes this a value class:
  #  Python owns every C++ QSvgViewportFillStyle behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QSvgViewportFillStyleD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSvgViewportFillStyle, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_viewportFill = Field()
  m_oldFill = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_viewportFill.GET
  def _getM_viewportFill(self) -> QBrush:
    """
    Reads Qt's data member 'QBrush QSvgViewportFillStyle::m_viewportFill' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSvgViewportFillStyle. It keeps this object alive
    while it is held.
    """
    #  reads the data member QBrush QSvgViewportFillStyle::m_viewportFill
    address = self.uglySide.call(
        'ritual_get_21QSvgViewportFillStyle14m_viewportFill',
    )
    from ..QtGui import QBrush
    return QBrush._cuteInside(address, self)

  @m_oldFill.GET
  def _getM_oldFill(self) -> QBrush:
    """
    Reads Qt's data member 'QBrush QSvgViewportFillStyle::m_oldFill' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSvgViewportFillStyle. It keeps this object alive
    while it is held.
    """
    #  reads the data member QBrush QSvgViewportFillStyle::m_oldFill
    address = self.uglySide.call(
        'ritual_get_21QSvgViewportFillStyle9m_oldFill',
    )
    from ..QtGui import QBrush
    return QBrush._cuteInside(address, self)

  def type(self) -> QSvgStyleProperty.Type:
    """
    Calls Qt's 'Type QSvgViewportFillStyle::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgviewportfillstyle.html#type

    Returns
    -------

    QSvgStyleProperty.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSvgStyleProperty.Type(number)' gives.
    """
    #  Type QSvgViewportFillStyle::type() const
    ritual = 'ritual_ZNK21QSvgViewportFillStyle4typeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK21QSvgViewportFillStyle4typeEv'
    return QSvgStyleProperty.Type(self.uglySide.call(ritual))

  def qbrush(self) -> QBrush:
    """
    Calls Qt's 'const QBrush &QSvgViewportFillStyle::qbrush() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgviewportfillstyle.html#qbrush

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  const QBrush &QSvgViewportFillStyle::qbrush() const
    address = self.uglySide.call(
        'ritual_ZNK21QSvgViewportFillStyle6qbrushEv',
    )
    from ..QtGui import QBrush
    return QBrush._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_viewportFill.SET
  def _setM_viewportFill(self, value: QBrush) -> None:
    """
    Writes Qt's data member 'QBrush QSvgViewportFillStyle::m_viewportFill'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QBrush
    if not isinstance(value, QBrush):
      raise TypeException('m_viewportFill', value, QBrush)
    #  writes the data member QBrush QSvgViewportFillStyle::m_viewportFill
    self.uglySide.call(
        'ritual_set_21QSvgViewportFillStyle14m_viewportFill',
        self._valueOf(value),
    )

  @m_oldFill.SET
  def _setM_oldFill(self, value: QBrush) -> None:
    """
    Writes Qt's data member 'QBrush QSvgViewportFillStyle::m_oldFill'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QBrush
    if not isinstance(value, QBrush):
      raise TypeException('m_oldFill', value, QBrush)
    #  writes the data member QBrush QSvgViewportFillStyle::m_oldFill
    self.uglySide.call(
        'ritual_set_21QSvgViewportFillStyle9m_oldFill', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSvgViewportFillStyle:
    """
    Gives a new QSvgViewportFillStyle made by Qt's copy constructor: a C++
    QSvgViewportFillStyle of its own, which Python owns, holding what this
    one holds.
    """
    return QSvgViewportFillStyle(self)

  def __deepcopy__(self, memo: dict) -> QSvgViewportFillStyle:
    """As '__copy__': C++ copies a QSvgViewportFillStyle whole."""
    return QSvgViewportFillStyle(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QBrush)
  def __init__(self, brush: QBrush) -> None:
    """
    Notes what was given, for Qt's
    'QSvgViewportFillStyle::QSvgViewportFillStyle(const QBrush &brush)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgviewportfillstyle.html#QSvgViewportFillStyle

    Parameters
    ----------

    brush : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.
    """
    #  QSvgViewportFillStyle::QSvgViewportFillStyle(const QBrush &brush)
    self._noteCreation(QSvgViewportFillStyle, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN21QSvgViewportFillStyleC1ERK6QBrush',
        self._valueOf(brush),
    ))

  @overload(THIS)
  def __init__(self, other: QSvgViewportFillStyle) -> None:
    """
    Notes what was given, for Qt's
    'QSvgViewportFillStyle::QSvgViewportFillStyle(const QSvgViewportFillStyle
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgviewportfillstyle.html#QSvgViewportFillStyle

    Parameters
    ----------

    other : QSvgViewportFillStyle
      Passed on as a value: Qt reads the C++ QSvgViewportFillStyle, which
      stays Python's own.
    """
    #  QSvgViewportFillStyle::QSvgViewportFillStyle(const
    #      QSvgViewportFillStyle &other)
    self._noteCreation(QSvgViewportFillStyle, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN21QSvgViewportFillStyleC1ERKS_',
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

  @overload(QPainter, QSvgNode, QSvgExtraStates)
  @overload(QPainter, NoneType, QSvgExtraStates)
  @overload(NoneType, QSvgNode, QSvgExtraStates)
  @overload(NoneType, NoneType, QSvgExtraStates)
  def apply(
      self,
      p: Optional[QPainter],
      node: Optional[QSvgNode],
      states: QSvgExtraStates,
  ) -> None:
    """
    Calls Qt's 'void QSvgViewportFillStyle::apply(QPainter *p, const QSvgNode
    *node, QSvgExtraStates &states)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgviewportfillstyle.html#apply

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
    """
    #  void QSvgViewportFillStyle::apply(QPainter *p, const QSvgNode *node,
    #      QSvgExtraStates &states)
    ritual = (
        'ritual_ZN21QSvgViewportFillStyle5applyEP8QPainterPK8QSvgNodeR15QSv'
        'gExtraStates')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QSvgViewportFillStyle5applyEP8QPainterPK8QSvgNode'
          'R15QSvgExtraStates')
    self.uglySide.call(
        ritual,
        self._addressOf(p), self._addressOf(node), self._addressOf(states),
    )

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def revert(self, p: Optional[QPainter], states: QSvgExtraStates) -> None:
    """
    Calls Qt's 'void QSvgViewportFillStyle::revert(QPainter *p,
    QSvgExtraStates &states)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgviewportfillstyle.html#revert

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSvgViewportFillStyle::revert(QPainter *p, QSvgExtraStates
    #      &states)
    ritual = (
        'ritual_ZN21QSvgViewportFillStyle6revertEP8QPainterR15QSvgExtraStat'
        'es')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QSvgViewportFillStyle6revertEP8QPainterR15QSvgExt'
          'raStates')
    self.uglySide.call(ritual, self._addressOf(p), self._addressOf(states))
