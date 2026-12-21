"""
DomBrush binding of Qt Designer's ui4_p.h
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
  from . import DomColor
  from . import DomGradient
  from . import DomProperty
else:
  #  The cute classes this file names in a signature; each is brought in
  #  by the program that uses it, and a signature naming it waits until
  #  then; see 'WAIT'.
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']
  DomColor = WAIT['DomColor']
  DomGradient = WAIT['DomGradient']
  DomProperty = WAIT['DomProperty']


class DomBrush(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt Designer's DomBrush, the element '<brush>' of a '.ui'
  file as Qt reads it into memory: what Qt Designer, uic and QFormBuilder
  read a form from, and write one with. Qt declares it in its private
  header 'ui4_p.h', and hands its objects out: a class of a program built
  on QFormBuilder is handed them, and makes them. A program makes one as
  'DomBrush()', reads a '<brush>' into it with 'read', and writes it with
  'write'.

  Its children: an element that is an object of a Dom class is handed out
  as a cute object that lives inside this one and holds it alive;
  'DomBrush' deletes it as it goes, as a setter of its element deletes the
  child it replaces, as 'clear...' and 'read' do, and its cute objects then
  raise RuntimeError, where C++ would read freed memory. A setter takes a
  child the program owns, and this one owns it from there on; 'take...'
  gives it back to the program. It holds one element of those it
  may hold, which 'kind' names: setting one deletes every other.
  'take...' leaves 'kind' naming the child it took, and Qt reads the child
  'kind' names without looking: a Dom object holding such a node is
  refused before Qt reads it, and out of one Qt lent for a call that child
  is not taken; see '_dom_children.domCheckWhole'.
  """

  __qt_class__ = 'DomBrush'
  __delete_ritual__ = 'ritual_cute_dom_brush_delete'

  #  The elements whose child Qt holds by its address, and deletes as it
  #  replaces it.
  __dom_elements__ = ('Color', 'Gradient', 'Texture',)

  class Kind(CuteNum):
    """
    The enum 'DomBrush::Kind' of Qt: which element the DomBrush holds, of
    those it may hold one of.
    """

    Unknown = Kee[int](0)
    Color = Kee[int](1)
    Texture = Kee[int](2)
    Gradient = Kee[int](3)

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'DomBrush::DomBrush()', which is
    called at the first use: a new DomBrush holding nothing, which Python
    owns.
    """
    #  DomBrush::DomBrush()
    ritual = ('ritual_cute_dom_brush_new')
    self._noteCreation(
        DomBrush,
        lambda: Rituals.callFrom('QtDesigner', ritual))

  @overload(QXmlStreamReader)
  def read(self, reader: QXmlStreamReader) -> None:
    """
    Calls Qt's 'void DomBrush::read(QXmlStreamReader &reader)': reads the
    element at the reader into this DomBrush. Qt deletes the children it
    replaces, and their cute objects are emptied.

    Parameters
    ----------

    reader
      QXmlStreamReader: Passed on by its address; Qt reads from it.
    """
    domEmpty(self, self.__dom_elements__, 'read anew')
    self.uglySide.call('ritual_cute_dom_brush_read', self._valueOf(reader))

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomBrush::write(QXmlStreamWriter &writer, const
    QString &tagName = QString()) const': writes this DomBrush as an
    element to the writer.

    Parameters
    ----------

    writer
      QXmlStreamWriter: Passed on by its address; Qt writes to it.
    tagName
      str: The name of the element; left out, or '', Qt's own.
    """
    self.uglySide.call(
        'ritual_cute_dom_brush_write',
        self._valueOf(writer),
        tagName)

  def hasAttributeBrushStyle(self) -> bool:
    """Calls Qt's 'bool DomBrush::hasAttributeBrushStyle() const'."""
    return self.uglySide.call('ritual_cute_dom_brush_hasAttributeBrushStyle')

  def attributeBrushStyle(self) -> str:
    """Calls Qt's 'QString DomBrush::attributeBrushStyle() const'."""
    return self.uglySide.call('ritual_cute_dom_brush_attributeBrushStyle')

  @overload(str)
  def setAttributeBrushStyle(self, a: str) -> None:
    """
    Calls Qt's 'void DomBrush::setAttributeBrushStyle(const QString &a)'.
    DomBrush holds one element of those it may hold: the children it held
    are deleted, and their cute objects emptied.
    """
    domEmpty(
        self,
        self.__dom_elements__,
        'replaced by \'setAttributeBrushStyle\'')
    self.uglySide.call('ritual_cute_dom_brush_setAttributeBrushStyle', a)

  def clearAttributeBrushStyle(self) -> None:
    """Calls Qt's 'void DomBrush::clearAttributeBrushStyle()'."""
    self.uglySide.call('ritual_cute_dom_brush_clearAttributeBrushStyle')

  def kind(self) -> DomBrush.Kind:
    """
    Calls Qt's 'Kind DomBrush::kind() const': which element this DomBrush
    holds.
    """
    value = self.uglySide.call('ritual_cute_dom_brush_kind')
    return DomBrush.Kind(value)

  def elementColor(self) -> Optional[DomColor]:
    """
    Calls Qt's 'DomColor * DomBrush::elementColor() const': the child of
    the element, which lives inside this DomBrush; None where it holds
    none.

    Returns
    -------

    Optional[DomColor]
      The child, or None.
    """
    from . import DomColor
    address = self.uglySide.call('ritual_cute_dom_brush_elementColor')
    return domChild(self, DomColor, 'Color', address)

  def takeElementColor(self) -> Optional[DomColor]:
    """
    Calls Qt's 'DomColor * DomBrush::takeElementColor()': gives the child
    of the element back to the program, which owns it from here on, and
    this DomBrush holds it no more; None where it holds none. The cute
    objects of the child handed out before are emptied: the one given
    here stands for it.

    Returns
    -------

    Optional[DomColor]
      The child, or None.
    """
    from . import DomColor
    domCheckTake(self, 'Color', 'takeElementColor')
    address = self.uglySide.call('ritual_cute_dom_brush_takeElementColor')
    domEmpty(self, ('Color',), 'taken out by \'takeElementColor\'')
    domNoteTaken(self, address)
    if not address:
      return None
    return DomColor._cuteOwning(address)

  @overload(DomColor)
  def setElementColor(self, a: DomColor) -> None:
    """
    Calls Qt's 'void DomBrush::setElementColor(DomColor *a)': the child
    of the element is the DomColor given, which this DomBrush owns from
    here on. The child it replaces is deleted, and its cute objects
    emptied.

    Parameters
    ----------

    a
      DomColor: A DomColor the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomBrush.
    """
    domCheck(self, a, 'setElementColor')
    domEmpty(self, self.__dom_elements__, 'replaced by \'setElementColor\'')
    self.uglySide.call(
        'ritual_cute_dom_brush_setElementColor',
        self._addressOf(a))
    domAdopt(self, a, 'Color')

  def elementTexture(self) -> Optional[DomProperty]:
    """
    Calls Qt's 'DomProperty * DomBrush::elementTexture() const': the
    child of the element, which lives inside this DomBrush; None where it
    holds none.

    Returns
    -------

    Optional[DomProperty]
      The child, or None.
    """
    from . import DomProperty
    address = self.uglySide.call('ritual_cute_dom_brush_elementTexture')
    return domChild(self, DomProperty, 'Texture', address)

  def takeElementTexture(self) -> Optional[DomProperty]:
    """
    Calls Qt's 'DomProperty * DomBrush::takeElementTexture()': gives the
    child of the element back to the program, which owns it from here on,
    and this DomBrush holds it no more; None where it holds none. The
    cute objects of the child handed out before are emptied: the one
    given here stands for it.

    Returns
    -------

    Optional[DomProperty]
      The child, or None.
    """
    from . import DomProperty
    domCheckTake(self, 'Texture', 'takeElementTexture')
    address = self.uglySide.call('ritual_cute_dom_brush_takeElementTexture')
    domEmpty(self, ('Texture',), 'taken out by \'takeElementTexture\'')
    domNoteTaken(self, address)
    if not address:
      return None
    return DomProperty._cuteOwning(address)

  @overload(DomProperty)
  def setElementTexture(self, a: DomProperty) -> None:
    """
    Calls Qt's 'void DomBrush::setElementTexture(DomProperty *a)': the
    child of the element is the DomProperty given, which this DomBrush
    owns from here on. The child it replaces is deleted, and its cute
    objects emptied.

    Parameters
    ----------

    a
      DomProperty: A DomProperty the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomBrush.
    """
    domCheck(self, a, 'setElementTexture')
    domEmpty(
        self,
        self.__dom_elements__,
        'replaced by \'setElementTexture\'')
    self.uglySide.call(
        'ritual_cute_dom_brush_setElementTexture',
        self._addressOf(a))
    domAdopt(self, a, 'Texture')

  def elementGradient(self) -> Optional[DomGradient]:
    """
    Calls Qt's 'DomGradient * DomBrush::elementGradient() const': the
    child of the element, which lives inside this DomBrush; None where it
    holds none.

    Returns
    -------

    Optional[DomGradient]
      The child, or None.
    """
    from . import DomGradient
    address = self.uglySide.call('ritual_cute_dom_brush_elementGradient')
    return domChild(self, DomGradient, 'Gradient', address)

  def takeElementGradient(self) -> Optional[DomGradient]:
    """
    Calls Qt's 'DomGradient * DomBrush::takeElementGradient()': gives the
    child of the element back to the program, which owns it from here on,
    and this DomBrush holds it no more; None where it holds none. The
    cute objects of the child handed out before are emptied: the one
    given here stands for it.

    Returns
    -------

    Optional[DomGradient]
      The child, or None.
    """
    from . import DomGradient
    domCheckTake(self, 'Gradient', 'takeElementGradient')
    address = self.uglySide.call('ritual_cute_dom_brush_takeElementGradient')
    domEmpty(self, ('Gradient',), 'taken out by \'takeElementGradient\'')
    domNoteTaken(self, address)
    if not address:
      return None
    return DomGradient._cuteOwning(address)

  @overload(DomGradient)
  def setElementGradient(self, a: DomGradient) -> None:
    """
    Calls Qt's 'void DomBrush::setElementGradient(DomGradient *a)': the
    child of the element is the DomGradient given, which this DomBrush
    owns from here on. The child it replaces is deleted, and its cute
    objects emptied.

    Parameters
    ----------

    a
      DomGradient: A DomGradient the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomBrush.
    """
    domCheck(self, a, 'setElementGradient')
    domEmpty(
        self,
        self.__dom_elements__,
        'replaced by \'setElementGradient\'')
    self.uglySide.call(
        'ritual_cute_dom_brush_setElementGradient',
        self._addressOf(a))
    domAdopt(self, a, 'Gradient')
