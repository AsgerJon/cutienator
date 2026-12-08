"""
DataItemHolder binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGraphs/6.12.0/QtGraphs/private/scatterinstancing_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means DataItemHolder to be private: it declares the class in a header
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


class DataItemHolder(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DataItemHolder: a plain Python object standing in
  front of one C++ DataItemHolder.

  C++ hands a DataItemHolder around as a copy, so every C++ DataItemHolder
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's DataItemHolder yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's DataItemHolder that Python
  can read are attributes, 4 in all: 'position', 'rotation', 'scale', 'hide';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DataItemHolder::~DataItemHolder()': the destructor: Python removes
    its C++ DataItemHolder by it, and has no other use for it.

  What to expect
  --------------

  - The C++ DataItemHolder is created at the first use, not by
    'DataItemHolder(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a DataItemHolder back gives a copy the ritual made for
    Python, in a new cute DataItemHolder.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DataItemHolder'

  #  Qt's '~DataItemHolder()'. Naming it makes this a value class: Python
  #  owns every C++ DataItemHolder behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14DataItemHolderD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DataItemHolder, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  position = Field()
  rotation = Field()
  scale = Field()
  hide = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @position.GET
  def _getPosition(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D DataItemHolder::position' in place:
    what it gives stands for the member itself, and a change made through it
    changes this DataItemHolder. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D DataItemHolder::position
    address = self.uglySide.call('ritual_get_14DataItemHolder8position')
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @rotation.GET
  def _getRotation(self) -> QQuaternion:
    """
    Reads Qt's data member 'QQuaternion DataItemHolder::rotation' in place:
    what it gives stands for the member itself, and a change made through it
    changes this DataItemHolder. It keeps this object alive while it is held.
    """
    #  reads the data member QQuaternion DataItemHolder::rotation
    address = self.uglySide.call('ritual_get_14DataItemHolder8rotation')
    from ..QtGui import QQuaternion
    return QQuaternion._cuteInside(address, self)

  @scale.GET
  def _getScale(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D DataItemHolder::scale' in place: what
    it gives stands for the member itself, and a change made through it
    changes this DataItemHolder. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D DataItemHolder::scale
    address = self.uglySide.call('ritual_get_14DataItemHolder5scale')
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @hide.GET
  def _getHide(self) -> bool:
    """
    Reads Qt's data member 'bool DataItemHolder::hide'.
    """
    #  reads the data member bool DataItemHolder::hide
    return self.uglySide.call('ritual_get_14DataItemHolder4hide')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @position.SET
  def _setPosition(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D DataItemHolder::position'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('position', value, QVector3D)
    #  writes the data member QVector3D DataItemHolder::position
    self.uglySide.call(
        'ritual_set_14DataItemHolder8position', self._valueOf(value),
    )

  @rotation.SET
  def _setRotation(self, value: QQuaternion) -> None:
    """
    Writes Qt's data member 'QQuaternion DataItemHolder::rotation'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QQuaternion
    if not isinstance(value, QQuaternion):
      raise TypeException('rotation', value, QQuaternion)
    #  writes the data member QQuaternion DataItemHolder::rotation
    self.uglySide.call(
        'ritual_set_14DataItemHolder8rotation', self._valueOf(value),
    )

  @scale.SET
  def _setScale(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D DataItemHolder::scale'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('scale', value, QVector3D)
    #  writes the data member QVector3D DataItemHolder::scale
    self.uglySide.call(
        'ritual_set_14DataItemHolder5scale', self._valueOf(value),
    )

  @hide.SET
  def _setHide(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DataItemHolder::hide'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hide', value, bool)
    #  writes the data member bool DataItemHolder::hide
    self.uglySide.call('ritual_set_14DataItemHolder4hide', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> DataItemHolder:
    """
    Gives a new DataItemHolder made by Qt's copy constructor: a C++
    DataItemHolder of its own, which Python owns, holding what this one
    holds.
    """
    return DataItemHolder(self)

  def __deepcopy__(self, memo: dict) -> DataItemHolder:
    """As '__copy__': C++ copies a DataItemHolder whole."""
    return DataItemHolder(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'DataItemHolder::DataItemHolder()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/dataitemholder.html#DataItemHolder
    """
    #  DataItemHolder::DataItemHolder()
    self._noteCreation(DataItemHolder, lambda: Rituals.callFrom(
        'QtGraphs', 'ritual_ZN14DataItemHolderC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: DataItemHolder) -> None:
    """
    Notes what was given, for Qt's 'DataItemHolder::DataItemHolder(const
    DataItemHolder &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/dataitemholder.html#DataItemHolder

    Parameters
    ----------

    other : DataItemHolder
      Passed on as a value: Qt reads the C++ DataItemHolder, which stays
      Python's own.
    """
    #  DataItemHolder::DataItemHolder(const DataItemHolder &other)
    self._noteCreation(DataItemHolder, lambda: Rituals.callFrom(
        'QtGraphs', 'ritual_ZN14DataItemHolderC1ERKS_', self._valueOf(other),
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


#  Qt's 'QList<DataItemHolder>': the list of DataItemHolder, which
#  'QList[DataItemHolder]' gives. It is made here, so that there is one as
#  soon as there can be a DataItemHolder.
QList.createSpecialization(
    DataItemHolder, 'value',
    make='ritual_list_make_DataItemHolder',
    add='ritual_list_add_DataItemHolder',
    size='ritual_list_size_DataItemHolder',
    at='ritual_list_at_DataItemHolder',
    drop='ritual_list_drop_DataItemHolder',
)
