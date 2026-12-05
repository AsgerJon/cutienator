"""
DomActionRef binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means DomActionRef to be private: it declares the class in a header it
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


class DomActionRef(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DomActionRef: a plain Python object standing in front
  of one C++ DomActionRef.

  What exists
  -----------

  Every function of Qt's DomActionRef that has a ritual and that Python can
  call so far, 6 names in all: 'read', 'write', 'hasAttributeName',
  'attributeName', 'setAttributeName', 'clearAttributeName'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  DomActionRef that Python can read are attributes, 2 in all: 'm_attr_name',
  'm_has_attr_name'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DomActionRef::~DomActionRef()': the destructor: Python never
    removes a C++ DomActionRef.

  What has no ritual
  ------------------

  4 of the 12 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ DomActionRef is created at the first use, not by
    'DomActionRef(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DomActionRef.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DomActionRef'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DomActionRef, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_attr_name = Field()
  m_has_attr_name = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_attr_name.GET
  def _getM_attr_name(self) -> str:
    """
    Reads Qt's data member 'QString DomActionRef::m_attr_name'.
    """
    #  reads the data member QString DomActionRef::m_attr_name
    return self.uglySide.call('ritual_get_12DomActionRef11m_attr_name')

  @m_has_attr_name.GET
  def _getM_has_attr_name(self) -> bool:
    """
    Reads Qt's data member 'bool DomActionRef::m_has_attr_name'.
    """
    #  reads the data member bool DomActionRef::m_has_attr_name
    return self.uglySide.call('ritual_get_12DomActionRef15m_has_attr_name')

  def hasAttributeName(self) -> bool:
    """
    Calls Qt's 'bool DomActionRef::hasAttributeName() const'.

    Qt's own words: https://doc.qt.io/qt-6/domactionref.html#hasAttributeName
    """
    #  bool DomActionRef::hasAttributeName() const
    return self.uglySide.call('ritual_ZNK12DomActionRef16hasAttributeNameEv')

  def attributeName(self) -> str:
    """
    Calls Qt's 'QString DomActionRef::attributeName() const'.

    Qt's own words: https://doc.qt.io/qt-6/domactionref.html#attributeName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomActionRef::attributeName() const
    return self.uglySide.call('ritual_ZNK12DomActionRef13attributeNameEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_attr_name.SET
  def _setM_attr_name(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomActionRef::m_attr_name'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_attr_name', value, str)
    #  writes the data member QString DomActionRef::m_attr_name
    self.uglySide.call('ritual_set_12DomActionRef11m_attr_name', value)

  @m_has_attr_name.SET
  def _setM_has_attr_name(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomActionRef::m_has_attr_name'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_name', value, bool)
    #  writes the data member bool DomActionRef::m_has_attr_name
    self.uglySide.call('ritual_set_12DomActionRef15m_has_attr_name', value)

  @overload(str)
  def setAttributeName(self, a: str) -> None:
    """
    Calls Qt's 'void DomActionRef::setAttributeName(const QString &a)'.

    Qt's own words: https://doc.qt.io/qt-6/domactionref.html#setAttributeName

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomActionRef::setAttributeName(const QString &a)
    self.uglySide.call(
        'ritual_ZN12DomActionRef16setAttributeNameERK7QString', a,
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
    Notes what was given, for Qt's 'DomActionRef::DomActionRef()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/domactionref.html#DomActionRef
    """
    #  DomActionRef::DomActionRef()
    self._noteCreation(DomActionRef, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN12DomActionRefC1Ev',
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
    Calls Qt's 'void DomActionRef::read(QXmlStreamReader &reader)'.

    Qt's own words: https://doc.qt.io/qt-6/domactionref.html#read

    Parameters
    ----------

    reader : QXmlStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DomActionRef::read(QXmlStreamReader &reader)
    self.uglySide.call(
        'ritual_ZN12DomActionRef4readER16QXmlStreamReader',
        self._addressOf(reader),
    )

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomActionRef::write(QXmlStreamWriter &writer, const
    QString &tagName) const'.

    Qt's own words: https://doc.qt.io/qt-6/domactionref.html#write

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tagName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void DomActionRef::write(QXmlStreamWriter &writer, const QString
    #      &tagName) const
    self.uglySide.call(
        'ritual_ZNK12DomActionRef5writeER16QXmlStreamWriterRK7QString',
        self._addressOf(writer), tagName,
    )

  def clearAttributeName(self) -> None:
    """
    Calls Qt's 'void DomActionRef::clearAttributeName()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domactionref.html#clearAttributeName
    """
    #  void DomActionRef::clearAttributeName()
    self.uglySide.call('ritual_ZN12DomActionRef18clearAttributeNameEv')


#  Qt's 'QList<DomActionRef *>': the list of DomActionRef, which
#  'QList[DomActionRef]' gives. It is made here, so that there is one as soon
#  as there can be a DomActionRef.
QList.createSpecialization(
    DomActionRef, 'address',
    make='ritual_list_make_DomActionRef_ptr',
    add='ritual_list_add_DomActionRef_ptr',
    size='ritual_list_size_DomActionRef_ptr',
    at='ritual_list_at_DomActionRef_ptr',
    drop='ritual_list_drop_DomActionRef_ptr',
)
