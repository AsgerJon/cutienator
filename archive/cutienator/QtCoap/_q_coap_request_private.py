"""
QCoapRequestPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCoap/6.12.0/QtCoap/private/qcoaprequest_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QCoapRequestPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import QtCoap, QCoapMessagePrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QUrl
  from . import QCoapRequest
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCoapRequest = WAIT['QCoapRequest']
  QUrl = WAIT['QUrl']


class QCoapRequestPrivate(QCoapMessagePrivate):
  """
  The cute side of Qt's QCoapRequestPrivate: a plain Python object standing
  in front of one C++ QCoapRequestPrivate.

  It is built on the cute 'QCoapMessagePrivate', as Qt's QCoapRequestPrivate
  is built on Qt's QCoapMessagePrivate, and has everything that class has.

  C++ hands a QCoapRequestPrivate around as a copy, so every C++
  QCoapRequestPrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QCoapRequestPrivate that has a ritual and that
  Python can call so far, 6 names in all: 'clone', 'setUrl', 'adjustUrl',
  'createRequest', 'adjustedUrl', 'isUrlValid'. None can be made from Python:
  one comes out of a function of another class that gives one back. The data
  members of Qt's QCoapRequestPrivate that Python can read are attributes, 3
  in all: 'uri', 'proxyUri', 'method'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCoapRequestPrivate::~QCoapRequestPrivate()': the destructor:
    Python removes its C++ QCoapRequestPrivate by it, and has no other use
    for it.

  What has no ritual
  ------------------

  2 of the 9 functions Qt declares: 2 leans on 'QCoapMessagePrivate.

  What to expect
  --------------

  - The C++ QCoapRequestPrivate is created at the first use, not by
    'QCoapRequestPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCoapRequestPrivate back gives a copy the ritual made
    for Python, in a new cute QCoapRequestPrivate.
  - Each name of Qt's QCoapRequestPrivate that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QCoapRequest, QtCoap.Method)
  @overload(QCoapRequest, QtCoap.Method, bool)
  def createRequest(
      other: QCoapRequest,
      method: QtCoap.Method,
      isSecure: bool = False,
  ) -> QCoapRequest:
    """
    Calls Qt's 'QCoapRequest QCoapRequestPrivate::createRequest(const
    QCoapRequest &other, QtCoap::Method method, bool isSecure)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoaprequestprivate.html#createRequest

    Parameters
    ----------

    other : QCoapRequest
      Passed on as a value: Qt reads the C++ QCoapRequest, which stays
      Python's own.

    method : QtCoap.Method
      Passed on as its number.

    isSecure : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    Returns
    -------

    QCoapRequest
      A new cute QCoapRequest around the copy Qt gave back. Python owns it.
    """
    #  QCoapRequest QCoapRequestPrivate::createRequest(const QCoapRequest
    #      &other, QtCoap::Method method, bool isSecure)
    address = Rituals.callFrom(
        'QtCoap',
        'ritual_ZN19QCoapRequestPrivate13createRequestERK12QCoapRequestN6Qt'
        'Coap6MethodEb',
        CuteMixin._valueOf(other), method.value, isSecure,
    )
    from . import QCoapRequest
    return QCoapRequest._cuteOwning(address)

  @staticmethod
  @overload(QUrl, bool)
  def adjustedUrl(url: QUrl, secure: bool) -> QUrl:
    """
    Calls Qt's 'QUrl QCoapRequestPrivate::adjustedUrl(const QUrl &url, bool
    secure)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoaprequestprivate.html#adjustedUrl

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    secure : bool
      Passed on as it is.

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QCoapRequestPrivate::adjustedUrl(const QUrl &url, bool secure)
    address = Rituals.callFrom(
        'QtCoap', 'ritual_ZN19QCoapRequestPrivate11adjustedUrlERK4QUrlb',
        CuteMixin._valueOf(url), secure,
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  @staticmethod
  @overload(QUrl)
  def isUrlValid(url: QUrl) -> bool:
    """
    Calls Qt's 'bool QCoapRequestPrivate::isUrlValid(const QUrl &url)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoaprequestprivate.html#isUrlValid

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  bool QCoapRequestPrivate::isUrlValid(const QUrl &url)
    return Rituals.callFrom(
        'QtCoap', 'ritual_ZN19QCoapRequestPrivate10isUrlValidERK4QUrl',
        CuteMixin._valueOf(url),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCoapRequestPrivate'

  #  A C++ QCoapRequestPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QCoapRequestPrivate'

  #  Qt's '~QCoapRequestPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QCoapRequestPrivate behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QCoapRequestPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCoapRequestPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  uri = Field()
  proxyUri = Field()
  method = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @uri.GET
  def _getUri(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QCoapRequestPrivate::uri' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QCoapRequestPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QUrl QCoapRequestPrivate::uri
    address = self.uglySide.call('ritual_get_19QCoapRequestPrivate3uri')
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @proxyUri.GET
  def _getProxyUri(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QCoapRequestPrivate::proxyUri' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QCoapRequestPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QUrl QCoapRequestPrivate::proxyUri
    address = self.uglySide.call('ritual_get_19QCoapRequestPrivate8proxyUri')
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @method.GET
  def _getMethod(self) -> QtCoap.Method:
    """
    Reads Qt's data member 'QtCoap::Method QCoapRequestPrivate::method'.
    """
    #  reads the data member QtCoap::Method QCoapRequestPrivate::method
    return QtCoap.Method(self.uglySide.call(
        'ritual_get_19QCoapRequestPrivate6method',
    ))

  def clone(self) -> Optional[QCoapRequestPrivate]:
    """
    Calls Qt's 'QCoapRequestPrivate *QCoapRequestPrivate::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcoaprequestprivate.html#clone

    Returns
    -------

    Optional[QCoapRequestPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCoapRequestPrivate *QCoapRequestPrivate::clone() const
    address = self.uglySide.call('ritual_ZNK19QCoapRequestPrivate5cloneEv')
    return QCoapRequestPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @uri.SET
  def _setUri(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QCoapRequestPrivate::uri'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('uri', value, QUrl)
    #  writes the data member QUrl QCoapRequestPrivate::uri
    self.uglySide.call(
        'ritual_set_19QCoapRequestPrivate3uri', self._valueOf(value),
    )

  @proxyUri.SET
  def _setProxyUri(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QCoapRequestPrivate::proxyUri'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('proxyUri', value, QUrl)
    #  writes the data member QUrl QCoapRequestPrivate::proxyUri
    self.uglySide.call(
        'ritual_set_19QCoapRequestPrivate8proxyUri', self._valueOf(value),
    )

  @method.SET
  def _setMethod(self, value: QtCoap.Method) -> None:
    """
    Writes Qt's data member 'QtCoap::Method QCoapRequestPrivate::method'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QtCoap.Method):
      raise TypeException('method', value, QtCoap.Method)
    #  writes the data member QtCoap::Method QCoapRequestPrivate::method
    self.uglySide.call(
        'ritual_set_19QCoapRequestPrivate6method', value.value,
    )

  @overload(QUrl)
  def setUrl(self, url: QUrl) -> None:
    """
    Calls Qt's 'void QCoapRequestPrivate::setUrl(const QUrl &url)'.

    Qt's own words: https://doc.qt.io/qt-6/qcoaprequestprivate.html#setUrl

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QCoapRequestPrivate::setUrl(const QUrl &url)
    self.uglySide.call(
        'ritual_ZN19QCoapRequestPrivate6setUrlERK4QUrl', self._valueOf(url),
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
    - Qt's 'QCoapRequestPrivate::QCoapRequestPrivate(const
      QCoapRequestPrivate &other)': leans on
      'QCoapMessagePrivate::QCoapMessagePrivate(QCoapMessagePrivate const&)',
      which Qt's source does not mark for use from outside Qt and has no code
      for that could be taken.
    - Qt's 'QCoapRequestPrivate::QCoapRequestPrivate(const QUrl &url,
      QCoapMessage::Type type, const QUrl &proxyUrl)': leans on
      'QCoapMessagePrivate::QCoapMessagePrivate(QCoapMessagePrivate const&)',
      which Qt's source does not mark for use from outside Qt and has no code
      for that could be taken.
    """
    raise NotImplementedError(
        "'QCoapRequestPrivate.__init__' has no cute function yet. Qt's "
        "'QCoapRequestPrivate::QCoapRequestPrivate(const "
        "QCoapRequestPrivate &other)': leans on "
        "'QCoapMessagePrivate::QCoapMessagePrivate(QCoapMessagePrivate "
        "const&)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken. Qt's "
        "'QCoapRequestPrivate::QCoapRequestPrivate(const QUrl &url, "
        "QCoapMessage::Type type, const QUrl &proxyUrl)': leans on "
        "'QCoapMessagePrivate::QCoapMessagePrivate(QCoapMessagePrivate "
        "const&)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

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

  @overload(bool)
  def adjustUrl(self, secure: bool) -> None:
    """
    Calls Qt's 'void QCoapRequestPrivate::adjustUrl(bool secure)'.

    Qt's own words: https://doc.qt.io/qt-6/qcoaprequestprivate.html#adjustUrl

    Parameters
    ----------

    secure : bool
      Passed on as it is.
    """
    #  void QCoapRequestPrivate::adjustUrl(bool secure)
    self.uglySide.call('ritual_ZN19QCoapRequestPrivate9adjustUrlEb', secure)
