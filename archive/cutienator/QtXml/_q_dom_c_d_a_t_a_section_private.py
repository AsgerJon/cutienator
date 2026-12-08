"""
QDomCDATASectionPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtXml/6.12.0/QtXml/private/qdom_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QDomCDATASectionPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from . import QDomNode, QDomNodePrivate, QDomTextPrivate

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


class QDomCDATASectionPrivate(QDomTextPrivate):
  """
  The cute side of Qt's QDomCDATASectionPrivate: a plain Python object
  standing in front of one C++ QDomCDATASectionPrivate.

  It is built on the cute 'QDomTextPrivate', as Qt's QDomCDATASectionPrivate
  is built on Qt's QDomTextPrivate, and has everything that class has.

  C++ hands a QDomCDATASectionPrivate around as a copy, so every C++
  QDomCDATASectionPrivate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDomCDATASectionPrivate that has a ritual and that
  Python can call so far, 3 names in all: 'cloneNode', 'nodeType', 'save'. It
  can be made from Python, in 3 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDomCDATASectionPrivate::~QDomCDATASectionPrivate()': the
    destructor: Python removes its C++ QDomCDATASectionPrivate by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ QDomCDATASectionPrivate is created at the first use, not by
    'QDomCDATASectionPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDomCDATASectionPrivate back gives a copy the ritual
    made for Python, in a new cute QDomCDATASectionPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDomCDATASectionPrivate'

  #  A C++ QDomCDATASectionPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDomCDATASectionPrivate'

  #  Qt's '~QDomCDATASectionPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QDomCDATASectionPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QDomCDATASectionPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def nodeType(self) -> QDomNode.NodeType:
    """
    Calls Qt's 'QDomNode::NodeType QDomCDATASectionPrivate::nodeType()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomcdatasectionprivate.html#nodeType

    Returns
    -------

    QDomNode.NodeType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QDomNode.NodeType(number)' gives.
    """
    #  QDomNode::NodeType QDomCDATASectionPrivate::nodeType() const
    ritual = 'ritual_ZNK23QDomCDATASectionPrivate8nodeTypeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK23QDomCDATASectionPrivate8nodeTypeEv'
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

  def __copy__(self) -> QDomCDATASectionPrivate:
    """
    Gives a new QDomCDATASectionPrivate made by Qt's copy constructor: a C++
    QDomCDATASectionPrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QDomCDATASectionPrivate(self)

  def __deepcopy__(self, memo: dict) -> QDomCDATASectionPrivate:
    """As '__copy__': C++ copies a QDomCDATASectionPrivate whole."""
    return QDomCDATASectionPrivate(self)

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
    'QDomCDATASectionPrivate::QDomCDATASectionPrivate(QDomDocumentPrivate
    *a0, QDomNodePrivate *parent, const QString &val)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomcdatasectionprivate.html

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
    #  QDomCDATASectionPrivate::QDomCDATASectionPrivate(QDomDocumentPrivate
    #      *a0, QDomNodePrivate *parent, const QString &val)
    self._noteCreation(QDomCDATASectionPrivate, lambda: Rituals.callFrom(
        'QtXml',
        'ritual_ZN23QDomCDATASectionPrivateC1EP19QDomDocumentPrivateP15QDom'
        'NodePrivateRK7QString',
        self._addressOf(d), self._addressOf(parent), val,
    ))

  @overload(THIS, bool)
  @overload(NoneType, bool)
  def __init__(
      self,
      n: Optional[QDomCDATASectionPrivate],
      deep: bool,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QDomCDATASectionPrivate::QDomCDATASectionPrivate(QDomCDATASectionPrivate
    *n, bool deep)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomcdatasectionprivate.html

    Parameters
    ----------

    n : Optional[QDomCDATASectionPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    deep : bool
      Passed on as it is.
    """
    #  QDomCDATASectionPrivate::QDomCDATASectionPrivate(
    #      QDomCDATASectionPrivate *n, bool deep)
    self._noteCreation(QDomCDATASectionPrivate, lambda: Rituals.callFrom(
        'QtXml', 'ritual_ZN23QDomCDATASectionPrivateC1EPS_b',
        self._addressOf(n), deep,
    ))

  @overload(THIS)
  def __init__(self, other: QDomCDATASectionPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QDomCDATASectionPrivate::QDomCDATASectionPrivate(const
    QDomCDATASectionPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomcdatasectionprivate.html

    Parameters
    ----------

    other : QDomCDATASectionPrivate
      Passed on as a value: Qt reads the C++ QDomCDATASectionPrivate, which
      stays Python's own.
    """
    #  QDomCDATASectionPrivate::QDomCDATASectionPrivate(const
    #      QDomCDATASectionPrivate &other)
    self._noteCreation(QDomCDATASectionPrivate, lambda: Rituals.callFrom(
        'QtXml', 'ritual_ZN23QDomCDATASectionPrivateC1ERKS_',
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
    Calls Qt's 'QDomNodePrivate *QDomCDATASectionPrivate::cloneNode(bool
    deep)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomcdatasectionprivate.html#cloneNode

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
    #  QDomNodePrivate *QDomCDATASectionPrivate::cloneNode(bool deep)
    ritual = 'ritual_ZN23QDomCDATASectionPrivate9cloneNodeEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN23QDomCDATASectionPrivate9cloneNodeEb'
    address = self.uglySide.call(ritual, deep)
    return QDomNodePrivate._cuteAt(address)

  @overload(QTextStream, int, int)
  def save(self, s: QTextStream, a1: int, a2: int) -> None:
    """
    Calls Qt's 'void QDomCDATASectionPrivate::save(QTextStream &s, int a1,
    int a2) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdomcdatasectionprivate.html#save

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
    #  void QDomCDATASectionPrivate::save(QTextStream &s, int a1, int a2)
    #      const
    ritual = 'ritual_ZNK23QDomCDATASectionPrivate4saveER11QTextStreamii'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK23QDomCDATASectionPrivate4saveER11QTextStreamii')
    self.uglySide.call(ritual, self._addressOf(s), a1, a2)
