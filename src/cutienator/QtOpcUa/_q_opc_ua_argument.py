"""
QOpcUaArgument binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpcUa/qopcuaargument.h, Qt 6.12.0. Changes made here are lost, save
#  'arrayDimensionsRef', written by hand on 2026-12-07 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from . import QOpcUaLocalizedText
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QOpcUaLocalizedText = WAIT['QOpcUaLocalizedText']


class QOpcUaArgument(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QOpcUaArgument: a plain Python object standing in
  front of one C++ QOpcUaArgument.

  C++ hands a QOpcUaArgument around as a copy, so every C++ QOpcUaArgument
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QOpcUaArgument that has a ritual and that Python can
  call so far, 12 names in all: '__eq__', 'name', 'setName', 'dataTypeId',
  'setDataTypeId', 'valueRank', 'setValueRank', 'arrayDimensions',
  'setArrayDimensions', 'description', 'setDescription',
  'arrayDimensionsRef'. It can be made from Python, in 3 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpcUaArgument &QOpcUaArgument::operator=(const QOpcUaArgument
    &a0)': assignment: Python binds a name and has no operator for it.
  - Qt's 'QVariant QOpcUaArgument::operator QVariant() const': an operator
    Python has no name for.
  - Qt's 'QOpcUaArgument::~QOpcUaArgument()': the destructor: Python removes
    its C++ QOpcUaArgument by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QOpcUaArgument is created at the first use, not by
    'QOpcUaArgument(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpcUaArgument back gives a copy the ritual made for
    Python, in a new cute QOpcUaArgument.
  - Qt's 'arrayDimensionsRef' is written by hand: it gives the cute
    "QList['quint32']" standing for the list this object holds, not a
    copy, and a change made through it changes this object, as C++'s
    reference does. As in C++, it is the list this object holds at the
    call: Qt shares what a copy of this object holds until one of the two
    is changed, so a list asked for before this object was copied and then
    changed stands for what the copy holds, and must not be used once the
    copy is gone.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpcUaArgument'

  #  Qt's '~QOpcUaArgument()'. Naming it makes this a value class: Python
  #  owns every C++ QOpcUaArgument behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QOpcUaArgumentD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def name(self) -> str:
    """
    Calls Qt's 'QString QOpcUaArgument::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/qopcuaargument.html#name

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QOpcUaArgument::name() const
    return self.uglySide.call('ritual_ZNK14QOpcUaArgument4nameEv')

  def dataTypeId(self) -> str:
    """
    Calls Qt's 'QString QOpcUaArgument::dataTypeId() const'.

    Qt's own words: https://doc.qt.io/qt-6/qopcuaargument.html#dataTypeId

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QOpcUaArgument::dataTypeId() const
    return self.uglySide.call('ritual_ZNK14QOpcUaArgument10dataTypeIdEv')

  def valueRank(self) -> int:
    """
    Calls Qt's 'qint32 QOpcUaArgument::valueRank() const'.

    Qt's own words: https://doc.qt.io/qt-6/qopcuaargument.html#valueRank
    """
    #  qint32 QOpcUaArgument::valueRank() const
    return self.uglySide.call('ritual_ZNK14QOpcUaArgument9valueRankEv')

  def arrayDimensions(self) -> QList['quint32']:
    """
    Calls Qt's 'QList<quint32> QOpcUaArgument::arrayDimensions() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaargument.html#arrayDimensions

    Returns
    -------

    QList['quint32']
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<quint32> QOpcUaArgument::arrayDimensions() const
    address = self.uglySide.call(
        'ritual_ZNK14QOpcUaArgument15arrayDimensionsEv',
    )
    return QList['quint32']._cuteOwning(address)

  def description(self) -> QOpcUaLocalizedText:
    """
    Calls Qt's 'QOpcUaLocalizedText QOpcUaArgument::description() const'.

    Qt's own words: https://doc.qt.io/qt-6/qopcuaargument.html#description

    Returns
    -------

    QOpcUaLocalizedText
      A new cute QOpcUaLocalizedText around the copy Qt gave back. Python
      owns it.
    """
    #  QOpcUaLocalizedText QOpcUaArgument::description() const
    address = self.uglySide.call('ritual_ZNK14QOpcUaArgument11descriptionEv')
    from . import QOpcUaLocalizedText
    return QOpcUaLocalizedText._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def setName(self, name: str) -> None:
    """
    Calls Qt's 'void QOpcUaArgument::setName(const QString &name)'.

    Qt's own words: https://doc.qt.io/qt-6/qopcuaargument.html#setName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QOpcUaArgument::setName(const QString &name)
    self.uglySide.call('ritual_ZN14QOpcUaArgument7setNameERK7QString', name)

  @overload(str)
  def setDataTypeId(self, dataTypeId: str) -> None:
    """
    Calls Qt's 'void QOpcUaArgument::setDataTypeId(const QString
    &dataTypeId)'.

    Qt's own words: https://doc.qt.io/qt-6/qopcuaargument.html#setDataTypeId

    Parameters
    ----------

    dataTypeId : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QOpcUaArgument::setDataTypeId(const QString &dataTypeId)
    self.uglySide.call(
        'ritual_ZN14QOpcUaArgument13setDataTypeIdERK7QString', dataTypeId,
    )

  @overload(int)
  def setValueRank(self, valueRank: int) -> None:
    """
    Calls Qt's 'void QOpcUaArgument::setValueRank(qint32 valueRank)'.

    Qt's own words: https://doc.qt.io/qt-6/qopcuaargument.html#setValueRank

    Parameters
    ----------

    valueRank : int
      Passed on as it is.
    """
    #  void QOpcUaArgument::setValueRank(qint32 valueRank)
    self.uglySide.call(
        'ritual_ZN14QOpcUaArgument12setValueRankEi', valueRank,
    )

  @overload(QList['quint32'])
  def setArrayDimensions(self, arrayDimensions: QList['quint32']) -> None:
    """
    Calls Qt's 'void QOpcUaArgument::setArrayDimensions(const QList<quint32>
    &arrayDimensions)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaargument.html#setArrayDimensions

    Parameters
    ----------

    arrayDimensions : QList['quint32']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QOpcUaArgument::setArrayDimensions(const QList<quint32>
    #      &arrayDimensions)
    self.uglySide.call(
        'ritual_ZN14QOpcUaArgument18setArrayDimensionsERK5QListIjE',
        self._valueOf(arrayDimensions),
    )

  @overload(QOpcUaLocalizedText)
  def setDescription(self, description: QOpcUaLocalizedText) -> None:
    """
    Calls Qt's 'void QOpcUaArgument::setDescription(const QOpcUaLocalizedText
    &description)'.

    Qt's own words: https://doc.qt.io/qt-6/qopcuaargument.html#setDescription

    Parameters
    ----------

    description : QOpcUaLocalizedText
      Passed on as a value: Qt reads the C++ QOpcUaLocalizedText, which stays
      Python's own.
    """
    #  void QOpcUaArgument::setDescription(const QOpcUaLocalizedText
    #      &description)
    self.uglySide.call(
        'ritual_ZN14QOpcUaArgument14setDescriptionERK19QOpcUaLocalizedText',
        self._valueOf(description),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QOpcUaArgument:
    """
    Gives a new QOpcUaArgument made by Qt's copy constructor: a C++
    QOpcUaArgument of its own, which Python owns, holding what this one
    holds.
    """
    return QOpcUaArgument(self)

  def __deepcopy__(self, memo: dict) -> QOpcUaArgument:
    """As '__copy__': C++ copies a QOpcUaArgument whole."""
    return QOpcUaArgument(self)

  @overload(THIS)
  def __eq__(self, other: QOpcUaArgument) -> bool:
    """
    Calls Qt's 'bool QOpcUaArgument::operator==(const QOpcUaArgument &other)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qopcuaargument.html#operator==

    Parameters
    ----------

    other : QOpcUaArgument
      Passed on as a value: Qt reads the C++ QOpcUaArgument, which stays
      Python's own.
    """
    #  bool QOpcUaArgument::operator==(const QOpcUaArgument &other) const
    return self.uglySide.call(
        'ritual_ZNK14QOpcUaArgumenteqERKS_', self._valueOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QOpcUaArgument::QOpcUaArgument()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qopcuaargument.html#QOpcUaArgument
    """
    #  QOpcUaArgument::QOpcUaArgument()
    self._noteCreation(QOpcUaArgument, lambda: Rituals.callFrom(
        'QtOpcUa', 'ritual_ZN14QOpcUaArgumentC1Ev',
    ))

  @overload(THIS)
  def __init__(self, rhs: QOpcUaArgument) -> None:
    """
    Calls Qt's 'QOpcUaArgument::QOpcUaArgument(const QOpcUaArgument &rhs)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qopcuaargument.html#QOpcUaArgument

    Parameters
    ----------

    rhs : QOpcUaArgument
      Passed on as a value: Qt reads the C++ QOpcUaArgument, which stays
      Python's own.
    """
    #  QOpcUaArgument::QOpcUaArgument(const QOpcUaArgument &rhs)
    self._noteCreation(QOpcUaArgument, lambda: Rituals.callFrom(
        'QtOpcUa', 'ritual_ZN14QOpcUaArgumentC1ERKS_', self._valueOf(rhs),
    ))
    self._getUglySide()

  @overload(str, str, int, QList['quint32'], QOpcUaLocalizedText)
  def __init__(
      self,
      name: str,
      dataTypeId: str,
      valueRank: int,
      arrayDimensions: QList['quint32'],
      description: QOpcUaLocalizedText,
  ) -> None:
    """
    Calls Qt's 'QOpcUaArgument::QOpcUaArgument(const QString &name, const
    QString &dataTypeId, qint32 valueRank, const QList<quint32>
    &arrayDimensions, const QOpcUaLocalizedText &description)' at once, as
    C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qopcuaargument.html#QOpcUaArgument

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    dataTypeId : str
      Passed on as it is: a QString is made of it for the call.

    valueRank : int
      Passed on as it is.

    arrayDimensions : QList['quint32']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    description : QOpcUaLocalizedText
      Passed on as a value: Qt reads the C++ QOpcUaLocalizedText, which stays
      Python's own.
    """
    #  QOpcUaArgument::QOpcUaArgument(const QString &name, const QString
    #      &dataTypeId, qint32 valueRank, const QList<quint32>
    #      &arrayDimensions, const QOpcUaLocalizedText &description)
    self._noteCreation(QOpcUaArgument, lambda: Rituals.callFrom(
        'QtOpcUa',
        'ritual_ZN14QOpcUaArgumentC1ERK7QStringS2_iRK5QListIjERK19QOpcUaLoc'
        'alizedText',
        name, dataTypeId, valueRank, self._valueOf(arrayDimensions),
        self._valueOf(description),
    ))
    self._getUglySide()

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

  def arrayDimensionsRef(self) -> QList['quint32']:
    """
    Calls Qt's 'QList<quint32> &QOpcUaArgument::arrayDimensionsRef()'.
    Written by hand on 2026-12-07: Qt gives the list this object holds, not
    a copy, and so does this function.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaargument.html#arrayDimensionsRef

    Returns
    -------

    QList['quint32']
      The cute list standing for the list this QOpcUaArgument holds itself:
      a change made through it, as 'append', changes this QOpcUaArgument, as
      in C++. It keeps this object alive while it is held, and Python never
      removes the C++ list.
    """
    #  QList<quint32> &QOpcUaArgument::arrayDimensionsRef()
    address = self.uglySide.call(
        'ritual_ZN14QOpcUaArgument18arrayDimensionsRefEv',
    )
    return QList['quint32']._cuteInside(address, self)
