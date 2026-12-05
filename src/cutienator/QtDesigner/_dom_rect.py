"""
DomRect binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means DomRect to be private: it declares the class in a header it calls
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


class DomRect(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DomRect: a plain Python object standing in front of
  one C++ DomRect.

  What exists
  -----------

  Every function of Qt's DomRect that has a ritual and that Python can call
  so far, 18 names in all: 'read', 'write', 'elementX', 'setElementX',
  'hasElementX', 'clearElementX', 'elementY', 'setElementY', 'hasElementY',
  'clearElementY', 'elementWidth', 'setElementWidth', 'hasElementWidth',
  'clearElementWidth', 'elementHeight', 'setElementHeight',
  'hasElementHeight', 'clearElementHeight'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's DomRect that Python can read
  are attributes, 5 in all: 'm_children', 'm_x', 'm_y', 'm_width',
  'm_height'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DomRect::~DomRect()': the destructor: Python never removes a C++
    DomRect.

  What has no ritual
  ------------------

  4 of the 24 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ DomRect is created at the first use, not by 'DomRect(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DomRect.
  """

  #  The enums Qt writes inside DomRect, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class Child(CuteNum):
    """The enum 'DomRect::Child' of Qt, with the 4 names Qt gives in it."""

    X = Kee[int](1)
    Y = Kee[int](2)
    Width = Kee[int](4)
    Height = Kee[int](8)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DomRect'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DomRect, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_children = Field()
  m_x = Field()
  m_y = Field()
  m_width = Field()
  m_height = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_children.GET
  def _getM_children(self) -> int:
    """
    Reads Qt's data member 'uint DomRect::m_children'.
    """
    #  reads the data member uint DomRect::m_children
    return self.uglySide.call('ritual_get_7DomRect10m_children')

  @m_x.GET
  def _getM_x(self) -> int:
    """
    Reads Qt's data member 'int DomRect::m_x'.
    """
    #  reads the data member int DomRect::m_x
    return self.uglySide.call('ritual_get_7DomRect3m_x')

  @m_y.GET
  def _getM_y(self) -> int:
    """
    Reads Qt's data member 'int DomRect::m_y'.
    """
    #  reads the data member int DomRect::m_y
    return self.uglySide.call('ritual_get_7DomRect3m_y')

  @m_width.GET
  def _getM_width(self) -> int:
    """
    Reads Qt's data member 'int DomRect::m_width'.
    """
    #  reads the data member int DomRect::m_width
    return self.uglySide.call('ritual_get_7DomRect7m_width')

  @m_height.GET
  def _getM_height(self) -> int:
    """
    Reads Qt's data member 'int DomRect::m_height'.
    """
    #  reads the data member int DomRect::m_height
    return self.uglySide.call('ritual_get_7DomRect8m_height')

  def elementX(self) -> int:
    """
    Calls Qt's 'int DomRect::elementX() const'.

    Qt's own words: https://doc.qt.io/qt-6/domrect.html#elementX
    """
    #  int DomRect::elementX() const
    return self.uglySide.call('ritual_ZNK7DomRect8elementXEv')

  def hasElementX(self) -> bool:
    """
    Calls Qt's 'bool DomRect::hasElementX() const'.

    Qt's own words: https://doc.qt.io/qt-6/domrect.html#hasElementX
    """
    #  bool DomRect::hasElementX() const
    return self.uglySide.call('ritual_ZNK7DomRect11hasElementXEv')

  def elementY(self) -> int:
    """
    Calls Qt's 'int DomRect::elementY() const'.

    Qt's own words: https://doc.qt.io/qt-6/domrect.html#elementY
    """
    #  int DomRect::elementY() const
    return self.uglySide.call('ritual_ZNK7DomRect8elementYEv')

  def hasElementY(self) -> bool:
    """
    Calls Qt's 'bool DomRect::hasElementY() const'.

    Qt's own words: https://doc.qt.io/qt-6/domrect.html#hasElementY
    """
    #  bool DomRect::hasElementY() const
    return self.uglySide.call('ritual_ZNK7DomRect11hasElementYEv')

  def elementWidth(self) -> int:
    """
    Calls Qt's 'int DomRect::elementWidth() const'.

    Qt's own words: https://doc.qt.io/qt-6/domrect.html#elementWidth
    """
    #  int DomRect::elementWidth() const
    return self.uglySide.call('ritual_ZNK7DomRect12elementWidthEv')

  def hasElementWidth(self) -> bool:
    """
    Calls Qt's 'bool DomRect::hasElementWidth() const'.

    Qt's own words: https://doc.qt.io/qt-6/domrect.html#hasElementWidth
    """
    #  bool DomRect::hasElementWidth() const
    return self.uglySide.call('ritual_ZNK7DomRect15hasElementWidthEv')

  def elementHeight(self) -> int:
    """
    Calls Qt's 'int DomRect::elementHeight() const'.

    Qt's own words: https://doc.qt.io/qt-6/domrect.html#elementHeight
    """
    #  int DomRect::elementHeight() const
    return self.uglySide.call('ritual_ZNK7DomRect13elementHeightEv')

  def hasElementHeight(self) -> bool:
    """
    Calls Qt's 'bool DomRect::hasElementHeight() const'.

    Qt's own words: https://doc.qt.io/qt-6/domrect.html#hasElementHeight
    """
    #  bool DomRect::hasElementHeight() const
    return self.uglySide.call('ritual_ZNK7DomRect16hasElementHeightEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_children.SET
  def _setM_children(self, value: int) -> None:
    """
    Writes Qt's data member 'uint DomRect::m_children'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_children', value, int)
    #  writes the data member uint DomRect::m_children
    self.uglySide.call('ritual_set_7DomRect10m_children', value)

  @m_x.SET
  def _setM_x(self, value: int) -> None:
    """
    Writes Qt's data member 'int DomRect::m_x'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_x', value, int)
    #  writes the data member int DomRect::m_x
    self.uglySide.call('ritual_set_7DomRect3m_x', value)

  @m_y.SET
  def _setM_y(self, value: int) -> None:
    """
    Writes Qt's data member 'int DomRect::m_y'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_y', value, int)
    #  writes the data member int DomRect::m_y
    self.uglySide.call('ritual_set_7DomRect3m_y', value)

  @m_width.SET
  def _setM_width(self, value: int) -> None:
    """
    Writes Qt's data member 'int DomRect::m_width'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_width', value, int)
    #  writes the data member int DomRect::m_width
    self.uglySide.call('ritual_set_7DomRect7m_width', value)

  @m_height.SET
  def _setM_height(self, value: int) -> None:
    """
    Writes Qt's data member 'int DomRect::m_height'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_height', value, int)
    #  writes the data member int DomRect::m_height
    self.uglySide.call('ritual_set_7DomRect8m_height', value)

  @overload(int)
  def setElementX(self, a: int) -> None:
    """
    Calls Qt's 'void DomRect::setElementX(int a)'.

    Qt's own words: https://doc.qt.io/qt-6/domrect.html#setElementX

    Parameters
    ----------

    a : int
      Passed on as it is.
    """
    #  void DomRect::setElementX(int a)
    self.uglySide.call('ritual_ZN7DomRect11setElementXEi', a)

  @overload(int)
  def setElementY(self, a: int) -> None:
    """
    Calls Qt's 'void DomRect::setElementY(int a)'.

    Qt's own words: https://doc.qt.io/qt-6/domrect.html#setElementY

    Parameters
    ----------

    a : int
      Passed on as it is.
    """
    #  void DomRect::setElementY(int a)
    self.uglySide.call('ritual_ZN7DomRect11setElementYEi', a)

  @overload(int)
  def setElementWidth(self, a: int) -> None:
    """
    Calls Qt's 'void DomRect::setElementWidth(int a)'.

    Qt's own words: https://doc.qt.io/qt-6/domrect.html#setElementWidth

    Parameters
    ----------

    a : int
      Passed on as it is.
    """
    #  void DomRect::setElementWidth(int a)
    self.uglySide.call('ritual_ZN7DomRect15setElementWidthEi', a)

  @overload(int)
  def setElementHeight(self, a: int) -> None:
    """
    Calls Qt's 'void DomRect::setElementHeight(int a)'.

    Qt's own words: https://doc.qt.io/qt-6/domrect.html#setElementHeight

    Parameters
    ----------

    a : int
      Passed on as it is.
    """
    #  void DomRect::setElementHeight(int a)
    self.uglySide.call('ritual_ZN7DomRect16setElementHeightEi', a)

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
    Notes what was given, for Qt's 'DomRect::DomRect()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/domrect.html#DomRect
    """
    #  DomRect::DomRect()
    self._noteCreation(DomRect, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN7DomRectC1Ev',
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
    Calls Qt's 'void DomRect::read(QXmlStreamReader &reader)'.

    Qt's own words: https://doc.qt.io/qt-6/domrect.html#read

    Parameters
    ----------

    reader : QXmlStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DomRect::read(QXmlStreamReader &reader)
    self.uglySide.call(
        'ritual_ZN7DomRect4readER16QXmlStreamReader',
        self._addressOf(reader),
    )

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomRect::write(QXmlStreamWriter &writer, const QString
    &tagName) const'.

    Qt's own words: https://doc.qt.io/qt-6/domrect.html#write

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tagName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void DomRect::write(QXmlStreamWriter &writer, const QString &tagName)
    #      const
    self.uglySide.call(
        'ritual_ZNK7DomRect5writeER16QXmlStreamWriterRK7QString',
        self._addressOf(writer), tagName,
    )

  def clearElementX(self) -> None:
    """
    Calls Qt's 'void DomRect::clearElementX()'.

    Qt's own words: https://doc.qt.io/qt-6/domrect.html#clearElementX
    """
    #  void DomRect::clearElementX()
    self.uglySide.call('ritual_ZN7DomRect13clearElementXEv')

  def clearElementY(self) -> None:
    """
    Calls Qt's 'void DomRect::clearElementY()'.

    Qt's own words: https://doc.qt.io/qt-6/domrect.html#clearElementY
    """
    #  void DomRect::clearElementY()
    self.uglySide.call('ritual_ZN7DomRect13clearElementYEv')

  def clearElementWidth(self) -> None:
    """
    Calls Qt's 'void DomRect::clearElementWidth()'.

    Qt's own words: https://doc.qt.io/qt-6/domrect.html#clearElementWidth
    """
    #  void DomRect::clearElementWidth()
    self.uglySide.call('ritual_ZN7DomRect17clearElementWidthEv')

  def clearElementHeight(self) -> None:
    """
    Calls Qt's 'void DomRect::clearElementHeight()'.

    Qt's own words: https://doc.qt.io/qt-6/domrect.html#clearElementHeight
    """
    #  void DomRect::clearElementHeight()
    self.uglySide.call('ritual_ZN7DomRect18clearElementHeightEv')
