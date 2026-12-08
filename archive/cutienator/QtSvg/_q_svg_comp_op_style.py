"""
QSvgCompOpStyle binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSvg/6.12.0/QtSvg/private/qsvgstyle_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QSvgCompOpStyle to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtGui import QPainter
from . import QSvgStyleProperty

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QSvgExtraStates, QSvgNode
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSvgExtraStates = WAIT['QSvgExtraStates']
  QSvgNode = WAIT['QSvgNode']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSvgCompOpStyle(QSvgStyleProperty):
  """
  The cute side of Qt's QSvgCompOpStyle: a plain Python object standing in
  front of one C++ QSvgCompOpStyle.

  It is built on the cute 'QSvgStyleProperty', as Qt's QSvgCompOpStyle is
  built on Qt's QSvgStyleProperty, and has everything that class has.

  C++ hands a QSvgCompOpStyle around as a copy, so every C++ QSvgCompOpStyle
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSvgCompOpStyle that has a ritual and that Python
  can call so far, 3 names in all: 'apply', 'revert', 'type'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QSvgCompOpStyle that Python can read are attributes, 2 in all: 'm_mode',
  'm_oldMode'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSvgCompOpStyle::~QSvgCompOpStyle()': the destructor: Python
    removes its C++ QSvgCompOpStyle by it, and has no other use for it.
  - Qt's 'const QPainter::CompositionMode &QSvgCompOpStyle::compOp() const':
    gives 'QPainter::CompositionMode', which has no cute class yet.

  What to expect
  --------------

  - The C++ QSvgCompOpStyle is created at the first use, not by
    'QSvgCompOpStyle(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSvgCompOpStyle back gives a copy the ritual made for
    Python, in a new cute QSvgCompOpStyle.
  - Each name of Qt's QSvgCompOpStyle that has no cute function yet,
    'compOp', holds a function that raises 'NotImplementedError', and its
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
  __qt_class__ = 'QSvgCompOpStyle'

  #  What C++ makes a QSvgCompOpStyle of, unasked, where a QSvgCompOpStyle is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QSvgCompOpStyle is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QPainter.CompositionMode',)

  #  A C++ QSvgCompOpStyle Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSvgCompOpStyle'

  #  Qt's '~QSvgCompOpStyle()'. Naming it makes this a value class: Python
  #  owns every C++ QSvgCompOpStyle behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QSvgCompOpStyleD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSvgCompOpStyle, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_mode = Field()
  m_oldMode = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_mode.GET
  def _getM_mode(self) -> QPainter.CompositionMode:
    """
    Reads Qt's data member 'QPainter::CompositionMode
    QSvgCompOpStyle::m_mode'.
    """
    #  reads the data member QPainter::CompositionMode
    #      QSvgCompOpStyle::m_mode
    return QPainter.CompositionMode(self.uglySide.call(
        'ritual_get_15QSvgCompOpStyle6m_mode',
    ))

  @m_oldMode.GET
  def _getM_oldMode(self) -> QPainter.CompositionMode:
    """
    Reads Qt's data member 'QPainter::CompositionMode
    QSvgCompOpStyle::m_oldMode'.
    """
    #  reads the data member QPainter::CompositionMode
    #      QSvgCompOpStyle::m_oldMode
    return QPainter.CompositionMode(self.uglySide.call(
        'ritual_get_15QSvgCompOpStyle9m_oldMode',
    ))

  def type(self) -> QSvgStyleProperty.Type:
    """
    Calls Qt's 'Type QSvgCompOpStyle::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgcompopstyle.html#type

    Returns
    -------

    QSvgStyleProperty.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSvgStyleProperty.Type(number)' gives.
    """
    #  Type QSvgCompOpStyle::type() const
    ritual = 'ritual_ZNK15QSvgCompOpStyle4typeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QSvgCompOpStyle4typeEv'
    return QSvgStyleProperty.Type(self.uglySide.call(ritual))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_mode.SET
  def _setM_mode(self, value: QPainter.CompositionMode) -> None:
    """
    Writes Qt's data member 'QPainter::CompositionMode
    QSvgCompOpStyle::m_mode'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QPainter.CompositionMode):
      raise TypeException('m_mode', value, QPainter.CompositionMode)
    #  writes the data member QPainter::CompositionMode
    #      QSvgCompOpStyle::m_mode
    self.uglySide.call('ritual_set_15QSvgCompOpStyle6m_mode', value.value)

  @m_oldMode.SET
  def _setM_oldMode(self, value: QPainter.CompositionMode) -> None:
    """
    Writes Qt's data member 'QPainter::CompositionMode
    QSvgCompOpStyle::m_oldMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QPainter.CompositionMode):
      raise TypeException('m_oldMode', value, QPainter.CompositionMode)
    #  writes the data member QPainter::CompositionMode
    #      QSvgCompOpStyle::m_oldMode
    self.uglySide.call('ritual_set_15QSvgCompOpStyle9m_oldMode', value.value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSvgCompOpStyle:
    """
    Gives a new QSvgCompOpStyle made by Qt's copy constructor: a C++
    QSvgCompOpStyle of its own, which Python owns, holding what this one
    holds.
    """
    return QSvgCompOpStyle(self)

  def __deepcopy__(self, memo: dict) -> QSvgCompOpStyle:
    """As '__copy__': C++ copies a QSvgCompOpStyle whole."""
    return QSvgCompOpStyle(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QPainter.CompositionMode)
  def __init__(self, mode: QPainter.CompositionMode) -> None:
    """
    Notes what was given, for Qt's
    'QSvgCompOpStyle::QSvgCompOpStyle(QPainter::CompositionMode mode)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgcompopstyle.html#QSvgCompOpStyle

    Parameters
    ----------

    mode : QPainter.CompositionMode
      Passed on as its number.
    """
    #  QSvgCompOpStyle::QSvgCompOpStyle(QPainter::CompositionMode mode)
    self._noteCreation(QSvgCompOpStyle, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN15QSvgCompOpStyleC1EN8QPainter15CompositionModeE',
        mode.value,
    ))

  @overload(THIS)
  def __init__(self, other: QSvgCompOpStyle) -> None:
    """
    Notes what was given, for Qt's 'QSvgCompOpStyle::QSvgCompOpStyle(const
    QSvgCompOpStyle &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgcompopstyle.html#QSvgCompOpStyle

    Parameters
    ----------

    other : QSvgCompOpStyle
      Passed on as a value: Qt reads the C++ QSvgCompOpStyle, which stays
      Python's own.
    """
    #  QSvgCompOpStyle::QSvgCompOpStyle(const QSvgCompOpStyle &other)
    self._noteCreation(QSvgCompOpStyle, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN15QSvgCompOpStyleC1ERKS_', self._valueOf(other),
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
    Calls Qt's 'void QSvgCompOpStyle::apply(QPainter *p, const QSvgNode
    *node, QSvgExtraStates &states)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgcompopstyle.html#apply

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
    #  void QSvgCompOpStyle::apply(QPainter *p, const QSvgNode *node,
    #      QSvgExtraStates &states)
    ritual = (
        'ritual_ZN15QSvgCompOpStyle5applyEP8QPainterPK8QSvgNodeR15QSvgExtra'
        'States')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15QSvgCompOpStyle5applyEP8QPainterPK8QSvgNodeR15QSv'
          'gExtraStates')
    self.uglySide.call(
        ritual,
        self._addressOf(p), self._addressOf(node), self._addressOf(states),
    )

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def revert(self, p: Optional[QPainter], states: QSvgExtraStates) -> None:
    """
    Calls Qt's 'void QSvgCompOpStyle::revert(QPainter *p, QSvgExtraStates
    &states)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgcompopstyle.html#revert

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSvgCompOpStyle::revert(QPainter *p, QSvgExtraStates &states)
    ritual = 'ritual_ZN15QSvgCompOpStyle6revertEP8QPainterR15QSvgExtraStates'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15QSvgCompOpStyle6revertEP8QPainterR15QSvgExtraStat'
          'es')
    self.uglySide.call(ritual, self._addressOf(p), self._addressOf(states))

  @staticmethod
  def compOp(*__, **_) -> Never:
    """
    Qt's 'const QPainter::CompositionMode &QSvgCompOpStyle::compOp() const':
    gives 'QPainter::CompositionMode', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSvgCompOpStyle.compOp' has no cute function yet. Qt's 'const "
        "QPainter::CompositionMode &QSvgCompOpStyle::compOp() const': gives "
        "'QPainter::CompositionMode', which has no cute class yet.")
