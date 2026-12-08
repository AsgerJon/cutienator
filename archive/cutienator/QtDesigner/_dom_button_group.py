"""
DomButtonGroup binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means DomButtonGroup to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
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
  from . import DomProperty
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  DomProperty = WAIT['DomProperty']
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']


class DomButtonGroup(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DomButtonGroup: a plain Python object standing in
  front of one C++ DomButtonGroup.

  What exists
  -----------

  Every function of Qt's DomButtonGroup that has a ritual and that Python can
  call so far, 10 names in all: 'read', 'write', 'hasAttributeName',
  'attributeName', 'setAttributeName', 'clearAttributeName',
  'elementProperty', 'setElementProperty', 'elementAttribute',
  'setElementAttribute'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's DomButtonGroup that Python can read
  are attributes, 5 in all: 'm_attr_name', 'm_has_attr_name', 'm_children',
  'm_property', 'm_attribute'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DomButtonGroup::~DomButtonGroup()': the destructor: Python never
    removes a C++ DomButtonGroup.

  What has no ritual
  ------------------

  4 of the 16 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ DomButtonGroup is created at the first use, not by
    'DomButtonGroup(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DomButtonGroup.
  """

  #  The enums Qt writes inside DomButtonGroup, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Child(CuteNum):
    """
    The enum 'DomButtonGroup::Child' of Qt, with the 2 names Qt gives in it.
    """

    Property = Kee[int](1)
    Attribute = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DomButtonGroup'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DomButtonGroup, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_attr_name = Field()
  m_has_attr_name = Field()
  m_children = Field()
  m_property = Field()
  m_attribute = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_attr_name.GET
  def _getM_attr_name(self) -> str:
    """
    Reads Qt's data member 'QString DomButtonGroup::m_attr_name'.
    """
    #  reads the data member QString DomButtonGroup::m_attr_name
    return self.uglySide.call('ritual_get_14DomButtonGroup11m_attr_name')

  @m_has_attr_name.GET
  def _getM_has_attr_name(self) -> bool:
    """
    Reads Qt's data member 'bool DomButtonGroup::m_has_attr_name'.
    """
    #  reads the data member bool DomButtonGroup::m_has_attr_name
    return self.uglySide.call('ritual_get_14DomButtonGroup15m_has_attr_name')

  @m_children.GET
  def _getM_children(self) -> int:
    """
    Reads Qt's data member 'uint DomButtonGroup::m_children'.
    """
    #  reads the data member uint DomButtonGroup::m_children
    return self.uglySide.call('ritual_get_14DomButtonGroup10m_children')

  @m_property.GET
  def _getM_property(self) -> QList[DomProperty]:
    """
    Reads Qt's data member 'QList<DomProperty *> DomButtonGroup::m_property'
    in place: what it gives stands for the member itself, and a change made
    through it changes this DomButtonGroup. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<DomProperty *> DomButtonGroup::m_property
    address = self.uglySide.call('ritual_get_14DomButtonGroup10m_property')
    from . import DomProperty
    return QList[DomProperty]._cuteInside(address, self)

  @m_attribute.GET
  def _getM_attribute(self) -> QList[DomProperty]:
    """
    Reads Qt's data member 'QList<DomProperty *> DomButtonGroup::m_attribute'
    in place: what it gives stands for the member itself, and a change made
    through it changes this DomButtonGroup. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<DomProperty *> DomButtonGroup::m_attribute
    address = self.uglySide.call('ritual_get_14DomButtonGroup11m_attribute')
    from . import DomProperty
    return QList[DomProperty]._cuteInside(address, self)

  def hasAttributeName(self) -> bool:
    """
    Calls Qt's 'bool DomButtonGroup::hasAttributeName() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/dombuttongroup.html#hasAttributeName
    """
    #  bool DomButtonGroup::hasAttributeName() const
    return self.uglySide.call(
        'ritual_ZNK14DomButtonGroup16hasAttributeNameEv',
    )

  def attributeName(self) -> str:
    """
    Calls Qt's 'QString DomButtonGroup::attributeName() const'.

    Qt's own words: https://doc.qt.io/qt-6/dombuttongroup.html#attributeName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomButtonGroup::attributeName() const
    return self.uglySide.call('ritual_ZNK14DomButtonGroup13attributeNameEv')

  def elementProperty(self) -> QList[DomProperty]:
    """
    Calls Qt's 'QList<DomProperty *> DomButtonGroup::elementProperty()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/dombuttongroup.html#elementProperty

    Returns
    -------

    QList[DomProperty]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<DomProperty *> DomButtonGroup::elementProperty() const
    address = self.uglySide.call(
        'ritual_ZNK14DomButtonGroup15elementPropertyEv',
    )
    from . import DomProperty
    return QList[DomProperty]._cuteOwning(address)

  def elementAttribute(self) -> QList[DomProperty]:
    """
    Calls Qt's 'QList<DomProperty *> DomButtonGroup::elementAttribute()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/dombuttongroup.html#elementAttribute

    Returns
    -------

    QList[DomProperty]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<DomProperty *> DomButtonGroup::elementAttribute() const
    address = self.uglySide.call(
        'ritual_ZNK14DomButtonGroup16elementAttributeEv',
    )
    from . import DomProperty
    return QList[DomProperty]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_attr_name.SET
  def _setM_attr_name(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomButtonGroup::m_attr_name'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_attr_name', value, str)
    #  writes the data member QString DomButtonGroup::m_attr_name
    self.uglySide.call('ritual_set_14DomButtonGroup11m_attr_name', value)

  @m_has_attr_name.SET
  def _setM_has_attr_name(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomButtonGroup::m_has_attr_name'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_name', value, bool)
    #  writes the data member bool DomButtonGroup::m_has_attr_name
    self.uglySide.call('ritual_set_14DomButtonGroup15m_has_attr_name', value)

  @m_children.SET
  def _setM_children(self, value: int) -> None:
    """
    Writes Qt's data member 'uint DomButtonGroup::m_children'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_children', value, int)
    #  writes the data member uint DomButtonGroup::m_children
    self.uglySide.call('ritual_set_14DomButtonGroup10m_children', value)

  @m_property.SET
  def _setM_property(self, value: QList[DomProperty]) -> None:
    """
    Writes Qt's data member 'QList<DomProperty *>
    DomButtonGroup::m_property'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import DomProperty
    if isinstance(value, (list, tuple)):
      value = QList[DomProperty](value)
    if not isinstance(value, QList[DomProperty]):
      raise TypeException('m_property', value, QList[DomProperty])
    #  writes the data member QList<DomProperty *> DomButtonGroup::m_property
    self.uglySide.call(
        'ritual_set_14DomButtonGroup10m_property', self._valueOf(value),
    )

  @m_attribute.SET
  def _setM_attribute(self, value: QList[DomProperty]) -> None:
    """
    Writes Qt's data member 'QList<DomProperty *>
    DomButtonGroup::m_attribute'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import DomProperty
    if isinstance(value, (list, tuple)):
      value = QList[DomProperty](value)
    if not isinstance(value, QList[DomProperty]):
      raise TypeException('m_attribute', value, QList[DomProperty])
    #  writes the data member QList<DomProperty *>
    #      DomButtonGroup::m_attribute
    self.uglySide.call(
        'ritual_set_14DomButtonGroup11m_attribute', self._valueOf(value),
    )

  @overload(str)
  def setAttributeName(self, a: str) -> None:
    """
    Calls Qt's 'void DomButtonGroup::setAttributeName(const QString &a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/dombuttongroup.html#setAttributeName

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomButtonGroup::setAttributeName(const QString &a)
    self.uglySide.call(
        'ritual_ZN14DomButtonGroup16setAttributeNameERK7QString', a,
    )

  @overload(QList[DomProperty])
  def setElementProperty(self, a: QList[DomProperty]) -> None:
    """
    Calls Qt's 'void DomButtonGroup::setElementProperty(const
    QList<DomProperty *> &a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/dombuttongroup.html#setElementProperty

    Parameters
    ----------

    a : QList[DomProperty]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void DomButtonGroup::setElementProperty(const QList<DomProperty *> &a)
    self.uglySide.call(
        'ritual_ZN14DomButtonGroup18setElementPropertyERK5QListIP11DomPrope'
        'rtyE',
        self._valueOf(a),
    )

  @overload(QList[DomProperty])
  def setElementAttribute(self, a: QList[DomProperty]) -> None:
    """
    Calls Qt's 'void DomButtonGroup::setElementAttribute(const
    QList<DomProperty *> &a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/dombuttongroup.html#setElementAttribute

    Parameters
    ----------

    a : QList[DomProperty]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void DomButtonGroup::setElementAttribute(const QList<DomProperty *>
    #      &a)
    self.uglySide.call(
        'ritual_ZN14DomButtonGroup19setElementAttributeERK5QListIP11DomProp'
        'ertyE',
        self._valueOf(a),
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'DomButtonGroup::DomButtonGroup()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/dombuttongroup.html#DomButtonGroup
    """
    #  DomButtonGroup::DomButtonGroup()
    self._noteCreation(DomButtonGroup, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN14DomButtonGroupC1Ev',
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
    Calls Qt's 'void DomButtonGroup::read(QXmlStreamReader &reader)'.

    Qt's own words: https://doc.qt.io/qt-6/dombuttongroup.html#read

    Parameters
    ----------

    reader : QXmlStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DomButtonGroup::read(QXmlStreamReader &reader)
    self.uglySide.call(
        'ritual_ZN14DomButtonGroup4readER16QXmlStreamReader',
        self._addressOf(reader),
    )

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomButtonGroup::write(QXmlStreamWriter &writer, const
    QString &tagName) const'.

    Qt's own words: https://doc.qt.io/qt-6/dombuttongroup.html#write

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tagName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void DomButtonGroup::write(QXmlStreamWriter &writer, const QString
    #      &tagName) const
    self.uglySide.call(
        'ritual_ZNK14DomButtonGroup5writeER16QXmlStreamWriterRK7QString',
        self._addressOf(writer), tagName,
    )

  def clearAttributeName(self) -> None:
    """
    Calls Qt's 'void DomButtonGroup::clearAttributeName()'.

    Qt's own words:
    https://doc.qt.io/qt-6/dombuttongroup.html#clearAttributeName
    """
    #  void DomButtonGroup::clearAttributeName()
    self.uglySide.call('ritual_ZN14DomButtonGroup18clearAttributeNameEv')


#  Qt's 'QList<DomButtonGroup *>': the list of DomButtonGroup, which
#  'QList[DomButtonGroup]' gives. It is made here, so that there is one as
#  soon as there can be a DomButtonGroup.
QList.createSpecialization(
    DomButtonGroup, 'address',
    make='ritual_list_make_DomButtonGroup_ptr',
    add='ritual_list_add_DomButtonGroup_ptr',
    size='ritual_list_size_DomButtonGroup_ptr',
    at='ritual_list_at_DomButtonGroup_ptr',
    drop='ritual_list_drop_DomButtonGroup_ptr',
)
