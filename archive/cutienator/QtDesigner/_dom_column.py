"""
DomColumn binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means DomColumn to be private: it declares the class in a header it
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
  from . import DomProperty
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  DomProperty = WAIT['DomProperty']
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']


class DomColumn(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DomColumn: a plain Python object standing in front of
  one C++ DomColumn.

  What exists
  -----------

  Every function of Qt's DomColumn that has a ritual and that Python can call
  so far, 4 names in all: 'read', 'write', 'elementProperty',
  'setElementProperty'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's DomColumn that Python can read are attributes, 2
  in all: 'm_children', 'm_property'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DomColumn::~DomColumn()': the destructor: Python never removes a
    C++ DomColumn.

  What has no ritual
  ------------------

  4 of the 10 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ DomColumn is created at the first use, not by 'DomColumn(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DomColumn.
  """

  #  The enums Qt writes inside DomColumn, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class Child(CuteNum):
    """The enum 'DomColumn::Child' of Qt, with the 1 names Qt gives in it."""

    Property = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DomColumn'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DomColumn, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_children = Field()
  m_property = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_children.GET
  def _getM_children(self) -> int:
    """
    Reads Qt's data member 'uint DomColumn::m_children'.
    """
    #  reads the data member uint DomColumn::m_children
    return self.uglySide.call('ritual_get_9DomColumn10m_children')

  @m_property.GET
  def _getM_property(self) -> QList[DomProperty]:
    """
    Reads Qt's data member 'QList<DomProperty *> DomColumn::m_property' in
    place: what it gives stands for the member itself, and a change made
    through it changes this DomColumn. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<DomProperty *> DomColumn::m_property
    address = self.uglySide.call('ritual_get_9DomColumn10m_property')
    from . import DomProperty
    return QList[DomProperty]._cuteInside(address, self)

  def elementProperty(self) -> QList[DomProperty]:
    """
    Calls Qt's 'QList<DomProperty *> DomColumn::elementProperty() const'.

    Qt's own words: https://doc.qt.io/qt-6/domcolumn.html#elementProperty

    Returns
    -------

    QList[DomProperty]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<DomProperty *> DomColumn::elementProperty() const
    address = self.uglySide.call('ritual_ZNK9DomColumn15elementPropertyEv')
    from . import DomProperty
    return QList[DomProperty]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_children.SET
  def _setM_children(self, value: int) -> None:
    """
    Writes Qt's data member 'uint DomColumn::m_children'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_children', value, int)
    #  writes the data member uint DomColumn::m_children
    self.uglySide.call('ritual_set_9DomColumn10m_children', value)

  @m_property.SET
  def _setM_property(self, value: QList[DomProperty]) -> None:
    """
    Writes Qt's data member 'QList<DomProperty *> DomColumn::m_property'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import DomProperty
    if isinstance(value, (list, tuple)):
      value = QList[DomProperty](value)
    if not isinstance(value, QList[DomProperty]):
      raise TypeException('m_property', value, QList[DomProperty])
    #  writes the data member QList<DomProperty *> DomColumn::m_property
    self.uglySide.call(
        'ritual_set_9DomColumn10m_property', self._valueOf(value),
    )

  @overload(QList[DomProperty])
  def setElementProperty(self, a: QList[DomProperty]) -> None:
    """
    Calls Qt's 'void DomColumn::setElementProperty(const QList<DomProperty *>
    &a)'.

    Qt's own words: https://doc.qt.io/qt-6/domcolumn.html#setElementProperty

    Parameters
    ----------

    a : QList[DomProperty]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void DomColumn::setElementProperty(const QList<DomProperty *> &a)
    self.uglySide.call(
        'ritual_ZN9DomColumn18setElementPropertyERK5QListIP11DomPropertyE',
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
    Notes what was given, for Qt's 'DomColumn::DomColumn()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/domcolumn.html#DomColumn
    """
    #  DomColumn::DomColumn()
    self._noteCreation(DomColumn, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN9DomColumnC1Ev',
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
    Calls Qt's 'void DomColumn::read(QXmlStreamReader &reader)'.

    Qt's own words: https://doc.qt.io/qt-6/domcolumn.html#read

    Parameters
    ----------

    reader : QXmlStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DomColumn::read(QXmlStreamReader &reader)
    self.uglySide.call(
        'ritual_ZN9DomColumn4readER16QXmlStreamReader',
        self._addressOf(reader),
    )

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomColumn::write(QXmlStreamWriter &writer, const QString
    &tagName) const'.

    Qt's own words: https://doc.qt.io/qt-6/domcolumn.html#write

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tagName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void DomColumn::write(QXmlStreamWriter &writer, const QString
    #      &tagName) const
    self.uglySide.call(
        'ritual_ZNK9DomColumn5writeER16QXmlStreamWriterRK7QString',
        self._addressOf(writer), tagName,
    )


#  Qt's 'QList<DomColumn *>': the list of DomColumn, which 'QList[DomColumn]'
#  gives. It is made here, so that there is one as soon as there can be a
#  DomColumn.
QList.createSpecialization(
    DomColumn, 'address',
    make='ritual_list_make_DomColumn_ptr',
    add='ritual_list_add_DomColumn_ptr',
    size='ritual_list_size_DomColumn_ptr',
    at='ritual_list_at_DomColumn_ptr',
    drop='ritual_list_drop_DomColumn_ptr',
)
