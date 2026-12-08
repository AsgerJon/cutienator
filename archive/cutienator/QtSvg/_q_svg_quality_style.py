"""
QSvgQualityStyle binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSvg/6.12.0/QtSvg/private/qsvgstyle_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QSvgQualityStyle to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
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


class QSvgQualityStyle(QSvgStyleProperty):
  """
  The cute side of Qt's QSvgQualityStyle: a plain Python object standing in
  front of one C++ QSvgQualityStyle.

  It is built on the cute 'QSvgStyleProperty', as Qt's QSvgQualityStyle is
  built on Qt's QSvgStyleProperty, and has everything that class has.

  C++ hands a QSvgQualityStyle around as a copy, so every C++
  QSvgQualityStyle behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSvgQualityStyle that has a ritual and that Python
  can call so far, 4 names in all: 'apply', 'revert', 'type',
  'setImageRendering'. It can be made from Python, in 2 ways; see '__init__'.
  The data members of Qt's QSvgQualityStyle that Python can read are
  attributes, 3 in all: 'm_imageRendering', 'm_oldImageRendering',
  'm_imageRenderingSet'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSvgQualityStyle::~QSvgQualityStyle()': the destructor: Python
    removes its C++ QSvgQualityStyle by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSvgQualityStyle is created at the first use, not by
    'QSvgQualityStyle(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSvgQualityStyle back gives a copy the ritual made
    for Python, in a new cute QSvgQualityStyle.
  """

  #  The enums Qt writes inside QSvgQualityStyle, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class ImageRendering(CuteNum):
    """
    The enum 'QSvgQualityStyle::ImageRendering' of Qt, with the 3 names Qt
    gives in it.
    """

    ImageRenderingAuto = Kee[int](0)
    ImageRenderingOptimizeSpeed = Kee[int](1)
    ImageRenderingOptimizeQuality = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSvgQualityStyle'

  #  What C++ makes a QSvgQualityStyle of, unasked, where a QSvgQualityStyle
  #  is taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QSvgQualityStyle is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('int',)

  #  A C++ QSvgQualityStyle Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSvgQualityStyle'

  #  Qt's '~QSvgQualityStyle()'. Naming it makes this a value class: Python
  #  owns every C++ QSvgQualityStyle behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QSvgQualityStyleD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSvgQualityStyle, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_imageRendering = Field()
  m_oldImageRendering = Field()
  m_imageRenderingSet = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_imageRendering.GET
  def _getM_imageRendering(self) -> int:
    """
    Reads Qt's data member 'qint32 QSvgQualityStyle::m_imageRendering'.
    """
    #  reads the data member qint32 QSvgQualityStyle::m_imageRendering
    return self.uglySide.call(
        'ritual_get_16QSvgQualityStyle16m_imageRendering',
    )

  @m_oldImageRendering.GET
  def _getM_oldImageRendering(self) -> int:
    """
    Reads Qt's data member 'qint32 QSvgQualityStyle::m_oldImageRendering'.
    """
    #  reads the data member qint32 QSvgQualityStyle::m_oldImageRendering
    return self.uglySide.call(
        'ritual_get_16QSvgQualityStyle19m_oldImageRendering',
    )

  @m_imageRenderingSet.GET
  def _getM_imageRenderingSet(self) -> int:
    """
    Reads Qt's data member 'quint32 QSvgQualityStyle::m_imageRenderingSet'.
    """
    #  reads the data member quint32 QSvgQualityStyle::m_imageRenderingSet
    return self.uglySide.call(
        'ritual_get_16QSvgQualityStyle19m_imageRenderingSet',
    )

  def type(self) -> QSvgStyleProperty.Type:
    """
    Calls Qt's 'Type QSvgQualityStyle::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgqualitystyle.html#type

    Returns
    -------

    QSvgStyleProperty.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSvgStyleProperty.Type(number)' gives.
    """
    #  Type QSvgQualityStyle::type() const
    ritual = 'ritual_ZNK16QSvgQualityStyle4typeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QSvgQualityStyle4typeEv'
    return QSvgStyleProperty.Type(self.uglySide.call(ritual))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_imageRendering.SET
  def _setM_imageRendering(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32 QSvgQualityStyle::m_imageRendering'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_imageRendering', value, int)
    #  writes the data member qint32 QSvgQualityStyle::m_imageRendering
    self.uglySide.call(
        'ritual_set_16QSvgQualityStyle16m_imageRendering', value,
    )

  @m_oldImageRendering.SET
  def _setM_oldImageRendering(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32 QSvgQualityStyle::m_oldImageRendering'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_oldImageRendering', value, int)
    #  writes the data member qint32 QSvgQualityStyle::m_oldImageRendering
    self.uglySide.call(
        'ritual_set_16QSvgQualityStyle19m_oldImageRendering', value,
    )

  @m_imageRenderingSet.SET
  def _setM_imageRenderingSet(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QSvgQualityStyle::m_imageRenderingSet'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_imageRenderingSet', value, int)
    #  writes the data member quint32 QSvgQualityStyle::m_imageRenderingSet
    self.uglySide.call(
        'ritual_set_16QSvgQualityStyle19m_imageRenderingSet', value,
    )

  @overload(ImageRendering)
  def setImageRendering(self, hint: ImageRendering) -> None:
    """
    Calls Qt's 'void QSvgQualityStyle::setImageRendering(ImageRendering a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgqualitystyle.html#setImageRendering

    Parameters
    ----------

    hint : ImageRendering
      Passed on as its number.
    """
    #  void QSvgQualityStyle::setImageRendering(ImageRendering a0)
    self.uglySide.call(
        'ritual_ZN16QSvgQualityStyle17setImageRenderingENS_14ImageRendering'
        'E',
        hint.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSvgQualityStyle:
    """
    Gives a new QSvgQualityStyle made by Qt's copy constructor: a C++
    QSvgQualityStyle of its own, which Python owns, holding what this one
    holds.
    """
    return QSvgQualityStyle(self)

  def __deepcopy__(self, memo: dict) -> QSvgQualityStyle:
    """As '__copy__': C++ copies a QSvgQualityStyle whole."""
    return QSvgQualityStyle(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def __init__(self, color: int) -> None:
    """
    Notes what was given, for Qt's 'QSvgQualityStyle::QSvgQualityStyle(int
    color)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgqualitystyle.html#QSvgQualityStyle

    Parameters
    ----------

    color : int
      Passed on as it is.
    """
    #  QSvgQualityStyle::QSvgQualityStyle(int color)
    self._noteCreation(QSvgQualityStyle, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN16QSvgQualityStyleC1Ei', color,
    ))

  @overload(THIS)
  def __init__(self, other: QSvgQualityStyle) -> None:
    """
    Notes what was given, for Qt's 'QSvgQualityStyle::QSvgQualityStyle(const
    QSvgQualityStyle &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgqualitystyle.html#QSvgQualityStyle

    Parameters
    ----------

    other : QSvgQualityStyle
      Passed on as a value: Qt reads the C++ QSvgQualityStyle, which stays
      Python's own.
    """
    #  QSvgQualityStyle::QSvgQualityStyle(const QSvgQualityStyle &other)
    self._noteCreation(QSvgQualityStyle, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN16QSvgQualityStyleC1ERKS_', self._valueOf(other),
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
    Calls Qt's 'void QSvgQualityStyle::apply(QPainter *p, const QSvgNode
    *node, QSvgExtraStates &states)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgqualitystyle.html#apply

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
    #  void QSvgQualityStyle::apply(QPainter *p, const QSvgNode *node,
    #      QSvgExtraStates &states)
    ritual = (
        'ritual_ZN16QSvgQualityStyle5applyEP8QPainterPK8QSvgNodeR15QSvgExtr'
        'aStates')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QSvgQualityStyle5applyEP8QPainterPK8QSvgNodeR15QS'
          'vgExtraStates')
    self.uglySide.call(
        ritual,
        self._addressOf(p), self._addressOf(node), self._addressOf(states),
    )

  @overload(QPainter, QSvgExtraStates)
  @overload(NoneType, QSvgExtraStates)
  def revert(self, p: Optional[QPainter], states: QSvgExtraStates) -> None:
    """
    Calls Qt's 'void QSvgQualityStyle::revert(QPainter *p, QSvgExtraStates
    &states)'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgqualitystyle.html#revert

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    states : QSvgExtraStates
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSvgQualityStyle::revert(QPainter *p, QSvgExtraStates &states)
    ritual = (
        'ritual_ZN16QSvgQualityStyle6revertEP8QPainterR15QSvgExtraStates')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QSvgQualityStyle6revertEP8QPainterR15QSvgExtraSta'
          'tes')
    self.uglySide.call(ritual, self._addressOf(p), self._addressOf(states))
