"""
DomInclude binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means DomInclude to be private: it declares the class in a header it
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


class DomInclude(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DomInclude: a plain Python object standing in front
  of one C++ DomInclude.

  What exists
  -----------

  Every function of Qt's DomInclude that has a ritual and that Python can
  call so far, 12 names in all: 'read', 'write', 'text', 'setText',
  'hasAttributeLocation', 'attributeLocation', 'setAttributeLocation',
  'clearAttributeLocation', 'hasAttributeImpldecl', 'attributeImpldecl',
  'setAttributeImpldecl', 'clearAttributeImpldecl'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's DomInclude that
  Python can read are attributes, 5 in all: 'm_text', 'm_attr_location',
  'm_has_attr_location', 'm_attr_impldecl', 'm_has_attr_impldecl'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DomInclude::~DomInclude()': the destructor: Python never removes a
    C++ DomInclude.

  What has no ritual
  ------------------

  4 of the 18 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ DomInclude is created at the first use, not by 'DomInclude(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DomInclude.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DomInclude'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DomInclude, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_text = Field()
  m_attr_location = Field()
  m_has_attr_location = Field()
  m_attr_impldecl = Field()
  m_has_attr_impldecl = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_text.GET
  def _getM_text(self) -> str:
    """
    Reads Qt's data member 'QString DomInclude::m_text'.
    """
    #  reads the data member QString DomInclude::m_text
    return self.uglySide.call('ritual_get_10DomInclude6m_text')

  @m_attr_location.GET
  def _getM_attr_location(self) -> str:
    """
    Reads Qt's data member 'QString DomInclude::m_attr_location'.
    """
    #  reads the data member QString DomInclude::m_attr_location
    return self.uglySide.call('ritual_get_10DomInclude15m_attr_location')

  @m_has_attr_location.GET
  def _getM_has_attr_location(self) -> bool:
    """
    Reads Qt's data member 'bool DomInclude::m_has_attr_location'.
    """
    #  reads the data member bool DomInclude::m_has_attr_location
    return self.uglySide.call('ritual_get_10DomInclude19m_has_attr_location')

  @m_attr_impldecl.GET
  def _getM_attr_impldecl(self) -> str:
    """
    Reads Qt's data member 'QString DomInclude::m_attr_impldecl'.
    """
    #  reads the data member QString DomInclude::m_attr_impldecl
    return self.uglySide.call('ritual_get_10DomInclude15m_attr_impldecl')

  @m_has_attr_impldecl.GET
  def _getM_has_attr_impldecl(self) -> bool:
    """
    Reads Qt's data member 'bool DomInclude::m_has_attr_impldecl'.
    """
    #  reads the data member bool DomInclude::m_has_attr_impldecl
    return self.uglySide.call('ritual_get_10DomInclude19m_has_attr_impldecl')

  def text(self) -> str:
    """
    Calls Qt's 'QString DomInclude::text() const'.

    Qt's own words: https://doc.qt.io/qt-6/dominclude.html#text

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomInclude::text() const
    return self.uglySide.call('ritual_ZNK10DomInclude4textEv')

  def hasAttributeLocation(self) -> bool:
    """
    Calls Qt's 'bool DomInclude::hasAttributeLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/dominclude.html#hasAttributeLocation
    """
    #  bool DomInclude::hasAttributeLocation() const
    return self.uglySide.call(
        'ritual_ZNK10DomInclude20hasAttributeLocationEv',
    )

  def attributeLocation(self) -> str:
    """
    Calls Qt's 'QString DomInclude::attributeLocation() const'.

    Qt's own words: https://doc.qt.io/qt-6/dominclude.html#attributeLocation

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomInclude::attributeLocation() const
    return self.uglySide.call('ritual_ZNK10DomInclude17attributeLocationEv')

  def hasAttributeImpldecl(self) -> bool:
    """
    Calls Qt's 'bool DomInclude::hasAttributeImpldecl() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/dominclude.html#hasAttributeImpldecl
    """
    #  bool DomInclude::hasAttributeImpldecl() const
    return self.uglySide.call(
        'ritual_ZNK10DomInclude20hasAttributeImpldeclEv',
    )

  def attributeImpldecl(self) -> str:
    """
    Calls Qt's 'QString DomInclude::attributeImpldecl() const'.

    Qt's own words: https://doc.qt.io/qt-6/dominclude.html#attributeImpldecl

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomInclude::attributeImpldecl() const
    return self.uglySide.call('ritual_ZNK10DomInclude17attributeImpldeclEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_text.SET
  def _setM_text(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomInclude::m_text'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_text', value, str)
    #  writes the data member QString DomInclude::m_text
    self.uglySide.call('ritual_set_10DomInclude6m_text', value)

  @m_attr_location.SET
  def _setM_attr_location(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomInclude::m_attr_location'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_attr_location', value, str)
    #  writes the data member QString DomInclude::m_attr_location
    self.uglySide.call('ritual_set_10DomInclude15m_attr_location', value)

  @m_has_attr_location.SET
  def _setM_has_attr_location(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomInclude::m_has_attr_location'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_location', value, bool)
    #  writes the data member bool DomInclude::m_has_attr_location
    self.uglySide.call('ritual_set_10DomInclude19m_has_attr_location', value)

  @m_attr_impldecl.SET
  def _setM_attr_impldecl(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomInclude::m_attr_impldecl'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_attr_impldecl', value, str)
    #  writes the data member QString DomInclude::m_attr_impldecl
    self.uglySide.call('ritual_set_10DomInclude15m_attr_impldecl', value)

  @m_has_attr_impldecl.SET
  def _setM_has_attr_impldecl(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomInclude::m_has_attr_impldecl'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_impldecl', value, bool)
    #  writes the data member bool DomInclude::m_has_attr_impldecl
    self.uglySide.call('ritual_set_10DomInclude19m_has_attr_impldecl', value)

  @overload(str)
  def setText(self, s: str) -> None:
    """
    Calls Qt's 'void DomInclude::setText(const QString &s)'.

    Qt's own words: https://doc.qt.io/qt-6/dominclude.html#setText

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomInclude::setText(const QString &s)
    self.uglySide.call('ritual_ZN10DomInclude7setTextERK7QString', s)

  @overload(str)
  def setAttributeLocation(self, a: str) -> None:
    """
    Calls Qt's 'void DomInclude::setAttributeLocation(const QString &a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/dominclude.html#setAttributeLocation

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomInclude::setAttributeLocation(const QString &a)
    self.uglySide.call(
        'ritual_ZN10DomInclude20setAttributeLocationERK7QString', a,
    )

  @overload(str)
  def setAttributeImpldecl(self, a: str) -> None:
    """
    Calls Qt's 'void DomInclude::setAttributeImpldecl(const QString &a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/dominclude.html#setAttributeImpldecl

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomInclude::setAttributeImpldecl(const QString &a)
    self.uglySide.call(
        'ritual_ZN10DomInclude20setAttributeImpldeclERK7QString', a,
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
    Notes what was given, for Qt's 'DomInclude::DomInclude()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/dominclude.html#DomInclude
    """
    #  DomInclude::DomInclude()
    self._noteCreation(DomInclude, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN10DomIncludeC1Ev',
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
    Calls Qt's 'void DomInclude::read(QXmlStreamReader &reader)'.

    Qt's own words: https://doc.qt.io/qt-6/dominclude.html#read

    Parameters
    ----------

    reader : QXmlStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DomInclude::read(QXmlStreamReader &reader)
    self.uglySide.call(
        'ritual_ZN10DomInclude4readER16QXmlStreamReader',
        self._addressOf(reader),
    )

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomInclude::write(QXmlStreamWriter &writer, const
    QString &tagName) const'.

    Qt's own words: https://doc.qt.io/qt-6/dominclude.html#write

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tagName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void DomInclude::write(QXmlStreamWriter &writer, const QString
    #      &tagName) const
    self.uglySide.call(
        'ritual_ZNK10DomInclude5writeER16QXmlStreamWriterRK7QString',
        self._addressOf(writer), tagName,
    )

  def clearAttributeLocation(self) -> None:
    """
    Calls Qt's 'void DomInclude::clearAttributeLocation()'.

    Qt's own words:
    https://doc.qt.io/qt-6/dominclude.html#clearAttributeLocation
    """
    #  void DomInclude::clearAttributeLocation()
    self.uglySide.call('ritual_ZN10DomInclude22clearAttributeLocationEv')

  def clearAttributeImpldecl(self) -> None:
    """
    Calls Qt's 'void DomInclude::clearAttributeImpldecl()'.

    Qt's own words:
    https://doc.qt.io/qt-6/dominclude.html#clearAttributeImpldecl
    """
    #  void DomInclude::clearAttributeImpldecl()
    self.uglySide.call('ritual_ZN10DomInclude22clearAttributeImpldeclEv')


#  Qt's 'QList<DomInclude *>': the list of DomInclude, which
#  'QList[DomInclude]' gives. It is made here, so that there is one as soon
#  as there can be a DomInclude.
QList.createSpecialization(
    DomInclude, 'address',
    make='ritual_list_make_DomInclude_ptr',
    add='ritual_list_add_DomInclude_ptr',
    size='ritual_list_size_DomInclude_ptr',
    at='ritual_list_at_DomInclude_ptr',
    drop='ritual_list_drop_DomInclude_ptr',
)
