"""
DomColor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means DomColor to be private: it declares the class in a header it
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
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QXmlStreamReader, QXmlStreamWriter
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']


class DomColor(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DomColor: a plain Python object standing in front of
  one C++ DomColor.

  What exists
  -----------

  Every function of Qt's DomColor that has a ritual and that Python can call
  so far, 18 names in all: 'read', 'write', 'hasAttributeAlpha',
  'attributeAlpha', 'setAttributeAlpha', 'clearAttributeAlpha', 'elementRed',
  'setElementRed', 'hasElementRed', 'clearElementRed', 'elementGreen',
  'setElementGreen', 'hasElementGreen', 'clearElementGreen', 'elementBlue',
  'setElementBlue', 'hasElementBlue', 'clearElementBlue'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's DomColor that
  Python can read are attributes, 6 in all: 'm_attr_alpha',
  'm_has_attr_alpha', 'm_children', 'm_red', 'm_green', 'm_blue'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DomColor::~DomColor()': the destructor: Python never removes a C++
    DomColor.

  What has no ritual
  ------------------

  4 of the 24 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ DomColor is created at the first use, not by 'DomColor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DomColor.
  """

  #  The enums Qt writes inside DomColor, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class Child(CuteNum):
    """The enum 'DomColor::Child' of Qt, with the 3 names Qt gives in it."""

    Red = Kee[int](1)
    Green = Kee[int](2)
    Blue = Kee[int](4)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DomColor'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DomColor, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_attr_alpha = Field()
  m_has_attr_alpha = Field()
  m_children = Field()
  m_red = Field()
  m_green = Field()
  m_blue = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_attr_alpha.GET
  def _getM_attr_alpha(self) -> int:
    """
    Reads Qt's data member 'int DomColor::m_attr_alpha'.
    """
    #  reads the data member int DomColor::m_attr_alpha
    return self.uglySide.call('ritual_get_8DomColor12m_attr_alpha')

  @m_has_attr_alpha.GET
  def _getM_has_attr_alpha(self) -> bool:
    """
    Reads Qt's data member 'bool DomColor::m_has_attr_alpha'.
    """
    #  reads the data member bool DomColor::m_has_attr_alpha
    return self.uglySide.call('ritual_get_8DomColor16m_has_attr_alpha')

  @m_children.GET
  def _getM_children(self) -> int:
    """
    Reads Qt's data member 'uint DomColor::m_children'.
    """
    #  reads the data member uint DomColor::m_children
    return self.uglySide.call('ritual_get_8DomColor10m_children')

  @m_red.GET
  def _getM_red(self) -> int:
    """
    Reads Qt's data member 'int DomColor::m_red'.
    """
    #  reads the data member int DomColor::m_red
    return self.uglySide.call('ritual_get_8DomColor5m_red')

  @m_green.GET
  def _getM_green(self) -> int:
    """
    Reads Qt's data member 'int DomColor::m_green'.
    """
    #  reads the data member int DomColor::m_green
    return self.uglySide.call('ritual_get_8DomColor7m_green')

  @m_blue.GET
  def _getM_blue(self) -> int:
    """
    Reads Qt's data member 'int DomColor::m_blue'.
    """
    #  reads the data member int DomColor::m_blue
    return self.uglySide.call('ritual_get_8DomColor6m_blue')

  def hasAttributeAlpha(self) -> bool:
    """
    Calls Qt's 'bool DomColor::hasAttributeAlpha() const'.

    Qt's own words: https://doc.qt.io/qt-6/domcolor.html#hasAttributeAlpha
    """
    #  bool DomColor::hasAttributeAlpha() const
    return self.uglySide.call('ritual_ZNK8DomColor17hasAttributeAlphaEv')

  def attributeAlpha(self) -> int:
    """
    Calls Qt's 'int DomColor::attributeAlpha() const'.

    Qt's own words: https://doc.qt.io/qt-6/domcolor.html#attributeAlpha
    """
    #  int DomColor::attributeAlpha() const
    return self.uglySide.call('ritual_ZNK8DomColor14attributeAlphaEv')

  def elementRed(self) -> int:
    """
    Calls Qt's 'int DomColor::elementRed() const'.

    Qt's own words: https://doc.qt.io/qt-6/domcolor.html#elementRed
    """
    #  int DomColor::elementRed() const
    return self.uglySide.call('ritual_ZNK8DomColor10elementRedEv')

  def hasElementRed(self) -> bool:
    """
    Calls Qt's 'bool DomColor::hasElementRed() const'.

    Qt's own words: https://doc.qt.io/qt-6/domcolor.html#hasElementRed
    """
    #  bool DomColor::hasElementRed() const
    return self.uglySide.call('ritual_ZNK8DomColor13hasElementRedEv')

  def elementGreen(self) -> int:
    """
    Calls Qt's 'int DomColor::elementGreen() const'.

    Qt's own words: https://doc.qt.io/qt-6/domcolor.html#elementGreen
    """
    #  int DomColor::elementGreen() const
    return self.uglySide.call('ritual_ZNK8DomColor12elementGreenEv')

  def hasElementGreen(self) -> bool:
    """
    Calls Qt's 'bool DomColor::hasElementGreen() const'.

    Qt's own words: https://doc.qt.io/qt-6/domcolor.html#hasElementGreen
    """
    #  bool DomColor::hasElementGreen() const
    return self.uglySide.call('ritual_ZNK8DomColor15hasElementGreenEv')

  def elementBlue(self) -> int:
    """
    Calls Qt's 'int DomColor::elementBlue() const'.

    Qt's own words: https://doc.qt.io/qt-6/domcolor.html#elementBlue
    """
    #  int DomColor::elementBlue() const
    return self.uglySide.call('ritual_ZNK8DomColor11elementBlueEv')

  def hasElementBlue(self) -> bool:
    """
    Calls Qt's 'bool DomColor::hasElementBlue() const'.

    Qt's own words: https://doc.qt.io/qt-6/domcolor.html#hasElementBlue
    """
    #  bool DomColor::hasElementBlue() const
    return self.uglySide.call('ritual_ZNK8DomColor14hasElementBlueEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_attr_alpha.SET
  def _setM_attr_alpha(self, value: int) -> None:
    """
    Writes Qt's data member 'int DomColor::m_attr_alpha'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_attr_alpha', value, int)
    #  writes the data member int DomColor::m_attr_alpha
    self.uglySide.call('ritual_set_8DomColor12m_attr_alpha', value)

  @m_has_attr_alpha.SET
  def _setM_has_attr_alpha(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomColor::m_has_attr_alpha'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_alpha', value, bool)
    #  writes the data member bool DomColor::m_has_attr_alpha
    self.uglySide.call('ritual_set_8DomColor16m_has_attr_alpha', value)

  @m_children.SET
  def _setM_children(self, value: int) -> None:
    """
    Writes Qt's data member 'uint DomColor::m_children'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_children', value, int)
    #  writes the data member uint DomColor::m_children
    self.uglySide.call('ritual_set_8DomColor10m_children', value)

  @m_red.SET
  def _setM_red(self, value: int) -> None:
    """
    Writes Qt's data member 'int DomColor::m_red'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_red', value, int)
    #  writes the data member int DomColor::m_red
    self.uglySide.call('ritual_set_8DomColor5m_red', value)

  @m_green.SET
  def _setM_green(self, value: int) -> None:
    """
    Writes Qt's data member 'int DomColor::m_green'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_green', value, int)
    #  writes the data member int DomColor::m_green
    self.uglySide.call('ritual_set_8DomColor7m_green', value)

  @m_blue.SET
  def _setM_blue(self, value: int) -> None:
    """
    Writes Qt's data member 'int DomColor::m_blue'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_blue', value, int)
    #  writes the data member int DomColor::m_blue
    self.uglySide.call('ritual_set_8DomColor6m_blue', value)

  @overload(int)
  def setAttributeAlpha(self, a: int) -> None:
    """
    Calls Qt's 'void DomColor::setAttributeAlpha(int a)'.

    Qt's own words: https://doc.qt.io/qt-6/domcolor.html#setAttributeAlpha

    Parameters
    ----------

    a : int
      Passed on as it is.
    """
    #  void DomColor::setAttributeAlpha(int a)
    self.uglySide.call('ritual_ZN8DomColor17setAttributeAlphaEi', a)

  @overload(int)
  def setElementRed(self, a: int) -> None:
    """
    Calls Qt's 'void DomColor::setElementRed(int a)'.

    Qt's own words: https://doc.qt.io/qt-6/domcolor.html#setElementRed

    Parameters
    ----------

    a : int
      Passed on as it is.
    """
    #  void DomColor::setElementRed(int a)
    self.uglySide.call('ritual_ZN8DomColor13setElementRedEi', a)

  @overload(int)
  def setElementGreen(self, a: int) -> None:
    """
    Calls Qt's 'void DomColor::setElementGreen(int a)'.

    Qt's own words: https://doc.qt.io/qt-6/domcolor.html#setElementGreen

    Parameters
    ----------

    a : int
      Passed on as it is.
    """
    #  void DomColor::setElementGreen(int a)
    self.uglySide.call('ritual_ZN8DomColor15setElementGreenEi', a)

  @overload(int)
  def setElementBlue(self, a: int) -> None:
    """
    Calls Qt's 'void DomColor::setElementBlue(int a)'.

    Qt's own words: https://doc.qt.io/qt-6/domcolor.html#setElementBlue

    Parameters
    ----------

    a : int
      Passed on as it is.
    """
    #  void DomColor::setElementBlue(int a)
    self.uglySide.call('ritual_ZN8DomColor14setElementBlueEi', a)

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
    Notes what was given, for Qt's 'DomColor::DomColor()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/domcolor.html#DomColor
    """
    #  DomColor::DomColor()
    self._noteCreation(DomColor, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN8DomColorC1Ev',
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
    Calls Qt's 'void DomColor::read(QXmlStreamReader &reader)'.

    Qt's own words: https://doc.qt.io/qt-6/domcolor.html#read

    Parameters
    ----------

    reader : QXmlStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DomColor::read(QXmlStreamReader &reader)
    self.uglySide.call(
        'ritual_ZN8DomColor4readER16QXmlStreamReader',
        self._addressOf(reader),
    )

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomColor::write(QXmlStreamWriter &writer, const QString
    &tagName) const'.

    Qt's own words: https://doc.qt.io/qt-6/domcolor.html#write

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tagName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void DomColor::write(QXmlStreamWriter &writer, const QString &tagName)
    #      const
    self.uglySide.call(
        'ritual_ZNK8DomColor5writeER16QXmlStreamWriterRK7QString',
        self._addressOf(writer), tagName,
    )

  def clearAttributeAlpha(self) -> None:
    """
    Calls Qt's 'void DomColor::clearAttributeAlpha()'.

    Qt's own words: https://doc.qt.io/qt-6/domcolor.html#clearAttributeAlpha
    """
    #  void DomColor::clearAttributeAlpha()
    self.uglySide.call('ritual_ZN8DomColor19clearAttributeAlphaEv')

  def clearElementRed(self) -> None:
    """
    Calls Qt's 'void DomColor::clearElementRed()'.

    Qt's own words: https://doc.qt.io/qt-6/domcolor.html#clearElementRed
    """
    #  void DomColor::clearElementRed()
    self.uglySide.call('ritual_ZN8DomColor15clearElementRedEv')

  def clearElementGreen(self) -> None:
    """
    Calls Qt's 'void DomColor::clearElementGreen()'.

    Qt's own words: https://doc.qt.io/qt-6/domcolor.html#clearElementGreen
    """
    #  void DomColor::clearElementGreen()
    self.uglySide.call('ritual_ZN8DomColor17clearElementGreenEv')

  def clearElementBlue(self) -> None:
    """
    Calls Qt's 'void DomColor::clearElementBlue()'.

    Qt's own words: https://doc.qt.io/qt-6/domcolor.html#clearElementBlue
    """
    #  void DomColor::clearElementBlue()
    self.uglySide.call('ritual_ZN8DomColor16clearElementBlueEv')


#  Qt's 'QList<DomColor *>': the list of DomColor, which 'QList[DomColor]'
#  gives. It is made here, so that there is one as soon as there can be a
#  DomColor.
QList.createSpecialization(
    DomColor, 'address',
    make='ritual_list_make_DomColor_ptr',
    add='ritual_list_add_DomColor_ptr',
    size='ritual_list_size_DomColor_ptr',
    at='ritual_list_at_DomColor_ptr',
    drop='ritual_list_drop_DomColor_ptr',
)
