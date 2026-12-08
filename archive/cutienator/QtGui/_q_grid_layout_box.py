"""
QGridLayoutBox binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qgridlayoutengine_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QGridLayoutBox to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class QGridLayoutBox(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGridLayoutBox: a plain Python object standing in
  front of one C++ QGridLayoutBox.

  C++ hands a QGridLayoutBox around as a copy, so every C++ QGridLayoutBox
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QGridLayoutBox that has a ritual and that Python can
  call so far, 4 names in all: 'add', 'combine', 'normalize', 'q_sizes'. It
  can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QGridLayoutBox that Python can read are attributes, 5 in all:
  'q_minimumSize', 'q_preferredSize', 'q_maximumSize', 'q_minimumDescent',
  'q_minimumAscent'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGridLayoutBox::~QGridLayoutBox()': the destructor: Python removes
    its C++ QGridLayoutBox by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 8 functions Qt declares: 1 takes or gives a type that cannot be
  passed yet.

  What to expect
  --------------

  - The C++ QGridLayoutBox is created at the first use, not by
    'QGridLayoutBox(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGridLayoutBox back gives a copy the ritual made for
    Python, in a new cute QGridLayoutBox.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGridLayoutBox'

  #  Qt's '~QGridLayoutBox()'. Naming it makes this a value class: Python
  #  owns every C++ QGridLayoutBox behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QGridLayoutBoxD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGridLayoutBox, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  q_minimumSize = Field()
  q_preferredSize = Field()
  q_maximumSize = Field()
  q_minimumDescent = Field()
  q_minimumAscent = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_minimumSize.GET
  def _getQ_minimumSize(self) -> float:
    """
    Reads Qt's data member 'qreal QGridLayoutBox::q_minimumSize'.
    """
    #  reads the data member qreal QGridLayoutBox::q_minimumSize
    return self.uglySide.call('ritual_get_14QGridLayoutBox13q_minimumSize')

  @q_preferredSize.GET
  def _getQ_preferredSize(self) -> float:
    """
    Reads Qt's data member 'qreal QGridLayoutBox::q_preferredSize'.
    """
    #  reads the data member qreal QGridLayoutBox::q_preferredSize
    return self.uglySide.call('ritual_get_14QGridLayoutBox15q_preferredSize')

  @q_maximumSize.GET
  def _getQ_maximumSize(self) -> float:
    """
    Reads Qt's data member 'qreal QGridLayoutBox::q_maximumSize'.
    """
    #  reads the data member qreal QGridLayoutBox::q_maximumSize
    return self.uglySide.call('ritual_get_14QGridLayoutBox13q_maximumSize')

  @q_minimumDescent.GET
  def _getQ_minimumDescent(self) -> float:
    """
    Reads Qt's data member 'qreal QGridLayoutBox::q_minimumDescent'.
    """
    #  reads the data member qreal QGridLayoutBox::q_minimumDescent
    return self.uglySide.call(
        'ritual_get_14QGridLayoutBox16q_minimumDescent',
    )

  @q_minimumAscent.GET
  def _getQ_minimumAscent(self) -> float:
    """
    Reads Qt's data member 'qreal QGridLayoutBox::q_minimumAscent'.
    """
    #  reads the data member qreal QGridLayoutBox::q_minimumAscent
    return self.uglySide.call('ritual_get_14QGridLayoutBox15q_minimumAscent')

  @overload(int)
  def q_sizes(self, which: int) -> float:
    """
    Calls Qt's 'const qreal &QGridLayoutBox::q_sizes(int which) const'.

    Qt's own words: https://doc.qt.io/qt-6/qgridlayoutbox.html#q_sizes

    Parameters
    ----------

    which : int
      Passed on as it is.
    """
    #  const qreal &QGridLayoutBox::q_sizes(int which) const
    return self.uglySide.call('ritual_ZNK14QGridLayoutBox7q_sizesEi', which)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_minimumSize.SET
  def _setQ_minimumSize(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QGridLayoutBox::q_minimumSize'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('q_minimumSize', value, int, float)
    #  writes the data member qreal QGridLayoutBox::q_minimumSize
    self.uglySide.call('ritual_set_14QGridLayoutBox13q_minimumSize', value)

  @q_preferredSize.SET
  def _setQ_preferredSize(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QGridLayoutBox::q_preferredSize'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('q_preferredSize', value, int, float)
    #  writes the data member qreal QGridLayoutBox::q_preferredSize
    self.uglySide.call('ritual_set_14QGridLayoutBox15q_preferredSize', value)

  @q_maximumSize.SET
  def _setQ_maximumSize(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QGridLayoutBox::q_maximumSize'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('q_maximumSize', value, int, float)
    #  writes the data member qreal QGridLayoutBox::q_maximumSize
    self.uglySide.call('ritual_set_14QGridLayoutBox13q_maximumSize', value)

  @q_minimumDescent.SET
  def _setQ_minimumDescent(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QGridLayoutBox::q_minimumDescent'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('q_minimumDescent', value, int, float)
    #  writes the data member qreal QGridLayoutBox::q_minimumDescent
    self.uglySide.call(
        'ritual_set_14QGridLayoutBox16q_minimumDescent', value,
    )

  @q_minimumAscent.SET
  def _setQ_minimumAscent(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QGridLayoutBox::q_minimumAscent'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('q_minimumAscent', value, int, float)
    #  writes the data member qreal QGridLayoutBox::q_minimumAscent
    self.uglySide.call('ritual_set_14QGridLayoutBox15q_minimumAscent', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGridLayoutBox:
    """
    Gives a new QGridLayoutBox made by Qt's copy constructor: a C++
    QGridLayoutBox of its own, which Python owns, holding what this one
    holds.
    """
    return QGridLayoutBox(self)

  def __deepcopy__(self, memo: dict) -> QGridLayoutBox:
    """As '__copy__': C++ copies a QGridLayoutBox whole."""
    return QGridLayoutBox(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QGridLayoutBox::QGridLayoutBox()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qgridlayoutbox.html#QGridLayoutBox
    """
    #  QGridLayoutBox::QGridLayoutBox()
    self._noteCreation(QGridLayoutBox, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN14QGridLayoutBoxC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QGridLayoutBox) -> None:
    """
    Notes what was given, for Qt's 'QGridLayoutBox::QGridLayoutBox(const
    QGridLayoutBox &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qgridlayoutbox.html#QGridLayoutBox

    Parameters
    ----------

    other : QGridLayoutBox
      Passed on as a value: Qt reads the C++ QGridLayoutBox, which stays
      Python's own.
    """
    #  QGridLayoutBox::QGridLayoutBox(const QGridLayoutBox &other)
    self._noteCreation(QGridLayoutBox, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN14QGridLayoutBoxC1ERKS_', self._valueOf(other),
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

  @overload(THIS, int, float)
  def add(self, other: QGridLayoutBox, stretch: int, spacing: float) -> None:
    """
    Calls Qt's 'void QGridLayoutBox::add(const QGridLayoutBox &other, int
    stretch, qreal spacing)'.

    Qt's own words: https://doc.qt.io/qt-6/qgridlayoutbox.html#add

    Parameters
    ----------

    other : QGridLayoutBox
      Passed on as a value: Qt reads the C++ QGridLayoutBox, which stays
      Python's own.

    stretch : int
      Passed on as it is.

    spacing : float
      Passed on as it is.
    """
    #  void QGridLayoutBox::add(const QGridLayoutBox &other, int stretch,
    #      qreal spacing)
    self.uglySide.call(
        'ritual_ZN14QGridLayoutBox3addERKS_id',
        self._valueOf(other), stretch, spacing,
    )

  @overload(THIS)
  def combine(self, other: QGridLayoutBox) -> None:
    """
    Calls Qt's 'void QGridLayoutBox::combine(const QGridLayoutBox &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qgridlayoutbox.html#combine

    Parameters
    ----------

    other : QGridLayoutBox
      Passed on as a value: Qt reads the C++ QGridLayoutBox, which stays
      Python's own.
    """
    #  void QGridLayoutBox::combine(const QGridLayoutBox &other)
    self.uglySide.call(
        'ritual_ZN14QGridLayoutBox7combineERKS_', self._valueOf(other),
    )

  def normalize(self) -> None:
    """
    Calls Qt's 'void QGridLayoutBox::normalize()'.

    Qt's own words: https://doc.qt.io/qt-6/qgridlayoutbox.html#normalize
    """
    #  void QGridLayoutBox::normalize()
    self.uglySide.call('ritual_ZN14QGridLayoutBox9normalizeEv')


#  Qt's 'QList<QGridLayoutBox>': the list of QGridLayoutBox, which
#  'QList[QGridLayoutBox]' gives. It is made here, so that there is one as
#  soon as there can be a QGridLayoutBox.
QList.createSpecialization(
    QGridLayoutBox, 'value',
    make='ritual_list_make_QGridLayoutBox',
    add='ritual_list_add_QGridLayoutBox',
    size='ritual_list_size_QGridLayoutBox',
    at='ritual_list_at_QGridLayoutBox',
    drop='ritual_list_drop_QGridLayoutBox',
)
