"""
QQmlAdaptorModelEngineData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlModels/6.12.0/QtQmlModels/private/qqmladaptormodelenginedata_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQmlAdaptorModelEngineData to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QMetaObjectBuilder
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QMetaObjectBuilder = WAIT['QMetaObjectBuilder']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlAdaptorModelEngineData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlAdaptorModelEngineData: a plain Python object
  standing in front of one C++ QQmlAdaptorModelEngineData.

  C++ hands a QQmlAdaptorModelEngineData around as a copy, so every C++
  QQmlAdaptorModelEngineData behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QQmlAdaptorModelEngineData that has a ritual and
  that Python can call so far, 1 name in all: 'addProperty'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QQmlAdaptorModelEngineData that Python can read are attributes, 2 in all:
  'v4', 'listItemProto'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlAdaptorModelEngineData::~QQmlAdaptorModelEngineData()': the
    destructor: Python removes its C++ QQmlAdaptorModelEngineData by it, and
    has no other use for it.

  What has no ritual
  ------------------

  4 of the 7 functions Qt declares: 3 leans on 'QQmlDelegateModelItemObject;
  1 a template.

  What to expect
  --------------

  - The C++ QQmlAdaptorModelEngineData is created at the first use, not by
    'QQmlAdaptorModelEngineData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlAdaptorModelEngineData back gives a copy the
    ritual made for Python, in a new cute QQmlAdaptorModelEngineData.
  - Each name of Qt's QQmlAdaptorModelEngineData that has no cute function
    yet, 'get', 'get_index', 'setModelDataType', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QMetaObjectBuilder, int, QByteArray, QByteArray, bool)
  @overload(NoneType, int, QByteArray, QByteArray, bool)
  def addProperty(
      builder: Optional[QMetaObjectBuilder],
      propertyId: int,
      propertyName: QByteArray,
      propertyType: QByteArray,
      isWritable: bool,
  ) -> None:
    """
    Calls Qt's 'void
    QQmlAdaptorModelEngineData::addProperty(QMetaObjectBuilder *builder, int
    propertyId, const QByteArray &propertyName, const QByteArray
    &propertyType, bool isWritable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmladaptormodelenginedata.html#addProperty

    Parameters
    ----------

    builder : Optional[QMetaObjectBuilder]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    propertyId : int
      Passed on as it is.

    propertyName : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    propertyType : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    isWritable : bool
      Passed on as it is.
    """
    #  void QQmlAdaptorModelEngineData::addProperty(QMetaObjectBuilder
    #      *builder, int propertyId, const QByteArray &propertyName, const
    #      QByteArray &propertyType, bool isWritable)
    Rituals.callFrom(
        'QtQmlModels',
        'ritual_ZN26QQmlAdaptorModelEngineData11addPropertyEP18QMetaObjectB'
        'uilderiRK10QByteArrayS4_b',
        CuteMixin._addressOf(builder), propertyId,
        CuteMixin._valueOf(propertyName), CuteMixin._valueOf(propertyType),
        isWritable,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlAdaptorModelEngineData'

  #  Qt's '~QQmlAdaptorModelEngineData()'. Naming it makes this a value
  #  class: Python owns every C++ QQmlAdaptorModelEngineData behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QQmlAdaptorModelEngineDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlAdaptorModelEngineData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  v4 = Field()
  listItemProto = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @v4.GET
  def _getV4(self) -> Optional[QV4.ExecutionEngine]:
    """
    Reads Qt's data member 'QV4::ExecutionEngine *
    QQmlAdaptorModelEngineData::v4'.
    """
    #  reads the data member QV4::ExecutionEngine *
    #      QQmlAdaptorModelEngineData::v4
    address = self.uglySide.call(
        'ritual_get_26QQmlAdaptorModelEngineData2v4',
    )
    return QV4.ExecutionEngine._cuteAt(address)

  @listItemProto.GET
  def _getListItemProto(self) -> QV4.PersistentValue:
    """
    Reads Qt's data member 'QV4::PersistentValue
    QQmlAdaptorModelEngineData::listItemProto' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlAdaptorModelEngineData. It keeps this object alive while it is held.
    """
    #  reads the data member QV4::PersistentValue
    #      QQmlAdaptorModelEngineData::listItemProto
    address = self.uglySide.call(
        'ritual_get_26QQmlAdaptorModelEngineData13listItemProto',
    )
    return QV4.PersistentValue._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @v4.SET
  def _setV4(self, value: QV4.ExecutionEngine) -> None:
    """
    Writes Qt's data member 'QV4::ExecutionEngine *
    QQmlAdaptorModelEngineData::v4'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.ExecutionEngine, NoneType)):
      raise TypeException('v4', value, QV4.ExecutionEngine, NoneType)
    #  writes the data member QV4::ExecutionEngine *
    #      QQmlAdaptorModelEngineData::v4
    self.uglySide.call(
        'ritual_set_26QQmlAdaptorModelEngineData2v4', self._addressOf(value),
    )

  @listItemProto.SET
  def _setListItemProto(self, value: QV4.PersistentValue) -> None:
    """
    Writes Qt's data member 'QV4::PersistentValue
    QQmlAdaptorModelEngineData::listItemProto'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.PersistentValue):
      raise TypeException('listItemProto', value, QV4.PersistentValue)
    #  writes the data member QV4::PersistentValue
    #      QQmlAdaptorModelEngineData::listItemProto
    self.uglySide.call(
        'ritual_set_26QQmlAdaptorModelEngineData13listItemProto',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlAdaptorModelEngineData:
    """
    Gives a new QQmlAdaptorModelEngineData made by Qt's copy constructor: a
    C++ QQmlAdaptorModelEngineData of its own, which Python owns, holding
    what this one holds.
    """
    return QQmlAdaptorModelEngineData(self)

  def __deepcopy__(self, memo: dict) -> QQmlAdaptorModelEngineData:
    """As '__copy__': C++ copies a QQmlAdaptorModelEngineData whole."""
    return QQmlAdaptorModelEngineData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QQmlAdaptorModelEngineData) -> None:
    """
    Notes what was given, for Qt's
    'QQmlAdaptorModelEngineData::QQmlAdaptorModelEngineData(const
    QQmlAdaptorModelEngineData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmladaptormodelenginedata.html

    Parameters
    ----------

    other : QQmlAdaptorModelEngineData
      Passed on as a value: Qt reads the C++ QQmlAdaptorModelEngineData,
      which stays Python's own.
    """
    #  QQmlAdaptorModelEngineData::QQmlAdaptorModelEngineData(const
    #      QQmlAdaptorModelEngineData &other)
    self._noteCreation(QQmlAdaptorModelEngineData, lambda: Rituals.callFrom(
        'QtQmlModels', 'ritual_ZN26QQmlAdaptorModelEngineDataC1ERKS_',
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

  @staticmethod
  def get(*__, **_) -> Never:
    """
    Qt's 'QQmlAdaptorModelEngineData
    *QQmlAdaptorModelEngineData::get(QV4::ExecutionEngine *engine)': leans on
    'QQmlDelegateModelItemObject::static_vtbl', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQmlAdaptorModelEngineData.get' has no cute function yet. Qt's "
        "'QQmlAdaptorModelEngineData "
        "*QQmlAdaptorModelEngineData::get(QV4::ExecutionEngine *engine)': "
        "leans on 'QQmlDelegateModelItemObject::static_vtbl', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def get_index(*__, **_) -> Never:
    """
    Qt's 'QV4::ReturnedValue QQmlAdaptorModelEngineData::get_index(const
    QV4::FunctionObject *f, const QV4::Value *thisObject, const QV4::Value
    *a2, int a3)': leans on 'QQmlDelegateModelItemObject::static_vtbl', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QQmlAdaptorModelEngineData.get_index' has no cute function yet. "
        "Qt's 'QV4::ReturnedValue "
        "QQmlAdaptorModelEngineData::get_index(const QV4::FunctionObject "
        "*f, const QV4::Value *thisObject, const QV4::Value *a2, int a3)': "
        "leans on 'QQmlDelegateModelItemObject::static_vtbl', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def setModelDataType(*__, **_) -> Never:
    """
    Qt's 'QQmlAdaptorModelEngineData::setModelDataType': a template: a
    pattern and no single function.
    """
    raise NotImplementedError(
        "'QQmlAdaptorModelEngineData.setModelDataType' has no cute function "
        "yet. Qt's 'QQmlAdaptorModelEngineData::setModelDataType': a "
        "template: a pattern and no single function.")
