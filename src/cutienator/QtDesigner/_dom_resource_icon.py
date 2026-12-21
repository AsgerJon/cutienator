"""
DomResourceIcon binding of Qt Designer's ui4_p.h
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
  from . import DomResourcePixmap
else:
  #  The cute classes this file names in a signature; each is brought in
  #  by the program that uses it, and a signature naming it waits until
  #  then; see 'WAIT'.
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']
  DomResourcePixmap = WAIT['DomResourcePixmap']


class DomResourceIcon(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt Designer's DomResourceIcon, the element
  '<resourceicon>' of a '.ui' file as Qt reads it into memory: what Qt
  Designer, uic and QFormBuilder read a form from, and write one with. Qt
  declares it in its private header 'ui4_p.h', and hands its objects out: a
  class of a program built on QFormBuilder is handed them, and makes them.
  A program makes one as 'DomResourceIcon()', reads a '<resourceicon>' into
  it with 'read', and writes it with 'write'.

  Its children: an element that is an object of a Dom class is handed out
  as a cute object that lives inside this one and holds it alive;
  'DomResourceIcon' deletes it as it goes, as a setter of its element
  deletes the child it replaces, as 'clear...' and 'read' do, and its cute
  objects then raise RuntimeError, where C++ would read freed memory. A
  setter takes a child the program owns, and this one owns it from there
  on; 'take...' gives it back to the program.
  """

  __qt_class__ = 'DomResourceIcon'
  __delete_ritual__ = 'ritual_cute_dom_resource_icon_delete'

  #  The elements whose child Qt holds by its address, and deletes as it
  #  replaces it.
  __dom_elements__ = (
      'ActiveOff', 'ActiveOn', 'DisabledOff', 'DisabledOn',
      'NormalOff', 'NormalOn', 'SelectedOff', 'SelectedOn',
  )

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'DomResourceIcon::DomResourceIcon()',
    which is called at the first use: a new DomResourceIcon holding
    nothing, which Python owns.
    """
    #  DomResourceIcon::DomResourceIcon()
    ritual = ('ritual_cute_dom_resource_icon_new')
    self._noteCreation(
        DomResourceIcon,
        lambda: Rituals.callFrom('QtDesigner', ritual))

  @overload(QXmlStreamReader)
  def read(self, reader: QXmlStreamReader) -> None:
    """
    Calls Qt's 'void DomResourceIcon::read(QXmlStreamReader &reader)':
    reads the element at the reader into this DomResourceIcon. Qt deletes
    the children it replaces, and their cute objects are emptied.

    Parameters
    ----------

    reader
      QXmlStreamReader: Passed on by its address; Qt reads from it.
    """
    domEmpty(self, self.__dom_elements__, 'read anew')
    self.uglySide.call(
        'ritual_cute_dom_resource_icon_read',
        self._valueOf(reader))

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomResourceIcon::write(QXmlStreamWriter &writer,
    const QString &tagName = QString()) const': writes this
    DomResourceIcon as an element to the writer.

    Parameters
    ----------

    writer
      QXmlStreamWriter: Passed on by its address; Qt writes to it.
    tagName
      str: The name of the element; left out, or '', Qt's own.
    """
    self.uglySide.call(
        'ritual_cute_dom_resource_icon_write',
        self._valueOf(writer),
        tagName)

  def text(self) -> str:
    """Calls Qt's 'QString DomResourceIcon::text() const'."""
    return self.uglySide.call('ritual_cute_dom_resource_icon_text')

  @overload(str)
  def setText(self, s: str) -> None:
    """Calls Qt's 'void DomResourceIcon::setText(const QString &s)'."""
    self.uglySide.call('ritual_cute_dom_resource_icon_setText', s)

  def hasAttributeTheme(self) -> bool:
    """Calls Qt's 'bool DomResourceIcon::hasAttributeTheme() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_resource_icon_hasAttributeTheme')

  def attributeTheme(self) -> str:
    """Calls Qt's 'QString DomResourceIcon::attributeTheme() const'."""
    return self.uglySide.call('ritual_cute_dom_resource_icon_attributeTheme')

  @overload(str)
  def setAttributeTheme(self, a: str) -> None:
    """
    Calls Qt's 'void DomResourceIcon::setAttributeTheme(const QString
    &a)'.
    """
    self.uglySide.call('ritual_cute_dom_resource_icon_setAttributeTheme', a)

  def clearAttributeTheme(self) -> None:
    """Calls Qt's 'void DomResourceIcon::clearAttributeTheme()'."""
    self.uglySide.call('ritual_cute_dom_resource_icon_clearAttributeTheme')

  def hasAttributeResource(self) -> bool:
    """Calls Qt's 'bool DomResourceIcon::hasAttributeResource() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_resource_icon_hasAttributeResource')

  def attributeResource(self) -> str:
    """Calls Qt's 'QString DomResourceIcon::attributeResource() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_resource_icon_attributeResource')

  @overload(str)
  def setAttributeResource(self, a: str) -> None:
    """
    Calls Qt's 'void DomResourceIcon::setAttributeResource(const QString
    &a)'.
    """
    self.uglySide.call(
        'ritual_cute_dom_resource_icon_setAttributeResource',
        a)

  def clearAttributeResource(self) -> None:
    """Calls Qt's 'void DomResourceIcon::clearAttributeResource()'."""
    self.uglySide.call(
        'ritual_cute_dom_resource_icon_clearAttributeResource')

  def elementNormalOff(self) -> Optional[DomResourcePixmap]:
    """
    Calls Qt's 'DomResourcePixmap * DomResourceIcon::elementNormalOff()
    const': the child of the element, which lives inside this
    DomResourceIcon; None where it holds none.

    Returns
    -------

    Optional[DomResourcePixmap]
      The child, or None.
    """
    from . import DomResourcePixmap
    address = self.uglySide.call(
        'ritual_cute_dom_resource_icon_elementNormalOff')
    return domChild(self, DomResourcePixmap, 'NormalOff', address)

  def takeElementNormalOff(self) -> Optional[DomResourcePixmap]:
    """
    Calls Qt's 'DomResourcePixmap *
    DomResourceIcon::takeElementNormalOff()': gives the child of the
    element back to the program, which owns it from here on, and this
    DomResourceIcon holds it no more; None where it holds none. The cute
    objects of the child handed out before are emptied: the one given
    here stands for it.

    Returns
    -------

    Optional[DomResourcePixmap]
      The child, or None.
    """
    from . import DomResourcePixmap
    #  Qt flips its note of the element, so taking one that is not there
    #  notes it as there, and 'write' then reads through no object.
    if not self.hasElementNormalOff():
      return None
    address = self.uglySide.call(
        'ritual_cute_dom_resource_icon_takeElementNormalOff')
    domEmpty(self, ('NormalOff',), 'taken out by \'takeElementNormalOff\'')
    if not address:
      return None
    return DomResourcePixmap._cuteOwning(address)

  @overload(DomResourcePixmap)
  def setElementNormalOff(self, a: DomResourcePixmap) -> None:
    """
    Calls Qt's 'void
    DomResourceIcon::setElementNormalOff(DomResourcePixmap *a)': the
    child of the element is the DomResourcePixmap given, which this
    DomResourceIcon owns from here on. The child it replaces is deleted,
    and its cute objects emptied.

    Parameters
    ----------

    a
      DomResourcePixmap: A DomResourcePixmap the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomResourceIcon.
    """
    domCheck(self, a, 'setElementNormalOff')
    domEmpty(self, ('NormalOff',), 'replaced by \'setElementNormalOff\'')
    self.uglySide.call(
        'ritual_cute_dom_resource_icon_setElementNormalOff',
        self._addressOf(a))
    domAdopt(self, a, 'NormalOff')

  def hasElementNormalOff(self) -> bool:
    """Calls Qt's 'bool DomResourceIcon::hasElementNormalOff() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_resource_icon_hasElementNormalOff')

  def clearElementNormalOff(self) -> None:
    """
    Calls Qt's 'void DomResourceIcon::clearElementNormalOff()': deletes
    the child of the element, and empties its cute objects.
    """
    domEmpty(self, ('NormalOff',), 'cleared by \'clearElementNormalOff\'')
    self.uglySide.call('ritual_cute_dom_resource_icon_clearElementNormalOff')

  def elementNormalOn(self) -> Optional[DomResourcePixmap]:
    """
    Calls Qt's 'DomResourcePixmap * DomResourceIcon::elementNormalOn()
    const': the child of the element, which lives inside this
    DomResourceIcon; None where it holds none.

    Returns
    -------

    Optional[DomResourcePixmap]
      The child, or None.
    """
    from . import DomResourcePixmap
    address = self.uglySide.call(
        'ritual_cute_dom_resource_icon_elementNormalOn')
    return domChild(self, DomResourcePixmap, 'NormalOn', address)

  def takeElementNormalOn(self) -> Optional[DomResourcePixmap]:
    """
    Calls Qt's 'DomResourcePixmap *
    DomResourceIcon::takeElementNormalOn()': gives the child of the
    element back to the program, which owns it from here on, and this
    DomResourceIcon holds it no more; None where it holds none. The cute
    objects of the child handed out before are emptied: the one given
    here stands for it.

    Returns
    -------

    Optional[DomResourcePixmap]
      The child, or None.
    """
    from . import DomResourcePixmap
    #  Qt flips its note of the element, so taking one that is not there
    #  notes it as there, and 'write' then reads through no object.
    if not self.hasElementNormalOn():
      return None
    address = self.uglySide.call(
        'ritual_cute_dom_resource_icon_takeElementNormalOn')
    domEmpty(self, ('NormalOn',), 'taken out by \'takeElementNormalOn\'')
    if not address:
      return None
    return DomResourcePixmap._cuteOwning(address)

  @overload(DomResourcePixmap)
  def setElementNormalOn(self, a: DomResourcePixmap) -> None:
    """
    Calls Qt's 'void
    DomResourceIcon::setElementNormalOn(DomResourcePixmap *a)': the child
    of the element is the DomResourcePixmap given, which this
    DomResourceIcon owns from here on. The child it replaces is deleted,
    and its cute objects emptied.

    Parameters
    ----------

    a
      DomResourcePixmap: A DomResourcePixmap the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomResourceIcon.
    """
    domCheck(self, a, 'setElementNormalOn')
    domEmpty(self, ('NormalOn',), 'replaced by \'setElementNormalOn\'')
    self.uglySide.call(
        'ritual_cute_dom_resource_icon_setElementNormalOn',
        self._addressOf(a))
    domAdopt(self, a, 'NormalOn')

  def hasElementNormalOn(self) -> bool:
    """Calls Qt's 'bool DomResourceIcon::hasElementNormalOn() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_resource_icon_hasElementNormalOn')

  def clearElementNormalOn(self) -> None:
    """
    Calls Qt's 'void DomResourceIcon::clearElementNormalOn()': deletes
    the child of the element, and empties its cute objects.
    """
    domEmpty(self, ('NormalOn',), 'cleared by \'clearElementNormalOn\'')
    self.uglySide.call('ritual_cute_dom_resource_icon_clearElementNormalOn')

  def elementDisabledOff(self) -> Optional[DomResourcePixmap]:
    """
    Calls Qt's 'DomResourcePixmap * DomResourceIcon::elementDisabledOff()
    const': the child of the element, which lives inside this
    DomResourceIcon; None where it holds none.

    Returns
    -------

    Optional[DomResourcePixmap]
      The child, or None.
    """
    from . import DomResourcePixmap
    address = self.uglySide.call(
        'ritual_cute_dom_resource_icon_elementDisabledOff')
    return domChild(self, DomResourcePixmap, 'DisabledOff', address)

  def takeElementDisabledOff(self) -> Optional[DomResourcePixmap]:
    """
    Calls Qt's 'DomResourcePixmap *
    DomResourceIcon::takeElementDisabledOff()': gives the child of the
    element back to the program, which owns it from here on, and this
    DomResourceIcon holds it no more; None where it holds none. The cute
    objects of the child handed out before are emptied: the one given
    here stands for it.

    Returns
    -------

    Optional[DomResourcePixmap]
      The child, or None.
    """
    from . import DomResourcePixmap
    #  Qt flips its note of the element, so taking one that is not there
    #  notes it as there, and 'write' then reads through no object.
    if not self.hasElementDisabledOff():
      return None
    address = self.uglySide.call(
        'ritual_cute_dom_resource_icon_takeElementDisabledOff')
    domEmpty(
        self,
        ('DisabledOff',),
        'taken out by \'takeElementDisabledOff\'')
    if not address:
      return None
    return DomResourcePixmap._cuteOwning(address)

  @overload(DomResourcePixmap)
  def setElementDisabledOff(self, a: DomResourcePixmap) -> None:
    """
    Calls Qt's 'void
    DomResourceIcon::setElementDisabledOff(DomResourcePixmap *a)': the
    child of the element is the DomResourcePixmap given, which this
    DomResourceIcon owns from here on. The child it replaces is deleted,
    and its cute objects emptied.

    Parameters
    ----------

    a
      DomResourcePixmap: A DomResourcePixmap the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomResourceIcon.
    """
    domCheck(self, a, 'setElementDisabledOff')
    domEmpty(self, ('DisabledOff',), 'replaced by \'setElementDisabledOff\'')
    self.uglySide.call(
        'ritual_cute_dom_resource_icon_setElementDisabledOff',
        self._addressOf(a))
    domAdopt(self, a, 'DisabledOff')

  def hasElementDisabledOff(self) -> bool:
    """Calls Qt's 'bool DomResourceIcon::hasElementDisabledOff() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_resource_icon_hasElementDisabledOff')

  def clearElementDisabledOff(self) -> None:
    """
    Calls Qt's 'void DomResourceIcon::clearElementDisabledOff()': deletes
    the child of the element, and empties its cute objects.
    """
    domEmpty(
        self,
        ('DisabledOff',),
        'cleared by \'clearElementDisabledOff\'')
    self.uglySide.call(
        'ritual_cute_dom_resource_icon_clearElementDisabledOff')

  def elementDisabledOn(self) -> Optional[DomResourcePixmap]:
    """
    Calls Qt's 'DomResourcePixmap * DomResourceIcon::elementDisabledOn()
    const': the child of the element, which lives inside this
    DomResourceIcon; None where it holds none.

    Returns
    -------

    Optional[DomResourcePixmap]
      The child, or None.
    """
    from . import DomResourcePixmap
    address = self.uglySide.call(
        'ritual_cute_dom_resource_icon_elementDisabledOn')
    return domChild(self, DomResourcePixmap, 'DisabledOn', address)

  def takeElementDisabledOn(self) -> Optional[DomResourcePixmap]:
    """
    Calls Qt's 'DomResourcePixmap *
    DomResourceIcon::takeElementDisabledOn()': gives the child of the
    element back to the program, which owns it from here on, and this
    DomResourceIcon holds it no more; None where it holds none. The cute
    objects of the child handed out before are emptied: the one given
    here stands for it.

    Returns
    -------

    Optional[DomResourcePixmap]
      The child, or None.
    """
    from . import DomResourcePixmap
    #  Qt flips its note of the element, so taking one that is not there
    #  notes it as there, and 'write' then reads through no object.
    if not self.hasElementDisabledOn():
      return None
    address = self.uglySide.call(
        'ritual_cute_dom_resource_icon_takeElementDisabledOn')
    domEmpty(self, ('DisabledOn',), 'taken out by \'takeElementDisabledOn\'')
    if not address:
      return None
    return DomResourcePixmap._cuteOwning(address)

  @overload(DomResourcePixmap)
  def setElementDisabledOn(self, a: DomResourcePixmap) -> None:
    """
    Calls Qt's 'void
    DomResourceIcon::setElementDisabledOn(DomResourcePixmap *a)': the
    child of the element is the DomResourcePixmap given, which this
    DomResourceIcon owns from here on. The child it replaces is deleted,
    and its cute objects emptied.

    Parameters
    ----------

    a
      DomResourcePixmap: A DomResourcePixmap the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomResourceIcon.
    """
    domCheck(self, a, 'setElementDisabledOn')
    domEmpty(self, ('DisabledOn',), 'replaced by \'setElementDisabledOn\'')
    self.uglySide.call(
        'ritual_cute_dom_resource_icon_setElementDisabledOn',
        self._addressOf(a))
    domAdopt(self, a, 'DisabledOn')

  def hasElementDisabledOn(self) -> bool:
    """Calls Qt's 'bool DomResourceIcon::hasElementDisabledOn() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_resource_icon_hasElementDisabledOn')

  def clearElementDisabledOn(self) -> None:
    """
    Calls Qt's 'void DomResourceIcon::clearElementDisabledOn()': deletes
    the child of the element, and empties its cute objects.
    """
    domEmpty(self, ('DisabledOn',), 'cleared by \'clearElementDisabledOn\'')
    self.uglySide.call(
        'ritual_cute_dom_resource_icon_clearElementDisabledOn')

  def elementActiveOff(self) -> Optional[DomResourcePixmap]:
    """
    Calls Qt's 'DomResourcePixmap * DomResourceIcon::elementActiveOff()
    const': the child of the element, which lives inside this
    DomResourceIcon; None where it holds none.

    Returns
    -------

    Optional[DomResourcePixmap]
      The child, or None.
    """
    from . import DomResourcePixmap
    address = self.uglySide.call(
        'ritual_cute_dom_resource_icon_elementActiveOff')
    return domChild(self, DomResourcePixmap, 'ActiveOff', address)

  def takeElementActiveOff(self) -> Optional[DomResourcePixmap]:
    """
    Calls Qt's 'DomResourcePixmap *
    DomResourceIcon::takeElementActiveOff()': gives the child of the
    element back to the program, which owns it from here on, and this
    DomResourceIcon holds it no more; None where it holds none. The cute
    objects of the child handed out before are emptied: the one given
    here stands for it.

    Returns
    -------

    Optional[DomResourcePixmap]
      The child, or None.
    """
    from . import DomResourcePixmap
    #  Qt flips its note of the element, so taking one that is not there
    #  notes it as there, and 'write' then reads through no object.
    if not self.hasElementActiveOff():
      return None
    address = self.uglySide.call(
        'ritual_cute_dom_resource_icon_takeElementActiveOff')
    domEmpty(self, ('ActiveOff',), 'taken out by \'takeElementActiveOff\'')
    if not address:
      return None
    return DomResourcePixmap._cuteOwning(address)

  @overload(DomResourcePixmap)
  def setElementActiveOff(self, a: DomResourcePixmap) -> None:
    """
    Calls Qt's 'void
    DomResourceIcon::setElementActiveOff(DomResourcePixmap *a)': the
    child of the element is the DomResourcePixmap given, which this
    DomResourceIcon owns from here on. The child it replaces is deleted,
    and its cute objects emptied.

    Parameters
    ----------

    a
      DomResourcePixmap: A DomResourcePixmap the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomResourceIcon.
    """
    domCheck(self, a, 'setElementActiveOff')
    domEmpty(self, ('ActiveOff',), 'replaced by \'setElementActiveOff\'')
    self.uglySide.call(
        'ritual_cute_dom_resource_icon_setElementActiveOff',
        self._addressOf(a))
    domAdopt(self, a, 'ActiveOff')

  def hasElementActiveOff(self) -> bool:
    """Calls Qt's 'bool DomResourceIcon::hasElementActiveOff() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_resource_icon_hasElementActiveOff')

  def clearElementActiveOff(self) -> None:
    """
    Calls Qt's 'void DomResourceIcon::clearElementActiveOff()': deletes
    the child of the element, and empties its cute objects.
    """
    domEmpty(self, ('ActiveOff',), 'cleared by \'clearElementActiveOff\'')
    self.uglySide.call('ritual_cute_dom_resource_icon_clearElementActiveOff')

  def elementActiveOn(self) -> Optional[DomResourcePixmap]:
    """
    Calls Qt's 'DomResourcePixmap * DomResourceIcon::elementActiveOn()
    const': the child of the element, which lives inside this
    DomResourceIcon; None where it holds none.

    Returns
    -------

    Optional[DomResourcePixmap]
      The child, or None.
    """
    from . import DomResourcePixmap
    address = self.uglySide.call(
        'ritual_cute_dom_resource_icon_elementActiveOn')
    return domChild(self, DomResourcePixmap, 'ActiveOn', address)

  def takeElementActiveOn(self) -> Optional[DomResourcePixmap]:
    """
    Calls Qt's 'DomResourcePixmap *
    DomResourceIcon::takeElementActiveOn()': gives the child of the
    element back to the program, which owns it from here on, and this
    DomResourceIcon holds it no more; None where it holds none. The cute
    objects of the child handed out before are emptied: the one given
    here stands for it.

    Returns
    -------

    Optional[DomResourcePixmap]
      The child, or None.
    """
    from . import DomResourcePixmap
    #  Qt flips its note of the element, so taking one that is not there
    #  notes it as there, and 'write' then reads through no object.
    if not self.hasElementActiveOn():
      return None
    address = self.uglySide.call(
        'ritual_cute_dom_resource_icon_takeElementActiveOn')
    domEmpty(self, ('ActiveOn',), 'taken out by \'takeElementActiveOn\'')
    if not address:
      return None
    return DomResourcePixmap._cuteOwning(address)

  @overload(DomResourcePixmap)
  def setElementActiveOn(self, a: DomResourcePixmap) -> None:
    """
    Calls Qt's 'void
    DomResourceIcon::setElementActiveOn(DomResourcePixmap *a)': the child
    of the element is the DomResourcePixmap given, which this
    DomResourceIcon owns from here on. The child it replaces is deleted,
    and its cute objects emptied.

    Parameters
    ----------

    a
      DomResourcePixmap: A DomResourcePixmap the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomResourceIcon.
    """
    domCheck(self, a, 'setElementActiveOn')
    domEmpty(self, ('ActiveOn',), 'replaced by \'setElementActiveOn\'')
    self.uglySide.call(
        'ritual_cute_dom_resource_icon_setElementActiveOn',
        self._addressOf(a))
    domAdopt(self, a, 'ActiveOn')

  def hasElementActiveOn(self) -> bool:
    """Calls Qt's 'bool DomResourceIcon::hasElementActiveOn() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_resource_icon_hasElementActiveOn')

  def clearElementActiveOn(self) -> None:
    """
    Calls Qt's 'void DomResourceIcon::clearElementActiveOn()': deletes
    the child of the element, and empties its cute objects.
    """
    domEmpty(self, ('ActiveOn',), 'cleared by \'clearElementActiveOn\'')
    self.uglySide.call('ritual_cute_dom_resource_icon_clearElementActiveOn')

  def elementSelectedOff(self) -> Optional[DomResourcePixmap]:
    """
    Calls Qt's 'DomResourcePixmap * DomResourceIcon::elementSelectedOff()
    const': the child of the element, which lives inside this
    DomResourceIcon; None where it holds none.

    Returns
    -------

    Optional[DomResourcePixmap]
      The child, or None.
    """
    from . import DomResourcePixmap
    address = self.uglySide.call(
        'ritual_cute_dom_resource_icon_elementSelectedOff')
    return domChild(self, DomResourcePixmap, 'SelectedOff', address)

  def takeElementSelectedOff(self) -> Optional[DomResourcePixmap]:
    """
    Calls Qt's 'DomResourcePixmap *
    DomResourceIcon::takeElementSelectedOff()': gives the child of the
    element back to the program, which owns it from here on, and this
    DomResourceIcon holds it no more; None where it holds none. The cute
    objects of the child handed out before are emptied: the one given
    here stands for it.

    Returns
    -------

    Optional[DomResourcePixmap]
      The child, or None.
    """
    from . import DomResourcePixmap
    #  Qt flips its note of the element, so taking one that is not there
    #  notes it as there, and 'write' then reads through no object.
    if not self.hasElementSelectedOff():
      return None
    address = self.uglySide.call(
        'ritual_cute_dom_resource_icon_takeElementSelectedOff')
    domEmpty(
        self,
        ('SelectedOff',),
        'taken out by \'takeElementSelectedOff\'')
    if not address:
      return None
    return DomResourcePixmap._cuteOwning(address)

  @overload(DomResourcePixmap)
  def setElementSelectedOff(self, a: DomResourcePixmap) -> None:
    """
    Calls Qt's 'void
    DomResourceIcon::setElementSelectedOff(DomResourcePixmap *a)': the
    child of the element is the DomResourcePixmap given, which this
    DomResourceIcon owns from here on. The child it replaces is deleted,
    and its cute objects emptied.

    Parameters
    ----------

    a
      DomResourcePixmap: A DomResourcePixmap the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomResourceIcon.
    """
    domCheck(self, a, 'setElementSelectedOff')
    domEmpty(self, ('SelectedOff',), 'replaced by \'setElementSelectedOff\'')
    self.uglySide.call(
        'ritual_cute_dom_resource_icon_setElementSelectedOff',
        self._addressOf(a))
    domAdopt(self, a, 'SelectedOff')

  def hasElementSelectedOff(self) -> bool:
    """Calls Qt's 'bool DomResourceIcon::hasElementSelectedOff() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_resource_icon_hasElementSelectedOff')

  def clearElementSelectedOff(self) -> None:
    """
    Calls Qt's 'void DomResourceIcon::clearElementSelectedOff()': deletes
    the child of the element, and empties its cute objects.
    """
    domEmpty(
        self,
        ('SelectedOff',),
        'cleared by \'clearElementSelectedOff\'')
    self.uglySide.call(
        'ritual_cute_dom_resource_icon_clearElementSelectedOff')

  def elementSelectedOn(self) -> Optional[DomResourcePixmap]:
    """
    Calls Qt's 'DomResourcePixmap * DomResourceIcon::elementSelectedOn()
    const': the child of the element, which lives inside this
    DomResourceIcon; None where it holds none.

    Returns
    -------

    Optional[DomResourcePixmap]
      The child, or None.
    """
    from . import DomResourcePixmap
    address = self.uglySide.call(
        'ritual_cute_dom_resource_icon_elementSelectedOn')
    return domChild(self, DomResourcePixmap, 'SelectedOn', address)

  def takeElementSelectedOn(self) -> Optional[DomResourcePixmap]:
    """
    Calls Qt's 'DomResourcePixmap *
    DomResourceIcon::takeElementSelectedOn()': gives the child of the
    element back to the program, which owns it from here on, and this
    DomResourceIcon holds it no more; None where it holds none. The cute
    objects of the child handed out before are emptied: the one given
    here stands for it.

    Returns
    -------

    Optional[DomResourcePixmap]
      The child, or None.
    """
    from . import DomResourcePixmap
    #  Qt flips its note of the element, so taking one that is not there
    #  notes it as there, and 'write' then reads through no object.
    if not self.hasElementSelectedOn():
      return None
    address = self.uglySide.call(
        'ritual_cute_dom_resource_icon_takeElementSelectedOn')
    domEmpty(self, ('SelectedOn',), 'taken out by \'takeElementSelectedOn\'')
    if not address:
      return None
    return DomResourcePixmap._cuteOwning(address)

  @overload(DomResourcePixmap)
  def setElementSelectedOn(self, a: DomResourcePixmap) -> None:
    """
    Calls Qt's 'void
    DomResourceIcon::setElementSelectedOn(DomResourcePixmap *a)': the
    child of the element is the DomResourcePixmap given, which this
    DomResourceIcon owns from here on. The child it replaces is deleted,
    and its cute objects emptied.

    Parameters
    ----------

    a
      DomResourcePixmap: A DomResourcePixmap the program owns.

    Raises
    ------

    TypeError
      None, which Qt would note as there and read through in 'write'.
    ValueError
      A child of a tree already, or one holding this DomResourceIcon.
    """
    domCheck(self, a, 'setElementSelectedOn')
    domEmpty(self, ('SelectedOn',), 'replaced by \'setElementSelectedOn\'')
    self.uglySide.call(
        'ritual_cute_dom_resource_icon_setElementSelectedOn',
        self._addressOf(a))
    domAdopt(self, a, 'SelectedOn')

  def hasElementSelectedOn(self) -> bool:
    """Calls Qt's 'bool DomResourceIcon::hasElementSelectedOn() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_resource_icon_hasElementSelectedOn')

  def clearElementSelectedOn(self) -> None:
    """
    Calls Qt's 'void DomResourceIcon::clearElementSelectedOn()': deletes
    the child of the element, and empties its cute objects.
    """
    domEmpty(self, ('SelectedOn',), 'cleared by \'clearElementSelectedOn\'')
    self.uglySide.call(
        'ritual_cute_dom_resource_icon_clearElementSelectedOn')
