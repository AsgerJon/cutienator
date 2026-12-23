"""
DomColorGroup binding of Qt Designer's ui4_p.h
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
#  (his word "script") from Qt Designer's private header 'ui4_p.h',
#  Qt 6.12.0, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ._dom_children import (
    domCheck,
    domAdopt,
    domEmpty,
    domChild,
    domChildren,
    domCheckList)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List, Optional, Sequence, Union

  from ..QtCore import QXmlStreamReader, QXmlStreamWriter
  from . import DomColor
  from . import DomColorRole
else:
  #  The cute classes this file names in a signature; each is brought in
  #  by the program that uses it, and a signature naming it waits until
  #  then; see 'WAIT'.
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']
  DomColor = WAIT['DomColor']
  DomColorRole = WAIT['DomColorRole']


class DomColorGroup(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt Designer's DomColorGroup, the element '<colorgroup>'
  of a '.ui' file as Qt reads it into memory: what Qt Designer, uic and
  QFormBuilder read a form from, and write one with. Qt declares it in its
  private header 'ui4_p.h', and hands its objects out: a class of a program
  built on QFormBuilder is handed them, and makes them. A program makes one
  as 'DomColorGroup()', reads a '<colorgroup>' into it with 'read', and
  writes it with 'write'.

  Its children: an element that is an object of a Dom class is handed out
  as a cute object that lives inside this one and holds it alive;
  'DomColorGroup' deletes it as it goes, as a setter of its element deletes
  the child it replaces, as 'clear...' and 'read' do, and its cute objects
  then raise RuntimeError, where C++ would read freed memory. A setter
  takes a child the program owns, and this one owns it from there on;
  'take...' gives it back to the program.
  """

  __qt_class__ = 'DomColorGroup'
  __delete_ritual__ = 'ritual_cute_dom_color_group_delete'

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'DomColorGroup::DomColorGroup()',
    which is called at the first use: a new DomColorGroup holding
    nothing, which Python owns.
    """
    #  DomColorGroup::DomColorGroup()
    ritual = ('ritual_cute_dom_color_group_new')
    self._noteCreation(
        DomColorGroup,
        lambda: Rituals.callFrom('QtDesigner', ritual))

  @overload(QXmlStreamReader)
  def read(self, reader: QXmlStreamReader) -> None:
    """
    Calls Qt's 'void DomColorGroup::read(QXmlStreamReader &reader)':
    reads the element at the reader into this DomColorGroup. Qt deletes
    the children it replaces, and their cute objects are emptied.

    Parameters
    ----------

    reader
      QXmlStreamReader: Passed on by its address; Qt reads from it.
    """
    self.uglySide.call(
        'ritual_cute_dom_color_group_read',
        self._valueOf(reader))

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomColorGroup::write(QXmlStreamWriter &writer, const
    QString &tagName = QString()) const': writes this DomColorGroup as an
    element to the writer.

    Parameters
    ----------

    writer
      QXmlStreamWriter: Passed on by its address; Qt writes to it.
    tagName
      str: The name of the element; left out, or '', Qt's own.
    """
    self.uglySide.call(
        'ritual_cute_dom_color_group_write',
        self._valueOf(writer),
        tagName)

  def elementColorRole(self) -> List[DomColorRole]:
    """
    Calls Qt's 'QList<DomColorRole *> DomColorGroup::elementColorRole()
    const': the children of the element, in their order, which live
    inside this DomColorGroup.

    Returns
    -------

    List[DomColorRole]
      The children.
    """
    from . import DomColorRole
    return domChildren(
        self,
        DomColorRole,
        'ColorRole',
        'ritual_cute_dom_color_group_elementColorRole_count',
        'ritual_cute_dom_color_group_elementColorRole_at')

  @overload(list)
  @overload(tuple)
  def setElementColorRole(self, a: Sequence[DomColorRole]) -> None:
    """
    Calls Qt's 'void DomColorGroup::setElementColorRole(const
    QList<DomColorRole *> &a)': the children of the element are the
    DomColorRole given, in their order, which this DomColorGroup owns
    from here on. As in C++, those it held before are not deleted, and
    stay where they are.

    Parameters
    ----------

    a
      Sequence[DomColorRole]: Each a DomColorRole the program owns.

    Raises
    ------

    TypeError
      None or an object of another class in it.
    ValueError
      A child of a tree already, one holding this DomColorGroup, or the
      same one twice.
    """
    from . import DomColorRole
    items = domCheckList(self, a, DomColorRole, 'setElementColorRole')
    addresses = [self._addressOf(item, 'DomColorRole') for item in items]
    array = (ctypes.c_void_p * len(addresses))(*addresses)
    self.uglySide.call(
        'ritual_cute_dom_color_group_setElementColorRole',
        ctypes.addressof(array),
        len(addresses))
    for item in items:
      domAdopt(self, item, 'ColorRole')

  def elementColor(self) -> List[DomColor]:
    """
    Calls Qt's 'QList<DomColor *> DomColorGroup::elementColor() const':
    the children of the element, in their order, which live inside this
    DomColorGroup.

    Returns
    -------

    List[DomColor]
      The children.
    """
    from . import DomColor
    return domChildren(
        self,
        DomColor,
        'Color',
        'ritual_cute_dom_color_group_elementColor_count',
        'ritual_cute_dom_color_group_elementColor_at')

  @overload(list)
  @overload(tuple)
  def setElementColor(self, a: Sequence[DomColor]) -> None:
    """
    Calls Qt's 'void DomColorGroup::setElementColor(const QList<DomColor
    *> &a)': the children of the element are the DomColor given, in their
    order, which this DomColorGroup owns from here on. As in C++, those
    it held before are not deleted, and stay where they are.

    Parameters
    ----------

    a
      Sequence[DomColor]: Each a DomColor the program owns.

    Raises
    ------

    TypeError
      None or an object of another class in it.
    ValueError
      A child of a tree already, one holding this DomColorGroup, or the
      same one twice.
    """
    from . import DomColor
    items = domCheckList(self, a, DomColor, 'setElementColor')
    addresses = [self._addressOf(item, 'DomColor') for item in items]
    array = (ctypes.c_void_p * len(addresses))(*addresses)
    self.uglySide.call(
        'ritual_cute_dom_color_group_setElementColor',
        ctypes.addressof(array),
        len(addresses))
    for item in items:
      domAdopt(self, item, 'Color')
