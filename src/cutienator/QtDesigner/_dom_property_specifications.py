"""
DomPropertySpecifications binding of Qt Designer's ui4_p.h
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
  from . import DomPropertyToolTip
  from . import DomStringPropertySpecification
else:
  #  The cute classes this file names in a signature; each is brought in
  #  by the program that uses it, and a signature naming it waits until
  #  then; see 'WAIT'.
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']
  DomPropertyToolTip = WAIT['DomPropertyToolTip']
  DomStringPropertySpecification = WAIT['DomStringPropertySpecification']


class DomPropertySpecifications(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt Designer's DomPropertySpecifications, the element
  '<propertyspecifications>' of a '.ui' file as Qt reads it into memory:
  what Qt Designer, uic and QFormBuilder read a form from, and write one
  with. Qt declares it in its private header 'ui4_p.h', and hands its
  objects out: a class of a program built on QFormBuilder is handed them,
  and makes them. A program makes one as 'DomPropertySpecifications()',
  reads a '<propertyspecifications>' into it with 'read', and writes it
  with 'write'.

  Its children: an element that is an object of a Dom class is handed out
  as a cute object that lives inside this one and holds it alive;
  'DomPropertySpecifications' deletes it as it goes, as a setter of its
  element deletes the child it replaces, as 'clear...' and 'read' do, and
  its cute objects then raise RuntimeError, where C++ would read freed
  memory. A setter takes a child the program owns, and this one owns it
  from there on; 'take...' gives it back to the program.
  """

  __qt_class__ = 'DomPropertySpecifications'
  __delete_ritual__ = 'ritual_cute_dom_property_specifications_delete'

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'DomPropertySpecifications::DomPropertySpecifications()', which is
    called at the first use: a new DomPropertySpecifications holding
    nothing, which Python owns.
    """
    #  DomPropertySpecifications::DomPropertySpecifications()
    ritual = ('ritual_cute_dom_property_specifications_new')
    self._noteCreation(
        DomPropertySpecifications,
        lambda: Rituals.callFrom('QtDesigner', ritual))

  @overload(QXmlStreamReader)
  def read(self, reader: QXmlStreamReader) -> None:
    """
    Calls Qt's 'void DomPropertySpecifications::read(QXmlStreamReader
    &reader)': reads the element at the reader into this
    DomPropertySpecifications. Qt deletes the children it replaces, and
    their cute objects are emptied.

    Parameters
    ----------

    reader
      QXmlStreamReader: Passed on by its address; Qt reads from it.
    """
    self.uglySide.call(
        'ritual_cute_dom_property_specifications_read',
        self._valueOf(reader))

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomPropertySpecifications::write(QXmlStreamWriter
    &writer, const QString &tagName = QString()) const': writes this
    DomPropertySpecifications as an element to the writer.

    Parameters
    ----------

    writer
      QXmlStreamWriter: Passed on by its address; Qt writes to it.
    tagName
      str: The name of the element; left out, or '', Qt's own.
    """
    self.uglySide.call(
        'ritual_cute_dom_property_specifications_write',
        self._valueOf(writer),
        tagName)

  def elementTooltip(self) -> List[DomPropertyToolTip]:
    """
    Calls Qt's 'QList<DomPropertyToolTip *>
    DomPropertySpecifications::elementTooltip() const': the children of
    the element, in their order, which live inside this
    DomPropertySpecifications.

    Returns
    -------

    List[DomPropertyToolTip]
      The children.
    """
    from . import DomPropertyToolTip
    return domChildren(
        self,
        DomPropertyToolTip,
        'Tooltip',
        'ritual_cute_dom_property_specifications_elementTooltip_count',
        'ritual_cute_dom_property_specifications_elementTooltip_at')

  @overload(list)
  @overload(tuple)
  def setElementTooltip(self, a: Sequence[DomPropertyToolTip]) -> None:
    """
    Calls Qt's 'void DomPropertySpecifications::setElementTooltip(const
    QList<DomPropertyToolTip *> &a)': the children of the element are the
    DomPropertyToolTip given, in their order, which this
    DomPropertySpecifications owns from here on. As in C++, those it held
    before are not deleted, and stay where they are.

    Parameters
    ----------

    a
      Sequence[DomPropertyToolTip]: Each a DomPropertyToolTip the
      program owns.

    Raises
    ------

    TypeError
      None or an object of another class in it.
    ValueError
      A child of a tree already, one holding this
      DomPropertySpecifications, or the same one twice.
    """
    from . import DomPropertyToolTip
    items = domCheckList(self, a, DomPropertyToolTip, 'setElementTooltip')
    addresses = [
        self._addressOf(item, 'DomPropertyToolTip') for item in items]
    array = (ctypes.c_void_p * len(addresses))(*addresses)
    self.uglySide.call(
        'ritual_cute_dom_property_specifications_setElementTooltip',
        ctypes.addressof(array),
        len(addresses))
    for item in items:
      domAdopt(self, item, 'Tooltip')

  def elementStringpropertyspecification(
      self) -> List[DomStringPropertySpecification]:
    """
    Calls Qt's 'QList<DomStringPropertySpecification *>
    DomPropertySpecifications::elementStringpropertyspecification()
    const': the children of the element, in their order, which live
    inside this DomPropertySpecifications.

    Returns
    -------

    List[DomStringPropertySpecification]
      The children.
    """
    from . import DomStringPropertySpecification
    return domChildren(
        self,
        DomStringPropertySpecification,
        'Stringpropertyspecification',
        'ritual_cute_dom_property_specifications_'
        'elementStringpropertyspecification_count',
        'ritual_cute_dom_property_specifications_'
        'elementStringpropertyspecification_at')

  @overload(list)
  @overload(tuple)
  def setElementStringpropertyspecification(
      self,
      a: Sequence[DomStringPropertySpecification]) -> None:
    """
    Calls Qt's 'void DomPropertySpecifications::setElementStringpropertys
    pecification(const QList<DomStringPropertySpecification *> &a)': the
    children of the element are the DomStringPropertySpecification given,
    in their order, which this DomPropertySpecifications owns from here
    on. As in C++, those it held before are not deleted, and stay where
    they are.

    Parameters
    ----------

    a
      Sequence[DomStringPropertySpecification]: Each a
      DomStringPropertySpecification the program owns.

    Raises
    ------

    TypeError
      None or an object of another class in it.
    ValueError
      A child of a tree already, one holding this
      DomPropertySpecifications, or the same one twice.
    """
    from . import DomStringPropertySpecification
    items = domCheckList(
        self,
        a,
        DomStringPropertySpecification,
        'setElementStringpropertyspecification')
    addresses = [
        self._addressOf(item, 'DomStringPropertySpecification')
        for item in items]
    array = (ctypes.c_void_p * len(addresses))(*addresses)
    self.uglySide.call(
        'ritual_cute_dom_property_specifications_'
        'setElementStringpropertyspecification',
        ctypes.addressof(array),
        len(addresses))
    for item in items:
      domAdopt(self, item, 'Stringpropertyspecification')
