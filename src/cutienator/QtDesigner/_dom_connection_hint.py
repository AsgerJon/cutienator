"""
DomConnectionHint binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means DomConnectionHint to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QXmlStreamReader, QXmlStreamWriter
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']


class DomConnectionHint(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DomConnectionHint: a plain Python object standing in
  front of one C++ DomConnectionHint.

  What exists
  -----------

  Every function of Qt's DomConnectionHint that has a ritual and that Python
  can call so far, 14 names in all: 'read', 'write', 'hasAttributeType',
  'attributeType', 'setAttributeType', 'clearAttributeType', 'elementX',
  'setElementX', 'hasElementX', 'clearElementX', 'elementY', 'setElementY',
  'hasElementY', 'clearElementY'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's DomConnectionHint that Python can read
  are attributes, 5 in all: 'm_attr_type', 'm_has_attr_type', 'm_children',
  'm_x', 'm_y'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DomConnectionHint::~DomConnectionHint()': the destructor: Python
    never removes a C++ DomConnectionHint.

  What has no ritual
  ------------------

  4 of the 20 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ DomConnectionHint is created at the first use, not by
    'DomConnectionHint(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DomConnectionHint.
  """

  #  The enums Qt writes inside DomConnectionHint, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Child(CuteNum):
    """
    The enum 'DomConnectionHint::Child' of Qt, with the 2 names Qt gives in
    it.
    """

    X = Kee[int](1)
    Y = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DomConnectionHint'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DomConnectionHint, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_attr_type = Field()
  m_has_attr_type = Field()
  m_children = Field()
  m_x = Field()
  m_y = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_attr_type.GET
  def _getM_attr_type(self) -> str:
    """
    Reads Qt's data member 'QString DomConnectionHint::m_attr_type'.
    """
    #  reads the data member QString DomConnectionHint::m_attr_type
    return self.uglySide.call('ritual_get_17DomConnectionHint11m_attr_type')

  @m_has_attr_type.GET
  def _getM_has_attr_type(self) -> bool:
    """
    Reads Qt's data member 'bool DomConnectionHint::m_has_attr_type'.
    """
    #  reads the data member bool DomConnectionHint::m_has_attr_type
    return self.uglySide.call(
        'ritual_get_17DomConnectionHint15m_has_attr_type',
    )

  @m_children.GET
  def _getM_children(self) -> int:
    """
    Reads Qt's data member 'uint DomConnectionHint::m_children'.
    """
    #  reads the data member uint DomConnectionHint::m_children
    return self.uglySide.call('ritual_get_17DomConnectionHint10m_children')

  @m_x.GET
  def _getM_x(self) -> int:
    """
    Reads Qt's data member 'int DomConnectionHint::m_x'.
    """
    #  reads the data member int DomConnectionHint::m_x
    return self.uglySide.call('ritual_get_17DomConnectionHint3m_x')

  @m_y.GET
  def _getM_y(self) -> int:
    """
    Reads Qt's data member 'int DomConnectionHint::m_y'.
    """
    #  reads the data member int DomConnectionHint::m_y
    return self.uglySide.call('ritual_get_17DomConnectionHint3m_y')

  def hasAttributeType(self) -> bool:
    """
    Calls Qt's 'bool DomConnectionHint::hasAttributeType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domconnectionhint.html#hasAttributeType
    """
    #  bool DomConnectionHint::hasAttributeType() const
    return self.uglySide.call(
        'ritual_ZNK17DomConnectionHint16hasAttributeTypeEv',
    )

  def attributeType(self) -> str:
    """
    Calls Qt's 'QString DomConnectionHint::attributeType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domconnectionhint.html#attributeType

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomConnectionHint::attributeType() const
    return self.uglySide.call(
        'ritual_ZNK17DomConnectionHint13attributeTypeEv',
    )

  def elementX(self) -> int:
    """
    Calls Qt's 'int DomConnectionHint::elementX() const'.

    Qt's own words: https://doc.qt.io/qt-6/domconnectionhint.html#elementX
    """
    #  int DomConnectionHint::elementX() const
    return self.uglySide.call('ritual_ZNK17DomConnectionHint8elementXEv')

  def hasElementX(self) -> bool:
    """
    Calls Qt's 'bool DomConnectionHint::hasElementX() const'.

    Qt's own words: https://doc.qt.io/qt-6/domconnectionhint.html#hasElementX
    """
    #  bool DomConnectionHint::hasElementX() const
    return self.uglySide.call('ritual_ZNK17DomConnectionHint11hasElementXEv')

  def elementY(self) -> int:
    """
    Calls Qt's 'int DomConnectionHint::elementY() const'.

    Qt's own words: https://doc.qt.io/qt-6/domconnectionhint.html#elementY
    """
    #  int DomConnectionHint::elementY() const
    return self.uglySide.call('ritual_ZNK17DomConnectionHint8elementYEv')

  def hasElementY(self) -> bool:
    """
    Calls Qt's 'bool DomConnectionHint::hasElementY() const'.

    Qt's own words: https://doc.qt.io/qt-6/domconnectionhint.html#hasElementY
    """
    #  bool DomConnectionHint::hasElementY() const
    return self.uglySide.call('ritual_ZNK17DomConnectionHint11hasElementYEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_attr_type.SET
  def _setM_attr_type(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomConnectionHint::m_attr_type'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_attr_type', value, str)
    #  writes the data member QString DomConnectionHint::m_attr_type
    self.uglySide.call('ritual_set_17DomConnectionHint11m_attr_type', value)

  @m_has_attr_type.SET
  def _setM_has_attr_type(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomConnectionHint::m_has_attr_type'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_type', value, bool)
    #  writes the data member bool DomConnectionHint::m_has_attr_type
    self.uglySide.call(
        'ritual_set_17DomConnectionHint15m_has_attr_type', value,
    )

  @m_children.SET
  def _setM_children(self, value: int) -> None:
    """
    Writes Qt's data member 'uint DomConnectionHint::m_children'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_children', value, int)
    #  writes the data member uint DomConnectionHint::m_children
    self.uglySide.call('ritual_set_17DomConnectionHint10m_children', value)

  @m_x.SET
  def _setM_x(self, value: int) -> None:
    """
    Writes Qt's data member 'int DomConnectionHint::m_x'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_x', value, int)
    #  writes the data member int DomConnectionHint::m_x
    self.uglySide.call('ritual_set_17DomConnectionHint3m_x', value)

  @m_y.SET
  def _setM_y(self, value: int) -> None:
    """
    Writes Qt's data member 'int DomConnectionHint::m_y'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_y', value, int)
    #  writes the data member int DomConnectionHint::m_y
    self.uglySide.call('ritual_set_17DomConnectionHint3m_y', value)

  @overload(str)
  def setAttributeType(self, a: str) -> None:
    """
    Calls Qt's 'void DomConnectionHint::setAttributeType(const QString &a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domconnectionhint.html#setAttributeType

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomConnectionHint::setAttributeType(const QString &a)
    self.uglySide.call(
        'ritual_ZN17DomConnectionHint16setAttributeTypeERK7QString', a,
    )

  @overload(int)
  def setElementX(self, a: int) -> None:
    """
    Calls Qt's 'void DomConnectionHint::setElementX(int a)'.

    Qt's own words: https://doc.qt.io/qt-6/domconnectionhint.html#setElementX

    Parameters
    ----------

    a : int
      Passed on as it is.
    """
    #  void DomConnectionHint::setElementX(int a)
    self.uglySide.call('ritual_ZN17DomConnectionHint11setElementXEi', a)

  @overload(int)
  def setElementY(self, a: int) -> None:
    """
    Calls Qt's 'void DomConnectionHint::setElementY(int a)'.

    Qt's own words: https://doc.qt.io/qt-6/domconnectionhint.html#setElementY

    Parameters
    ----------

    a : int
      Passed on as it is.
    """
    #  void DomConnectionHint::setElementY(int a)
    self.uglySide.call('ritual_ZN17DomConnectionHint11setElementYEi', a)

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
    Notes what was given, for Qt's 'DomConnectionHint::DomConnectionHint()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/domconnectionhint.html#DomConnectionHint
    """
    #  DomConnectionHint::DomConnectionHint()
    self._noteCreation(DomConnectionHint, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN17DomConnectionHintC1Ev',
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
    Calls Qt's 'void DomConnectionHint::read(QXmlStreamReader &reader)'.

    Qt's own words: https://doc.qt.io/qt-6/domconnectionhint.html#read

    Parameters
    ----------

    reader : QXmlStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DomConnectionHint::read(QXmlStreamReader &reader)
    self.uglySide.call(
        'ritual_ZN17DomConnectionHint4readER16QXmlStreamReader',
        self._addressOf(reader),
    )

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomConnectionHint::write(QXmlStreamWriter &writer, const
    QString &tagName) const'.

    Qt's own words: https://doc.qt.io/qt-6/domconnectionhint.html#write

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tagName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void DomConnectionHint::write(QXmlStreamWriter &writer, const QString
    #      &tagName) const
    self.uglySide.call(
        'ritual_ZNK17DomConnectionHint5writeER16QXmlStreamWriterRK7QString',
        self._addressOf(writer), tagName,
    )

  def clearAttributeType(self) -> None:
    """
    Calls Qt's 'void DomConnectionHint::clearAttributeType()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domconnectionhint.html#clearAttributeType
    """
    #  void DomConnectionHint::clearAttributeType()
    self.uglySide.call('ritual_ZN17DomConnectionHint18clearAttributeTypeEv')

  def clearElementX(self) -> None:
    """
    Calls Qt's 'void DomConnectionHint::clearElementX()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domconnectionhint.html#clearElementX
    """
    #  void DomConnectionHint::clearElementX()
    self.uglySide.call('ritual_ZN17DomConnectionHint13clearElementXEv')

  def clearElementY(self) -> None:
    """
    Calls Qt's 'void DomConnectionHint::clearElementY()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domconnectionhint.html#clearElementY
    """
    #  void DomConnectionHint::clearElementY()
    self.uglySide.call('ritual_ZN17DomConnectionHint13clearElementYEv')


#  Qt's 'QList<DomConnectionHint *>': the list of DomConnectionHint, which
#  'QList[DomConnectionHint]' gives. It is made here, so that there is one as
#  soon as there can be a DomConnectionHint.
QList.createSpecialization(
    DomConnectionHint, 'address',
    make='ritual_list_make_DomConnectionHint_ptr',
    add='ritual_list_add_DomConnectionHint_ptr',
    size='ritual_list_size_DomConnectionHint_ptr',
    at='ritual_list_at_DomConnectionHint_ptr',
    drop='ritual_list_drop_DomConnectionHint_ptr',
)
