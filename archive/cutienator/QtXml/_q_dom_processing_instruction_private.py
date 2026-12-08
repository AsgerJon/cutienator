"""
QDomProcessingInstructionPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtXml/6.12.0/QtXml/private/qdom_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QDomProcessingInstructionPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from . import QDomNode, QDomNodePrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QTextStream
  from . import QDomDocumentPrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDomDocumentPrivate = WAIT['QDomDocumentPrivate']
  QTextStream = WAIT['QTextStream']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDomProcessingInstructionPrivate(QDomNodePrivate):
  """
  The cute side of Qt's QDomProcessingInstructionPrivate: a plain Python
  object standing in front of one C++ QDomProcessingInstructionPrivate.

  It is built on the cute 'QDomNodePrivate', as Qt's
  QDomProcessingInstructionPrivate is built on Qt's QDomNodePrivate, and has
  everything that class has.

  C++ hands a QDomProcessingInstructionPrivate around as a copy, so every C++
  QDomProcessingInstructionPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QDomProcessingInstructionPrivate that has a ritual
  and that Python can call so far, 3 names in all: 'cloneNode', 'nodeType',
  'save'. It can be made from Python, in 3 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QDomProcessingInstructionPrivate::~QDomProcessingInstructionPrivate()':
    the destructor: Python removes its C++ QDomProcessingInstructionPrivate
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QDomProcessingInstructionPrivate is created at the first use, not
    by 'QDomProcessingInstructionPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDomProcessingInstructionPrivate back gives a copy
    the ritual made for Python, in a new cute
    QDomProcessingInstructionPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDomProcessingInstructionPrivate'

  #  A C++ QDomProcessingInstructionPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDomProcessingInstructionPrivate'

  #  Qt's '~QDomProcessingInstructionPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QDomProcessingInstructionPrivate behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN32QDomProcessingInstructionPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def nodeType(self) -> QDomNode.NodeType:
    """
    Calls Qt's 'QDomNode::NodeType
    QDomProcessingInstructionPrivate::nodeType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomprocessinginstructionprivate.html#nodeType

    Returns
    -------

    QDomNode.NodeType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QDomNode.NodeType(number)' gives.
    """
    #  QDomNode::NodeType QDomProcessingInstructionPrivate::nodeType() const
    ritual = 'ritual_ZNK32QDomProcessingInstructionPrivate8nodeTypeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK32QDomProcessingInstructionPrivate8nodeTypeEv'
    return QDomNode.NodeType(self.uglySide.call(ritual))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDomProcessingInstructionPrivate:
    """
    Gives a new QDomProcessingInstructionPrivate made by Qt's copy
    constructor: a C++ QDomProcessingInstructionPrivate of its own, which
    Python owns, holding what this one holds.
    """
    return QDomProcessingInstructionPrivate(self)

  def __deepcopy__(self, memo: dict) -> QDomProcessingInstructionPrivate:
    """As '__copy__': C++ copies a QDomProcessingInstructionPrivate whole."""
    return QDomProcessingInstructionPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QDomDocumentPrivate, QDomNodePrivate, str, str)
  @overload(QDomDocumentPrivate, NoneType, str, str)
  @overload(NoneType, QDomNodePrivate, str, str)
  @overload(NoneType, NoneType, str, str)
  def __init__(
      self,
      d: Optional[QDomDocumentPrivate],
      parent: Optional[QDomNodePrivate],
      target: str,
      data: str,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QDomProcessingInstructionPrivate::QDomProcessingInstructionPrivate(
    QDomDocumentPrivate *a0, QDomNodePrivate *parent, const QString &target,
    const QString &data)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomprocessinginstructionprivate.html

    Parameters
    ----------

    d : Optional[QDomDocumentPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QDomNodePrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    target : str
      Passed on as it is: a QString is made of it for the call.

    data : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QDomProcessingInstructionPrivate::
    #      QDomProcessingInstructionPrivate(QDomDocumentPrivate *a0,
    #      QDomNodePrivate *parent, const QString &target, const QString
    #      &data)
    self._noteCreation(
        QDomProcessingInstructionPrivate, lambda: Rituals.callFrom(
            'QtXml',
            'ritual_ZN32QDomProcessingInstructionPrivateC1EP19QDomDocumentP'
            'rivateP15QDomNodePrivateRK7QStringS6_',
            self._addressOf(d), self._addressOf(parent), target, data,
        ))

  @overload(THIS, bool)
  @overload(NoneType, bool)
  def __init__(
      self,
      n: Optional[QDomProcessingInstructionPrivate],
      deep: bool,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QDomProcessingInstructionPrivate::QDomProcessingInstructionPrivate(
    QDomProcessingInstructionPrivate *n, bool deep)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomprocessinginstructionprivate.html

    Parameters
    ----------

    n : Optional[QDomProcessingInstructionPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    deep : bool
      Passed on as it is.
    """
    #  QDomProcessingInstructionPrivate::
    #      QDomProcessingInstructionPrivate(QDomProcessingInstructionPrivate
    #      *n, bool deep)
    self._noteCreation(
        QDomProcessingInstructionPrivate, lambda: Rituals.callFrom(
            'QtXml', 'ritual_ZN32QDomProcessingInstructionPrivateC1EPS_b',
            self._addressOf(n), deep,
        ))

  @overload(THIS)
  def __init__(self, other: QDomProcessingInstructionPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QDomProcessingInstructionPrivate::QDomProcessingInstructionPrivate(const
    QDomProcessingInstructionPrivate &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomprocessinginstructionprivate.html

    Parameters
    ----------

    other : QDomProcessingInstructionPrivate
      Passed on as a value: Qt reads the C++
      QDomProcessingInstructionPrivate, which stays Python's own.
    """
    #  QDomProcessingInstructionPrivate::
    #      QDomProcessingInstructionPrivate(const
    #      QDomProcessingInstructionPrivate &other)
    self._noteCreation(
        QDomProcessingInstructionPrivate, lambda: Rituals.callFrom(
            'QtXml', 'ritual_ZN32QDomProcessingInstructionPrivateC1ERKS_',
            self._valueOf(other),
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

  @overload()
  @overload(bool)
  def cloneNode(self, deep: bool = True) -> Optional[QDomNodePrivate]:
    """
    Calls Qt's 'QDomNodePrivate
    *QDomProcessingInstructionPrivate::cloneNode(bool deep)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomprocessinginstructionprivate.html#cloneNode

    Parameters
    ----------

    deep : bool
      Passed on as it is. May be left out, as in Qt: it is then True.

    Returns
    -------

    Optional[QDomNodePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDomNodePrivate *QDomProcessingInstructionPrivate::cloneNode(bool
    #      deep)
    ritual = 'ritual_ZN32QDomProcessingInstructionPrivate9cloneNodeEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN32QDomProcessingInstructionPrivate9cloneNodeEb'
    address = self.uglySide.call(ritual, deep)
    return QDomNodePrivate._cuteAt(address)

  @overload(QTextStream, int, int)
  def save(self, s: QTextStream, a1: int, a2: int) -> None:
    """
    Calls Qt's 'void QDomProcessingInstructionPrivate::save(QTextStream &s,
    int a1, int a2) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomprocessinginstructionprivate.html#save

    Parameters
    ----------

    s : QTextStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    a1 : int
      Passed on as it is.

    a2 : int
      Passed on as it is.
    """
    #  void QDomProcessingInstructionPrivate::save(QTextStream &s, int a1,
    #      int a2) const
    ritual = (
        'ritual_ZNK32QDomProcessingInstructionPrivate4saveER11QTextStreamii')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK32QDomProcessingInstructionPrivate4saveER11QTextSt'
          'reamii')
    self.uglySide.call(ritual, self._addressOf(s), a1, a2)
