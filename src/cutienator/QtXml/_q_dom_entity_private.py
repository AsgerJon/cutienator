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

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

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
  can call so far, 3 names in all: 'cloneNode', 'nodeType', 'save'. None can
  be made from Python: one comes out of a function of another class that
  gives one back. The data members of Qt's QDomEntityPrivate that Python can
  read are attributes, 3 in all: 'm_sys', 'm_pub', 'm_notationName'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDomEntityPrivate::~QDomEntityPrivate()': the destructor: Python
    removes its C++ QDomEntityPrivate by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 3 leans on 'QDomNodePrivate.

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
  - Each name of Qt's QDomEntityPrivate that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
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

  #  A C++ QDomEntityPrivate Python makes is of a C++ class of ours, in which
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    - Qt's 'QDomEntityPrivate::QDomEntityPrivate(QDomDocumentPrivate *a0,
      QDomNodePrivate *parent, const QString &name, const QString &pub, const
      QString &sys, const QString &notation)': leans on
      'QDomNodePrivate::QDomNodePrivate(QDomDocumentPrivate*,
      QDomNodePrivate*)', which Qt's source does not mark for use from
      outside Qt and has no code for that could be taken.
    - Qt's 'QDomEntityPrivate::QDomEntityPrivate(QDomEntityPrivate *n, bool
      deep)': leans on 'QDomNodePrivate::QDomNodePrivate(QDomNodePrivate*,
      bool)', which Qt's source does not mark for use from outside Qt and has
      no code for that could be taken.
    - Qt's 'QDomEntityPrivate::QDomEntityPrivate(const QDomEntityPrivate
      &other)': leans on 'QDomNodePrivate::QDomNodePrivate(QDomNodePrivate*,
      bool)', which Qt's source does not mark for use from outside Qt and has
      no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDomEntityPrivate.__init__' has no cute function yet. Qt's "
        "'QDomEntityPrivate::QDomEntityPrivate(QDomDocumentPrivate *a0, "
        "QDomNodePrivate *parent, const QString &name, const QString &pub, "
        "const QString &sys, const QString &notation)': leans on "
        "'QDomNodePrivate::QDomNodePrivate(QDomDocumentPrivate*, "
        "QDomNodePrivate*)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken. Qt's "
        "'QDomEntityPrivate::QDomEntityPrivate(QDomEntityPrivate *n, bool "
        "deep)': leans on "
        "'QDomNodePrivate::QDomNodePrivate(QDomNodePrivate*, bool)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken. Qt's "
        "'QDomEntityPrivate::QDomEntityPrivate(const QDomEntityPrivate "
        "&other)': leans on "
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
    address = self.uglySide.call(
        'ritual_ZN17QDomEntityPrivate9cloneNodeEb', deep,
    )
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
    self.uglySide.call(
        'ritual_ZNK17QDomEntityPrivate4saveER11QTextStreamii',
        self._addressOf(s), a1, a2,
    )
