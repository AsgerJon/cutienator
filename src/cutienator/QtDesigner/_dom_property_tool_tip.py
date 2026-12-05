"""
DomPropertyToolTip binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means DomPropertyToolTip to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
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


class DomPropertyToolTip(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DomPropertyToolTip: a plain Python object standing in
  front of one C++ DomPropertyToolTip.

  What exists
  -----------

  Every function of Qt's DomPropertyToolTip that has a ritual and that Python
  can call so far, 6 names in all: 'read', 'write', 'hasAttributeName',
  'attributeName', 'setAttributeName', 'clearAttributeName'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  DomPropertyToolTip that Python can read are attributes, 2 in all:
  'm_attr_name', 'm_has_attr_name'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DomPropertyToolTip::~DomPropertyToolTip()': the destructor: Python
    never removes a C++ DomPropertyToolTip.

  What has no ritual
  ------------------

  4 of the 12 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ DomPropertyToolTip is created at the first use, not by
    'DomPropertyToolTip(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DomPropertyToolTip.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DomPropertyToolTip'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DomPropertyToolTip, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_attr_name = Field()
  m_has_attr_name = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_attr_name.GET
  def _getM_attr_name(self) -> str:
    """
    Reads Qt's data member 'QString DomPropertyToolTip::m_attr_name'.
    """
    #  reads the data member QString DomPropertyToolTip::m_attr_name
    return self.uglySide.call('ritual_get_18DomPropertyToolTip11m_attr_name')

  @m_has_attr_name.GET
  def _getM_has_attr_name(self) -> bool:
    """
    Reads Qt's data member 'bool DomPropertyToolTip::m_has_attr_name'.
    """
    #  reads the data member bool DomPropertyToolTip::m_has_attr_name
    return self.uglySide.call(
        'ritual_get_18DomPropertyToolTip15m_has_attr_name',
    )

  def hasAttributeName(self) -> bool:
    """
    Calls Qt's 'bool DomPropertyToolTip::hasAttributeName() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/dompropertytooltip.html#hasAttributeName
    """
    #  bool DomPropertyToolTip::hasAttributeName() const
    return self.uglySide.call(
        'ritual_ZNK18DomPropertyToolTip16hasAttributeNameEv',
    )

  def attributeName(self) -> str:
    """
    Calls Qt's 'QString DomPropertyToolTip::attributeName() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/dompropertytooltip.html#attributeName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomPropertyToolTip::attributeName() const
    return self.uglySide.call(
        'ritual_ZNK18DomPropertyToolTip13attributeNameEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_attr_name.SET
  def _setM_attr_name(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomPropertyToolTip::m_attr_name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_attr_name', value, str)
    #  writes the data member QString DomPropertyToolTip::m_attr_name
    self.uglySide.call('ritual_set_18DomPropertyToolTip11m_attr_name', value)

  @m_has_attr_name.SET
  def _setM_has_attr_name(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomPropertyToolTip::m_has_attr_name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_name', value, bool)
    #  writes the data member bool DomPropertyToolTip::m_has_attr_name
    self.uglySide.call(
        'ritual_set_18DomPropertyToolTip15m_has_attr_name', value,
    )

  @overload(str)
  def setAttributeName(self, a: str) -> None:
    """
    Calls Qt's 'void DomPropertyToolTip::setAttributeName(const QString &a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/dompropertytooltip.html#setAttributeName

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomPropertyToolTip::setAttributeName(const QString &a)
    self.uglySide.call(
        'ritual_ZN18DomPropertyToolTip16setAttributeNameERK7QString', a,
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
    'DomPropertyToolTip::DomPropertyToolTip()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/dompropertytooltip.html#DomPropertyToolTip
    """
    #  DomPropertyToolTip::DomPropertyToolTip()
    self._noteCreation(DomPropertyToolTip, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN18DomPropertyToolTipC1Ev',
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
    Calls Qt's 'void DomPropertyToolTip::read(QXmlStreamReader &reader)'.

    Qt's own words: https://doc.qt.io/qt-6/dompropertytooltip.html#read

    Parameters
    ----------

    reader : QXmlStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DomPropertyToolTip::read(QXmlStreamReader &reader)
    self.uglySide.call(
        'ritual_ZN18DomPropertyToolTip4readER16QXmlStreamReader',
        self._addressOf(reader),
    )

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomPropertyToolTip::write(QXmlStreamWriter &writer,
    const QString &tagName) const'.

    Qt's own words: https://doc.qt.io/qt-6/dompropertytooltip.html#write

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tagName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void DomPropertyToolTip::write(QXmlStreamWriter &writer, const QString
    #      &tagName) const
    self.uglySide.call(
        'ritual_ZNK18DomPropertyToolTip5writeER16QXmlStreamWriterRK7QString',
        self._addressOf(writer), tagName,
    )

  def clearAttributeName(self) -> None:
    """
    Calls Qt's 'void DomPropertyToolTip::clearAttributeName()'.

    Qt's own words:
    https://doc.qt.io/qt-6/dompropertytooltip.html#clearAttributeName
    """
    #  void DomPropertyToolTip::clearAttributeName()
    self.uglySide.call('ritual_ZN18DomPropertyToolTip18clearAttributeNameEv')


#  Qt's 'QList<DomPropertyToolTip *>': the list of DomPropertyToolTip, which
#  'QList[DomPropertyToolTip]' gives. It is made here, so that there is one
#  as soon as there can be a DomPropertyToolTip.
QList.createSpecialization(
    DomPropertyToolTip, 'address',
    make='ritual_list_make_DomPropertyToolTip_ptr',
    add='ritual_list_add_DomPropertyToolTip_ptr',
    size='ritual_list_size_DomPropertyToolTip_ptr',
    at='ritual_list_at_DomPropertyToolTip_ptr',
    drop='ritual_list_drop_DomPropertyToolTip_ptr',
)
