"""
FxViewItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickitemview_p_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means FxViewItem to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QQuickItemViewFxItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQuickItem, QQuickItemView, QQuickItemViewAttached
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickItem = WAIT['QQuickItem']
  QQuickItemView = WAIT['QQuickItemView']
  QQuickItemViewAttached = WAIT['QQuickItemViewAttached']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class FxViewItem(QQuickItemViewFxItem):
  """
  The cute side of Qt's FxViewItem: a plain Python object standing in front
  of one C++ FxViewItem.

  It is built on the cute 'QQuickItemViewFxItem', as Qt's FxViewItem is built
  on Qt's QQuickItemViewFxItem, and has everything that class has.

  What exists
  -----------

  No function of Qt's FxViewItem yet. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's FxViewItem that Python can read
  are attributes, 2 in all: 'view', 'attached'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ FxViewItem is created at the first use, not by 'FxViewItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ FxViewItem.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'FxViewItem'

  #  A C++ FxViewItem Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_FxViewItem'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's FxViewItem, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  view = Field()
  attached = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @view.GET
  def _getView(self) -> Optional[QQuickItemView]:
    """
    Reads Qt's data member 'QQuickItemView * FxViewItem::view'.
    """
    #  reads the data member QQuickItemView * FxViewItem::view
    address = self.uglySide.call('ritual_get_10FxViewItem4view')
    from . import QQuickItemView
    return QQuickItemView._cuteAt(address)

  @attached.GET
  def _getAttached(self) -> Optional[QQuickItemViewAttached]:
    """
    Reads Qt's data member 'QQuickItemViewAttached * FxViewItem::attached'.
    """
    #  reads the data member QQuickItemViewAttached * FxViewItem::attached
    address = self.uglySide.call('ritual_get_10FxViewItem8attached')
    from . import QQuickItemViewAttached
    return QQuickItemViewAttached._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @view.SET
  def _setView(self, value: QQuickItemView) -> None:
    """
    Writes Qt's data member 'QQuickItemView * FxViewItem::view'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QQuickItemView
    if not isinstance(value, (QQuickItemView, NoneType)):
      raise TypeException('view', value, QQuickItemView, NoneType)
    #  writes the data member QQuickItemView * FxViewItem::view
    self.uglySide.call(
        'ritual_set_10FxViewItem4view', self._addressOf(value),
    )

  @attached.SET
  def _setAttached(self, value: QQuickItemViewAttached) -> None:
    """
    Writes Qt's data member 'QQuickItemViewAttached * FxViewItem::attached'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQuickItemViewAttached
    if not isinstance(value, (QQuickItemViewAttached, NoneType)):
      raise TypeException(
          'attached', value, QQuickItemViewAttached, NoneType)
    #  writes the data member QQuickItemViewAttached * FxViewItem::attached
    self.uglySide.call(
        'ritual_set_10FxViewItem8attached', self._addressOf(value),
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

  @overload(QQuickItem, QQuickItemView, bool, QQuickItemViewAttached)
  @overload(QQuickItem, QQuickItemView, bool, NoneType)
  @overload(QQuickItem, NoneType, bool, QQuickItemViewAttached)
  @overload(QQuickItem, NoneType, bool, NoneType)
  @overload(NoneType, QQuickItemView, bool, QQuickItemViewAttached)
  @overload(NoneType, QQuickItemView, bool, NoneType)
  @overload(NoneType, NoneType, bool, QQuickItemViewAttached)
  @overload(NoneType, NoneType, bool, NoneType)
  def __init__(
      self,
      i: Optional[QQuickItem],
      v: Optional[QQuickItemView],
      own: bool,
      attached: Optional[QQuickItemViewAttached],
  ) -> None:
    """
    Notes what was given, for Qt's 'FxViewItem::FxViewItem(QQuickItem *a0,
    QQuickItemView *a1, bool own, QQuickItemViewAttached *attached)', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/fxviewitem.html#FxViewItem

    Parameters
    ----------

    i : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    v : Optional[QQuickItemView]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    own : bool
      Passed on as it is.

    attached : Optional[QQuickItemViewAttached]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  FxViewItem::FxViewItem(QQuickItem *a0, QQuickItemView *a1, bool own,
    #      QQuickItemViewAttached *attached)
    self._noteCreation(FxViewItem, lambda: Rituals.callFrom(
        'QtQuick',
        'ritual_ZN10FxViewItemC1EP10QQuickItemP14QQuickItemViewbP22QQuickIt'
        'emViewAttached',
        self._addressOf(i), self._addressOf(v), own,
        self._addressOf(attached),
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


#  Qt's 'QList<FxViewItem *>': the list of FxViewItem, which
#  'QList[FxViewItem]' gives. It is made here, so that there is one as soon
#  as there can be a FxViewItem.
QList.createSpecialization(
    FxViewItem, 'address',
    make='ritual_list_make_FxViewItem_ptr',
    add='ritual_list_add_FxViewItem_ptr',
    size='ritual_list_size_FxViewItem_ptr',
    at='ritual_list_at_FxViewItem_ptr',
    drop='ritual_list_drop_FxViewItem_ptr',
)
