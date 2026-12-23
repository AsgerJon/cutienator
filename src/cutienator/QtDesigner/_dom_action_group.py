"""
DomActionGroup binding of Qt Designer's ui4_p.h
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
  from . import DomAction
  from . import DomProperty
else:
  #  The cute classes this file names in a signature; each is brought in
  #  by the program that uses it, and a signature naming it waits until
  #  then; see 'WAIT'.
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']
  DomAction = WAIT['DomAction']
  DomProperty = WAIT['DomProperty']


class DomActionGroup(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt Designer's DomActionGroup, the element
  '<actiongroup>' of a '.ui' file as Qt reads it into memory: what Qt
  Designer, uic and QFormBuilder read a form from, and write one with. Qt
  declares it in its private header 'ui4_p.h', and hands its objects out: a
  class of a program built on QFormBuilder is handed them, and makes them.
  A program makes one as 'DomActionGroup()', reads a '<actiongroup>' into
  it with 'read', and writes it with 'write'.

  Its children: an element that is an object of a Dom class is handed out
  as a cute object that lives inside this one and holds it alive;
  'DomActionGroup' deletes it as it goes, as a setter of its element
  deletes the child it replaces, as 'clear...' and 'read' do, and its cute
  objects then raise RuntimeError, where C++ would read freed memory. A
  setter takes a child the program owns, and this one owns it from there
  on; 'take...' gives it back to the program.
  """

  __qt_class__ = 'DomActionGroup'
  __delete_ritual__ = 'ritual_cute_dom_action_group_delete'

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'DomActionGroup::DomActionGroup()',
    which is called at the first use: a new DomActionGroup holding
    nothing, which Python owns.
    """
    #  DomActionGroup::DomActionGroup()
    ritual = ('ritual_cute_dom_action_group_new')
    self._noteCreation(
        DomActionGroup,
        lambda: Rituals.callFrom('QtDesigner', ritual))

  @overload(QXmlStreamReader)
  def read(self, reader: QXmlStreamReader) -> None:
    """
    Calls Qt's 'void DomActionGroup::read(QXmlStreamReader &reader)':
    reads the element at the reader into this DomActionGroup. Qt deletes
    the children it replaces, and their cute objects are emptied.

    Parameters
    ----------

    reader
      QXmlStreamReader: Passed on by its address; Qt reads from it.
    """
    self.uglySide.call(
        'ritual_cute_dom_action_group_read',
        self._valueOf(reader))

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomActionGroup::write(QXmlStreamWriter &writer,
    const QString &tagName = QString()) const': writes this
    DomActionGroup as an element to the writer.

    Parameters
    ----------

    writer
      QXmlStreamWriter: Passed on by its address; Qt writes to it.
    tagName
      str: The name of the element; left out, or '', Qt's own.
    """
    self.uglySide.call(
        'ritual_cute_dom_action_group_write',
        self._valueOf(writer),
        tagName)

  def hasAttributeName(self) -> bool:
    """Calls Qt's 'bool DomActionGroup::hasAttributeName() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_action_group_hasAttributeName')

  def attributeName(self) -> str:
    """Calls Qt's 'QString DomActionGroup::attributeName() const'."""
    return self.uglySide.call('ritual_cute_dom_action_group_attributeName')

  @overload(str)
  def setAttributeName(self, a: str) -> None:
    """
    Calls Qt's 'void DomActionGroup::setAttributeName(const QString &a)'.
    """
    self.uglySide.call('ritual_cute_dom_action_group_setAttributeName', a)

  def clearAttributeName(self) -> None:
    """Calls Qt's 'void DomActionGroup::clearAttributeName()'."""
    self.uglySide.call('ritual_cute_dom_action_group_clearAttributeName')

  def elementAction(self) -> List[DomAction]:
    """
    Calls Qt's 'QList<DomAction *> DomActionGroup::elementAction()
    const': the children of the element, in their order, which live
    inside this DomActionGroup.

    Returns
    -------

    List[DomAction]
      The children.
    """
    from . import DomAction
    return domChildren(
        self,
        DomAction,
        'Action',
        'ritual_cute_dom_action_group_elementAction_count',
        'ritual_cute_dom_action_group_elementAction_at')

  @overload(list)
  @overload(tuple)
  def setElementAction(self, a: Sequence[DomAction]) -> None:
    """
    Calls Qt's 'void DomActionGroup::setElementAction(const
    QList<DomAction *> &a)': the children of the element are the
    DomAction given, in their order, which this DomActionGroup owns from
    here on. As in C++, those it held before are not deleted, and stay
    where they are.

    Parameters
    ----------

    a
      Sequence[DomAction]: Each a DomAction the program owns.

    Raises
    ------

    TypeError
      None or an object of another class in it.
    ValueError
      A child of a tree already, one holding this DomActionGroup, or
      the same one twice.
    """
    from . import DomAction
    items = domCheckList(self, a, DomAction, 'setElementAction')
    addresses = [self._addressOf(item, 'DomAction') for item in items]
    array = (ctypes.c_void_p * len(addresses))(*addresses)
    self.uglySide.call(
        'ritual_cute_dom_action_group_setElementAction',
        ctypes.addressof(array),
        len(addresses))
    for item in items:
      domAdopt(self, item, 'Action')

  def elementActionGroup(self) -> List[DomActionGroup]:
    """
    Calls Qt's 'QList<DomActionGroup *>
    DomActionGroup::elementActionGroup() const': the children of the
    element, in their order, which live inside this DomActionGroup.

    Returns
    -------

    List[DomActionGroup]
      The children.
    """
    from . import DomActionGroup
    return domChildren(
        self,
        DomActionGroup,
        'ActionGroup',
        'ritual_cute_dom_action_group_elementActionGroup_count',
        'ritual_cute_dom_action_group_elementActionGroup_at')

  @overload(list)
  @overload(tuple)
  def setElementActionGroup(self, a: Sequence[DomActionGroup]) -> None:
    """
    Calls Qt's 'void DomActionGroup::setElementActionGroup(const
    QList<DomActionGroup *> &a)': the children of the element are the
    DomActionGroup given, in their order, which this DomActionGroup owns
    from here on. As in C++, those it held before are not deleted, and
    stay where they are.

    Parameters
    ----------

    a
      Sequence[DomActionGroup]: Each a DomActionGroup the program owns.

    Raises
    ------

    TypeError
      None or an object of another class in it.
    ValueError
      A child of a tree already, one holding this DomActionGroup, or
      the same one twice.
    """
    from . import DomActionGroup
    items = domCheckList(self, a, DomActionGroup, 'setElementActionGroup')
    addresses = [self._addressOf(item, 'DomActionGroup') for item in items]
    array = (ctypes.c_void_p * len(addresses))(*addresses)
    self.uglySide.call(
        'ritual_cute_dom_action_group_setElementActionGroup',
        ctypes.addressof(array),
        len(addresses))
    for item in items:
      domAdopt(self, item, 'ActionGroup')

  def elementProperty(self) -> List[DomProperty]:
    """
    Calls Qt's 'QList<DomProperty *> DomActionGroup::elementProperty()
    const': the children of the element, in their order, which live
    inside this DomActionGroup.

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
        'ritual_cute_dom_action_group_elementProperty_count',
        'ritual_cute_dom_action_group_elementProperty_at')

  @overload(list)
  @overload(tuple)
  def setElementProperty(self, a: Sequence[DomProperty]) -> None:
    """
    Calls Qt's 'void DomActionGroup::setElementProperty(const
    QList<DomProperty *> &a)': the children of the element are the
    DomProperty given, in their order, which this DomActionGroup owns
    from here on. As in C++, those it held before are not deleted, and
    stay where they are.

    Parameters
    ----------

    a
      Sequence[DomProperty]: Each a DomProperty the program owns.

    Raises
    ------

    TypeError
      None or an object of another class in it.
    ValueError
      A child of a tree already, one holding this DomActionGroup, or
      the same one twice.
    """
    from . import DomProperty
    items = domCheckList(self, a, DomProperty, 'setElementProperty')
    addresses = [self._addressOf(item, 'DomProperty') for item in items]
    array = (ctypes.c_void_p * len(addresses))(*addresses)
    self.uglySide.call(
        'ritual_cute_dom_action_group_setElementProperty',
        ctypes.addressof(array),
        len(addresses))
    for item in items:
      domAdopt(self, item, 'Property')

  def elementAttribute(self) -> List[DomProperty]:
    """
    Calls Qt's 'QList<DomProperty *> DomActionGroup::elementAttribute()
    const': the children of the element, in their order, which live
    inside this DomActionGroup.

    Returns
    -------

    List[DomProperty]
      The children.
    """
    from . import DomProperty
    return domChildren(
        self,
        DomProperty,
        'Attribute',
        'ritual_cute_dom_action_group_elementAttribute_count',
        'ritual_cute_dom_action_group_elementAttribute_at')

  @overload(list)
  @overload(tuple)
  def setElementAttribute(self, a: Sequence[DomProperty]) -> None:
    """
    Calls Qt's 'void DomActionGroup::setElementAttribute(const
    QList<DomProperty *> &a)': the children of the element are the
    DomProperty given, in their order, which this DomActionGroup owns
    from here on. As in C++, those it held before are not deleted, and
    stay where they are.

    Parameters
    ----------

    a
      Sequence[DomProperty]: Each a DomProperty the program owns.

    Raises
    ------

    TypeError
      None or an object of another class in it.
    ValueError
      A child of a tree already, one holding this DomActionGroup, or
      the same one twice.
    """
    from . import DomProperty
    items = domCheckList(self, a, DomProperty, 'setElementAttribute')
    addresses = [self._addressOf(item, 'DomProperty') for item in items]
    array = (ctypes.c_void_p * len(addresses))(*addresses)
    self.uglySide.call(
        'ritual_cute_dom_action_group_setElementAttribute',
        ctypes.addressof(array),
        len(addresses))
    for item in items:
      domAdopt(self, item, 'Attribute')
