"""
DomHeader binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means DomHeader to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QXmlStreamReader, QXmlStreamWriter
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']


class DomHeader(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DomHeader: a plain Python object standing in front of
  one C++ DomHeader.

  What exists
  -----------

  Every function of Qt's DomHeader that has a ritual and that Python can call
  so far, 8 names in all: 'read', 'write', 'text', 'setText',
  'hasAttributeLocation', 'attributeLocation', 'setAttributeLocation',
  'clearAttributeLocation'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's DomHeader that Python can read are
  attributes, 3 in all: 'm_text', 'm_attr_location', 'm_has_attr_location';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DomHeader::~DomHeader()': the destructor: Python never removes a
    C++ DomHeader.

  What has no ritual
  ------------------

  4 of the 14 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ DomHeader is created at the first use, not by 'DomHeader(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DomHeader.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DomHeader'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DomHeader, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_text = Field()
  m_attr_location = Field()
  m_has_attr_location = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_text.GET
  def _getM_text(self) -> str:
    """
    Reads Qt's data member 'QString DomHeader::m_text'.
    """
    #  reads the data member QString DomHeader::m_text
    return self.uglySide.call('ritual_get_9DomHeader6m_text')

  @m_attr_location.GET
  def _getM_attr_location(self) -> str:
    """
    Reads Qt's data member 'QString DomHeader::m_attr_location'.
    """
    #  reads the data member QString DomHeader::m_attr_location
    return self.uglySide.call('ritual_get_9DomHeader15m_attr_location')

  @m_has_attr_location.GET
  def _getM_has_attr_location(self) -> bool:
    """
    Reads Qt's data member 'bool DomHeader::m_has_attr_location'.
    """
    #  reads the data member bool DomHeader::m_has_attr_location
    return self.uglySide.call('ritual_get_9DomHeader19m_has_attr_location')

  def text(self) -> str:
    """
    Calls Qt's 'QString DomHeader::text() const'.

    Qt's own words: https://doc.qt.io/qt-6/domheader.html#text

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomHeader::text() const
    return self.uglySide.call('ritual_ZNK9DomHeader4textEv')

  def hasAttributeLocation(self) -> bool:
    """
    Calls Qt's 'bool DomHeader::hasAttributeLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domheader.html#hasAttributeLocation
    """
    #  bool DomHeader::hasAttributeLocation() const
    return self.uglySide.call('ritual_ZNK9DomHeader20hasAttributeLocationEv')

  def attributeLocation(self) -> str:
    """
    Calls Qt's 'QString DomHeader::attributeLocation() const'.

    Qt's own words: https://doc.qt.io/qt-6/domheader.html#attributeLocation

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomHeader::attributeLocation() const
    return self.uglySide.call('ritual_ZNK9DomHeader17attributeLocationEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_text.SET
  def _setM_text(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomHeader::m_text'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_text', value, str)
    #  writes the data member QString DomHeader::m_text
    self.uglySide.call('ritual_set_9DomHeader6m_text', value)

  @m_attr_location.SET
  def _setM_attr_location(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomHeader::m_attr_location'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_attr_location', value, str)
    #  writes the data member QString DomHeader::m_attr_location
    self.uglySide.call('ritual_set_9DomHeader15m_attr_location', value)

  @m_has_attr_location.SET
  def _setM_has_attr_location(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomHeader::m_has_attr_location'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_location', value, bool)
    #  writes the data member bool DomHeader::m_has_attr_location
    self.uglySide.call('ritual_set_9DomHeader19m_has_attr_location', value)

  @overload(str)
  def setText(self, s: str) -> None:
    """
    Calls Qt's 'void DomHeader::setText(const QString &s)'.

    Qt's own words: https://doc.qt.io/qt-6/domheader.html#setText

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomHeader::setText(const QString &s)
    self.uglySide.call('ritual_ZN9DomHeader7setTextERK7QString', s)

  @overload(str)
  def setAttributeLocation(self, a: str) -> None:
    """
    Calls Qt's 'void DomHeader::setAttributeLocation(const QString &a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domheader.html#setAttributeLocation

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomHeader::setAttributeLocation(const QString &a)
    self.uglySide.call(
        'ritual_ZN9DomHeader20setAttributeLocationERK7QString', a,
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
    Notes what was given, for Qt's 'DomHeader::DomHeader()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/domheader.html#DomHeader
    """
    #  DomHeader::DomHeader()
    self._noteCreation(DomHeader, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN9DomHeaderC1Ev',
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
    Calls Qt's 'void DomHeader::read(QXmlStreamReader &reader)'.

    Qt's own words: https://doc.qt.io/qt-6/domheader.html#read

    Parameters
    ----------

    reader : QXmlStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DomHeader::read(QXmlStreamReader &reader)
    self.uglySide.call(
        'ritual_ZN9DomHeader4readER16QXmlStreamReader',
        self._addressOf(reader),
    )

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomHeader::write(QXmlStreamWriter &writer, const QString
    &tagName) const'.

    Qt's own words: https://doc.qt.io/qt-6/domheader.html#write

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tagName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void DomHeader::write(QXmlStreamWriter &writer, const QString
    #      &tagName) const
    self.uglySide.call(
        'ritual_ZNK9DomHeader5writeER16QXmlStreamWriterRK7QString',
        self._addressOf(writer), tagName,
    )

  def clearAttributeLocation(self) -> None:
    """
    Calls Qt's 'void DomHeader::clearAttributeLocation()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domheader.html#clearAttributeLocation
    """
    #  void DomHeader::clearAttributeLocation()
    self.uglySide.call('ritual_ZN9DomHeader22clearAttributeLocationEv')
