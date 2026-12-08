"""
DomCustomWidgets binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means DomCustomWidgets to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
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
  from . import DomCustomWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  DomCustomWidget = WAIT['DomCustomWidget']
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']


class DomCustomWidgets(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DomCustomWidgets: a plain Python object standing in
  front of one C++ DomCustomWidgets.

  What exists
  -----------

  Every function of Qt's DomCustomWidgets that has a ritual and that Python
  can call so far, 4 names in all: 'read', 'write', 'elementCustomWidget',
  'setElementCustomWidget'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's DomCustomWidgets that Python can read
  are attributes, 2 in all: 'm_children', 'm_customWidget'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DomCustomWidgets::~DomCustomWidgets()': the destructor: Python
    never removes a C++ DomCustomWidgets.

  What has no ritual
  ------------------

  4 of the 10 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ DomCustomWidgets is created at the first use, not by
    'DomCustomWidgets(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DomCustomWidgets.
  """

  #  The enums Qt writes inside DomCustomWidgets, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Child(CuteNum):
    """
    The enum 'DomCustomWidgets::Child' of Qt, with the 1 names Qt gives in
    it.
    """

    CustomWidget = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DomCustomWidgets'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DomCustomWidgets, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_children = Field()
  m_customWidget = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_children.GET
  def _getM_children(self) -> int:
    """
    Reads Qt's data member 'uint DomCustomWidgets::m_children'.
    """
    #  reads the data member uint DomCustomWidgets::m_children
    return self.uglySide.call('ritual_get_16DomCustomWidgets10m_children')

  @m_customWidget.GET
  def _getM_customWidget(self) -> QList[DomCustomWidget]:
    """
    Reads Qt's data member 'QList<DomCustomWidget *>
    DomCustomWidgets::m_customWidget' in place: what it gives stands for the
    member itself, and a change made through it changes this
    DomCustomWidgets. It keeps this object alive while it is held.
    """
    #  reads the data member QList<DomCustomWidget *>
    #      DomCustomWidgets::m_customWidget
    address = self.uglySide.call(
        'ritual_get_16DomCustomWidgets14m_customWidget',
    )
    from . import DomCustomWidget
    return QList[DomCustomWidget]._cuteInside(address, self)

  def elementCustomWidget(self) -> QList[DomCustomWidget]:
    """
    Calls Qt's 'QList<DomCustomWidget *>
    DomCustomWidgets::elementCustomWidget() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/domcustomwidgets.html#elementCustomWidget

    Returns
    -------

    QList[DomCustomWidget]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<DomCustomWidget *> DomCustomWidgets::elementCustomWidget() const
    address = self.uglySide.call(
        'ritual_ZNK16DomCustomWidgets19elementCustomWidgetEv',
    )
    from . import DomCustomWidget
    return QList[DomCustomWidget]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_children.SET
  def _setM_children(self, value: int) -> None:
    """
    Writes Qt's data member 'uint DomCustomWidgets::m_children'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_children', value, int)
    #  writes the data member uint DomCustomWidgets::m_children
    self.uglySide.call('ritual_set_16DomCustomWidgets10m_children', value)

  @m_customWidget.SET
  def _setM_customWidget(self, value: QList[DomCustomWidget]) -> None:
    """
    Writes Qt's data member 'QList<DomCustomWidget *>
    DomCustomWidgets::m_customWidget'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import DomCustomWidget
    if isinstance(value, (list, tuple)):
      value = QList[DomCustomWidget](value)
    if not isinstance(value, QList[DomCustomWidget]):
      raise TypeException('m_customWidget', value, QList[DomCustomWidget])
    #  writes the data member QList<DomCustomWidget *>
    #      DomCustomWidgets::m_customWidget
    self.uglySide.call(
        'ritual_set_16DomCustomWidgets14m_customWidget',
        self._valueOf(value),
    )

  @overload(QList[DomCustomWidget])
  def setElementCustomWidget(self, a: QList[DomCustomWidget]) -> None:
    """
    Calls Qt's 'void DomCustomWidgets::setElementCustomWidget(const
    QList<DomCustomWidget *> &a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/domcustomwidgets.html#setElementCustomWidget

    Parameters
    ----------

    a : QList[DomCustomWidget]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void DomCustomWidgets::setElementCustomWidget(const
    #      QList<DomCustomWidget *> &a)
    self.uglySide.call(
        'ritual_ZN16DomCustomWidgets22setElementCustomWidgetERK5QListIP15Do'
        'mCustomWidgetE',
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
    Notes what was given, for Qt's 'DomCustomWidgets::DomCustomWidgets()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/domcustomwidgets.html#DomCustomWidgets
    """
    #  DomCustomWidgets::DomCustomWidgets()
    self._noteCreation(DomCustomWidgets, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN16DomCustomWidgetsC1Ev',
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
    Calls Qt's 'void DomCustomWidgets::read(QXmlStreamReader &reader)'.

    Qt's own words: https://doc.qt.io/qt-6/domcustomwidgets.html#read

    Parameters
    ----------

    reader : QXmlStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DomCustomWidgets::read(QXmlStreamReader &reader)
    self.uglySide.call(
        'ritual_ZN16DomCustomWidgets4readER16QXmlStreamReader',
        self._addressOf(reader),
    )

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomCustomWidgets::write(QXmlStreamWriter &writer, const
    QString &tagName) const'.

    Qt's own words: https://doc.qt.io/qt-6/domcustomwidgets.html#write

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tagName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void DomCustomWidgets::write(QXmlStreamWriter &writer, const QString
    #      &tagName) const
    self.uglySide.call(
        'ritual_ZNK16DomCustomWidgets5writeER16QXmlStreamWriterRK7QString',
        self._addressOf(writer), tagName,
    )
