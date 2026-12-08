"""
QGraphicsTransformPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qgraphicstransform_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QGraphicsTransformPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QGraphicsItem, QGraphicsTransform
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGraphicsItem = WAIT['QGraphicsItem']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGraphicsTransformPrivate(QObjectPrivate):
  """
  The cute side of Qt's QGraphicsTransformPrivate: a plain Python object
  standing in front of one C++ QGraphicsTransformPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QGraphicsTransformPrivate
  is built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QGraphicsTransformPrivate that has a ritual and that
  Python can call so far, 3 names in all: 'q_func', 'setItem', 'updateItem'.
  It can be made from Python, in 1 way; see '__init__'. The data members of
  Qt's QGraphicsTransformPrivate that Python can read are attributes, 1 in
  all: 'item'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QGraphicsTransform *QGraphicsTransformPrivate::q_func()
    const': takes in Python what 'QGraphicsTransform
    *QGraphicsTransformPrivate::q_func()' takes.
  - Qt's 'QGraphicsTransformPrivate::~QGraphicsTransformPrivate()': the
    destructor: Python never removes a C++ QGraphicsTransformPrivate.

  What to expect
  --------------

  - The C++ QGraphicsTransformPrivate is created at the first use, not by
    'QGraphicsTransformPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGraphicsTransformPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QGraphicsItem)
  @overload(NoneType)
  def updateItem(item: Optional[QGraphicsItem]) -> None:
    """
    Calls Qt's 'void QGraphicsTransformPrivate::updateItem(QGraphicsItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicstransformprivate.html#updateItem

    Parameters
    ----------

    item : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsTransformPrivate::updateItem(QGraphicsItem *item)
    Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN25QGraphicsTransformPrivate10updateItemEP13QGraphicsItem',
        CuteMixin._addressOf(item, 'QGraphicsItem'),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGraphicsTransformPrivate'

  #  A C++ QGraphicsTransformPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGraphicsTransformPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGraphicsTransformPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  item = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @item.GET
  def _getItem(self) -> Optional[QGraphicsItem]:
    """
    Reads Qt's data member 'QGraphicsItem * QGraphicsTransformPrivate::item'.
    """
    #  reads the data member QGraphicsItem * QGraphicsTransformPrivate::item
    address = self.uglySide.call(
        'ritual_get_25QGraphicsTransformPrivate4item',
    )
    from . import QGraphicsItem
    return QGraphicsItem._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @item.SET
  def _setItem(self, value: QGraphicsItem) -> None:
    """
    Writes Qt's data member 'QGraphicsItem *
    QGraphicsTransformPrivate::item'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QGraphicsItem
    if not isinstance(value, (QGraphicsItem, NoneType)):
      raise TypeException('item', value, QGraphicsItem, NoneType)
    #  writes the data member QGraphicsItem * QGraphicsTransformPrivate::item
    self.uglySide.call(
        'ritual_set_25QGraphicsTransformPrivate4item',
        self._addressOf(value, 'QGraphicsItem'),
    )

  @overload(QGraphicsItem)
  @overload(NoneType)
  def setItem(self, item: Optional[QGraphicsItem]) -> None:
    """
    Calls Qt's 'void QGraphicsTransformPrivate::setItem(QGraphicsItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicstransformprivate.html#setItem

    Parameters
    ----------

    item : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsTransformPrivate::setItem(QGraphicsItem *item)
    self.uglySide.call(
        'ritual_ZN25QGraphicsTransformPrivate7setItemEP13QGraphicsItem',
        self._addressOf(item, 'QGraphicsItem'),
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QGraphicsTransformPrivate::QGraphicsTransformPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicstransformprivate.html
    """
    #  QGraphicsTransformPrivate::QGraphicsTransformPrivate()
    self._noteCreation(QGraphicsTransformPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN25QGraphicsTransformPrivateC1Ev',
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

  def q_func(self) -> Optional[QGraphicsTransform]:
    """
    Calls Qt's 'QGraphicsTransform *QGraphicsTransformPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicstransformprivate.html#q_func

    Returns
    -------

    Optional[QGraphicsTransform]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsTransform *QGraphicsTransformPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN25QGraphicsTransformPrivate6q_funcEv',
    )
    from . import QGraphicsTransform
    return QGraphicsTransform._cuteAt(address)
