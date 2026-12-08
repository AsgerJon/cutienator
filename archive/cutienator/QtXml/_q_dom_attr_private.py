"""
QDomAttrPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtXml/6.12.0/QtXml/private/qdom_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QDomAttrPrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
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


class QDomAttrPrivate(QDomNodePrivate):
  """
  The cute side of Qt's QDomAttrPrivate: a plain Python object standing in
  front of one C++ QDomAttrPrivate.

  It is built on the cute 'QDomNodePrivate', as Qt's QDomAttrPrivate is built
  on Qt's QDomNodePrivate, and has everything that class has.

  C++ hands a QDomAttrPrivate around as a copy, so every C++ QDomAttrPrivate
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDomAttrPrivate that has a ritual and that Python
  can call so far, 5 names in all: 'specified', 'setNodeValue', 'cloneNode',
  'nodeType', 'save'. It can be made from Python, in 4 ways; see '__init__'.
  The data members of Qt's QDomAttrPrivate that Python can read are
  attributes, 1 in all: 'm_specified'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDomAttrPrivate::~QDomAttrPrivate()': the destructor: Python
    removes its C++ QDomAttrPrivate by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QDomAttrPrivate is created at the first use, not by
    'QDomAttrPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDomAttrPrivate back gives a copy the ritual made for
    Python, in a new cute QDomAttrPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDomAttrPrivate'

  #  A C++ QDomAttrPrivate Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDomAttrPrivate'

  #  Qt's '~QDomAttrPrivate()'. Naming it makes this a value class: Python
  #  owns every C++ QDomAttrPrivate behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QDomAttrPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDomAttrPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_specified = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_specified.GET
  def _getM_specified(self) -> bool:
    """
    Reads Qt's data member 'bool QDomAttrPrivate::m_specified'.
    """
    #  reads the data member bool QDomAttrPrivate::m_specified
    return self.uglySide.call('ritual_get_15QDomAttrPrivate11m_specified')

  def specified(self) -> bool:
    """
    Calls Qt's 'bool QDomAttrPrivate::specified() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdomattrprivate.html#specified
    """
    #  bool QDomAttrPrivate::specified() const
    return self.uglySide.call('ritual_ZNK15QDomAttrPrivate9specifiedEv')

  def nodeType(self) -> QDomNode.NodeType:
    """
    Calls Qt's 'QDomNode::NodeType QDomAttrPrivate::nodeType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdomattrprivate.html#nodeType

    Returns
    -------

    QDomNode.NodeType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QDomNode.NodeType(number)' gives.
    """
    #  QDomNode::NodeType QDomAttrPrivate::nodeType() const
    ritual = 'ritual_ZNK15QDomAttrPrivate8nodeTypeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QDomAttrPrivate8nodeTypeEv'
    return QDomNode.NodeType(self.uglySide.call(ritual))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_specified.SET
  def _setM_specified(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QDomAttrPrivate::m_specified'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_specified', value, bool)
    #  writes the data member bool QDomAttrPrivate::m_specified
    self.uglySide.call('ritual_set_15QDomAttrPrivate11m_specified', value)

  @overload(str)
  def setNodeValue(self, v: str) -> None:
    """
    Calls Qt's 'void QDomAttrPrivate::setNodeValue(const QString &v)'.

    Qt's own words: https://doc.qt.io/qt-6/qdomattrprivate.html#setNodeValue

    Parameters
    ----------

    v : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QDomAttrPrivate::setNodeValue(const QString &v)
    ritual = 'ritual_ZN15QDomAttrPrivate12setNodeValueERK7QString'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN15QDomAttrPrivate12setNodeValueERK7QString'
    self.uglySide.call(ritual, v)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDomAttrPrivate:
    """
    Gives a new QDomAttrPrivate made by Qt's copy constructor: a C++
    QDomAttrPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QDomAttrPrivate(self)

  def __deepcopy__(self, memo: dict) -> QDomAttrPrivate:
    """As '__copy__': C++ copies a QDomAttrPrivate whole."""
    return QDomAttrPrivate(self)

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
      name: str,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QDomAttrPrivate::QDomAttrPrivate(QDomDocumentPrivate *a0,
    QDomNodePrivate *a1, const QString &name)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomattrprivate.html#QDomAttrPrivate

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
    """
    #  QDomAttrPrivate::QDomAttrPrivate(QDomDocumentPrivate *a0,
    #      QDomNodePrivate *a1, const QString &name)
    self._noteCreation(QDomAttrPrivate, lambda: Rituals.callFrom(
        'QtXml',
        'ritual_ZN15QDomAttrPrivateC1EP19QDomDocumentPrivateP15QDomNodePriv'
        'ateRK7QString',
        self._addressOf(d), self._addressOf(parent), name,
    ))

  @overload(QDomDocumentPrivate, QDomNodePrivate, str, str)
  @overload(QDomDocumentPrivate, NoneType, str, str)
  @overload(NoneType, QDomNodePrivate, str, str)
  @overload(NoneType, NoneType, str, str)
  def __init__(
      self,
      d: Optional[QDomDocumentPrivate],
      p: Optional[QDomNodePrivate],
      nsURI: str,
      qName: str,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QDomAttrPrivate::QDomAttrPrivate(QDomDocumentPrivate *a0,
    QDomNodePrivate *a1, const QString &nsURI, const QString &qName)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomattrprivate.html#QDomAttrPrivate

    Parameters
    ----------

    d : Optional[QDomDocumentPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    p : Optional[QDomNodePrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    nsURI : str
      Passed on as it is: a QString is made of it for the call.

    qName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QDomAttrPrivate::QDomAttrPrivate(QDomDocumentPrivate *a0,
    #      QDomNodePrivate *a1, const QString &nsURI, const QString &qName)
    self._noteCreation(QDomAttrPrivate, lambda: Rituals.callFrom(
        'QtXml',
        'ritual_ZN15QDomAttrPrivateC1EP19QDomDocumentPrivateP15QDomNodePriv'
        'ateRK7QStringS6_',
        self._addressOf(d), self._addressOf(p), nsURI, qName,
    ))

  @overload(THIS, bool)
  @overload(NoneType, bool)
  def __init__(self, n: Optional[QDomAttrPrivate], deep: bool) -> None:
    """
    Notes what was given, for Qt's
    'QDomAttrPrivate::QDomAttrPrivate(QDomAttrPrivate *n, bool deep)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomattrprivate.html#QDomAttrPrivate

    Parameters
    ----------

    n : Optional[QDomAttrPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    deep : bool
      Passed on as it is.
    """
    #  QDomAttrPrivate::QDomAttrPrivate(QDomAttrPrivate *n, bool deep)
    self._noteCreation(QDomAttrPrivate, lambda: Rituals.callFrom(
        'QtXml', 'ritual_ZN15QDomAttrPrivateC1EPS_b',
        self._addressOf(n), deep,
    ))

  @overload(THIS)
  def __init__(self, other: QDomAttrPrivate) -> None:
    """
    Notes what was given, for Qt's 'QDomAttrPrivate::QDomAttrPrivate(const
    QDomAttrPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomattrprivate.html#QDomAttrPrivate

    Parameters
    ----------

    other : QDomAttrPrivate
      Passed on as a value: Qt reads the C++ QDomAttrPrivate, which stays
      Python's own.
    """
    #  QDomAttrPrivate::QDomAttrPrivate(const QDomAttrPrivate &other)
    self._noteCreation(QDomAttrPrivate, lambda: Rituals.callFrom(
        'QtXml', 'ritual_ZN15QDomAttrPrivateC1ERKS_', self._valueOf(other),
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
    Calls Qt's 'QDomNodePrivate *QDomAttrPrivate::cloneNode(bool deep)'.

    Qt's own words: https://doc.qt.io/qt-6/qdomattrprivate.html#cloneNode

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
    #  QDomNodePrivate *QDomAttrPrivate::cloneNode(bool deep)
    ritual = 'ritual_ZN15QDomAttrPrivate9cloneNodeEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN15QDomAttrPrivate9cloneNodeEb'
    address = self.uglySide.call(ritual, deep)
    return QDomNodePrivate._cuteAt(address)

  @overload(QTextStream, int, int)
  def save(self, s: QTextStream, a1: int, a2: int) -> None:
    """
    Calls Qt's 'void QDomAttrPrivate::save(QTextStream &s, int a1, int a2)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qdomattrprivate.html#save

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
    #  void QDomAttrPrivate::save(QTextStream &s, int a1, int a2) const
    ritual = 'ritual_ZNK15QDomAttrPrivate4saveER11QTextStreamii'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QDomAttrPrivate4saveER11QTextStreamii'
    self.uglySide.call(ritual, self._addressOf(s), a1, a2)
