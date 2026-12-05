"""
DomIncludes binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means DomIncludes to be private: it declares the class in a header it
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
  from . import DomInclude
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  DomInclude = WAIT['DomInclude']
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']


class DomIncludes(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DomIncludes: a plain Python object standing in front
  of one C++ DomIncludes.

  What exists
  -----------

  Every function of Qt's DomIncludes that has a ritual and that Python can
  call so far, 4 names in all: 'read', 'write', 'elementInclude',
  'setElementInclude'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's DomIncludes that Python can read are attributes, 2
  in all: 'm_children', 'm_include'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DomIncludes::~DomIncludes()': the destructor: Python never removes
    a C++ DomIncludes.

  What has no ritual
  ------------------

  4 of the 10 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ DomIncludes is created at the first use, not by
    'DomIncludes(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DomIncludes.
  """

  #  The enums Qt writes inside DomIncludes, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class Child(CuteNum):
    """
    The enum 'DomIncludes::Child' of Qt, with the 1 names Qt gives in it.
    """

    Include = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DomIncludes'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DomIncludes, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_children = Field()
  m_include = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_children.GET
  def _getM_children(self) -> int:
    """
    Reads Qt's data member 'uint DomIncludes::m_children'.
    """
    #  reads the data member uint DomIncludes::m_children
    return self.uglySide.call('ritual_get_11DomIncludes10m_children')

  @m_include.GET
  def _getM_include(self) -> QList[DomInclude]:
    """
    Reads Qt's data member 'QList<DomInclude *> DomIncludes::m_include' in
    place: what it gives stands for the member itself, and a change made
    through it changes this DomIncludes. It keeps this object alive while it
    is held.
    """
    #  reads the data member QList<DomInclude *> DomIncludes::m_include
    address = self.uglySide.call('ritual_get_11DomIncludes9m_include')
    from . import DomInclude
    return QList[DomInclude]._cuteInside(address, self)

  def elementInclude(self) -> QList[DomInclude]:
    """
    Calls Qt's 'QList<DomInclude *> DomIncludes::elementInclude() const'.

    Qt's own words: https://doc.qt.io/qt-6/domincludes.html#elementInclude

    Returns
    -------

    QList[DomInclude]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<DomInclude *> DomIncludes::elementInclude() const
    address = self.uglySide.call('ritual_ZNK11DomIncludes14elementIncludeEv')
    from . import DomInclude
    return QList[DomInclude]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_children.SET
  def _setM_children(self, value: int) -> None:
    """
    Writes Qt's data member 'uint DomIncludes::m_children'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_children', value, int)
    #  writes the data member uint DomIncludes::m_children
    self.uglySide.call('ritual_set_11DomIncludes10m_children', value)

  @m_include.SET
  def _setM_include(self, value: QList[DomInclude]) -> None:
    """
    Writes Qt's data member 'QList<DomInclude *> DomIncludes::m_include'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import DomInclude
    if isinstance(value, (list, tuple)):
      value = QList[DomInclude](value)
    if not isinstance(value, QList[DomInclude]):
      raise TypeException('m_include', value, QList[DomInclude])
    #  writes the data member QList<DomInclude *> DomIncludes::m_include
    self.uglySide.call(
        'ritual_set_11DomIncludes9m_include', self._valueOf(value),
    )

  @overload(QList[DomInclude])
  def setElementInclude(self, a: QList[DomInclude]) -> None:
    """
    Calls Qt's 'void DomIncludes::setElementInclude(const QList<DomInclude *>
    &a)'.

    Qt's own words: https://doc.qt.io/qt-6/domincludes.html#setElementInclude

    Parameters
    ----------

    a : QList[DomInclude]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void DomIncludes::setElementInclude(const QList<DomInclude *> &a)
    self.uglySide.call(
        'ritual_ZN11DomIncludes17setElementIncludeERK5QListIP10DomIncludeE',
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
    Notes what was given, for Qt's 'DomIncludes::DomIncludes()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/domincludes.html#DomIncludes
    """
    #  DomIncludes::DomIncludes()
    self._noteCreation(DomIncludes, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN11DomIncludesC1Ev',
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
    Calls Qt's 'void DomIncludes::read(QXmlStreamReader &reader)'.

    Qt's own words: https://doc.qt.io/qt-6/domincludes.html#read

    Parameters
    ----------

    reader : QXmlStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DomIncludes::read(QXmlStreamReader &reader)
    self.uglySide.call(
        'ritual_ZN11DomIncludes4readER16QXmlStreamReader',
        self._addressOf(reader),
    )

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomIncludes::write(QXmlStreamWriter &writer, const
    QString &tagName) const'.

    Qt's own words: https://doc.qt.io/qt-6/domincludes.html#write

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tagName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void DomIncludes::write(QXmlStreamWriter &writer, const QString
    #      &tagName) const
    self.uglySide.call(
        'ritual_ZNK11DomIncludes5writeER16QXmlStreamWriterRK7QString',
        self._addressOf(writer), tagName,
    )
