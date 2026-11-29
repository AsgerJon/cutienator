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

from worktoy.dispatch import overload

from ..cute import WAIT
from . import QDomNode, QDomNodePrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QTextStream
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QTextStream = WAIT['QTextStream']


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
  'save'. None can be made from Python: one comes out of a function of
  another class that gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QDomProcessingInstructionPrivate::~QDomProcessingInstructionPrivate()':
    the destructor: Python removes its C++ QDomProcessingInstructionPrivate
    by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 3 leans on 'QDomNodePrivate.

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
  - Each name of Qt's QDomProcessingInstructionPrivate that has no cute
    function yet, '__init__', holds a function that raises
    'NotImplementedError', and its docstring says why.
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

  #  A C++ QDomProcessingInstructionPrivate Python makes is of a C++ class of
  #  ours, in which Python can take functions over. This ritual hands one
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    - Qt's
      'QDomProcessingInstructionPrivate::QDomProcessingInstructionPrivate(
      QDomDocumentPrivate *a0, QDomNodePrivate *parent, const QString
      &target, const QString &data)': leans on
      'QDomNodePrivate::QDomNodePrivate(QDomDocumentPrivate*,
      QDomNodePrivate*)', which Qt's source does not mark for use from
      outside Qt and has no code for that could be taken.
    - Qt's
      'QDomProcessingInstructionPrivate::QDomProcessingInstructionPrivate(
      QDomProcessingInstructionPrivate *n, bool deep)': leans on
      'QDomNodePrivate::QDomNodePrivate(QDomNodePrivate*, bool)', which Qt's
      source does not mark for use from outside Qt and has no code for that
      could be taken.
    - Qt's
      'QDomProcessingInstructionPrivate::QDomProcessingInstructionPrivate(
      const QDomProcessingInstructionPrivate &other)': leans on
      'QDomNodePrivate::QDomNodePrivate(QDomNodePrivate*, bool)', which Qt's
      source does not mark for use from outside Qt and has no code for that
      could be taken.
    """
    raise NotImplementedError(
        "'QDomProcessingInstructionPrivate.__init__' has no cute function "
        "yet. Qt's "
        "'QDomProcessingInstructionPrivate::QDomProcessingInstructionPrivate"
        "(QDomDocumentPrivate *a0, QDomNodePrivate *parent, const QString "
        "&target, const QString &data)': leans on "
        "'QDomNodePrivate::QDomNodePrivate(QDomDocumentPrivate*, "
        "QDomNodePrivate*)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken. Qt's "
        "'QDomProcessingInstructionPrivate::QDomProcessingInstructionPrivate"
        "(QDomProcessingInstructionPrivate *n, bool deep)': leans on "
        "'QDomNodePrivate::QDomNodePrivate(QDomNodePrivate*, bool)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken. Qt's "
        "'QDomProcessingInstructionPrivate::QDomProcessingInstructionPrivate"
        "(const QDomProcessingInstructionPrivate &other)': leans on "
        "'QDomNodePrivate::QDomNodePrivate(QDomNodePrivate*, bool)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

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
    address = self.uglySide.call(
        'ritual_ZN32QDomProcessingInstructionPrivate9cloneNodeEb', deep,
    )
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
    self.uglySide.call(
        'ritual_ZNK32QDomProcessingInstructionPrivate4saveER11QTextStreamii',
        self._addressOf(s), a1, a2,
    )
