"""
DomSizeF binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means DomSizeF to be private: it declares the class in a header it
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


class DomSizeF(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DomSizeF: a plain Python object standing in front of
  one C++ DomSizeF.

  What exists
  -----------

  Every function of Qt's DomSizeF that has a ritual and that Python can call
  so far, 10 names in all: 'read', 'write', 'elementWidth',
  'setElementWidth', 'hasElementWidth', 'clearElementWidth', 'elementHeight',
  'setElementHeight', 'hasElementHeight', 'clearElementHeight'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  DomSizeF that Python can read are attributes, 3 in all: 'm_children',
  'm_width', 'm_height'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DomSizeF::~DomSizeF()': the destructor: Python never removes a C++
    DomSizeF.

  What has no ritual
  ------------------

  4 of the 16 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ DomSizeF is created at the first use, not by 'DomSizeF(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DomSizeF.
  """

  #  The enums Qt writes inside DomSizeF, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class Child(CuteNum):
    """The enum 'DomSizeF::Child' of Qt, with the 2 names Qt gives in it."""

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
  __qt_class__ = 'DomSizeF'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DomSizeF, each read and written by rituals of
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
    Reads Qt's data member 'uint DomSizeF::m_children'.
    """
    #  reads the data member uint DomSizeF::m_children
    return self.uglySide.call('ritual_get_8DomSizeF10m_children')

  @m_width.GET
  def _getM_width(self) -> float:
    """
    Reads Qt's data member 'double DomSizeF::m_width'.
    """
    #  reads the data member double DomSizeF::m_width
    return self.uglySide.call('ritual_get_8DomSizeF7m_width')

  @m_height.GET
  def _getM_height(self) -> float:
    """
    Reads Qt's data member 'double DomSizeF::m_height'.
    """
    #  reads the data member double DomSizeF::m_height
    return self.uglySide.call('ritual_get_8DomSizeF8m_height')

  def elementWidth(self) -> float:
    """
    Calls Qt's 'double DomSizeF::elementWidth() const'.

    Qt's own words: https://doc.qt.io/qt-6/domsizef.html#elementWidth
    """
    #  double DomSizeF::elementWidth() const
    return self.uglySide.call('ritual_ZNK8DomSizeF12elementWidthEv')

  def hasElementWidth(self) -> bool:
    """
    Calls Qt's 'bool DomSizeF::hasElementWidth() const'.

    Qt's own words: https://doc.qt.io/qt-6/domsizef.html#hasElementWidth
    """
    #  bool DomSizeF::hasElementWidth() const
    return self.uglySide.call('ritual_ZNK8DomSizeF15hasElementWidthEv')

  def elementHeight(self) -> float:
    """
    Calls Qt's 'double DomSizeF::elementHeight() const'.

    Qt's own words: https://doc.qt.io/qt-6/domsizef.html#elementHeight
    """
    #  double DomSizeF::elementHeight() const
    return self.uglySide.call('ritual_ZNK8DomSizeF13elementHeightEv')

  def hasElementHeight(self) -> bool:
    """
    Calls Qt's 'bool DomSizeF::hasElementHeight() const'.

    Qt's own words: https://doc.qt.io/qt-6/domsizef.html#hasElementHeight
    """
    #  bool DomSizeF::hasElementHeight() const
    return self.uglySide.call('ritual_ZNK8DomSizeF16hasElementHeightEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_children.SET
  def _setM_children(self, value: int) -> None:
    """
    Writes Qt's data member 'uint DomSizeF::m_children'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_children', value, int)
    #  writes the data member uint DomSizeF::m_children
    self.uglySide.call('ritual_set_8DomSizeF10m_children', value)

  @m_width.SET
  def _setM_width(self, value: float) -> None:
    """
    Writes Qt's data member 'double DomSizeF::m_width'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_width', value, int, float)
    #  writes the data member double DomSizeF::m_width
    self.uglySide.call('ritual_set_8DomSizeF7m_width', value)

  @m_height.SET
  def _setM_height(self, value: float) -> None:
    """
    Writes Qt's data member 'double DomSizeF::m_height'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_height', value, int, float)
    #  writes the data member double DomSizeF::m_height
    self.uglySide.call('ritual_set_8DomSizeF8m_height', value)

  @overload(float)
  def setElementWidth(self, a: float) -> None:
    """
    Calls Qt's 'void DomSizeF::setElementWidth(double a)'.

    Qt's own words: https://doc.qt.io/qt-6/domsizef.html#setElementWidth

    Parameters
    ----------

    a : float
      Passed on as it is.
    """
    #  void DomSizeF::setElementWidth(double a)
    self.uglySide.call('ritual_ZN8DomSizeF15setElementWidthEd', a)

  @overload(float)
  def setElementHeight(self, a: float) -> None:
    """
    Calls Qt's 'void DomSizeF::setElementHeight(double a)'.

    Qt's own words: https://doc.qt.io/qt-6/domsizef.html#setElementHeight

    Parameters
    ----------

    a : float
      Passed on as it is.
    """
    #  void DomSizeF::setElementHeight(double a)
    self.uglySide.call('ritual_ZN8DomSizeF16setElementHeightEd', a)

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
    Notes what was given, for Qt's 'DomSizeF::DomSizeF()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/domsizef.html#DomSizeF
    """
    #  DomSizeF::DomSizeF()
    self._noteCreation(DomSizeF, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN8DomSizeFC1Ev',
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
    Calls Qt's 'void DomSizeF::read(QXmlStreamReader &reader)'.

    Qt's own words: https://doc.qt.io/qt-6/domsizef.html#read

    Parameters
    ----------

    reader : QXmlStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DomSizeF::read(QXmlStreamReader &reader)
    self.uglySide.call(
        'ritual_ZN8DomSizeF4readER16QXmlStreamReader',
        self._addressOf(reader),
    )

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomSizeF::write(QXmlStreamWriter &writer, const QString
    &tagName) const'.

    Qt's own words: https://doc.qt.io/qt-6/domsizef.html#write

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tagName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void DomSizeF::write(QXmlStreamWriter &writer, const QString &tagName)
    #      const
    self.uglySide.call(
        'ritual_ZNK8DomSizeF5writeER16QXmlStreamWriterRK7QString',
        self._addressOf(writer), tagName,
    )

  def clearElementWidth(self) -> None:
    """
    Calls Qt's 'void DomSizeF::clearElementWidth()'.

    Qt's own words: https://doc.qt.io/qt-6/domsizef.html#clearElementWidth
    """
    #  void DomSizeF::clearElementWidth()
    self.uglySide.call('ritual_ZN8DomSizeF17clearElementWidthEv')

  def clearElementHeight(self) -> None:
    """
    Calls Qt's 'void DomSizeF::clearElementHeight()'.

    Qt's own words: https://doc.qt.io/qt-6/domsizef.html#clearElementHeight
    """
    #  void DomSizeF::clearElementHeight()
    self.uglySide.call('ritual_ZN8DomSizeF18clearElementHeightEv')
