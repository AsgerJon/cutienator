"""
DomChar binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means DomChar to be private: it declares the class in a header it calls
#  private. cutienator does not care. Qt hands objects of the class out all
#  the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QXmlStreamReader, QXmlStreamWriter
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']


class DomChar(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DomChar: a plain Python object standing in front of
  one C++ DomChar.

  What exists
  -----------

  Every function of Qt's DomChar that has a ritual and that Python can call
  so far, 6 names in all: 'read', 'write', 'elementUnicode',
  'setElementUnicode', 'hasElementUnicode', 'clearElementUnicode'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  DomChar that Python can read are attributes, 2 in all: 'm_children',
  'm_unicode'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DomChar::~DomChar()': the destructor: Python never removes a C++
    DomChar.

  What has no ritual
  ------------------

  4 of the 12 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ DomChar is created at the first use, not by 'DomChar(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DomChar.
  """

  #  The enums Qt writes inside DomChar, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class Child(CuteNum):
    """The enum 'DomChar::Child' of Qt, with the 1 names Qt gives in it."""

    Unicode = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DomChar'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DomChar, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_children = Field()
  m_unicode = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_children.GET
  def _getM_children(self) -> int:
    """
    Reads Qt's data member 'uint DomChar::m_children'.
    """
    #  reads the data member uint DomChar::m_children
    return self.uglySide.call('ritual_get_7DomChar10m_children')

  @m_unicode.GET
  def _getM_unicode(self) -> int:
    """
    Reads Qt's data member 'int DomChar::m_unicode'.
    """
    #  reads the data member int DomChar::m_unicode
    return self.uglySide.call('ritual_get_7DomChar9m_unicode')

  def elementUnicode(self) -> int:
    """
    Calls Qt's 'int DomChar::elementUnicode() const'.

    Qt's own words: https://doc.qt.io/qt-6/domchar.html#elementUnicode
    """
    #  int DomChar::elementUnicode() const
    return self.uglySide.call('ritual_ZNK7DomChar14elementUnicodeEv')

  def hasElementUnicode(self) -> bool:
    """
    Calls Qt's 'bool DomChar::hasElementUnicode() const'.

    Qt's own words: https://doc.qt.io/qt-6/domchar.html#hasElementUnicode
    """
    #  bool DomChar::hasElementUnicode() const
    return self.uglySide.call('ritual_ZNK7DomChar17hasElementUnicodeEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_children.SET
  def _setM_children(self, value: int) -> None:
    """
    Writes Qt's data member 'uint DomChar::m_children'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_children', value, int)
    #  writes the data member uint DomChar::m_children
    self.uglySide.call('ritual_set_7DomChar10m_children', value)

  @m_unicode.SET
  def _setM_unicode(self, value: int) -> None:
    """
    Writes Qt's data member 'int DomChar::m_unicode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_unicode', value, int)
    #  writes the data member int DomChar::m_unicode
    self.uglySide.call('ritual_set_7DomChar9m_unicode', value)

  @overload(int)
  def setElementUnicode(self, a: int) -> None:
    """
    Calls Qt's 'void DomChar::setElementUnicode(int a)'.

    Qt's own words: https://doc.qt.io/qt-6/domchar.html#setElementUnicode

    Parameters
    ----------

    a : int
      Passed on as it is.
    """
    #  void DomChar::setElementUnicode(int a)
    self.uglySide.call('ritual_ZN7DomChar17setElementUnicodeEi', a)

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
    Notes what was given, for Qt's 'DomChar::DomChar()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/domchar.html#DomChar
    """
    #  DomChar::DomChar()
    self._noteCreation(DomChar, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN7DomCharC1Ev',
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
    Calls Qt's 'void DomChar::read(QXmlStreamReader &reader)'.

    Qt's own words: https://doc.qt.io/qt-6/domchar.html#read

    Parameters
    ----------

    reader : QXmlStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DomChar::read(QXmlStreamReader &reader)
    self.uglySide.call(
        'ritual_ZN7DomChar4readER16QXmlStreamReader',
        self._addressOf(reader),
    )

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomChar::write(QXmlStreamWriter &writer, const QString
    &tagName) const'.

    Qt's own words: https://doc.qt.io/qt-6/domchar.html#write

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tagName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void DomChar::write(QXmlStreamWriter &writer, const QString &tagName)
    #      const
    self.uglySide.call(
        'ritual_ZNK7DomChar5writeER16QXmlStreamWriterRK7QString',
        self._addressOf(writer), tagName,
    )

  def clearElementUnicode(self) -> None:
    """
    Calls Qt's 'void DomChar::clearElementUnicode()'.

    Qt's own words: https://doc.qt.io/qt-6/domchar.html#clearElementUnicode
    """
    #  void DomChar::clearElementUnicode()
    self.uglySide.call('ritual_ZN7DomChar19clearElementUnicodeEv')
