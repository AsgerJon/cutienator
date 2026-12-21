"""
DomProperty binding of Qt Designer's ui4_p.h
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
#  (his word "script") from Qt Designer's private header 'ui4_p.h',
#  Qt 6.12.0, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, MetaCute, CuteNum, WAIT
from ..occult import Rituals
from ._dom_children import domCheck, domAdopt, domEmpty, domChild
from ._dom_children import domCheckTake, domNoteTaken

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List, Optional, Sequence, Union

  from ..QtCore import QXmlStreamReader, QXmlStreamWriter
  from . import DomBrush
  from . import DomChar
  from . import DomColor
  from . import DomDate
  from . import DomDateTime
  from . import DomFont
  from . import DomLocale
  from . import DomPalette
  from . import DomPoint
  from . import DomPointF
  from . import DomRect
  from . import DomRectF
  from . import DomResourceIcon
  from . import DomResourcePixmap
  from . import DomSize
  from . import DomSizeF
  from . import DomSizePolicy
  from . import DomString
  from . import DomStringList
  from . import DomTime
  from . import DomUrl
else:
  #  The cute classes this file names in a signature; each is brought in
  #  by the program that uses it, and a signature naming it waits until
  #  then; see 'WAIT'.
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']
  DomBrush = WAIT['DomBrush']
  DomChar = WAIT['DomChar']
  DomColor = WAIT['DomColor']
  DomDate = WAIT['DomDate']
  DomDateTime = WAIT['DomDateTime']
  DomFont = WAIT['DomFont']
  DomLocale = WAIT['DomLocale']
  DomPalette = WAIT['DomPalette']
  DomPoint = WAIT['DomPoint']
  DomPointF = WAIT['DomPointF']
  DomRect = WAIT['DomRect']
  DomRectF = WAIT['DomRectF']
  DomResourceIcon = WAIT['DomResourceIcon']
  DomResourcePixmap = WAIT['DomResourcePixmap']
  DomSize = WAIT['DomSize']
  DomSizeF = WAIT['DomSizeF']
  DomSizePolicy = WAIT['DomSizePolicy']
  DomString = WAIT['DomString']
  DomStringList = WAIT['DomStringList']
  DomTime = WAIT['DomTime']
  DomUrl = WAIT['DomUrl']


class DomProperty(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt Designer's DomProperty, the element '<property>' of a
  '.ui' file as Qt reads it into memory: what Qt Designer, uic and
  QFormBuilder read a form from, and write one with. Qt declares it in its
  private header 'ui4_p.h', and hands its objects out: a class of a program
  built on QFormBuilder is handed them, and makes them. A program makes one
  as 'DomProperty()', reads a '<property>' into it with 'read', and writes
  it with 'write'.

  Its children: an element that is an object of a Dom class is handed out
  as a cute object that lives inside this one and holds it alive;
  'DomProperty' deletes it as it goes, as a setter of its element deletes
  the child it replaces, as 'clear...' and 'read' do, and its cute objects
  then raise RuntimeError, where C++ would read freed memory. A setter
  takes a child the program owns, and this one owns it from there on;
  'take...' gives it back to the program. It holds one element of those it
  may hold, which 'kind' names: setting one deletes every other.
  'take...' leaves 'kind' naming the child it took, and Qt reads the child
  'kind' names without looking: a Dom object holding such a node is
  refused before Qt reads it, and out of one Qt lent for a call that child
  is not taken; see '_dom_children.domCheckWhole'.
  """

  __qt_class__ = 'DomProperty'
  __delete_ritual__ = 'ritual_cute_dom_property_delete'

  #  The elements whose child Qt holds by its address, and deletes as it
  #  replaces it.
  __dom_elements__ = (
      'Brush', 'Char', 'Color', 'Date', 'DateTime', 'Font', 'IconSet',
      'Locale', 'Palette', 'Pixmap', 'Point', 'PointF', 'Rect',
      'RectF', 'Size', 'SizeF', 'SizePolicy', 'String', 'StringList',
      'Time', 'Url',
  )

  class Kind(CuteNum):
    """
    The enum 'DomProperty::Kind' of Qt: which element the DomProperty
    holds, of those it may hold one of.
    """

    Unknown = Kee[int](0)
    Bool = Kee[int](1)
    Color = Kee[int](2)
    Cstring = Kee[int](3)
    Cursor = Kee[int](4)
    CursorShape = Kee[int](5)
    Enum = Kee[int](6)
    Font = Kee[int](7)
    IconSet = Kee[int](8)
    Pixmap = Kee[int](9)
    Palette = Kee[int](10)
    Point = Kee[int](11)
    Rect = Kee[int](12)
    Set = Kee[int](13)
    Locale = Kee[int](14)
    SizePolicy = Kee[int](15)
    Size = Kee[int](16)
    String = Kee[int](17)
    StringList = Kee[int](18)
    Number = Kee[int](19)
    Float = Kee[int](20)
    Double = Kee[int](21)
    Date = Kee[int](22)
    Time = Kee[int](23)
    DateTime = Kee[int](24)
    PointF = Kee[int](25)
    RectF = Kee[int](26)
    SizeF = Kee[int](27)
    LongLong = Kee[int](28)
    Char = Kee[int](29)
    Url = Kee[int](30)
    UInt = Kee[int](31)
    ULongLong = Kee[int](32)
    Brush = Kee[int](33)

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'DomProperty::DomProperty()', which is
    called at the first use: a new DomProperty holding nothing, which
    Python owns.
    """
    #  DomProperty::DomProperty()
    ritual = ('ritual_cute_dom_property_new')
    self._noteCreation(
        DomProperty,
        lambda: Rituals.callFrom('QtDesigner', ritual))

  @overload(QXmlStreamReader)
  def read(self, reader: QXmlStreamReader) -> None:
    """
    Calls Qt's 'void DomProperty::read(QXmlStreamReader &reader)': reads
    the element at the reader into this DomProperty. Qt deletes the
    children it replaces, and their cute objects are emptied.

    Parameters
    ----------

    reader
      QXmlStreamReader: Passed on by its address; Qt reads from it.
    """
    domEmpty(self, self.__dom_elements__, 'read anew')
    self.uglySide.call(
        'ritual_cute_dom_property_read',
        self._valueOf(reader))

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomProperty::write(QXmlStreamWriter &writer, const
    QString &tagName = QString()) const': writes this DomProperty as an
    element to the writer.

    Parameters
    ----------

    writer
      QXmlStreamWriter: Passed on by its address; Qt writes to it.
    tagName
      str: The name of the element; left out, or '', Qt's own.
    """
    self.uglySide.call(
        'ritual_cute_dom_property_write',
        self._valueOf(writer),
        tagName)

  def hasAttributeName(self) -> bool:
    """Calls Qt's 'bool DomProperty::hasAttributeName() const'."""
    return self.uglySide.call('ritual_cute_dom_property_hasAttributeName')

  def attributeName(self) -> str:
    """Calls Qt's 'QString DomProperty::attributeName() const'."""
    return self.uglySide.call('ritual_cute_dom_property_attributeName')

  @overload(str)
  def setAttributeName(self, a: str) -> None:
    """
    Calls Qt's 'void DomProperty::setAttributeName(const QString &a)'.
    DomProperty holds one element of those it may hold: the children it
    held are deleted, and their cute objects emptied.
    """
    domEmpty(self, self.__dom_elements__, 'replaced by \'setAttributeName\'')
    self.uglySide.call('ritual_cute_dom_property_setAttributeName', a)

  def clearAttributeName(self) -> None:
    """Calls Qt's 'void DomProperty::clearAttributeName()'."""
    self.uglySide.call('ritual_cute_dom_property_clearAttributeName')

  def hasAttributeStdset(self) -> bool:
    """Calls Qt's 'bool DomProperty::hasAttributeStdset() const'."""
    return self.uglySide.call('ritual_cute_dom_property_hasAttributeStdset')

  def attributeStdset(self) -> int:
    """Calls Qt's 'int DomProperty::attributeStdset() const'."""
    return self.uglySide.call('ritual_cute_dom_property_attributeStdset')

  @overload(int)
  def setAttributeStdset(self, a: int) -> None:
    """
    Calls Qt's 'void DomProperty::setAttributeStdset(int a)'. DomProperty
    holds one element of those it may hold: the children it held are
    deleted, and their cute objects emptied.
    """
    domEmpty(
        self,
        self.__dom_elements__,
        'replaced by \'setAttributeStdset\'')
    self.uglySide.call('ritual_cute_dom_property_setAttributeStdset', a)

  def clearAttributeStdset(self) -> None:
    """Calls Qt's 'void DomProperty::clearAttributeStdset()'."""
    self.uglySide.call('ritual_cute_dom_property_clearAttributeStdset')

  def kind(self) -> DomProperty.Kind:
    """
    Calls Qt's 'Kind DomProperty::kind() const': which element this
    DomProperty holds.
    """
    value = self.uglySide.call('ritual_cute_dom_property_kind')
    return DomProperty.Kind(value)

  def elementBool(self) -> str:
    """Calls Qt's 'QString DomProperty::elementBool() const'."""
    return self.uglySide.call('ritual_cute_dom_property_elementBool')

  @overload(str)
  def setElementBool(self, a: str) -> None:
    """
    Calls Qt's 'void DomProperty::setElementBool(const QString &a)'.
    DomProperty holds one element of those it may hold: the children it
    held are deleted, and their cute objects emptied.
    """
    domEmpty(self, self.__dom_elements__, 'replaced by \'setElementBool\'')
    self.uglySide.call('ritual_cute_dom_property_setElementBool', a)

  def elementColor(self) -> Optional[DomColor]:
    """
    Calls Qt's 'DomColor * DomProperty::elementColor() const': the child
    of the element, which lives inside this DomProperty; None where it
    holds none.

    Returns
    -------

    Optional[DomColor]
      The child, or None.
    """
    from . import DomColor
    address = self.uglySide.call('ritual_cute_dom_property_elementColor')
    return domChild(self, DomColor, 'Color', address)

  def takeElementColor(self) -> Optional[DomColor]:
    """
    Calls Qt's 'DomColor * DomProperty::takeElementColor()': gives the
    child of the element back to the program, which owns it from here on,
    and this DomProperty holds it no more; None where it holds none. The
    cute objects of the child handed out before are emptied: the one
    given here stands for it.

    Returns
    -------

    Optional[DomColor]
      The child, or None.
    """
    from . import DomColor
    domCheckTake(self, 'Color', 'takeElementColor')
    address = self.uglySide.call('ritual_cute_dom_property_takeElementColor')
    domEmpty(self, ('Color',), 'taken out by \'takeElementColor\'')
    domNoteTaken(self, address)
    if not address:
      return None
    return DomColor._cuteOwning(address)

  @overload(DomColor)
  def setElementColor(self, a: DomColor) -> None:
    """
    Calls Qt's 'void DomProperty::setElementColor(DomColor *a)': the
    child of the element is the DomColor given, which this DomProperty
    owns from here on. The child it replaces is deleted, and its cute
    objects emptied.

    Parameters
    ----------

    a
      DomColor: A DomColor the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomProperty.
    """
    domCheck(self, a, 'setElementColor')
    domEmpty(self, self.__dom_elements__, 'replaced by \'setElementColor\'')
    self.uglySide.call(
        'ritual_cute_dom_property_setElementColor',
        self._addressOf(a))
    domAdopt(self, a, 'Color')

  def elementCstring(self) -> str:
    """Calls Qt's 'QString DomProperty::elementCstring() const'."""
    return self.uglySide.call('ritual_cute_dom_property_elementCstring')

  @overload(str)
  def setElementCstring(self, a: str) -> None:
    """
    Calls Qt's 'void DomProperty::setElementCstring(const QString &a)'.
    DomProperty holds one element of those it may hold: the children it
    held are deleted, and their cute objects emptied.
    """
    domEmpty(
        self,
        self.__dom_elements__,
        'replaced by \'setElementCstring\'')
    self.uglySide.call('ritual_cute_dom_property_setElementCstring', a)

  def elementCursor(self) -> int:
    """Calls Qt's 'int DomProperty::elementCursor() const'."""
    return self.uglySide.call('ritual_cute_dom_property_elementCursor')

  @overload(int)
  def setElementCursor(self, a: int) -> None:
    """
    Calls Qt's 'void DomProperty::setElementCursor(int a)'. DomProperty
    holds one element of those it may hold: the children it held are
    deleted, and their cute objects emptied.
    """
    domEmpty(self, self.__dom_elements__, 'replaced by \'setElementCursor\'')
    self.uglySide.call('ritual_cute_dom_property_setElementCursor', a)

  def elementCursorShape(self) -> str:
    """Calls Qt's 'QString DomProperty::elementCursorShape() const'."""
    return self.uglySide.call('ritual_cute_dom_property_elementCursorShape')

  @overload(str)
  def setElementCursorShape(self, a: str) -> None:
    """
    Calls Qt's 'void DomProperty::setElementCursorShape(const QString
    &a)'. DomProperty holds one element of those it may hold: the
    children it held are deleted, and their cute objects emptied.
    """
    domEmpty(
        self,
        self.__dom_elements__,
        'replaced by \'setElementCursorShape\'')
    self.uglySide.call('ritual_cute_dom_property_setElementCursorShape', a)

  def elementEnum(self) -> str:
    """Calls Qt's 'QString DomProperty::elementEnum() const'."""
    return self.uglySide.call('ritual_cute_dom_property_elementEnum')

  @overload(str)
  def setElementEnum(self, a: str) -> None:
    """
    Calls Qt's 'void DomProperty::setElementEnum(const QString &a)'.
    DomProperty holds one element of those it may hold: the children it
    held are deleted, and their cute objects emptied.
    """
    domEmpty(self, self.__dom_elements__, 'replaced by \'setElementEnum\'')
    self.uglySide.call('ritual_cute_dom_property_setElementEnum', a)

  def elementFont(self) -> Optional[DomFont]:
    """
    Calls Qt's 'DomFont * DomProperty::elementFont() const': the child of
    the element, which lives inside this DomProperty; None where it holds
    none.

    Returns
    -------

    Optional[DomFont]
      The child, or None.
    """
    from . import DomFont
    address = self.uglySide.call('ritual_cute_dom_property_elementFont')
    return domChild(self, DomFont, 'Font', address)

  def takeElementFont(self) -> Optional[DomFont]:
    """
    Calls Qt's 'DomFont * DomProperty::takeElementFont()': gives the
    child of the element back to the program, which owns it from here on,
    and this DomProperty holds it no more; None where it holds none. The
    cute objects of the child handed out before are emptied: the one
    given here stands for it.

    Returns
    -------

    Optional[DomFont]
      The child, or None.
    """
    from . import DomFont
    domCheckTake(self, 'Font', 'takeElementFont')
    address = self.uglySide.call('ritual_cute_dom_property_takeElementFont')
    domEmpty(self, ('Font',), 'taken out by \'takeElementFont\'')
    domNoteTaken(self, address)
    if not address:
      return None
    return DomFont._cuteOwning(address)

  @overload(DomFont)
  def setElementFont(self, a: DomFont) -> None:
    """
    Calls Qt's 'void DomProperty::setElementFont(DomFont *a)': the child
    of the element is the DomFont given, which this DomProperty owns from
    here on. The child it replaces is deleted, and its cute objects
    emptied.

    Parameters
    ----------

    a
      DomFont: A DomFont the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomProperty.
    """
    domCheck(self, a, 'setElementFont')
    domEmpty(self, self.__dom_elements__, 'replaced by \'setElementFont\'')
    self.uglySide.call(
        'ritual_cute_dom_property_setElementFont',
        self._addressOf(a))
    domAdopt(self, a, 'Font')

  def elementIconSet(self) -> Optional[DomResourceIcon]:
    """
    Calls Qt's 'DomResourceIcon * DomProperty::elementIconSet() const':
    the child of the element, which lives inside this DomProperty; None
    where it holds none.

    Returns
    -------

    Optional[DomResourceIcon]
      The child, or None.
    """
    from . import DomResourceIcon
    address = self.uglySide.call('ritual_cute_dom_property_elementIconSet')
    return domChild(self, DomResourceIcon, 'IconSet', address)

  def takeElementIconSet(self) -> Optional[DomResourceIcon]:
    """
    Calls Qt's 'DomResourceIcon * DomProperty::takeElementIconSet()':
    gives the child of the element back to the program, which owns it
    from here on, and this DomProperty holds it no more; None where it
    holds none. The cute objects of the child handed out before are
    emptied: the one given here stands for it.

    Returns
    -------

    Optional[DomResourceIcon]
      The child, or None.
    """
    from . import DomResourceIcon
    domCheckTake(self, 'IconSet', 'takeElementIconSet')
    address = self.uglySide.call(
        'ritual_cute_dom_property_takeElementIconSet')
    domEmpty(self, ('IconSet',), 'taken out by \'takeElementIconSet\'')
    domNoteTaken(self, address)
    if not address:
      return None
    return DomResourceIcon._cuteOwning(address)

  @overload(DomResourceIcon)
  def setElementIconSet(self, a: DomResourceIcon) -> None:
    """
    Calls Qt's 'void DomProperty::setElementIconSet(DomResourceIcon *a)':
    the child of the element is the DomResourceIcon given, which this
    DomProperty owns from here on. The child it replaces is deleted, and
    its cute objects emptied.

    Parameters
    ----------

    a
      DomResourceIcon: A DomResourceIcon the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomProperty.
    """
    domCheck(self, a, 'setElementIconSet')
    domEmpty(
        self,
        self.__dom_elements__,
        'replaced by \'setElementIconSet\'')
    self.uglySide.call(
        'ritual_cute_dom_property_setElementIconSet',
        self._addressOf(a))
    domAdopt(self, a, 'IconSet')

  def elementPixmap(self) -> Optional[DomResourcePixmap]:
    """
    Calls Qt's 'DomResourcePixmap * DomProperty::elementPixmap() const':
    the child of the element, which lives inside this DomProperty; None
    where it holds none.

    Returns
    -------

    Optional[DomResourcePixmap]
      The child, or None.
    """
    from . import DomResourcePixmap
    address = self.uglySide.call('ritual_cute_dom_property_elementPixmap')
    return domChild(self, DomResourcePixmap, 'Pixmap', address)

  def takeElementPixmap(self) -> Optional[DomResourcePixmap]:
    """
    Calls Qt's 'DomResourcePixmap * DomProperty::takeElementPixmap()':
    gives the child of the element back to the program, which owns it
    from here on, and this DomProperty holds it no more; None where it
    holds none. The cute objects of the child handed out before are
    emptied: the one given here stands for it.

    Returns
    -------

    Optional[DomResourcePixmap]
      The child, or None.
    """
    from . import DomResourcePixmap
    domCheckTake(self, 'Pixmap', 'takeElementPixmap')
    address = self.uglySide.call(
        'ritual_cute_dom_property_takeElementPixmap')
    domEmpty(self, ('Pixmap',), 'taken out by \'takeElementPixmap\'')
    domNoteTaken(self, address)
    if not address:
      return None
    return DomResourcePixmap._cuteOwning(address)

  @overload(DomResourcePixmap)
  def setElementPixmap(self, a: DomResourcePixmap) -> None:
    """
    Calls Qt's 'void DomProperty::setElementPixmap(DomResourcePixmap
    *a)': the child of the element is the DomResourcePixmap given, which
    this DomProperty owns from here on. The child it replaces is deleted,
    and its cute objects emptied.

    Parameters
    ----------

    a
      DomResourcePixmap: A DomResourcePixmap the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomProperty.
    """
    domCheck(self, a, 'setElementPixmap')
    domEmpty(self, self.__dom_elements__, 'replaced by \'setElementPixmap\'')
    self.uglySide.call(
        'ritual_cute_dom_property_setElementPixmap',
        self._addressOf(a))
    domAdopt(self, a, 'Pixmap')

  def elementPalette(self) -> Optional[DomPalette]:
    """
    Calls Qt's 'DomPalette * DomProperty::elementPalette() const': the
    child of the element, which lives inside this DomProperty; None where
    it holds none.

    Returns
    -------

    Optional[DomPalette]
      The child, or None.
    """
    from . import DomPalette
    address = self.uglySide.call('ritual_cute_dom_property_elementPalette')
    return domChild(self, DomPalette, 'Palette', address)

  def takeElementPalette(self) -> Optional[DomPalette]:
    """
    Calls Qt's 'DomPalette * DomProperty::takeElementPalette()': gives
    the child of the element back to the program, which owns it from here
    on, and this DomProperty holds it no more; None where it holds none.
    The cute objects of the child handed out before are emptied: the one
    given here stands for it.

    Returns
    -------

    Optional[DomPalette]
      The child, or None.
    """
    from . import DomPalette
    domCheckTake(self, 'Palette', 'takeElementPalette')
    address = self.uglySide.call(
        'ritual_cute_dom_property_takeElementPalette')
    domEmpty(self, ('Palette',), 'taken out by \'takeElementPalette\'')
    domNoteTaken(self, address)
    if not address:
      return None
    return DomPalette._cuteOwning(address)

  @overload(DomPalette)
  def setElementPalette(self, a: DomPalette) -> None:
    """
    Calls Qt's 'void DomProperty::setElementPalette(DomPalette *a)': the
    child of the element is the DomPalette given, which this DomProperty
    owns from here on. The child it replaces is deleted, and its cute
    objects emptied.

    Parameters
    ----------

    a
      DomPalette: A DomPalette the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomProperty.
    """
    domCheck(self, a, 'setElementPalette')
    domEmpty(
        self,
        self.__dom_elements__,
        'replaced by \'setElementPalette\'')
    self.uglySide.call(
        'ritual_cute_dom_property_setElementPalette',
        self._addressOf(a))
    domAdopt(self, a, 'Palette')

  def elementPoint(self) -> Optional[DomPoint]:
    """
    Calls Qt's 'DomPoint * DomProperty::elementPoint() const': the child
    of the element, which lives inside this DomProperty; None where it
    holds none.

    Returns
    -------

    Optional[DomPoint]
      The child, or None.
    """
    from . import DomPoint
    address = self.uglySide.call('ritual_cute_dom_property_elementPoint')
    return domChild(self, DomPoint, 'Point', address)

  def takeElementPoint(self) -> Optional[DomPoint]:
    """
    Calls Qt's 'DomPoint * DomProperty::takeElementPoint()': gives the
    child of the element back to the program, which owns it from here on,
    and this DomProperty holds it no more; None where it holds none. The
    cute objects of the child handed out before are emptied: the one
    given here stands for it.

    Returns
    -------

    Optional[DomPoint]
      The child, or None.
    """
    from . import DomPoint
    domCheckTake(self, 'Point', 'takeElementPoint')
    address = self.uglySide.call('ritual_cute_dom_property_takeElementPoint')
    domEmpty(self, ('Point',), 'taken out by \'takeElementPoint\'')
    domNoteTaken(self, address)
    if not address:
      return None
    return DomPoint._cuteOwning(address)

  @overload(DomPoint)
  def setElementPoint(self, a: DomPoint) -> None:
    """
    Calls Qt's 'void DomProperty::setElementPoint(DomPoint *a)': the
    child of the element is the DomPoint given, which this DomProperty
    owns from here on. The child it replaces is deleted, and its cute
    objects emptied.

    Parameters
    ----------

    a
      DomPoint: A DomPoint the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomProperty.
    """
    domCheck(self, a, 'setElementPoint')
    domEmpty(self, self.__dom_elements__, 'replaced by \'setElementPoint\'')
    self.uglySide.call(
        'ritual_cute_dom_property_setElementPoint',
        self._addressOf(a))
    domAdopt(self, a, 'Point')

  def elementRect(self) -> Optional[DomRect]:
    """
    Calls Qt's 'DomRect * DomProperty::elementRect() const': the child of
    the element, which lives inside this DomProperty; None where it holds
    none.

    Returns
    -------

    Optional[DomRect]
      The child, or None.
    """
    from . import DomRect
    address = self.uglySide.call('ritual_cute_dom_property_elementRect')
    return domChild(self, DomRect, 'Rect', address)

  def takeElementRect(self) -> Optional[DomRect]:
    """
    Calls Qt's 'DomRect * DomProperty::takeElementRect()': gives the
    child of the element back to the program, which owns it from here on,
    and this DomProperty holds it no more; None where it holds none. The
    cute objects of the child handed out before are emptied: the one
    given here stands for it.

    Returns
    -------

    Optional[DomRect]
      The child, or None.
    """
    from . import DomRect
    domCheckTake(self, 'Rect', 'takeElementRect')
    address = self.uglySide.call('ritual_cute_dom_property_takeElementRect')
    domEmpty(self, ('Rect',), 'taken out by \'takeElementRect\'')
    domNoteTaken(self, address)
    if not address:
      return None
    return DomRect._cuteOwning(address)

  @overload(DomRect)
  def setElementRect(self, a: DomRect) -> None:
    """
    Calls Qt's 'void DomProperty::setElementRect(DomRect *a)': the child
    of the element is the DomRect given, which this DomProperty owns from
    here on. The child it replaces is deleted, and its cute objects
    emptied.

    Parameters
    ----------

    a
      DomRect: A DomRect the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomProperty.
    """
    domCheck(self, a, 'setElementRect')
    domEmpty(self, self.__dom_elements__, 'replaced by \'setElementRect\'')
    self.uglySide.call(
        'ritual_cute_dom_property_setElementRect',
        self._addressOf(a))
    domAdopt(self, a, 'Rect')

  def elementSet(self) -> str:
    """Calls Qt's 'QString DomProperty::elementSet() const'."""
    return self.uglySide.call('ritual_cute_dom_property_elementSet')

  @overload(str)
  def setElementSet(self, a: str) -> None:
    """
    Calls Qt's 'void DomProperty::setElementSet(const QString &a)'.
    DomProperty holds one element of those it may hold: the children it
    held are deleted, and their cute objects emptied.
    """
    domEmpty(self, self.__dom_elements__, 'replaced by \'setElementSet\'')
    self.uglySide.call('ritual_cute_dom_property_setElementSet', a)

  def elementLocale(self) -> Optional[DomLocale]:
    """
    Calls Qt's 'DomLocale * DomProperty::elementLocale() const': the
    child of the element, which lives inside this DomProperty; None where
    it holds none.

    Returns
    -------

    Optional[DomLocale]
      The child, or None.
    """
    from . import DomLocale
    address = self.uglySide.call('ritual_cute_dom_property_elementLocale')
    return domChild(self, DomLocale, 'Locale', address)

  def takeElementLocale(self) -> Optional[DomLocale]:
    """
    Calls Qt's 'DomLocale * DomProperty::takeElementLocale()': gives the
    child of the element back to the program, which owns it from here on,
    and this DomProperty holds it no more; None where it holds none. The
    cute objects of the child handed out before are emptied: the one
    given here stands for it.

    Returns
    -------

    Optional[DomLocale]
      The child, or None.
    """
    from . import DomLocale
    domCheckTake(self, 'Locale', 'takeElementLocale')
    address = self.uglySide.call(
        'ritual_cute_dom_property_takeElementLocale')
    domEmpty(self, ('Locale',), 'taken out by \'takeElementLocale\'')
    domNoteTaken(self, address)
    if not address:
      return None
    return DomLocale._cuteOwning(address)

  @overload(DomLocale)
  def setElementLocale(self, a: DomLocale) -> None:
    """
    Calls Qt's 'void DomProperty::setElementLocale(DomLocale *a)': the
    child of the element is the DomLocale given, which this DomProperty
    owns from here on. The child it replaces is deleted, and its cute
    objects emptied.

    Parameters
    ----------

    a
      DomLocale: A DomLocale the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomProperty.
    """
    domCheck(self, a, 'setElementLocale')
    domEmpty(self, self.__dom_elements__, 'replaced by \'setElementLocale\'')
    self.uglySide.call(
        'ritual_cute_dom_property_setElementLocale',
        self._addressOf(a))
    domAdopt(self, a, 'Locale')

  def elementSizePolicy(self) -> Optional[DomSizePolicy]:
    """
    Calls Qt's 'DomSizePolicy * DomProperty::elementSizePolicy() const':
    the child of the element, which lives inside this DomProperty; None
    where it holds none.

    Returns
    -------

    Optional[DomSizePolicy]
      The child, or None.
    """
    from . import DomSizePolicy
    address = self.uglySide.call(
        'ritual_cute_dom_property_elementSizePolicy')
    return domChild(self, DomSizePolicy, 'SizePolicy', address)

  def takeElementSizePolicy(self) -> Optional[DomSizePolicy]:
    """
    Calls Qt's 'DomSizePolicy * DomProperty::takeElementSizePolicy()':
    gives the child of the element back to the program, which owns it
    from here on, and this DomProperty holds it no more; None where it
    holds none. The cute objects of the child handed out before are
    emptied: the one given here stands for it.

    Returns
    -------

    Optional[DomSizePolicy]
      The child, or None.
    """
    from . import DomSizePolicy
    domCheckTake(self, 'SizePolicy', 'takeElementSizePolicy')
    address = self.uglySide.call(
        'ritual_cute_dom_property_takeElementSizePolicy')
    domEmpty(self, ('SizePolicy',), 'taken out by \'takeElementSizePolicy\'')
    domNoteTaken(self, address)
    if not address:
      return None
    return DomSizePolicy._cuteOwning(address)

  @overload(DomSizePolicy)
  def setElementSizePolicy(self, a: DomSizePolicy) -> None:
    """
    Calls Qt's 'void DomProperty::setElementSizePolicy(DomSizePolicy
    *a)': the child of the element is the DomSizePolicy given, which this
    DomProperty owns from here on. The child it replaces is deleted, and
    its cute objects emptied.

    Parameters
    ----------

    a
      DomSizePolicy: A DomSizePolicy the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomProperty.
    """
    domCheck(self, a, 'setElementSizePolicy')
    domEmpty(
        self,
        self.__dom_elements__,
        'replaced by \'setElementSizePolicy\'')
    self.uglySide.call(
        'ritual_cute_dom_property_setElementSizePolicy',
        self._addressOf(a))
    domAdopt(self, a, 'SizePolicy')

  def elementSize(self) -> Optional[DomSize]:
    """
    Calls Qt's 'DomSize * DomProperty::elementSize() const': the child of
    the element, which lives inside this DomProperty; None where it holds
    none.

    Returns
    -------

    Optional[DomSize]
      The child, or None.
    """
    from . import DomSize
    address = self.uglySide.call('ritual_cute_dom_property_elementSize')
    return domChild(self, DomSize, 'Size', address)

  def takeElementSize(self) -> Optional[DomSize]:
    """
    Calls Qt's 'DomSize * DomProperty::takeElementSize()': gives the
    child of the element back to the program, which owns it from here on,
    and this DomProperty holds it no more; None where it holds none. The
    cute objects of the child handed out before are emptied: the one
    given here stands for it.

    Returns
    -------

    Optional[DomSize]
      The child, or None.
    """
    from . import DomSize
    domCheckTake(self, 'Size', 'takeElementSize')
    address = self.uglySide.call('ritual_cute_dom_property_takeElementSize')
    domEmpty(self, ('Size',), 'taken out by \'takeElementSize\'')
    domNoteTaken(self, address)
    if not address:
      return None
    return DomSize._cuteOwning(address)

  @overload(DomSize)
  def setElementSize(self, a: DomSize) -> None:
    """
    Calls Qt's 'void DomProperty::setElementSize(DomSize *a)': the child
    of the element is the DomSize given, which this DomProperty owns from
    here on. The child it replaces is deleted, and its cute objects
    emptied.

    Parameters
    ----------

    a
      DomSize: A DomSize the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomProperty.
    """
    domCheck(self, a, 'setElementSize')
    domEmpty(self, self.__dom_elements__, 'replaced by \'setElementSize\'')
    self.uglySide.call(
        'ritual_cute_dom_property_setElementSize',
        self._addressOf(a))
    domAdopt(self, a, 'Size')

  def elementString(self) -> Optional[DomString]:
    """
    Calls Qt's 'DomString * DomProperty::elementString() const': the
    child of the element, which lives inside this DomProperty; None where
    it holds none.

    Returns
    -------

    Optional[DomString]
      The child, or None.
    """
    from . import DomString
    address = self.uglySide.call('ritual_cute_dom_property_elementString')
    return domChild(self, DomString, 'String', address)

  def takeElementString(self) -> Optional[DomString]:
    """
    Calls Qt's 'DomString * DomProperty::takeElementString()': gives the
    child of the element back to the program, which owns it from here on,
    and this DomProperty holds it no more; None where it holds none. The
    cute objects of the child handed out before are emptied: the one
    given here stands for it.

    Returns
    -------

    Optional[DomString]
      The child, or None.
    """
    from . import DomString
    domCheckTake(self, 'String', 'takeElementString')
    address = self.uglySide.call(
        'ritual_cute_dom_property_takeElementString')
    domEmpty(self, ('String',), 'taken out by \'takeElementString\'')
    domNoteTaken(self, address)
    if not address:
      return None
    return DomString._cuteOwning(address)

  @overload(DomString)
  def setElementString(self, a: DomString) -> None:
    """
    Calls Qt's 'void DomProperty::setElementString(DomString *a)': the
    child of the element is the DomString given, which this DomProperty
    owns from here on. The child it replaces is deleted, and its cute
    objects emptied.

    Parameters
    ----------

    a
      DomString: A DomString the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomProperty.
    """
    domCheck(self, a, 'setElementString')
    domEmpty(self, self.__dom_elements__, 'replaced by \'setElementString\'')
    self.uglySide.call(
        'ritual_cute_dom_property_setElementString',
        self._addressOf(a))
    domAdopt(self, a, 'String')

  def elementStringList(self) -> Optional[DomStringList]:
    """
    Calls Qt's 'DomStringList * DomProperty::elementStringList() const':
    the child of the element, which lives inside this DomProperty; None
    where it holds none.

    Returns
    -------

    Optional[DomStringList]
      The child, or None.
    """
    from . import DomStringList
    address = self.uglySide.call(
        'ritual_cute_dom_property_elementStringList')
    return domChild(self, DomStringList, 'StringList', address)

  def takeElementStringList(self) -> Optional[DomStringList]:
    """
    Calls Qt's 'DomStringList * DomProperty::takeElementStringList()':
    gives the child of the element back to the program, which owns it
    from here on, and this DomProperty holds it no more; None where it
    holds none. The cute objects of the child handed out before are
    emptied: the one given here stands for it.

    Returns
    -------

    Optional[DomStringList]
      The child, or None.
    """
    from . import DomStringList
    domCheckTake(self, 'StringList', 'takeElementStringList')
    address = self.uglySide.call(
        'ritual_cute_dom_property_takeElementStringList')
    domEmpty(self, ('StringList',), 'taken out by \'takeElementStringList\'')
    domNoteTaken(self, address)
    if not address:
      return None
    return DomStringList._cuteOwning(address)

  @overload(DomStringList)
  def setElementStringList(self, a: DomStringList) -> None:
    """
    Calls Qt's 'void DomProperty::setElementStringList(DomStringList
    *a)': the child of the element is the DomStringList given, which this
    DomProperty owns from here on. The child it replaces is deleted, and
    its cute objects emptied.

    Parameters
    ----------

    a
      DomStringList: A DomStringList the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomProperty.
    """
    domCheck(self, a, 'setElementStringList')
    domEmpty(
        self,
        self.__dom_elements__,
        'replaced by \'setElementStringList\'')
    self.uglySide.call(
        'ritual_cute_dom_property_setElementStringList',
        self._addressOf(a))
    domAdopt(self, a, 'StringList')

  def elementNumber(self) -> int:
    """Calls Qt's 'int DomProperty::elementNumber() const'."""
    return self.uglySide.call('ritual_cute_dom_property_elementNumber')

  @overload(int)
  def setElementNumber(self, a: int) -> None:
    """
    Calls Qt's 'void DomProperty::setElementNumber(int a)'. DomProperty
    holds one element of those it may hold: the children it held are
    deleted, and their cute objects emptied.
    """
    domEmpty(self, self.__dom_elements__, 'replaced by \'setElementNumber\'')
    self.uglySide.call('ritual_cute_dom_property_setElementNumber', a)

  def elementFloat(self) -> float:
    """Calls Qt's 'float DomProperty::elementFloat() const'."""
    return self.uglySide.call('ritual_cute_dom_property_elementFloat')

  @overload(float)
  def setElementFloat(self, a: float) -> None:
    """
    Calls Qt's 'void DomProperty::setElementFloat(float a)'. DomProperty
    holds one element of those it may hold: the children it held are
    deleted, and their cute objects emptied.
    """
    domEmpty(self, self.__dom_elements__, 'replaced by \'setElementFloat\'')
    self.uglySide.call('ritual_cute_dom_property_setElementFloat', a)

  def elementDouble(self) -> float:
    """Calls Qt's 'double DomProperty::elementDouble() const'."""
    return self.uglySide.call('ritual_cute_dom_property_elementDouble')

  @overload(float)
  def setElementDouble(self, a: float) -> None:
    """
    Calls Qt's 'void DomProperty::setElementDouble(double a)'.
    DomProperty holds one element of those it may hold: the children it
    held are deleted, and their cute objects emptied.
    """
    domEmpty(self, self.__dom_elements__, 'replaced by \'setElementDouble\'')
    self.uglySide.call('ritual_cute_dom_property_setElementDouble', a)

  def elementDate(self) -> Optional[DomDate]:
    """
    Calls Qt's 'DomDate * DomProperty::elementDate() const': the child of
    the element, which lives inside this DomProperty; None where it holds
    none.

    Returns
    -------

    Optional[DomDate]
      The child, or None.
    """
    from . import DomDate
    address = self.uglySide.call('ritual_cute_dom_property_elementDate')
    return domChild(self, DomDate, 'Date', address)

  def takeElementDate(self) -> Optional[DomDate]:
    """
    Calls Qt's 'DomDate * DomProperty::takeElementDate()': gives the
    child of the element back to the program, which owns it from here on,
    and this DomProperty holds it no more; None where it holds none. The
    cute objects of the child handed out before are emptied: the one
    given here stands for it.

    Returns
    -------

    Optional[DomDate]
      The child, or None.
    """
    from . import DomDate
    domCheckTake(self, 'Date', 'takeElementDate')
    address = self.uglySide.call('ritual_cute_dom_property_takeElementDate')
    domEmpty(self, ('Date',), 'taken out by \'takeElementDate\'')
    domNoteTaken(self, address)
    if not address:
      return None
    return DomDate._cuteOwning(address)

  @overload(DomDate)
  def setElementDate(self, a: DomDate) -> None:
    """
    Calls Qt's 'void DomProperty::setElementDate(DomDate *a)': the child
    of the element is the DomDate given, which this DomProperty owns from
    here on. The child it replaces is deleted, and its cute objects
    emptied.

    Parameters
    ----------

    a
      DomDate: A DomDate the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomProperty.
    """
    domCheck(self, a, 'setElementDate')
    domEmpty(self, self.__dom_elements__, 'replaced by \'setElementDate\'')
    self.uglySide.call(
        'ritual_cute_dom_property_setElementDate',
        self._addressOf(a))
    domAdopt(self, a, 'Date')

  def elementTime(self) -> Optional[DomTime]:
    """
    Calls Qt's 'DomTime * DomProperty::elementTime() const': the child of
    the element, which lives inside this DomProperty; None where it holds
    none.

    Returns
    -------

    Optional[DomTime]
      The child, or None.
    """
    from . import DomTime
    address = self.uglySide.call('ritual_cute_dom_property_elementTime')
    return domChild(self, DomTime, 'Time', address)

  def takeElementTime(self) -> Optional[DomTime]:
    """
    Calls Qt's 'DomTime * DomProperty::takeElementTime()': gives the
    child of the element back to the program, which owns it from here on,
    and this DomProperty holds it no more; None where it holds none. The
    cute objects of the child handed out before are emptied: the one
    given here stands for it.

    Returns
    -------

    Optional[DomTime]
      The child, or None.
    """
    from . import DomTime
    domCheckTake(self, 'Time', 'takeElementTime')
    address = self.uglySide.call('ritual_cute_dom_property_takeElementTime')
    domEmpty(self, ('Time',), 'taken out by \'takeElementTime\'')
    domNoteTaken(self, address)
    if not address:
      return None
    return DomTime._cuteOwning(address)

  @overload(DomTime)
  def setElementTime(self, a: DomTime) -> None:
    """
    Calls Qt's 'void DomProperty::setElementTime(DomTime *a)': the child
    of the element is the DomTime given, which this DomProperty owns from
    here on. The child it replaces is deleted, and its cute objects
    emptied.

    Parameters
    ----------

    a
      DomTime: A DomTime the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomProperty.
    """
    domCheck(self, a, 'setElementTime')
    domEmpty(self, self.__dom_elements__, 'replaced by \'setElementTime\'')
    self.uglySide.call(
        'ritual_cute_dom_property_setElementTime',
        self._addressOf(a))
    domAdopt(self, a, 'Time')

  def elementDateTime(self) -> Optional[DomDateTime]:
    """
    Calls Qt's 'DomDateTime * DomProperty::elementDateTime() const': the
    child of the element, which lives inside this DomProperty; None where
    it holds none.

    Returns
    -------

    Optional[DomDateTime]
      The child, or None.
    """
    from . import DomDateTime
    address = self.uglySide.call('ritual_cute_dom_property_elementDateTime')
    return domChild(self, DomDateTime, 'DateTime', address)

  def takeElementDateTime(self) -> Optional[DomDateTime]:
    """
    Calls Qt's 'DomDateTime * DomProperty::takeElementDateTime()': gives
    the child of the element back to the program, which owns it from here
    on, and this DomProperty holds it no more; None where it holds none.
    The cute objects of the child handed out before are emptied: the one
    given here stands for it.

    Returns
    -------

    Optional[DomDateTime]
      The child, or None.
    """
    from . import DomDateTime
    domCheckTake(self, 'DateTime', 'takeElementDateTime')
    address = self.uglySide.call(
        'ritual_cute_dom_property_takeElementDateTime')
    domEmpty(self, ('DateTime',), 'taken out by \'takeElementDateTime\'')
    domNoteTaken(self, address)
    if not address:
      return None
    return DomDateTime._cuteOwning(address)

  @overload(DomDateTime)
  def setElementDateTime(self, a: DomDateTime) -> None:
    """
    Calls Qt's 'void DomProperty::setElementDateTime(DomDateTime *a)':
    the child of the element is the DomDateTime given, which this
    DomProperty owns from here on. The child it replaces is deleted, and
    its cute objects emptied.

    Parameters
    ----------

    a
      DomDateTime: A DomDateTime the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomProperty.
    """
    domCheck(self, a, 'setElementDateTime')
    domEmpty(
        self,
        self.__dom_elements__,
        'replaced by \'setElementDateTime\'')
    self.uglySide.call(
        'ritual_cute_dom_property_setElementDateTime',
        self._addressOf(a))
    domAdopt(self, a, 'DateTime')

  def elementPointF(self) -> Optional[DomPointF]:
    """
    Calls Qt's 'DomPointF * DomProperty::elementPointF() const': the
    child of the element, which lives inside this DomProperty; None where
    it holds none.

    Returns
    -------

    Optional[DomPointF]
      The child, or None.
    """
    from . import DomPointF
    address = self.uglySide.call('ritual_cute_dom_property_elementPointF')
    return domChild(self, DomPointF, 'PointF', address)

  def takeElementPointF(self) -> Optional[DomPointF]:
    """
    Calls Qt's 'DomPointF * DomProperty::takeElementPointF()': gives the
    child of the element back to the program, which owns it from here on,
    and this DomProperty holds it no more; None where it holds none. The
    cute objects of the child handed out before are emptied: the one
    given here stands for it.

    Returns
    -------

    Optional[DomPointF]
      The child, or None.
    """
    from . import DomPointF
    domCheckTake(self, 'PointF', 'takeElementPointF')
    address = self.uglySide.call(
        'ritual_cute_dom_property_takeElementPointF')
    domEmpty(self, ('PointF',), 'taken out by \'takeElementPointF\'')
    domNoteTaken(self, address)
    if not address:
      return None
    return DomPointF._cuteOwning(address)

  @overload(DomPointF)
  def setElementPointF(self, a: DomPointF) -> None:
    """
    Calls Qt's 'void DomProperty::setElementPointF(DomPointF *a)': the
    child of the element is the DomPointF given, which this DomProperty
    owns from here on. The child it replaces is deleted, and its cute
    objects emptied.

    Parameters
    ----------

    a
      DomPointF: A DomPointF the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomProperty.
    """
    domCheck(self, a, 'setElementPointF')
    domEmpty(self, self.__dom_elements__, 'replaced by \'setElementPointF\'')
    self.uglySide.call(
        'ritual_cute_dom_property_setElementPointF',
        self._addressOf(a))
    domAdopt(self, a, 'PointF')

  def elementRectF(self) -> Optional[DomRectF]:
    """
    Calls Qt's 'DomRectF * DomProperty::elementRectF() const': the child
    of the element, which lives inside this DomProperty; None where it
    holds none.

    Returns
    -------

    Optional[DomRectF]
      The child, or None.
    """
    from . import DomRectF
    address = self.uglySide.call('ritual_cute_dom_property_elementRectF')
    return domChild(self, DomRectF, 'RectF', address)

  def takeElementRectF(self) -> Optional[DomRectF]:
    """
    Calls Qt's 'DomRectF * DomProperty::takeElementRectF()': gives the
    child of the element back to the program, which owns it from here on,
    and this DomProperty holds it no more; None where it holds none. The
    cute objects of the child handed out before are emptied: the one
    given here stands for it.

    Returns
    -------

    Optional[DomRectF]
      The child, or None.
    """
    from . import DomRectF
    domCheckTake(self, 'RectF', 'takeElementRectF')
    address = self.uglySide.call('ritual_cute_dom_property_takeElementRectF')
    domEmpty(self, ('RectF',), 'taken out by \'takeElementRectF\'')
    domNoteTaken(self, address)
    if not address:
      return None
    return DomRectF._cuteOwning(address)

  @overload(DomRectF)
  def setElementRectF(self, a: DomRectF) -> None:
    """
    Calls Qt's 'void DomProperty::setElementRectF(DomRectF *a)': the
    child of the element is the DomRectF given, which this DomProperty
    owns from here on. The child it replaces is deleted, and its cute
    objects emptied.

    Parameters
    ----------

    a
      DomRectF: A DomRectF the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomProperty.
    """
    domCheck(self, a, 'setElementRectF')
    domEmpty(self, self.__dom_elements__, 'replaced by \'setElementRectF\'')
    self.uglySide.call(
        'ritual_cute_dom_property_setElementRectF',
        self._addressOf(a))
    domAdopt(self, a, 'RectF')

  def elementSizeF(self) -> Optional[DomSizeF]:
    """
    Calls Qt's 'DomSizeF * DomProperty::elementSizeF() const': the child
    of the element, which lives inside this DomProperty; None where it
    holds none.

    Returns
    -------

    Optional[DomSizeF]
      The child, or None.
    """
    from . import DomSizeF
    address = self.uglySide.call('ritual_cute_dom_property_elementSizeF')
    return domChild(self, DomSizeF, 'SizeF', address)

  def takeElementSizeF(self) -> Optional[DomSizeF]:
    """
    Calls Qt's 'DomSizeF * DomProperty::takeElementSizeF()': gives the
    child of the element back to the program, which owns it from here on,
    and this DomProperty holds it no more; None where it holds none. The
    cute objects of the child handed out before are emptied: the one
    given here stands for it.

    Returns
    -------

    Optional[DomSizeF]
      The child, or None.
    """
    from . import DomSizeF
    domCheckTake(self, 'SizeF', 'takeElementSizeF')
    address = self.uglySide.call('ritual_cute_dom_property_takeElementSizeF')
    domEmpty(self, ('SizeF',), 'taken out by \'takeElementSizeF\'')
    domNoteTaken(self, address)
    if not address:
      return None
    return DomSizeF._cuteOwning(address)

  @overload(DomSizeF)
  def setElementSizeF(self, a: DomSizeF) -> None:
    """
    Calls Qt's 'void DomProperty::setElementSizeF(DomSizeF *a)': the
    child of the element is the DomSizeF given, which this DomProperty
    owns from here on. The child it replaces is deleted, and its cute
    objects emptied.

    Parameters
    ----------

    a
      DomSizeF: A DomSizeF the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomProperty.
    """
    domCheck(self, a, 'setElementSizeF')
    domEmpty(self, self.__dom_elements__, 'replaced by \'setElementSizeF\'')
    self.uglySide.call(
        'ritual_cute_dom_property_setElementSizeF',
        self._addressOf(a))
    domAdopt(self, a, 'SizeF')

  def elementLongLong(self) -> int:
    """Calls Qt's 'qlonglong DomProperty::elementLongLong() const'."""
    return self.uglySide.call('ritual_cute_dom_property_elementLongLong')

  @overload(int)
  def setElementLongLong(self, a: int) -> None:
    """
    Calls Qt's 'void DomProperty::setElementLongLong(qlonglong a)'.
    DomProperty holds one element of those it may hold: the children it
    held are deleted, and their cute objects emptied.
    """
    domEmpty(
        self,
        self.__dom_elements__,
        'replaced by \'setElementLongLong\'')
    self.uglySide.call('ritual_cute_dom_property_setElementLongLong', a)

  def elementChar(self) -> Optional[DomChar]:
    """
    Calls Qt's 'DomChar * DomProperty::elementChar() const': the child of
    the element, which lives inside this DomProperty; None where it holds
    none.

    Returns
    -------

    Optional[DomChar]
      The child, or None.
    """
    from . import DomChar
    address = self.uglySide.call('ritual_cute_dom_property_elementChar')
    return domChild(self, DomChar, 'Char', address)

  def takeElementChar(self) -> Optional[DomChar]:
    """
    Calls Qt's 'DomChar * DomProperty::takeElementChar()': gives the
    child of the element back to the program, which owns it from here on,
    and this DomProperty holds it no more; None where it holds none. The
    cute objects of the child handed out before are emptied: the one
    given here stands for it.

    Returns
    -------

    Optional[DomChar]
      The child, or None.
    """
    from . import DomChar
    domCheckTake(self, 'Char', 'takeElementChar')
    address = self.uglySide.call('ritual_cute_dom_property_takeElementChar')
    domEmpty(self, ('Char',), 'taken out by \'takeElementChar\'')
    domNoteTaken(self, address)
    if not address:
      return None
    return DomChar._cuteOwning(address)

  @overload(DomChar)
  def setElementChar(self, a: DomChar) -> None:
    """
    Calls Qt's 'void DomProperty::setElementChar(DomChar *a)': the child
    of the element is the DomChar given, which this DomProperty owns from
    here on. The child it replaces is deleted, and its cute objects
    emptied.

    Parameters
    ----------

    a
      DomChar: A DomChar the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomProperty.
    """
    domCheck(self, a, 'setElementChar')
    domEmpty(self, self.__dom_elements__, 'replaced by \'setElementChar\'')
    self.uglySide.call(
        'ritual_cute_dom_property_setElementChar',
        self._addressOf(a))
    domAdopt(self, a, 'Char')

  def elementUrl(self) -> Optional[DomUrl]:
    """
    Calls Qt's 'DomUrl * DomProperty::elementUrl() const': the child of
    the element, which lives inside this DomProperty; None where it holds
    none.

    Returns
    -------

    Optional[DomUrl]
      The child, or None.
    """
    from . import DomUrl
    address = self.uglySide.call('ritual_cute_dom_property_elementUrl')
    return domChild(self, DomUrl, 'Url', address)

  def takeElementUrl(self) -> Optional[DomUrl]:
    """
    Calls Qt's 'DomUrl * DomProperty::takeElementUrl()': gives the child
    of the element back to the program, which owns it from here on, and
    this DomProperty holds it no more; None where it holds none. The cute
    objects of the child handed out before are emptied: the one given
    here stands for it.

    Returns
    -------

    Optional[DomUrl]
      The child, or None.
    """
    from . import DomUrl
    domCheckTake(self, 'Url', 'takeElementUrl')
    address = self.uglySide.call('ritual_cute_dom_property_takeElementUrl')
    domEmpty(self, ('Url',), 'taken out by \'takeElementUrl\'')
    domNoteTaken(self, address)
    if not address:
      return None
    return DomUrl._cuteOwning(address)

  @overload(DomUrl)
  def setElementUrl(self, a: DomUrl) -> None:
    """
    Calls Qt's 'void DomProperty::setElementUrl(DomUrl *a)': the child of
    the element is the DomUrl given, which this DomProperty owns from
    here on. The child it replaces is deleted, and its cute objects
    emptied.

    Parameters
    ----------

    a
      DomUrl: A DomUrl the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomProperty.
    """
    domCheck(self, a, 'setElementUrl')
    domEmpty(self, self.__dom_elements__, 'replaced by \'setElementUrl\'')
    self.uglySide.call(
        'ritual_cute_dom_property_setElementUrl',
        self._addressOf(a))
    domAdopt(self, a, 'Url')

  def elementUInt(self) -> int:
    """Calls Qt's 'uint DomProperty::elementUInt() const'."""
    return self.uglySide.call('ritual_cute_dom_property_elementUInt')

  @overload(int)
  def setElementUInt(self, a: int) -> None:
    """
    Calls Qt's 'void DomProperty::setElementUInt(uint a)'. DomProperty
    holds one element of those it may hold: the children it held are
    deleted, and their cute objects emptied.
    """
    domEmpty(self, self.__dom_elements__, 'replaced by \'setElementUInt\'')
    self.uglySide.call('ritual_cute_dom_property_setElementUInt', a)

  def elementULongLong(self) -> int:
    """Calls Qt's 'qulonglong DomProperty::elementULongLong() const'."""
    return self.uglySide.call('ritual_cute_dom_property_elementULongLong')

  @overload(int)
  def setElementULongLong(self, a: int) -> None:
    """
    Calls Qt's 'void DomProperty::setElementULongLong(qulonglong a)'.
    DomProperty holds one element of those it may hold: the children it
    held are deleted, and their cute objects emptied.
    """
    domEmpty(
        self,
        self.__dom_elements__,
        'replaced by \'setElementULongLong\'')
    self.uglySide.call('ritual_cute_dom_property_setElementULongLong', a)

  def elementBrush(self) -> Optional[DomBrush]:
    """
    Calls Qt's 'DomBrush * DomProperty::elementBrush() const': the child
    of the element, which lives inside this DomProperty; None where it
    holds none.

    Returns
    -------

    Optional[DomBrush]
      The child, or None.
    """
    from . import DomBrush
    address = self.uglySide.call('ritual_cute_dom_property_elementBrush')
    return domChild(self, DomBrush, 'Brush', address)

  def takeElementBrush(self) -> Optional[DomBrush]:
    """
    Calls Qt's 'DomBrush * DomProperty::takeElementBrush()': gives the
    child of the element back to the program, which owns it from here on,
    and this DomProperty holds it no more; None where it holds none. The
    cute objects of the child handed out before are emptied: the one
    given here stands for it.

    Returns
    -------

    Optional[DomBrush]
      The child, or None.
    """
    from . import DomBrush
    domCheckTake(self, 'Brush', 'takeElementBrush')
    address = self.uglySide.call('ritual_cute_dom_property_takeElementBrush')
    domEmpty(self, ('Brush',), 'taken out by \'takeElementBrush\'')
    domNoteTaken(self, address)
    if not address:
      return None
    return DomBrush._cuteOwning(address)

  @overload(DomBrush)
  def setElementBrush(self, a: DomBrush) -> None:
    """
    Calls Qt's 'void DomProperty::setElementBrush(DomBrush *a)': the
    child of the element is the DomBrush given, which this DomProperty
    owns from here on. The child it replaces is deleted, and its cute
    objects emptied.

    Parameters
    ----------

    a
      DomBrush: A DomBrush the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomProperty.
    """
    domCheck(self, a, 'setElementBrush')
    domEmpty(self, self.__dom_elements__, 'replaced by \'setElementBrush\'')
    self.uglySide.call(
        'ritual_cute_dom_property_setElementBrush',
        self._addressOf(a))
    domAdopt(self, a, 'Brush')
