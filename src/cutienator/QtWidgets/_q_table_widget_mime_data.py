"""
QTableWidgetMimeData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qtablewidget_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QTableWidgetMimeData to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..QtCore import QList, QMimeData

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject


class QTableWidgetMimeData(QMimeData):
  """
  The cute side of Qt's QTableWidgetMimeData: a plain Python object standing
  in front of one C++ QTableWidgetMimeData.

  It is built on the cute 'QMimeData', as Qt's QTableWidgetMimeData is built
  on Qt's QMimeData, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QTableWidgetMimeData that has a ritual and that
  Python can call so far, 1 name in all: 'metaObject'. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's QTableWidgetMimeData that Python can read are
  attributes, 1 in all: 'items'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QTableWidgetMimeData::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QTableWidgetMimeData::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  4 of the 7 functions Qt declares: 2 not a gap; 2 leans on
  'QTableWidgetMimeData.

  What to expect
  --------------

  - The C++ QTableWidgetMimeData is created at the first use, not by
    'QTableWidgetMimeData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QTableWidgetMimeData.
  - Qt tells when it has removed the C++ QTableWidgetMimeData. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QTableWidgetMimeData that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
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
  __qt_class__ = 'QTableWidgetMimeData'

  #  A C++ QTableWidgetMimeData Python makes is of a C++ class of ours, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QTableWidgetMimeData'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTableWidgetMimeData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  items = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @items.GET
  def _getItems(self) -> QList[QTableWidgetItem]:
    """
    Reads Qt's data member 'QList<QTableWidgetItem *>
    QTableWidgetMimeData::items' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QTableWidgetMimeData. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QTableWidgetItem *>
    #      QTableWidgetMimeData::items
    address = self.uglySide.call('ritual_get_20QTableWidgetMimeData5items')
    from . import QTableWidgetItem
    return QList[QTableWidgetItem]._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QTableWidgetMimeData::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtablewidgetmimedata.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QTableWidgetMimeData::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK20QTableWidgetMimeData10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @items.SET
  def _setItems(self, value: QList[QTableWidgetItem]) -> None:
    """
    Writes Qt's data member 'QList<QTableWidgetItem *>
    QTableWidgetMimeData::items'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QTableWidgetItem
    if isinstance(value, (list, tuple)):
      value = QList[QTableWidgetItem](value)
    if not isinstance(value, QList[QTableWidgetItem]):
      raise TypeException('items', value, QList[QTableWidgetItem])
    #  writes the data member QList<QTableWidgetItem *>
    #      QTableWidgetMimeData::items
    self.uglySide.call(
        'ritual_set_20QTableWidgetMimeData5items', self._valueOf(value),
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QTableWidgetMimeData::QTableWidgetMimeData()': leans on
    'QTableWidgetMimeData::qt_metacall(QMetaObject::Call, int, void**)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QTableWidgetMimeData.__init__' has no cute function yet. Qt's "
        "'QTableWidgetMimeData::QTableWidgetMimeData()': leans on "
        "'QTableWidgetMimeData::qt_metacall(QMetaObject::Call, int, "
        "void**)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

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
