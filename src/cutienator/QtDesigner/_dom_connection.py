"""
DomConnection binding of Qt Designer's ui4_p.h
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
  from . import DomConnectionHints
else:
  #  The cute classes this file names in a signature; each is brought in
  #  by the program that uses it, and a signature naming it waits until
  #  then; see 'WAIT'.
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']
  DomConnectionHints = WAIT['DomConnectionHints']


class DomConnection(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt Designer's DomConnection, the element '<connection>'
  of a '.ui' file as Qt reads it into memory: what Qt Designer, uic and
  QFormBuilder read a form from, and write one with. Qt declares it in its
  private header 'ui4_p.h', and hands its objects out: a class of a program
  built on QFormBuilder is handed them, and makes them. A program makes one
  as 'DomConnection()', reads a '<connection>' into it with 'read', and
  writes it with 'write'.

  Its children: an element that is an object of a Dom class is handed out
  as a cute object that lives inside this one and holds it alive;
  'DomConnection' deletes it as it goes, as a setter of its element deletes
  the child it replaces, as 'clear...' and 'read' do, and its cute objects
  then raise RuntimeError, where C++ would read freed memory. A setter
  takes a child the program owns, and this one owns it from there on;
  'take...' gives it back to the program.
  """

  __qt_class__ = 'DomConnection'
  __delete_ritual__ = 'ritual_cute_dom_connection_delete'

  #  The elements whose child Qt holds by its address, and deletes as it
  #  replaces it.
  __dom_elements__ = ('Hints',)

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'DomConnection::DomConnection()',
    which is called at the first use: a new DomConnection holding
    nothing, which Python owns.
    """
    #  DomConnection::DomConnection()
    ritual = ('ritual_cute_dom_connection_new')
    self._noteCreation(
        DomConnection,
        lambda: Rituals.callFrom('QtDesigner', ritual))

  @overload(QXmlStreamReader)
  def read(self, reader: QXmlStreamReader) -> None:
    """
    Calls Qt's 'void DomConnection::read(QXmlStreamReader &reader)':
    reads the element at the reader into this DomConnection. Qt deletes
    the children it replaces, and their cute objects are emptied.

    Parameters
    ----------

    reader
      QXmlStreamReader: Passed on by its address; Qt reads from it.
    """
    domEmpty(self, self.__dom_elements__, 'read anew')
    self.uglySide.call(
        'ritual_cute_dom_connection_read',
        self._valueOf(reader))

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomConnection::write(QXmlStreamWriter &writer, const
    QString &tagName = QString()) const': writes this DomConnection as an
    element to the writer.

    Parameters
    ----------

    writer
      QXmlStreamWriter: Passed on by its address; Qt writes to it.
    tagName
      str: The name of the element; left out, or '', Qt's own.
    """
    self.uglySide.call(
        'ritual_cute_dom_connection_write',
        self._valueOf(writer),
        tagName)

  def elementSender(self) -> str:
    """Calls Qt's 'QString DomConnection::elementSender() const'."""
    return self.uglySide.call('ritual_cute_dom_connection_elementSender')

  @overload(str)
  def setElementSender(self, a: str) -> None:
    """
    Calls Qt's 'void DomConnection::setElementSender(const QString &a)'.
    """
    self.uglySide.call('ritual_cute_dom_connection_setElementSender', a)

  def hasElementSender(self) -> bool:
    """Calls Qt's 'bool DomConnection::hasElementSender() const'."""
    return self.uglySide.call('ritual_cute_dom_connection_hasElementSender')

  def clearElementSender(self) -> None:
    """Calls Qt's 'void DomConnection::clearElementSender()'."""
    self.uglySide.call('ritual_cute_dom_connection_clearElementSender')

  def elementSignal(self) -> str:
    """Calls Qt's 'QString DomConnection::elementSignal() const'."""
    return self.uglySide.call('ritual_cute_dom_connection_elementSignal')

  @overload(str)
  def setElementSignal(self, a: str) -> None:
    """
    Calls Qt's 'void DomConnection::setElementSignal(const QString &a)'.
    """
    self.uglySide.call('ritual_cute_dom_connection_setElementSignal', a)

  def hasElementSignal(self) -> bool:
    """Calls Qt's 'bool DomConnection::hasElementSignal() const'."""
    return self.uglySide.call('ritual_cute_dom_connection_hasElementSignal')

  def clearElementSignal(self) -> None:
    """Calls Qt's 'void DomConnection::clearElementSignal()'."""
    self.uglySide.call('ritual_cute_dom_connection_clearElementSignal')

  def elementReceiver(self) -> str:
    """Calls Qt's 'QString DomConnection::elementReceiver() const'."""
    return self.uglySide.call('ritual_cute_dom_connection_elementReceiver')

  @overload(str)
  def setElementReceiver(self, a: str) -> None:
    """
    Calls Qt's 'void DomConnection::setElementReceiver(const QString
    &a)'.
    """
    self.uglySide.call('ritual_cute_dom_connection_setElementReceiver', a)

  def hasElementReceiver(self) -> bool:
    """Calls Qt's 'bool DomConnection::hasElementReceiver() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_connection_hasElementReceiver')

  def clearElementReceiver(self) -> None:
    """Calls Qt's 'void DomConnection::clearElementReceiver()'."""
    self.uglySide.call('ritual_cute_dom_connection_clearElementReceiver')

  def elementSlot(self) -> str:
    """Calls Qt's 'QString DomConnection::elementSlot() const'."""
    return self.uglySide.call('ritual_cute_dom_connection_elementSlot')

  @overload(str)
  def setElementSlot(self, a: str) -> None:
    """Calls Qt's 'void DomConnection::setElementSlot(const QString &a)'."""
    self.uglySide.call('ritual_cute_dom_connection_setElementSlot', a)

  def hasElementSlot(self) -> bool:
    """Calls Qt's 'bool DomConnection::hasElementSlot() const'."""
    return self.uglySide.call('ritual_cute_dom_connection_hasElementSlot')

  def clearElementSlot(self) -> None:
    """Calls Qt's 'void DomConnection::clearElementSlot()'."""
    self.uglySide.call('ritual_cute_dom_connection_clearElementSlot')

  def elementHints(self) -> Optional[DomConnectionHints]:
    """
    Calls Qt's 'DomConnectionHints * DomConnection::elementHints()
    const': the child of the element, which lives inside this
    DomConnection; None where it holds none.

    Returns
    -------

    Optional[DomConnectionHints]
      The child, or None.
    """
    from . import DomConnectionHints
    address = self.uglySide.call('ritual_cute_dom_connection_elementHints')
    return domChild(self, DomConnectionHints, 'Hints', address)

  def takeElementHints(self) -> Optional[DomConnectionHints]:
    """
    Calls Qt's 'DomConnectionHints * DomConnection::takeElementHints()':
    gives the child of the element back to the program, which owns it
    from here on, and this DomConnection holds it no more; None where it
    holds none. The cute objects of the child handed out before are
    emptied: the one given here stands for it.

    Returns
    -------

    Optional[DomConnectionHints]
      The child, or None.
    """
    from . import DomConnectionHints
    #  Qt flips its note of the element, so taking one that is not there
    #  notes it as there, and 'write' then reads through no object.
    if not self.hasElementHints():
      return None
    address = self.uglySide.call(
        'ritual_cute_dom_connection_takeElementHints')
    domEmpty(self, ('Hints',), 'taken out by \'takeElementHints\'')
    if not address:
      return None
    return DomConnectionHints._cuteOwning(address)

  @overload(DomConnectionHints)
  def setElementHints(self, a: DomConnectionHints) -> None:
    """
    Calls Qt's 'void DomConnection::setElementHints(DomConnectionHints
    *a)': the child of the element is the DomConnectionHints given, which
    this DomConnection owns from here on. The child it replaces is
    deleted, and its cute objects emptied.

    Parameters
    ----------

    a
      DomConnectionHints: A DomConnectionHints the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomConnection.
    """
    domCheck(self, a, 'setElementHints')
    domEmpty(self, ('Hints',), 'replaced by \'setElementHints\'')
    self.uglySide.call(
        'ritual_cute_dom_connection_setElementHints',
        self._addressOf(a))
    domAdopt(self, a, 'Hints')

  def hasElementHints(self) -> bool:
    """Calls Qt's 'bool DomConnection::hasElementHints() const'."""
    return self.uglySide.call('ritual_cute_dom_connection_hasElementHints')

  def clearElementHints(self) -> None:
    """
    Calls Qt's 'void DomConnection::clearElementHints()': deletes the
    child of the element, and empties its cute objects.
    """
    domEmpty(self, ('Hints',), 'cleared by \'clearElementHints\'')
    self.uglySide.call('ritual_cute_dom_connection_clearElementHints')
