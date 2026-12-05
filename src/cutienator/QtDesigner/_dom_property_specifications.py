"""
DomPropertySpecifications binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means DomPropertySpecifications to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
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
  from . import DomPropertyToolTip, DomStringPropertySpecification
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  DomPropertyToolTip = WAIT['DomPropertyToolTip']
  DomStringPropertySpecification = WAIT['DomStringPropertySpecification']
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']


class DomPropertySpecifications(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DomPropertySpecifications: a plain Python object
  standing in front of one C++ DomPropertySpecifications.

  What exists
  -----------

  Every function of Qt's DomPropertySpecifications that has a ritual and that
  Python can call so far, 6 names in all: 'read', 'write', 'elementTooltip',
  'setElementTooltip', 'elementStringpropertyspecification',
  'setElementStringpropertyspecification'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's DomPropertySpecifications
  that Python can read are attributes, 3 in all: 'm_children', 'm_tooltip',
  'm_stringpropertyspecification'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DomPropertySpecifications::~DomPropertySpecifications()': the
    destructor: Python never removes a C++ DomPropertySpecifications.

  What has no ritual
  ------------------

  4 of the 12 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ DomPropertySpecifications is created at the first use, not by
    'DomPropertySpecifications(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DomPropertySpecifications.
  """

  #  The enums Qt writes inside DomPropertySpecifications, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class Child(CuteNum):
    """
    The enum 'DomPropertySpecifications::Child' of Qt, with the 2 names Qt
    gives in it.
    """

    Tooltip = Kee[int](1)
    Stringpropertyspecification = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DomPropertySpecifications'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DomPropertySpecifications, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_children = Field()
  m_tooltip = Field()
  m_stringpropertyspecification = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_children.GET
  def _getM_children(self) -> int:
    """
    Reads Qt's data member 'uint DomPropertySpecifications::m_children'.
    """
    #  reads the data member uint DomPropertySpecifications::m_children
    return self.uglySide.call(
        'ritual_get_25DomPropertySpecifications10m_children',
    )

  @m_tooltip.GET
  def _getM_tooltip(self) -> QList[DomPropertyToolTip]:
    """
    Reads Qt's data member 'QList<DomPropertyToolTip *>
    DomPropertySpecifications::m_tooltip' in place: what it gives stands for
    the member itself, and a change made through it changes this
    DomPropertySpecifications. It keeps this object alive while it is held.
    """
    #  reads the data member QList<DomPropertyToolTip *>
    #      DomPropertySpecifications::m_tooltip
    address = self.uglySide.call(
        'ritual_get_25DomPropertySpecifications9m_tooltip',
    )
    from . import DomPropertyToolTip
    return QList[DomPropertyToolTip]._cuteInside(address, self)

  @m_stringpropertyspecification.GET
  def _getM_stringpropertyspecification(
      self,
  ) -> QList[DomStringPropertySpecification]:
    """
    Reads Qt's data member 'QList<DomStringPropertySpecification *>
    DomPropertySpecifications::m_stringpropertyspecification' in place: what
    it gives stands for the member itself, and a change made through it
    changes this DomPropertySpecifications. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<DomStringPropertySpecification *>
    #      DomPropertySpecifications::m_stringpropertyspecification
    address = self.uglySide.call(
        'ritual_get_25DomPropertySpecifications29m_stringpropertyspecificat'
        'ion',
    )
    from . import DomStringPropertySpecification
    return QList[DomStringPropertySpecification]._cuteInside(address, self)

  def elementTooltip(self) -> QList[DomPropertyToolTip]:
    """
    Calls Qt's 'QList<DomPropertyToolTip *>
    DomPropertySpecifications::elementTooltip() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/dompropertyspecifications.html#elementTooltip

    Returns
    -------

    QList[DomPropertyToolTip]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<DomPropertyToolTip *>
    #      DomPropertySpecifications::elementTooltip() const
    address = self.uglySide.call(
        'ritual_ZNK25DomPropertySpecifications14elementTooltipEv',
    )
    from . import DomPropertyToolTip
    return QList[DomPropertyToolTip]._cuteOwning(address)

  def elementStringpropertyspecification(
      self,
  ) -> QList[DomStringPropertySpecification]:
    """
    Calls Qt's 'QList<DomStringPropertySpecification *>
    DomPropertySpecifications::elementStringpropertyspecification() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/dompropertyspecifications.html

    Returns
    -------

    QList[DomStringPropertySpecification]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<DomStringPropertySpecification *>
    #      DomPropertySpecifications::elementStringpropertyspecification()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK25DomPropertySpecifications34elementStringpropertyspecif'
        'icationEv',
    )
    from . import DomStringPropertySpecification
    return QList[DomStringPropertySpecification]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_children.SET
  def _setM_children(self, value: int) -> None:
    """
    Writes Qt's data member 'uint DomPropertySpecifications::m_children'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_children', value, int)
    #  writes the data member uint DomPropertySpecifications::m_children
    self.uglySide.call(
        'ritual_set_25DomPropertySpecifications10m_children', value,
    )

  @m_tooltip.SET
  def _setM_tooltip(self, value: QList[DomPropertyToolTip]) -> None:
    """
    Writes Qt's data member 'QList<DomPropertyToolTip *>
    DomPropertySpecifications::m_tooltip'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import DomPropertyToolTip
    if isinstance(value, (list, tuple)):
      value = QList[DomPropertyToolTip](value)
    if not isinstance(value, QList[DomPropertyToolTip]):
      raise TypeException('m_tooltip', value, QList[DomPropertyToolTip])
    #  writes the data member QList<DomPropertyToolTip *>
    #      DomPropertySpecifications::m_tooltip
    self.uglySide.call(
        'ritual_set_25DomPropertySpecifications9m_tooltip',
        self._valueOf(value),
    )

  @m_stringpropertyspecification.SET
  def _setM_stringpropertyspecification(
      self,
      value: QList[DomStringPropertySpecification],
  ) -> None:
    """
    Writes Qt's data member 'QList<DomStringPropertySpecification *>
    DomPropertySpecifications::m_stringpropertyspecification'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import DomStringPropertySpecification
    if isinstance(value, (list, tuple)):
      value = QList[DomStringPropertySpecification](value)
    if not isinstance(value, QList[DomStringPropertySpecification]):
      raise TypeException(
          'm_stringpropertyspecification', value, QList[DomStringPropertySpecification])
    #  writes the data member QList<DomStringPropertySpecification *>
    #      DomPropertySpecifications::m_stringpropertyspecification
    self.uglySide.call(
        'ritual_set_25DomPropertySpecifications29m_stringpropertyspecificat'
        'ion',
        self._valueOf(value),
    )

  @overload(QList[DomPropertyToolTip])
  def setElementTooltip(self, a: QList[DomPropertyToolTip]) -> None:
    """
    Calls Qt's 'void DomPropertySpecifications::setElementTooltip(const
    QList<DomPropertyToolTip *> &a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/dompropertyspecifications.html#setElementTooltip

    Parameters
    ----------

    a : QList[DomPropertyToolTip]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void DomPropertySpecifications::setElementTooltip(const
    #      QList<DomPropertyToolTip *> &a)
    self.uglySide.call(
        'ritual_ZN25DomPropertySpecifications17setElementTooltipERK5QListIP'
        '18DomPropertyToolTipE',
        self._valueOf(a),
    )

  @overload(QList[DomStringPropertySpecification])
  def setElementStringpropertyspecification(
      self,
      a: QList[DomStringPropertySpecification],
  ) -> None:
    """
    Calls Qt's 'void
    DomPropertySpecifications::setElementStringpropertyspecification(const
    QList<DomStringPropertySpecification *> &a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/dompropertyspecifications.html

    Parameters
    ----------

    a : QList[DomStringPropertySpecification]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void DomPropertySpecifications::setElementStringpropertyspecification(
    #      const QList<DomStringPropertySpecification *> &a)
    self.uglySide.call(
        'ritual_ZN25DomPropertySpecifications37setElementStringpropertyspec'
        'ificationERK5QListIP30DomStringPropertySpecificationE',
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
    Notes what was given, for Qt's
    'DomPropertySpecifications::DomPropertySpecifications()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/dompropertyspecifications.html
    """
    #  DomPropertySpecifications::DomPropertySpecifications()
    self._noteCreation(DomPropertySpecifications, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN25DomPropertySpecificationsC1Ev',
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
    Calls Qt's 'void DomPropertySpecifications::read(QXmlStreamReader
    &reader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/dompropertyspecifications.html#read

    Parameters
    ----------

    reader : QXmlStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DomPropertySpecifications::read(QXmlStreamReader &reader)
    self.uglySide.call(
        'ritual_ZN25DomPropertySpecifications4readER16QXmlStreamReader',
        self._addressOf(reader),
    )

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomPropertySpecifications::write(QXmlStreamWriter
    &writer, const QString &tagName) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/dompropertyspecifications.html#write

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tagName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void DomPropertySpecifications::write(QXmlStreamWriter &writer, const
    #      QString &tagName) const
    self.uglySide.call(
        'ritual_ZNK25DomPropertySpecifications5writeER16QXmlStreamWriterRK7'
        'QString',
        self._addressOf(writer), tagName,
    )
