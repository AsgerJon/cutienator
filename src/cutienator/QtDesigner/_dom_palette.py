"""
DomPalette binding of Qt Designer's ui4_p.h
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
  from . import DomColorGroup
else:
  #  The cute classes this file names in a signature; each is brought in
  #  by the program that uses it, and a signature naming it waits until
  #  then; see 'WAIT'.
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']
  DomColorGroup = WAIT['DomColorGroup']


class DomPalette(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt Designer's DomPalette, the element '<palette>' of a
  '.ui' file as Qt reads it into memory: what Qt Designer, uic and
  QFormBuilder read a form from, and write one with. Qt declares it in its
  private header 'ui4_p.h', and hands its objects out: a class of a program
  built on QFormBuilder is handed them, and makes them. A program makes one
  as 'DomPalette()', reads a '<palette>' into it with 'read', and writes it
  with 'write'.

  Its children: an element that is an object of a Dom class is handed out
  as a cute object that lives inside this one and holds it alive;
  'DomPalette' deletes it as it goes, as a setter of its element deletes
  the child it replaces, as 'clear...' and 'read' do, and its cute objects
  then raise RuntimeError, where C++ would read freed memory. A setter
  takes a child the program owns, and this one owns it from there on;
  'take...' gives it back to the program.
  """

  __qt_class__ = 'DomPalette'
  __delete_ritual__ = 'ritual_cute_dom_palette_delete'

  #  The elements whose child Qt holds by its address, and deletes as it
  #  replaces it.
  __dom_elements__ = ('Active', 'Disabled', 'Inactive',)

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'DomPalette::DomPalette()', which is
    called at the first use: a new DomPalette holding nothing, which
    Python owns.
    """
    #  DomPalette::DomPalette()
    ritual = ('ritual_cute_dom_palette_new')
    self._noteCreation(
        DomPalette,
        lambda: Rituals.callFrom('QtDesigner', ritual))

  @overload(QXmlStreamReader)
  def read(self, reader: QXmlStreamReader) -> None:
    """
    Calls Qt's 'void DomPalette::read(QXmlStreamReader &reader)': reads
    the element at the reader into this DomPalette. Qt deletes the
    children it replaces, and their cute objects are emptied.

    Parameters
    ----------

    reader
      QXmlStreamReader: Passed on by its address; Qt reads from it.
    """
    domEmpty(self, self.__dom_elements__, 'read anew')
    self.uglySide.call('ritual_cute_dom_palette_read', self._valueOf(reader))

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomPalette::write(QXmlStreamWriter &writer, const
    QString &tagName = QString()) const': writes this DomPalette as an
    element to the writer.

    Parameters
    ----------

    writer
      QXmlStreamWriter: Passed on by its address; Qt writes to it.
    tagName
      str: The name of the element; left out, or '', Qt's own.
    """
    self.uglySide.call(
        'ritual_cute_dom_palette_write',
        self._valueOf(writer),
        tagName)

  def elementActive(self) -> Optional[DomColorGroup]:
    """
    Calls Qt's 'DomColorGroup * DomPalette::elementActive() const': the
    child of the element, which lives inside this DomPalette; None where
    it holds none.

    Returns
    -------

    Optional[DomColorGroup]
      The child, or None.
    """
    from . import DomColorGroup
    address = self.uglySide.call('ritual_cute_dom_palette_elementActive')
    return domChild(self, DomColorGroup, 'Active', address)

  def takeElementActive(self) -> Optional[DomColorGroup]:
    """
    Calls Qt's 'DomColorGroup * DomPalette::takeElementActive()': gives
    the child of the element back to the program, which owns it from here
    on, and this DomPalette holds it no more; None where it holds none.
    The cute objects of the child handed out before are emptied: the one
    given here stands for it.

    Returns
    -------

    Optional[DomColorGroup]
      The child, or None.
    """
    from . import DomColorGroup
    #  Qt flips its note of the element, so taking one that is not there
    #  notes it as there, and 'write' then reads through no object.
    if not self.hasElementActive():
      return None
    address = self.uglySide.call('ritual_cute_dom_palette_takeElementActive')
    domEmpty(self, ('Active',), 'taken out by \'takeElementActive\'')
    if not address:
      return None
    return DomColorGroup._cuteOwning(address)

  @overload(DomColorGroup)
  def setElementActive(self, a: DomColorGroup) -> None:
    """
    Calls Qt's 'void DomPalette::setElementActive(DomColorGroup *a)': the
    child of the element is the DomColorGroup given, which this
    DomPalette owns from here on. The child it replaces is deleted, and
    its cute objects emptied.

    Parameters
    ----------

    a
      DomColorGroup: A DomColorGroup the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomPalette.
    """
    domCheck(self, a, 'setElementActive')
    domEmpty(self, ('Active',), 'replaced by \'setElementActive\'')
    self.uglySide.call(
        'ritual_cute_dom_palette_setElementActive',
        self._addressOf(a))
    domAdopt(self, a, 'Active')

  def hasElementActive(self) -> bool:
    """Calls Qt's 'bool DomPalette::hasElementActive() const'."""
    return self.uglySide.call('ritual_cute_dom_palette_hasElementActive')

  def clearElementActive(self) -> None:
    """
    Calls Qt's 'void DomPalette::clearElementActive()': deletes the child
    of the element, and empties its cute objects.
    """
    domEmpty(self, ('Active',), 'cleared by \'clearElementActive\'')
    self.uglySide.call('ritual_cute_dom_palette_clearElementActive')

  def elementInactive(self) -> Optional[DomColorGroup]:
    """
    Calls Qt's 'DomColorGroup * DomPalette::elementInactive() const': the
    child of the element, which lives inside this DomPalette; None where
    it holds none.

    Returns
    -------

    Optional[DomColorGroup]
      The child, or None.
    """
    from . import DomColorGroup
    address = self.uglySide.call('ritual_cute_dom_palette_elementInactive')
    return domChild(self, DomColorGroup, 'Inactive', address)

  def takeElementInactive(self) -> Optional[DomColorGroup]:
    """
    Calls Qt's 'DomColorGroup * DomPalette::takeElementInactive()': gives
    the child of the element back to the program, which owns it from here
    on, and this DomPalette holds it no more; None where it holds none.
    The cute objects of the child handed out before are emptied: the one
    given here stands for it.

    Returns
    -------

    Optional[DomColorGroup]
      The child, or None.
    """
    from . import DomColorGroup
    #  Qt flips its note of the element, so taking one that is not there
    #  notes it as there, and 'write' then reads through no object.
    if not self.hasElementInactive():
      return None
    address = self.uglySide.call(
        'ritual_cute_dom_palette_takeElementInactive')
    domEmpty(self, ('Inactive',), 'taken out by \'takeElementInactive\'')
    if not address:
      return None
    return DomColorGroup._cuteOwning(address)

  @overload(DomColorGroup)
  def setElementInactive(self, a: DomColorGroup) -> None:
    """
    Calls Qt's 'void DomPalette::setElementInactive(DomColorGroup *a)':
    the child of the element is the DomColorGroup given, which this
    DomPalette owns from here on. The child it replaces is deleted, and
    its cute objects emptied.

    Parameters
    ----------

    a
      DomColorGroup: A DomColorGroup the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomPalette.
    """
    domCheck(self, a, 'setElementInactive')
    domEmpty(self, ('Inactive',), 'replaced by \'setElementInactive\'')
    self.uglySide.call(
        'ritual_cute_dom_palette_setElementInactive',
        self._addressOf(a))
    domAdopt(self, a, 'Inactive')

  def hasElementInactive(self) -> bool:
    """Calls Qt's 'bool DomPalette::hasElementInactive() const'."""
    return self.uglySide.call('ritual_cute_dom_palette_hasElementInactive')

  def clearElementInactive(self) -> None:
    """
    Calls Qt's 'void DomPalette::clearElementInactive()': deletes the
    child of the element, and empties its cute objects.
    """
    domEmpty(self, ('Inactive',), 'cleared by \'clearElementInactive\'')
    self.uglySide.call('ritual_cute_dom_palette_clearElementInactive')

  def elementDisabled(self) -> Optional[DomColorGroup]:
    """
    Calls Qt's 'DomColorGroup * DomPalette::elementDisabled() const': the
    child of the element, which lives inside this DomPalette; None where
    it holds none.

    Returns
    -------

    Optional[DomColorGroup]
      The child, or None.
    """
    from . import DomColorGroup
    address = self.uglySide.call('ritual_cute_dom_palette_elementDisabled')
    return domChild(self, DomColorGroup, 'Disabled', address)

  def takeElementDisabled(self) -> Optional[DomColorGroup]:
    """
    Calls Qt's 'DomColorGroup * DomPalette::takeElementDisabled()': gives
    the child of the element back to the program, which owns it from here
    on, and this DomPalette holds it no more; None where it holds none.
    The cute objects of the child handed out before are emptied: the one
    given here stands for it.

    Returns
    -------

    Optional[DomColorGroup]
      The child, or None.
    """
    from . import DomColorGroup
    #  Qt flips its note of the element, so taking one that is not there
    #  notes it as there, and 'write' then reads through no object.
    if not self.hasElementDisabled():
      return None
    address = self.uglySide.call(
        'ritual_cute_dom_palette_takeElementDisabled')
    domEmpty(self, ('Disabled',), 'taken out by \'takeElementDisabled\'')
    if not address:
      return None
    return DomColorGroup._cuteOwning(address)

  @overload(DomColorGroup)
  def setElementDisabled(self, a: DomColorGroup) -> None:
    """
    Calls Qt's 'void DomPalette::setElementDisabled(DomColorGroup *a)':
    the child of the element is the DomColorGroup given, which this
    DomPalette owns from here on. The child it replaces is deleted, and
    its cute objects emptied.

    Parameters
    ----------

    a
      DomColorGroup: A DomColorGroup the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomPalette.
    """
    domCheck(self, a, 'setElementDisabled')
    domEmpty(self, ('Disabled',), 'replaced by \'setElementDisabled\'')
    self.uglySide.call(
        'ritual_cute_dom_palette_setElementDisabled',
        self._addressOf(a))
    domAdopt(self, a, 'Disabled')

  def hasElementDisabled(self) -> bool:
    """Calls Qt's 'bool DomPalette::hasElementDisabled() const'."""
    return self.uglySide.call('ritual_cute_dom_palette_hasElementDisabled')

  def clearElementDisabled(self) -> None:
    """
    Calls Qt's 'void DomPalette::clearElementDisabled()': deletes the
    child of the element, and empties its cute objects.
    """
    domEmpty(self, ('Disabled',), 'cleared by \'clearElementDisabled\'')
    self.uglySide.call('ritual_cute_dom_palette_clearElementDisabled')
