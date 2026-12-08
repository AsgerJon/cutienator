"""
ModelNodeMetaObject binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlModels/6.12.0/QtQmlModels/private/qqmllistmodel_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means ModelNodeMetaObject to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
import builtins
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QMetaObject
from ..QtQml import QQmlOpenMetaObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ModelNodeMetaObject(QQmlOpenMetaObject):
  """
  The cute side of Qt's ModelNodeMetaObject: a plain Python object standing
  in front of one C++ ModelNodeMetaObject.

  It is built on the cute 'QQmlOpenMetaObject', as Qt's ModelNodeMetaObject
  is built on Qt's QQmlOpenMetaObject, and has everything that class has.

  C++ hands a ModelNodeMetaObject around as a copy, so every C++
  ModelNodeMetaObject behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's ModelNodeMetaObject that has a ritual and that
  Python can call so far, 7 names in all: 'toDynamicMetaObject', 'get',
  'updateValues', 'initialized', 'propertyWritten', 'emitDirectNotifies',
  'initialize'. None can be made from Python: one comes out of a function of
  another class that gives one back. The data members of Qt's
  ModelNodeMetaObject that Python can read are attributes, 4 in all:
  'm_enabled', 'm_model', 'm_elementIndex', 'm_initialized'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'ModelNodeMetaObject::~ModelNodeMetaObject()': the destructor:
    Python removes its C++ ModelNodeMetaObject by it, and has no other use
    for it.

  What has no ritual
  ------------------

  2 of the 11 functions Qt declares: 2 leans on 'ModelNodeMetaObject.

  What to expect
  --------------

  - The C++ ModelNodeMetaObject is created at the first use, not by
    'ModelNodeMetaObject(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a ModelNodeMetaObject back gives a copy the ritual made
    for Python, in a new cute ModelNodeMetaObject.
  - Each name of Qt's ModelNodeMetaObject that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QObject)
  @overload(NoneType)
  def get(obj: Optional[QObject]) -> Optional[ModelNodeMetaObject]:
    """
    Calls Qt's 'ModelNodeMetaObject *ModelNodeMetaObject::get(QObject *obj)'.

    Qt's own words: https://doc.qt.io/qt-6/modelnodemetaobject.html#get

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[ModelNodeMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ModelNodeMetaObject *ModelNodeMetaObject::get(QObject *obj)
    address = Rituals.callFrom(
        'QtQmlModels', 'ritual_ZN19ModelNodeMetaObject3getEP7QObject',
        CuteMixin._addressOf(obj, 'QObject'),
    )
    return ModelNodeMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'ModelNodeMetaObject'

  #  A C++ ModelNodeMetaObject Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_ModelNodeMetaObject'

  #  Qt's '~ModelNodeMetaObject()'. Naming it makes this a value class:
  #  Python owns every C++ ModelNodeMetaObject behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19ModelNodeMetaObjectD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's ModelNodeMetaObject, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_enabled = Field()
  m_model = Field()
  m_elementIndex = Field()
  m_initialized = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_enabled.GET
  def _getM_enabled(self) -> bool:
    """
    Reads Qt's data member 'bool ModelNodeMetaObject::m_enabled'.
    """
    #  reads the data member bool ModelNodeMetaObject::m_enabled
    return self.uglySide.call('ritual_get_19ModelNodeMetaObject9m_enabled')

  @m_model.GET
  def _getM_model(self) -> Optional[QQmlListModel]:
    """
    Reads Qt's data member 'QQmlListModel * ModelNodeMetaObject::m_model'.
    """
    #  reads the data member QQmlListModel * ModelNodeMetaObject::m_model
    address = self.uglySide.call('ritual_get_19ModelNodeMetaObject7m_model')
    from . import QQmlListModel
    return QQmlListModel._cuteAt(address)

  @m_elementIndex.GET
  def _getM_elementIndex(self) -> int:
    """
    Reads Qt's data member 'int ModelNodeMetaObject::m_elementIndex'.
    """
    #  reads the data member int ModelNodeMetaObject::m_elementIndex
    return self.uglySide.call(
        'ritual_get_19ModelNodeMetaObject14m_elementIndex',
    )

  @m_initialized.GET
  def _getM_initialized(self) -> bool:
    """
    Reads Qt's data member 'bool ModelNodeMetaObject::m_initialized'.
    """
    #  reads the data member bool ModelNodeMetaObject::m_initialized
    return self.uglySide.call(
        'ritual_get_19ModelNodeMetaObject13m_initialized',
    )

  def initialized(self) -> bool:
    """
    Calls Qt's 'bool ModelNodeMetaObject::initialized() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/modelnodemetaobject.html#initialized
    """
    #  bool ModelNodeMetaObject::initialized() const
    return self.uglySide.call(
        'ritual_ZNK19ModelNodeMetaObject11initializedEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_enabled.SET
  def _setM_enabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool ModelNodeMetaObject::m_enabled'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_enabled', value, bool)
    #  writes the data member bool ModelNodeMetaObject::m_enabled
    self.uglySide.call('ritual_set_19ModelNodeMetaObject9m_enabled', value)

  @m_model.SET
  def _setM_model(self, value: QQmlListModel) -> None:
    """
    Writes Qt's data member 'QQmlListModel * ModelNodeMetaObject::m_model'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQmlListModel
    if not isinstance(value, (QQmlListModel, NoneType)):
      raise TypeException('m_model', value, QQmlListModel, NoneType)
    #  writes the data member QQmlListModel * ModelNodeMetaObject::m_model
    self.uglySide.call(
        'ritual_set_19ModelNodeMetaObject7m_model', self._addressOf(value),
    )

  @m_elementIndex.SET
  def _setM_elementIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int ModelNodeMetaObject::m_elementIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_elementIndex', value, int)
    #  writes the data member int ModelNodeMetaObject::m_elementIndex
    self.uglySide.call(
        'ritual_set_19ModelNodeMetaObject14m_elementIndex', value,
    )

  @m_initialized.SET
  def _setM_initialized(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool ModelNodeMetaObject::m_initialized'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_initialized', value, bool)
    #  writes the data member bool ModelNodeMetaObject::m_initialized
    self.uglySide.call(
        'ritual_set_19ModelNodeMetaObject13m_initialized', value,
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
    - Qt's 'ModelNodeMetaObject::ModelNodeMetaObject(QObject *object,
      QQmlListModel *model, int elementIndex)': leans on
      'ModelNodeMetaObject::toDynamicMetaObject(QObject*)', which Qt's source
      does not mark for use from outside Qt and has no code for that could be
      taken.
    - Qt's 'ModelNodeMetaObject::ModelNodeMetaObject(const
      ModelNodeMetaObject &other)': leans on
      'ModelNodeMetaObject::toDynamicMetaObject(QObject*)', which Qt's source
      does not mark for use from outside Qt and has no code for that could be
      taken.
    """
    raise NotImplementedError(
        "'ModelNodeMetaObject.__init__' has no cute function yet. Qt's "
        "'ModelNodeMetaObject::ModelNodeMetaObject(QObject *object, "
        "QQmlListModel *model, int elementIndex)': leans on "
        "'ModelNodeMetaObject::toDynamicMetaObject(QObject*)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken. Qt's "
        "'ModelNodeMetaObject::ModelNodeMetaObject(const "
        "ModelNodeMetaObject &other)': leans on "
        "'ModelNodeMetaObject::toDynamicMetaObject(QObject*)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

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

  @overload(QObject)
  @overload(NoneType)
  def toDynamicMetaObject(
      self,
      object: Optional[QObject],
  ) -> Optional[QMetaObject]:
    """
    Calls Qt's 'QMetaObject *ModelNodeMetaObject::toDynamicMetaObject(QObject
    *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/modelnodemetaobject.html#toDynamicMetaObject

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QMetaObject *ModelNodeMetaObject::toDynamicMetaObject(QObject *object)
    address = self.uglySide.call(
        'ritual_ZN19ModelNodeMetaObject19toDynamicMetaObjectEP7QObject',
        self._addressOf(object, 'QObject'),
    )
    return QMetaObject._cuteAt(address)

  @overload()
  def updateValues(self) -> None:
    """
    Calls Qt's 'void ModelNodeMetaObject::updateValues()'.

    Qt's own words:
    https://doc.qt.io/qt-6/modelnodemetaobject.html#updateValues
    """
    #  void ModelNodeMetaObject::updateValues()
    self.uglySide.call('ritual_ZN19ModelNodeMetaObject12updateValuesEv')

  @overload(QList[int])
  def updateValues(self, roles: QList[int]) -> None:
    """
    Calls Qt's 'void ModelNodeMetaObject::updateValues(const QList<int>
    &roles)'.

    Qt's own words:
    https://doc.qt.io/qt-6/modelnodemetaobject.html#updateValues

    Parameters
    ----------

    roles : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void ModelNodeMetaObject::updateValues(const QList<int> &roles)
    self.uglySide.call(
        'ritual_ZN19ModelNodeMetaObject12updateValuesERK5QListIiE',
        self._valueOf(roles),
    )

  @overload(int)
  def propertyWritten(self, index: int) -> None:
    """
    Calls Qt's 'void ModelNodeMetaObject::propertyWritten(int index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/modelnodemetaobject.html#propertyWritten

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void ModelNodeMetaObject::propertyWritten(int index)
    self.uglySide.call(
        'ritual_ZN19ModelNodeMetaObject15propertyWrittenEi', index,
    )

  @overload(builtins.object, int)
  def emitDirectNotifies(self, changedRoles: object, roleCount: int) -> None:
    """
    Calls Qt's 'void ModelNodeMetaObject::emitDirectNotifies(const int
    *changedRoles, int roleCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/modelnodemetaobject.html#emitDirectNotifies

    Parameters
    ----------

    changedRoles : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    roleCount : int
      Passed on as it is.
    """
    #  void ModelNodeMetaObject::emitDirectNotifies(const int *changedRoles,
    #      int roleCount)
    changedRoles = self._memoryOf(changedRoles, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN19ModelNodeMetaObject18emitDirectNotifiesEPKii',
        changedRoles[0], roleCount,
    )

  def initialize(self) -> None:
    """
    Calls Qt's 'void ModelNodeMetaObject::initialize()'.

    Qt's own words:
    https://doc.qt.io/qt-6/modelnodemetaobject.html#initialize
    """
    #  void ModelNodeMetaObject::initialize()
    self.uglySide.call('ritual_ZN19ModelNodeMetaObject10initializeEv')
