"""
DomLayoutFunction binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means DomLayoutFunction to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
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


class DomLayoutFunction(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DomLayoutFunction: a plain Python object standing in
  front of one C++ DomLayoutFunction.

  What exists
  -----------

  Every function of Qt's DomLayoutFunction that has a ritual and that Python
  can call so far, 10 names in all: 'read', 'write', 'hasAttributeSpacing',
  'attributeSpacing', 'setAttributeSpacing', 'clearAttributeSpacing',
  'hasAttributeMargin', 'attributeMargin', 'setAttributeMargin',
  'clearAttributeMargin'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's DomLayoutFunction that Python can read
  are attributes, 4 in all: 'm_attr_spacing', 'm_has_attr_spacing',
  'm_attr_margin', 'm_has_attr_margin'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DomLayoutFunction::~DomLayoutFunction()': the destructor: Python
    never removes a C++ DomLayoutFunction.

  What has no ritual
  ------------------

  4 of the 16 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ DomLayoutFunction is created at the first use, not by
    'DomLayoutFunction(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DomLayoutFunction.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DomLayoutFunction'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DomLayoutFunction, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_attr_spacing = Field()
  m_has_attr_spacing = Field()
  m_attr_margin = Field()
  m_has_attr_margin = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_attr_spacing.GET
  def _getM_attr_spacing(self) -> str:
    """
    Reads Qt's data member 'QString DomLayoutFunction::m_attr_spacing'.
    """
    #  reads the data member QString DomLayoutFunction::m_attr_spacing
    return self.uglySide.call(
        'ritual_get_17DomLayoutFunction14m_attr_spacing',
    )

  @m_has_attr_spacing.GET
  def _getM_has_attr_spacing(self) -> bool:
    """
    Reads Qt's data member 'bool DomLayoutFunction::m_has_attr_spacing'.
    """
    #  reads the data member bool DomLayoutFunction::m_has_attr_spacing
    return self.uglySide.call(
        'ritual_get_17DomLayoutFunction18m_has_attr_spacing',
    )

  @m_attr_margin.GET
  def _getM_attr_margin(self) -> str:
    """
    Reads Qt's data member 'QString DomLayoutFunction::m_attr_margin'.
    """
    #  reads the data member QString DomLayoutFunction::m_attr_margin
    return self.uglySide.call(
        'ritual_get_17DomLayoutFunction13m_attr_margin',
    )

  @m_has_attr_margin.GET
  def _getM_has_attr_margin(self) -> bool:
    """
    Reads Qt's data member 'bool DomLayoutFunction::m_has_attr_margin'.
    """
    #  reads the data member bool DomLayoutFunction::m_has_attr_margin
    return self.uglySide.call(
        'ritual_get_17DomLayoutFunction17m_has_attr_margin',
    )

  def hasAttributeSpacing(self) -> bool:
    """
    Calls Qt's 'bool DomLayoutFunction::hasAttributeSpacing() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domlayoutfunction.html#hasAttributeSpacing
    """
    #  bool DomLayoutFunction::hasAttributeSpacing() const
    return self.uglySide.call(
        'ritual_ZNK17DomLayoutFunction19hasAttributeSpacingEv',
    )

  def attributeSpacing(self) -> str:
    """
    Calls Qt's 'QString DomLayoutFunction::attributeSpacing() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domlayoutfunction.html#attributeSpacing

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomLayoutFunction::attributeSpacing() const
    return self.uglySide.call(
        'ritual_ZNK17DomLayoutFunction16attributeSpacingEv',
    )

  def hasAttributeMargin(self) -> bool:
    """
    Calls Qt's 'bool DomLayoutFunction::hasAttributeMargin() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domlayoutfunction.html#hasAttributeMargin
    """
    #  bool DomLayoutFunction::hasAttributeMargin() const
    return self.uglySide.call(
        'ritual_ZNK17DomLayoutFunction18hasAttributeMarginEv',
    )

  def attributeMargin(self) -> str:
    """
    Calls Qt's 'QString DomLayoutFunction::attributeMargin() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domlayoutfunction.html#attributeMargin

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomLayoutFunction::attributeMargin() const
    return self.uglySide.call(
        'ritual_ZNK17DomLayoutFunction15attributeMarginEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_attr_spacing.SET
  def _setM_attr_spacing(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomLayoutFunction::m_attr_spacing'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_attr_spacing', value, str)
    #  writes the data member QString DomLayoutFunction::m_attr_spacing
    self.uglySide.call(
        'ritual_set_17DomLayoutFunction14m_attr_spacing', value,
    )

  @m_has_attr_spacing.SET
  def _setM_has_attr_spacing(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomLayoutFunction::m_has_attr_spacing'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_spacing', value, bool)
    #  writes the data member bool DomLayoutFunction::m_has_attr_spacing
    self.uglySide.call(
        'ritual_set_17DomLayoutFunction18m_has_attr_spacing', value,
    )

  @m_attr_margin.SET
  def _setM_attr_margin(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomLayoutFunction::m_attr_margin'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_attr_margin', value, str)
    #  writes the data member QString DomLayoutFunction::m_attr_margin
    self.uglySide.call(
        'ritual_set_17DomLayoutFunction13m_attr_margin', value,
    )

  @m_has_attr_margin.SET
  def _setM_has_attr_margin(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomLayoutFunction::m_has_attr_margin'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_margin', value, bool)
    #  writes the data member bool DomLayoutFunction::m_has_attr_margin
    self.uglySide.call(
        'ritual_set_17DomLayoutFunction17m_has_attr_margin', value,
    )

  @overload(str)
  def setAttributeSpacing(self, a: str) -> None:
    """
    Calls Qt's 'void DomLayoutFunction::setAttributeSpacing(const QString
    &a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domlayoutfunction.html#setAttributeSpacing

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomLayoutFunction::setAttributeSpacing(const QString &a)
    self.uglySide.call(
        'ritual_ZN17DomLayoutFunction19setAttributeSpacingERK7QString', a,
    )

  @overload(str)
  def setAttributeMargin(self, a: str) -> None:
    """
    Calls Qt's 'void DomLayoutFunction::setAttributeMargin(const QString
    &a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domlayoutfunction.html#setAttributeMargin

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomLayoutFunction::setAttributeMargin(const QString &a)
    self.uglySide.call(
        'ritual_ZN17DomLayoutFunction18setAttributeMarginERK7QString', a,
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
    Notes what was given, for Qt's 'DomLayoutFunction::DomLayoutFunction()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/domlayoutfunction.html#DomLayoutFunction
    """
    #  DomLayoutFunction::DomLayoutFunction()
    self._noteCreation(DomLayoutFunction, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN17DomLayoutFunctionC1Ev',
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
    Calls Qt's 'void DomLayoutFunction::read(QXmlStreamReader &reader)'.

    Qt's own words: https://doc.qt.io/qt-6/domlayoutfunction.html#read

    Parameters
    ----------

    reader : QXmlStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DomLayoutFunction::read(QXmlStreamReader &reader)
    self.uglySide.call(
        'ritual_ZN17DomLayoutFunction4readER16QXmlStreamReader',
        self._addressOf(reader),
    )

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomLayoutFunction::write(QXmlStreamWriter &writer, const
    QString &tagName) const'.

    Qt's own words: https://doc.qt.io/qt-6/domlayoutfunction.html#write

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tagName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void DomLayoutFunction::write(QXmlStreamWriter &writer, const QString
    #      &tagName) const
    self.uglySide.call(
        'ritual_ZNK17DomLayoutFunction5writeER16QXmlStreamWriterRK7QString',
        self._addressOf(writer), tagName,
    )

  def clearAttributeSpacing(self) -> None:
    """
    Calls Qt's 'void DomLayoutFunction::clearAttributeSpacing()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domlayoutfunction.html#clearAttributeSpacing
    """
    #  void DomLayoutFunction::clearAttributeSpacing()
    self.uglySide.call(
        'ritual_ZN17DomLayoutFunction21clearAttributeSpacingEv',
    )

  def clearAttributeMargin(self) -> None:
    """
    Calls Qt's 'void DomLayoutFunction::clearAttributeMargin()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domlayoutfunction.html#clearAttributeMargin
    """
    #  void DomLayoutFunction::clearAttributeMargin()
    self.uglySide.call(
        'ritual_ZN17DomLayoutFunction20clearAttributeMarginEv',
    )
