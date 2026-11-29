"""
DomButtonGroups binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means DomButtonGroups to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QXmlStreamReader, QXmlStreamWriter
  from . import DomButtonGroup
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  DomButtonGroup = WAIT['DomButtonGroup']
  QXmlStreamReader = WAIT['QXmlStreamReader']
  QXmlStreamWriter = WAIT['QXmlStreamWriter']


class DomButtonGroups(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DomButtonGroups: a plain Python object standing in
  front of one C++ DomButtonGroups.

  What exists
  -----------

  Every function of Qt's DomButtonGroups that has a ritual and that Python
  can call so far, 4 names in all: 'read', 'write', 'elementButtonGroup',
  'setElementButtonGroup'. It can be made from Python, in 1 way; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DomButtonGroups::~DomButtonGroups()': the destructor: Python never
    removes a C++ DomButtonGroups.

  What has no ritual
  ------------------

  4 of the 10 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ DomButtonGroups is created at the first use, not by
    'DomButtonGroups(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DomButtonGroups.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DomButtonGroups'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def elementButtonGroup(self) -> QList[DomButtonGroup]:
    """
    Calls Qt's 'QList<DomButtonGroup *> DomButtonGroups::elementButtonGroup()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/dombuttongroups.html#elementButtonGroup

    Returns
    -------

    QList[DomButtonGroup]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<DomButtonGroup *> DomButtonGroups::elementButtonGroup() const
    address = self.uglySide.call(
        'ritual_ZNK15DomButtonGroups18elementButtonGroupEv',
    )
    from . import DomButtonGroup
    return QList[DomButtonGroup]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QList[DomButtonGroup])
  def setElementButtonGroup(self, a: QList[DomButtonGroup]) -> None:
    """
    Calls Qt's 'void DomButtonGroups::setElementButtonGroup(const
    QList<DomButtonGroup *> &a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/dombuttongroups.html#setElementButtonGroup

    Parameters
    ----------

    a : QList[DomButtonGroup]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void DomButtonGroups::setElementButtonGroup(const QList<DomButtonGroup
    #      *> &a)
    self.uglySide.call(
        'ritual_ZN15DomButtonGroups21setElementButtonGroupERK5QListIP14DomB'
        'uttonGroupE',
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
    Notes what was given, for Qt's 'DomButtonGroups::DomButtonGroups()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/dombuttongroups.html#DomButtonGroups
    """
    #  DomButtonGroups::DomButtonGroups()
    self._noteCreation(DomButtonGroups, lambda: Rituals.call(
        'ritual_ZN15DomButtonGroupsC1Ev',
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
    Calls Qt's 'void DomButtonGroups::read(QXmlStreamReader &reader)'.

    Qt's own words: https://doc.qt.io/qt-6/dombuttongroups.html#read

    Parameters
    ----------

    reader : QXmlStreamReader
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void DomButtonGroups::read(QXmlStreamReader &reader)
    self.uglySide.call(
        'ritual_ZN15DomButtonGroups4readER16QXmlStreamReader',
        self._addressOf(reader),
    )

  @overload(QXmlStreamWriter)
  @overload(QXmlStreamWriter, str)
  def write(self, writer: QXmlStreamWriter, tagName: str = '') -> None:
    """
    Calls Qt's 'void DomButtonGroups::write(QXmlStreamWriter &writer, const
    QString &tagName) const'.

    Qt's own words: https://doc.qt.io/qt-6/dombuttongroups.html#write

    Parameters
    ----------

    writer : QXmlStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    tagName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void DomButtonGroups::write(QXmlStreamWriter &writer, const QString
    #      &tagName) const
    self.uglySide.call(
        'ritual_ZNK15DomButtonGroups5writeER16QXmlStreamWriterRK7QString',
        self._addressOf(writer), tagName,
    )
