"""
QSvgOpacityStyle binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSvg/6.12.0/QtSvg/private/qsvgstyle_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QSvgOpacityStyle to be private: it declares the class in a header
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
from . import QSvgStyleProperty

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QPainter
  from . import QSvgExtraStates, QSvgNode
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainter = WAIT['QPainter']
  QSvgExtraStates = WAIT['QSvgExtraStates']
  QSvgNode = WAIT['QSvgNode']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSvgOpacityStyle(QSvgStyleProperty):
  """
  The cute side of Qt's QSvgOpacityStyle: a plain Python object standing in
  front of one C++ QSvgOpacityStyle.

  It is built on the cute 'QSvgStyleProperty', as Qt's QSvgOpacityStyle is
  built on Qt's QSvgStyleProperty, and has everything that class has.

  C++ hands a QSvgOpacityStyle around as a copy, so every C++
  QSvgOpacityStyle behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSvgOpacityStyle that has a ritual and that Python
  can call so far, 5 names in all: 'apply', 'revert', 'type', 'opacity',
  'isDefault'. It can be made from Python, in 2 ways; see '__init__'. The
  data members of Qt's QSvgOpacityStyle that Python can read are attributes,
  2 in all: 'm_opacity', 'm_oldOpacity'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSvgOpacityStyle::~QSvgOpacityStyle()': the destructor: Python
    removes its C++ QSvgOpacityStyle by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSvgOpacityStyle is created at the first use, not by
    'QSvgOpacityStyle(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSvgOpacityStyle back gives a copy the ritual made
    for Python, in a new cute QSvgOpacityStyle.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSvgOpacityStyle'

  #  What C++ makes a QSvgOpacityStyle of, unasked, where a QSvgOpacityStyle
  #  is taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QSvgOpacityStyle is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('float',)

  #  A C++ QSvgOpacityStyle Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSvgOpacityStyle'

  #  Qt's '~QSvgOpacityStyle()'. Naming it makes this a value class: Python
  #  owns every C++ QSvgOpacityStyle behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QSvgOpacityStyleD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSvgOpacityStyle, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_opacity = Field()
  m_oldOpacity = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_opacity.GET
  def _getM_opacity(self) -> float:
    """
    Reads Qt's data member 'qreal QSvgOpacityStyle::m_opacity'.
    """
    #  reads the data member qreal QSvgOpacityStyle::m_opacity
    return self.uglySide.call('ritual_get_16QSvgOpacityStyle9m_opacity')

  @m_oldOpacity.GET
  def _getM_oldOpacity(self) -> float:
    """
    Reads Qt's data member 'qreal QSvgOpacityStyle::m_oldOpacity'.
    """
    #  reads the data member qreal QSvgOpacityStyle::m_oldOpacity
    return self.uglySide.call('ritual_get_16QSvgOpacityStyle12m_oldOpacity')

  def type(self) -> QSvgStyleProperty.Type:
    """
    Calls Qt's 'Type QSvgOpacityStyle::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgopacitystyle.html#type

    Returns
    -------

    QSvgStyleProperty.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSvgStyleProperty.Type(number)' gives.
    """
    #  Type QSvgOpacityStyle::type() const
    ritual = 'ritual_ZNK16QSvgOpacityStyle4typeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QSvgOpacityStyle4typeEv'
    return QSvgStyleProperty.Type(self.uglySide.call(ritual))

  def opacity(self) -> float:
    """
    Calls Qt's 'qreal QSvgOpacityStyle::opacity() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgopacitystyle.html#opacity
    """
    #  qreal QSvgOpacityStyle::opacity() const
    return self.uglySide.call('ritual_ZNK16QSvgOpacityStyle7opacityEv')

  def isDefault(self) -> bool:
    """
    Calls Qt's 'bool QSvgOpacityStyle::isDefault() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgopacitystyle.html#isDefault
    """
    #  bool QSvgOpacityStyle::isDefault() const
    ritual = 'ritual_ZNK16QSvgOpacityStyle9isDefaultEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QSvgOpacityStyle9isDefaultEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_opacity.SET
  def _setM_opacity(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSvgOpacityStyle::m_opacity'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_opacity', value, int, float)
    #  writes the data member qreal QSvgOpacityStyle::m_opacity
    self.uglySide.call('ritual_set_16QSvgOpacityStyle9m_opacity', value)

  @m_oldOpacity.SET
  def _setM_oldOpacity(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSvgOpacityStyle::m_oldOpacity'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_oldOpacity', value, int, float)
    #  writes the data member qreal QSvgOpacityStyle::m_oldOpacity
    self.uglySide.call('ritual_set_16QSvgOpacityStyle12m_oldOpacity', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSvgOpacityStyle:
    """
    Gives a new QSvgOpacityStyle made by Qt's copy constructor: a C++
    QSvgOpacityStyle of its own, which Python owns, holding what this one
    holds.
    """
    return QSvgOpacityStyle(self)

  def __deepcopy__(self, memo: dict) -> QSvgOpacityStyle:
    """As '__copy__': C++ copies a QSvgOpacityStyle whole."""
    return QSvgOpacityStyle(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(float)
  def __init__(self, opacity: float) -> None:
    """
    Notes what was given, for Qt's 'QSvgOpacityStyle::QSvgOpacityStyle(qreal
    opacity)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgopacitystyle.html#QSvgOpacityStyle

    Parameters
    ----------

    opacity : float
      Passed on as it is.
    """
    #  QSvgOpacityStyle::QSvgOpacityStyle(qreal opacity)
    self._noteCreation(QSvgOpacityStyle, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN16QSvgOpacityStyleC1Ed', opacity,
    ))

  @overload(THIS)
  def __init__(self, other: QSvgOpacityStyle) -> None:
    """
    Notes what was given, for Qt's 'QSvgOpacityStyle::QSvgOpacityStyle(const
    QSvgOpacityStyle &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgopacitystyle.html#QSvgOpacityStyle

    Parameters
    ----------

    other : QSvgOpacityStyle
      Passed on as a value: Qt reads the C++ QSvgOpacityStyle, which stays
      Python's own.
    """
    #  QSvgOpacityStyle::QSvgOpacityStyle(const QSvgOpacityStyle &other)
    self._noteCreation(QSvgOpacityStyle, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN16QSvgOpacityStyleC1ERKS_', self._valueOf(other),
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
    Calls Qt's 'void QSvgOpacityStyle::apply(QPainter *p, const QSvgNode
    *node, QSvgExtraStates &states)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgopacitystyle.html#apply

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
    #  void QSvgOpacityStyle::apply(QPainter *p, const QSvgNode *node,
    #      QSvgExtraStates &states)
    ritual = (
        'ritual_ZN16QSvgOpacityStyle5applyEP8QPainterPK8QSvgNodeR15QSvgExtr'
        'aStates')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QSvgOpacityStyle5applyEP8QPainterPK8QSvgNodeR15QS'
          'vgExtraStates')
    self.uglySide.call(
        ritual,
        self._addressOf(p), self._addressOf(node), self._addressOf(states),
    )

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def revert(self, p: Optional[QPainter], states: QSvgExtraStates) -> None:
    """
    Calls Qt's 'void QSvgOpacityStyle::revert(QPainter *p, QSvgExtraStates
    &states)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgopacitystyle.html#revert

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSvgOpacityStyle::revert(QPainter *p, QSvgExtraStates &states)
    ritual = (
        'ritual_ZN16QSvgOpacityStyle6revertEP8QPainterR15QSvgExtraStates')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QSvgOpacityStyle6revertEP8QPainterR15QSvgExtraSta'
          'tes')
    self.uglySide.call(ritual, self._addressOf(p), self._addressOf(states))
