"""
DomResource binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means DomResource to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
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


class DomResource(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DomResource: a plain Python object standing in front
  of one C++ DomResource.

  What exists
  -----------

  Every function of Qt's DomResource that has a ritual and that Python can
  call so far, 6 names in all: 'read', 'write', 'hasAttributeLocation',
  'attributeLocation', 'setAttributeLocation', 'clearAttributeLocation'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  DomResource that Python can read are attributes, 2 in all:
  'm_attr_location', 'm_has_attr_location'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DomResource::~DomResource()': the destructor: Python never removes
    a C++ DomResource.

  What has no ritual
  ------------------

  4 of the 12 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ DomResource is created at the first use, not by
    'DomResource(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DomResource.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DomResource'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DomResource, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_attr_location = Field()
  m_has_attr_location = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_attr_location.GET
  def _getM_attr_location(self) -> str:
    """
    Reads Qt's data member 'QString DomResource::m_attr_location'.
    """
    #  reads the data member QString DomResource::m_attr_location
    return self.uglySide.call('ritual_get_11DomResource15m_attr_location')

  @m_has_attr_location.GET
  def _getM_has_attr_location(self) -> bool:
    """
    Reads Qt's data member 'bool DomResource::m_has_attr_location'.
    """
    #  reads the data member bool DomResource::m_has_attr_location
    return self.uglySide.call(
        'ritual_get_11DomResource19m_has_attr_location',
    )

  def hasAttributeLocation(self) -> bool:
    """
    Calls Qt's 'bool DomResource::hasAttributeLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresource.html#hasAttributeLocation
    """
    #  bool DomResource::hasAttributeLocation() const
    return self.uglySide.call(
        'ritual_ZNK11DomResource20hasAttributeLocationEv',
    )

  def attributeLocation(self) -> str:
    """
    Calls Qt's 'QString DomResource::attributeLocation() const'.

    Qt's own words: https://doc.qt.io/qt-6/domresource.html#attributeLocation

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomResource::attributeLocation() const
    return self.uglySide.call('ritual_ZNK11DomResource17attributeLocationEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_attr_location.SET
  def _setM_attr_location(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomResource::m_attr_location'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_attr_location', value, str)
    #  writes the data member QString DomResource::m_attr_location
    self.uglySide.call('ritual_set_11DomResource15m_attr_location', value)

  @m_has_attr_location.SET
  def _setM_has_attr_location(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomResource::m_has_attr_location'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_location', value, bool)
    #  writes the data member bool DomResource::m_has_attr_location
    self.uglySide.call(
        'ritual_set_11DomResource19m_has_attr_location', value,
    )

  @overload(str)
  def setAttributeLocation(self, a: str) -> None:
    """
    Calls Qt's 'void DomResource::setAttributeLocation(const QString &a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresource.html#setAttributeLocation

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomResource::setAttributeLocation(const QString &a)
    self.uglySide.call(
        'ritual_ZN11DomResource20setAttributeLocationERK7QString', a,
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
    Notes what was given, for Qt's 'DomResource::DomResource()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/domresource.html#DomResource
    """
    #  DomResource::DomResource()
    self._noteCreation(DomResource, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN11DomResourceC1Ev',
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
    Calls Qt's 'void DomResource::read(QXmlStreamReader &reader)'.

    Qt's own words: https://doc.qt.io/qt-6/domresource.html#read

    Parameters
    ----------

    reader : QXmlStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DomResource::read(QXmlStreamReader &reader)
    self.uglySide.call(
        'ritual_ZN11DomResource4readER16QXmlStreamReader',
        self._addressOf(reader),
    )

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomResource::write(QXmlStreamWriter &writer, const
    QString &tagName) const'.

    Qt's own words: https://doc.qt.io/qt-6/domresource.html#write

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tagName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void DomResource::write(QXmlStreamWriter &writer, const QString
    #      &tagName) const
    self.uglySide.call(
        'ritual_ZNK11DomResource5writeER16QXmlStreamWriterRK7QString',
        self._addressOf(writer), tagName,
    )

  def clearAttributeLocation(self) -> None:
    """
    Calls Qt's 'void DomResource::clearAttributeLocation()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresource.html#clearAttributeLocation
    """
    #  void DomResource::clearAttributeLocation()
    self.uglySide.call('ritual_ZN11DomResource22clearAttributeLocationEv')


#  Qt's 'QList<DomResource *>': the list of DomResource, which
#  'QList[DomResource]' gives. It is made here, so that there is one as soon
#  as there can be a DomResource.
QList.createSpecialization(
    DomResource, 'address',
    make='ritual_list_make_DomResource_ptr',
    add='ritual_list_add_DomResource_ptr',
    size='ritual_list_size_DomResource_ptr',
    at='ritual_list_at_DomResource_ptr',
    drop='ritual_list_drop_DomResource_ptr',
)
