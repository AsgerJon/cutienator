"""
DomGradientStop binding of Qt Designer's ui4_p.h
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
#  (his word "script") from Qt Designer's private header 'ui4_p.h',
#  Qt 6.12.0, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ._dom_children import domCheck, domAdopt, domEmpty, domChild

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List, Optional, Sequence, Union

  from ..QtCore import QXmlStreamReader, QXmlStreamWriter
  from . import DomColor
else:
  #  The cute classes this file names in a signature; each is brought in
  #  by the program that uses it, and a signature naming it waits until
  #  then; see 'WAIT'.
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']
  DomColor = WAIT['DomColor']


class DomGradientStop(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt Designer's DomGradientStop, the element
  '<gradientstop>' of a '.ui' file as Qt reads it into memory: what Qt
  Designer, uic and QFormBuilder read a form from, and write one with. Qt
  declares it in its private header 'ui4_p.h', and hands its objects out: a
  class of a program built on QFormBuilder is handed them, and makes them.
  A program makes one as 'DomGradientStop()', reads a '<gradientstop>' into
  it with 'read', and writes it with 'write'.

  Its children: an element that is an object of a Dom class is handed out
  as a cute object that lives inside this one and holds it alive;
  'DomGradientStop' deletes it as it goes, as a setter of its element
  deletes the child it replaces, as 'clear...' and 'read' do, and its cute
  objects then raise RuntimeError, where C++ would read freed memory. A
  setter takes a child the program owns, and this one owns it from there
  on; 'take...' gives it back to the program.
  """

  __qt_class__ = 'DomGradientStop'
  __delete_ritual__ = 'ritual_cute_dom_gradient_stop_delete'

  #  The elements whose child Qt holds by its address, and deletes as it
  #  replaces it.
  __dom_elements__ = ('Color',)

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'DomGradientStop::DomGradientStop()',
    which is called at the first use: a new DomGradientStop holding
    nothing, which Python owns.
    """
    #  DomGradientStop::DomGradientStop()
    ritual = ('ritual_cute_dom_gradient_stop_new')
    self._noteCreation(
        DomGradientStop,
        lambda: Rituals.callFrom('QtDesigner', ritual))

  @overload(QXmlStreamReader)
  def read(self, reader: QXmlStreamReader) -> None:
    """
    Calls Qt's 'void DomGradientStop::read(QXmlStreamReader &reader)':
    reads the element at the reader into this DomGradientStop. Qt deletes
    the children it replaces, and their cute objects are emptied.

    Parameters
    ----------

    reader
      QXmlStreamReader: Passed on by its address; Qt reads from it.
    """
    domEmpty(self, self.__dom_elements__, 'read anew')
    self.uglySide.call(
        'ritual_cute_dom_gradient_stop_read',
        self._valueOf(reader))

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomGradientStop::write(QXmlStreamWriter &writer,
    const QString &tagName = QString()) const': writes this
    DomGradientStop as an element to the writer.

    Parameters
    ----------

    writer
      QXmlStreamWriter: Passed on by its address; Qt writes to it.
    tagName
      str: The name of the element; left out, or '', Qt's own.
    """
    self.uglySide.call(
        'ritual_cute_dom_gradient_stop_write',
        self._valueOf(writer),
        tagName)

  def hasAttributePosition(self) -> bool:
    """Calls Qt's 'bool DomGradientStop::hasAttributePosition() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_gradient_stop_hasAttributePosition')

  def attributePosition(self) -> float:
    """Calls Qt's 'double DomGradientStop::attributePosition() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_gradient_stop_attributePosition')

  @overload(float)
  def setAttributePosition(self, a: float) -> None:
    """Calls Qt's 'void DomGradientStop::setAttributePosition(double a)'."""
    self.uglySide.call(
        'ritual_cute_dom_gradient_stop_setAttributePosition',
        a)

  def clearAttributePosition(self) -> None:
    """Calls Qt's 'void DomGradientStop::clearAttributePosition()'."""
    self.uglySide.call(
        'ritual_cute_dom_gradient_stop_clearAttributePosition')

  def elementColor(self) -> Optional[DomColor]:
    """
    Calls Qt's 'DomColor * DomGradientStop::elementColor() const': the
    child of the element, which lives inside this DomGradientStop; None
    where it holds none.

    Returns
    -------

    Optional[DomColor]
      The child, or None.
    """
    from . import DomColor
    address = self.uglySide.call(
        'ritual_cute_dom_gradient_stop_elementColor')
    return domChild(self, DomColor, 'Color', address)

  def takeElementColor(self) -> Optional[DomColor]:
    """
    Calls Qt's 'DomColor * DomGradientStop::takeElementColor()': gives
    the child of the element back to the program, which owns it from here
    on, and this DomGradientStop holds it no more; None where it holds
    none. The cute objects of the child handed out before are emptied:
    the one given here stands for it.

    Returns
    -------

    Optional[DomColor]
      The child, or None.
    """
    from . import DomColor
    #  Qt flips its note of the element, so taking one that is not there
    #  notes it as there, and 'write' then reads through no object.
    if not self.hasElementColor():
      return None
    address = self.uglySide.call(
        'ritual_cute_dom_gradient_stop_takeElementColor')
    domEmpty(self, ('Color',), 'taken out by \'takeElementColor\'')
    if not address:
      return None
    return DomColor._cuteOwning(address)

  @overload(DomColor)
  def setElementColor(self, a: DomColor) -> None:
    """
    Calls Qt's 'void DomGradientStop::setElementColor(DomColor *a)': the
    child of the element is the DomColor given, which this
    DomGradientStop owns from here on. The child it replaces is deleted,
    and its cute objects emptied.

    Parameters
    ----------

    a
      DomColor: A DomColor the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomGradientStop.
    """
    domCheck(self, a, 'setElementColor')
    domEmpty(self, ('Color',), 'replaced by \'setElementColor\'')
    self.uglySide.call(
        'ritual_cute_dom_gradient_stop_setElementColor',
        self._addressOf(a))
    domAdopt(self, a, 'Color')

  def hasElementColor(self) -> bool:
    """Calls Qt's 'bool DomGradientStop::hasElementColor() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_gradient_stop_hasElementColor')

  def clearElementColor(self) -> None:
    """
    Calls Qt's 'void DomGradientStop::clearElementColor()': deletes the
    child of the element, and empties its cute objects.
    """
    domEmpty(self, ('Color',), 'cleared by \'clearElementColor\'')
    self.uglySide.call('ritual_cute_dom_gradient_stop_clearElementColor')
