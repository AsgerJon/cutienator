"""
QDomTextPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtXml/6.12.0/QtXml/private/qdom_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QDomTextPrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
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


class QDomTextPrivate(QDomCharacterDataPrivate):
  """
  The cute side of Qt's QDomTextPrivate: a plain Python object standing in
  front of one C++ QDomTextPrivate.

  It is built on the cute 'QDomCharacterDataPrivate', as Qt's QDomTextPrivate
  is built on Qt's QDomCharacterDataPrivate, and has everything that class
  has.

  C++ hands a QDomTextPrivate around as a copy, so every C++ QDomTextPrivate
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDomTextPrivate that has a ritual and that Python
  can call so far, 4 names in all: 'splitText', 'cloneNode', 'nodeType',
  'save'. It can be made from Python, in 3 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDomTextPrivate::~QDomTextPrivate()': the destructor: Python
    removes its C++ QDomTextPrivate by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QDomTextPrivate is created at the first use, not by
    'QDomTextPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDomTextPrivate back gives a copy the ritual made for
    Python, in a new cute QDomTextPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDomTextPrivate'

  #  A C++ QDomTextPrivate Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDomTextPrivate'

  #  Qt's '~QDomTextPrivate()'. Naming it makes this a value class: Python
  #  owns every C++ QDomTextPrivate behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QDomTextPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def nodeType(self) -> QDomNode.NodeType:
    """
    Calls Qt's 'QDomNode::NodeType QDomTextPrivate::nodeType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdomtextprivate.html#nodeType

    Returns
    -------

    QDomNode.NodeType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QDomNode.NodeType(number)' gives.
    """
    #  QDomNode::NodeType QDomTextPrivate::nodeType() const
    ritual = 'ritual_ZNK15QDomTextPrivate8nodeTypeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QDomTextPrivate8nodeTypeEv'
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

  def __copy__(self) -> QDomTextPrivate:
    """
    Gives a new QDomTextPrivate made by Qt's copy constructor: a C++
    QDomTextPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QDomTextPrivate(self)

  def __deepcopy__(self, memo: dict) -> QDomTextPrivate:
    """As '__copy__': C++ copies a QDomTextPrivate whole."""
    return QDomTextPrivate(self)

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
    'QDomTextPrivate::QDomTextPrivate(QDomDocumentPrivate *a0,
    QDomNodePrivate *parent, const QString &val)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomtextprivate.html#QDomTextPrivate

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
    #  QDomTextPrivate::QDomTextPrivate(QDomDocumentPrivate *a0,
    #      QDomNodePrivate *parent, const QString &val)
    self._noteCreation(QDomTextPrivate, lambda: Rituals.callFrom(
        'QtXml',
        'ritual_ZN15QDomTextPrivateC1EP19QDomDocumentPrivateP15QDomNodePriv'
        'ateRK7QString',
        self._addressOf(d), self._addressOf(parent), val,
    ))

  @overload(THIS, bool)
  @overload(NoneType, bool)
  def __init__(self, n: Optional[QDomTextPrivate], deep: bool) -> None:
    """
    Notes what was given, for Qt's
    'QDomTextPrivate::QDomTextPrivate(QDomTextPrivate *n, bool deep)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomtextprivate.html#QDomTextPrivate

    Parameters
    ----------

    n : Optional[QDomTextPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    deep : bool
      Passed on as it is.
    """
    #  QDomTextPrivate::QDomTextPrivate(QDomTextPrivate *n, bool deep)
    self._noteCreation(QDomTextPrivate, lambda: Rituals.callFrom(
        'QtXml', 'ritual_ZN15QDomTextPrivateC1EPS_b',
        self._addressOf(n), deep,
    ))

  @overload(THIS)
  def __init__(self, other: QDomTextPrivate) -> None:
    """
    Notes what was given, for Qt's 'QDomTextPrivate::QDomTextPrivate(const
    QDomTextPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomtextprivate.html#QDomTextPrivate

    Parameters
    ----------

    other : QDomTextPrivate
      Passed on as a value: Qt reads the C++ QDomTextPrivate, which stays
      Python's own.
    """
    #  QDomTextPrivate::QDomTextPrivate(const QDomTextPrivate &other)
    self._noteCreation(QDomTextPrivate, lambda: Rituals.callFrom(
        'QtXml', 'ritual_ZN15QDomTextPrivateC1ERKS_', self._valueOf(other),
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

  @overload(int)
  def splitText(self, offset: int) -> Optional[QDomTextPrivate]:
    """
    Calls Qt's 'QDomTextPrivate *QDomTextPrivate::splitText(int offset)'.

    Qt's own words: https://doc.qt.io/qt-6/qdomtextprivate.html#splitText

    Parameters
    ----------

    offset : int
      Passed on as it is.

    Returns
    -------

    Optional[QDomTextPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDomTextPrivate *QDomTextPrivate::splitText(int offset)
    address = self.uglySide.call(
        'ritual_ZN15QDomTextPrivate9splitTextEi', offset,
    )
    return QDomTextPrivate._cuteAt(address)

  @overload()
  @overload(bool)
  def cloneNode(self, deep: bool = True) -> Optional[QDomNodePrivate]:
    """
    Calls Qt's 'QDomNodePrivate *QDomTextPrivate::cloneNode(bool deep)'.

    Qt's own words: https://doc.qt.io/qt-6/qdomtextprivate.html#cloneNode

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
    #  QDomNodePrivate *QDomTextPrivate::cloneNode(bool deep)
    ritual = 'ritual_ZN15QDomTextPrivate9cloneNodeEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN15QDomTextPrivate9cloneNodeEb'
    address = self.uglySide.call(ritual, deep)
    return QDomNodePrivate._cuteAt(address)

  @overload(QTextStream, int, int)
  def save(self, s: QTextStream, a1: int, a2: int) -> None:
    """
    Calls Qt's 'void QDomTextPrivate::save(QTextStream &s, int a1, int a2)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qdomtextprivate.html#save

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
    #  void QDomTextPrivate::save(QTextStream &s, int a1, int a2) const
    ritual = 'ritual_ZNK15QDomTextPrivate4saveER11QTextStreamii'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QDomTextPrivate4saveER11QTextStreamii'
    self.uglySide.call(ritual, self._addressOf(s), a1, a2)
