"""
QPdfPageSelectorSpinBox binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtPdfWidgets/6.12.0/QtPdfWidgets/private/qpdfpageselector_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QPdfPageSelectorSpinBox to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QMetaObject
from ..QtGui import QValidator
from ..QtWidgets import QSpinBox

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtPdf import QPdfDocument
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPdfDocument = WAIT['QPdfDocument']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPdfPageSelectorSpinBox(QSpinBox):
  """
  The cute side of Qt's QPdfPageSelectorSpinBox: a plain Python object
  standing in front of one C++ QPdfPageSelectorSpinBox.

  It is built on the cute 'QSpinBox', as Qt's QPdfPageSelectorSpinBox is
  built on Qt's QSpinBox, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QPdfPageSelectorSpinBox that has a ritual and that
  Python can call so far, 7 names in all: 'metaObject', 'document',
  '_q_documentChanged', 'valueFromText', 'textFromValue', 'validate',
  'documentStatusChanged'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  QPdfPageSelectorSpinBox that Python can read are attributes, 2 in all:
  'm_document', 'm_documentStatusChangedConnection'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QPdfPageSelectorSpinBox::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QPdfPageSelectorSpinBox::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QPdfPageSelectorSpinBox::~QPdfPageSelectorSpinBox()': the
    destructor: Python never removes a C++ QPdfPageSelectorSpinBox.
  - Qt's 'writes the data member QPointer<QPdfDocument>
    QPdfPageSelectorSpinBox::m_document': a data member of a type Python has
    no way to hand over yet.

  What has no ritual
  ------------------

  6 of the 16 functions Qt declares: 4 leans on 'QPdfPageSelectorSpinBox; 2
  not a gap.

  What to expect
  --------------

  - The C++ QPdfPageSelectorSpinBox is created at the first use, not by
    'QPdfPageSelectorSpinBox(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPdfPageSelectorSpinBox.
  - Qt tells when it has removed the C++ QPdfPageSelectorSpinBox. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QPdfPageSelectorSpinBox that has no cute function yet,
    '__init__', 'setDocument', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPdfPageSelectorSpinBox'
  #  The signals Qt declares in QPdfPageSelectorSpinBox, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('_q_documentChanged',)

  #  A C++ QPdfPageSelectorSpinBox Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QPdfPageSelectorSpinBox'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPdfPageSelectorSpinBox, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_document = Field()
  m_documentStatusChangedConnection = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_document.GET
  def _getM_document(self) -> Optional[QPdfDocument]:
    """
    Reads Qt's data member 'QPointer<QPdfDocument>
    QPdfPageSelectorSpinBox::m_document'.
    """
    #  reads the data member QPointer<QPdfDocument>
    #      QPdfPageSelectorSpinBox::m_document
    address = self.uglySide.call(
        'ritual_get_23QPdfPageSelectorSpinBox10m_document',
    )
    from ..QtPdf import QPdfDocument
    return QPdfDocument._cuteAt(address)

  @m_documentStatusChangedConnection.GET
  def _getM_documentStatusChangedConnection(self) -> QMetaObject.Connection:
    """
    Reads Qt's data member 'QMetaObject::Connection
    QPdfPageSelectorSpinBox::m_documentStatusChangedConnection' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QPdfPageSelectorSpinBox. It keeps this object alive while it
    is held.
    """
    #  reads the data member QMetaObject::Connection
    #      QPdfPageSelectorSpinBox::m_documentStatusChangedConnection
    address = self.uglySide.call(
        'ritual_get_23QPdfPageSelectorSpinBox33m_documentStatusChangedConne'
        'ction',
    )
    return QMetaObject.Connection._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QPdfPageSelectorSpinBox::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfpageselectorspinbox.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QPdfPageSelectorSpinBox::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK23QPdfPageSelectorSpinBox10metaObjectEv',
    )
    return QMetaObject._cuteAt(address)

  def document(self) -> Optional[QPdfDocument]:
    """
    Calls Qt's 'QPdfDocument *QPdfPageSelectorSpinBox::document() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfpageselectorspinbox.html#document

    Returns
    -------

    Optional[QPdfDocument]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPdfDocument *QPdfPageSelectorSpinBox::document() const
    address = self.uglySide.call(
        'ritual_ZNK23QPdfPageSelectorSpinBox8documentEv',
    )
    from ..QtPdf import QPdfDocument
    return QPdfDocument._cuteAt(address)

  @overload(str)
  def valueFromText(self, text: str) -> int:
    """
    Calls Qt's 'int QPdfPageSelectorSpinBox::valueFromText(const QString
    &text) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfpageselectorspinbox.html#valueFromText

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  int QPdfPageSelectorSpinBox::valueFromText(const QString &text) const
    ritual = 'ritual_ZNK23QPdfPageSelectorSpinBox13valueFromTextERK7QString'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK23QPdfPageSelectorSpinBox13valueFromTextERK7QStrin'
          'g')
    return self.uglySide.call(ritual, text)

  @overload(int)
  def textFromValue(self, value: int) -> str:
    """
    Calls Qt's 'QString QPdfPageSelectorSpinBox::textFromValue(int value)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfpageselectorspinbox.html#textFromValue

    Parameters
    ----------

    value : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QPdfPageSelectorSpinBox::textFromValue(int value) const
    ritual = 'ritual_ZNK23QPdfPageSelectorSpinBox13textFromValueEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK23QPdfPageSelectorSpinBox13textFromValueEi'
    return self.uglySide.call(ritual, value)

  @overload(str, int)
  def validate(
      self,
      text: str,
      pos: int,
  ) -> Tuple[QValidator.State, str, int]:
    """
    Calls Qt's 'QValidator::State QPdfPageSelectorSpinBox::validate(QString
    &text, int &pos) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfpageselectorspinbox.html#validate

    Parameters
    ----------

    text : str
      Qt reads the text and may change it: the text as Qt left it is given
      back after the result.

    pos : int
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    Returns
    -------

    Tuple[QValidator.State, str, int]
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QValidator.State(number)'
      gives. Then what Qt left in 'text' and 'pos'.
    """
    #  QValidator::State QPdfPageSelectorSpinBox::validate(QString &text, int
    #      &pos) const
    text = Rituals.holdText(text)
    pos = ctypes.c_int(pos)
    ritual = 'ritual_ZNK23QPdfPageSelectorSpinBox8validateER7QStringRi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK23QPdfPageSelectorSpinBox8validateER7QStringRi'
    given = QValidator.State(self.uglySide.call(
        ritual, text, ctypes.addressof(pos),
    ))
    return given, Rituals.releaseText(text), pos.value

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_documentStatusChangedConnection.SET
  def _setM_documentStatusChangedConnection(
      self,
      value: QMetaObject.Connection,
  ) -> None:
    """
    Writes Qt's data member 'QMetaObject::Connection
    QPdfPageSelectorSpinBox::m_documentStatusChangedConnection'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMetaObject.Connection):
      raise TypeException(
          'm_documentStatusChangedConnection', value, QMetaObject.Connection)
    #  writes the data member QMetaObject::Connection
    #      QPdfPageSelectorSpinBox::m_documentStatusChangedConnection
    self.uglySide.call(
        'ritual_set_23QPdfPageSelectorSpinBox33m_documentStatusChangedConne'
        'ction',
        self._valueOf(value),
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
    - Qt's 'QPdfPageSelectorSpinBox::QPdfPageSelectorSpinBox()': leans on
      'QPdfPageSelectorSpinBox::qt_metacall(QMetaObject::Call, int, void**)',
      which Qt's source does not mark for use from outside Qt and has no code
      for that could be taken.
    - Qt's 'QPdfPageSelectorSpinBox::QPdfPageSelectorSpinBox(QWidget
      *parent)': leans on
      'QPdfPageSelectorSpinBox::qt_metacall(QMetaObject::Call, int, void**)',
      which Qt's source does not mark for use from outside Qt and has no code
      for that could be taken.
    """
    raise NotImplementedError(
        "'QPdfPageSelectorSpinBox.__init__' has no cute function yet. Qt's "
        "'QPdfPageSelectorSpinBox::QPdfPageSelectorSpinBox()': leans on "
        "'QPdfPageSelectorSpinBox::qt_metacall(QMetaObject::Call, int, "
        "void**)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken. Qt's "
        "'QPdfPageSelectorSpinBox::QPdfPageSelectorSpinBox(QWidget "
        "*parent)': leans on "
        "'QPdfPageSelectorSpinBox::qt_metacall(QMetaObject::Call, int, "
        "void**)', which Qt's source does not mark for use from outside Qt "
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

  @overload(QPdfDocument)
  @overload(NoneType)
  def _q_documentChanged(self, document: Optional[QPdfDocument]) -> None:
    """
    Calls Qt's 'void QPdfPageSelectorSpinBox::_q_documentChanged(QPdfDocument
    *document)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfpageselectorspinbox.html#_q_documentChanged

    Parameters
    ----------

    document : Optional[QPdfDocument]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QPdfPageSelectorSpinBox::_q_documentChanged(QPdfDocument
    #      *document)
    self.uglySide.call(
        'ritual_ZN23QPdfPageSelectorSpinBox18_q_documentChangedEP12QPdfDocu'
        'ment',
        self._addressOf(document),
    )

  def documentStatusChanged(self) -> None:
    """
    Calls Qt's 'void QPdfPageSelectorSpinBox::documentStatusChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpdfpageselectorspinbox.html#documentStatusChanged
    """
    #  void QPdfPageSelectorSpinBox::documentStatusChanged()
    self.uglySide.call(
        'ritual_ZN23QPdfPageSelectorSpinBox21documentStatusChangedEv',
    )

  @staticmethod
  def setDocument(*__, **_) -> Never:
    """
    Qt's 'void QPdfPageSelectorSpinBox::setDocument(QPdfDocument *document)':
    leans on 'QPdfPageSelectorSpinBox::_q_documentChanged(QPdfDocument*)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QPdfPageSelectorSpinBox.setDocument' has no cute function yet. "
        "Qt's 'void QPdfPageSelectorSpinBox::setDocument(QPdfDocument "
        "*document)': leans on "
        "'QPdfPageSelectorSpinBox::_q_documentChanged(QPdfDocument*)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")
