"""
DomResources binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means DomResources to be private: it declares the class in a header it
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
  from . import DomResource
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  DomResource = WAIT['DomResource']
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']


class DomResources(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DomResources: a plain Python object standing in front
  of one C++ DomResources.

  What exists
  -----------

  Every function of Qt's DomResources that has a ritual and that Python can
  call so far, 8 names in all: 'read', 'write', 'hasAttributeName',
  'attributeName', 'setAttributeName', 'clearAttributeName',
  'elementInclude', 'setElementInclude'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's DomResources that Python can
  read are attributes, 4 in all: 'm_attr_name', 'm_has_attr_name',
  'm_children', 'm_include'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DomResources::~DomResources()': the destructor: Python never
    removes a C++ DomResources.

  What has no ritual
  ------------------

  4 of the 14 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ DomResources is created at the first use, not by
    'DomResources(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DomResources.
  """

  #  The enums Qt writes inside DomResources, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class Child(CuteNum):
    """
    The enum 'DomResources::Child' of Qt, with the 1 names Qt gives in it.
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
  __qt_class__ = 'DomResources'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DomResources, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_attr_name = Field()
  m_has_attr_name = Field()
  m_children = Field()
  m_include = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_attr_name.GET
  def _getM_attr_name(self) -> str:
    """
    Reads Qt's data member 'QString DomResources::m_attr_name'.
    """
    #  reads the data member QString DomResources::m_attr_name
    return self.uglySide.call('ritual_get_12DomResources11m_attr_name')

  @m_has_attr_name.GET
  def _getM_has_attr_name(self) -> bool:
    """
    Reads Qt's data member 'bool DomResources::m_has_attr_name'.
    """
    #  reads the data member bool DomResources::m_has_attr_name
    return self.uglySide.call('ritual_get_12DomResources15m_has_attr_name')

  @m_children.GET
  def _getM_children(self) -> int:
    """
    Reads Qt's data member 'uint DomResources::m_children'.
    """
    #  reads the data member uint DomResources::m_children
    return self.uglySide.call('ritual_get_12DomResources10m_children')

  @m_include.GET
  def _getM_include(self) -> QList[DomResource]:
    """
    Reads Qt's data member 'QList<DomResource *> DomResources::m_include' in
    place: what it gives stands for the member itself, and a change made
    through it changes this DomResources. It keeps this object alive while it
    is held.
    """
    #  reads the data member QList<DomResource *> DomResources::m_include
    address = self.uglySide.call('ritual_get_12DomResources9m_include')
    from . import DomResource
    return QList[DomResource]._cuteInside(address, self)

  def hasAttributeName(self) -> bool:
    """
    Calls Qt's 'bool DomResources::hasAttributeName() const'.

    Qt's own words: https://doc.qt.io/qt-6/domresources.html#hasAttributeName
    """
    #  bool DomResources::hasAttributeName() const
    return self.uglySide.call('ritual_ZNK12DomResources16hasAttributeNameEv')

  def attributeName(self) -> str:
    """
    Calls Qt's 'QString DomResources::attributeName() const'.

    Qt's own words: https://doc.qt.io/qt-6/domresources.html#attributeName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString DomResources::attributeName() const
    return self.uglySide.call('ritual_ZNK12DomResources13attributeNameEv')

  def elementInclude(self) -> QList[DomResource]:
    """
    Calls Qt's 'QList<DomResource *> DomResources::elementInclude() const'.

    Qt's own words: https://doc.qt.io/qt-6/domresources.html#elementInclude

    Returns
    -------

    QList[DomResource]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<DomResource *> DomResources::elementInclude() const
    address = self.uglySide.call(
        'ritual_ZNK12DomResources14elementIncludeEv',
    )
    from . import DomResource
    return QList[DomResource]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_attr_name.SET
  def _setM_attr_name(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DomResources::m_attr_name'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_attr_name', value, str)
    #  writes the data member QString DomResources::m_attr_name
    self.uglySide.call('ritual_set_12DomResources11m_attr_name', value)

  @m_has_attr_name.SET
  def _setM_has_attr_name(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DomResources::m_has_attr_name'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_has_attr_name', value, bool)
    #  writes the data member bool DomResources::m_has_attr_name
    self.uglySide.call('ritual_set_12DomResources15m_has_attr_name', value)

  @m_children.SET
  def _setM_children(self, value: int) -> None:
    """
    Writes Qt's data member 'uint DomResources::m_children'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_children', value, int)
    #  writes the data member uint DomResources::m_children
    self.uglySide.call('ritual_set_12DomResources10m_children', value)

  @m_include.SET
  def _setM_include(self, value: QList[DomResource]) -> None:
    """
    Writes Qt's data member 'QList<DomResource *> DomResources::m_include'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import DomResource
    if isinstance(value, (list, tuple)):
      value = QList[DomResource](value)
    if not isinstance(value, QList[DomResource]):
      raise TypeException('m_include', value, QList[DomResource])
    #  writes the data member QList<DomResource *> DomResources::m_include
    self.uglySide.call(
        'ritual_set_12DomResources9m_include', self._valueOf(value),
    )

  @overload(str)
  def setAttributeName(self, a: str) -> None:
    """
    Calls Qt's 'void DomResources::setAttributeName(const QString &a)'.

    Qt's own words: https://doc.qt.io/qt-6/domresources.html#setAttributeName

    Parameters
    ----------

    a : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void DomResources::setAttributeName(const QString &a)
    self.uglySide.call(
        'ritual_ZN12DomResources16setAttributeNameERK7QString', a,
    )

  @overload(QList[DomResource])
  def setElementInclude(self, a: QList[DomResource]) -> None:
    """
    Calls Qt's 'void DomResources::setElementInclude(const QList<DomResource
    *> &a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresources.html#setElementInclude

    Parameters
    ----------

    a : QList[DomResource]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void DomResources::setElementInclude(const QList<DomResource *> &a)
    self.uglySide.call(
        'ritual_ZN12DomResources17setElementIncludeERK5QListIP11DomResource'
        'E',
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
    Notes what was given, for Qt's 'DomResources::DomResources()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/domresources.html#DomResources
    """
    #  DomResources::DomResources()
    self._noteCreation(DomResources, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN12DomResourcesC1Ev',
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
    Calls Qt's 'void DomResources::read(QXmlStreamReader &reader)'.

    Qt's own words: https://doc.qt.io/qt-6/domresources.html#read

    Parameters
    ----------

    reader : QXmlStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DomResources::read(QXmlStreamReader &reader)
    self.uglySide.call(
        'ritual_ZN12DomResources4readER16QXmlStreamReader',
        self._addressOf(reader),
    )

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomResources::write(QXmlStreamWriter &writer, const
    QString &tagName) const'.

    Qt's own words: https://doc.qt.io/qt-6/domresources.html#write

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tagName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void DomResources::write(QXmlStreamWriter &writer, const QString
    #      &tagName) const
    self.uglySide.call(
        'ritual_ZNK12DomResources5writeER16QXmlStreamWriterRK7QString',
        self._addressOf(writer), tagName,
    )

  def clearAttributeName(self) -> None:
    """
    Calls Qt's 'void DomResources::clearAttributeName()'.

    Qt's own words:
    https://doc.qt.io/qt-6/domresources.html#clearAttributeName
    """
    #  void DomResources::clearAttributeName()
    self.uglySide.call('ritual_ZN12DomResources18clearAttributeNameEv')
