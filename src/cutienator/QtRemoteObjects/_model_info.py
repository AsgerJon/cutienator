"""
ModelInfo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/qremoteobjectsource.h, Qt 6.12.0. Changes made here are
#  lost, save '_setRoles', written by hand on 2026-12-15, and
#  kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ModelInfo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's ModelInfo: a plain Python object standing in front of
  one C++ ModelInfo.

  C++ hands a ModelInfo around as a copy, so every C++ ModelInfo behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's ModelInfo yet. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's ModelInfo that Python can read are
  attributes, 3 in all: 'ptr', 'name', 'roles'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'ModelInfo::~ModelInfo()': the destructor: Python removes its C++
    ModelInfo by it, and has no other use for it.

  What to expect
  --------------

  - The C++ ModelInfo is created by 'ModelInfo(...)' at once where it is
    handed a cute object, a list, a map or memory, which Qt reads as it is
    then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a ModelInfo back gives a copy the ritual made for
    Python, in a new cute ModelInfo.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'ModelInfo'

  #  Qt's '~ModelInfo()'. Naming it makes this a value class: Python owns
  #  every C++ ModelInfo behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9ModelInfoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's ModelInfo, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  ptr = Field()
  name = Field()
  roles = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ptr.GET
  def _getPtr(self) -> Optional[QAbstractItemModel]:
    """
    Reads Qt's data member 'QAbstractItemModel * ModelInfo::ptr'.
    """
    #  reads the data member QAbstractItemModel * ModelInfo::ptr
    address = self.uglySide.call('ritual_get_9ModelInfo3ptr')
    from ..QtCore import QAbstractItemModel
    return QAbstractItemModel._cuteAt(address)

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString ModelInfo::name'.
    """
    #  reads the data member QString ModelInfo::name
    return self.uglySide.call('ritual_get_9ModelInfo4name')

  @roles.GET
  def _getRoles(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray ModelInfo::roles' in place: what it
    gives stands for the member itself, and a change made through it changes
    this ModelInfo. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray ModelInfo::roles
    address = self.uglySide.call('ritual_get_9ModelInfo5roles')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ptr.SET
  def _setPtr(self, value: QAbstractItemModel) -> None:
    """
    Writes Qt's data member 'QAbstractItemModel * ModelInfo::ptr'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QAbstractItemModel
    if not isinstance(value, (QAbstractItemModel, NoneType)):
      raise TypeException('ptr', value, QAbstractItemModel, NoneType)
    #  writes the data member QAbstractItemModel * ModelInfo::ptr
    self.uglySide.call('ritual_set_9ModelInfo3ptr', self._addressOf(value))

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString ModelInfo::name'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString ModelInfo::name
    self.uglySide.call('ritual_set_9ModelInfo4name', value)

  @roles.SET
  def _setRoles(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray ModelInfo::roles'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    from ..cute import BytesLike
    value = BytesLike.fit(QByteArray, value)
    if not isinstance(value, QByteArray):
      raise TypeException('roles', value, QByteArray)
    #  writes the data member QByteArray ModelInfo::roles
    self.uglySide.call('ritual_set_9ModelInfo5roles', self._valueOf(value))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ModelInfo:
    """
    Gives a new ModelInfo made by Qt's copy constructor: a C++ ModelInfo of
    its own, which Python owns, holding what this one holds.
    """
    return ModelInfo(self)

  def __deepcopy__(self, memo: dict) -> ModelInfo:
    """As '__copy__': C++ copies a ModelInfo whole."""
    return ModelInfo(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'ModelInfo::ModelInfo()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/modelinfo.html#ModelInfo
    """
    #  ModelInfo::ModelInfo()
    self._noteCreation(ModelInfo, lambda: Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN9ModelInfoC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ModelInfo) -> None:
    """
    Calls Qt's 'ModelInfo::ModelInfo(const ModelInfo &other)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/modelinfo.html#ModelInfo

    Parameters
    ----------

    other : ModelInfo
      Passed on as a value: Qt reads the C++ ModelInfo, which stays Python's
      own.
    """
    #  ModelInfo::ModelInfo(const ModelInfo &other)
    self._noteCreation(ModelInfo, lambda: Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN9ModelInfoC1ERKS_',
        self._valueOf(other),
    ))
    self._getUglySide()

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


#  Qt's 'QList<ModelInfo>': the list of ModelInfo, which 'QList[ModelInfo]'
#  gives. It is made here, so that there is one as soon as there can be a
#  ModelInfo.
QList.createSpecialization(
    ModelInfo, 'value',
    make='ritual_list_make_ModelInfo',
    add='ritual_list_add_ModelInfo',
    size='ritual_list_size_ModelInfo',
    at='ritual_list_at_ModelInfo',
    drop='ritual_list_drop_ModelInfo',
)
