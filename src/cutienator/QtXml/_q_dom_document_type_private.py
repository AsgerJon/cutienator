"""
QDomDocumentTypePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtXml/6.12.0/QtXml/private/qdom_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QDomDocumentTypePrivate to be private: it declares the class in a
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


class QDomDocumentTypePrivate(QDomNodePrivate):
  """
  The cute side of Qt's QDomDocumentTypePrivate: a plain Python object
  standing in front of one C++ QDomDocumentTypePrivate.

  It is built on the cute 'QDomNodePrivate', as Qt's QDomDocumentTypePrivate
  is built on Qt's QDomNodePrivate, and has everything that class has.

  C++ hands a QDomDocumentTypePrivate around as a copy, so every C++
  QDomDocumentTypePrivate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDomDocumentTypePrivate that has a ritual and that
  Python can call so far, 9 names in all: 'init', 'cloneNode',
  'insertBefore', 'insertAfter', 'replaceChild', 'removeChild',
  'appendChild', 'nodeType', 'save'. It can be made from Python, in 3 ways;
  see '__init__'. The data members of Qt's QDomDocumentTypePrivate that
  Python can read are attributes, 5 in all: 'entities', 'notations',
  'publicId', 'systemId', 'internalSubset'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDomDocumentTypePrivate::~QDomDocumentTypePrivate()': the
    destructor: Python removes its C++ QDomDocumentTypePrivate by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ QDomDocumentTypePrivate is created at the first use, not by
    'QDomDocumentTypePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDomDocumentTypePrivate back gives a copy the ritual
    made for Python, in a new cute QDomDocumentTypePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDomDocumentTypePrivate'

  #  What C++ makes a QDomDocumentTypePrivate of, unasked, where a
  #  QDomDocumentTypePrivate is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QDomDocumentTypePrivate is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QDomDocumentPrivate',)

  #  A C++ QDomDocumentTypePrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDomDocumentTypePrivate'

  #  Qt's '~QDomDocumentTypePrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QDomDocumentTypePrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QDomDocumentTypePrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDomDocumentTypePrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  entities = Field()
  notations = Field()
  publicId = Field()
  systemId = Field()
  internalSubset = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @entities.GET
  def _getEntities(self) -> Optional[QDomNamedNodeMapPrivate]:
    """
    Reads Qt's data member 'QDomNamedNodeMapPrivate *
    QDomDocumentTypePrivate::entities'.
    """
    #  reads the data member QDomNamedNodeMapPrivate *
    #      QDomDocumentTypePrivate::entities
    address = self.uglySide.call(
        'ritual_get_23QDomDocumentTypePrivate8entities',
    )
    from . import QDomNamedNodeMapPrivate
    return QDomNamedNodeMapPrivate._cuteAt(address)

  @notations.GET
  def _getNotations(self) -> Optional[QDomNamedNodeMapPrivate]:
    """
    Reads Qt's data member 'QDomNamedNodeMapPrivate *
    QDomDocumentTypePrivate::notations'.
    """
    #  reads the data member QDomNamedNodeMapPrivate *
    #      QDomDocumentTypePrivate::notations
    address = self.uglySide.call(
        'ritual_get_23QDomDocumentTypePrivate9notations',
    )
    from . import QDomNamedNodeMapPrivate
    return QDomNamedNodeMapPrivate._cuteAt(address)

  @publicId.GET
  def _getPublicId(self) -> str:
    """
    Reads Qt's data member 'QString QDomDocumentTypePrivate::publicId'.
    """
    #  reads the data member QString QDomDocumentTypePrivate::publicId
    return self.uglySide.call(
        'ritual_get_23QDomDocumentTypePrivate8publicId',
    )

  @systemId.GET
  def _getSystemId(self) -> str:
    """
    Reads Qt's data member 'QString QDomDocumentTypePrivate::systemId'.
    """
    #  reads the data member QString QDomDocumentTypePrivate::systemId
    return self.uglySide.call(
        'ritual_get_23QDomDocumentTypePrivate8systemId',
    )

  @internalSubset.GET
  def _getInternalSubset(self) -> str:
    """
    Reads Qt's data member 'QString QDomDocumentTypePrivate::internalSubset'.
    """
    #  reads the data member QString QDomDocumentTypePrivate::internalSubset
    return self.uglySide.call(
        'ritual_get_23QDomDocumentTypePrivate14internalSubset',
    )

  def nodeType(self) -> QDomNode.NodeType:
    """
    Calls Qt's 'QDomNode::NodeType QDomDocumentTypePrivate::nodeType()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomdocumenttypeprivate.html#nodeType

    Returns
    -------

    QDomNode.NodeType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QDomNode.NodeType(number)' gives.
    """
    #  QDomNode::NodeType QDomDocumentTypePrivate::nodeType() const
    ritual = 'ritual_ZNK23QDomDocumentTypePrivate8nodeTypeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK23QDomDocumentTypePrivate8nodeTypeEv'
    return QDomNode.NodeType(self.uglySide.call(ritual))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @entities.SET
  def _setEntities(self, value: QDomNamedNodeMapPrivate) -> None:
    """
    Writes Qt's data member 'QDomNamedNodeMapPrivate *
    QDomDocumentTypePrivate::entities'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QDomNamedNodeMapPrivate
    if not isinstance(value, (QDomNamedNodeMapPrivate, NoneType)):
      raise TypeException(
          'entities', value, QDomNamedNodeMapPrivate, NoneType)
    #  writes the data member QDomNamedNodeMapPrivate *
    #      QDomDocumentTypePrivate::entities
    self.uglySide.call(
        'ritual_set_23QDomDocumentTypePrivate8entities',
        self._addressOf(value),
    )

  @notations.SET
  def _setNotations(self, value: QDomNamedNodeMapPrivate) -> None:
    """
    Writes Qt's data member 'QDomNamedNodeMapPrivate *
    QDomDocumentTypePrivate::notations'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QDomNamedNodeMapPrivate
    if not isinstance(value, (QDomNamedNodeMapPrivate, NoneType)):
      raise TypeException(
          'notations', value, QDomNamedNodeMapPrivate, NoneType)
    #  writes the data member QDomNamedNodeMapPrivate *
    #      QDomDocumentTypePrivate::notations
    self.uglySide.call(
        'ritual_set_23QDomDocumentTypePrivate9notations',
        self._addressOf(value),
    )

  @publicId.SET
  def _setPublicId(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDomDocumentTypePrivate::publicId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('publicId', value, str)
    #  writes the data member QString QDomDocumentTypePrivate::publicId
    self.uglySide.call(
        'ritual_set_23QDomDocumentTypePrivate8publicId', value,
    )

  @systemId.SET
  def _setSystemId(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDomDocumentTypePrivate::systemId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('systemId', value, str)
    #  writes the data member QString QDomDocumentTypePrivate::systemId
    self.uglySide.call(
        'ritual_set_23QDomDocumentTypePrivate8systemId', value,
    )

  @internalSubset.SET
  def _setInternalSubset(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QDomDocumentTypePrivate::internalSubset'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('internalSubset', value, str)
    #  writes the data member QString QDomDocumentTypePrivate::internalSubset
    self.uglySide.call(
        'ritual_set_23QDomDocumentTypePrivate14internalSubset', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDomDocumentTypePrivate:
    """
    Gives a new QDomDocumentTypePrivate made by Qt's copy constructor: a C++
    QDomDocumentTypePrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QDomDocumentTypePrivate(self)

  def __deepcopy__(self, memo: dict) -> QDomDocumentTypePrivate:
    """As '__copy__': C++ copies a QDomDocumentTypePrivate whole."""
    return QDomDocumentTypePrivate(self)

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
    'QDomDocumentTypePrivate::QDomDocumentTypePrivate(QDomDocumentPrivate
    *a0, QDomNodePrivate *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomdocumenttypeprivate.html

    Parameters
    ----------

    a0 : Optional[QDomDocumentPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QDomNodePrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QDomDocumentTypePrivate::QDomDocumentTypePrivate(QDomDocumentPrivate
    #      *a0, QDomNodePrivate *parent)
    self._noteCreation(QDomDocumentTypePrivate, lambda: Rituals.callFrom(
        'QtXml',
        'ritual_ZN23QDomDocumentTypePrivateC1EP19QDomDocumentPrivateP15QDom'
        'NodePrivate',
        self._addressOf(a0), self._addressOf(parent),
    ))

  @overload(THIS, bool)
  @overload(NoneType, bool)
  def __init__(
      self,
      n: Optional[QDomDocumentTypePrivate],
      deep: bool,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QDomDocumentTypePrivate::QDomDocumentTypePrivate(QDomDocumentTypePrivate
    *n, bool deep)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomdocumenttypeprivate.html

    Parameters
    ----------

    n : Optional[QDomDocumentTypePrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    deep : bool
      Passed on as it is.
    """
    #  QDomDocumentTypePrivate::QDomDocumentTypePrivate(
    #      QDomDocumentTypePrivate *n, bool deep)
    self._noteCreation(QDomDocumentTypePrivate, lambda: Rituals.callFrom(
        'QtXml', 'ritual_ZN23QDomDocumentTypePrivateC1EPS_b',
        self._addressOf(n), deep,
    ))

  @overload(THIS)
  def __init__(self, other: QDomDocumentTypePrivate) -> None:
    """
    Notes what was given, for Qt's
    'QDomDocumentTypePrivate::QDomDocumentTypePrivate(const
    QDomDocumentTypePrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomdocumenttypeprivate.html

    Parameters
    ----------

    other : QDomDocumentTypePrivate
      Passed on as a value: Qt reads the C++ QDomDocumentTypePrivate, which
      stays Python's own.
    """
    #  QDomDocumentTypePrivate::QDomDocumentTypePrivate(const
    #      QDomDocumentTypePrivate &other)
    self._noteCreation(QDomDocumentTypePrivate, lambda: Rituals.callFrom(
        'QtXml', 'ritual_ZN23QDomDocumentTypePrivateC1ERKS_',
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

  def init(self) -> None:
    """
    Calls Qt's 'void QDomDocumentTypePrivate::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qdomdocumenttypeprivate.html#init
    """
    #  void QDomDocumentTypePrivate::init()
    self.uglySide.call('ritual_ZN23QDomDocumentTypePrivate4initEv')

  @overload()
  @overload(bool)
  def cloneNode(self, deep: bool = True) -> Optional[QDomNodePrivate]:
    """
    Calls Qt's 'QDomNodePrivate *QDomDocumentTypePrivate::cloneNode(bool
    deep)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomdocumenttypeprivate.html#cloneNode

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
    #  QDomNodePrivate *QDomDocumentTypePrivate::cloneNode(bool deep)
    ritual = 'ritual_ZN23QDomDocumentTypePrivate9cloneNodeEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN23QDomDocumentTypePrivate9cloneNodeEb'
    address = self.uglySide.call(ritual, deep)
    return QDomNodePrivate._cuteAt(address)

  @overload(QDomNodePrivate, QDomNodePrivate)
  @overload(QDomNodePrivate, NoneType)
  @overload(NoneType, QDomNodePrivate)
  @overload(NoneType, NoneType)
  def insertBefore(
      self,
      newChild: Optional[QDomNodePrivate],
      refChild: Optional[QDomNodePrivate],
  ) -> Optional[QDomNodePrivate]:
    """
    Calls Qt's 'QDomNodePrivate
    *QDomDocumentTypePrivate::insertBefore(QDomNodePrivate *newChild,
    QDomNodePrivate *refChild)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomdocumenttypeprivate.html#insertBefore

    Parameters
    ----------

    newChild : Optional[QDomNodePrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    refChild : Optional[QDomNodePrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QDomNodePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDomNodePrivate *QDomDocumentTypePrivate::insertBefore(QDomNodePrivate
    #      *newChild, QDomNodePrivate *refChild)
    ritual = (
        'ritual_ZN23QDomDocumentTypePrivate12insertBeforeEP15QDomNodePrivat'
        'eS1_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN23QDomDocumentTypePrivate12insertBeforeEP15QDomNode'
          'PrivateS1_')
    address = self.uglySide.call(
        ritual, self._addressOf(newChild), self._addressOf(refChild),
    )
    return QDomNodePrivate._cuteAt(address)

  @overload(QDomNodePrivate, QDomNodePrivate)
  @overload(QDomNodePrivate, NoneType)
  @overload(NoneType, QDomNodePrivate)
  @overload(NoneType, NoneType)
  def insertAfter(
      self,
      newChild: Optional[QDomNodePrivate],
      refChild: Optional[QDomNodePrivate],
  ) -> Optional[QDomNodePrivate]:
    """
    Calls Qt's 'QDomNodePrivate
    *QDomDocumentTypePrivate::insertAfter(QDomNodePrivate *newChild,
    QDomNodePrivate *refChild)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomdocumenttypeprivate.html#insertAfter

    Parameters
    ----------

    newChild : Optional[QDomNodePrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    refChild : Optional[QDomNodePrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QDomNodePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDomNodePrivate *QDomDocumentTypePrivate::insertAfter(QDomNodePrivate
    #      *newChild, QDomNodePrivate *refChild)
    ritual = (
        'ritual_ZN23QDomDocumentTypePrivate11insertAfterEP15QDomNodePrivate'
        'S1_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN23QDomDocumentTypePrivate11insertAfterEP15QDomNodeP'
          'rivateS1_')
    address = self.uglySide.call(
        ritual, self._addressOf(newChild), self._addressOf(refChild),
    )
    return QDomNodePrivate._cuteAt(address)

  @overload(QDomNodePrivate, QDomNodePrivate)
  @overload(QDomNodePrivate, NoneType)
  @overload(NoneType, QDomNodePrivate)
  @overload(NoneType, NoneType)
  def replaceChild(
      self,
      newChild: Optional[QDomNodePrivate],
      oldChild: Optional[QDomNodePrivate],
  ) -> Optional[QDomNodePrivate]:
    """
    Calls Qt's 'QDomNodePrivate
    *QDomDocumentTypePrivate::replaceChild(QDomNodePrivate *newChild,
    QDomNodePrivate *oldChild)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomdocumenttypeprivate.html#replaceChild

    Parameters
    ----------

    newChild : Optional[QDomNodePrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    oldChild : Optional[QDomNodePrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QDomNodePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDomNodePrivate *QDomDocumentTypePrivate::replaceChild(QDomNodePrivate
    #      *newChild, QDomNodePrivate *oldChild)
    ritual = (
        'ritual_ZN23QDomDocumentTypePrivate12replaceChildEP15QDomNodePrivat'
        'eS1_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN23QDomDocumentTypePrivate12replaceChildEP15QDomNode'
          'PrivateS1_')
    address = self.uglySide.call(
        ritual, self._addressOf(newChild), self._addressOf(oldChild),
    )
    return QDomNodePrivate._cuteAt(address)

  @overload(QDomNodePrivate)
  @overload(NoneType)
  def removeChild(
      self,
      oldChild: Optional[QDomNodePrivate],
  ) -> Optional[QDomNodePrivate]:
    """
    Calls Qt's 'QDomNodePrivate
    *QDomDocumentTypePrivate::removeChild(QDomNodePrivate *oldChild)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomdocumenttypeprivate.html#removeChild

    Parameters
    ----------

    oldChild : Optional[QDomNodePrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QDomNodePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDomNodePrivate *QDomDocumentTypePrivate::removeChild(QDomNodePrivate
    #      *oldChild)
    ritual = (
        'ritual_ZN23QDomDocumentTypePrivate11removeChildEP15QDomNodePrivate')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN23QDomDocumentTypePrivate11removeChildEP15QDomNodeP'
          'rivate')
    address = self.uglySide.call(ritual, self._addressOf(oldChild))
    return QDomNodePrivate._cuteAt(address)

  @overload(QDomNodePrivate)
  @overload(NoneType)
  def appendChild(
      self,
      newChild: Optional[QDomNodePrivate],
  ) -> Optional[QDomNodePrivate]:
    """
    Calls Qt's 'QDomNodePrivate
    *QDomDocumentTypePrivate::appendChild(QDomNodePrivate *newChild)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomdocumenttypeprivate.html#appendChild

    Parameters
    ----------

    newChild : Optional[QDomNodePrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QDomNodePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDomNodePrivate *QDomDocumentTypePrivate::appendChild(QDomNodePrivate
    #      *newChild)
    ritual = (
        'ritual_ZN23QDomDocumentTypePrivate11appendChildEP15QDomNodePrivate')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN23QDomDocumentTypePrivate11appendChildEP15QDomNodeP'
          'rivate')
    address = self.uglySide.call(ritual, self._addressOf(newChild))
    return QDomNodePrivate._cuteAt(address)

  @overload(QTextStream, int, int)
  def save(self, s: QTextStream, a1: int, indent: int) -> None:
    """
    Calls Qt's 'void QDomDocumentTypePrivate::save(QTextStream &s, int a1,
    int a2) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdomdocumenttypeprivate.html#save

    Parameters
    ----------

    s : QTextStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    a1 : int
      Passed on as it is.

    indent : int
      Passed on as it is.
    """
    #  void QDomDocumentTypePrivate::save(QTextStream &s, int a1, int a2)
    #      const
    ritual = 'ritual_ZNK23QDomDocumentTypePrivate4saveER11QTextStreamii'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK23QDomDocumentTypePrivate4saveER11QTextStreamii')
    self.uglySide.call(ritual, self._addressOf(s), a1, indent)
