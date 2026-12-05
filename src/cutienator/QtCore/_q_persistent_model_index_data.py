"""
QPersistentModelIndexData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qabstractitemmodel_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QPersistentModelIndexData to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QList, QMultiHash

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QModelIndex
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QModelIndex = WAIT['QModelIndex']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPersistentModelIndexData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPersistentModelIndexData: a plain Python object
  standing in front of one C++ QPersistentModelIndexData.

  C++ hands a QPersistentModelIndexData around as a copy, so every C++
  QPersistentModelIndexData behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QPersistentModelIndexData that has a ritual and that
  Python can call so far, 2 names in all: 'create', 'destroy'. It can be made
  from Python, in 3 ways; see '__init__'. The data members of Qt's
  QPersistentModelIndexData that Python can read are attributes, 2 in all:
  'index', 'ref'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPersistentModelIndexData::~QPersistentModelIndexData()': the
    destructor: Python removes its C++ QPersistentModelIndexData by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QPersistentModelIndexData is created at the first use, not by
    'QPersistentModelIndexData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPersistentModelIndexData back gives a copy the
    ritual made for Python, in a new cute QPersistentModelIndexData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QModelIndex)
  def create(index: QModelIndex) -> Optional[QPersistentModelIndexData]:
    """
    Calls Qt's 'QPersistentModelIndexData
    *QPersistentModelIndexData::create(const QModelIndex &index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpersistentmodelindexdata.html#create

    Parameters
    ----------

    index : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    Returns
    -------

    Optional[QPersistentModelIndexData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPersistentModelIndexData *QPersistentModelIndexData::create(const
    #      QModelIndex &index)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN25QPersistentModelIndexData6createERK11QModelIndex',
        CuteMixin._valueOf(index),
    )
    return QPersistentModelIndexData._cuteAt(address)

  @staticmethod
  @overload(THIS)
  @overload(NoneType)
  def destroy(data: Optional[QPersistentModelIndexData]) -> None:
    """
    Calls Qt's 'void
    QPersistentModelIndexData::destroy(QPersistentModelIndexData *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpersistentmodelindexdata.html#destroy

    Parameters
    ----------

    data : Optional[QPersistentModelIndexData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QPersistentModelIndexData::destroy(QPersistentModelIndexData
    #      *data)
    Rituals.callFrom(
        'QtCore', 'ritual_ZN25QPersistentModelIndexData7destroyEPS_',
        CuteMixin._addressOf(data),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPersistentModelIndexData'

  #  What C++ makes a QPersistentModelIndexData of, unasked, where a
  #  QPersistentModelIndexData is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QPersistentModelIndexData is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QModelIndex',)

  #  Qt's '~QPersistentModelIndexData()'. Naming it makes this a value class:
  #  Python owns every C++ QPersistentModelIndexData behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN25QPersistentModelIndexDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPersistentModelIndexData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  index = Field()
  ref = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @index.GET
  def _getIndex(self) -> QModelIndex:
    """
    Reads Qt's data member 'QModelIndex QPersistentModelIndexData::index' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QPersistentModelIndexData. It keeps this object
    alive while it is held.
    """
    #  reads the data member QModelIndex QPersistentModelIndexData::index
    address = self.uglySide.call(
        'ritual_get_25QPersistentModelIndexData5index',
    )
    from . import QModelIndex
    return QModelIndex._cuteInside(address, self)

  @ref.GET
  def _getRef(self) -> QAtomicInt:
    """
    Reads Qt's data member 'QAtomicInt QPersistentModelIndexData::ref' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QPersistentModelIndexData. It keeps this object
    alive while it is held.
    """
    #  reads the data member QAtomicInt QPersistentModelIndexData::ref
    address = self.uglySide.call(
        'ritual_get_25QPersistentModelIndexData3ref',
    )
    from . import QAtomicInt
    return QAtomicInt._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @index.SET
  def _setIndex(self, value: QModelIndex) -> None:
    """
    Writes Qt's data member 'QModelIndex QPersistentModelIndexData::index'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QModelIndex
    if not isinstance(value, QModelIndex):
      raise TypeException('index', value, QModelIndex)
    #  writes the data member QModelIndex QPersistentModelIndexData::index
    self.uglySide.call(
        'ritual_set_25QPersistentModelIndexData5index', self._valueOf(value),
    )

  @ref.SET
  def _setRef(self, value: QAtomicInt) -> None:
    """
    Writes Qt's data member 'QAtomicInt QPersistentModelIndexData::ref'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QAtomicInt
    if not isinstance(value, QAtomicInt):
      raise TypeException('ref', value, QAtomicInt)
    #  writes the data member QAtomicInt QPersistentModelIndexData::ref
    self.uglySide.call(
        'ritual_set_25QPersistentModelIndexData3ref', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPersistentModelIndexData:
    """
    Gives a new QPersistentModelIndexData made by Qt's copy constructor: a
    C++ QPersistentModelIndexData of its own, which Python owns, holding what
    this one holds.
    """
    return QPersistentModelIndexData(self)

  def __deepcopy__(self, memo: dict) -> QPersistentModelIndexData:
    """As '__copy__': C++ copies a QPersistentModelIndexData whole."""
    return QPersistentModelIndexData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QPersistentModelIndexData::QPersistentModelIndexData()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpersistentmodelindexdata.html
    """
    #  QPersistentModelIndexData::QPersistentModelIndexData()
    self._noteCreation(QPersistentModelIndexData, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN25QPersistentModelIndexDataC1Ev',
    ))

  @overload(QModelIndex)
  def __init__(self, idx: QModelIndex) -> None:
    """
    Notes what was given, for Qt's
    'QPersistentModelIndexData::QPersistentModelIndexData(const QModelIndex
    &idx)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpersistentmodelindexdata.html

    Parameters
    ----------

    idx : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  QPersistentModelIndexData::QPersistentModelIndexData(const QModelIndex
    #      &idx)
    self._noteCreation(QPersistentModelIndexData, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN25QPersistentModelIndexDataC1ERK11QModelIndex',
        self._valueOf(idx),
    ))

  @overload(THIS)
  def __init__(self, other: QPersistentModelIndexData) -> None:
    """
    Notes what was given, for Qt's
    'QPersistentModelIndexData::QPersistentModelIndexData(const
    QPersistentModelIndexData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpersistentmodelindexdata.html

    Parameters
    ----------

    other : QPersistentModelIndexData
      Passed on as a value: Qt reads the C++ QPersistentModelIndexData, which
      stays Python's own.
    """
    #  QPersistentModelIndexData::QPersistentModelIndexData(const
    #      QPersistentModelIndexData &other)
    self._noteCreation(QPersistentModelIndexData, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN25QPersistentModelIndexDataC1ERKS_',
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


#  Qt's 'QList<QPersistentModelIndexData *>': the list of
#  QPersistentModelIndexData, which 'QList[QPersistentModelIndexData]' gives.
#  It is made here, so that there is one as soon as there can be a
#  QPersistentModelIndexData.
QList.createSpecialization(
    QPersistentModelIndexData, 'address',
    make='ritual_list_make_QPersistentModelIndexData_ptr',
    add='ritual_list_add_QPersistentModelIndexData_ptr',
    size='ritual_list_size_QPersistentModelIndexData_ptr',
    at='ritual_list_at_QPersistentModelIndexData_ptr',
    drop='ritual_list_drop_QPersistentModelIndexData_ptr',
)


#  Qt's 'QMultiHash<QtPrivate::QModelIndexWrapper, QPersistentModelIndexData
#  *>', which 'QMultiHash[QtPrivate.QModelIndexWrapper,
#  QPersistentModelIndexData]' gives. It is completed here, in the file of
#  the class whose rituals it has.
from . import QtPrivate
QMultiHash.createSpecialization(
    QtPrivate.QModelIndexWrapper, QPersistentModelIndexData, 'address',
    keyCrossing='value',
    make='ritual_map_make_QMultiHash_QtPrivate__QModelIndexWrapper_QPersistentModelIndexData_ptr',
    put='ritual_map_put_QMultiHash_QtPrivate__QModelIndexWrapper_QPersistentModelIndexData_ptr',
    size='ritual_map_size_QMultiHash_QtPrivate__QModelIndexWrapper_QPersistentModelIndexData_ptr',
    key='ritual_map_key_QMultiHash_QtPrivate__QModelIndexWrapper_QPersistentModelIndexData_ptr',
    value='ritual_map_value_QMultiHash_QtPrivate__QModelIndexWrapper_QPersistentModelIndexData_ptr',
    has='ritual_map_has_QMultiHash_QtPrivate__QModelIndexWrapper_QPersistentModelIndexData_ptr',
    get='ritual_map_get_QMultiHash_QtPrivate__QModelIndexWrapper_QPersistentModelIndexData_ptr',
    drop='ritual_map_drop_QMultiHash_QtPrivate__QModelIndexWrapper_QPersistentModelIndexData_ptr',
)
