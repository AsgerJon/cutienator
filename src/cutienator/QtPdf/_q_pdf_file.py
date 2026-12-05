"""
QPdfFile binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtPdf/6.12.0/QtPdf/private/qpdffile_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QPdfFile to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QFile

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from . import QPdfDocument
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPdfDocument = WAIT['QPdfDocument']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPdfFile(QFile):
  """
  The cute side of Qt's QPdfFile: a plain Python object standing in front of
  one C++ QPdfFile.

  It is built on the cute 'QFile', as Qt's QPdfFile is built on Qt's QFile,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QPdfFile that has a ritual and that Python can call
  so far, 3 names in all: 'metaObject', 'tr', 'document'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's QPdfFile that
  Python can read are attributes, 1 in all: 'm_document'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QPdfFile::qt_metacast(const char *a0)': one of Qt's own inner
    workings.
  - Qt's 'int QPdfFile::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  2 of the 8 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QPdfFile is created at the first use, not by 'QPdfFile(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPdfFile.
  - Qt tells when it has removed the C++ QPdfFile. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QPdfFile::tr(const char *s, const char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qpdffile.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QPdfFile::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtPdf', 'ritual_ZN8QPdfFile2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPdfFile'

  #  What C++ makes a QPdfFile of, unasked, where a QPdfFile is taken: the
  #  one argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a QPdfFile is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QPdfDocument',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPdfFile, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_document = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_document.GET
  def _getM_document(self) -> Optional[QPdfDocument]:
    """
    Reads Qt's data member 'QPdfDocument * QPdfFile::m_document'.
    """
    #  reads the data member QPdfDocument * QPdfFile::m_document
    address = self.uglySide.call('ritual_get_8QPdfFile10m_document')
    from . import QPdfDocument
    return QPdfDocument._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QPdfFile::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpdffile.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QPdfFile::metaObject() const
    address = self.uglySide.call('ritual_ZNK8QPdfFile10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_document.SET
  def _setM_document(self, value: QPdfDocument) -> None:
    """
    Writes Qt's data member 'QPdfDocument * QPdfFile::m_document'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QPdfDocument
    if not isinstance(value, (QPdfDocument, NoneType)):
      raise TypeException('m_document', value, QPdfDocument, NoneType)
    #  writes the data member QPdfDocument * QPdfFile::m_document
    self.uglySide.call(
        'ritual_set_8QPdfFile10m_document', self._addressOf(value),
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

  @overload(QPdfDocument)
  @overload(NoneType)
  def __init__(self, doc: Optional[QPdfDocument]) -> None:
    """
    Notes what was given, for Qt's 'QPdfFile::QPdfFile(QPdfDocument *doc)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qpdffile.html#QPdfFile

    Parameters
    ----------

    doc : Optional[QPdfDocument]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QPdfFile::QPdfFile(QPdfDocument *doc)
    self._noteCreation(QPdfFile, lambda: Rituals.callFrom(
        'QtPdf', 'ritual_ZN8QPdfFileC1EP12QPdfDocument',
        self._addressOf(doc),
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

  def document(self) -> Optional[QPdfDocument]:
    """
    Calls Qt's 'QPdfDocument *QPdfFile::document()'.

    Qt's own words: https://doc.qt.io/qt-6/qpdffile.html#document

    Returns
    -------

    Optional[QPdfDocument]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPdfDocument *QPdfFile::document()
    address = self.uglySide.call('ritual_ZN8QPdfFile8documentEv')
    from . import QPdfDocument
    return QPdfDocument._cuteAt(address)
