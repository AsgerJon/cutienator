"""
QDomDocumentPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtXml/6.12.0/QtXml/private/qdom_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QDomDocumentPrivate to be private: it declares the class in a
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
  from typing import Never, Optional

  from ..QtCore import QTextStream
  from . import QDomDocumentFragmentPrivate, QDomDocumentTypePrivate
  from . import QDomElementPrivate, QDomImplementationPrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDomDocumentTypePrivate = WAIT['QDomDocumentTypePrivate']
  QTextStream = WAIT['QTextStream']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDomDocumentPrivate(QDomNodePrivate):
  """
  The cute side of Qt's QDomDocumentPrivate: a plain Python object standing
  in front of one C++ QDomDocumentPrivate.

  It is built on the cute 'QDomNodePrivate', as Qt's QDomDocumentPrivate is
  built on Qt's QDomNodePrivate, and has everything that class has.

  C++ hands a QDomDocumentPrivate around as a copy, so every C++
  QDomDocumentPrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDomDocumentPrivate that has a ritual and that
  Python can call so far, 9 names in all: 'doctype', 'implementation',
  'documentElement', 'createDocumentFragment', 'importNode', 'cloneNode',
  'nodeType', 'clear', 'saveDocument'. It can be made from Python, in 5 ways;
  see '__init__'. The data members of Qt's QDomDocumentPrivate that Python
  can read are attributes, 1 in all: 'nodeListTime'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDomDocumentPrivate::~QDomDocumentPrivate()': the destructor:
    Python removes its C++ QDomDocumentPrivate by it, and has no other use
    for it.

  What has no ritual
  ------------------

  10 of the 25 functions Qt declares: 10 leans on 'QDomImplementationPrivate.

  What to expect
  --------------

  - The C++ QDomDocumentPrivate is created at the first use, not by
    'QDomDocumentPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDomDocumentPrivate back gives a copy the ritual made
    for Python, in a new cute QDomDocumentPrivate.
  - Each name of Qt's QDomDocumentPrivate that has no cute function yet,
    'createAttribute', 'createAttributeNS', 'createCDATASection',
    'createComment', 'createElement', 'createElementNS',
    'createEntityReference', 'createProcessingInstruction', 'createTextNode',
    'setContent', holds a function that raises 'NotImplementedError', and its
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
  __qt_class__ = 'QDomDocumentPrivate'

  #  What C++ makes a QDomDocumentPrivate of, unasked, where a
  #  QDomDocumentPrivate is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QDomDocumentPrivate is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('str', 'QDomDocumentTypePrivate',)

  #  A C++ QDomDocumentPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDomDocumentPrivate'

  #  Qt's '~QDomDocumentPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QDomDocumentPrivate behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QDomDocumentPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDomDocumentPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  nodeListTime = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @nodeListTime.GET
  def _getNodeListTime(self) -> int:
    """
    Reads Qt's data member 'long QDomDocumentPrivate::nodeListTime'.
    """
    #  reads the data member long QDomDocumentPrivate::nodeListTime
    return self.uglySide.call(
        'ritual_get_19QDomDocumentPrivate12nodeListTime',
    )

  def nodeType(self) -> QDomNode.NodeType:
    """
    Calls Qt's 'QDomNode::NodeType QDomDocumentPrivate::nodeType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdomdocumentprivate.html#nodeType

    Returns
    -------

    QDomNode.NodeType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QDomNode.NodeType(number)' gives.
    """
    #  QDomNode::NodeType QDomDocumentPrivate::nodeType() const
    ritual = 'ritual_ZNK19QDomDocumentPrivate8nodeTypeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK19QDomDocumentPrivate8nodeTypeEv'
    return QDomNode.NodeType(self.uglySide.call(ritual))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @nodeListTime.SET
  def _setNodeListTime(self, value: int) -> None:
    """
    Writes Qt's data member 'long QDomDocumentPrivate::nodeListTime'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('nodeListTime', value, int)
    #  writes the data member long QDomDocumentPrivate::nodeListTime
    self.uglySide.call(
        'ritual_set_19QDomDocumentPrivate12nodeListTime', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDomDocumentPrivate:
    """
    Gives a new QDomDocumentPrivate made by Qt's copy constructor: a C++
    QDomDocumentPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QDomDocumentPrivate(self)

  def __deepcopy__(self, memo: dict) -> QDomDocumentPrivate:
    """As '__copy__': C++ copies a QDomDocumentPrivate whole."""
    return QDomDocumentPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QDomDocumentPrivate::QDomDocumentPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomdocumentprivate.html#QDomDocumentPrivate
    """
    #  QDomDocumentPrivate::QDomDocumentPrivate()
    self._noteCreation(QDomDocumentPrivate, lambda: Rituals.callFrom(
        'QtXml', 'ritual_ZN19QDomDocumentPrivateC1Ev',
    ))

  @overload(str)
  def __init__(self, name: str) -> None:
    """
    Notes what was given, for Qt's
    'QDomDocumentPrivate::QDomDocumentPrivate(const QString &name)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomdocumentprivate.html#QDomDocumentPrivate

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QDomDocumentPrivate::QDomDocumentPrivate(const QString &name)
    self._noteCreation(QDomDocumentPrivate, lambda: Rituals.callFrom(
        'QtXml', 'ritual_ZN19QDomDocumentPrivateC1ERK7QString', name,
    ))

  @overload(QDomDocumentTypePrivate)
  @overload(NoneType)
  def __init__(self, dt: Optional[QDomDocumentTypePrivate]) -> None:
    """
    Notes what was given, for Qt's
    'QDomDocumentPrivate::QDomDocumentPrivate(QDomDocumentTypePrivate *dt)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomdocumentprivate.html#QDomDocumentPrivate

    Parameters
    ----------

    dt : Optional[QDomDocumentTypePrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QDomDocumentPrivate::QDomDocumentPrivate(QDomDocumentTypePrivate *dt)
    self._noteCreation(QDomDocumentPrivate, lambda: Rituals.callFrom(
        'QtXml',
        'ritual_ZN19QDomDocumentPrivateC1EP23QDomDocumentTypePrivate',
        self._addressOf(dt),
    ))

  @overload(THIS, bool)
  @overload(NoneType, bool)
  def __init__(self, n: Optional[QDomDocumentPrivate], deep: bool) -> None:
    """
    Notes what was given, for Qt's
    'QDomDocumentPrivate::QDomDocumentPrivate(QDomDocumentPrivate *n, bool
    deep)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomdocumentprivate.html#QDomDocumentPrivate

    Parameters
    ----------

    n : Optional[QDomDocumentPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    deep : bool
      Passed on as it is.
    """
    #  QDomDocumentPrivate::QDomDocumentPrivate(QDomDocumentPrivate *n, bool
    #      deep)
    self._noteCreation(QDomDocumentPrivate, lambda: Rituals.callFrom(
        'QtXml', 'ritual_ZN19QDomDocumentPrivateC1EPS_b',
        self._addressOf(n), deep,
    ))

  @overload(THIS)
  def __init__(self, other: QDomDocumentPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QDomDocumentPrivate::QDomDocumentPrivate(const QDomDocumentPrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomdocumentprivate.html#QDomDocumentPrivate

    Parameters
    ----------

    other : QDomDocumentPrivate
      Passed on as a value: Qt reads the C++ QDomDocumentPrivate, which stays
      Python's own.
    """
    #  QDomDocumentPrivate::QDomDocumentPrivate(const QDomDocumentPrivate
    #      &other)
    self._noteCreation(QDomDocumentPrivate, lambda: Rituals.callFrom(
        'QtXml', 'ritual_ZN19QDomDocumentPrivateC1ERKS_',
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

  def doctype(self) -> Optional[QDomDocumentTypePrivate]:
    """
    Calls Qt's 'QDomDocumentTypePrivate *QDomDocumentPrivate::doctype()'.

    Qt's own words: https://doc.qt.io/qt-6/qdomdocumentprivate.html#doctype

    Returns
    -------

    Optional[QDomDocumentTypePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDomDocumentTypePrivate *QDomDocumentPrivate::doctype()
    address = self.uglySide.call('ritual_ZN19QDomDocumentPrivate7doctypeEv')
    from . import QDomDocumentTypePrivate
    return QDomDocumentTypePrivate._cuteAt(address)

  def implementation(self) -> Optional[QDomImplementationPrivate]:
    """
    Calls Qt's 'QDomImplementationPrivate
    *QDomDocumentPrivate::implementation()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomdocumentprivate.html#implementation

    Returns
    -------

    Optional[QDomImplementationPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDomImplementationPrivate *QDomDocumentPrivate::implementation()
    address = self.uglySide.call(
        'ritual_ZN19QDomDocumentPrivate14implementationEv',
    )
    from . import QDomImplementationPrivate
    return QDomImplementationPrivate._cuteAt(address)

  def documentElement(self) -> Optional[QDomElementPrivate]:
    """
    Calls Qt's 'QDomElementPrivate *QDomDocumentPrivate::documentElement()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomdocumentprivate.html#documentElement

    Returns
    -------

    Optional[QDomElementPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDomElementPrivate *QDomDocumentPrivate::documentElement()
    address = self.uglySide.call(
        'ritual_ZN19QDomDocumentPrivate15documentElementEv',
    )
    from . import QDomElementPrivate
    return QDomElementPrivate._cuteAt(address)

  def createDocumentFragment(self) -> Optional[QDomDocumentFragmentPrivate]:
    """
    Calls Qt's 'QDomDocumentFragmentPrivate
    *QDomDocumentPrivate::createDocumentFragment()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomdocumentprivate.html#createDocumentFragment

    Returns
    -------

    Optional[QDomDocumentFragmentPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDomDocumentFragmentPrivate
    #      *QDomDocumentPrivate::createDocumentFragment()
    address = self.uglySide.call(
        'ritual_ZN19QDomDocumentPrivate22createDocumentFragmentEv',
    )
    from . import QDomDocumentFragmentPrivate
    return QDomDocumentFragmentPrivate._cuteAt(address)

  @overload(QDomNodePrivate, bool)
  @overload(NoneType, bool)
  def importNode(
      self,
      importedNode: Optional[QDomNodePrivate],
      deep: bool,
  ) -> Optional[QDomNodePrivate]:
    """
    Calls Qt's 'QDomNodePrivate
    *QDomDocumentPrivate::importNode(QDomNodePrivate *importedNode, bool
    deep)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomdocumentprivate.html#importNode

    Parameters
    ----------

    importedNode : Optional[QDomNodePrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    deep : bool
      Passed on as it is.

    Returns
    -------

    Optional[QDomNodePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDomNodePrivate *QDomDocumentPrivate::importNode(QDomNodePrivate
    #      *importedNode, bool deep)
    address = self.uglySide.call(
        'ritual_ZN19QDomDocumentPrivate10importNodeEP15QDomNodePrivateb',
        self._addressOf(importedNode), deep,
    )
    return QDomNodePrivate._cuteAt(address)

  @overload()
  @overload(bool)
  def cloneNode(self, deep: bool = True) -> Optional[QDomNodePrivate]:
    """
    Calls Qt's 'QDomNodePrivate *QDomDocumentPrivate::cloneNode(bool deep)'.

    Qt's own words: https://doc.qt.io/qt-6/qdomdocumentprivate.html#cloneNode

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
    #  QDomNodePrivate *QDomDocumentPrivate::cloneNode(bool deep)
    ritual = 'ritual_ZN19QDomDocumentPrivate9cloneNodeEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QDomDocumentPrivate9cloneNodeEb'
    address = self.uglySide.call(ritual, deep)
    return QDomNodePrivate._cuteAt(address)

  def clear(self) -> None:
    """
    Calls Qt's 'void QDomDocumentPrivate::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qdomdocumentprivate.html#clear
    """
    #  void QDomDocumentPrivate::clear()
    ritual = 'ritual_ZN19QDomDocumentPrivate5clearEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QDomDocumentPrivate5clearEv'
    self.uglySide.call(ritual)

  @overload(QTextStream, int, QDomNode.EncodingPolicy)
  def saveDocument(
      self,
      stream: QTextStream,
      indent: int,
      encUsed: QDomNode.EncodingPolicy,
  ) -> None:
    """
    Calls Qt's 'void QDomDocumentPrivate::saveDocument(QTextStream &stream,
    const int indent, QDomNode::EncodingPolicy encUsed) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdomdocumentprivate.html#saveDocument

    Parameters
    ----------

    stream : QTextStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    indent : int
      Passed on as it is.

    encUsed : QDomNode.EncodingPolicy
      Passed on as its number.
    """
    #  void QDomDocumentPrivate::saveDocument(QTextStream &stream, const int
    #      indent, QDomNode::EncodingPolicy encUsed) const
    self.uglySide.call(
        'ritual_ZNK19QDomDocumentPrivate12saveDocumentER11QTextStreamiN8QDo'
        'mNode14EncodingPolicyE',
        self._addressOf(stream), indent, encUsed.value,
    )

  @staticmethod
  def createAttribute(*__, **_) -> Never:
    """
    Qt's 'QDomAttrPrivate *QDomDocumentPrivate::createAttribute(const QString
    &name)': leans on 'QDomImplementationPrivate::invalidDataPolicy', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QDomDocumentPrivate.createAttribute' has no cute function yet. "
        "Qt's 'QDomAttrPrivate *QDomDocumentPrivate::createAttribute(const "
        "QString &name)': leans on "
        "'QDomImplementationPrivate::invalidDataPolicy', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def createAttributeNS(*__, **_) -> Never:
    """
    Qt's 'QDomAttrPrivate *QDomDocumentPrivate::createAttributeNS(const
    QString &nsURI, const QString &qName)': leans on
    'QDomImplementationPrivate::invalidDataPolicy', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDomDocumentPrivate.createAttributeNS' has no cute function yet. "
        "Qt's 'QDomAttrPrivate "
        "*QDomDocumentPrivate::createAttributeNS(const QString &nsURI, "
        "const QString &qName)': leans on "
        "'QDomImplementationPrivate::invalidDataPolicy', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def createCDATASection(*__, **_) -> Never:
    """
    Qt's 'QDomCDATASectionPrivate
    *QDomDocumentPrivate::createCDATASection(const QString &data)': leans on
    'QDomImplementationPrivate::invalidDataPolicy', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDomDocumentPrivate.createCDATASection' has no cute function yet. "
        "Qt's 'QDomCDATASectionPrivate "
        "*QDomDocumentPrivate::createCDATASection(const QString &data)': "
        "leans on 'QDomImplementationPrivate::invalidDataPolicy', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def createComment(*__, **_) -> Never:
    """
    Qt's 'QDomCommentPrivate *QDomDocumentPrivate::createComment(const
    QString &data)': leans on 'QDomImplementationPrivate::invalidDataPolicy',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QDomDocumentPrivate.createComment' has no cute function yet. Qt's "
        "'QDomCommentPrivate *QDomDocumentPrivate::createComment(const "
        "QString &data)': leans on "
        "'QDomImplementationPrivate::invalidDataPolicy', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def createElement(*__, **_) -> Never:
    """
    Qt's 'QDomElementPrivate *QDomDocumentPrivate::createElement(const
    QString &tagName)': leans on
    'QDomImplementationPrivate::invalidDataPolicy', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDomDocumentPrivate.createElement' has no cute function yet. Qt's "
        "'QDomElementPrivate *QDomDocumentPrivate::createElement(const "
        "QString &tagName)': leans on "
        "'QDomImplementationPrivate::invalidDataPolicy', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def createElementNS(*__, **_) -> Never:
    """
    Qt's 'QDomElementPrivate *QDomDocumentPrivate::createElementNS(const
    QString &nsURI, const QString &qName)': leans on
    'QDomImplementationPrivate::invalidDataPolicy', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDomDocumentPrivate.createElementNS' has no cute function yet. "
        "Qt's 'QDomElementPrivate "
        "*QDomDocumentPrivate::createElementNS(const QString &nsURI, const "
        "QString &qName)': leans on "
        "'QDomImplementationPrivate::invalidDataPolicy', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def createEntityReference(*__, **_) -> Never:
    """
    Qt's 'QDomEntityReferencePrivate
    *QDomDocumentPrivate::createEntityReference(const QString &name)': leans
    on 'QDomImplementationPrivate::invalidDataPolicy', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDomDocumentPrivate.createEntityReference' has no cute function "
        "yet. Qt's 'QDomEntityReferencePrivate "
        "*QDomDocumentPrivate::createEntityReference(const QString &name)': "
        "leans on 'QDomImplementationPrivate::invalidDataPolicy', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def createProcessingInstruction(*__, **_) -> Never:
    """
    Qt's 'QDomProcessingInstructionPrivate
    *QDomDocumentPrivate::createProcessingInstruction(const QString &target,
    const QString &data)': leans on
    'QDomImplementationPrivate::invalidDataPolicy', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDomDocumentPrivate.createProcessingInstruction' has no cute "
        "function yet. Qt's 'QDomProcessingInstructionPrivate "
        "*QDomDocumentPrivate::createProcessingInstruction(const QString "
        "&target, const QString &data)': leans on "
        "'QDomImplementationPrivate::invalidDataPolicy', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def createTextNode(*__, **_) -> Never:
    """
    Qt's 'QDomTextPrivate *QDomDocumentPrivate::createTextNode(const QString
    &data)': leans on 'QDomImplementationPrivate::invalidDataPolicy', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QDomDocumentPrivate.createTextNode' has no cute function yet. "
        "Qt's 'QDomTextPrivate *QDomDocumentPrivate::createTextNode(const "
        "QString &data)': leans on "
        "'QDomImplementationPrivate::invalidDataPolicy', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def setContent(*__, **_) -> Never:
    """
    Qt's 'QDomDocument::ParseResult
    QDomDocumentPrivate::setContent(QXmlStreamReader *reader,
    QDomDocument::ParseOptions options)': leans on
    'QDomImplementationPrivate::invalidDataPolicy', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDomDocumentPrivate.setContent' has no cute function yet. Qt's "
        "'QDomDocument::ParseResult "
        "QDomDocumentPrivate::setContent(QXmlStreamReader *reader, "
        "QDomDocument::ParseOptions options)': leans on "
        "'QDomImplementationPrivate::invalidDataPolicy', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")
