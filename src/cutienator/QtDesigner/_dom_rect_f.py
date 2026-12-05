"""
DomRectF binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means DomRectF to be private: it declares the class in a header it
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


class DomRectF(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DomRectF: a plain Python object standing in front of
  one C++ DomRectF.

  What exists
  -----------

  Every function of Qt's DomRectF that has a ritual and that Python can call
  so far, 18 names in all: 'read', 'write', 'elementX', 'setElementX',
  'hasElementX', 'clearElementX', 'elementY', 'setElementY', 'hasElementY',
  'clearElementY', 'elementWidth', 'setElementWidth', 'hasElementWidth',
  'clearElementWidth', 'elementHeight', 'setElementHeight',
  'hasElementHeight', 'clearElementHeight'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's DomRectF that Python can read
  are attributes, 5 in all: 'm_children', 'm_x', 'm_y', 'm_width',
  'm_height'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DomRectF::~DomRectF()': the destructor: Python never removes a C++
    DomRectF.

  What has no ritual
  ------------------

  4 of the 24 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ DomRectF is created at the first use, not by 'DomRectF(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DomRectF.
  """

  #  The enums Qt writes inside DomRectF, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class Child(CuteNum):
    """The enum 'DomRectF::Child' of Qt, with the 4 names Qt gives in it."""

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
  __qt_class__ = 'DomRectF'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DomRectF, each read and written by rituals of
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
    Reads Qt's data member 'uint DomRectF::m_children'.
    """
    #  reads the data member uint DomRectF::m_children
    return self.uglySide.call('ritual_get_8DomRectF10m_children')

  @m_x.GET
  def _getM_x(self) -> float:
    """
    Reads Qt's data member 'double DomRectF::m_x'.
    """
    #  reads the data member double DomRectF::m_x
    return self.uglySide.call('ritual_get_8DomRectF3m_x')

  @m_y.GET
  def _getM_y(self) -> float:
    """
    Reads Qt's data member 'double DomRectF::m_y'.
    """
    #  reads the data member double DomRectF::m_y
    return self.uglySide.call('ritual_get_8DomRectF3m_y')

  @m_width.GET
  def _getM_width(self) -> float:
    """
    Reads Qt's data member 'double DomRectF::m_width'.
    """
    #  reads the data member double DomRectF::m_width
    return self.uglySide.call('ritual_get_8DomRectF7m_width')

  @m_height.GET
  def _getM_height(self) -> float:
    """
    Reads Qt's data member 'double DomRectF::m_height'.
    """
    #  reads the data member double DomRectF::m_height
    return self.uglySide.call('ritual_get_8DomRectF8m_height')

  def elementX(self) -> float:
    """
    Calls Qt's 'double DomRectF::elementX() const'.

    Qt's own words: https://doc.qt.io/qt-6/domrectf.html#elementX
    """
    #  double DomRectF::elementX() const
    return self.uglySide.call('ritual_ZNK8DomRectF8elementXEv')

  def hasElementX(self) -> bool:
    """
    Calls Qt's 'bool DomRectF::hasElementX() const'.

    Qt's own words: https://doc.qt.io/qt-6/domrectf.html#hasElementX
    """
    #  bool DomRectF::hasElementX() const
    return self.uglySide.call('ritual_ZNK8DomRectF11hasElementXEv')

  def elementY(self) -> float:
    """
    Calls Qt's 'double DomRectF::elementY() const'.

    Qt's own words: https://doc.qt.io/qt-6/domrectf.html#elementY
    """
    #  double DomRectF::elementY() const
    return self.uglySide.call('ritual_ZNK8DomRectF8elementYEv')

  def hasElementY(self) -> bool:
    """
    Calls Qt's 'bool DomRectF::hasElementY() const'.

    Qt's own words: https://doc.qt.io/qt-6/domrectf.html#hasElementY
    """
    #  bool DomRectF::hasElementY() const
    return self.uglySide.call('ritual_ZNK8DomRectF11hasElementYEv')

  def elementWidth(self) -> float:
    """
    Calls Qt's 'double DomRectF::elementWidth() const'.

    Qt's own words: https://doc.qt.io/qt-6/domrectf.html#elementWidth
    """
    #  double DomRectF::elementWidth() const
    return self.uglySide.call('ritual_ZNK8DomRectF12elementWidthEv')

  def hasElementWidth(self) -> bool:
    """
    Calls Qt's 'bool DomRectF::hasElementWidth() const'.

    Qt's own words: https://doc.qt.io/qt-6/domrectf.html#hasElementWidth
    """
    #  bool DomRectF::hasElementWidth() const
    return self.uglySide.call('ritual_ZNK8DomRectF15hasElementWidthEv')

  def elementHeight(self) -> float:
    """
    Calls Qt's 'double DomRectF::elementHeight() const'.

    Qt's own words: https://doc.qt.io/qt-6/domrectf.html#elementHeight
    """
    #  double DomRectF::elementHeight() const
    return self.uglySide.call('ritual_ZNK8DomRectF13elementHeightEv')

  def hasElementHeight(self) -> bool:
    """
    Calls Qt's 'bool DomRectF::hasElementHeight() const'.

    Qt's own words: https://doc.qt.io/qt-6/domrectf.html#hasElementHeight
    """
    #  bool DomRectF::hasElementHeight() const
    return self.uglySide.call('ritual_ZNK8DomRectF16hasElementHeightEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_children.SET
  def _setM_children(self, value: int) -> None:
    """
    Writes Qt's data member 'uint DomRectF::m_children'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_children', value, int)
    #  writes the data member uint DomRectF::m_children
    self.uglySide.call('ritual_set_8DomRectF10m_children', value)

  @m_x.SET
  def _setM_x(self, value: float) -> None:
    """
    Writes Qt's data member 'double DomRectF::m_x'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_x', value, int, float)
    #  writes the data member double DomRectF::m_x
    self.uglySide.call('ritual_set_8DomRectF3m_x', value)

  @m_y.SET
  def _setM_y(self, value: float) -> None:
    """
    Writes Qt's data member 'double DomRectF::m_y'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_y', value, int, float)
    #  writes the data member double DomRectF::m_y
    self.uglySide.call('ritual_set_8DomRectF3m_y', value)

  @m_width.SET
  def _setM_width(self, value: float) -> None:
    """
    Writes Qt's data member 'double DomRectF::m_width'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_width', value, int, float)
    #  writes the data member double DomRectF::m_width
    self.uglySide.call('ritual_set_8DomRectF7m_width', value)

  @m_height.SET
  def _setM_height(self, value: float) -> None:
    """
    Writes Qt's data member 'double DomRectF::m_height'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_height', value, int, float)
    #  writes the data member double DomRectF::m_height
    self.uglySide.call('ritual_set_8DomRectF8m_height', value)

  @overload(float)
  def setElementX(self, a: float) -> None:
    """
    Calls Qt's 'void DomRectF::setElementX(double a)'.

    Qt's own words: https://doc.qt.io/qt-6/domrectf.html#setElementX

    Parameters
    ----------

    a : float
      Passed on as it is.
    """
    #  void DomRectF::setElementX(double a)
    self.uglySide.call('ritual_ZN8DomRectF11setElementXEd', a)

  @overload(float)
  def setElementY(self, a: float) -> None:
    """
    Calls Qt's 'void DomRectF::setElementY(double a)'.

    Qt's own words: https://doc.qt.io/qt-6/domrectf.html#setElementY

    Parameters
    ----------

    a : float
      Passed on as it is.
    """
    #  void DomRectF::setElementY(double a)
    self.uglySide.call('ritual_ZN8DomRectF11setElementYEd', a)

  @overload(float)
  def setElementWidth(self, a: float) -> None:
    """
    Calls Qt's 'void DomRectF::setElementWidth(double a)'.

    Qt's own words: https://doc.qt.io/qt-6/domrectf.html#setElementWidth

    Parameters
    ----------

    a : float
      Passed on as it is.
    """
    #  void DomRectF::setElementWidth(double a)
    self.uglySide.call('ritual_ZN8DomRectF15setElementWidthEd', a)

  @overload(float)
  def setElementHeight(self, a: float) -> None:
    """
    Calls Qt's 'void DomRectF::setElementHeight(double a)'.

    Qt's own words: https://doc.qt.io/qt-6/domrectf.html#setElementHeight

    Parameters
    ----------

    a : float
      Passed on as it is.
    """
    #  void DomRectF::setElementHeight(double a)
    self.uglySide.call('ritual_ZN8DomRectF16setElementHeightEd', a)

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
    Notes what was given, for Qt's 'DomRectF::DomRectF()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/domrectf.html#DomRectF
    """
    #  DomRectF::DomRectF()
    self._noteCreation(DomRectF, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN8DomRectFC1Ev',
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
    Calls Qt's 'void DomRectF::read(QXmlStreamReader &reader)'.

    Qt's own words: https://doc.qt.io/qt-6/domrectf.html#read

    Parameters
    ----------

    reader : QXmlStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DomRectF::read(QXmlStreamReader &reader)
    self.uglySide.call(
        'ritual_ZN8DomRectF4readER16QXmlStreamReader',
        self._addressOf(reader),
    )

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomRectF::write(QXmlStreamWriter &writer, const QString
    &tagName) const'.

    Qt's own words: https://doc.qt.io/qt-6/domrectf.html#write

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tagName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void DomRectF::write(QXmlStreamWriter &writer, const QString &tagName)
    #      const
    self.uglySide.call(
        'ritual_ZNK8DomRectF5writeER16QXmlStreamWriterRK7QString',
        self._addressOf(writer), tagName,
    )

  def clearElementX(self) -> None:
    """
    Calls Qt's 'void DomRectF::clearElementX()'.

    Qt's own words: https://doc.qt.io/qt-6/domrectf.html#clearElementX
    """
    #  void DomRectF::clearElementX()
    self.uglySide.call('ritual_ZN8DomRectF13clearElementXEv')

  def clearElementY(self) -> None:
    """
    Calls Qt's 'void DomRectF::clearElementY()'.

    Qt's own words: https://doc.qt.io/qt-6/domrectf.html#clearElementY
    """
    #  void DomRectF::clearElementY()
    self.uglySide.call('ritual_ZN8DomRectF13clearElementYEv')

  def clearElementWidth(self) -> None:
    """
    Calls Qt's 'void DomRectF::clearElementWidth()'.

    Qt's own words: https://doc.qt.io/qt-6/domrectf.html#clearElementWidth
    """
    #  void DomRectF::clearElementWidth()
    self.uglySide.call('ritual_ZN8DomRectF17clearElementWidthEv')

  def clearElementHeight(self) -> None:
    """
    Calls Qt's 'void DomRectF::clearElementHeight()'.

    Qt's own words: https://doc.qt.io/qt-6/domrectf.html#clearElementHeight
    """
    #  void DomRectF::clearElementHeight()
    self.uglySide.call('ritual_ZN8DomRectF18clearElementHeightEv')
