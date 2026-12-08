"""
QSSGSceneDesc::ListView binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DAssetUtils/6.12.0/QtQuick3DAssetUtils/private/qssgscenedesc_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGSceneDesc::ListView to be private: it declares the class in a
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

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class ListView(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGSceneDesc::ListView: a plain Python object
  standing in front of one C++ QSSGSceneDesc::ListView.

  C++ hands a QSSGSceneDesc::ListView around as a copy, so every C++
  QSSGSceneDesc::ListView behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGSceneDesc::ListView yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGSceneDesc::ListView that Python can read are attributes, 3 in all:
  'mt', 'data', 'count'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGSceneDesc::ListView::~ListView()': the destructor: Python
    removes its C++ QSSGSceneDesc::ListView by it, and has no other use for
    it.
  - Qt's 'writes the data member void * QSSGSceneDesc::ListView::data': a
    data member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QSSGSceneDesc::ListView is created at the first use, not by
    'QSSGSceneDesc::ListView(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGSceneDesc::ListView back gives a copy the ritual
    made for Python, in a new cute QSSGSceneDesc::ListView.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGSceneDesc::ListView'

  #  Qt's '~QSSGSceneDesc::ListView()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGSceneDesc::ListView behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN13QSSGSceneDesc8ListViewD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGSceneDesc::ListView, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  mt = Field()
  data = Field()
  count = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mt.GET
  def _getMt(self) -> QMetaType:
    """
    Reads Qt's data member 'QMetaType QSSGSceneDesc::ListView::mt' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSSGSceneDesc::ListView. It keeps this object alive while it
    is held.
    """
    #  reads the data member QMetaType QSSGSceneDesc::ListView::mt
    address = self.uglySide.call('ritual_get_13QSSGSceneDesc8ListView2mt')
    from ..QtCore import QMetaType
    return QMetaType._cuteInside(address, self)

  @data.GET
  def _getData(self) -> Optional[int]:
    """
    Reads Qt's data member 'void * QSSGSceneDesc::ListView::data'.
    """
    #  reads the data member void * QSSGSceneDesc::ListView::data
    return self.uglySide.call('ritual_get_13QSSGSceneDesc8ListView4data')

  @count.GET
  def _getCount(self) -> int:
    """
    Reads Qt's data member 'qsizetype QSSGSceneDesc::ListView::count'.
    """
    #  reads the data member qsizetype QSSGSceneDesc::ListView::count
    return self.uglySide.call('ritual_get_13QSSGSceneDesc8ListView5count')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mt.SET
  def _setMt(self, value: QMetaType) -> None:
    """
    Writes Qt's data member 'QMetaType QSSGSceneDesc::ListView::mt'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaType
    if not isinstance(value, QMetaType):
      raise TypeException('mt', value, QMetaType)
    #  writes the data member QMetaType QSSGSceneDesc::ListView::mt
    self.uglySide.call(
        'ritual_set_13QSSGSceneDesc8ListView2mt', self._valueOf(value),
    )

  @count.SET
  def _setCount(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QSSGSceneDesc::ListView::count'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('count', value, int)
    #  writes the data member qsizetype QSSGSceneDesc::ListView::count
    self.uglySide.call('ritual_set_13QSSGSceneDesc8ListView5count', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ListView:
    """
    Gives a new QSSGSceneDesc::ListView made by Qt's copy constructor: a C++
    QSSGSceneDesc::ListView of its own, which Python owns, holding what this
    one holds.
    """
    return ListView(self)

  def __deepcopy__(self, memo: dict) -> ListView:
    """As '__copy__': C++ copies a QSSGSceneDesc::ListView whole."""
    return ListView(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSSGSceneDesc::ListView::ListView()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgscenedesc-listview.html#ListView
    """
    #  QSSGSceneDesc::ListView::ListView()
    self._noteCreation(ListView, lambda: Rituals.callFrom(
        'QtQuick3DAssetUtils', 'ritual_ZN13QSSGSceneDesc8ListViewC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ListView) -> None:
    """
    Notes what was given, for Qt's 'QSSGSceneDesc::ListView::ListView(const
    QSSGSceneDesc::ListView &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgscenedesc-listview.html#ListView

    Parameters
    ----------

    other : ListView
      Passed on as a value: Qt reads the C++ QSSGSceneDesc::ListView, which
      stays Python's own.
    """
    #  QSSGSceneDesc::ListView::ListView(const QSSGSceneDesc::ListView
    #      &other)
    self._noteCreation(ListView, lambda: Rituals.callFrom(
        'QtQuick3DAssetUtils', 'ritual_ZN13QSSGSceneDesc8ListViewC1ERKS0_',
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
