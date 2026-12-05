"""
QSSGRenderShaderMetadata::Uniform binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershadermetadata_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderShaderMetadata::Uniform to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class Uniform(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRenderShaderMetadata::Uniform: a plain Python
  object standing in front of one C++ QSSGRenderShaderMetadata::Uniform.

  C++ hands a QSSGRenderShaderMetadata::Uniform around as a copy, so every
  C++ QSSGRenderShaderMetadata::Uniform behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's QSSGRenderShaderMetadata::Uniform that has a ritual
  and that Python can call so far, 1 name in all: 'conditionFromString'. It
  can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QSSGRenderShaderMetadata::Uniform that Python can read are attributes,
  5 in all: 'type', 'condition', 'name', 'conditionName', 'multiview'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderShaderMetadata::Uniform::~Uniform()': the destructor:
    Python removes its C++ QSSGRenderShaderMetadata::Uniform by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ QSSGRenderShaderMetadata::Uniform is created at the first use,
    not by 'QSSGRenderShaderMetadata::Uniform(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGRenderShaderMetadata::Uniform back gives a copy
    the ritual made for Python, in a new cute
    QSSGRenderShaderMetadata::Uniform.
  """

  #  The enums Qt writes inside QSSGRenderShaderMetadata::Uniform, each a
  #  class in here as in C++, and the names Qt has for the combinations of
  #  its flags enums.

  class Condition(CuteNum):
    """
    The enum 'QSSGRenderShaderMetadata::Uniform::Condition' of Qt, with the 3
    names Qt gives in it.
    """

    NULL = Kee[int](0)
    Regular = Kee[int](1)
    Negated = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  def conditionFromString(condition: str) -> Condition:
    """
    Calls Qt's 'Condition
    QSSGRenderShaderMetadata::Uniform::conditionFromString(const QString
    &condition)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendershadermetadata-uniform.html

    Parameters
    ----------

    condition : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Condition
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Condition(number)' gives.
    """
    #  Condition QSSGRenderShaderMetadata::Uniform::conditionFromString(const
    #      QString &condition)
    return Uniform.Condition(Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN24QSSGRenderShaderMetadata7Uniform19conditionFromStringER'
        'K7QString',
        condition,
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderShaderMetadata::Uniform'

  #  Qt's '~QSSGRenderShaderMetadata::Uniform()'. Naming it makes this a
  #  value class: Python owns every C++ QSSGRenderShaderMetadata::Uniform
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QSSGRenderShaderMetadata7UniformD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderShaderMetadata::Uniform, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  type = Field()
  condition = Field()
  name = Field()
  conditionName = Field()
  multiview = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.GET
  def _getType(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QSSGRenderShaderMetadata::Uniform::type' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSSGRenderShaderMetadata::Uniform. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray
    #      QSSGRenderShaderMetadata::Uniform::type
    address = self.uglySide.call(
        'ritual_get_24QSSGRenderShaderMetadata7Uniform4type',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @condition.GET
  def _getCondition(self) -> Condition:
    """
    Reads Qt's data member 'QSSGRenderShaderMetadata::Uniform::Condition
    QSSGRenderShaderMetadata::Uniform::condition'.
    """
    #  reads the data member Condition
    #      QSSGRenderShaderMetadata::Uniform::condition
    return Uniform.Condition(self.uglySide.call(
        'ritual_get_24QSSGRenderShaderMetadata7Uniform9condition',
    ))

  @name.GET
  def _getName(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QSSGRenderShaderMetadata::Uniform::name' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSSGRenderShaderMetadata::Uniform. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray
    #      QSSGRenderShaderMetadata::Uniform::name
    address = self.uglySide.call(
        'ritual_get_24QSSGRenderShaderMetadata7Uniform4name',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @conditionName.GET
  def _getConditionName(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QSSGRenderShaderMetadata::Uniform::conditionName' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSSGRenderShaderMetadata::Uniform. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray
    #      QSSGRenderShaderMetadata::Uniform::conditionName
    address = self.uglySide.call(
        'ritual_get_24QSSGRenderShaderMetadata7Uniform13conditionName',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @multiview.GET
  def _getMultiview(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGRenderShaderMetadata::Uniform::multiview'.
    """
    #  reads the data member bool
    #      QSSGRenderShaderMetadata::Uniform::multiview
    return self.uglySide.call(
        'ritual_get_24QSSGRenderShaderMetadata7Uniform9multiview',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.SET
  def _setType(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QSSGRenderShaderMetadata::Uniform::type'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('type', value, QByteArray)
    #  writes the data member QByteArray
    #      QSSGRenderShaderMetadata::Uniform::type
    self.uglySide.call(
        'ritual_set_24QSSGRenderShaderMetadata7Uniform4type',
        self._valueOf(value),
    )

  @condition.SET
  def _setCondition(self, value: Condition) -> None:
    """
    Writes Qt's data member 'QSSGRenderShaderMetadata::Uniform::Condition
    QSSGRenderShaderMetadata::Uniform::condition'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Uniform.Condition):
      raise TypeException('condition', value, Uniform.Condition)
    #  writes the data member Condition
    #      QSSGRenderShaderMetadata::Uniform::condition
    self.uglySide.call(
        'ritual_set_24QSSGRenderShaderMetadata7Uniform9condition',
        value.value,
    )

  @name.SET
  def _setName(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QSSGRenderShaderMetadata::Uniform::name'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('name', value, QByteArray)
    #  writes the data member QByteArray
    #      QSSGRenderShaderMetadata::Uniform::name
    self.uglySide.call(
        'ritual_set_24QSSGRenderShaderMetadata7Uniform4name',
        self._valueOf(value),
    )

  @conditionName.SET
  def _setConditionName(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QSSGRenderShaderMetadata::Uniform::conditionName'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('conditionName', value, QByteArray)
    #  writes the data member QByteArray
    #      QSSGRenderShaderMetadata::Uniform::conditionName
    self.uglySide.call(
        'ritual_set_24QSSGRenderShaderMetadata7Uniform13conditionName',
        self._valueOf(value),
    )

  @multiview.SET
  def _setMultiview(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGRenderShaderMetadata::Uniform::multiview'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('multiview', value, bool)
    #  writes the data member bool
    #      QSSGRenderShaderMetadata::Uniform::multiview
    self.uglySide.call(
        'ritual_set_24QSSGRenderShaderMetadata7Uniform9multiview', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Uniform:
    """
    Gives a new QSSGRenderShaderMetadata::Uniform made by Qt's copy
    constructor: a C++ QSSGRenderShaderMetadata::Uniform of its own, which
    Python owns, holding what this one holds.
    """
    return Uniform(self)

  def __deepcopy__(self, memo: dict) -> Uniform:
    """As '__copy__': C++ copies a QSSGRenderShaderMetadata::Uniform whole."""
    return Uniform(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderShaderMetadata::Uniform::Uniform()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendershadermetadata-uniform.html#Uniform
    """
    #  QSSGRenderShaderMetadata::Uniform::Uniform()
    self._noteCreation(Uniform, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN24QSSGRenderShaderMetadata7UniformC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Uniform) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderShaderMetadata::Uniform::Uniform(const
    QSSGRenderShaderMetadata::Uniform &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendershadermetadata-uniform.html#Uniform

    Parameters
    ----------

    other : Uniform
      Passed on as a value: Qt reads the C++
      QSSGRenderShaderMetadata::Uniform, which stays Python's own.
    """
    #  QSSGRenderShaderMetadata::Uniform::Uniform(const
    #      QSSGRenderShaderMetadata::Uniform &other)
    self._noteCreation(Uniform, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN24QSSGRenderShaderMetadata7UniformC1ERKS0_',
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


#  Qt's 'QList<QSSGRenderShaderMetadata::Uniform>': the list of
#  QSSGRenderShaderMetadata::Uniform, which 'QList[Uniform]' gives. It is
#  made here, so that there is one as soon as there can be a
#  QSSGRenderShaderMetadata::Uniform.
QList.createSpecialization(
    Uniform, 'value',
    make='ritual_list_make_QSSGRenderShaderMetadata__Uniform',
    add='ritual_list_add_QSSGRenderShaderMetadata__Uniform',
    size='ritual_list_size_QSSGRenderShaderMetadata__Uniform',
    at='ritual_list_at_QSSGRenderShaderMetadata__Uniform',
    drop='ritual_list_drop_QSSGRenderShaderMetadata__Uniform',
)
