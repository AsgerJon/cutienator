"""
DomSize binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means DomSize to be private: it declares the class in a header it calls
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


class DomSize(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DomSize: a plain Python object standing in front of
  one C++ DomSize.

  What exists
  -----------

  Every function of Qt's DomSize that has a ritual and that Python can call
  so far, 10 names in all: 'read', 'write', 'elementWidth',
  'setElementWidth', 'hasElementWidth', 'clearElementWidth', 'elementHeight',
  'setElementHeight', 'hasElementHeight', 'clearElementHeight'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  DomSize that Python can read are attributes, 3 in all: 'm_children',
  'm_width', 'm_height'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DomSize::~DomSize()': the destructor: Python never removes a C++
    DomSize.

  What has no ritual
  ------------------

  4 of the 16 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ DomSize is created at the first use, not by 'DomSize(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DomSize.
  """

  #  The enums Qt writes inside DomSize, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class Child(CuteNum):
    """The enum 'DomSize::Child' of Qt, with the 2 names Qt gives in it."""

    Width = Kee[int](1)
    Height = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DomSize'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DomSize, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_children = Field()
  m_width = Field()
  m_height = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_children.GET
  def _getM_children(self) -> int:
    """
    Reads Qt's data member 'uint DomSize::m_children'.
    """
    #  reads the data member uint DomSize::m_children
    return self.uglySide.call('ritual_get_7DomSize10m_children')

  @m_width.GET
  def _getM_width(self) -> int:
    """
    Reads Qt's data member 'int DomSize::m_width'.
    """
    #  reads the data member int DomSize::m_width
    return self.uglySide.call('ritual_get_7DomSize7m_width')

  @m_height.GET
  def _getM_height(self) -> int:
    """
    Reads Qt's data member 'int DomSize::m_height'.
    """
    #  reads the data member int DomSize::m_height
    return self.uglySide.call('ritual_get_7DomSize8m_height')

  def elementWidth(self) -> int:
    """
    Calls Qt's 'int DomSize::elementWidth() const'.

    Qt's own words: https://doc.qt.io/qt-6/domsize.html#elementWidth
    """
    #  int DomSize::elementWidth() const
    return self.uglySide.call('ritual_ZNK7DomSize12elementWidthEv')

  def hasElementWidth(self) -> bool:
    """
    Calls Qt's 'bool DomSize::hasElementWidth() const'.

    Qt's own words: https://doc.qt.io/qt-6/domsize.html#hasElementWidth
    """
    #  bool DomSize::hasElementWidth() const
    return self.uglySide.call('ritual_ZNK7DomSize15hasElementWidthEv')

  def elementHeight(self) -> int:
    """
    Calls Qt's 'int DomSize::elementHeight() const'.

    Qt's own words: https://doc.qt.io/qt-6/domsize.html#elementHeight
    """
    #  int DomSize::elementHeight() const
    return self.uglySide.call('ritual_ZNK7DomSize13elementHeightEv')

  def hasElementHeight(self) -> bool:
    """
    Calls Qt's 'bool DomSize::hasElementHeight() const'.

    Qt's own words: https://doc.qt.io/qt-6/domsize.html#hasElementHeight
    """
    #  bool DomSize::hasElementHeight() const
    return self.uglySide.call('ritual_ZNK7DomSize16hasElementHeightEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_children.SET
  def _setM_children(self, value: int) -> None:
    """
    Writes Qt's data member 'uint DomSize::m_children'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_children', value, int)
    #  writes the data member uint DomSize::m_children
    self.uglySide.call('ritual_set_7DomSize10m_children', value)

  @m_width.SET
  def _setM_width(self, value: int) -> None:
    """
    Writes Qt's data member 'int DomSize::m_width'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_width', value, int)
    #  writes the data member int DomSize::m_width
    self.uglySide.call('ritual_set_7DomSize7m_width', value)

  @m_height.SET
  def _setM_height(self, value: int) -> None:
    """
    Writes Qt's data member 'int DomSize::m_height'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_height', value, int)
    #  writes the data member int DomSize::m_height
    self.uglySide.call('ritual_set_7DomSize8m_height', value)

  @overload(int)
  def setElementWidth(self, a: int) -> None:
    """
    Calls Qt's 'void DomSize::setElementWidth(int a)'.

    Qt's own words: https://doc.qt.io/qt-6/domsize.html#setElementWidth

    Parameters
    ----------

    a : int
      Passed on as it is.
    """
    #  void DomSize::setElementWidth(int a)
    self.uglySide.call('ritual_ZN7DomSize15setElementWidthEi', a)

  @overload(int)
  def setElementHeight(self, a: int) -> None:
    """
    Calls Qt's 'void DomSize::setElementHeight(int a)'.

    Qt's own words: https://doc.qt.io/qt-6/domsize.html#setElementHeight

    Parameters
    ----------

    a : int
      Passed on as it is.
    """
    #  void DomSize::setElementHeight(int a)
    self.uglySide.call('ritual_ZN7DomSize16setElementHeightEi', a)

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
    Notes what was given, for Qt's 'DomSize::DomSize()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/domsize.html#DomSize
    """
    #  DomSize::DomSize()
    self._noteCreation(DomSize, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN7DomSizeC1Ev',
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
    Calls Qt's 'void DomSize::read(QXmlStreamReader &reader)'.

    Qt's own words: https://doc.qt.io/qt-6/domsize.html#read

    Parameters
    ----------

    reader : QXmlStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DomSize::read(QXmlStreamReader &reader)
    self.uglySide.call(
        'ritual_ZN7DomSize4readER16QXmlStreamReader',
        self._addressOf(reader),
    )

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomSize::write(QXmlStreamWriter &writer, const QString
    &tagName) const'.

    Qt's own words: https://doc.qt.io/qt-6/domsize.html#write

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tagName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void DomSize::write(QXmlStreamWriter &writer, const QString &tagName)
    #      const
    self.uglySide.call(
        'ritual_ZNK7DomSize5writeER16QXmlStreamWriterRK7QString',
        self._addressOf(writer), tagName,
    )

  def clearElementWidth(self) -> None:
    """
    Calls Qt's 'void DomSize::clearElementWidth()'.

    Qt's own words: https://doc.qt.io/qt-6/domsize.html#clearElementWidth
    """
    #  void DomSize::clearElementWidth()
    self.uglySide.call('ritual_ZN7DomSize17clearElementWidthEv')

  def clearElementHeight(self) -> None:
    """
    Calls Qt's 'void DomSize::clearElementHeight()'.

    Qt's own words: https://doc.qt.io/qt-6/domsize.html#clearElementHeight
    """
    #  void DomSize::clearElementHeight()
    self.uglySide.call('ritual_ZN7DomSize18clearElementHeightEv')
