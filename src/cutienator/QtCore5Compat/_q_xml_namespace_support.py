"""
QXmlNamespaceSupport binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore5Compat/qxml.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple


class QXmlNamespaceSupport(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QXmlNamespaceSupport: a plain Python object standing
  in front of one C++ QXmlNamespaceSupport.

  What exists
  -----------

  Every function of Qt's QXmlNamespaceSupport that has a ritual and that
  Python can call so far, 9 names in all: 'setPrefix', 'prefix', 'uri',
  'splitName', 'processName', 'prefixes', 'pushContext', 'popContext',
  'reset'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's QXmlNamespaceSupport that Python can read are attributes, 1
  in all: 'd'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QXmlNamespaceSupport::~QXmlNamespaceSupport()': the destructor:
    Python never removes a C++ QXmlNamespaceSupport.
  - Qt's 'writes the data member QXmlNamespaceSupportPrivate *
    QXmlNamespaceSupport::d': a data member of a type Python has no way to
    hand over yet.

  What has no ritual
  ------------------

  2 of the 14 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QXmlNamespaceSupport is created at the first use, not by
    'QXmlNamespaceSupport(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QXmlNamespaceSupport.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QXmlNamespaceSupport'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QXmlNamespaceSupport, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[int]:
    """
    Reads Qt's data member 'QXmlNamespaceSupportPrivate *
    QXmlNamespaceSupport::d'.
    """
    #  reads the data member QXmlNamespaceSupportPrivate *
    #      QXmlNamespaceSupport::d
    return self.uglySide.call('ritual_get_20QXmlNamespaceSupport1d')

  @overload(str)
  def prefix(self, uri: str) -> str:
    """
    Calls Qt's 'QString QXmlNamespaceSupport::prefix(const QString &a0)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qxmlnamespacesupport.html#prefix

    Parameters
    ----------

    uri : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QXmlNamespaceSupport::prefix(const QString &a0) const
    return self.uglySide.call(
        'ritual_ZNK20QXmlNamespaceSupport6prefixERK7QString', uri,
    )

  @overload(str)
  def uri(self, prefix: str) -> str:
    """
    Calls Qt's 'QString QXmlNamespaceSupport::uri(const QString &a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qxmlnamespacesupport.html#uri

    Parameters
    ----------

    prefix : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QXmlNamespaceSupport::uri(const QString &a0) const
    return self.uglySide.call(
        'ritual_ZNK20QXmlNamespaceSupport3uriERK7QString', prefix,
    )

  @overload()
  def prefixes(self) -> QStringList:
    """
    Calls Qt's 'QStringList QXmlNamespaceSupport::prefixes() const'.

    Qt's own words: https://doc.qt.io/qt-6/qxmlnamespacesupport.html#prefixes

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QXmlNamespaceSupport::prefixes() const
    address = self.uglySide.call(
        'ritual_ZNK20QXmlNamespaceSupport8prefixesEv',
    )
    return QStringList._cuteOwning(address)

  @overload(str)
  def prefixes(self, uri: str) -> QStringList:
    """
    Calls Qt's 'QStringList QXmlNamespaceSupport::prefixes(const QString &a0)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qxmlnamespacesupport.html#prefixes

    Parameters
    ----------

    uri : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QXmlNamespaceSupport::prefixes(const QString &a0) const
    address = self.uglySide.call(
        'ritual_ZNK20QXmlNamespaceSupport8prefixesERK7QString', uri,
    )
    return QStringList._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str, str)
  def setPrefix(self, pre: str, uri: str) -> None:
    """
    Calls Qt's 'void QXmlNamespaceSupport::setPrefix(const QString &a0, const
    QString &a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlnamespacesupport.html#setPrefix

    Parameters
    ----------

    pre : str
      Passed on as it is: a QString is made of it for the call.

    uri : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QXmlNamespaceSupport::setPrefix(const QString &a0, const QString
    #      &a1)
    self.uglySide.call(
        'ritual_ZN20QXmlNamespaceSupport9setPrefixERK7QStringS2_', pre, uri,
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QXmlNamespaceSupport::QXmlNamespaceSupport()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlnamespacesupport.html#QXmlNamespaceSupport
    """
    #  QXmlNamespaceSupport::QXmlNamespaceSupport()
    self._noteCreation(QXmlNamespaceSupport, lambda: Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN20QXmlNamespaceSupportC1Ev',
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

  @overload(str, str, str)
  def splitName(
      self,
      qname: str,
      prefix: str,
      localname: str,
  ) -> Tuple[str, str]:
    """
    Calls Qt's 'void QXmlNamespaceSupport::splitName(const QString &a0,
    QString &a1, QString &a2) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlnamespacesupport.html#splitName

    Parameters
    ----------

    qname : str
      Passed on as it is: a QString is made of it for the call.

    prefix : str
      Qt reads the text and may change it: the text as Qt left it is given
      back after the result.

    localname : str
      Qt reads the text and may change it: the text as Qt left it is given
      back after the result.

    Returns
    -------

    Tuple[str, str]
      What Qt left in 'prefix' and 'localname', in that order.
    """
    #  void QXmlNamespaceSupport::splitName(const QString &a0, QString &a1,
    #      QString &a2) const
    prefix = Rituals.holdText(prefix)
    localname = Rituals.holdText(localname)
    self.uglySide.call(
        'ritual_ZNK20QXmlNamespaceSupport9splitNameERK7QStringRS0_S3_',
        qname, prefix, localname,
    )
    return Rituals.releaseText(prefix), Rituals.releaseText(localname)

  @overload(str, bool, str, str)
  def processName(
      self,
      qname: str,
      isAttribute: bool,
      nsuri: str,
      localname: str,
  ) -> Tuple[str, str]:
    """
    Calls Qt's 'void QXmlNamespaceSupport::processName(const QString &a0,
    bool a1, QString &a2, QString &a3) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlnamespacesupport.html#processName

    Parameters
    ----------

    qname : str
      Passed on as it is: a QString is made of it for the call.

    isAttribute : bool
      Passed on as it is.

    nsuri : str
      Qt reads the text and may change it: the text as Qt left it is given
      back after the result.

    localname : str
      Qt reads the text and may change it: the text as Qt left it is given
      back after the result.

    Returns
    -------

    Tuple[str, str]
      What Qt left in 'nsuri' and 'localname', in that order.
    """
    #  void QXmlNamespaceSupport::processName(const QString &a0, bool a1,
    #      QString &a2, QString &a3) const
    nsuri = Rituals.holdText(nsuri)
    localname = Rituals.holdText(localname)
    self.uglySide.call(
        'ritual_ZNK20QXmlNamespaceSupport11processNameERK7QStringbRS0_S3_',
        qname, isAttribute, nsuri, localname,
    )
    return Rituals.releaseText(nsuri), Rituals.releaseText(localname)

  def pushContext(self) -> None:
    """
    Calls Qt's 'void QXmlNamespaceSupport::pushContext()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlnamespacesupport.html#pushContext
    """
    #  void QXmlNamespaceSupport::pushContext()
    self.uglySide.call('ritual_ZN20QXmlNamespaceSupport11pushContextEv')

  def popContext(self) -> None:
    """
    Calls Qt's 'void QXmlNamespaceSupport::popContext()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlnamespacesupport.html#popContext
    """
    #  void QXmlNamespaceSupport::popContext()
    self.uglySide.call('ritual_ZN20QXmlNamespaceSupport10popContextEv')

  def reset(self) -> None:
    """
    Calls Qt's 'void QXmlNamespaceSupport::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/qxmlnamespacesupport.html#reset
    """
    #  void QXmlNamespaceSupport::reset()
    self.uglySide.call('ritual_ZN20QXmlNamespaceSupport5resetEv')
