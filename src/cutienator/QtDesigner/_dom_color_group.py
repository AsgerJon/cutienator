"""
DomColorGroup binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means DomColorGroup to be private: it declares the class in a header it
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
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QXmlStreamReader, QXmlStreamWriter
  from . import DomColor, DomColorRole
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  DomColor = WAIT['DomColor']
  DomColorRole = WAIT['DomColorRole']
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']


class DomColorGroup(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DomColorGroup: a plain Python object standing in
  front of one C++ DomColorGroup.

  What exists
  -----------

  Every function of Qt's DomColorGroup that has a ritual and that Python can
  call so far, 6 names in all: 'read', 'write', 'elementColorRole',
  'setElementColorRole', 'elementColor', 'setElementColor'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  DomColorGroup that Python can read are attributes, 3 in all: 'm_children',
  'm_colorRole', 'm_color'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DomColorGroup::~DomColorGroup()': the destructor: Python never
    removes a C++ DomColorGroup.

  What has no ritual
  ------------------

  4 of the 12 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ DomColorGroup is created at the first use, not by
    'DomColorGroup(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DomColorGroup.
  """

  #  The enums Qt writes inside DomColorGroup, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Child(CuteNum):
    """
    The enum 'DomColorGroup::Child' of Qt, with the 2 names Qt gives in it.
    """

    ColorRole = Kee[int](1)
    Color = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DomColorGroup'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DomColorGroup, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_children = Field()
  m_colorRole = Field()
  m_color = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_children.GET
  def _getM_children(self) -> int:
    """
    Reads Qt's data member 'uint DomColorGroup::m_children'.
    """
    #  reads the data member uint DomColorGroup::m_children
    return self.uglySide.call('ritual_get_13DomColorGroup10m_children')

  @m_colorRole.GET
  def _getM_colorRole(self) -> QList[DomColorRole]:
    """
    Reads Qt's data member 'QList<DomColorRole *> DomColorGroup::m_colorRole'
    in place: what it gives stands for the member itself, and a change made
    through it changes this DomColorGroup. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<DomColorRole *> DomColorGroup::m_colorRole
    address = self.uglySide.call('ritual_get_13DomColorGroup11m_colorRole')
    from . import DomColorRole
    return QList[DomColorRole]._cuteInside(address, self)

  @m_color.GET
  def _getM_color(self) -> QList[DomColor]:
    """
    Reads Qt's data member 'QList<DomColor *> DomColorGroup::m_color' in
    place: what it gives stands for the member itself, and a change made
    through it changes this DomColorGroup. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<DomColor *> DomColorGroup::m_color
    address = self.uglySide.call('ritual_get_13DomColorGroup7m_color')
    from . import DomColor
    return QList[DomColor]._cuteInside(address, self)

  def elementColorRole(self) -> QList[DomColorRole]:
    """
    Calls Qt's 'QList<DomColorRole *> DomColorGroup::elementColorRole()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domcolorgroup.html#elementColorRole

    Returns
    -------

    QList[DomColorRole]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<DomColorRole *> DomColorGroup::elementColorRole() const
    address = self.uglySide.call(
        'ritual_ZNK13DomColorGroup16elementColorRoleEv',
    )
    from . import DomColorRole
    return QList[DomColorRole]._cuteOwning(address)

  def elementColor(self) -> QList[DomColor]:
    """
    Calls Qt's 'QList<DomColor *> DomColorGroup::elementColor() const'.

    Qt's own words: https://doc.qt.io/qt-6/domcolorgroup.html#elementColor

    Returns
    -------

    QList[DomColor]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<DomColor *> DomColorGroup::elementColor() const
    address = self.uglySide.call('ritual_ZNK13DomColorGroup12elementColorEv')
    from . import DomColor
    return QList[DomColor]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_children.SET
  def _setM_children(self, value: int) -> None:
    """
    Writes Qt's data member 'uint DomColorGroup::m_children'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_children', value, int)
    #  writes the data member uint DomColorGroup::m_children
    self.uglySide.call('ritual_set_13DomColorGroup10m_children', value)

  @m_colorRole.SET
  def _setM_colorRole(self, value: QList[DomColorRole]) -> None:
    """
    Writes Qt's data member 'QList<DomColorRole *>
    DomColorGroup::m_colorRole'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import DomColorRole
    if isinstance(value, (list, tuple)):
      value = QList[DomColorRole](value)
    if not isinstance(value, QList[DomColorRole]):
      raise TypeException('m_colorRole', value, QList[DomColorRole])
    #  writes the data member QList<DomColorRole *>
    #      DomColorGroup::m_colorRole
    self.uglySide.call(
        'ritual_set_13DomColorGroup11m_colorRole', self._valueOf(value),
    )

  @m_color.SET
  def _setM_color(self, value: QList[DomColor]) -> None:
    """
    Writes Qt's data member 'QList<DomColor *> DomColorGroup::m_color'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import DomColor
    if isinstance(value, (list, tuple)):
      value = QList[DomColor](value)
    if not isinstance(value, QList[DomColor]):
      raise TypeException('m_color', value, QList[DomColor])
    #  writes the data member QList<DomColor *> DomColorGroup::m_color
    self.uglySide.call(
        'ritual_set_13DomColorGroup7m_color', self._valueOf(value),
    )

  @overload(QList[DomColorRole])
  def setElementColorRole(self, a: QList[DomColorRole]) -> None:
    """
    Calls Qt's 'void DomColorGroup::setElementColorRole(const
    QList<DomColorRole *> &a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domcolorgroup.html#setElementColorRole

    Parameters
    ----------

    a : QList[DomColorRole]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void DomColorGroup::setElementColorRole(const QList<DomColorRole *>
    #      &a)
    self.uglySide.call(
        'ritual_ZN13DomColorGroup19setElementColorRoleERK5QListIP12DomColor'
        'RoleE',
        self._valueOf(a),
    )

  @overload(QList[DomColor])
  def setElementColor(self, a: QList[DomColor]) -> None:
    """
    Calls Qt's 'void DomColorGroup::setElementColor(const QList<DomColor *>
    &a)'.

    Qt's own words: https://doc.qt.io/qt-6/domcolorgroup.html#setElementColor

    Parameters
    ----------

    a : QList[DomColor]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void DomColorGroup::setElementColor(const QList<DomColor *> &a)
    self.uglySide.call(
        'ritual_ZN13DomColorGroup15setElementColorERK5QListIP8DomColorE',
        self._valueOf(a),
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
    Notes what was given, for Qt's 'DomColorGroup::DomColorGroup()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/domcolorgroup.html#DomColorGroup
    """
    #  DomColorGroup::DomColorGroup()
    self._noteCreation(DomColorGroup, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN13DomColorGroupC1Ev',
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
    Calls Qt's 'void DomColorGroup::read(QXmlStreamReader &reader)'.

    Qt's own words: https://doc.qt.io/qt-6/domcolorgroup.html#read

    Parameters
    ----------

    reader : QXmlStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DomColorGroup::read(QXmlStreamReader &reader)
    self.uglySide.call(
        'ritual_ZN13DomColorGroup4readER16QXmlStreamReader',
        self._addressOf(reader),
    )

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomColorGroup::write(QXmlStreamWriter &writer, const
    QString &tagName) const'.

    Qt's own words: https://doc.qt.io/qt-6/domcolorgroup.html#write

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tagName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void DomColorGroup::write(QXmlStreamWriter &writer, const QString
    #      &tagName) const
    self.uglySide.call(
        'ritual_ZNK13DomColorGroup5writeER16QXmlStreamWriterRK7QString',
        self._addressOf(writer), tagName,
    )
