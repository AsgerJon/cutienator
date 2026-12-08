"""
DomStringPropertySpecification binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means DomStringPropertySpecification to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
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


class DomStringPropertySpecification(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DomStringPropertySpecification: a plain Python object
  standing in front of one C++ DomStringPropertySpecification.

  What exists
  -----------

  Every function of Qt's DomStringPropertySpecification that has a ritual and
  that Python can call so far, 14 names in all: 'read', 'write',
  'hasAttributeName', 'attributeName', 'setAttributeName',
  'clearAttributeName', 'hasAttributeType', 'attributeType',
  'setAttributeType', 'clearAttributeType', 'hasAttributeNotr',
  'attributeNotr', 'setAttributeNotr', 'clearAttributeNotr'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  DomStringPropertySpecification that Python can read are attributes, 6 in
  all: 'm_attr_name', 'm_has_attr_name', 'm_attr_type', 'm_has_attr_type',
  'm_attr_notr', 'm_has_attr_notr'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DomStringPropertySpecification::~DomStringPropertySpecification()':
    the destructor: Python never removes a C++
    DomStringPropertySpecification.

  What has no ritual
  ------------------

  4 of the 20 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ DomStringPropertySpecification is created at the first use, not
    by 'DomStringPropertySpecification(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DomStringPropertySpecification.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DomStringPropertySpecification'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DomStringPropertySpecification, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_attr_name = Field()
  m_has_attr_name = Field()
  m_attr_type = Field()
  m_has_attr_type = Field()
  m_attr_notr = Field()
  m_has_attr_notr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_attr_name.GET
  def _getM_attr_name(self) -> str:
    """
    Reads Qt's data member 'QString
    DomStringPropertySpecification::m_attr_name'.
    """
    #  reads the data member QString
    #      DomStringPropertySpecification::m_attr_name
    return self.uglySide.call(
        'ritual_get_30DomStringPropertySpecification11m_attr_name',
    )

  @m_has_attr_name.GET
  def _getM_has_attr_name(self) -> bool:
    """
    Reads Qt's data member 'bool
    DomStringPropertySpecification::m_has_attr_name'.
    """
    #  reads the data member bool
    #      DomStringPropertySpecification::m_has_attr_name
    return self.uglySide.call(
        'ritual_get_30DomStringPropertySpecification15m_has_attr_name',
    )

  @m_attr_type.GET
  def _getM_attr_type(self) -> str:
    """
    Reads Qt's data member 'QString
    DomStringPropertySpecification::m_attr_type'.
    """
    #  reads the data member QString
    #      DomStringPropertySpecification::m_attr_type
    return self.uglySide.call(
        'ritual_get_30DomStringPropertySpecification11m_attr_type',
    )

  @m_has_attr_type.GET
  def _getM_has_attr_type(self) -> bool:
    """
    Reads Qt's data member 'bool
    DomStringPropertySpecification::m_has_attr_type'.
    """
    #  reads the data member bool
    #      DomStringPropertySpecification::m_has_attr_type
    return self.uglySide.call(
        'ritual_get_30DomStringPropertySpecification15m_has_attr_type',
    )

  @m_attr_notr.GET
  def _getM_attr_notr(self) -> str:
    """
    Reads Qt's data member 'QString
    DomStringPropertySpecification::m_attr_notr'.
    """
    #  reads the data member QString
    #      DomStringPropertySpecification::m_attr_notr
    return self.uglySide.call(
        'ritual_get_30DomStringPropertySpecification11m_attr_notr',
    )

  @m_has_attr_notr.GET
  def _getM_has_attr_notr(self) -> bool:
    """
    Reads Qt's data member 'bool
    DomStringPropertySpecification::m_has_attr_notr'.
    """
    #  reads the data member bool
    #      DomStringPropertySpecification::m_has_attr_notr
    return self.uglySide.call(
        'ritual_get_30DomStringPropertySpecification15m_has_attr_notr',
    )

  def hasAttributeName(self) -> bool:
    """
    Calls Qt's 'bool DomStringPropertySpecification::hasAttributeName()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domstringpropertyspecification.html
    """
    #  bool DomStringPropertySpecification::hasAttributeName() const
    return self.uglySide.call(
        'ritual_ZNK30DomStringPropertySpecification16hasAttributeNameEv',
    )

  def attributeName(self) -> str:
    """
    Calls Qt's 'QString DomStringPropertySpecification::attributeName()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domstringpropertyspecification.html#attributeName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomStringPropertySpecification::attributeName() const
    return self.uglySide.call(
        'ritual_ZNK30DomStringPropertySpecification13attributeNameEv',
    )

  def hasAttributeType(self) -> bool:
    """
    Calls Qt's 'bool DomStringPropertySpecification::hasAttributeType()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domstringpropertyspecification.html
    """
    #  bool DomStringPropertySpecification::hasAttributeType() const
    return self.uglySide.call(
        'ritual_ZNK30DomStringPropertySpecification16hasAttributeTypeEv',
    )

  def attributeType(self) -> str:
    """
    Calls Qt's 'QString DomStringPropertySpecification::attributeType()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domstringpropertyspecification.html#attributeType

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomStringPropertySpecification::attributeType() const
    return self.uglySide.call(
        'ritual_ZNK30DomStringPropertySpecification13attributeTypeEv',
    )

  def hasAttributeNotr(self) -> bool:
    """
    Calls Qt's 'bool DomStringPropertySpecification::hasAttributeNotr()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domstringpropertyspecification.html
    """
    #  bool DomStringPropertySpecification::hasAttributeNotr() const
    return self.uglySide.call(
        'ritual_ZNK30DomStringPropertySpecification16hasAttributeNotrEv',
    )

  def attributeNotr(self) -> str:
    """
    Calls Qt's 'QString DomStringPropertySpecification::attributeNotr()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domstringpropertyspecification.html#attributeNotr

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomStringPropertySpecification::attributeNotr() const
    return self.uglySide.call(
        'ritual_ZNK30DomStringPropertySpecification13attributeNotrEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_attr_name.SET
  def _setM_attr_name(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    DomStringPropertySpecification::m_attr_name'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_attr_name', value, str)
    #  writes the data member QString
    #      DomStringPropertySpecification::m_attr_name
    self.uglySide.call(
        'ritual_set_30DomStringPropertySpecification11m_attr_name', value,
    )

  @m_has_attr_name.SET
  def _setM_has_attr_name(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    DomStringPropertySpecification::m_has_attr_name'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_name', value, bool)
    #  writes the data member bool
    #      DomStringPropertySpecification::m_has_attr_name
    self.uglySide.call(
        'ritual_set_30DomStringPropertySpecification15m_has_attr_name',
        value,
    )

  @m_attr_type.SET
  def _setM_attr_type(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    DomStringPropertySpecification::m_attr_type'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_attr_type', value, str)
    #  writes the data member QString
    #      DomStringPropertySpecification::m_attr_type
    self.uglySide.call(
        'ritual_set_30DomStringPropertySpecification11m_attr_type', value,
    )

  @m_has_attr_type.SET
  def _setM_has_attr_type(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    DomStringPropertySpecification::m_has_attr_type'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_type', value, bool)
    #  writes the data member bool
    #      DomStringPropertySpecification::m_has_attr_type
    self.uglySide.call(
        'ritual_set_30DomStringPropertySpecification15m_has_attr_type',
        value,
    )

  @m_attr_notr.SET
  def _setM_attr_notr(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    DomStringPropertySpecification::m_attr_notr'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_attr_notr', value, str)
    #  writes the data member QString
    #      DomStringPropertySpecification::m_attr_notr
    self.uglySide.call(
        'ritual_set_30DomStringPropertySpecification11m_attr_notr', value,
    )

  @m_has_attr_notr.SET
  def _setM_has_attr_notr(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    DomStringPropertySpecification::m_has_attr_notr'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_notr', value, bool)
    #  writes the data member bool
    #      DomStringPropertySpecification::m_has_attr_notr
    self.uglySide.call(
        'ritual_set_30DomStringPropertySpecification15m_has_attr_notr',
        value,
    )

  @overload(str)
  def setAttributeName(self, a: str) -> None:
    """
    Calls Qt's 'void DomStringPropertySpecification::setAttributeName(const
    QString &a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domstringpropertyspecification.html

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomStringPropertySpecification::setAttributeName(const QString
    #      &a)
    self.uglySide.call(
        'ritual_ZN30DomStringPropertySpecification16setAttributeNameERK7QSt'
        'ring',
        a,
    )

  @overload(str)
  def setAttributeType(self, a: str) -> None:
    """
    Calls Qt's 'void DomStringPropertySpecification::setAttributeType(const
    QString &a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domstringpropertyspecification.html

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomStringPropertySpecification::setAttributeType(const QString
    #      &a)
    self.uglySide.call(
        'ritual_ZN30DomStringPropertySpecification16setAttributeTypeERK7QSt'
        'ring',
        a,
    )

  @overload(str)
  def setAttributeNotr(self, a: str) -> None:
    """
    Calls Qt's 'void DomStringPropertySpecification::setAttributeNotr(const
    QString &a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domstringpropertyspecification.html

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomStringPropertySpecification::setAttributeNotr(const QString
    #      &a)
    self.uglySide.call(
        'ritual_ZN30DomStringPropertySpecification16setAttributeNotrERK7QSt'
        'ring',
        a,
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
    Notes what was given, for Qt's
    'DomStringPropertySpecification::DomStringPropertySpecification()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/domstringpropertyspecification.html
    """
    #  DomStringPropertySpecification::DomStringPropertySpecification()
    self._noteCreation(
        DomStringPropertySpecification, lambda: Rituals.callFrom(
            'QtDesigner', 'ritual_ZN30DomStringPropertySpecificationC1Ev',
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
    Calls Qt's 'void DomStringPropertySpecification::read(QXmlStreamReader
    &reader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domstringpropertyspecification.html#read

    Parameters
    ----------

    reader : QXmlStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DomStringPropertySpecification::read(QXmlStreamReader &reader)
    self.uglySide.call(
        'ritual_ZN30DomStringPropertySpecification4readER16QXmlStreamReader',
        self._addressOf(reader),
    )

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomStringPropertySpecification::write(QXmlStreamWriter
    &writer, const QString &tagName) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domstringpropertyspecification.html#write

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tagName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void DomStringPropertySpecification::write(QXmlStreamWriter &writer,
    #      const QString &tagName) const
    self.uglySide.call(
        'ritual_ZNK30DomStringPropertySpecification5writeER16QXmlStreamWrit'
        'erRK7QString',
        self._addressOf(writer), tagName,
    )

  def clearAttributeName(self) -> None:
    """
    Calls Qt's 'void DomStringPropertySpecification::clearAttributeName()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domstringpropertyspecification.html
    """
    #  void DomStringPropertySpecification::clearAttributeName()
    self.uglySide.call(
        'ritual_ZN30DomStringPropertySpecification18clearAttributeNameEv',
    )

  def clearAttributeType(self) -> None:
    """
    Calls Qt's 'void DomStringPropertySpecification::clearAttributeType()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domstringpropertyspecification.html
    """
    #  void DomStringPropertySpecification::clearAttributeType()
    self.uglySide.call(
        'ritual_ZN30DomStringPropertySpecification18clearAttributeTypeEv',
    )

  def clearAttributeNotr(self) -> None:
    """
    Calls Qt's 'void DomStringPropertySpecification::clearAttributeNotr()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domstringpropertyspecification.html
    """
    #  void DomStringPropertySpecification::clearAttributeNotr()
    self.uglySide.call(
        'ritual_ZN30DomStringPropertySpecification18clearAttributeNotrEv',
    )


#  Qt's 'QList<DomStringPropertySpecification *>': the list of
#  DomStringPropertySpecification, which
#  'QList[DomStringPropertySpecification]' gives. It is made here, so that
#  there is one as soon as there can be a DomStringPropertySpecification.
QList.createSpecialization(
    DomStringPropertySpecification, 'address',
    make='ritual_list_make_DomStringPropertySpecification_ptr',
    add='ritual_list_add_DomStringPropertySpecification_ptr',
    size='ritual_list_size_DomStringPropertySpecification_ptr',
    at='ritual_list_at_DomStringPropertySpecification_ptr',
    drop='ritual_list_drop_DomStringPropertySpecification_ptr',
)
