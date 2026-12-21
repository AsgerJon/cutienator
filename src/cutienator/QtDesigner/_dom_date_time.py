"""
DomDateTime binding of Qt Designer's ui4_p.h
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
else:
  #  The cute classes this file names in a signature; each is brought in
  #  by the program that uses it, and a signature naming it waits until
  #  then; see 'WAIT'.
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']


class DomDateTime(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt Designer's DomDateTime, the element '<datetime>' of a
  '.ui' file as Qt reads it into memory: what Qt Designer, uic and
  QFormBuilder read a form from, and write one with. Qt declares it in its
  private header 'ui4_p.h', and hands its objects out: a class of a program
  built on QFormBuilder is handed them, and makes them. A program makes one
  as 'DomDateTime()', reads a '<datetime>' into it with 'read', and writes
  it with 'write'.

  Its children: an element that is an object of a Dom class is handed out
  as a cute object that lives inside this one and holds it alive;
  'DomDateTime' deletes it as it goes, as a setter of its element deletes
  the child it replaces, as 'clear...' and 'read' do, and its cute objects
  then raise RuntimeError, where C++ would read freed memory. A setter
  takes a child the program owns, and this one owns it from there on;
  'take...' gives it back to the program.
  """

  __qt_class__ = 'DomDateTime'
  __delete_ritual__ = 'ritual_cute_dom_date_time_delete'

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'DomDateTime::DomDateTime()', which is
    called at the first use: a new DomDateTime holding nothing, which
    Python owns.
    """
    #  DomDateTime::DomDateTime()
    ritual = ('ritual_cute_dom_date_time_new')
    self._noteCreation(
        DomDateTime,
        lambda: Rituals.callFrom('QtDesigner', ritual))

  @overload(QXmlStreamReader)
  def read(self, reader: QXmlStreamReader) -> None:
    """
    Calls Qt's 'void DomDateTime::read(QXmlStreamReader &reader)': reads
    the element at the reader into this DomDateTime. Qt deletes the
    children it replaces, and their cute objects are emptied.

    Parameters
    ----------

    reader
      QXmlStreamReader: Passed on by its address; Qt reads from it.
    """
    self.uglySide.call(
        'ritual_cute_dom_date_time_read',
        self._valueOf(reader))

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomDateTime::write(QXmlStreamWriter &writer, const
    QString &tagName = QString()) const': writes this DomDateTime as an
    element to the writer.

    Parameters
    ----------

    writer
      QXmlStreamWriter: Passed on by its address; Qt writes to it.
    tagName
      str: The name of the element; left out, or '', Qt's own.
    """
    self.uglySide.call(
        'ritual_cute_dom_date_time_write',
        self._valueOf(writer),
        tagName)

  def elementHour(self) -> int:
    """Calls Qt's 'int DomDateTime::elementHour() const'."""
    return self.uglySide.call('ritual_cute_dom_date_time_elementHour')

  @overload(int)
  def setElementHour(self, a: int) -> None:
    """Calls Qt's 'void DomDateTime::setElementHour(int a)'."""
    self.uglySide.call('ritual_cute_dom_date_time_setElementHour', a)

  def hasElementHour(self) -> bool:
    """Calls Qt's 'bool DomDateTime::hasElementHour() const'."""
    return self.uglySide.call('ritual_cute_dom_date_time_hasElementHour')

  def clearElementHour(self) -> None:
    """Calls Qt's 'void DomDateTime::clearElementHour()'."""
    self.uglySide.call('ritual_cute_dom_date_time_clearElementHour')

  def elementMinute(self) -> int:
    """Calls Qt's 'int DomDateTime::elementMinute() const'."""
    return self.uglySide.call('ritual_cute_dom_date_time_elementMinute')

  @overload(int)
  def setElementMinute(self, a: int) -> None:
    """Calls Qt's 'void DomDateTime::setElementMinute(int a)'."""
    self.uglySide.call('ritual_cute_dom_date_time_setElementMinute', a)

  def hasElementMinute(self) -> bool:
    """Calls Qt's 'bool DomDateTime::hasElementMinute() const'."""
    return self.uglySide.call('ritual_cute_dom_date_time_hasElementMinute')

  def clearElementMinute(self) -> None:
    """Calls Qt's 'void DomDateTime::clearElementMinute()'."""
    self.uglySide.call('ritual_cute_dom_date_time_clearElementMinute')

  def elementSecond(self) -> int:
    """Calls Qt's 'int DomDateTime::elementSecond() const'."""
    return self.uglySide.call('ritual_cute_dom_date_time_elementSecond')

  @overload(int)
  def setElementSecond(self, a: int) -> None:
    """Calls Qt's 'void DomDateTime::setElementSecond(int a)'."""
    self.uglySide.call('ritual_cute_dom_date_time_setElementSecond', a)

  def hasElementSecond(self) -> bool:
    """Calls Qt's 'bool DomDateTime::hasElementSecond() const'."""
    return self.uglySide.call('ritual_cute_dom_date_time_hasElementSecond')

  def clearElementSecond(self) -> None:
    """Calls Qt's 'void DomDateTime::clearElementSecond()'."""
    self.uglySide.call('ritual_cute_dom_date_time_clearElementSecond')

  def elementYear(self) -> int:
    """Calls Qt's 'int DomDateTime::elementYear() const'."""
    return self.uglySide.call('ritual_cute_dom_date_time_elementYear')

  @overload(int)
  def setElementYear(self, a: int) -> None:
    """Calls Qt's 'void DomDateTime::setElementYear(int a)'."""
    self.uglySide.call('ritual_cute_dom_date_time_setElementYear', a)

  def hasElementYear(self) -> bool:
    """Calls Qt's 'bool DomDateTime::hasElementYear() const'."""
    return self.uglySide.call('ritual_cute_dom_date_time_hasElementYear')

  def clearElementYear(self) -> None:
    """Calls Qt's 'void DomDateTime::clearElementYear()'."""
    self.uglySide.call('ritual_cute_dom_date_time_clearElementYear')

  def elementMonth(self) -> int:
    """Calls Qt's 'int DomDateTime::elementMonth() const'."""
    return self.uglySide.call('ritual_cute_dom_date_time_elementMonth')

  @overload(int)
  def setElementMonth(self, a: int) -> None:
    """Calls Qt's 'void DomDateTime::setElementMonth(int a)'."""
    self.uglySide.call('ritual_cute_dom_date_time_setElementMonth', a)

  def hasElementMonth(self) -> bool:
    """Calls Qt's 'bool DomDateTime::hasElementMonth() const'."""
    return self.uglySide.call('ritual_cute_dom_date_time_hasElementMonth')

  def clearElementMonth(self) -> None:
    """Calls Qt's 'void DomDateTime::clearElementMonth()'."""
    self.uglySide.call('ritual_cute_dom_date_time_clearElementMonth')

  def elementDay(self) -> int:
    """Calls Qt's 'int DomDateTime::elementDay() const'."""
    return self.uglySide.call('ritual_cute_dom_date_time_elementDay')

  @overload(int)
  def setElementDay(self, a: int) -> None:
    """Calls Qt's 'void DomDateTime::setElementDay(int a)'."""
    self.uglySide.call('ritual_cute_dom_date_time_setElementDay', a)

  def hasElementDay(self) -> bool:
    """Calls Qt's 'bool DomDateTime::hasElementDay() const'."""
    return self.uglySide.call('ritual_cute_dom_date_time_hasElementDay')

  def clearElementDay(self) -> None:
    """Calls Qt's 'void DomDateTime::clearElementDay()'."""
    self.uglySide.call('ritual_cute_dom_date_time_clearElementDay')
