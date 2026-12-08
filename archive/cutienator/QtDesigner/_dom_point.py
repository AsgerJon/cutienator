"""
DomPoint binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means DomPoint to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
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


class DomPoint(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DomPoint: a plain Python object standing in front of
  one C++ DomPoint.

  What exists
  -----------

  Every function of Qt's DomPoint that has a ritual and that Python can call
  so far, 10 names in all: 'read', 'write', 'elementX', 'setElementX',
  'hasElementX', 'clearElementX', 'elementY', 'setElementY', 'hasElementY',
  'clearElementY'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's DomPoint that Python can read are attributes, 3 in
  all: 'm_children', 'm_x', 'm_y'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DomPoint::~DomPoint()': the destructor: Python never removes a C++
    DomPoint.

  What has no ritual
  ------------------

  4 of the 16 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ DomPoint is created at the first use, not by 'DomPoint(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DomPoint.
  """

  #  The enums Qt writes inside DomPoint, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class Child(CuteNum):
    """The enum 'DomPoint::Child' of Qt, with the 2 names Qt gives in it."""

    X = Kee[int](1)
    Y = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DomPoint'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DomPoint, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_children = Field()
  m_x = Field()
  m_y = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_children.GET
  def _getM_children(self) -> int:
    """
    Reads Qt's data member 'uint DomPoint::m_children'.
    """
    #  reads the data member uint DomPoint::m_children
    return self.uglySide.call('ritual_get_8DomPoint10m_children')

  @m_x.GET
  def _getM_x(self) -> int:
    """
    Reads Qt's data member 'int DomPoint::m_x'.
    """
    #  reads the data member int DomPoint::m_x
    return self.uglySide.call('ritual_get_8DomPoint3m_x')

  @m_y.GET
  def _getM_y(self) -> int:
    """
    Reads Qt's data member 'int DomPoint::m_y'.
    """
    #  reads the data member int DomPoint::m_y
    return self.uglySide.call('ritual_get_8DomPoint3m_y')

  def elementX(self) -> int:
    """
    Calls Qt's 'int DomPoint::elementX() const'.

    Qt's own words: https://doc.qt.io/qt-6/dompoint.html#elementX
    """
    #  int DomPoint::elementX() const
    return self.uglySide.call('ritual_ZNK8DomPoint8elementXEv')

  def hasElementX(self) -> bool:
    """
    Calls Qt's 'bool DomPoint::hasElementX() const'.

    Qt's own words: https://doc.qt.io/qt-6/dompoint.html#hasElementX
    """
    #  bool DomPoint::hasElementX() const
    return self.uglySide.call('ritual_ZNK8DomPoint11hasElementXEv')

  def elementY(self) -> int:
    """
    Calls Qt's 'int DomPoint::elementY() const'.

    Qt's own words: https://doc.qt.io/qt-6/dompoint.html#elementY
    """
    #  int DomPoint::elementY() const
    return self.uglySide.call('ritual_ZNK8DomPoint8elementYEv')

  def hasElementY(self) -> bool:
    """
    Calls Qt's 'bool DomPoint::hasElementY() const'.

    Qt's own words: https://doc.qt.io/qt-6/dompoint.html#hasElementY
    """
    #  bool DomPoint::hasElementY() const
    return self.uglySide.call('ritual_ZNK8DomPoint11hasElementYEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_children.SET
  def _setM_children(self, value: int) -> None:
    """
    Writes Qt's data member 'uint DomPoint::m_children'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_children', value, int)
    #  writes the data member uint DomPoint::m_children
    self.uglySide.call('ritual_set_8DomPoint10m_children', value)

  @m_x.SET
  def _setM_x(self, value: int) -> None:
    """
    Writes Qt's data member 'int DomPoint::m_x'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_x', value, int)
    #  writes the data member int DomPoint::m_x
    self.uglySide.call('ritual_set_8DomPoint3m_x', value)

  @m_y.SET
  def _setM_y(self, value: int) -> None:
    """
    Writes Qt's data member 'int DomPoint::m_y'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_y', value, int)
    #  writes the data member int DomPoint::m_y
    self.uglySide.call('ritual_set_8DomPoint3m_y', value)

  @overload(int)
  def setElementX(self, a: int) -> None:
    """
    Calls Qt's 'void DomPoint::setElementX(int a)'.

    Qt's own words: https://doc.qt.io/qt-6/dompoint.html#setElementX

    Parameters
    ----------

    a : int
      Passed on as it is.
    """
    #  void DomPoint::setElementX(int a)
    self.uglySide.call('ritual_ZN8DomPoint11setElementXEi', a)

  @overload(int)
  def setElementY(self, a: int) -> None:
    """
    Calls Qt's 'void DomPoint::setElementY(int a)'.

    Qt's own words: https://doc.qt.io/qt-6/dompoint.html#setElementY

    Parameters
    ----------

    a : int
      Passed on as it is.
    """
    #  void DomPoint::setElementY(int a)
    self.uglySide.call('ritual_ZN8DomPoint11setElementYEi', a)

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
    Notes what was given, for Qt's 'DomPoint::DomPoint()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/dompoint.html#DomPoint
    """
    #  DomPoint::DomPoint()
    self._noteCreation(DomPoint, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN8DomPointC1Ev',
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
    Calls Qt's 'void DomPoint::read(QXmlStreamReader &reader)'.

    Qt's own words: https://doc.qt.io/qt-6/dompoint.html#read

    Parameters
    ----------

    reader : QXmlStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DomPoint::read(QXmlStreamReader &reader)
    self.uglySide.call(
        'ritual_ZN8DomPoint4readER16QXmlStreamReader',
        self._addressOf(reader),
    )

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomPoint::write(QXmlStreamWriter &writer, const QString
    &tagName) const'.

    Qt's own words: https://doc.qt.io/qt-6/dompoint.html#write

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tagName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void DomPoint::write(QXmlStreamWriter &writer, const QString &tagName)
    #      const
    self.uglySide.call(
        'ritual_ZNK8DomPoint5writeER16QXmlStreamWriterRK7QString',
        self._addressOf(writer), tagName,
    )

  def clearElementX(self) -> None:
    """
    Calls Qt's 'void DomPoint::clearElementX()'.

    Qt's own words: https://doc.qt.io/qt-6/dompoint.html#clearElementX
    """
    #  void DomPoint::clearElementX()
    self.uglySide.call('ritual_ZN8DomPoint13clearElementXEv')

  def clearElementY(self) -> None:
    """
    Calls Qt's 'void DomPoint::clearElementY()'.

    Qt's own words: https://doc.qt.io/qt-6/dompoint.html#clearElementY
    """
    #  void DomPoint::clearElementY()
    self.uglySide.call('ritual_ZN8DomPoint13clearElementYEv')
