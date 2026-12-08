"""
DomTabStops binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means DomTabStops to be private: it declares the class in a header it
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
from ..QtCore import QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QXmlStreamReader, QXmlStreamWriter
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']


class DomTabStops(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DomTabStops: a plain Python object standing in front
  of one C++ DomTabStops.

  What exists
  -----------

  Every function of Qt's DomTabStops that has a ritual and that Python can
  call so far, 4 names in all: 'read', 'write', 'elementTabStop',
  'setElementTabStop'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's DomTabStops that Python can read are attributes, 2
  in all: 'm_children', 'm_tabStop'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DomTabStops::~DomTabStops()': the destructor: Python never removes
    a C++ DomTabStops.

  What has no ritual
  ------------------

  4 of the 10 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ DomTabStops is created at the first use, not by
    'DomTabStops(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DomTabStops.
  """

  #  The enums Qt writes inside DomTabStops, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class Child(CuteNum):
    """
    The enum 'DomTabStops::Child' of Qt, with the 1 names Qt gives in it.
    """

    TabStop = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DomTabStops'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DomTabStops, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_children = Field()
  m_tabStop = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_children.GET
  def _getM_children(self) -> int:
    """
    Reads Qt's data member 'uint DomTabStops::m_children'.
    """
    #  reads the data member uint DomTabStops::m_children
    return self.uglySide.call('ritual_get_11DomTabStops10m_children')

  @m_tabStop.GET
  def _getM_tabStop(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList DomTabStops::m_tabStop' in place:
    what it gives stands for the member itself, and a change made through it
    changes this DomTabStops. It keeps this object alive while it is held.
    """
    #  reads the data member QStringList DomTabStops::m_tabStop
    address = self.uglySide.call('ritual_get_11DomTabStops9m_tabStop')
    return QStringList._cuteInside(address, self)

  def elementTabStop(self) -> QStringList:
    """
    Calls Qt's 'QStringList DomTabStops::elementTabStop() const'.

    Qt's own words: https://doc.qt.io/qt-6/domtabstops.html#elementTabStop

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList DomTabStops::elementTabStop() const
    address = self.uglySide.call('ritual_ZNK11DomTabStops14elementTabStopEv')
    return QStringList._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_children.SET
  def _setM_children(self, value: int) -> None:
    """
    Writes Qt's data member 'uint DomTabStops::m_children'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_children', value, int)
    #  writes the data member uint DomTabStops::m_children
    self.uglySide.call('ritual_set_11DomTabStops10m_children', value)

  @m_tabStop.SET
  def _setM_tabStop(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList DomTabStops::m_tabStop'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_tabStop', value, QStringList)
    #  writes the data member QStringList DomTabStops::m_tabStop
    self.uglySide.call(
        'ritual_set_11DomTabStops9m_tabStop', self._valueOf(value),
    )

  @overload(QStringList)
  def setElementTabStop(self, a: QStringList) -> None:
    """
    Calls Qt's 'void DomTabStops::setElementTabStop(const QStringList &a)'.

    Qt's own words: https://doc.qt.io/qt-6/domtabstops.html#setElementTabStop

    Parameters
    ----------

    a : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void DomTabStops::setElementTabStop(const QStringList &a)
    self.uglySide.call(
        'ritual_ZN11DomTabStops17setElementTabStopERK5QListI7QStringE',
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
    Notes what was given, for Qt's 'DomTabStops::DomTabStops()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/domtabstops.html#DomTabStops
    """
    #  DomTabStops::DomTabStops()
    self._noteCreation(DomTabStops, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN11DomTabStopsC1Ev',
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
    Calls Qt's 'void DomTabStops::read(QXmlStreamReader &reader)'.

    Qt's own words: https://doc.qt.io/qt-6/domtabstops.html#read

    Parameters
    ----------

    reader : QXmlStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DomTabStops::read(QXmlStreamReader &reader)
    self.uglySide.call(
        'ritual_ZN11DomTabStops4readER16QXmlStreamReader',
        self._addressOf(reader),
    )

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomTabStops::write(QXmlStreamWriter &writer, const
    QString &tagName) const'.

    Qt's own words: https://doc.qt.io/qt-6/domtabstops.html#write

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tagName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void DomTabStops::write(QXmlStreamWriter &writer, const QString
    #      &tagName) const
    self.uglySide.call(
        'ritual_ZNK11DomTabStops5writeER16QXmlStreamWriterRK7QString',
        self._addressOf(writer), tagName,
    )
