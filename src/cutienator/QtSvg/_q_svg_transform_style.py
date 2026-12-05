"""
QSvgTransformStyle binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSvg/6.12.0/QtSvg/private/qsvgstyle_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QSvgTransformStyle to be private: it declares the class in a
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

  from ..QtGui import QPainter, QTransform
  from . import QSvgExtraStates, QSvgNode
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainter = WAIT['QPainter']
  QSvgExtraStates = WAIT['QSvgExtraStates']
  QSvgNode = WAIT['QSvgNode']
  QTransform = WAIT['QTransform']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSvgTransformStyle(QSvgStyleProperty):
  """
  The cute side of Qt's QSvgTransformStyle: a plain Python object standing in
  front of one C++ QSvgTransformStyle.

  It is built on the cute 'QSvgStyleProperty', as Qt's QSvgTransformStyle is
  built on Qt's QSvgStyleProperty, and has everything that class has.

  C++ hands a QSvgTransformStyle around as a copy, so every C++
  QSvgTransformStyle behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSvgTransformStyle that has a ritual and that Python
  can call so far, 5 names in all: 'apply', 'revert', 'type', 'qtransform',
  'isDefault'. It can be made from Python, in 2 ways; see '__init__'. The
  data members of Qt's QSvgTransformStyle that Python can read are
  attributes, 1 in all: 'm_transform'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSvgTransformStyle::~QSvgTransformStyle()': the destructor: Python
    removes its C++ QSvgTransformStyle by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSvgTransformStyle is created at the first use, not by
    'QSvgTransformStyle(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSvgTransformStyle back gives a copy the ritual made
    for Python, in a new cute QSvgTransformStyle.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSvgTransformStyle'

  #  What C++ makes a QSvgTransformStyle of, unasked, where a
  #  QSvgTransformStyle is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QSvgTransformStyle is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QTransform',)

  #  A C++ QSvgTransformStyle Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSvgTransformStyle'

  #  Qt's '~QSvgTransformStyle()'. Naming it makes this a value class: Python
  #  owns every C++ QSvgTransformStyle behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QSvgTransformStyleD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSvgTransformStyle, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_transform = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_transform.GET
  def _getM_transform(self) -> QTransform:
    """
    Reads Qt's data member 'QTransform QSvgTransformStyle::m_transform' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSvgTransformStyle. It keeps this object alive
    while it is held.
    """
    #  reads the data member QTransform QSvgTransformStyle::m_transform
    address = self.uglySide.call(
        'ritual_get_18QSvgTransformStyle11m_transform',
    )
    from ..QtGui import QTransform
    return QTransform._cuteInside(address, self)

  def type(self) -> QSvgStyleProperty.Type:
    """
    Calls Qt's 'Type QSvgTransformStyle::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgtransformstyle.html#type

    Returns
    -------

    QSvgStyleProperty.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSvgStyleProperty.Type(number)' gives.
    """
    #  Type QSvgTransformStyle::type() const
    ritual = 'ritual_ZNK18QSvgTransformStyle4typeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK18QSvgTransformStyle4typeEv'
    return QSvgStyleProperty.Type(self.uglySide.call(ritual))

  def qtransform(self) -> QTransform:
    """
    Calls Qt's 'const QTransform &QSvgTransformStyle::qtransform() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgtransformstyle.html#qtransform

    Returns
    -------

    QTransform
      A new cute QTransform around the copy Qt gave back. Python owns it.
    """
    #  const QTransform &QSvgTransformStyle::qtransform() const
    address = self.uglySide.call(
        'ritual_ZNK18QSvgTransformStyle10qtransformEv',
    )
    from ..QtGui import QTransform
    return QTransform._cuteOwning(address)

  def isDefault(self) -> bool:
    """
    Calls Qt's 'bool QSvgTransformStyle::isDefault() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgtransformstyle.html#isDefault
    """
    #  bool QSvgTransformStyle::isDefault() const
    ritual = 'ritual_ZNK18QSvgTransformStyle9isDefaultEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK18QSvgTransformStyle9isDefaultEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_transform.SET
  def _setM_transform(self, value: QTransform) -> None:
    """
    Writes Qt's data member 'QTransform QSvgTransformStyle::m_transform'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QTransform
    if not isinstance(value, QTransform):
      raise TypeException('m_transform', value, QTransform)
    #  writes the data member QTransform QSvgTransformStyle::m_transform
    self.uglySide.call(
        'ritual_set_18QSvgTransformStyle11m_transform', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSvgTransformStyle:
    """
    Gives a new QSvgTransformStyle made by Qt's copy constructor: a C++
    QSvgTransformStyle of its own, which Python owns, holding what this one
    holds.
    """
    return QSvgTransformStyle(self)

  def __deepcopy__(self, memo: dict) -> QSvgTransformStyle:
    """As '__copy__': C++ copies a QSvgTransformStyle whole."""
    return QSvgTransformStyle(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QTransform)
  def __init__(self, transform: QTransform) -> None:
    """
    Notes what was given, for Qt's
    'QSvgTransformStyle::QSvgTransformStyle(const QTransform &transform)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgtransformstyle.html#QSvgTransformStyle

    Parameters
    ----------

    transform : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.
    """
    #  QSvgTransformStyle::QSvgTransformStyle(const QTransform &transform)
    self._noteCreation(QSvgTransformStyle, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN18QSvgTransformStyleC1ERK10QTransform',
        self._valueOf(transform),
    ))

  @overload(THIS)
  def __init__(self, other: QSvgTransformStyle) -> None:
    """
    Notes what was given, for Qt's
    'QSvgTransformStyle::QSvgTransformStyle(const QSvgTransformStyle
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgtransformstyle.html#QSvgTransformStyle

    Parameters
    ----------

    other : QSvgTransformStyle
      Passed on as a value: Qt reads the C++ QSvgTransformStyle, which stays
      Python's own.
    """
    #  QSvgTransformStyle::QSvgTransformStyle(const QSvgTransformStyle
    #      &other)
    self._noteCreation(QSvgTransformStyle, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN18QSvgTransformStyleC1ERKS_',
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
    Calls Qt's 'void QSvgTransformStyle::apply(QPainter *p, const QSvgNode
    *node, QSvgExtraStates &states)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgtransformstyle.html#apply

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
    #  void QSvgTransformStyle::apply(QPainter *p, const QSvgNode *node,
    #      QSvgExtraStates &states)
    ritual = (
        'ritual_ZN18QSvgTransformStyle5applyEP8QPainterPK8QSvgNodeR15QSvgEx'
        'traStates')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QSvgTransformStyle5applyEP8QPainterPK8QSvgNodeR15'
          'QSvgExtraStates')
    self.uglySide.call(
        ritual,
        self._addressOf(p), self._addressOf(node), self._addressOf(states),
    )

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def revert(self, p: Optional[QPainter], states: QSvgExtraStates) -> None:
    """
    Calls Qt's 'void QSvgTransformStyle::revert(QPainter *p, QSvgExtraStates
    &states)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgtransformstyle.html#revert

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSvgTransformStyle::revert(QPainter *p, QSvgExtraStates &states)
    ritual = (
        'ritual_ZN18QSvgTransformStyle6revertEP8QPainterR15QSvgExtraStates')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QSvgTransformStyle6revertEP8QPainterR15QSvgExtraS'
          'tates')
    self.uglySide.call(ritual, self._addressOf(p), self._addressOf(states))
