"""
DomUrl binding of Qt Designer's ui4_p.h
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
  from . import DomString
else:
  #  The cute classes this file names in a signature; each is brought in
  #  by the program that uses it, and a signature naming it waits until
  #  then; see 'WAIT'.
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']
  DomString = WAIT['DomString']


class DomUrl(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt Designer's DomUrl, the element '<url>' of a '.ui'
  file as Qt reads it into memory: what Qt Designer, uic and QFormBuilder
  read a form from, and write one with. Qt declares it in its private
  header 'ui4_p.h', and hands its objects out: a class of a program built
  on QFormBuilder is handed them, and makes them. A program makes one as
  'DomUrl()', reads a '<url>' into it with 'read', and writes it with
  'write'.

  Its children: an element that is an object of a Dom class is handed out
  as a cute object that lives inside this one and holds it alive; 'DomUrl'
  deletes it as it goes, as a setter of its element deletes the child it
  replaces, as 'clear...' and 'read' do, and its cute objects then raise
  RuntimeError, where C++ would read freed memory. A setter takes a child
  the program owns, and this one owns it from there on; 'take...' gives it
  back to the program.
  """

  __qt_class__ = 'DomUrl'
  __delete_ritual__ = 'ritual_cute_dom_url_delete'

  #  The elements whose child Qt holds by its address, and deletes as it
  #  replaces it.
  __dom_elements__ = ('String',)

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'DomUrl::DomUrl()', which is called at
    the first use: a new DomUrl holding nothing, which Python owns.
    """
    #  DomUrl::DomUrl()
    ritual = ('ritual_cute_dom_url_new')
    self._noteCreation(
        DomUrl,
        lambda: Rituals.callFrom('QtDesigner', ritual))

  @overload(QXmlStreamReader)
  def read(self, reader: QXmlStreamReader) -> None:
    """
    Calls Qt's 'void DomUrl::read(QXmlStreamReader &reader)': reads the
    element at the reader into this DomUrl. Qt deletes the children it
    replaces, and their cute objects are emptied.

    Parameters
    ----------

    reader
      QXmlStreamReader: Passed on by its address; Qt reads from it.
    """
    domEmpty(self, self.__dom_elements__, 'read anew')
    self.uglySide.call('ritual_cute_dom_url_read', self._valueOf(reader))

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomUrl::write(QXmlStreamWriter &writer, const
    QString &tagName = QString()) const': writes this DomUrl as an
    element to the writer.

    Parameters
    ----------

    writer
      QXmlStreamWriter: Passed on by its address; Qt writes to it.
    tagName
      str: The name of the element; left out, or '', Qt's own.
    """
    self.uglySide.call(
        'ritual_cute_dom_url_write',
        self._valueOf(writer),
        tagName)

  def elementString(self) -> Optional[DomString]:
    """
    Calls Qt's 'DomString * DomUrl::elementString() const': the child of
    the element, which lives inside this DomUrl; None where it holds
    none.

    Returns
    -------

    Optional[DomString]
      The child, or None.
    """
    from . import DomString
    address = self.uglySide.call('ritual_cute_dom_url_elementString')
    return domChild(self, DomString, 'String', address)

  def takeElementString(self) -> Optional[DomString]:
    """
    Calls Qt's 'DomString * DomUrl::takeElementString()': gives the child
    of the element back to the program, which owns it from here on, and
    this DomUrl holds it no more; None where it holds none. The cute
    objects of the child handed out before are emptied: the one given
    here stands for it.

    Returns
    -------

    Optional[DomString]
      The child, or None.
    """
    from . import DomString
    #  Qt flips its note of the element, so taking one that is not there
    #  notes it as there, and 'write' then reads through no object.
    if not self.hasElementString():
      return None
    address = self.uglySide.call('ritual_cute_dom_url_takeElementString')
    domEmpty(self, ('String',), 'taken out by \'takeElementString\'')
    if not address:
      return None
    return DomString._cuteOwning(address)

  @overload(DomString)
  def setElementString(self, a: DomString) -> None:
    """
    Calls Qt's 'void DomUrl::setElementString(DomString *a)': the child
    of the element is the DomString given, which this DomUrl owns from
    here on. The child it replaces is deleted, and its cute objects
    emptied.

    Parameters
    ----------

    a
      DomString: A DomString the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomUrl.
    """
    domCheck(self, a, 'setElementString')
    domEmpty(self, ('String',), 'replaced by \'setElementString\'')
    self.uglySide.call(
        'ritual_cute_dom_url_setElementString',
        self._addressOf(a))
    domAdopt(self, a, 'String')

  def hasElementString(self) -> bool:
    """Calls Qt's 'bool DomUrl::hasElementString() const'."""
    return self.uglySide.call('ritual_cute_dom_url_hasElementString')

  def clearElementString(self) -> None:
    """
    Calls Qt's 'void DomUrl::clearElementString()': deletes the child of
    the element, and empties its cute objects.
    """
    domEmpty(self, ('String',), 'cleared by \'clearElementString\'')
    self.uglySide.call('ritual_cute_dom_url_clearElementString')
