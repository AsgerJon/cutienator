"""
DomColorRole binding of Qt Designer's ui4_p.h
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
  from . import DomBrush
else:
  #  The cute classes this file names in a signature; each is brought in
  #  by the program that uses it, and a signature naming it waits until
  #  then; see 'WAIT'.
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']
  DomBrush = WAIT['DomBrush']


class DomColorRole(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt Designer's DomColorRole, the element '<colorrole>' of
  a '.ui' file as Qt reads it into memory: what Qt Designer, uic and
  QFormBuilder read a form from, and write one with. Qt declares it in its
  private header 'ui4_p.h', and hands its objects out: a class of a program
  built on QFormBuilder is handed them, and makes them. A program makes one
  as 'DomColorRole()', reads a '<colorrole>' into it with 'read', and
  writes it with 'write'.

  Its children: an element that is an object of a Dom class is handed out
  as a cute object that lives inside this one and holds it alive;
  'DomColorRole' deletes it as it goes, as a setter of its element deletes
  the child it replaces, as 'clear...' and 'read' do, and its cute objects
  then raise RuntimeError, where C++ would read freed memory. A setter
  takes a child the program owns, and this one owns it from there on;
  'take...' gives it back to the program.
  """

  __qt_class__ = 'DomColorRole'
  __delete_ritual__ = 'ritual_cute_dom_color_role_delete'

  #  The elements whose child Qt holds by its address, and deletes as it
  #  replaces it.
  __dom_elements__ = ('Brush',)

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'DomColorRole::DomColorRole()', which
    is called at the first use: a new DomColorRole holding nothing, which
    Python owns.
    """
    #  DomColorRole::DomColorRole()
    ritual = ('ritual_cute_dom_color_role_new')
    self._noteCreation(
        DomColorRole,
        lambda: Rituals.callFrom('QtDesigner', ritual))

  @overload(QXmlStreamReader)
  def read(self, reader: QXmlStreamReader) -> None:
    """
    Calls Qt's 'void DomColorRole::read(QXmlStreamReader &reader)': reads
    the element at the reader into this DomColorRole. Qt deletes the
    children it replaces, and their cute objects are emptied.

    Parameters
    ----------

    reader
      QXmlStreamReader: Passed on by its address; Qt reads from it.
    """
    domEmpty(self, self.__dom_elements__, 'read anew')
    self.uglySide.call(
        'ritual_cute_dom_color_role_read',
        self._valueOf(reader))

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomColorRole::write(QXmlStreamWriter &writer, const
    QString &tagName = QString()) const': writes this DomColorRole as an
    element to the writer.

    Parameters
    ----------

    writer
      QXmlStreamWriter: Passed on by its address; Qt writes to it.
    tagName
      str: The name of the element; left out, or '', Qt's own.
    """
    self.uglySide.call(
        'ritual_cute_dom_color_role_write',
        self._valueOf(writer),
        tagName)

  def hasAttributeRole(self) -> bool:
    """Calls Qt's 'bool DomColorRole::hasAttributeRole() const'."""
    return self.uglySide.call('ritual_cute_dom_color_role_hasAttributeRole')

  def attributeRole(self) -> str:
    """Calls Qt's 'QString DomColorRole::attributeRole() const'."""
    return self.uglySide.call('ritual_cute_dom_color_role_attributeRole')

  @overload(str)
  def setAttributeRole(self, a: str) -> None:
    """Calls Qt's 'void DomColorRole::setAttributeRole(const QString &a)'."""
    self.uglySide.call('ritual_cute_dom_color_role_setAttributeRole', a)

  def clearAttributeRole(self) -> None:
    """Calls Qt's 'void DomColorRole::clearAttributeRole()'."""
    self.uglySide.call('ritual_cute_dom_color_role_clearAttributeRole')

  def elementBrush(self) -> Optional[DomBrush]:
    """
    Calls Qt's 'DomBrush * DomColorRole::elementBrush() const': the child
    of the element, which lives inside this DomColorRole; None where it
    holds none.

    Returns
    -------

    Optional[DomBrush]
      The child, or None.
    """
    from . import DomBrush
    address = self.uglySide.call('ritual_cute_dom_color_role_elementBrush')
    return domChild(self, DomBrush, 'Brush', address)

  def takeElementBrush(self) -> Optional[DomBrush]:
    """
    Calls Qt's 'DomBrush * DomColorRole::takeElementBrush()': gives the
    child of the element back to the program, which owns it from here on,
    and this DomColorRole holds it no more; None where it holds none. The
    cute objects of the child handed out before are emptied: the one
    given here stands for it.

    Returns
    -------

    Optional[DomBrush]
      The child, or None.
    """
    from . import DomBrush
    #  Qt flips its note of the element, so taking one that is not there
    #  notes it as there, and 'write' then reads through no object.
    if not self.hasElementBrush():
      return None
    address = self.uglySide.call(
        'ritual_cute_dom_color_role_takeElementBrush')
    domEmpty(self, ('Brush',), 'taken out by \'takeElementBrush\'')
    if not address:
      return None
    return DomBrush._cuteOwning(address)

  @overload(DomBrush)
  def setElementBrush(self, a: DomBrush) -> None:
    """
    Calls Qt's 'void DomColorRole::setElementBrush(DomBrush *a)': the
    child of the element is the DomBrush given, which this DomColorRole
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
      A child of a tree already, or one holding this DomColorRole.
    """
    domCheck(self, a, 'setElementBrush')
    domEmpty(self, ('Brush',), 'replaced by \'setElementBrush\'')
    self.uglySide.call(
        'ritual_cute_dom_color_role_setElementBrush',
        self._addressOf(a))
    domAdopt(self, a, 'Brush')

  def hasElementBrush(self) -> bool:
    """Calls Qt's 'bool DomColorRole::hasElementBrush() const'."""
    return self.uglySide.call('ritual_cute_dom_color_role_hasElementBrush')

  def clearElementBrush(self) -> None:
    """
    Calls Qt's 'void DomColorRole::clearElementBrush()': deletes the
    child of the element, and empties its cute objects.
    """
    domEmpty(self, ('Brush',), 'cleared by \'clearElementBrush\'')
    self.uglySide.call('ritual_cute_dom_color_role_clearElementBrush')
