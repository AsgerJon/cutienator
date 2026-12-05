"""
DomGradientStop binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means DomGradientStop to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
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
  from typing import Optional

  from ..QtCore import QXmlStreamReader, QXmlStreamWriter
  from . import DomColor
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  DomColor = WAIT['DomColor']
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class DomGradientStop(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DomGradientStop: a plain Python object standing in
  front of one C++ DomGradientStop.

  What exists
  -----------

  Every function of Qt's DomGradientStop that has a ritual and that Python
  can call so far, 11 names in all: 'read', 'write', 'hasAttributePosition',
  'attributePosition', 'setAttributePosition', 'clearAttributePosition',
  'elementColor', 'takeElementColor', 'setElementColor', 'hasElementColor',
  'clearElementColor'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's DomGradientStop that Python can read are
  attributes, 4 in all: 'm_attr_position', 'm_has_attr_position',
  'm_children', 'm_color'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DomGradientStop::~DomGradientStop()': the destructor: Python never
    removes a C++ DomGradientStop.

  What has no ritual
  ------------------

  4 of the 17 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ DomGradientStop is created at the first use, not by
    'DomGradientStop(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DomGradientStop.
  """

  #  The enums Qt writes inside DomGradientStop, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Child(CuteNum):
    """
    The enum 'DomGradientStop::Child' of Qt, with the 1 names Qt gives in it.
    """

    Color = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DomGradientStop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DomGradientStop, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_attr_position = Field()
  m_has_attr_position = Field()
  m_children = Field()
  m_color = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_attr_position.GET
  def _getM_attr_position(self) -> float:
    """
    Reads Qt's data member 'double DomGradientStop::m_attr_position'.
    """
    #  reads the data member double DomGradientStop::m_attr_position
    return self.uglySide.call(
        'ritual_get_15DomGradientStop15m_attr_position',
    )

  @m_has_attr_position.GET
  def _getM_has_attr_position(self) -> bool:
    """
    Reads Qt's data member 'bool DomGradientStop::m_has_attr_position'.
    """
    #  reads the data member bool DomGradientStop::m_has_attr_position
    return self.uglySide.call(
        'ritual_get_15DomGradientStop19m_has_attr_position',
    )

  @m_children.GET
  def _getM_children(self) -> int:
    """
    Reads Qt's data member 'uint DomGradientStop::m_children'.
    """
    #  reads the data member uint DomGradientStop::m_children
    return self.uglySide.call('ritual_get_15DomGradientStop10m_children')

  @m_color.GET
  def _getM_color(self) -> Optional[DomColor]:
    """
    Reads Qt's data member 'DomColor * DomGradientStop::m_color'.
    """
    #  reads the data member DomColor * DomGradientStop::m_color
    address = self.uglySide.call('ritual_get_15DomGradientStop7m_color')
    from . import DomColor
    return DomColor._cuteAt(address)

  def hasAttributePosition(self) -> bool:
    """
    Calls Qt's 'bool DomGradientStop::hasAttributePosition() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradientstop.html#hasAttributePosition
    """
    #  bool DomGradientStop::hasAttributePosition() const
    return self.uglySide.call(
        'ritual_ZNK15DomGradientStop20hasAttributePositionEv',
    )

  def attributePosition(self) -> float:
    """
    Calls Qt's 'double DomGradientStop::attributePosition() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradientstop.html#attributePosition
    """
    #  double DomGradientStop::attributePosition() const
    return self.uglySide.call(
        'ritual_ZNK15DomGradientStop17attributePositionEv',
    )

  def elementColor(self) -> Optional[DomColor]:
    """
    Calls Qt's 'DomColor *DomGradientStop::elementColor() const'.

    Qt's own words: https://doc.qt.io/qt-6/domgradientstop.html#elementColor

    Returns
    -------

    Optional[DomColor]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomColor *DomGradientStop::elementColor() const
    address = self.uglySide.call(
        'ritual_ZNK15DomGradientStop12elementColorEv',
    )
    from . import DomColor
    return DomColor._cuteAt(address)

  def hasElementColor(self) -> bool:
    """
    Calls Qt's 'bool DomGradientStop::hasElementColor() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradientstop.html#hasElementColor
    """
    #  bool DomGradientStop::hasElementColor() const
    return self.uglySide.call(
        'ritual_ZNK15DomGradientStop15hasElementColorEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_attr_position.SET
  def _setM_attr_position(self, value: float) -> None:
    """
    Writes Qt's data member 'double DomGradientStop::m_attr_position'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_attr_position', value, int, float)
    #  writes the data member double DomGradientStop::m_attr_position
    self.uglySide.call(
        'ritual_set_15DomGradientStop15m_attr_position', value,
    )

  @m_has_attr_position.SET
  def _setM_has_attr_position(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomGradientStop::m_has_attr_position'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_position', value, bool)
    #  writes the data member bool DomGradientStop::m_has_attr_position
    self.uglySide.call(
        'ritual_set_15DomGradientStop19m_has_attr_position', value,
    )

  @m_children.SET
  def _setM_children(self, value: int) -> None:
    """
    Writes Qt's data member 'uint DomGradientStop::m_children'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_children', value, int)
    #  writes the data member uint DomGradientStop::m_children
    self.uglySide.call('ritual_set_15DomGradientStop10m_children', value)

  @m_color.SET
  def _setM_color(self, value: DomColor) -> None:
    """
    Writes Qt's data member 'DomColor * DomGradientStop::m_color'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import DomColor
    if not isinstance(value, (DomColor, NoneType)):
      raise TypeException('m_color', value, DomColor, NoneType)
    #  writes the data member DomColor * DomGradientStop::m_color
    self.uglySide.call(
        'ritual_set_15DomGradientStop7m_color', self._addressOf(value),
    )

  @overload(float)
  def setAttributePosition(self, a: float) -> None:
    """
    Calls Qt's 'void DomGradientStop::setAttributePosition(double a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradientstop.html#setAttributePosition

    Parameters
    ----------

    a : float
      Passed on as it is.
    """
    #  void DomGradientStop::setAttributePosition(double a)
    self.uglySide.call(
        'ritual_ZN15DomGradientStop20setAttributePositionEd', a,
    )

  @overload(DomColor)
  @overload(NoneType)
  def setElementColor(self, a: Optional[DomColor]) -> None:
    """
    Calls Qt's 'void DomGradientStop::setElementColor(DomColor *a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradientstop.html#setElementColor

    Parameters
    ----------

    a : Optional[DomColor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DomGradientStop::setElementColor(DomColor *a)
    self.uglySide.call(
        'ritual_ZN15DomGradientStop15setElementColorEP8DomColor',
        self._addressOf(a),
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
    Notes what was given, for Qt's 'DomGradientStop::DomGradientStop()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradientstop.html#DomGradientStop
    """
    #  DomGradientStop::DomGradientStop()
    self._noteCreation(DomGradientStop, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN15DomGradientStopC1Ev',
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
    Calls Qt's 'void DomGradientStop::read(QXmlStreamReader &reader)'.

    Qt's own words: https://doc.qt.io/qt-6/domgradientstop.html#read

    Parameters
    ----------

    reader : QXmlStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DomGradientStop::read(QXmlStreamReader &reader)
    self.uglySide.call(
        'ritual_ZN15DomGradientStop4readER16QXmlStreamReader',
        self._addressOf(reader),
    )

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomGradientStop::write(QXmlStreamWriter &writer, const
    QString &tagName) const'.

    Qt's own words: https://doc.qt.io/qt-6/domgradientstop.html#write

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tagName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void DomGradientStop::write(QXmlStreamWriter &writer, const QString
    #      &tagName) const
    self.uglySide.call(
        'ritual_ZNK15DomGradientStop5writeER16QXmlStreamWriterRK7QString',
        self._addressOf(writer), tagName,
    )

  def clearAttributePosition(self) -> None:
    """
    Calls Qt's 'void DomGradientStop::clearAttributePosition()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradientstop.html#clearAttributePosition
    """
    #  void DomGradientStop::clearAttributePosition()
    self.uglySide.call(
        'ritual_ZN15DomGradientStop22clearAttributePositionEv',
    )

  def takeElementColor(self) -> Optional[DomColor]:
    """
    Calls Qt's 'DomColor *DomGradientStop::takeElementColor()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradientstop.html#takeElementColor

    Returns
    -------

    Optional[DomColor]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomColor *DomGradientStop::takeElementColor()
    address = self.uglySide.call(
        'ritual_ZN15DomGradientStop16takeElementColorEv',
    )
    from . import DomColor
    return DomColor._cuteAt(address)

  def clearElementColor(self) -> None:
    """
    Calls Qt's 'void DomGradientStop::clearElementColor()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domgradientstop.html#clearElementColor
    """
    #  void DomGradientStop::clearElementColor()
    self.uglySide.call('ritual_ZN15DomGradientStop17clearElementColorEv')


#  Qt's 'QList<DomGradientStop *>': the list of DomGradientStop, which
#  'QList[DomGradientStop]' gives. It is made here, so that there is one as
#  soon as there can be a DomGradientStop.
QList.createSpecialization(
    DomGradientStop, 'address',
    make='ritual_list_make_DomGradientStop_ptr',
    add='ritual_list_add_DomGradientStop_ptr',
    size='ritual_list_size_DomGradientStop_ptr',
    at='ritual_list_at_DomGradientStop_ptr',
    drop='ritual_list_drop_DomGradientStop_ptr',
)
