"""
DomSpacer binding of Qt Designer's ui4_p.h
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
  from . import DomProperty
else:
  #  The cute classes this file names in a signature; each is brought in
  #  by the program that uses it, and a signature naming it waits until
  #  then; see 'WAIT'.
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']
  DomProperty = WAIT['DomProperty']


class DomSpacer(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt Designer's DomSpacer, the element '<spacer>' of a
  '.ui' file as Qt reads it into memory: what Qt Designer, uic and
  QFormBuilder read a form from, and write one with. Qt declares it in its
  private header 'ui4_p.h', and hands its objects out: a class of a program
  built on QFormBuilder is handed them, and makes them. A program makes one
  as 'DomSpacer()', reads a '<spacer>' into it with 'read', and writes it
  with 'write'.

  Its children: an element that is an object of a Dom class is handed out
  as a cute object that lives inside this one and holds it alive;
  'DomSpacer' deletes it as it goes, as a setter of its element deletes the
  child it replaces, as 'clear...' and 'read' do, and its cute objects then
  raise RuntimeError, where C++ would read freed memory. A setter takes a
  child the program owns, and this one owns it from there on; 'take...'
  gives it back to the program.
  """

  __qt_class__ = 'DomSpacer'
  __delete_ritual__ = 'ritual_cute_dom_spacer_delete'

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'DomSpacer::DomSpacer()', which is
    called at the first use: a new DomSpacer holding nothing, which
    Python owns.
    """
    #  DomSpacer::DomSpacer()
    ritual = ('ritual_cute_dom_spacer_new')
    self._noteCreation(
        DomSpacer,
        lambda: Rituals.callFrom('QtDesigner', ritual))

  @overload(QXmlStreamReader)
  def read(self, reader: QXmlStreamReader) -> None:
    """
    Calls Qt's 'void DomSpacer::read(QXmlStreamReader &reader)': reads
    the element at the reader into this DomSpacer. Qt deletes the
    children it replaces, and their cute objects are emptied.

    Parameters
    ----------

    reader
      QXmlStreamReader: Passed on by its address; Qt reads from it.
    """
    self.uglySide.call('ritual_cute_dom_spacer_read', self._valueOf(reader))

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomSpacer::write(QXmlStreamWriter &writer, const
    QString &tagName = QString()) const': writes this DomSpacer as an
    element to the writer.

    Parameters
    ----------

    writer
      QXmlStreamWriter: Passed on by its address; Qt writes to it.
    tagName
      str: The name of the element; left out, or '', Qt's own.
    """
    self.uglySide.call(
        'ritual_cute_dom_spacer_write',
        self._valueOf(writer),
        tagName)

  def hasAttributeName(self) -> bool:
    """Calls Qt's 'bool DomSpacer::hasAttributeName() const'."""
    return self.uglySide.call('ritual_cute_dom_spacer_hasAttributeName')

  def attributeName(self) -> str:
    """Calls Qt's 'QString DomSpacer::attributeName() const'."""
    return self.uglySide.call('ritual_cute_dom_spacer_attributeName')

  @overload(str)
  def setAttributeName(self, a: str) -> None:
    """Calls Qt's 'void DomSpacer::setAttributeName(const QString &a)'."""
    self.uglySide.call('ritual_cute_dom_spacer_setAttributeName', a)

  def clearAttributeName(self) -> None:
    """Calls Qt's 'void DomSpacer::clearAttributeName()'."""
    self.uglySide.call('ritual_cute_dom_spacer_clearAttributeName')

  def elementProperty(self) -> List[DomProperty]:
    """
    Calls Qt's 'QList<DomProperty *> DomSpacer::elementProperty() const':
    the children of the element, in their order, which live inside this
    DomSpacer.

    Returns
    -------

    List[DomProperty]
      The children.
    """
    from . import DomProperty
    return domChildren(
        self,
        DomProperty,
        'Property',
        'ritual_cute_dom_spacer_elementProperty_count',
        'ritual_cute_dom_spacer_elementProperty_at')

  @overload(list)
  @overload(tuple)
  def setElementProperty(self, a: Sequence[DomProperty]) -> None:
    """
    Calls Qt's 'void DomSpacer::setElementProperty(const
    QList<DomProperty *> &a)': the children of the element are the
    DomProperty given, in their order, which this DomSpacer owns from
    here on. As in C++, those it held before are not deleted, and stay
    where they are.

    Parameters
    ----------

    a
      Sequence[DomProperty]: Each a DomProperty the program owns.

    Raises
    ------

    TypeError
      None or an object of another class in it.
    ValueError
      A child of a tree already, one holding this DomSpacer, or the
      same one twice.
    """
    from . import DomProperty
    items = domCheckList(self, a, DomProperty, 'setElementProperty')
    addresses = [self._addressOf(item, 'DomProperty') for item in items]
    array = (ctypes.c_void_p * len(addresses))(*addresses)
    self.uglySide.call(
        'ritual_cute_dom_spacer_setElementProperty',
        ctypes.addressof(array),
        len(addresses))
    for item in items:
      domAdopt(self, item, 'Property')
