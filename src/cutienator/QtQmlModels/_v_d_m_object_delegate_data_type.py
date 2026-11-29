"""
VDMObjectDelegateDataType binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlModels/6.12.0/QtQmlModels/private/qqmldmobjectdata_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means VDMObjectDelegateDataType to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QVariant
  from . import QQmlAdaptorModel
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlAdaptorModel = WAIT['QQmlAdaptorModel']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class VDMObjectDelegateDataType(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's VDMObjectDelegateDataType: a plain Python object
  standing in front of one C++ VDMObjectDelegateDataType.

  C++ hands a VDMObjectDelegateDataType around as a copy, so every C++
  VDMObjectDelegateDataType behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's VDMObjectDelegateDataType that has a ritual and that
  Python can call so far, 4 names in all: 'rowCount', 'columnCount', 'value',
  'cleanup'. None can be made from Python: one comes out of a function of
  another class that gives one back. The data members of Qt's
  VDMObjectDelegateDataType that Python can read are attributes, 4 in all:
  'model', 'propertyOffset', 'signalOffset', 'shared'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'VDMObjectDelegateDataType::~VDMObjectDelegateDataType()': the
    destructor: Python removes its C++ VDMObjectDelegateDataType by it, and
    has no other use for it.

  What has no ritual
  ------------------

  5 of the 10 functions Qt declares: 5 leans on 'QQmlDMObjectData.

  What to expect
  --------------

  - The C++ VDMObjectDelegateDataType is created at the first use, not by
    'VDMObjectDelegateDataType(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a VDMObjectDelegateDataType back gives a copy the
    ritual made for Python, in a new cute VDMObjectDelegateDataType.
  - Each name of Qt's VDMObjectDelegateDataType that has no cute function
    yet, '__init__', 'initializeMetaObject', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'VDMObjectDelegateDataType'

  #  Qt's '~VDMObjectDelegateDataType()'. Naming it makes this a value class:
  #  Python owns every C++ VDMObjectDelegateDataType behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN25VDMObjectDelegateDataTypeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's VDMObjectDelegateDataType, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  model = Field()
  propertyOffset = Field()
  signalOffset = Field()
  shared = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @model.GET
  def _getModel(self) -> Optional[QQmlAdaptorModel]:
    """
    Reads Qt's data member 'QQmlAdaptorModel *
    VDMObjectDelegateDataType::model'.
    """
    #  reads the data member QQmlAdaptorModel *
    #      VDMObjectDelegateDataType::model
    address = self.uglySide.call(
        'ritual_get_25VDMObjectDelegateDataType5model',
    )
    from . import QQmlAdaptorModel
    return QQmlAdaptorModel._cuteAt(address)

  @propertyOffset.GET
  def _getPropertyOffset(self) -> int:
    """
    Reads Qt's data member 'int VDMObjectDelegateDataType::propertyOffset'.
    """
    #  reads the data member int VDMObjectDelegateDataType::propertyOffset
    return self.uglySide.call(
        'ritual_get_25VDMObjectDelegateDataType14propertyOffset',
    )

  @signalOffset.GET
  def _getSignalOffset(self) -> int:
    """
    Reads Qt's data member 'int VDMObjectDelegateDataType::signalOffset'.
    """
    #  reads the data member int VDMObjectDelegateDataType::signalOffset
    return self.uglySide.call(
        'ritual_get_25VDMObjectDelegateDataType12signalOffset',
    )

  @shared.GET
  def _getShared(self) -> bool:
    """
    Reads Qt's data member 'bool VDMObjectDelegateDataType::shared'.
    """
    #  reads the data member bool VDMObjectDelegateDataType::shared
    return self.uglySide.call(
        'ritual_get_25VDMObjectDelegateDataType6shared',
    )

  @overload(QQmlAdaptorModel)
  def rowCount(self, model: QQmlAdaptorModel) -> int:
    """
    Calls Qt's 'int VDMObjectDelegateDataType::rowCount(const
    QQmlAdaptorModel &model) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/vdmobjectdelegatedatatype.html#rowCount

    Parameters
    ----------

    model : QQmlAdaptorModel
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  int VDMObjectDelegateDataType::rowCount(const QQmlAdaptorModel &model)
    #      const
    return self.uglySide.call(
        'ritual_ZNK25VDMObjectDelegateDataType8rowCountERK16QQmlAdaptorMode'
        'l',
        self._addressOf(model),
    )

  @overload(QQmlAdaptorModel)
  def columnCount(self, parent: QQmlAdaptorModel) -> int:
    """
    Calls Qt's 'int VDMObjectDelegateDataType::columnCount(const
    QQmlAdaptorModel &a0) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/vdmobjectdelegatedatatype.html#columnCount

    Parameters
    ----------

    parent : QQmlAdaptorModel
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  int VDMObjectDelegateDataType::columnCount(const QQmlAdaptorModel &a0)
    #      const
    return self.uglySide.call(
        'ritual_ZNK25VDMObjectDelegateDataType11columnCountERK16QQmlAdaptor'
        'Model',
        self._addressOf(parent),
    )

  @overload(QQmlAdaptorModel, int, str)
  def value(
      self,
      model: QQmlAdaptorModel,
      index: int,
      role: str,
  ) -> QVariant:
    """
    Calls Qt's 'QVariant VDMObjectDelegateDataType::value(const
    QQmlAdaptorModel &model, int index, const QString &role) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/vdmobjectdelegatedatatype.html#value

    Parameters
    ----------

    model : QQmlAdaptorModel
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    index : int
      Passed on as it is.

    role : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant VDMObjectDelegateDataType::value(const QQmlAdaptorModel
    #      &model, int index, const QString &role) const
    address = self.uglySide.call(
        'ritual_ZNK25VDMObjectDelegateDataType5valueERK16QQmlAdaptorModeliR'
        'K7QString',
        self._addressOf(model), index, role,
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @model.SET
  def _setModel(self, value: QQmlAdaptorModel) -> None:
    """
    Writes Qt's data member 'QQmlAdaptorModel *
    VDMObjectDelegateDataType::model'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQmlAdaptorModel
    if not isinstance(value, (QQmlAdaptorModel, NoneType)):
      raise TypeException('model', value, QQmlAdaptorModel, NoneType)
    #  writes the data member QQmlAdaptorModel *
    #      VDMObjectDelegateDataType::model
    self.uglySide.call(
        'ritual_set_25VDMObjectDelegateDataType5model',
        self._addressOf(value),
    )

  @propertyOffset.SET
  def _setPropertyOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'int VDMObjectDelegateDataType::propertyOffset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('propertyOffset', value, int)
    #  writes the data member int VDMObjectDelegateDataType::propertyOffset
    self.uglySide.call(
        'ritual_set_25VDMObjectDelegateDataType14propertyOffset', value,
    )

  @signalOffset.SET
  def _setSignalOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'int VDMObjectDelegateDataType::signalOffset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('signalOffset', value, int)
    #  writes the data member int VDMObjectDelegateDataType::signalOffset
    self.uglySide.call(
        'ritual_set_25VDMObjectDelegateDataType12signalOffset', value,
    )

  @shared.SET
  def _setShared(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool VDMObjectDelegateDataType::shared'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('shared', value, bool)
    #  writes the data member bool VDMObjectDelegateDataType::shared
    self.uglySide.call(
        'ritual_set_25VDMObjectDelegateDataType6shared', value,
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
    - Qt's
      'VDMObjectDelegateDataType::VDMObjectDelegateDataType(QQmlAdaptorModel
      *model)': leans on 'QQmlDMObjectData::modelDataChanged()', which Qt's
      source does not mark for use from outside Qt and has no code for that
      could be taken.
    - Qt's 'VDMObjectDelegateDataType::VDMObjectDelegateDataType(const
      VDMObjectDelegateDataType &type)': leans on
      'QQmlDMObjectData::modelDataChanged()', which Qt's source does not mark
      for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'VDMObjectDelegateDataType.__init__' has no cute function yet. "
        "Qt's "
        "'VDMObjectDelegateDataType::VDMObjectDelegateDataType(QQmlAdaptorMo"
        "del *model)': leans on 'QQmlDMObjectData::modelDataChanged()', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken. Qt's "
        "'VDMObjectDelegateDataType::VDMObjectDelegateDataType(const "
        "VDMObjectDelegateDataType &type)': leans on "
        "'QQmlDMObjectData::modelDataChanged()', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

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

  @overload(QQmlAdaptorModel)
  def cleanup(self, a0: QQmlAdaptorModel) -> None:
    """
    Calls Qt's 'void VDMObjectDelegateDataType::cleanup(QQmlAdaptorModel &a0)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/vdmobjectdelegatedatatype.html#cleanup

    Parameters
    ----------

    a0 : QQmlAdaptorModel
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void VDMObjectDelegateDataType::cleanup(QQmlAdaptorModel &a0) const
    self.uglySide.call(
        'ritual_ZNK25VDMObjectDelegateDataType7cleanupER16QQmlAdaptorModel',
        self._addressOf(a0),
    )

  @staticmethod
  def initializeMetaObject(*__, **_) -> Never:
    """
    Qt's 'void VDMObjectDelegateDataType::initializeMetaObject()': leans on
    'QQmlDMObjectData::staticMetaObject', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'VDMObjectDelegateDataType.initializeMetaObject' has no cute "
        "function yet. Qt's 'void "
        "VDMObjectDelegateDataType::initializeMetaObject()': leans on "
        "'QQmlDMObjectData::staticMetaObject', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")
