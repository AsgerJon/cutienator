"""
DomButtonGroups binding of Qt Designer's ui4_p.h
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
  from . import DomButtonGroup
else:
  #  The cute classes this file names in a signature; each is brought in
  #  by the program that uses it, and a signature naming it waits until
  #  then; see 'WAIT'.
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']
  DomButtonGroup = WAIT['DomButtonGroup']


class DomButtonGroups(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt Designer's DomButtonGroups, the element
  '<buttongroups>' of a '.ui' file as Qt reads it into memory: what Qt
  Designer, uic and QFormBuilder read a form from, and write one with. Qt
  declares it in its private header 'ui4_p.h', and hands its objects out: a
  class of a program built on QFormBuilder is handed them, and makes them.
  A program makes one as 'DomButtonGroups()', reads a '<buttongroups>' into
  it with 'read', and writes it with 'write'.

  Its children: an element that is an object of a Dom class is handed out
  as a cute object that lives inside this one and holds it alive;
  'DomButtonGroups' deletes it as it goes, as a setter of its element
  deletes the child it replaces, as 'clear...' and 'read' do, and its cute
  objects then raise RuntimeError, where C++ would read freed memory. A
  setter takes a child the program owns, and this one owns it from there
  on; 'take...' gives it back to the program.
  """

  __qt_class__ = 'DomButtonGroups'
  __delete_ritual__ = 'ritual_cute_dom_button_groups_delete'

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'DomButtonGroups::DomButtonGroups()',
    which is called at the first use: a new DomButtonGroups holding
    nothing, which Python owns.
    """
    #  DomButtonGroups::DomButtonGroups()
    ritual = ('ritual_cute_dom_button_groups_new')
    self._noteCreation(
        DomButtonGroups,
        lambda: Rituals.callFrom('QtDesigner', ritual))

  @overload(QXmlStreamReader)
  def read(self, reader: QXmlStreamReader) -> None:
    """
    Calls Qt's 'void DomButtonGroups::read(QXmlStreamReader &reader)':
    reads the element at the reader into this DomButtonGroups. Qt deletes
    the children it replaces, and their cute objects are emptied.

    Parameters
    ----------

    reader
      QXmlStreamReader: Passed on by its address; Qt reads from it.
    """
    self.uglySide.call(
        'ritual_cute_dom_button_groups_read',
        self._valueOf(reader))

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomButtonGroups::write(QXmlStreamWriter &writer,
    const QString &tagName = QString()) const': writes this
    DomButtonGroups as an element to the writer.

    Parameters
    ----------

    writer
      QXmlStreamWriter: Passed on by its address; Qt writes to it.
    tagName
      str: The name of the element; left out, or '', Qt's own.
    """
    self.uglySide.call(
        'ritual_cute_dom_button_groups_write',
        self._valueOf(writer),
        tagName)

  def elementButtonGroup(self) -> List[DomButtonGroup]:
    """
    Calls Qt's 'QList<DomButtonGroup *>
    DomButtonGroups::elementButtonGroup() const': the children of the
    element, in their order, which live inside this DomButtonGroups.

    Returns
    -------

    List[DomButtonGroup]
      The children.
    """
    from . import DomButtonGroup
    return domChildren(
        self,
        DomButtonGroup,
        'ButtonGroup',
        'ritual_cute_dom_button_groups_elementButtonGroup_count',
        'ritual_cute_dom_button_groups_elementButtonGroup_at')

  @overload(list)
  @overload(tuple)
  def setElementButtonGroup(self, a: Sequence[DomButtonGroup]) -> None:
    """
    Calls Qt's 'void DomButtonGroups::setElementButtonGroup(const
    QList<DomButtonGroup *> &a)': the children of the element are the
    DomButtonGroup given, in their order, which this DomButtonGroups owns
    from here on. As in C++, those it held before are not deleted, and
    stay where they are.

    Parameters
    ----------

    a
      Sequence[DomButtonGroup]: Each a DomButtonGroup the program owns.

    Raises
    ------

    TypeError
      None or an object of another class in it.
    ValueError
      A child of a tree already, one holding this DomButtonGroups, or
      the same one twice.
    """
    from . import DomButtonGroup
    items = domCheckList(self, a, DomButtonGroup, 'setElementButtonGroup')
    addresses = [self._addressOf(item, 'DomButtonGroup') for item in items]
    array = (ctypes.c_void_p * len(addresses))(*addresses)
    self.uglySide.call(
        'ritual_cute_dom_button_groups_setElementButtonGroup',
        ctypes.addressof(array),
        len(addresses))
    for item in items:
      domAdopt(self, item, 'ButtonGroup')
