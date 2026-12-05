"""
QQuickTextDocumentPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquicktextdocument_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickTextDocumentPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QObjectPrivate, QStringConverter
from . import QQuickTextDocument

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QUrl
  from ..QtGui import QTextDocument
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QTextDocument = WAIT['QTextDocument']
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickTextDocumentPrivate(QObjectPrivate):
  """
  The cute side of Qt's QQuickTextDocumentPrivate: a plain Python object
  standing in front of one C++ QQuickTextDocumentPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QQuickTextDocumentPrivate
  is built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickTextDocumentPrivate that has a ritual and that
  Python can call so far, 6 names in all: 'q_func', 'get', 'writeTo',
  'document', 'setDocument', 'setStatus'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QQuickTextDocumentPrivate
  that Python can read are attributes, 6 in all: 'editor', 'url',
  'errorString', 'detectedFormat', 'encoding', 'status'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickTextDocument *QQuickTextDocumentPrivate::q_func()
    const': takes in Python what 'QQuickTextDocument
    *QQuickTextDocumentPrivate::q_func()' takes.
  - Qt's 'const QQuickTextDocumentPrivate
    *QQuickTextDocumentPrivate::get(const QQuickTextDocument *doc)': takes in
    Python what 'QQuickTextDocumentPrivate
    *QQuickTextDocumentPrivate::get(QQuickTextDocument *doc)' takes.
  - Qt's 'writes the data member std::optional<QStringConverter::Encoding>
    QQuickTextDocumentPrivate::encoding': a data member of a type Python has
    no way to hand over yet.

  What has no ritual
  ------------------

  1 of the 10 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QQuickTextDocumentPrivate is created at the first use, not by
    'QQuickTextDocumentPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickTextDocumentPrivate.
  - Each name of Qt's QQuickTextDocumentPrivate that has no cute function
    yet, 'load', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickTextDocument)
  @overload(NoneType)
  def get(
      doc: Optional[QQuickTextDocument],
  ) -> Optional[QQuickTextDocumentPrivate]:
    """
    Calls Qt's 'QQuickTextDocumentPrivate
    *QQuickTextDocumentPrivate::get(QQuickTextDocument *doc)'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktextdocumentprivate.html#get

    Parameters
    ----------

    doc : Optional[QQuickTextDocument]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickTextDocumentPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickTextDocumentPrivate
    #      *QQuickTextDocumentPrivate::get(QQuickTextDocument *doc)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN25QQuickTextDocumentPrivate3getEP18QQuickTextDocument',
        CuteMixin._addressOf(doc),
    )
    return QQuickTextDocumentPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickTextDocumentPrivate'

  #  A C++ QQuickTextDocumentPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickTextDocumentPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickTextDocumentPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  editor = Field()
  url = Field()
  errorString = Field()
  detectedFormat = Field()
  encoding = Field()
  status = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @editor.GET
  def _getEditor(self) -> Optional[QQuickTextEdit]:
    """
    Reads Qt's data member 'QQuickTextEdit *
    QQuickTextDocumentPrivate::editor'.
    """
    #  reads the data member QQuickTextEdit *
    #      QQuickTextDocumentPrivate::editor
    address = self.uglySide.call(
        'ritual_get_25QQuickTextDocumentPrivate6editor',
    )
    from . import QQuickTextEdit
    return QQuickTextEdit._cuteAt(address)

  @url.GET
  def _getUrl(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QQuickTextDocumentPrivate::url' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickTextDocumentPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QUrl QQuickTextDocumentPrivate::url
    address = self.uglySide.call(
        'ritual_get_25QQuickTextDocumentPrivate3url',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @errorString.GET
  def _getErrorString(self) -> str:
    """
    Reads Qt's data member 'QString QQuickTextDocumentPrivate::errorString'.
    """
    #  reads the data member QString QQuickTextDocumentPrivate::errorString
    return self.uglySide.call(
        'ritual_get_25QQuickTextDocumentPrivate11errorString',
    )

  @detectedFormat.GET
  def _getDetectedFormat(self) -> Qt.TextFormat:
    """
    Reads Qt's data member 'Qt::TextFormat
    QQuickTextDocumentPrivate::detectedFormat'.
    """
    #  reads the data member Qt::TextFormat
    #      QQuickTextDocumentPrivate::detectedFormat
    return Qt.TextFormat(self.uglySide.call(
        'ritual_get_25QQuickTextDocumentPrivate14detectedFormat',
    ))

  @encoding.GET
  def _getEncoding(self) -> Optional[QStringConverter.Encoding]:
    """
    Reads Qt's data member 'std::optional<QStringConverter::Encoding>
    QQuickTextDocumentPrivate::encoding'.
    """
    #  reads the data member std::optional<QStringConverter::Encoding>
    #      QQuickTextDocumentPrivate::encoding
    address = self.uglySide.call(
        'ritual_get_25QQuickTextDocumentPrivate8encoding',
    )
    if address is None:
      return None
    found = ctypes.c_longlong.from_address(address).value
    return QStringConverter.Encoding(found)

  @status.GET
  def _getStatus(self) -> QQuickTextDocument.Status:
    """
    Reads Qt's data member 'QQuickTextDocument::Status
    QQuickTextDocumentPrivate::status'.
    """
    #  reads the data member QQuickTextDocument::Status
    #      QQuickTextDocumentPrivate::status
    return QQuickTextDocument.Status(self.uglySide.call(
        'ritual_get_25QQuickTextDocumentPrivate6status',
    ))

  def document(self) -> Optional[QTextDocument]:
    """
    Calls Qt's 'QTextDocument *QQuickTextDocumentPrivate::document() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextdocumentprivate.html#document

    Returns
    -------

    Optional[QTextDocument]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextDocument *QQuickTextDocumentPrivate::document() const
    address = self.uglySide.call(
        'ritual_ZNK25QQuickTextDocumentPrivate8documentEv',
    )
    from ..QtGui import QTextDocument
    return QTextDocument._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @editor.SET
  def _setEditor(self, value: QQuickTextEdit) -> None:
    """
    Writes Qt's data member 'QQuickTextEdit *
    QQuickTextDocumentPrivate::editor'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickTextEdit
    if not isinstance(value, (QQuickTextEdit, NoneType)):
      raise TypeException('editor', value, QQuickTextEdit, NoneType)
    #  writes the data member QQuickTextEdit *
    #      QQuickTextDocumentPrivate::editor
    self.uglySide.call(
        'ritual_set_25QQuickTextDocumentPrivate6editor',
        self._addressOf(value),
    )

  @url.SET
  def _setUrl(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QQuickTextDocumentPrivate::url'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('url', value, QUrl)
    #  writes the data member QUrl QQuickTextDocumentPrivate::url
    self.uglySide.call(
        'ritual_set_25QQuickTextDocumentPrivate3url', self._valueOf(value),
    )

  @errorString.SET
  def _setErrorString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQuickTextDocumentPrivate::errorString'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('errorString', value, str)
    #  writes the data member QString QQuickTextDocumentPrivate::errorString
    self.uglySide.call(
        'ritual_set_25QQuickTextDocumentPrivate11errorString', value,
    )

  @detectedFormat.SET
  def _setDetectedFormat(self, value: Qt.TextFormat) -> None:
    """
    Writes Qt's data member 'Qt::TextFormat
    QQuickTextDocumentPrivate::detectedFormat'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.TextFormat):
      raise TypeException('detectedFormat', value, Qt.TextFormat)
    #  writes the data member Qt::TextFormat
    #      QQuickTextDocumentPrivate::detectedFormat
    self.uglySide.call(
        'ritual_set_25QQuickTextDocumentPrivate14detectedFormat',
        value.value,
    )

  @status.SET
  def _setStatus(self, value: QQuickTextDocument.Status) -> None:
    """
    Writes Qt's data member 'QQuickTextDocument::Status
    QQuickTextDocumentPrivate::status'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickTextDocument.Status):
      raise TypeException('status', value, QQuickTextDocument.Status)
    #  writes the data member QQuickTextDocument::Status
    #      QQuickTextDocumentPrivate::status
    self.uglySide.call(
        'ritual_set_25QQuickTextDocumentPrivate6status', value.value,
    )

  @overload(QTextDocument)
  @overload(NoneType)
  def setDocument(self, doc: Optional[QTextDocument]) -> None:
    """
    Calls Qt's 'void QQuickTextDocumentPrivate::setDocument(QTextDocument
    *doc)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextdocumentprivate.html#setDocument

    Parameters
    ----------

    doc : Optional[QTextDocument]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickTextDocumentPrivate::setDocument(QTextDocument *doc)
    self.uglySide.call(
        'ritual_ZN25QQuickTextDocumentPrivate11setDocumentEP13QTextDocument',
        self._addressOf(doc),
    )

  @overload(QQuickTextDocument.Status, str)
  def setStatus(self, s: QQuickTextDocument.Status, err: str) -> None:
    """
    Calls Qt's 'void
    QQuickTextDocumentPrivate::setStatus(QQuickTextDocument::Status s, const
    QString &err)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextdocumentprivate.html#setStatus

    Parameters
    ----------

    s : QQuickTextDocument.Status
      Passed on as its number.

    err : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQuickTextDocumentPrivate::setStatus(QQuickTextDocument::Status
    #      s, const QString &err)
    self.uglySide.call(
        'ritual_ZN25QQuickTextDocumentPrivate9setStatusEN18QQuickTextDocume'
        'nt6StatusERK7QString',
        s.value, err,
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
    'QQuickTextDocumentPrivate::QQuickTextDocumentPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextdocumentprivate.html
    """
    #  QQuickTextDocumentPrivate::QQuickTextDocumentPrivate()
    self._noteCreation(QQuickTextDocumentPrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN25QQuickTextDocumentPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickTextDocument]:
    """
    Calls Qt's 'QQuickTextDocument *QQuickTextDocumentPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextdocumentprivate.html#q_func

    Returns
    -------

    Optional[QQuickTextDocument]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickTextDocument *QQuickTextDocumentPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN25QQuickTextDocumentPrivate6q_funcEv',
    )
    return QQuickTextDocument._cuteAt(address)

  @overload(QUrl)
  def writeTo(self, fileUrl: QUrl) -> None:
    """
    Calls Qt's 'void QQuickTextDocumentPrivate::writeTo(const QUrl
    &fileUrl)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktextdocumentprivate.html#writeTo

    Parameters
    ----------

    fileUrl : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QQuickTextDocumentPrivate::writeTo(const QUrl &fileUrl)
    self.uglySide.call(
        'ritual_ZN25QQuickTextDocumentPrivate7writeToERK4QUrl',
        self._valueOf(fileUrl),
    )

  @staticmethod
  def load(*__, **_) -> Never:
    """
    Qt's 'void QQuickTextDocumentPrivate::load()': Qt's library has no name
    for it, and its code in Qt's source does not compile apart from its file:
    use of undeclared identifier 'lcTextDoc'.
    """
    raise NotImplementedError(
        "'QQuickTextDocumentPrivate.load' has no cute function yet. Qt's "
        "'void QQuickTextDocumentPrivate::load()': Qt's library has no name "
        "for it, and its code in Qt's source does not compile apart from "
        "its file: use of undeclared identifier 'lcTextDoc'.")
