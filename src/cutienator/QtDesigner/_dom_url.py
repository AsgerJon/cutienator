"""
DomUrl binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means DomUrl to be private: it declares the class in a header it calls
#  private. cutienator does not care. Qt hands objects of the class out all
#  the same, and a class we are handed is a class we have.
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
  from . import DomString
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  DomString = WAIT['DomString']
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class DomUrl(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DomUrl: a plain Python object standing in front of
  one C++ DomUrl.

  What exists
  -----------

  Every function of Qt's DomUrl that has a ritual and that Python can call so
  far, 7 names in all: 'read', 'write', 'elementString', 'takeElementString',
  'setElementString', 'hasElementString', 'clearElementString'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's DomUrl
  that Python can read are attributes, 2 in all: 'm_children', 'm_string';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DomUrl::~DomUrl()': the destructor: Python never removes a C++
    DomUrl.

  What has no ritual
  ------------------

  4 of the 13 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ DomUrl is created at the first use, not by 'DomUrl(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DomUrl.
  """

  #  The enums Qt writes inside DomUrl, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class Child(CuteNum):
    """The enum 'DomUrl::Child' of Qt, with the 1 names Qt gives in it."""

    String = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DomUrl'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DomUrl, each read and written by rituals of its
  #  own. A member that is a value of a class is read in place: what reading
  #  it gives stands for the member itself, so a change made through it
  #  changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_children = Field()
  m_string = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_children.GET
  def _getM_children(self) -> int:
    """
    Reads Qt's data member 'uint DomUrl::m_children'.
    """
    #  reads the data member uint DomUrl::m_children
    return self.uglySide.call('ritual_get_6DomUrl10m_children')

  @m_string.GET
  def _getM_string(self) -> Optional[DomString]:
    """
    Reads Qt's data member 'DomString * DomUrl::m_string'.
    """
    #  reads the data member DomString * DomUrl::m_string
    address = self.uglySide.call('ritual_get_6DomUrl8m_string')
    from . import DomString
    return DomString._cuteAt(address)

  def elementString(self) -> Optional[DomString]:
    """
    Calls Qt's 'DomString *DomUrl::elementString() const'.

    Qt's own words: https://doc.qt.io/qt-6/domurl.html#elementString

    Returns
    -------

    Optional[DomString]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomString *DomUrl::elementString() const
    address = self.uglySide.call('ritual_ZNK6DomUrl13elementStringEv')
    from . import DomString
    return DomString._cuteAt(address)

  def hasElementString(self) -> bool:
    """
    Calls Qt's 'bool DomUrl::hasElementString() const'.

    Qt's own words: https://doc.qt.io/qt-6/domurl.html#hasElementString
    """
    #  bool DomUrl::hasElementString() const
    return self.uglySide.call('ritual_ZNK6DomUrl16hasElementStringEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_children.SET
  def _setM_children(self, value: int) -> None:
    """
    Writes Qt's data member 'uint DomUrl::m_children'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_children', value, int)
    #  writes the data member uint DomUrl::m_children
    self.uglySide.call('ritual_set_6DomUrl10m_children', value)

  @m_string.SET
  def _setM_string(self, value: DomString) -> None:
    """
    Writes Qt's data member 'DomString * DomUrl::m_string'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import DomString
    if not isinstance(value, (DomString, NoneType)):
      raise TypeException('m_string', value, DomString, NoneType)
    #  writes the data member DomString * DomUrl::m_string
    self.uglySide.call('ritual_set_6DomUrl8m_string', self._addressOf(value))

  @overload(DomString)
  @overload(NoneType)
  def setElementString(self, a: Optional[DomString]) -> None:
    """
    Calls Qt's 'void DomUrl::setElementString(DomString *a)'.

    Qt's own words: https://doc.qt.io/qt-6/domurl.html#setElementString

    Parameters
    ----------

    a : Optional[DomString]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DomUrl::setElementString(DomString *a)
    self.uglySide.call(
        'ritual_ZN6DomUrl16setElementStringEP9DomString', self._addressOf(a),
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
    Notes what was given, for Qt's 'DomUrl::DomUrl()', which is called at the
    first use.

    Qt's own words: https://doc.qt.io/qt-6/domurl.html#DomUrl
    """
    #  DomUrl::DomUrl()
    self._noteCreation(DomUrl, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN6DomUrlC1Ev',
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
    Calls Qt's 'void DomUrl::read(QXmlStreamReader &reader)'.

    Qt's own words: https://doc.qt.io/qt-6/domurl.html#read

    Parameters
    ----------

    reader : QXmlStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DomUrl::read(QXmlStreamReader &reader)
    self.uglySide.call(
        'ritual_ZN6DomUrl4readER16QXmlStreamReader', self._addressOf(reader),
    )

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomUrl::write(QXmlStreamWriter &writer, const QString
    &tagName) const'.

    Qt's own words: https://doc.qt.io/qt-6/domurl.html#write

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tagName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void DomUrl::write(QXmlStreamWriter &writer, const QString &tagName)
    #      const
    self.uglySide.call(
        'ritual_ZNK6DomUrl5writeER16QXmlStreamWriterRK7QString',
        self._addressOf(writer), tagName,
    )

  def takeElementString(self) -> Optional[DomString]:
    """
    Calls Qt's 'DomString *DomUrl::takeElementString()'.

    Qt's own words: https://doc.qt.io/qt-6/domurl.html#takeElementString

    Returns
    -------

    Optional[DomString]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DomString *DomUrl::takeElementString()
    address = self.uglySide.call('ritual_ZN6DomUrl17takeElementStringEv')
    from . import DomString
    return DomString._cuteAt(address)

  def clearElementString(self) -> None:
    """
    Calls Qt's 'void DomUrl::clearElementString()'.

    Qt's own words: https://doc.qt.io/qt-6/domurl.html#clearElementString
    """
    #  void DomUrl::clearElementString()
    self.uglySide.call('ritual_ZN6DomUrl18clearElementStringEv')
