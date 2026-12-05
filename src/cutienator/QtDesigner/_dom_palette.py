"""
DomPalette binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means DomPalette to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QXmlStreamReader, QXmlStreamWriter
  from . import DomColorGroup
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  DomColorGroup = WAIT['DomColorGroup']
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class DomPalette(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DomPalette: a plain Python object standing in front
  of one C++ DomPalette.

  What exists
  -----------

  Every function of Qt's DomPalette that has a ritual and that Python can
  call so far, 17 names in all: 'read', 'write', 'elementActive',
  'takeElementActive', 'setElementActive', 'hasElementActive',
  'clearElementActive', 'elementInactive', 'takeElementInactive',
  'setElementInactive', 'hasElementInactive', 'clearElementInactive',
  'elementDisabled', 'takeElementDisabled', 'setElementDisabled',
  'hasElementDisabled', 'clearElementDisabled'. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's DomPalette that Python
  can read are attributes, 4 in all: 'm_children', 'm_active', 'm_inactive',
  'm_disabled'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DomPalette::~DomPalette()': the destructor: Python never removes a
    C++ DomPalette.

  What has no ritual
  ------------------

  4 of the 23 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ DomPalette is created at the first use, not by 'DomPalette(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DomPalette.
  """

  #  The enums Qt writes inside DomPalette, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class Child(CuteNum):
    """
    The enum 'DomPalette::Child' of Qt, with the 3 names Qt gives in it.
    """

    Active = Kee[int](1)
    Inactive = Kee[int](2)
    Disabled = Kee[int](4)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DomPalette'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DomPalette, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_children = Field()
  m_active = Field()
  m_inactive = Field()
  m_disabled = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_children.GET
  def _getM_children(self) -> int:
    """
    Reads Qt's data member 'uint DomPalette::m_children'.
    """
    #  reads the data member uint DomPalette::m_children
    return self.uglySide.call('ritual_get_10DomPalette10m_children')

  @m_active.GET
  def _getM_active(self) -> Optional[DomColorGroup]:
    """
    Reads Qt's data member 'DomColorGroup * DomPalette::m_active'.
    """
    #  reads the data member DomColorGroup * DomPalette::m_active
    address = self.uglySide.call('ritual_get_10DomPalette8m_active')
    from . import DomColorGroup
    return DomColorGroup._cuteAt(address)

  @m_inactive.GET
  def _getM_inactive(self) -> Optional[DomColorGroup]:
    """
    Reads Qt's data member 'DomColorGroup * DomPalette::m_inactive'.
    """
    #  reads the data member DomColorGroup * DomPalette::m_inactive
    address = self.uglySide.call('ritual_get_10DomPalette10m_inactive')
    from . import DomColorGroup
    return DomColorGroup._cuteAt(address)

  @m_disabled.GET
  def _getM_disabled(self) -> Optional[DomColorGroup]:
    """
    Reads Qt's data member 'DomColorGroup * DomPalette::m_disabled'.
    """
    #  reads the data member DomColorGroup * DomPalette::m_disabled
    address = self.uglySide.call('ritual_get_10DomPalette10m_disabled')
    from . import DomColorGroup
    return DomColorGroup._cuteAt(address)

  def elementActive(self) -> Optional[DomColorGroup]:
    """
    Calls Qt's 'DomColorGroup *DomPalette::elementActive() const'.

    Qt's own words: https://doc.qt.io/qt-6/dompalette.html#elementActive

    Returns
    -------

    Optional[DomColorGroup]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomColorGroup *DomPalette::elementActive() const
    address = self.uglySide.call('ritual_ZNK10DomPalette13elementActiveEv')
    from . import DomColorGroup
    return DomColorGroup._cuteAt(address)

  def hasElementActive(self) -> bool:
    """
    Calls Qt's 'bool DomPalette::hasElementActive() const'.

    Qt's own words: https://doc.qt.io/qt-6/dompalette.html#hasElementActive
    """
    #  bool DomPalette::hasElementActive() const
    return self.uglySide.call('ritual_ZNK10DomPalette16hasElementActiveEv')

  def elementInactive(self) -> Optional[DomColorGroup]:
    """
    Calls Qt's 'DomColorGroup *DomPalette::elementInactive() const'.

    Qt's own words: https://doc.qt.io/qt-6/dompalette.html#elementInactive

    Returns
    -------

    Optional[DomColorGroup]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomColorGroup *DomPalette::elementInactive() const
    address = self.uglySide.call('ritual_ZNK10DomPalette15elementInactiveEv')
    from . import DomColorGroup
    return DomColorGroup._cuteAt(address)

  def hasElementInactive(self) -> bool:
    """
    Calls Qt's 'bool DomPalette::hasElementInactive() const'.

    Qt's own words: https://doc.qt.io/qt-6/dompalette.html#hasElementInactive
    """
    #  bool DomPalette::hasElementInactive() const
    return self.uglySide.call('ritual_ZNK10DomPalette18hasElementInactiveEv')

  def elementDisabled(self) -> Optional[DomColorGroup]:
    """
    Calls Qt's 'DomColorGroup *DomPalette::elementDisabled() const'.

    Qt's own words: https://doc.qt.io/qt-6/dompalette.html#elementDisabled

    Returns
    -------

    Optional[DomColorGroup]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomColorGroup *DomPalette::elementDisabled() const
    address = self.uglySide.call('ritual_ZNK10DomPalette15elementDisabledEv')
    from . import DomColorGroup
    return DomColorGroup._cuteAt(address)

  def hasElementDisabled(self) -> bool:
    """
    Calls Qt's 'bool DomPalette::hasElementDisabled() const'.

    Qt's own words: https://doc.qt.io/qt-6/dompalette.html#hasElementDisabled
    """
    #  bool DomPalette::hasElementDisabled() const
    return self.uglySide.call('ritual_ZNK10DomPalette18hasElementDisabledEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_children.SET
  def _setM_children(self, value: int) -> None:
    """
    Writes Qt's data member 'uint DomPalette::m_children'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_children', value, int)
    #  writes the data member uint DomPalette::m_children
    self.uglySide.call('ritual_set_10DomPalette10m_children', value)

  @m_active.SET
  def _setM_active(self, value: DomColorGroup) -> None:
    """
    Writes Qt's data member 'DomColorGroup * DomPalette::m_active'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import DomColorGroup
    if not isinstance(value, (DomColorGroup, NoneType)):
      raise TypeException('m_active', value, DomColorGroup, NoneType)
    #  writes the data member DomColorGroup * DomPalette::m_active
    self.uglySide.call(
        'ritual_set_10DomPalette8m_active', self._addressOf(value),
    )

  @m_inactive.SET
  def _setM_inactive(self, value: DomColorGroup) -> None:
    """
    Writes Qt's data member 'DomColorGroup * DomPalette::m_inactive'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import DomColorGroup
    if not isinstance(value, (DomColorGroup, NoneType)):
      raise TypeException('m_inactive', value, DomColorGroup, NoneType)
    #  writes the data member DomColorGroup * DomPalette::m_inactive
    self.uglySide.call(
        'ritual_set_10DomPalette10m_inactive', self._addressOf(value),
    )

  @m_disabled.SET
  def _setM_disabled(self, value: DomColorGroup) -> None:
    """
    Writes Qt's data member 'DomColorGroup * DomPalette::m_disabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import DomColorGroup
    if not isinstance(value, (DomColorGroup, NoneType)):
      raise TypeException('m_disabled', value, DomColorGroup, NoneType)
    #  writes the data member DomColorGroup * DomPalette::m_disabled
    self.uglySide.call(
        'ritual_set_10DomPalette10m_disabled', self._addressOf(value),
    )

  @overload(DomColorGroup)
  @overload(NoneType)
  def setElementActive(self, a: Optional[DomColorGroup]) -> None:
    """
    Calls Qt's 'void DomPalette::setElementActive(DomColorGroup *a)'.

    Qt's own words: https://doc.qt.io/qt-6/dompalette.html#setElementActive

    Parameters
    ----------

    a : Optional[DomColorGroup]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DomPalette::setElementActive(DomColorGroup *a)
    self.uglySide.call(
        'ritual_ZN10DomPalette16setElementActiveEP13DomColorGroup',
        self._addressOf(a),
    )

  @overload(DomColorGroup)
  @overload(NoneType)
  def setElementInactive(self, a: Optional[DomColorGroup]) -> None:
    """
    Calls Qt's 'void DomPalette::setElementInactive(DomColorGroup *a)'.

    Qt's own words: https://doc.qt.io/qt-6/dompalette.html#setElementInactive

    Parameters
    ----------

    a : Optional[DomColorGroup]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DomPalette::setElementInactive(DomColorGroup *a)
    self.uglySide.call(
        'ritual_ZN10DomPalette18setElementInactiveEP13DomColorGroup',
        self._addressOf(a),
    )

  @overload(DomColorGroup)
  @overload(NoneType)
  def setElementDisabled(self, a: Optional[DomColorGroup]) -> None:
    """
    Calls Qt's 'void DomPalette::setElementDisabled(DomColorGroup *a)'.

    Qt's own words: https://doc.qt.io/qt-6/dompalette.html#setElementDisabled

    Parameters
    ----------

    a : Optional[DomColorGroup]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DomPalette::setElementDisabled(DomColorGroup *a)
    self.uglySide.call(
        'ritual_ZN10DomPalette18setElementDisabledEP13DomColorGroup',
        self._addressOf(a),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'DomPalette::DomPalette()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/dompalette.html#DomPalette
    """
    #  DomPalette::DomPalette()
    self._noteCreation(DomPalette, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN10DomPaletteC1Ev',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QXmlStreamReader)
  def read(self, reader: QXmlStreamReader) -> None:
    """
    Calls Qt's 'void DomPalette::read(QXmlStreamReader &reader)'.

    Qt's own words: https://doc.qt.io/qt-6/dompalette.html#read

    Parameters
    ----------

    reader : QXmlStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DomPalette::read(QXmlStreamReader &reader)
    self.uglySide.call(
        'ritual_ZN10DomPalette4readER16QXmlStreamReader',
        self._addressOf(reader),
    )

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomPalette::write(QXmlStreamWriter &writer, const
    QString &tagName) const'.

    Qt's own words: https://doc.qt.io/qt-6/dompalette.html#write

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tagName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void DomPalette::write(QXmlStreamWriter &writer, const QString
    #      &tagName) const
    self.uglySide.call(
        'ritual_ZNK10DomPalette5writeER16QXmlStreamWriterRK7QString',
        self._addressOf(writer), tagName,
    )

  def takeElementActive(self) -> Optional[DomColorGroup]:
    """
    Calls Qt's 'DomColorGroup *DomPalette::takeElementActive()'.

    Qt's own words: https://doc.qt.io/qt-6/dompalette.html#takeElementActive

    Returns
    -------

    Optional[DomColorGroup]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomColorGroup *DomPalette::takeElementActive()
    address = self.uglySide.call(
        'ritual_ZN10DomPalette17takeElementActiveEv',
    )
    from . import DomColorGroup
    return DomColorGroup._cuteAt(address)

  def clearElementActive(self) -> None:
    """
    Calls Qt's 'void DomPalette::clearElementActive()'.

    Qt's own words: https://doc.qt.io/qt-6/dompalette.html#clearElementActive
    """
    #  void DomPalette::clearElementActive()
    self.uglySide.call('ritual_ZN10DomPalette18clearElementActiveEv')

  def takeElementInactive(self) -> Optional[DomColorGroup]:
    """
    Calls Qt's 'DomColorGroup *DomPalette::takeElementInactive()'.

    Qt's own words:
    https://doc.qt.io/qt-6/dompalette.html#takeElementInactive

    Returns
    -------

    Optional[DomColorGroup]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomColorGroup *DomPalette::takeElementInactive()
    address = self.uglySide.call(
        'ritual_ZN10DomPalette19takeElementInactiveEv',
    )
    from . import DomColorGroup
    return DomColorGroup._cuteAt(address)

  def clearElementInactive(self) -> None:
    """
    Calls Qt's 'void DomPalette::clearElementInactive()'.

    Qt's own words:
    https://doc.qt.io/qt-6/dompalette.html#clearElementInactive
    """
    #  void DomPalette::clearElementInactive()
    self.uglySide.call('ritual_ZN10DomPalette20clearElementInactiveEv')

  def takeElementDisabled(self) -> Optional[DomColorGroup]:
    """
    Calls Qt's 'DomColorGroup *DomPalette::takeElementDisabled()'.

    Qt's own words:
    https://doc.qt.io/qt-6/dompalette.html#takeElementDisabled

    Returns
    -------

    Optional[DomColorGroup]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomColorGroup *DomPalette::takeElementDisabled()
    address = self.uglySide.call(
        'ritual_ZN10DomPalette19takeElementDisabledEv',
    )
    from . import DomColorGroup
    return DomColorGroup._cuteAt(address)

  def clearElementDisabled(self) -> None:
    """
    Calls Qt's 'void DomPalette::clearElementDisabled()'.

    Qt's own words:
    https://doc.qt.io/qt-6/dompalette.html#clearElementDisabled
    """
    #  void DomPalette::clearElementDisabled()
    self.uglySide.call('ritual_ZN10DomPalette20clearElementDisabledEv')
