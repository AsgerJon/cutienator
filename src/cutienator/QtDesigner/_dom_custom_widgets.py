"""
DomCustomWidgets binding of Qt Designer's ui4_p.h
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
  from . import DomCustomWidget
else:
  #  The cute classes this file names in a signature; each is brought in
  #  by the program that uses it, and a signature naming it waits until
  #  then; see 'WAIT'.
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']
  DomCustomWidget = WAIT['DomCustomWidget']


class DomCustomWidgets(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt Designer's DomCustomWidgets, the element
  '<customwidgets>' of a '.ui' file as Qt reads it into memory: what Qt
  Designer, uic and QFormBuilder read a form from, and write one with. Qt
  declares it in its private header 'ui4_p.h', and hands its objects out: a
  class of a program built on QFormBuilder is handed them, and makes them.
  A program makes one as 'DomCustomWidgets()', reads a '<customwidgets>'
  into it with 'read', and writes it with 'write'.

  Its children: an element that is an object of a Dom class is handed out
  as a cute object that lives inside this one and holds it alive;
  'DomCustomWidgets' deletes it as it goes, as a setter of its element
  deletes the child it replaces, as 'clear...' and 'read' do, and its cute
  objects then raise RuntimeError, where C++ would read freed memory. A
  setter takes a child the program owns, and this one owns it from there
  on; 'take...' gives it back to the program.
  """

  __qt_class__ = 'DomCustomWidgets'
  __delete_ritual__ = 'ritual_cute_dom_custom_widgets_delete'

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'DomCustomWidgets::DomCustomWidgets()', which is called at the first
    use: a new DomCustomWidgets holding nothing, which Python owns.
    """
    #  DomCustomWidgets::DomCustomWidgets()
    ritual = ('ritual_cute_dom_custom_widgets_new')
    self._noteCreation(
        DomCustomWidgets,
        lambda: Rituals.callFrom('QtDesigner', ritual))

  @overload(QXmlStreamReader)
  def read(self, reader: QXmlStreamReader) -> None:
    """
    Calls Qt's 'void DomCustomWidgets::read(QXmlStreamReader &reader)':
    reads the element at the reader into this DomCustomWidgets. Qt
    deletes the children it replaces, and their cute objects are emptied.

    Parameters
    ----------

    reader
      QXmlStreamReader: Passed on by its address; Qt reads from it.
    """
    self.uglySide.call(
        'ritual_cute_dom_custom_widgets_read',
        self._valueOf(reader))

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomCustomWidgets::write(QXmlStreamWriter &writer,
    const QString &tagName = QString()) const': writes this
    DomCustomWidgets as an element to the writer.

    Parameters
    ----------

    writer
      QXmlStreamWriter: Passed on by its address; Qt writes to it.
    tagName
      str: The name of the element; left out, or '', Qt's own.
    """
    self.uglySide.call(
        'ritual_cute_dom_custom_widgets_write',
        self._valueOf(writer),
        tagName)

  def elementCustomWidget(self) -> List[DomCustomWidget]:
    """
    Calls Qt's 'QList<DomCustomWidget *>
    DomCustomWidgets::elementCustomWidget() const': the children of the
    element, in their order, which live inside this DomCustomWidgets.

    Returns
    -------

    List[DomCustomWidget]
      The children.
    """
    from . import DomCustomWidget
    return domChildren(
        self,
        DomCustomWidget,
        'CustomWidget',
        'ritual_cute_dom_custom_widgets_elementCustomWidget_count',
        'ritual_cute_dom_custom_widgets_elementCustomWidget_at')

  @overload(list)
  @overload(tuple)
  def setElementCustomWidget(self, a: Sequence[DomCustomWidget]) -> None:
    """
    Calls Qt's 'void DomCustomWidgets::setElementCustomWidget(const
    QList<DomCustomWidget *> &a)': the children of the element are the
    DomCustomWidget given, in their order, which this DomCustomWidgets
    owns from here on. As in C++, those it held before are not deleted,
    and stay where they are.

    Parameters
    ----------

    a
      Sequence[DomCustomWidget]: Each a DomCustomWidget the program
      owns.

    Raises
    ------

    TypeError
      None or an object of another class in it.
    ValueError
      A child of a tree already, one holding this DomCustomWidgets, or
      the same one twice.
    """
    from . import DomCustomWidget
    items = domCheckList(self, a, DomCustomWidget, 'setElementCustomWidget')
    addresses = [self._addressOf(item, 'DomCustomWidget') for item in items]
    array = (ctypes.c_void_p * len(addresses))(*addresses)
    self.uglySide.call(
        'ritual_cute_dom_custom_widgets_setElementCustomWidget',
        ctypes.addressof(array),
        len(addresses))
    for item in items:
      domAdopt(self, item, 'CustomWidget')
