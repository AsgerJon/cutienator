"""
DomSizePolicy binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means DomSizePolicy to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QXmlStreamReader, QXmlStreamWriter
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']


class DomSizePolicy(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DomSizePolicy: a plain Python object standing in
  front of one C++ DomSizePolicy.

  What exists
  -----------

  Every function of Qt's DomSizePolicy that has a ritual and that Python can
  call so far, 26 names in all: 'read', 'write', 'hasAttributeHSizeType',
  'attributeHSizeType', 'setAttributeHSizeType', 'clearAttributeHSizeType',
  'hasAttributeVSizeType', 'attributeVSizeType', 'setAttributeVSizeType',
  'clearAttributeVSizeType', 'elementHSizeType', 'setElementHSizeType',
  'hasElementHSizeType', 'clearElementHSizeType', 'elementVSizeType',
  'setElementVSizeType', 'hasElementVSizeType', 'clearElementVSizeType',
  'elementHorStretch', 'setElementHorStretch', 'hasElementHorStretch',
  'clearElementHorStretch', 'elementVerStretch', 'setElementVerStretch',
  'hasElementVerStretch', 'clearElementVerStretch'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's DomSizePolicy
  that Python can read are attributes, 9 in all: 'm_attr_hSizeType',
  'm_has_attr_hSizeType', 'm_attr_vSizeType', 'm_has_attr_vSizeType',
  'm_children', 'm_hSizeType', 'm_vSizeType', 'm_horStretch', 'm_verStretch';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DomSizePolicy::~DomSizePolicy()': the destructor: Python never
    removes a C++ DomSizePolicy.

  What has no ritual
  ------------------

  4 of the 32 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ DomSizePolicy is created at the first use, not by
    'DomSizePolicy(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DomSizePolicy.
  """

  #  The enums Qt writes inside DomSizePolicy, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Child(CuteNum):
    """
    The enum 'DomSizePolicy::Child' of Qt, with the 4 names Qt gives in it.
    """

    HSizeType = Kee[int](1)
    VSizeType = Kee[int](2)
    HorStretch = Kee[int](4)
    VerStretch = Kee[int](8)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DomSizePolicy'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DomSizePolicy, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_attr_hSizeType = Field()
  m_has_attr_hSizeType = Field()
  m_attr_vSizeType = Field()
  m_has_attr_vSizeType = Field()
  m_children = Field()
  m_hSizeType = Field()
  m_vSizeType = Field()
  m_horStretch = Field()
  m_verStretch = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_attr_hSizeType.GET
  def _getM_attr_hSizeType(self) -> str:
    """
    Reads Qt's data member 'QString DomSizePolicy::m_attr_hSizeType'.
    """
    #  reads the data member QString DomSizePolicy::m_attr_hSizeType
    return self.uglySide.call('ritual_get_13DomSizePolicy16m_attr_hSizeType')

  @m_has_attr_hSizeType.GET
  def _getM_has_attr_hSizeType(self) -> bool:
    """
    Reads Qt's data member 'bool DomSizePolicy::m_has_attr_hSizeType'.
    """
    #  reads the data member bool DomSizePolicy::m_has_attr_hSizeType
    return self.uglySide.call(
        'ritual_get_13DomSizePolicy20m_has_attr_hSizeType',
    )

  @m_attr_vSizeType.GET
  def _getM_attr_vSizeType(self) -> str:
    """
    Reads Qt's data member 'QString DomSizePolicy::m_attr_vSizeType'.
    """
    #  reads the data member QString DomSizePolicy::m_attr_vSizeType
    return self.uglySide.call('ritual_get_13DomSizePolicy16m_attr_vSizeType')

  @m_has_attr_vSizeType.GET
  def _getM_has_attr_vSizeType(self) -> bool:
    """
    Reads Qt's data member 'bool DomSizePolicy::m_has_attr_vSizeType'.
    """
    #  reads the data member bool DomSizePolicy::m_has_attr_vSizeType
    return self.uglySide.call(
        'ritual_get_13DomSizePolicy20m_has_attr_vSizeType',
    )

  @m_children.GET
  def _getM_children(self) -> int:
    """
    Reads Qt's data member 'uint DomSizePolicy::m_children'.
    """
    #  reads the data member uint DomSizePolicy::m_children
    return self.uglySide.call('ritual_get_13DomSizePolicy10m_children')

  @m_hSizeType.GET
  def _getM_hSizeType(self) -> int:
    """
    Reads Qt's data member 'int DomSizePolicy::m_hSizeType'.
    """
    #  reads the data member int DomSizePolicy::m_hSizeType
    return self.uglySide.call('ritual_get_13DomSizePolicy11m_hSizeType')

  @m_vSizeType.GET
  def _getM_vSizeType(self) -> int:
    """
    Reads Qt's data member 'int DomSizePolicy::m_vSizeType'.
    """
    #  reads the data member int DomSizePolicy::m_vSizeType
    return self.uglySide.call('ritual_get_13DomSizePolicy11m_vSizeType')

  @m_horStretch.GET
  def _getM_horStretch(self) -> int:
    """
    Reads Qt's data member 'int DomSizePolicy::m_horStretch'.
    """
    #  reads the data member int DomSizePolicy::m_horStretch
    return self.uglySide.call('ritual_get_13DomSizePolicy12m_horStretch')

  @m_verStretch.GET
  def _getM_verStretch(self) -> int:
    """
    Reads Qt's data member 'int DomSizePolicy::m_verStretch'.
    """
    #  reads the data member int DomSizePolicy::m_verStretch
    return self.uglySide.call('ritual_get_13DomSizePolicy12m_verStretch')

  def hasAttributeHSizeType(self) -> bool:
    """
    Calls Qt's 'bool DomSizePolicy::hasAttributeHSizeType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domsizepolicy.html#hasAttributeHSizeType
    """
    #  bool DomSizePolicy::hasAttributeHSizeType() const
    return self.uglySide.call(
        'ritual_ZNK13DomSizePolicy21hasAttributeHSizeTypeEv',
    )

  def attributeHSizeType(self) -> str:
    """
    Calls Qt's 'QString DomSizePolicy::attributeHSizeType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domsizepolicy.html#attributeHSizeType

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomSizePolicy::attributeHSizeType() const
    return self.uglySide.call(
        'ritual_ZNK13DomSizePolicy18attributeHSizeTypeEv',
    )

  def hasAttributeVSizeType(self) -> bool:
    """
    Calls Qt's 'bool DomSizePolicy::hasAttributeVSizeType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domsizepolicy.html#hasAttributeVSizeType
    """
    #  bool DomSizePolicy::hasAttributeVSizeType() const
    return self.uglySide.call(
        'ritual_ZNK13DomSizePolicy21hasAttributeVSizeTypeEv',
    )

  def attributeVSizeType(self) -> str:
    """
    Calls Qt's 'QString DomSizePolicy::attributeVSizeType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domsizepolicy.html#attributeVSizeType

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomSizePolicy::attributeVSizeType() const
    return self.uglySide.call(
        'ritual_ZNK13DomSizePolicy18attributeVSizeTypeEv',
    )

  def elementHSizeType(self) -> int:
    """
    Calls Qt's 'int DomSizePolicy::elementHSizeType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domsizepolicy.html#elementHSizeType
    """
    #  int DomSizePolicy::elementHSizeType() const
    return self.uglySide.call(
        'ritual_ZNK13DomSizePolicy16elementHSizeTypeEv',
    )

  def hasElementHSizeType(self) -> bool:
    """
    Calls Qt's 'bool DomSizePolicy::hasElementHSizeType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domsizepolicy.html#hasElementHSizeType
    """
    #  bool DomSizePolicy::hasElementHSizeType() const
    return self.uglySide.call(
        'ritual_ZNK13DomSizePolicy19hasElementHSizeTypeEv',
    )

  def elementVSizeType(self) -> int:
    """
    Calls Qt's 'int DomSizePolicy::elementVSizeType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domsizepolicy.html#elementVSizeType
    """
    #  int DomSizePolicy::elementVSizeType() const
    return self.uglySide.call(
        'ritual_ZNK13DomSizePolicy16elementVSizeTypeEv',
    )

  def hasElementVSizeType(self) -> bool:
    """
    Calls Qt's 'bool DomSizePolicy::hasElementVSizeType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domsizepolicy.html#hasElementVSizeType
    """
    #  bool DomSizePolicy::hasElementVSizeType() const
    return self.uglySide.call(
        'ritual_ZNK13DomSizePolicy19hasElementVSizeTypeEv',
    )

  def elementHorStretch(self) -> int:
    """
    Calls Qt's 'int DomSizePolicy::elementHorStretch() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domsizepolicy.html#elementHorStretch
    """
    #  int DomSizePolicy::elementHorStretch() const
    return self.uglySide.call(
        'ritual_ZNK13DomSizePolicy17elementHorStretchEv',
    )

  def hasElementHorStretch(self) -> bool:
    """
    Calls Qt's 'bool DomSizePolicy::hasElementHorStretch() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domsizepolicy.html#hasElementHorStretch
    """
    #  bool DomSizePolicy::hasElementHorStretch() const
    return self.uglySide.call(
        'ritual_ZNK13DomSizePolicy20hasElementHorStretchEv',
    )

  def elementVerStretch(self) -> int:
    """
    Calls Qt's 'int DomSizePolicy::elementVerStretch() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domsizepolicy.html#elementVerStretch
    """
    #  int DomSizePolicy::elementVerStretch() const
    return self.uglySide.call(
        'ritual_ZNK13DomSizePolicy17elementVerStretchEv',
    )

  def hasElementVerStretch(self) -> bool:
    """
    Calls Qt's 'bool DomSizePolicy::hasElementVerStretch() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domsizepolicy.html#hasElementVerStretch
    """
    #  bool DomSizePolicy::hasElementVerStretch() const
    return self.uglySide.call(
        'ritual_ZNK13DomSizePolicy20hasElementVerStretchEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_attr_hSizeType.SET
  def _setM_attr_hSizeType(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomSizePolicy::m_attr_hSizeType'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_attr_hSizeType', value, str)
    #  writes the data member QString DomSizePolicy::m_attr_hSizeType
    self.uglySide.call('ritual_set_13DomSizePolicy16m_attr_hSizeType', value)

  @m_has_attr_hSizeType.SET
  def _setM_has_attr_hSizeType(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomSizePolicy::m_has_attr_hSizeType'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_hSizeType', value, bool)
    #  writes the data member bool DomSizePolicy::m_has_attr_hSizeType
    self.uglySide.call(
        'ritual_set_13DomSizePolicy20m_has_attr_hSizeType', value,
    )

  @m_attr_vSizeType.SET
  def _setM_attr_vSizeType(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomSizePolicy::m_attr_vSizeType'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_attr_vSizeType', value, str)
    #  writes the data member QString DomSizePolicy::m_attr_vSizeType
    self.uglySide.call('ritual_set_13DomSizePolicy16m_attr_vSizeType', value)

  @m_has_attr_vSizeType.SET
  def _setM_has_attr_vSizeType(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomSizePolicy::m_has_attr_vSizeType'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_vSizeType', value, bool)
    #  writes the data member bool DomSizePolicy::m_has_attr_vSizeType
    self.uglySide.call(
        'ritual_set_13DomSizePolicy20m_has_attr_vSizeType', value,
    )

  @m_children.SET
  def _setM_children(self, value: int) -> None:
    """
    Writes Qt's data member 'uint DomSizePolicy::m_children'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_children', value, int)
    #  writes the data member uint DomSizePolicy::m_children
    self.uglySide.call('ritual_set_13DomSizePolicy10m_children', value)

  @m_hSizeType.SET
  def _setM_hSizeType(self, value: int) -> None:
    """
    Writes Qt's data member 'int DomSizePolicy::m_hSizeType'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_hSizeType', value, int)
    #  writes the data member int DomSizePolicy::m_hSizeType
    self.uglySide.call('ritual_set_13DomSizePolicy11m_hSizeType', value)

  @m_vSizeType.SET
  def _setM_vSizeType(self, value: int) -> None:
    """
    Writes Qt's data member 'int DomSizePolicy::m_vSizeType'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_vSizeType', value, int)
    #  writes the data member int DomSizePolicy::m_vSizeType
    self.uglySide.call('ritual_set_13DomSizePolicy11m_vSizeType', value)

  @m_horStretch.SET
  def _setM_horStretch(self, value: int) -> None:
    """
    Writes Qt's data member 'int DomSizePolicy::m_horStretch'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_horStretch', value, int)
    #  writes the data member int DomSizePolicy::m_horStretch
    self.uglySide.call('ritual_set_13DomSizePolicy12m_horStretch', value)

  @m_verStretch.SET
  def _setM_verStretch(self, value: int) -> None:
    """
    Writes Qt's data member 'int DomSizePolicy::m_verStretch'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_verStretch', value, int)
    #  writes the data member int DomSizePolicy::m_verStretch
    self.uglySide.call('ritual_set_13DomSizePolicy12m_verStretch', value)

  @overload(str)
  def setAttributeHSizeType(self, a: str) -> None:
    """
    Calls Qt's 'void DomSizePolicy::setAttributeHSizeType(const QString &a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domsizepolicy.html#setAttributeHSizeType

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomSizePolicy::setAttributeHSizeType(const QString &a)
    self.uglySide.call(
        'ritual_ZN13DomSizePolicy21setAttributeHSizeTypeERK7QString', a,
    )

  @overload(str)
  def setAttributeVSizeType(self, a: str) -> None:
    """
    Calls Qt's 'void DomSizePolicy::setAttributeVSizeType(const QString &a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domsizepolicy.html#setAttributeVSizeType

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomSizePolicy::setAttributeVSizeType(const QString &a)
    self.uglySide.call(
        'ritual_ZN13DomSizePolicy21setAttributeVSizeTypeERK7QString', a,
    )

  @overload(int)
  def setElementHSizeType(self, a: int) -> None:
    """
    Calls Qt's 'void DomSizePolicy::setElementHSizeType(int a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domsizepolicy.html#setElementHSizeType

    Parameters
    ----------

    a : int
      Passed on as it is.
    """
    #  void DomSizePolicy::setElementHSizeType(int a)
    self.uglySide.call('ritual_ZN13DomSizePolicy19setElementHSizeTypeEi', a)

  @overload(int)
  def setElementVSizeType(self, a: int) -> None:
    """
    Calls Qt's 'void DomSizePolicy::setElementVSizeType(int a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domsizepolicy.html#setElementVSizeType

    Parameters
    ----------

    a : int
      Passed on as it is.
    """
    #  void DomSizePolicy::setElementVSizeType(int a)
    self.uglySide.call('ritual_ZN13DomSizePolicy19setElementVSizeTypeEi', a)

  @overload(int)
  def setElementHorStretch(self, a: int) -> None:
    """
    Calls Qt's 'void DomSizePolicy::setElementHorStretch(int a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domsizepolicy.html#setElementHorStretch

    Parameters
    ----------

    a : int
      Passed on as it is.
    """
    #  void DomSizePolicy::setElementHorStretch(int a)
    self.uglySide.call('ritual_ZN13DomSizePolicy20setElementHorStretchEi', a)

  @overload(int)
  def setElementVerStretch(self, a: int) -> None:
    """
    Calls Qt's 'void DomSizePolicy::setElementVerStretch(int a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domsizepolicy.html#setElementVerStretch

    Parameters
    ----------

    a : int
      Passed on as it is.
    """
    #  void DomSizePolicy::setElementVerStretch(int a)
    self.uglySide.call('ritual_ZN13DomSizePolicy20setElementVerStretchEi', a)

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
    Notes what was given, for Qt's 'DomSizePolicy::DomSizePolicy()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/domsizepolicy.html#DomSizePolicy
    """
    #  DomSizePolicy::DomSizePolicy()
    self._noteCreation(DomSizePolicy, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN13DomSizePolicyC1Ev',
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

  @overload(QXmlStreamReader)
  def read(self, reader: QXmlStreamReader) -> None:
    """
    Calls Qt's 'void DomSizePolicy::read(QXmlStreamReader &reader)'.

    Qt's own words: https://doc.qt.io/qt-6/domsizepolicy.html#read

    Parameters
    ----------

    reader : QXmlStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DomSizePolicy::read(QXmlStreamReader &reader)
    self.uglySide.call(
        'ritual_ZN13DomSizePolicy4readER16QXmlStreamReader',
        self._addressOf(reader),
    )

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomSizePolicy::write(QXmlStreamWriter &writer, const
    QString &tagName) const'.

    Qt's own words: https://doc.qt.io/qt-6/domsizepolicy.html#write

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tagName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void DomSizePolicy::write(QXmlStreamWriter &writer, const QString
    #      &tagName) const
    self.uglySide.call(
        'ritual_ZNK13DomSizePolicy5writeER16QXmlStreamWriterRK7QString',
        self._addressOf(writer), tagName,
    )

  def clearAttributeHSizeType(self) -> None:
    """
    Calls Qt's 'void DomSizePolicy::clearAttributeHSizeType()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domsizepolicy.html#clearAttributeHSizeType
    """
    #  void DomSizePolicy::clearAttributeHSizeType()
    self.uglySide.call('ritual_ZN13DomSizePolicy23clearAttributeHSizeTypeEv')

  def clearAttributeVSizeType(self) -> None:
    """
    Calls Qt's 'void DomSizePolicy::clearAttributeVSizeType()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domsizepolicy.html#clearAttributeVSizeType
    """
    #  void DomSizePolicy::clearAttributeVSizeType()
    self.uglySide.call('ritual_ZN13DomSizePolicy23clearAttributeVSizeTypeEv')

  def clearElementHSizeType(self) -> None:
    """
    Calls Qt's 'void DomSizePolicy::clearElementHSizeType()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domsizepolicy.html#clearElementHSizeType
    """
    #  void DomSizePolicy::clearElementHSizeType()
    self.uglySide.call('ritual_ZN13DomSizePolicy21clearElementHSizeTypeEv')

  def clearElementVSizeType(self) -> None:
    """
    Calls Qt's 'void DomSizePolicy::clearElementVSizeType()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domsizepolicy.html#clearElementVSizeType
    """
    #  void DomSizePolicy::clearElementVSizeType()
    self.uglySide.call('ritual_ZN13DomSizePolicy21clearElementVSizeTypeEv')

  def clearElementHorStretch(self) -> None:
    """
    Calls Qt's 'void DomSizePolicy::clearElementHorStretch()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domsizepolicy.html#clearElementHorStretch
    """
    #  void DomSizePolicy::clearElementHorStretch()
    self.uglySide.call('ritual_ZN13DomSizePolicy22clearElementHorStretchEv')

  def clearElementVerStretch(self) -> None:
    """
    Calls Qt's 'void DomSizePolicy::clearElementVerStretch()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domsizepolicy.html#clearElementVerStretch
    """
    #  void DomSizePolicy::clearElementVerStretch()
    self.uglySide.call('ritual_ZN13DomSizePolicy22clearElementVerStretchEv')
