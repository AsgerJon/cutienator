"""
DomGradient binding of Qt Designer's ui4_p.h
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
  from . import DomGradientStop
else:
  #  The cute classes this file names in a signature; each is brought in
  #  by the program that uses it, and a signature naming it waits until
  #  then; see 'WAIT'.
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']
  DomGradientStop = WAIT['DomGradientStop']


class DomGradient(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt Designer's DomGradient, the element '<gradient>' of a
  '.ui' file as Qt reads it into memory: what Qt Designer, uic and
  QFormBuilder read a form from, and write one with. Qt declares it in its
  private header 'ui4_p.h', and hands its objects out: a class of a program
  built on QFormBuilder is handed them, and makes them. A program makes one
  as 'DomGradient()', reads a '<gradient>' into it with 'read', and writes
  it with 'write'.

  Its children: an element that is an object of a Dom class is handed out
  as a cute object that lives inside this one and holds it alive;
  'DomGradient' deletes it as it goes, as a setter of its element deletes
  the child it replaces, as 'clear...' and 'read' do, and its cute objects
  then raise RuntimeError, where C++ would read freed memory. A setter
  takes a child the program owns, and this one owns it from there on;
  'take...' gives it back to the program.
  """

  __qt_class__ = 'DomGradient'
  __delete_ritual__ = 'ritual_cute_dom_gradient_delete'

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'DomGradient::DomGradient()', which is
    called at the first use: a new DomGradient holding nothing, which
    Python owns.
    """
    #  DomGradient::DomGradient()
    ritual = ('ritual_cute_dom_gradient_new')
    self._noteCreation(
        DomGradient,
        lambda: Rituals.callFrom('QtDesigner', ritual))

  @overload(QXmlStreamReader)
  def read(self, reader: QXmlStreamReader) -> None:
    """
    Calls Qt's 'void DomGradient::read(QXmlStreamReader &reader)': reads
    the element at the reader into this DomGradient. Qt deletes the
    children it replaces, and their cute objects are emptied.

    Parameters
    ----------

    reader
      QXmlStreamReader: Passed on by its address; Qt reads from it.
    """
    self.uglySide.call(
        'ritual_cute_dom_gradient_read',
        self._valueOf(reader))

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomGradient::write(QXmlStreamWriter &writer, const
    QString &tagName = QString()) const': writes this DomGradient as an
    element to the writer.

    Parameters
    ----------

    writer
      QXmlStreamWriter: Passed on by its address; Qt writes to it.
    tagName
      str: The name of the element; left out, or '', Qt's own.
    """
    self.uglySide.call(
        'ritual_cute_dom_gradient_write',
        self._valueOf(writer),
        tagName)

  def hasAttributeStartX(self) -> bool:
    """Calls Qt's 'bool DomGradient::hasAttributeStartX() const'."""
    return self.uglySide.call('ritual_cute_dom_gradient_hasAttributeStartX')

  def attributeStartX(self) -> float:
    """Calls Qt's 'double DomGradient::attributeStartX() const'."""
    return self.uglySide.call('ritual_cute_dom_gradient_attributeStartX')

  @overload(float)
  def setAttributeStartX(self, a: float) -> None:
    """Calls Qt's 'void DomGradient::setAttributeStartX(double a)'."""
    self.uglySide.call('ritual_cute_dom_gradient_setAttributeStartX', a)

  def clearAttributeStartX(self) -> None:
    """Calls Qt's 'void DomGradient::clearAttributeStartX()'."""
    self.uglySide.call('ritual_cute_dom_gradient_clearAttributeStartX')

  def hasAttributeStartY(self) -> bool:
    """Calls Qt's 'bool DomGradient::hasAttributeStartY() const'."""
    return self.uglySide.call('ritual_cute_dom_gradient_hasAttributeStartY')

  def attributeStartY(self) -> float:
    """Calls Qt's 'double DomGradient::attributeStartY() const'."""
    return self.uglySide.call('ritual_cute_dom_gradient_attributeStartY')

  @overload(float)
  def setAttributeStartY(self, a: float) -> None:
    """Calls Qt's 'void DomGradient::setAttributeStartY(double a)'."""
    self.uglySide.call('ritual_cute_dom_gradient_setAttributeStartY', a)

  def clearAttributeStartY(self) -> None:
    """Calls Qt's 'void DomGradient::clearAttributeStartY()'."""
    self.uglySide.call('ritual_cute_dom_gradient_clearAttributeStartY')

  def hasAttributeEndX(self) -> bool:
    """Calls Qt's 'bool DomGradient::hasAttributeEndX() const'."""
    return self.uglySide.call('ritual_cute_dom_gradient_hasAttributeEndX')

  def attributeEndX(self) -> float:
    """Calls Qt's 'double DomGradient::attributeEndX() const'."""
    return self.uglySide.call('ritual_cute_dom_gradient_attributeEndX')

  @overload(float)
  def setAttributeEndX(self, a: float) -> None:
    """Calls Qt's 'void DomGradient::setAttributeEndX(double a)'."""
    self.uglySide.call('ritual_cute_dom_gradient_setAttributeEndX', a)

  def clearAttributeEndX(self) -> None:
    """Calls Qt's 'void DomGradient::clearAttributeEndX()'."""
    self.uglySide.call('ritual_cute_dom_gradient_clearAttributeEndX')

  def hasAttributeEndY(self) -> bool:
    """Calls Qt's 'bool DomGradient::hasAttributeEndY() const'."""
    return self.uglySide.call('ritual_cute_dom_gradient_hasAttributeEndY')

  def attributeEndY(self) -> float:
    """Calls Qt's 'double DomGradient::attributeEndY() const'."""
    return self.uglySide.call('ritual_cute_dom_gradient_attributeEndY')

  @overload(float)
  def setAttributeEndY(self, a: float) -> None:
    """Calls Qt's 'void DomGradient::setAttributeEndY(double a)'."""
    self.uglySide.call('ritual_cute_dom_gradient_setAttributeEndY', a)

  def clearAttributeEndY(self) -> None:
    """Calls Qt's 'void DomGradient::clearAttributeEndY()'."""
    self.uglySide.call('ritual_cute_dom_gradient_clearAttributeEndY')

  def hasAttributeCentralX(self) -> bool:
    """Calls Qt's 'bool DomGradient::hasAttributeCentralX() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_gradient_hasAttributeCentralX')

  def attributeCentralX(self) -> float:
    """Calls Qt's 'double DomGradient::attributeCentralX() const'."""
    return self.uglySide.call('ritual_cute_dom_gradient_attributeCentralX')

  @overload(float)
  def setAttributeCentralX(self, a: float) -> None:
    """Calls Qt's 'void DomGradient::setAttributeCentralX(double a)'."""
    self.uglySide.call('ritual_cute_dom_gradient_setAttributeCentralX', a)

  def clearAttributeCentralX(self) -> None:
    """Calls Qt's 'void DomGradient::clearAttributeCentralX()'."""
    self.uglySide.call('ritual_cute_dom_gradient_clearAttributeCentralX')

  def hasAttributeCentralY(self) -> bool:
    """Calls Qt's 'bool DomGradient::hasAttributeCentralY() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_gradient_hasAttributeCentralY')

  def attributeCentralY(self) -> float:
    """Calls Qt's 'double DomGradient::attributeCentralY() const'."""
    return self.uglySide.call('ritual_cute_dom_gradient_attributeCentralY')

  @overload(float)
  def setAttributeCentralY(self, a: float) -> None:
    """Calls Qt's 'void DomGradient::setAttributeCentralY(double a)'."""
    self.uglySide.call('ritual_cute_dom_gradient_setAttributeCentralY', a)

  def clearAttributeCentralY(self) -> None:
    """Calls Qt's 'void DomGradient::clearAttributeCentralY()'."""
    self.uglySide.call('ritual_cute_dom_gradient_clearAttributeCentralY')

  def hasAttributeFocalX(self) -> bool:
    """Calls Qt's 'bool DomGradient::hasAttributeFocalX() const'."""
    return self.uglySide.call('ritual_cute_dom_gradient_hasAttributeFocalX')

  def attributeFocalX(self) -> float:
    """Calls Qt's 'double DomGradient::attributeFocalX() const'."""
    return self.uglySide.call('ritual_cute_dom_gradient_attributeFocalX')

  @overload(float)
  def setAttributeFocalX(self, a: float) -> None:
    """Calls Qt's 'void DomGradient::setAttributeFocalX(double a)'."""
    self.uglySide.call('ritual_cute_dom_gradient_setAttributeFocalX', a)

  def clearAttributeFocalX(self) -> None:
    """Calls Qt's 'void DomGradient::clearAttributeFocalX()'."""
    self.uglySide.call('ritual_cute_dom_gradient_clearAttributeFocalX')

  def hasAttributeFocalY(self) -> bool:
    """Calls Qt's 'bool DomGradient::hasAttributeFocalY() const'."""
    return self.uglySide.call('ritual_cute_dom_gradient_hasAttributeFocalY')

  def attributeFocalY(self) -> float:
    """Calls Qt's 'double DomGradient::attributeFocalY() const'."""
    return self.uglySide.call('ritual_cute_dom_gradient_attributeFocalY')

  @overload(float)
  def setAttributeFocalY(self, a: float) -> None:
    """Calls Qt's 'void DomGradient::setAttributeFocalY(double a)'."""
    self.uglySide.call('ritual_cute_dom_gradient_setAttributeFocalY', a)

  def clearAttributeFocalY(self) -> None:
    """Calls Qt's 'void DomGradient::clearAttributeFocalY()'."""
    self.uglySide.call('ritual_cute_dom_gradient_clearAttributeFocalY')

  def hasAttributeRadius(self) -> bool:
    """Calls Qt's 'bool DomGradient::hasAttributeRadius() const'."""
    return self.uglySide.call('ritual_cute_dom_gradient_hasAttributeRadius')

  def attributeRadius(self) -> float:
    """Calls Qt's 'double DomGradient::attributeRadius() const'."""
    return self.uglySide.call('ritual_cute_dom_gradient_attributeRadius')

  @overload(float)
  def setAttributeRadius(self, a: float) -> None:
    """Calls Qt's 'void DomGradient::setAttributeRadius(double a)'."""
    self.uglySide.call('ritual_cute_dom_gradient_setAttributeRadius', a)

  def clearAttributeRadius(self) -> None:
    """Calls Qt's 'void DomGradient::clearAttributeRadius()'."""
    self.uglySide.call('ritual_cute_dom_gradient_clearAttributeRadius')

  def hasAttributeAngle(self) -> bool:
    """Calls Qt's 'bool DomGradient::hasAttributeAngle() const'."""
    return self.uglySide.call('ritual_cute_dom_gradient_hasAttributeAngle')

  def attributeAngle(self) -> float:
    """Calls Qt's 'double DomGradient::attributeAngle() const'."""
    return self.uglySide.call('ritual_cute_dom_gradient_attributeAngle')

  @overload(float)
  def setAttributeAngle(self, a: float) -> None:
    """Calls Qt's 'void DomGradient::setAttributeAngle(double a)'."""
    self.uglySide.call('ritual_cute_dom_gradient_setAttributeAngle', a)

  def clearAttributeAngle(self) -> None:
    """Calls Qt's 'void DomGradient::clearAttributeAngle()'."""
    self.uglySide.call('ritual_cute_dom_gradient_clearAttributeAngle')

  def hasAttributeType(self) -> bool:
    """Calls Qt's 'bool DomGradient::hasAttributeType() const'."""
    return self.uglySide.call('ritual_cute_dom_gradient_hasAttributeType')

  def attributeType(self) -> str:
    """Calls Qt's 'QString DomGradient::attributeType() const'."""
    return self.uglySide.call('ritual_cute_dom_gradient_attributeType')

  @overload(str)
  def setAttributeType(self, a: str) -> None:
    """Calls Qt's 'void DomGradient::setAttributeType(const QString &a)'."""
    self.uglySide.call('ritual_cute_dom_gradient_setAttributeType', a)

  def clearAttributeType(self) -> None:
    """Calls Qt's 'void DomGradient::clearAttributeType()'."""
    self.uglySide.call('ritual_cute_dom_gradient_clearAttributeType')

  def hasAttributeSpread(self) -> bool:
    """Calls Qt's 'bool DomGradient::hasAttributeSpread() const'."""
    return self.uglySide.call('ritual_cute_dom_gradient_hasAttributeSpread')

  def attributeSpread(self) -> str:
    """Calls Qt's 'QString DomGradient::attributeSpread() const'."""
    return self.uglySide.call('ritual_cute_dom_gradient_attributeSpread')

  @overload(str)
  def setAttributeSpread(self, a: str) -> None:
    """
    Calls Qt's 'void DomGradient::setAttributeSpread(const QString &a)'.
    """
    self.uglySide.call('ritual_cute_dom_gradient_setAttributeSpread', a)

  def clearAttributeSpread(self) -> None:
    """Calls Qt's 'void DomGradient::clearAttributeSpread()'."""
    self.uglySide.call('ritual_cute_dom_gradient_clearAttributeSpread')

  def hasAttributeCoordinateMode(self) -> bool:
    """Calls Qt's 'bool DomGradient::hasAttributeCoordinateMode() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_gradient_hasAttributeCoordinateMode')

  def attributeCoordinateMode(self) -> str:
    """Calls Qt's 'QString DomGradient::attributeCoordinateMode() const'."""
    return self.uglySide.call(
        'ritual_cute_dom_gradient_attributeCoordinateMode')

  @overload(str)
  def setAttributeCoordinateMode(self, a: str) -> None:
    """
    Calls Qt's 'void DomGradient::setAttributeCoordinateMode(const
    QString &a)'.
    """
    self.uglySide.call(
        'ritual_cute_dom_gradient_setAttributeCoordinateMode',
        a)

  def clearAttributeCoordinateMode(self) -> None:
    """Calls Qt's 'void DomGradient::clearAttributeCoordinateMode()'."""
    self.uglySide.call(
        'ritual_cute_dom_gradient_clearAttributeCoordinateMode')

  def elementGradientStop(self) -> List[DomGradientStop]:
    """
    Calls Qt's 'QList<DomGradientStop *>
    DomGradient::elementGradientStop() const': the children of the
    element, in their order, which live inside this DomGradient.

    Returns
    -------

    List[DomGradientStop]
      The children.
    """
    from . import DomGradientStop
    return domChildren(
        self,
        DomGradientStop,
        'GradientStop',
        'ritual_cute_dom_gradient_elementGradientStop_count',
        'ritual_cute_dom_gradient_elementGradientStop_at')

  @overload(list)
  @overload(tuple)
  def setElementGradientStop(self, a: Sequence[DomGradientStop]) -> None:
    """
    Calls Qt's 'void DomGradient::setElementGradientStop(const
    QList<DomGradientStop *> &a)': the children of the element are the
    DomGradientStop given, in their order, which this DomGradient owns
    from here on. As in C++, those it held before are not deleted, and
    stay where they are.

    Parameters
    ----------

    a
      Sequence[DomGradientStop]: Each a DomGradientStop the program
      owns.

    Raises
    ------

    TypeError
      None or an object of another class in it.
    ValueError
      A child of a tree already, one holding this DomGradient, or the
      same one twice.
    """
    from . import DomGradientStop
    items = domCheckList(self, a, DomGradientStop, 'setElementGradientStop')
    addresses = [self._addressOf(item, 'DomGradientStop') for item in items]
    array = (ctypes.c_void_p * len(addresses))(*addresses)
    self.uglySide.call(
        'ritual_cute_dom_gradient_setElementGradientStop',
        ctypes.addressof(array),
        len(addresses))
    for item in items:
      domAdopt(self, item, 'GradientStop')
