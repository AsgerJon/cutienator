"""
DomBrush binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means DomBrush to be private: it declares the class in a header it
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
  from typing import Optional

  from ..QtCore import QXmlStreamReader, QXmlStreamWriter
  from . import DomColor, DomGradient, DomProperty
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  DomColor = WAIT['DomColor']
  DomGradient = WAIT['DomGradient']
  DomProperty = WAIT['DomProperty']
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class DomBrush(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DomBrush: a plain Python object standing in front of
  one C++ DomBrush.

  What exists
  -----------

  Every function of Qt's DomBrush that has a ritual and that Python can call
  so far, 17 names in all: 'read', 'write', 'hasAttributeBrushStyle',
  'attributeBrushStyle', 'setAttributeBrushStyle',
  'clearAttributeBrushStyle', 'kind', 'elementColor', 'takeElementColor',
  'setElementColor', 'elementTexture', 'takeElementTexture',
  'setElementTexture', 'elementGradient', 'takeElementGradient',
  'setElementGradient', 'clear'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's DomBrush that Python can read are
  attributes, 6 in all: 'm_attr_brushStyle', 'm_has_attr_brushStyle',
  'm_kind', 'm_color', 'm_texture', 'm_gradient'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DomBrush::~DomBrush()': the destructor: Python never removes a C++
    DomBrush.

  What has no ritual
  ------------------

  4 of the 23 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ DomBrush is created at the first use, not by 'DomBrush(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DomBrush.
  """

  #  The enums Qt writes inside DomBrush, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class Kind(CuteNum):
    """The enum 'DomBrush::Kind' of Qt, with the 4 names Qt gives in it."""

    Unknown = Kee[int](0)
    Color = Kee[int](1)
    Texture = Kee[int](2)
    Gradient = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DomBrush'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DomBrush, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_attr_brushStyle = Field()
  m_has_attr_brushStyle = Field()
  m_kind = Field()
  m_color = Field()
  m_texture = Field()
  m_gradient = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_attr_brushStyle.GET
  def _getM_attr_brushStyle(self) -> str:
    """
    Reads Qt's data member 'QString DomBrush::m_attr_brushStyle'.
    """
    #  reads the data member QString DomBrush::m_attr_brushStyle
    return self.uglySide.call('ritual_get_8DomBrush17m_attr_brushStyle')

  @m_has_attr_brushStyle.GET
  def _getM_has_attr_brushStyle(self) -> bool:
    """
    Reads Qt's data member 'bool DomBrush::m_has_attr_brushStyle'.
    """
    #  reads the data member bool DomBrush::m_has_attr_brushStyle
    return self.uglySide.call('ritual_get_8DomBrush21m_has_attr_brushStyle')

  @m_kind.GET
  def _getM_kind(self) -> Kind:
    """
    Reads Qt's data member 'DomBrush::Kind DomBrush::m_kind'.
    """
    #  reads the data member Kind DomBrush::m_kind
    return DomBrush.Kind(self.uglySide.call('ritual_get_8DomBrush6m_kind'))

  @m_color.GET
  def _getM_color(self) -> Optional[DomColor]:
    """
    Reads Qt's data member 'DomColor * DomBrush::m_color'.
    """
    #  reads the data member DomColor * DomBrush::m_color
    address = self.uglySide.call('ritual_get_8DomBrush7m_color')
    from . import DomColor
    return DomColor._cuteAt(address)

  @m_texture.GET
  def _getM_texture(self) -> Optional[DomProperty]:
    """
    Reads Qt's data member 'DomProperty * DomBrush::m_texture'.
    """
    #  reads the data member DomProperty * DomBrush::m_texture
    address = self.uglySide.call('ritual_get_8DomBrush9m_texture')
    from . import DomProperty
    return DomProperty._cuteAt(address)

  @m_gradient.GET
  def _getM_gradient(self) -> Optional[DomGradient]:
    """
    Reads Qt's data member 'DomGradient * DomBrush::m_gradient'.
    """
    #  reads the data member DomGradient * DomBrush::m_gradient
    address = self.uglySide.call('ritual_get_8DomBrush10m_gradient')
    from . import DomGradient
    return DomGradient._cuteAt(address)

  def hasAttributeBrushStyle(self) -> bool:
    """
    Calls Qt's 'bool DomBrush::hasAttributeBrushStyle() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/dombrush.html#hasAttributeBrushStyle
    """
    #  bool DomBrush::hasAttributeBrushStyle() const
    return self.uglySide.call(
        'ritual_ZNK8DomBrush22hasAttributeBrushStyleEv',
    )

  def attributeBrushStyle(self) -> str:
    """
    Calls Qt's 'QString DomBrush::attributeBrushStyle() const'.

    Qt's own words: https://doc.qt.io/qt-6/dombrush.html#attributeBrushStyle

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomBrush::attributeBrushStyle() const
    return self.uglySide.call('ritual_ZNK8DomBrush19attributeBrushStyleEv')

  def kind(self) -> Kind:
    """
    Calls Qt's 'Kind DomBrush::kind() const'.

    Qt's own words: https://doc.qt.io/qt-6/dombrush.html#kind

    Returns
    -------

    Kind
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Kind(number)' gives.
    """
    #  Kind DomBrush::kind() const
    return DomBrush.Kind(self.uglySide.call('ritual_ZNK8DomBrush4kindEv'))

  def elementColor(self) -> Optional[DomColor]:
    """
    Calls Qt's 'DomColor *DomBrush::elementColor() const'.

    Qt's own words: https://doc.qt.io/qt-6/dombrush.html#elementColor

    Returns
    -------

    Optional[DomColor]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomColor *DomBrush::elementColor() const
    address = self.uglySide.call('ritual_ZNK8DomBrush12elementColorEv')
    from . import DomColor
    return DomColor._cuteAt(address)

  def elementTexture(self) -> Optional[DomProperty]:
    """
    Calls Qt's 'DomProperty *DomBrush::elementTexture() const'.

    Qt's own words: https://doc.qt.io/qt-6/dombrush.html#elementTexture

    Returns
    -------

    Optional[DomProperty]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomProperty *DomBrush::elementTexture() const
    address = self.uglySide.call('ritual_ZNK8DomBrush14elementTextureEv')
    from . import DomProperty
    return DomProperty._cuteAt(address)

  def elementGradient(self) -> Optional[DomGradient]:
    """
    Calls Qt's 'DomGradient *DomBrush::elementGradient() const'.

    Qt's own words: https://doc.qt.io/qt-6/dombrush.html#elementGradient

    Returns
    -------

    Optional[DomGradient]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomGradient *DomBrush::elementGradient() const
    address = self.uglySide.call('ritual_ZNK8DomBrush15elementGradientEv')
    from . import DomGradient
    return DomGradient._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_attr_brushStyle.SET
  def _setM_attr_brushStyle(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomBrush::m_attr_brushStyle'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_attr_brushStyle', value, str)
    #  writes the data member QString DomBrush::m_attr_brushStyle
    self.uglySide.call('ritual_set_8DomBrush17m_attr_brushStyle', value)

  @m_has_attr_brushStyle.SET
  def _setM_has_attr_brushStyle(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomBrush::m_has_attr_brushStyle'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_brushStyle', value, bool)
    #  writes the data member bool DomBrush::m_has_attr_brushStyle
    self.uglySide.call('ritual_set_8DomBrush21m_has_attr_brushStyle', value)

  @m_kind.SET
  def _setM_kind(self, value: Kind) -> None:
    """
    Writes Qt's data member 'DomBrush::Kind DomBrush::m_kind'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, DomBrush.Kind):
      raise TypeException('m_kind', value, DomBrush.Kind)
    #  writes the data member Kind DomBrush::m_kind
    self.uglySide.call('ritual_set_8DomBrush6m_kind', value.value)

  @m_color.SET
  def _setM_color(self, value: DomColor) -> None:
    """
    Writes Qt's data member 'DomColor * DomBrush::m_color'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import DomColor
    if not isinstance(value, (DomColor, NoneType)):
      raise TypeException('m_color', value, DomColor, NoneType)
    #  writes the data member DomColor * DomBrush::m_color
    self.uglySide.call(
        'ritual_set_8DomBrush7m_color', self._addressOf(value),
    )

  @m_texture.SET
  def _setM_texture(self, value: DomProperty) -> None:
    """
    Writes Qt's data member 'DomProperty * DomBrush::m_texture'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import DomProperty
    if not isinstance(value, (DomProperty, NoneType)):
      raise TypeException('m_texture', value, DomProperty, NoneType)
    #  writes the data member DomProperty * DomBrush::m_texture
    self.uglySide.call(
        'ritual_set_8DomBrush9m_texture', self._addressOf(value),
    )

  @m_gradient.SET
  def _setM_gradient(self, value: DomGradient) -> None:
    """
    Writes Qt's data member 'DomGradient * DomBrush::m_gradient'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import DomGradient
    if not isinstance(value, (DomGradient, NoneType)):
      raise TypeException('m_gradient', value, DomGradient, NoneType)
    #  writes the data member DomGradient * DomBrush::m_gradient
    self.uglySide.call(
        'ritual_set_8DomBrush10m_gradient', self._addressOf(value),
    )

  @overload(str)
  def setAttributeBrushStyle(self, a: str) -> None:
    """
    Calls Qt's 'void DomBrush::setAttributeBrushStyle(const QString &a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/dombrush.html#setAttributeBrushStyle

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomBrush::setAttributeBrushStyle(const QString &a)
    self.uglySide.call(
        'ritual_ZN8DomBrush22setAttributeBrushStyleERK7QString', a,
    )

  @overload(DomColor)
  @overload(NoneType)
  def setElementColor(self, a: Optional[DomColor]) -> None:
    """
    Calls Qt's 'void DomBrush::setElementColor(DomColor *a)'.

    Qt's own words: https://doc.qt.io/qt-6/dombrush.html#setElementColor

    Parameters
    ----------

    a : Optional[DomColor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DomBrush::setElementColor(DomColor *a)
    self.uglySide.call(
        'ritual_ZN8DomBrush15setElementColorEP8DomColor', self._addressOf(a),
    )

  @overload(DomProperty)
  @overload(NoneType)
  def setElementTexture(self, a: Optional[DomProperty]) -> None:
    """
    Calls Qt's 'void DomBrush::setElementTexture(DomProperty *a)'.

    Qt's own words: https://doc.qt.io/qt-6/dombrush.html#setElementTexture

    Parameters
    ----------

    a : Optional[DomProperty]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DomBrush::setElementTexture(DomProperty *a)
    self.uglySide.call(
        'ritual_ZN8DomBrush17setElementTextureEP11DomProperty',
        self._addressOf(a),
    )

  @overload(DomGradient)
  @overload(NoneType)
  def setElementGradient(self, a: Optional[DomGradient]) -> None:
    """
    Calls Qt's 'void DomBrush::setElementGradient(DomGradient *a)'.

    Qt's own words: https://doc.qt.io/qt-6/dombrush.html#setElementGradient

    Parameters
    ----------

    a : Optional[DomGradient]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DomBrush::setElementGradient(DomGradient *a)
    self.uglySide.call(
        'ritual_ZN8DomBrush18setElementGradientEP11DomGradient',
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
    Notes what was given, for Qt's 'DomBrush::DomBrush()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/dombrush.html#DomBrush
    """
    #  DomBrush::DomBrush()
    self._noteCreation(DomBrush, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN8DomBrushC1Ev',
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
    Calls Qt's 'void DomBrush::read(QXmlStreamReader &reader)'.

    Qt's own words: https://doc.qt.io/qt-6/dombrush.html#read

    Parameters
    ----------

    reader : QXmlStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DomBrush::read(QXmlStreamReader &reader)
    self.uglySide.call(
        'ritual_ZN8DomBrush4readER16QXmlStreamReader',
        self._addressOf(reader),
    )

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomBrush::write(QXmlStreamWriter &writer, const QString
    &tagName) const'.

    Qt's own words: https://doc.qt.io/qt-6/dombrush.html#write

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tagName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void DomBrush::write(QXmlStreamWriter &writer, const QString &tagName)
    #      const
    self.uglySide.call(
        'ritual_ZNK8DomBrush5writeER16QXmlStreamWriterRK7QString',
        self._addressOf(writer), tagName,
    )

  def clearAttributeBrushStyle(self) -> None:
    """
    Calls Qt's 'void DomBrush::clearAttributeBrushStyle()'.

    Qt's own words:
    https://doc.qt.io/qt-6/dombrush.html#clearAttributeBrushStyle
    """
    #  void DomBrush::clearAttributeBrushStyle()
    self.uglySide.call('ritual_ZN8DomBrush24clearAttributeBrushStyleEv')

  def takeElementColor(self) -> Optional[DomColor]:
    """
    Calls Qt's 'DomColor *DomBrush::takeElementColor()'.

    Qt's own words: https://doc.qt.io/qt-6/dombrush.html#takeElementColor

    Returns
    -------

    Optional[DomColor]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomColor *DomBrush::takeElementColor()
    address = self.uglySide.call('ritual_ZN8DomBrush16takeElementColorEv')
    from . import DomColor
    return DomColor._cuteAt(address)

  def takeElementTexture(self) -> Optional[DomProperty]:
    """
    Calls Qt's 'DomProperty *DomBrush::takeElementTexture()'.

    Qt's own words: https://doc.qt.io/qt-6/dombrush.html#takeElementTexture

    Returns
    -------

    Optional[DomProperty]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomProperty *DomBrush::takeElementTexture()
    address = self.uglySide.call('ritual_ZN8DomBrush18takeElementTextureEv')
    from . import DomProperty
    return DomProperty._cuteAt(address)

  def takeElementGradient(self) -> Optional[DomGradient]:
    """
    Calls Qt's 'DomGradient *DomBrush::takeElementGradient()'.

    Qt's own words: https://doc.qt.io/qt-6/dombrush.html#takeElementGradient

    Returns
    -------

    Optional[DomGradient]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomGradient *DomBrush::takeElementGradient()
    address = self.uglySide.call('ritual_ZN8DomBrush19takeElementGradientEv')
    from . import DomGradient
    return DomGradient._cuteAt(address)

  def clear(self) -> None:
    """
    Calls Qt's 'void DomBrush::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/dombrush.html#clear
    """
    #  void DomBrush::clear()
    self.uglySide.call('ritual_ZN8DomBrush5clearEv')
