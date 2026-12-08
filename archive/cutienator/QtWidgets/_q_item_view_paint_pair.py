"""
QItemViewPaintPair binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qabstractitemview_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QItemViewPaintPair to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class QItemViewPaintPair(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QItemViewPaintPair: a plain Python object standing in
  front of one C++ QItemViewPaintPair.

  C++ hands a QItemViewPaintPair around as a copy, so every C++
  QItemViewPaintPair behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QItemViewPaintPair yet. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QItemViewPaintPair that
  Python can read are attributes, 2 in all: 'rect', 'index'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QItemViewPaintPair::~QItemViewPaintPair()': the destructor: Python
    removes its C++ QItemViewPaintPair by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QItemViewPaintPair is created at the first use, not by
    'QItemViewPaintPair(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QItemViewPaintPair back gives a copy the ritual made
    for Python, in a new cute QItemViewPaintPair.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QItemViewPaintPair'

  #  Qt's '~QItemViewPaintPair()'. Naming it makes this a value class: Python
  #  owns every C++ QItemViewPaintPair behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QItemViewPaintPairD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QItemViewPaintPair, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  rect = Field()
  index = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rect.GET
  def _getRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QItemViewPaintPair::rect' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QItemViewPaintPair. It keeps this object alive while it is held.
    """
    #  reads the data member QRect QItemViewPaintPair::rect
    address = self.uglySide.call('ritual_get_18QItemViewPaintPair4rect')
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @index.GET
  def _getIndex(self) -> QModelIndex:
    """
    Reads Qt's data member 'QModelIndex QItemViewPaintPair::index' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QItemViewPaintPair. It keeps this object alive while it is
    held.
    """
    #  reads the data member QModelIndex QItemViewPaintPair::index
    address = self.uglySide.call('ritual_get_18QItemViewPaintPair5index')
    from ..QtCore import QModelIndex
    return QModelIndex._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rect.SET
  def _setRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QItemViewPaintPair::rect'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('rect', value, QRect)
    #  writes the data member QRect QItemViewPaintPair::rect
    self.uglySide.call(
        'ritual_set_18QItemViewPaintPair4rect', self._valueOf(value),
    )

  @index.SET
  def _setIndex(self, value: QModelIndex) -> None:
    """
    Writes Qt's data member 'QModelIndex QItemViewPaintPair::index'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QModelIndex
    if not isinstance(value, QModelIndex):
      raise TypeException('index', value, QModelIndex)
    #  writes the data member QModelIndex QItemViewPaintPair::index
    self.uglySide.call(
        'ritual_set_18QItemViewPaintPair5index', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QItemViewPaintPair:
    """
    Gives a new QItemViewPaintPair made by Qt's copy constructor: a C++
    QItemViewPaintPair of its own, which Python owns, holding what this one
    holds.
    """
    return QItemViewPaintPair(self)

  def __deepcopy__(self, memo: dict) -> QItemViewPaintPair:
    """As '__copy__': C++ copies a QItemViewPaintPair whole."""
    return QItemViewPaintPair(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QItemViewPaintPair::QItemViewPaintPair()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qitemviewpaintpair.html#QItemViewPaintPair
    """
    #  QItemViewPaintPair::QItemViewPaintPair()
    self._noteCreation(QItemViewPaintPair, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN18QItemViewPaintPairC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QItemViewPaintPair) -> None:
    """
    Notes what was given, for Qt's
    'QItemViewPaintPair::QItemViewPaintPair(const QItemViewPaintPair
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qitemviewpaintpair.html#QItemViewPaintPair

    Parameters
    ----------

    other : QItemViewPaintPair
      Passed on as a value: Qt reads the C++ QItemViewPaintPair, which stays
      Python's own.
    """
    #  QItemViewPaintPair::QItemViewPaintPair(const QItemViewPaintPair
    #      &other)
    self._noteCreation(QItemViewPaintPair, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN18QItemViewPaintPairC1ERKS_',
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


#  Qt's 'QList<QItemViewPaintPair>': the list of QItemViewPaintPair, which
#  'QList[QItemViewPaintPair]' gives. It is made here, so that there is one
#  as soon as there can be a QItemViewPaintPair. Qt has a name of its own for
#  it.
QItemViewPaintPairs = QList.createSpecialization(
    QItemViewPaintPair, 'value',
    name='QItemViewPaintPairs',
    make='ritual_list_make_QItemViewPaintPair',
    add='ritual_list_add_QItemViewPaintPair',
    size='ritual_list_size_QItemViewPaintPair',
    at='ritual_list_at_QItemViewPaintPair',
    drop='ritual_list_drop_QItemViewPaintPair',
)
