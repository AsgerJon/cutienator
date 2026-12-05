"""
QDomDocumentFragmentPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtXml/6.12.0/QtXml/private/qdom_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QDomDocumentFragmentPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from . import QDomNode, QDomNodePrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QDomDocumentPrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDomDocumentPrivate = WAIT['QDomDocumentPrivate']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDomDocumentFragmentPrivate(QDomNodePrivate):
  """
  The cute side of Qt's QDomDocumentFragmentPrivate: a plain Python object
  standing in front of one C++ QDomDocumentFragmentPrivate.

  It is built on the cute 'QDomNodePrivate', as Qt's
  QDomDocumentFragmentPrivate is built on Qt's QDomNodePrivate, and has
  everything that class has.

  C++ hands a QDomDocumentFragmentPrivate around as a copy, so every C++
  QDomDocumentFragmentPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QDomDocumentFragmentPrivate that has a ritual and
  that Python can call so far, 2 names in all: 'cloneNode', 'nodeType'. It
  can be made from Python, in 3 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDomDocumentFragmentPrivate::~QDomDocumentFragmentPrivate()': the
    destructor: Python removes its C++ QDomDocumentFragmentPrivate by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QDomDocumentFragmentPrivate is created at the first use, not by
    'QDomDocumentFragmentPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDomDocumentFragmentPrivate back gives a copy the
    ritual made for Python, in a new cute QDomDocumentFragmentPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDomDocumentFragmentPrivate'

  #  What C++ makes a QDomDocumentFragmentPrivate of, unasked, where a
  #  QDomDocumentFragmentPrivate is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QDomDocumentFragmentPrivate is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QDomDocumentPrivate',)

  #  A C++ QDomDocumentFragmentPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDomDocumentFragmentPrivate'

  #  Qt's '~QDomDocumentFragmentPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QDomDocumentFragmentPrivate behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN27QDomDocumentFragmentPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def nodeType(self) -> QDomNode.NodeType:
    """
    Calls Qt's 'QDomNode::NodeType QDomDocumentFragmentPrivate::nodeType()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomdocumentfragmentprivate.html#nodeType

    Returns
    -------

    QDomNode.NodeType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QDomNode.NodeType(number)' gives.
    """
    #  QDomNode::NodeType QDomDocumentFragmentPrivate::nodeType() const
    ritual = 'ritual_ZNK27QDomDocumentFragmentPrivate8nodeTypeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK27QDomDocumentFragmentPrivate8nodeTypeEv'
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

  def __copy__(self) -> QDomDocumentFragmentPrivate:
    """
    Gives a new QDomDocumentFragmentPrivate made by Qt's copy constructor: a
    C++ QDomDocumentFragmentPrivate of its own, which Python owns, holding
    what this one holds.
    """
    return QDomDocumentFragmentPrivate(self)

  def __deepcopy__(self, memo: dict) -> QDomDocumentFragmentPrivate:
    """As '__copy__': C++ copies a QDomDocumentFragmentPrivate whole."""
    return QDomDocumentFragmentPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QDomDocumentPrivate)
  @overload(NoneType)
  @overload(QDomDocumentPrivate, QDomNodePrivate)
  @overload(QDomDocumentPrivate, NoneType)
  @overload(NoneType, QDomNodePrivate)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      a0: Optional[QDomDocumentPrivate],
      parent: Optional[QDomNodePrivate] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QDomDocumentFragmentPrivate::QDomDocumentFragmentPrivate(
    QDomDocumentPrivate *a0, QDomNodePrivate *parent)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomdocumentfragmentprivate.html

    Parameters
    ----------

    a0 : Optional[QDomDocumentPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QDomNodePrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QDomDocumentFragmentPrivate::QDomDocumentFragmentPrivate(
    #      QDomDocumentPrivate *a0, QDomNodePrivate *parent)
    self._noteCreation(QDomDocumentFragmentPrivate, lambda: Rituals.callFrom(
        'QtXml',
        'ritual_ZN27QDomDocumentFragmentPrivateC1EP19QDomDocumentPrivateP15'
        'QDomNodePrivate',
        self._addressOf(a0), self._addressOf(parent),
    ))

  @overload(QDomNodePrivate, bool)
  @overload(NoneType, bool)
  def __init__(self, n: Optional[QDomNodePrivate], deep: bool) -> None:
    """
    Notes what was given, for Qt's
    'QDomDocumentFragmentPrivate::QDomDocumentFragmentPrivate(QDomNodePrivate
    *n, bool deep)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomdocumentfragmentprivate.html

    Parameters
    ----------

    n : Optional[QDomNodePrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    deep : bool
      Passed on as it is.
    """
    #  QDomDocumentFragmentPrivate::QDomDocumentFragmentPrivate(
    #      QDomNodePrivate *n, bool deep)
    self._noteCreation(QDomDocumentFragmentPrivate, lambda: Rituals.callFrom(
        'QtXml',
        'ritual_ZN27QDomDocumentFragmentPrivateC1EP15QDomNodePrivateb',
        self._addressOf(n), deep,
    ))

  @overload(THIS)
  def __init__(self, other: QDomDocumentFragmentPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QDomDocumentFragmentPrivate::QDomDocumentFragmentPrivate(const
    QDomDocumentFragmentPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomdocumentfragmentprivate.html

    Parameters
    ----------

    other : QDomDocumentFragmentPrivate
      Passed on as a value: Qt reads the C++ QDomDocumentFragmentPrivate,
      which stays Python's own.
    """
    #  QDomDocumentFragmentPrivate::QDomDocumentFragmentPrivate(const
    #      QDomDocumentFragmentPrivate &other)
    self._noteCreation(QDomDocumentFragmentPrivate, lambda: Rituals.callFrom(
        'QtXml', 'ritual_ZN27QDomDocumentFragmentPrivateC1ERKS_',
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
    Calls Qt's 'QDomNodePrivate *QDomDocumentFragmentPrivate::cloneNode(bool
    deep)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomdocumentfragmentprivate.html#cloneNode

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
    #  QDomNodePrivate *QDomDocumentFragmentPrivate::cloneNode(bool deep)
    ritual = 'ritual_ZN27QDomDocumentFragmentPrivate9cloneNodeEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN27QDomDocumentFragmentPrivate9cloneNodeEb'
    address = self.uglySide.call(ritual, deep)
    return QDomNodePrivate._cuteAt(address)
