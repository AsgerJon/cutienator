"""
QDomCommentPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtXml/6.12.0/QtXml/private/qdom_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QDomCommentPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from . import QDomCharacterDataPrivate, QDomNode, QDomNodePrivate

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


class QDomCommentPrivate(QDomCharacterDataPrivate):
  """
  The cute side of Qt's QDomCommentPrivate: a plain Python object standing in
  front of one C++ QDomCommentPrivate.

  It is built on the cute 'QDomCharacterDataPrivate', as Qt's
  QDomCommentPrivate is built on Qt's QDomCharacterDataPrivate, and has
  everything that class has.

  C++ hands a QDomCommentPrivate around as a copy, so every C++
  QDomCommentPrivate behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDomCommentPrivate that has a ritual and that Python
  can call so far, 3 names in all: 'cloneNode', 'nodeType', 'save'. It can be
  made from Python, in 3 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDomCommentPrivate::~QDomCommentPrivate()': the destructor: Python
    removes its C++ QDomCommentPrivate by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QDomCommentPrivate is created at the first use, not by
    'QDomCommentPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDomCommentPrivate back gives a copy the ritual made
    for Python, in a new cute QDomCommentPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDomCommentPrivate'

  #  A C++ QDomCommentPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDomCommentPrivate'

  #  Qt's '~QDomCommentPrivate()'. Naming it makes this a value class: Python
  #  owns every C++ QDomCommentPrivate behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QDomCommentPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def nodeType(self) -> QDomNode.NodeType:
    """
    Calls Qt's 'QDomNode::NodeType QDomCommentPrivate::nodeType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdomcommentprivate.html#nodeType

    Returns
    -------

    QDomNode.NodeType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QDomNode.NodeType(number)' gives.
    """
    #  QDomNode::NodeType QDomCommentPrivate::nodeType() const
    ritual = 'ritual_ZNK18QDomCommentPrivate8nodeTypeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK18QDomCommentPrivate8nodeTypeEv'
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

  def __copy__(self) -> QDomCommentPrivate:
    """
    Gives a new QDomCommentPrivate made by Qt's copy constructor: a C++
    QDomCommentPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QDomCommentPrivate(self)

  def __deepcopy__(self, memo: dict) -> QDomCommentPrivate:
    """As '__copy__': C++ copies a QDomCommentPrivate whole."""
    return QDomCommentPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QDomDocumentPrivate, QDomNodePrivate, str)
  @overload(QDomDocumentPrivate, NoneType, str)
  @overload(NoneType, QDomNodePrivate, str)
  @overload(NoneType, NoneType, str)
  def __init__(
      self,
      d: Optional[QDomDocumentPrivate],
      parent: Optional[QDomNodePrivate],
      val: str,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QDomCommentPrivate::QDomCommentPrivate(QDomDocumentPrivate *a0,
    QDomNodePrivate *parent, const QString &val)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomcommentprivate.html#QDomCommentPrivate

    Parameters
    ----------

    d : Optional[QDomDocumentPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QDomNodePrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    val : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QDomCommentPrivate::QDomCommentPrivate(QDomDocumentPrivate *a0,
    #      QDomNodePrivate *parent, const QString &val)
    self._noteCreation(QDomCommentPrivate, lambda: Rituals.callFrom(
        'QtXml',
        'ritual_ZN18QDomCommentPrivateC1EP19QDomDocumentPrivateP15QDomNodeP'
        'rivateRK7QString',
        self._addressOf(d), self._addressOf(parent), val,
    ))

  @overload(THIS, bool)
  @overload(NoneType, bool)
  def __init__(self, n: Optional[QDomCommentPrivate], deep: bool) -> None:
    """
    Notes what was given, for Qt's
    'QDomCommentPrivate::QDomCommentPrivate(QDomCommentPrivate *n, bool
    deep)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomcommentprivate.html#QDomCommentPrivate

    Parameters
    ----------

    n : Optional[QDomCommentPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    deep : bool
      Passed on as it is.
    """
    #  QDomCommentPrivate::QDomCommentPrivate(QDomCommentPrivate *n, bool
    #      deep)
    self._noteCreation(QDomCommentPrivate, lambda: Rituals.callFrom(
        'QtXml', 'ritual_ZN18QDomCommentPrivateC1EPS_b',
        self._addressOf(n), deep,
    ))

  @overload(THIS)
  def __init__(self, other: QDomCommentPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QDomCommentPrivate::QDomCommentPrivate(const QDomCommentPrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomcommentprivate.html#QDomCommentPrivate

    Parameters
    ----------

    other : QDomCommentPrivate
      Passed on as a value: Qt reads the C++ QDomCommentPrivate, which stays
      Python's own.
    """
    #  QDomCommentPrivate::QDomCommentPrivate(const QDomCommentPrivate
    #      &other)
    self._noteCreation(QDomCommentPrivate, lambda: Rituals.callFrom(
        'QtXml', 'ritual_ZN18QDomCommentPrivateC1ERKS_',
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
    Calls Qt's 'QDomNodePrivate *QDomCommentPrivate::cloneNode(bool deep)'.

    Qt's own words: https://doc.qt.io/qt-6/qdomcommentprivate.html#cloneNode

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
    #  QDomNodePrivate *QDomCommentPrivate::cloneNode(bool deep)
    ritual = 'ritual_ZN18QDomCommentPrivate9cloneNodeEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QDomCommentPrivate9cloneNodeEb'
    address = self.uglySide.call(ritual, deep)
    return QDomNodePrivate._cuteAt(address)

  @overload(QTextStream, int, int)
  def save(self, s: QTextStream, depth: int, indent: int) -> None:
    """
    Calls Qt's 'void QDomCommentPrivate::save(QTextStream &s, int a1, int a2)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qdomcommentprivate.html#save

    Parameters
    ----------

    s : QTextStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    depth : int
      Passed on as it is.

    indent : int
      Passed on as it is.
    """
    #  void QDomCommentPrivate::save(QTextStream &s, int a1, int a2) const
    ritual = 'ritual_ZNK18QDomCommentPrivate4saveER11QTextStreamii'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK18QDomCommentPrivate4saveER11QTextStreamii'
    self.uglySide.call(ritual, self._addressOf(s), depth, indent)
