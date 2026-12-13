"""
QOpcUaContentFilterElementResult binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpcUa/qopcuacontentfilterelementresult.h, Qt 6.12.0. Changes made here
#  are lost, save '_createUaStatusCodeList', 'operandStatusCodes',
#  'operandStatusCodesRef', 'setOperandStatusCodes', written by hand on
#  2026-12-07 and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList
from . import QOpcUa

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Never


class QOpcUaContentFilterElementResult(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QOpcUaContentFilterElementResult: a plain Python
  object standing in front of one C++ QOpcUaContentFilterElementResult.

  C++ hands a QOpcUaContentFilterElementResult around as a copy, so every C++
  QOpcUaContentFilterElementResult behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QOpcUaContentFilterElementResult that has a ritual
  and that Python can call so far, 5 names in all: 'statusCode',
  'setStatusCode', 'operandStatusCodes', 'operandStatusCodesRef',
  'setOperandStatusCodes'. It can be made from Python, in 2 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpcUaContentFilterElementResult
    &QOpcUaContentFilterElementResult::operator=(const
    QOpcUaContentFilterElementResult &a0)': assignment: Python binds a name
    and has no operator for it.
  - Qt's
    'QOpcUaContentFilterElementResult::~QOpcUaContentFilterElementResult()':
    the destructor: Python removes its C++ QOpcUaContentFilterElementResult
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QOpcUaContentFilterElementResult is created at the first use, not
    by 'QOpcUaContentFilterElementResult(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpcUaContentFilterElementResult back gives a copy
    the ritual made for Python, in a new cute
    QOpcUaContentFilterElementResult.
  - Qt's 'operandStatusCodes', 'operandStatusCodesRef' and
    'setOperandStatusCodes' are written by hand: they give and take the
    cute 'QList[QOpcUa.UaStatusCode]', the list of an enum Qt declares in
    its namespace 'QOpcUa' and in no class, on rituals of that list written
    by hand in 'q_list_of_ua_status_codes.cpp'; see
    '_createUaStatusCodeList'. 'setOperandStatusCodes' takes a list or
    tuple of Python of members as well, and refuses one holding anything
    else, and a list of Qt of another specialization, with 'TypeError'.
  - Qt's 'operandStatusCodesRef' gives the cute list standing for the list
    this object holds, not a copy, and a change made through it changes
    this object, as C++'s reference does. As in C++, it is the list this
    object holds at the call: Qt shares what a copy of this object holds
    until one of the two is changed, so a list asked for before this object
    was copied and then changed stands for what the copy holds, and must
    not be used once the copy is gone.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpcUaContentFilterElementResult'

  #  Qt's '~QOpcUaContentFilterElementResult()'. Naming it makes this a value
  #  class: Python owns every C++ QOpcUaContentFilterElementResult behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN32QOpcUaContentFilterElementResultD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def statusCode(self) -> QOpcUa.UaStatusCode:
    """
    Calls Qt's 'QOpcUa::UaStatusCode
    QOpcUaContentFilterElementResult::statusCode() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuacontentfilterelementresult.html#statusCode

    Returns
    -------

    QOpcUa.UaStatusCode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QOpcUa.UaStatusCode(number)' gives.
    """
    #  QOpcUa::UaStatusCode QOpcUaContentFilterElementResult::statusCode()
    #      const
    return QOpcUa.UaStatusCode(self.uglySide.call(
        'ritual_ZNK32QOpcUaContentFilterElementResult10statusCodeEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QOpcUa.UaStatusCode)
  def setStatusCode(self, statusCode: QOpcUa.UaStatusCode) -> None:
    """
    Calls Qt's 'void
    QOpcUaContentFilterElementResult::setStatusCode(QOpcUa::UaStatusCode
    statusCode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuacontentfilterelementresult.html

    Parameters
    ----------

    statusCode : QOpcUa.UaStatusCode
      Passed on as its number.
    """
    #  void QOpcUaContentFilterElementResult::setStatusCode(QOpcUa::
    #      UaStatusCode statusCode)
    self.uglySide.call(
        'ritual_ZN32QOpcUaContentFilterElementResult13setStatusCodeEN6QOpcU'
        'a12UaStatusCodeE',
        statusCode.value,
    )

  @staticmethod
  def _createUaStatusCodeList() -> type:
    """
    Completes and gives the class of Qt's 'QList<QOpcUa::UaStatusCode>',
    which 'QList[QOpcUa.UaStatusCode]' gives, on the rituals written by
    hand on 2026-12-07 in 'q_list_of_ua_status_codes.cpp' of QtOpcUa. Qt
    declares the enum in its namespace 'QOpcUa' and in no class, so no
    class file completes this list as the class files complete the lists
    of their own enums. Called at the end of this file, and by each
    function giving or taking the list; completing it again changes
    nothing. QOpcUaEventFilterResult completes the same list the same way.
    """
    return QList.createSpecialization(
        QOpcUa.UaStatusCode, 'enum',
        make='ritual_cute_ua_status_code_list_make',
        add='ritual_cute_ua_status_code_list_add',
        size='ritual_cute_ua_status_code_list_size',
        at='ritual_cute_ua_status_code_list_at',
        drop='ritual_cute_ua_status_code_list_drop',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QOpcUaContentFilterElementResult:
    """
    Gives a new QOpcUaContentFilterElementResult made by Qt's copy
    constructor: a C++ QOpcUaContentFilterElementResult of its own, which
    Python owns, holding what this one holds.
    """
    return QOpcUaContentFilterElementResult(self)

  def __deepcopy__(self, memo: dict) -> QOpcUaContentFilterElementResult:
    """As '__copy__': C++ copies a QOpcUaContentFilterElementResult whole."""
    return QOpcUaContentFilterElementResult(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QOpcUaContentFilterElementResult::QOpcUaContentFilterElementResult()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuacontentfilterelementresult.html
    """
    #  QOpcUaContentFilterElementResult::QOpcUaContentFilterElementResult()
    self._noteCreation(
        QOpcUaContentFilterElementResult, lambda: Rituals.callFrom(
            'QtOpcUa', 'ritual_ZN32QOpcUaContentFilterElementResultC1Ev',
        ))

  @overload(THIS)
  def __init__(self, rhs: QOpcUaContentFilterElementResult) -> None:
    """
    Calls Qt's
    'QOpcUaContentFilterElementResult::QOpcUaContentFilterElementResult(const
    QOpcUaContentFilterElementResult &a0)' at once, as C++ does: Qt reads
    what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuacontentfilterelementresult.html

    Parameters
    ----------

    rhs : QOpcUaContentFilterElementResult
      Passed on as a value: Qt reads the C++
      QOpcUaContentFilterElementResult, which stays Python's own.
    """
    #  QOpcUaContentFilterElementResult::
    #      QOpcUaContentFilterElementResult(const
    #      QOpcUaContentFilterElementResult &a0)
    self._noteCreation(
        QOpcUaContentFilterElementResult, lambda: Rituals.callFrom(
            'QtOpcUa', 'ritual_ZN32QOpcUaContentFilterElementResultC1ERKS_',
            self._valueOf(rhs),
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

  def operandStatusCodes(self) -> QList[QOpcUa.UaStatusCode]:
    """
    Calls Qt's 'QList<QOpcUa::UaStatusCode>
    QOpcUaContentFilterElementResult::operandStatusCodes() const'. Written
    by hand on 2026-12-07: the list of an enum Qt declares in no class has
    rituals written by hand; see '_createUaStatusCodeList'.

    Qt's own words, under 'operandStatusCodes':
    https://doc.qt.io/qt-6/qopcuacontentfilterelementresult.html

    Returns
    -------

    QList[QOpcUa.UaStatusCode]
      A new cute list around the copy Qt gave back. Python owns it. Each
      element is the member of 'QOpcUa.UaStatusCode' of the number Qt gave.
    """
    kind = QOpcUaContentFilterElementResult._createUaStatusCodeList()
    #  QList<QOpcUa::UaStatusCode>
    #      QOpcUaContentFilterElementResult::operandStatusCodes() const
    address = self.uglySide.call(
        'ritual_ZNK32QOpcUaContentFilterElementResult18operandStatusCodesEv',
    )
    return kind._cuteOwning(address)

  def operandStatusCodesRef(self) -> QList[QOpcUa.UaStatusCode]:
    """
    Calls Qt's 'QList<QOpcUa::UaStatusCode>
    &QOpcUaContentFilterElementResult::operandStatusCodesRef()'. Written by
    hand on 2026-12-07: Qt gives the list this object holds, not a copy,
    and so does this function; see '_createUaStatusCodeList' for the list.

    Qt's own words, under 'operandStatusCodesRef':
    https://doc.qt.io/qt-6/qopcuacontentfilterelementresult.html

    Returns
    -------

    QList[QOpcUa.UaStatusCode]
      The cute list standing for the list this
      QOpcUaContentFilterElementResult holds itself: a change made through
      it, as 'append', changes this QOpcUaContentFilterElementResult, as in
      C++. It keeps this object alive while it is held, and Python never
      removes the C++ list.
    """
    kind = QOpcUaContentFilterElementResult._createUaStatusCodeList()
    #  QList<QOpcUa::UaStatusCode>
    #      &QOpcUaContentFilterElementResult::operandStatusCodesRef()
    address = self.uglySide.call(
        'ritual_ZN32QOpcUaContentFilterElementResult21operandStatusCodesRef'
        'Ev',
    )
    return kind._cuteInside(address, self)

  @overload(QList)
  @overload(list)
  @overload(tuple)
  def setOperandStatusCodes(self, operandStatusCodes: Any) -> None:
    """
    Calls Qt's 'void QOpcUaContentFilterElementResult::setOperandStatusCodes(
    const QList<QOpcUa::UaStatusCode> &operandStatusCodes)'. Written by hand
    on 2026-12-07: the list of an enum Qt declares in no class has rituals
    written by hand; see '_createUaStatusCodeList'.

    Qt's own words, under 'setOperandStatusCodes':
    https://doc.qt.io/qt-6/qopcuacontentfilterelementresult.html

    Parameters
    ----------

    operandStatusCodes : QList[QOpcUa.UaStatusCode]
      Passed on as a list of Qt: Qt reads the C++ list, which stays
      Python's own. A list or tuple of Python of members of
      'QOpcUa.UaStatusCode' is made into one first.

    Raises
    ------

    TypeError
      A list of Qt of another specialization, or a list or tuple of Python
      holding something that is no member of 'QOpcUa.UaStatusCode', as a
      plain number. Nothing reaches C++.
    """
    kind = QOpcUaContentFilterElementResult._createUaStatusCodeList()
    if isinstance(operandStatusCodes, (list, tuple)):
      operandStatusCodes = kind(operandStatusCodes)
    if not isinstance(operandStatusCodes, kind):
      infoSpec = """'setOperandStatusCodes' takes a '%s', or a list or
      tuple of its members, not a '%s'."""
      info = infoSpec % (kind.__name__, type(operandStatusCodes).__name__)
      raise TypeError(' '.join(info.split()))
    #  void QOpcUaContentFilterElementResult::setOperandStatusCodes(const
    #      QList<QOpcUa::UaStatusCode> &operandStatusCodes)
    self.uglySide.call(
        'ritual_ZN32QOpcUaContentFilterElementResult21setOperandStatusCode'
        'sERK5QListIN6QOpcUa12UaStatusCodeEE',
        self._valueOf(operandStatusCodes),
    )


#  Qt's 'QList<QOpcUaContentFilterElementResult>': the list of
#  QOpcUaContentFilterElementResult, which
#  'QList[QOpcUaContentFilterElementResult]' gives. It is made here, so that
#  there is one as soon as there can be a QOpcUaContentFilterElementResult.
QList.createSpecialization(
    QOpcUaContentFilterElementResult, 'value',
    make='ritual_list_make_QOpcUaContentFilterElementResult',
    add='ritual_list_add_QOpcUaContentFilterElementResult',
    size='ritual_list_size_QOpcUaContentFilterElementResult',
    at='ritual_list_at_QOpcUaContentFilterElementResult',
    drop='ritual_list_drop_QOpcUaContentFilterElementResult',
)


#  Qt's 'QList<QOpcUa::UaStatusCode>', which 'QList[QOpcUa.UaStatusCode]'
#  gives, completed here, beside the functions giving and taking it (by
#  hand, 2026-12-07).
QOpcUaContentFilterElementResult._createUaStatusCodeList()
