"""
DomLocale binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means DomLocale to be private: it declares the class in a header it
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


class DomLocale(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DomLocale: a plain Python object standing in front of
  one C++ DomLocale.

  What exists
  -----------

  Every function of Qt's DomLocale that has a ritual and that Python can call
  so far, 10 names in all: 'read', 'write', 'hasAttributeLanguage',
  'attributeLanguage', 'setAttributeLanguage', 'clearAttributeLanguage',
  'hasAttributeCountry', 'attributeCountry', 'setAttributeCountry',
  'clearAttributeCountry'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's DomLocale that Python can read are
  attributes, 4 in all: 'm_attr_language', 'm_has_attr_language',
  'm_attr_country', 'm_has_attr_country'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DomLocale::~DomLocale()': the destructor: Python never removes a
    C++ DomLocale.

  What has no ritual
  ------------------

  4 of the 16 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ DomLocale is created at the first use, not by 'DomLocale(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DomLocale.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DomLocale'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DomLocale, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_attr_language = Field()
  m_has_attr_language = Field()
  m_attr_country = Field()
  m_has_attr_country = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_attr_language.GET
  def _getM_attr_language(self) -> str:
    """
    Reads Qt's data member 'QString DomLocale::m_attr_language'.
    """
    #  reads the data member QString DomLocale::m_attr_language
    return self.uglySide.call('ritual_get_9DomLocale15m_attr_language')

  @m_has_attr_language.GET
  def _getM_has_attr_language(self) -> bool:
    """
    Reads Qt's data member 'bool DomLocale::m_has_attr_language'.
    """
    #  reads the data member bool DomLocale::m_has_attr_language
    return self.uglySide.call('ritual_get_9DomLocale19m_has_attr_language')

  @m_attr_country.GET
  def _getM_attr_country(self) -> str:
    """
    Reads Qt's data member 'QString DomLocale::m_attr_country'.
    """
    #  reads the data member QString DomLocale::m_attr_country
    return self.uglySide.call('ritual_get_9DomLocale14m_attr_country')

  @m_has_attr_country.GET
  def _getM_has_attr_country(self) -> bool:
    """
    Reads Qt's data member 'bool DomLocale::m_has_attr_country'.
    """
    #  reads the data member bool DomLocale::m_has_attr_country
    return self.uglySide.call('ritual_get_9DomLocale18m_has_attr_country')

  def hasAttributeLanguage(self) -> bool:
    """
    Calls Qt's 'bool DomLocale::hasAttributeLanguage() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domlocale.html#hasAttributeLanguage
    """
    #  bool DomLocale::hasAttributeLanguage() const
    return self.uglySide.call('ritual_ZNK9DomLocale20hasAttributeLanguageEv')

  def attributeLanguage(self) -> str:
    """
    Calls Qt's 'QString DomLocale::attributeLanguage() const'.

    Qt's own words: https://doc.qt.io/qt-6/domlocale.html#attributeLanguage

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomLocale::attributeLanguage() const
    return self.uglySide.call('ritual_ZNK9DomLocale17attributeLanguageEv')

  def hasAttributeCountry(self) -> bool:
    """
    Calls Qt's 'bool DomLocale::hasAttributeCountry() const'.

    Qt's own words: https://doc.qt.io/qt-6/domlocale.html#hasAttributeCountry
    """
    #  bool DomLocale::hasAttributeCountry() const
    return self.uglySide.call('ritual_ZNK9DomLocale19hasAttributeCountryEv')

  def attributeCountry(self) -> str:
    """
    Calls Qt's 'QString DomLocale::attributeCountry() const'.

    Qt's own words: https://doc.qt.io/qt-6/domlocale.html#attributeCountry

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomLocale::attributeCountry() const
    return self.uglySide.call('ritual_ZNK9DomLocale16attributeCountryEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_attr_language.SET
  def _setM_attr_language(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomLocale::m_attr_language'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_attr_language', value, str)
    #  writes the data member QString DomLocale::m_attr_language
    self.uglySide.call('ritual_set_9DomLocale15m_attr_language', value)

  @m_has_attr_language.SET
  def _setM_has_attr_language(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomLocale::m_has_attr_language'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_language', value, bool)
    #  writes the data member bool DomLocale::m_has_attr_language
    self.uglySide.call('ritual_set_9DomLocale19m_has_attr_language', value)

  @m_attr_country.SET
  def _setM_attr_country(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomLocale::m_attr_country'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_attr_country', value, str)
    #  writes the data member QString DomLocale::m_attr_country
    self.uglySide.call('ritual_set_9DomLocale14m_attr_country', value)

  @m_has_attr_country.SET
  def _setM_has_attr_country(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomLocale::m_has_attr_country'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_country', value, bool)
    #  writes the data member bool DomLocale::m_has_attr_country
    self.uglySide.call('ritual_set_9DomLocale18m_has_attr_country', value)

  @overload(str)
  def setAttributeLanguage(self, a: str) -> None:
    """
    Calls Qt's 'void DomLocale::setAttributeLanguage(const QString &a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domlocale.html#setAttributeLanguage

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomLocale::setAttributeLanguage(const QString &a)
    self.uglySide.call(
        'ritual_ZN9DomLocale20setAttributeLanguageERK7QString', a,
    )

  @overload(str)
  def setAttributeCountry(self, a: str) -> None:
    """
    Calls Qt's 'void DomLocale::setAttributeCountry(const QString &a)'.

    Qt's own words: https://doc.qt.io/qt-6/domlocale.html#setAttributeCountry

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomLocale::setAttributeCountry(const QString &a)
    self.uglySide.call(
        'ritual_ZN9DomLocale19setAttributeCountryERK7QString', a,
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
    Notes what was given, for Qt's 'DomLocale::DomLocale()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/domlocale.html#DomLocale
    """
    #  DomLocale::DomLocale()
    self._noteCreation(DomLocale, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN9DomLocaleC1Ev',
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
    Calls Qt's 'void DomLocale::read(QXmlStreamReader &reader)'.

    Qt's own words: https://doc.qt.io/qt-6/domlocale.html#read

    Parameters
    ----------

    reader : QXmlStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DomLocale::read(QXmlStreamReader &reader)
    self.uglySide.call(
        'ritual_ZN9DomLocale4readER16QXmlStreamReader',
        self._addressOf(reader),
    )

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomLocale::write(QXmlStreamWriter &writer, const QString
    &tagName) const'.

    Qt's own words: https://doc.qt.io/qt-6/domlocale.html#write

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tagName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void DomLocale::write(QXmlStreamWriter &writer, const QString
    #      &tagName) const
    self.uglySide.call(
        'ritual_ZNK9DomLocale5writeER16QXmlStreamWriterRK7QString',
        self._addressOf(writer), tagName,
    )

  def clearAttributeLanguage(self) -> None:
    """
    Calls Qt's 'void DomLocale::clearAttributeLanguage()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domlocale.html#clearAttributeLanguage
    """
    #  void DomLocale::clearAttributeLanguage()
    self.uglySide.call('ritual_ZN9DomLocale22clearAttributeLanguageEv')

  def clearAttributeCountry(self) -> None:
    """
    Calls Qt's 'void DomLocale::clearAttributeCountry()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domlocale.html#clearAttributeCountry
    """
    #  void DomLocale::clearAttributeCountry()
    self.uglySide.call('ritual_ZN9DomLocale21clearAttributeCountryEv')
