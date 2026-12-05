"""
QPlaceHolderItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qdockarealayout_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QPlaceHolderItem to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPlaceHolderItem(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPlaceHolderItem: a plain Python object standing in
  front of one C++ QPlaceHolderItem.

  C++ hands a QPlaceHolderItem around as a copy, so every C++
  QPlaceHolderItem behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QPlaceHolderItem yet. It can be made from Python, in 3
  ways; see '__init__'. The data members of Qt's QPlaceHolderItem that Python
  can read are attributes, 4 in all: 'objectName', 'hidden', 'window',
  'topLevelRect'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPlaceHolderItem::~QPlaceHolderItem()': the destructor: Python
    removes its C++ QPlaceHolderItem by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QPlaceHolderItem is created at the first use, not by
    'QPlaceHolderItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPlaceHolderItem back gives a copy the ritual made
    for Python, in a new cute QPlaceHolderItem.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlaceHolderItem'

  #  Qt's '~QPlaceHolderItem()'. Naming it makes this a value class: Python
  #  owns every C++ QPlaceHolderItem behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QPlaceHolderItemD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPlaceHolderItem, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  objectName = Field()
  hidden = Field()
  window = Field()
  topLevelRect = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @objectName.GET
  def _getObjectName(self) -> str:
    """
    Reads Qt's data member 'QString QPlaceHolderItem::objectName'.
    """
    #  reads the data member QString QPlaceHolderItem::objectName
    return self.uglySide.call('ritual_get_16QPlaceHolderItem10objectName')

  @hidden.GET
  def _getHidden(self) -> bool:
    """
    Reads Qt's data member 'bool QPlaceHolderItem::hidden'.
    """
    #  reads the data member bool QPlaceHolderItem::hidden
    return self.uglySide.call('ritual_get_16QPlaceHolderItem6hidden')

  @window.GET
  def _getWindow(self) -> bool:
    """
    Reads Qt's data member 'bool QPlaceHolderItem::window'.
    """
    #  reads the data member bool QPlaceHolderItem::window
    return self.uglySide.call('ritual_get_16QPlaceHolderItem6window')

  @topLevelRect.GET
  def _getTopLevelRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QPlaceHolderItem::topLevelRect' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QPlaceHolderItem. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRect QPlaceHolderItem::topLevelRect
    address = self.uglySide.call(
        'ritual_get_16QPlaceHolderItem12topLevelRect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @objectName.SET
  def _setObjectName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QPlaceHolderItem::objectName'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('objectName', value, str)
    #  writes the data member QString QPlaceHolderItem::objectName
    self.uglySide.call('ritual_set_16QPlaceHolderItem10objectName', value)

  @hidden.SET
  def _setHidden(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPlaceHolderItem::hidden'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hidden', value, bool)
    #  writes the data member bool QPlaceHolderItem::hidden
    self.uglySide.call('ritual_set_16QPlaceHolderItem6hidden', value)

  @window.SET
  def _setWindow(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPlaceHolderItem::window'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('window', value, bool)
    #  writes the data member bool QPlaceHolderItem::window
    self.uglySide.call('ritual_set_16QPlaceHolderItem6window', value)

  @topLevelRect.SET
  def _setTopLevelRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QPlaceHolderItem::topLevelRect'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('topLevelRect', value, QRect)
    #  writes the data member QRect QPlaceHolderItem::topLevelRect
    self.uglySide.call(
        'ritual_set_16QPlaceHolderItem12topLevelRect', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPlaceHolderItem:
    """
    Gives a new QPlaceHolderItem made by Qt's copy constructor: a C++
    QPlaceHolderItem of its own, which Python owns, holding what this one
    holds.
    """
    return QPlaceHolderItem(self)

  def __deepcopy__(self, memo: dict) -> QPlaceHolderItem:
    """As '__copy__': C++ copies a QPlaceHolderItem whole."""
    return QPlaceHolderItem(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QPlaceHolderItem::QPlaceHolderItem()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaceholderitem.html#QPlaceHolderItem
    """
    #  QPlaceHolderItem::QPlaceHolderItem()
    self._noteCreation(QPlaceHolderItem, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN16QPlaceHolderItemC1Ev',
    ))

  @overload(QWidget)
  @overload(NoneType)
  def __init__(self, w: Optional[QWidget]) -> None:
    """
    Notes what was given, for Qt's
    'QPlaceHolderItem::QPlaceHolderItem(QWidget *w)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaceholderitem.html#QPlaceHolderItem

    Parameters
    ----------

    w : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QPlaceHolderItem::QPlaceHolderItem(QWidget *w)
    self._noteCreation(QPlaceHolderItem, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN16QPlaceHolderItemC1EP7QWidget',
        self._addressOf(w),
    ))

  @overload(THIS)
  def __init__(self, other: QPlaceHolderItem) -> None:
    """
    Notes what was given, for Qt's 'QPlaceHolderItem::QPlaceHolderItem(const
    QPlaceHolderItem &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaceholderitem.html#QPlaceHolderItem

    Parameters
    ----------

    other : QPlaceHolderItem
      Passed on as a value: Qt reads the C++ QPlaceHolderItem, which stays
      Python's own.
    """
    #  QPlaceHolderItem::QPlaceHolderItem(const QPlaceHolderItem &other)
    self._noteCreation(QPlaceHolderItem, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN16QPlaceHolderItemC1ERKS_',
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
