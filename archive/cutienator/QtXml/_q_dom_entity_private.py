"""
QDomEntityPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtXml/6.12.0/QtXml/private/qdom_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QDomEntityPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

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


class QDomEntityPrivate(QDomNodePrivate):
  """
  The cute side of Qt's QDomEntityPrivate: a plain Python object standing in
  front of one C++ QDomEntityPrivate.

  It is built on the cute 'QDomNodePrivate', as Qt's QDomEntityPrivate is
  built on Qt's QDomNodePrivate, and has everything that class has.

  C++ hands a QDomEntityPrivate around as a copy, so every C++
  QDomEntityPrivate behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDomEntityPrivate that has a ritual and that Python
  can call so far, 3 names in all: 'cloneNode', 'nodeType', 'save'. It can be
  made from Python, in 3 ways; see '__init__'. The data members of Qt's
  QDomEntityPrivate that Python can read are attributes, 3 in all: 'm_sys',
  'm_pub', 'm_notationName'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDomEntityPrivate::~QDomEntityPrivate()': the destructor: Python
    removes its C++ QDomEntityPrivate by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QDomEntityPrivate is created at the first use, not by
    'QDomEntityPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDomEntityPrivate back gives a copy the ritual made
    for Python, in a new cute QDomEntityPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDomEntityPrivate'

  #  A C++ QDomEntityPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDomEntityPrivate'

  #  Qt's '~QDomEntityPrivate()'. Naming it makes this a value class: Python
  #  owns every C++ QDomEntityPrivate behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QDomEntityPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDomEntityPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_sys = Field()
  m_pub = Field()
  m_notationName = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sys.GET
  def _getM_sys(self) -> str:
    """
    Reads Qt's data member 'QString QDomEntityPrivate::m_sys'.
    """
    #  reads the data member QString QDomEntityPrivate::m_sys
    return self.uglySide.call('ritual_get_17QDomEntityPrivate5m_sys')

  @m_pub.GET
  def _getM_pub(self) -> str:
    """
    Reads Qt's data member 'QString QDomEntityPrivate::m_pub'.
    """
    #  reads the data member QString QDomEntityPrivate::m_pub
    return self.uglySide.call('ritual_get_17QDomEntityPrivate5m_pub')

  @m_notationName.GET
  def _getM_notationName(self) -> str:
    """
    Reads Qt's data member 'QString QDomEntityPrivate::m_notationName'.
    """
    #  reads the data member QString QDomEntityPrivate::m_notationName
    return self.uglySide.call(
        'ritual_get_17QDomEntityPrivate14m_notationName',
    )

  def nodeType(self) -> QDomNode.NodeType:
    """
    Calls Qt's 'QDomNode::NodeType QDomEntityPrivate::nodeType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdomentityprivate.html#nodeType

    Returns
    -------

    QDomNode.NodeType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QDomNode.NodeType(number)' gives.
    """
    #  QDomNode::NodeType QDomEntityPrivate::nodeType() const
    ritual = 'ritual_ZNK17QDomEntityPrivate8nodeTypeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK17QDomEntityPrivate8nodeTypeEv'
    return QDomNode.NodeType(self.uglySide.call(ritual))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sys.SET
  def _setM_sys(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDomEntityPrivate::m_sys'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_sys', value, str)
    #  writes the data member QString QDomEntityPrivate::m_sys
    self.uglySide.call('ritual_set_17QDomEntityPrivate5m_sys', value)

  @m_pub.SET
  def _setM_pub(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDomEntityPrivate::m_pub'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_pub', value, str)
    #  writes the data member QString QDomEntityPrivate::m_pub
    self.uglySide.call('ritual_set_17QDomEntityPrivate5m_pub', value)

  @m_notationName.SET
  def _setM_notationName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDomEntityPrivate::m_notationName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_notationName', value, str)
    #  writes the data member QString QDomEntityPrivate::m_notationName
    self.uglySide.call(
        'ritual_set_17QDomEntityPrivate14m_notationName', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDomEntityPrivate:
    """
    Gives a new QDomEntityPrivate made by Qt's copy constructor: a C++
    QDomEntityPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QDomEntityPrivate(self)

  def __deepcopy__(self, memo: dict) -> QDomEntityPrivate:
    """As '__copy__': C++ copies a QDomEntityPrivate whole."""
    return QDomEntityPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QDomDocumentPrivate, QDomNodePrivate, str, str, str, str)
  @overload(QDomDocumentPrivate, NoneType, str, str, str, str)
  @overload(NoneType, QDomNodePrivate, str, str, str, str)
  @overload(NoneType, NoneType, str, str, str, str)
  def __init__(
      self,
      d: Optional[QDomDocumentPrivate],
      parent: Optional[QDomNodePrivate],
      name: str,
      pub: str,
      sys: str,
      notation: str,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QDomEntityPrivate::QDomEntityPrivate(QDomDocumentPrivate *a0,
    QDomNodePrivate *parent, const QString &name, const QString &pub, const
    QString &sys, const QString &notation)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomentityprivate.html#QDomEntityPrivate

    Parameters
    ----------

    d : Optional[QDomDocumentPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QDomNodePrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    name : str
      Passed on as it is: a QString is made of it for the call.

    pub : str
      Passed on as it is: a QString is made of it for the call.

    sys : str
      Passed on as it is: a QString is made of it for the call.

    notation : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QDomEntityPrivate::QDomEntityPrivate(QDomDocumentPrivate *a0,
    #      QDomNodePrivate *parent, const QString &name, const QString &pub,
    #      const QString &sys, const QString &notation)
    self._noteCreation(QDomEntityPrivate, lambda: Rituals.callFrom(
        'QtXml',
        'ritual_ZN17QDomEntityPrivateC1EP19QDomDocumentPrivateP15QDomNodePr'
        'ivateRK7QStringS6_S6_S6_',
        self._addressOf(d), self._addressOf(parent), name, pub, sys,
        notation,
    ))

  @overload(THIS, bool)
  @overload(NoneType, bool)
  def __init__(self, n: Optional[QDomEntityPrivate], deep: bool) -> None:
    """
    Notes what was given, for Qt's
    'QDomEntityPrivate::QDomEntityPrivate(QDomEntityPrivate *n, bool deep)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomentityprivate.html#QDomEntityPrivate

    Parameters
    ----------

    n : Optional[QDomEntityPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    deep : bool
      Passed on as it is.
    """
    #  QDomEntityPrivate::QDomEntityPrivate(QDomEntityPrivate *n, bool deep)
    self._noteCreation(QDomEntityPrivate, lambda: Rituals.callFrom(
        'QtXml', 'ritual_ZN17QDomEntityPrivateC1EPS_b',
        self._addressOf(n), deep,
    ))

  @overload(THIS)
  def __init__(self, other: QDomEntityPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QDomEntityPrivate::QDomEntityPrivate(const QDomEntityPrivate &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomentityprivate.html#QDomEntityPrivate

    Parameters
    ----------

    other : QDomEntityPrivate
      Passed on as a value: Qt reads the C++ QDomEntityPrivate, which stays
      Python's own.
    """
    #  QDomEntityPrivate::QDomEntityPrivate(const QDomEntityPrivate &other)
    self._noteCreation(QDomEntityPrivate, lambda: Rituals.callFrom(
        'QtXml', 'ritual_ZN17QDomEntityPrivateC1ERKS_', self._valueOf(other),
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
    Calls Qt's 'QDomNodePrivate *QDomEntityPrivate::cloneNode(bool deep)'.

    Qt's own words: https://doc.qt.io/qt-6/qdomentityprivate.html#cloneNode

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
    #  QDomNodePrivate *QDomEntityPrivate::cloneNode(bool deep)
    ritual = 'ritual_ZN17QDomEntityPrivate9cloneNodeEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QDomEntityPrivate9cloneNodeEb'
    address = self.uglySide.call(ritual, deep)
    return QDomNodePrivate._cuteAt(address)

  @overload(QTextStream, int, int)
  def save(self, s: QTextStream, a1: int, a2: int) -> None:
    """
    Calls Qt's 'void QDomEntityPrivate::save(QTextStream &s, int a1, int a2)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qdomentityprivate.html#save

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
    #  void QDomEntityPrivate::save(QTextStream &s, int a1, int a2) const
    ritual = 'ritual_ZNK17QDomEntityPrivate4saveER11QTextStreamii'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK17QDomEntityPrivate4saveER11QTextStreamii'
    self.uglySide.call(ritual, self._addressOf(s), a1, a2)
