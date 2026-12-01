"""
fulltextsearch::QHelpSearchIndexWriter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtHelp/6.12.0/QtHelp/private/qhelpsearchindexwriter_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means fulltextsearch::QHelpSearchIndexWriter to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..QtCore import QThread

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject


class QHelpSearchIndexWriter(QThread):
  """
  The cute side of Qt's fulltextsearch::QHelpSearchIndexWriter: a plain
  Python object standing in front of one C++
  fulltextsearch::QHelpSearchIndexWriter.

  It is built on the cute 'QThread', as Qt's
  fulltextsearch::QHelpSearchIndexWriter is built on Qt's QThread, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's fulltextsearch::QHelpSearchIndexWriter that has a
  ritual and that Python can call so far, 6 names in all: 'metaObject',
  'cancelIndexing', 'updateIndex', 'indexingStarted', 'indexingFinished',
  'run'. None can be made from Python: one comes out of a function of another
  class that gives one back. The data members of Qt's
  fulltextsearch::QHelpSearchIndexWriter that Python can read are attributes,
  4 in all: 'm_cancel', 'm_reindex', 'm_collectionFile',
  'm_indexFilesFolder'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *fulltextsearch::QHelpSearchIndexWriter::qt_metacast(const
    char *a0)': one of Qt's own inner workings.
  - Qt's 'int
    fulltextsearch::QHelpSearchIndexWriter::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'fulltextsearch::QHelpSearchIndexWriter::~QHelpSearchIndexWriter()':
    the destructor: Python never removes a C++
    fulltextsearch::QHelpSearchIndexWriter.

  What has no ritual
  ------------------

  4 of the 13 functions Qt declares: 2 not a gap; 2 leans on 'fulltextsearch.

  What to expect
  --------------

  - The C++ fulltextsearch::QHelpSearchIndexWriter is created at the first
    use, not by 'fulltextsearch::QHelpSearchIndexWriter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ fulltextsearch::QHelpSearchIndexWriter.
  - Qt tells when it has removed the C++
    fulltextsearch::QHelpSearchIndexWriter. Every call on the cute object,
    and every use of it as an argument, then raises 'RuntimeError', and
    nothing reaches C++.
  - Each name of Qt's fulltextsearch::QHelpSearchIndexWriter that has no cute
    function yet, '__init__', holds a function that raises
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
  __qt_class__ = 'fulltextsearch::QHelpSearchIndexWriter'
  #  The signals Qt declares in fulltextsearch::QHelpSearchIndexWriter, by
  #  name; 'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('indexingStarted', 'indexingFinished')

  #  A C++ fulltextsearch::QHelpSearchIndexWriter Python makes is of a C++
  #  class of ours, in which Python can take functions over. This ritual
  #  hands one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_fulltextsearch_QHelpSearchIndexWriter'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's fulltextsearch::QHelpSearchIndexWriter, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_cancel = Field()
  m_reindex = Field()
  m_collectionFile = Field()
  m_indexFilesFolder = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_cancel.GET
  def _getM_cancel(self) -> bool:
    """
    Reads Qt's data member 'bool
    fulltextsearch::QHelpSearchIndexWriter::m_cancel'.
    """
    #  reads the data member bool
    #      fulltextsearch::QHelpSearchIndexWriter::m_cancel
    return self.uglySide.call(
        'ritual_get_14fulltextsearch22QHelpSearchIndexWriter8m_cancel',
    )

  @m_reindex.GET
  def _getM_reindex(self) -> bool:
    """
    Reads Qt's data member 'bool
    fulltextsearch::QHelpSearchIndexWriter::m_reindex'.
    """
    #  reads the data member bool
    #      fulltextsearch::QHelpSearchIndexWriter::m_reindex
    return self.uglySide.call(
        'ritual_get_14fulltextsearch22QHelpSearchIndexWriter9m_reindex',
    )

  @m_collectionFile.GET
  def _getM_collectionFile(self) -> str:
    """
    Reads Qt's data member 'QString
    fulltextsearch::QHelpSearchIndexWriter::m_collectionFile'.
    """
    #  reads the data member QString
    #      fulltextsearch::QHelpSearchIndexWriter::m_collectionFile
    return self.uglySide.call(
        'ritual_get_14fulltextsearch22QHelpSearchIndexWriter16m_collectionF'
        'ile',
    )

  @m_indexFilesFolder.GET
  def _getM_indexFilesFolder(self) -> str:
    """
    Reads Qt's data member 'QString
    fulltextsearch::QHelpSearchIndexWriter::m_indexFilesFolder'.
    """
    #  reads the data member QString
    #      fulltextsearch::QHelpSearchIndexWriter::m_indexFilesFolder
    return self.uglySide.call(
        'ritual_get_14fulltextsearch22QHelpSearchIndexWriter18m_indexFilesF'
        'older',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *fulltextsearch::QHelpSearchIndexWriter::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/fulltextsearch-qhelpsearchindexwriter.html

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject
    #      *fulltextsearch::QHelpSearchIndexWriter::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK14fulltextsearch22QHelpSearchIndexWriter10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_cancel.SET
  def _setM_cancel(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    fulltextsearch::QHelpSearchIndexWriter::m_cancel'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_cancel', value, bool)
    #  writes the data member bool
    #      fulltextsearch::QHelpSearchIndexWriter::m_cancel
    self.uglySide.call(
        'ritual_set_14fulltextsearch22QHelpSearchIndexWriter8m_cancel',
        value,
    )

  @m_reindex.SET
  def _setM_reindex(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    fulltextsearch::QHelpSearchIndexWriter::m_reindex'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_reindex', value, bool)
    #  writes the data member bool
    #      fulltextsearch::QHelpSearchIndexWriter::m_reindex
    self.uglySide.call(
        'ritual_set_14fulltextsearch22QHelpSearchIndexWriter9m_reindex',
        value,
    )

  @m_collectionFile.SET
  def _setM_collectionFile(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    fulltextsearch::QHelpSearchIndexWriter::m_collectionFile'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_collectionFile', value, str)
    #  writes the data member QString
    #      fulltextsearch::QHelpSearchIndexWriter::m_collectionFile
    self.uglySide.call(
        'ritual_set_14fulltextsearch22QHelpSearchIndexWriter16m_collectionF'
        'ile',
        value,
    )

  @m_indexFilesFolder.SET
  def _setM_indexFilesFolder(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    fulltextsearch::QHelpSearchIndexWriter::m_indexFilesFolder'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_indexFilesFolder', value, str)
    #  writes the data member QString
    #      fulltextsearch::QHelpSearchIndexWriter::m_indexFilesFolder
    self.uglySide.call(
        'ritual_set_14fulltextsearch22QHelpSearchIndexWriter18m_indexFilesF'
        'older',
        value,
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
    Qt's 'fulltextsearch::QHelpSearchIndexWriter::QHelpSearchIndexWriter()':
    leans on
    'fulltextsearch::QHelpSearchIndexWriter::qt_metacall(QMetaObject::Call,
    int, void**)', which Qt's source does not mark for use from outside Qt
    and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'fulltextsearch.QHelpSearchIndexWriter.__init__' has no cute "
        "function yet. Qt's "
        "'fulltextsearch::QHelpSearchIndexWriter::QHelpSearchIndexWriter()':"
        " leans on "
        "'fulltextsearch::QHelpSearchIndexWriter::qt_metacall(QMetaObject::C"
        "all, int, void**)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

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

  def cancelIndexing(self) -> None:
    """
    Calls Qt's 'void
    fulltextsearch::QHelpSearchIndexWriter::cancelIndexing()'.

    Qt's own words:
    https://doc.qt.io/qt-6/fulltextsearch-qhelpsearchindexwriter.html
    """
    #  void fulltextsearch::QHelpSearchIndexWriter::cancelIndexing()
    self.uglySide.call(
        'ritual_ZN14fulltextsearch22QHelpSearchIndexWriter14cancelIndexingE'
        'v',
    )

  @overload(str, str, bool)
  def updateIndex(
      self,
      collectionFile: str,
      indexFilesFolder: str,
      reindex: bool,
  ) -> None:
    """
    Calls Qt's 'void
    fulltextsearch::QHelpSearchIndexWriter::updateIndex(const QString
    &collectionFile, const QString &indexFilesFolder, bool reindex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/fulltextsearch-qhelpsearchindexwriter.html

    Parameters
    ----------

    collectionFile : str
      Passed on as it is: a QString is made of it for the call.

    indexFilesFolder : str
      Passed on as it is: a QString is made of it for the call.

    reindex : bool
      Passed on as it is.
    """
    #  void fulltextsearch::QHelpSearchIndexWriter::updateIndex(const QString
    #      &collectionFile, const QString &indexFilesFolder, bool reindex)
    self.uglySide.call(
        'ritual_ZN14fulltextsearch22QHelpSearchIndexWriter11updateIndexERK7'
        'QStringS3_b',
        collectionFile, indexFilesFolder, reindex,
    )

  def indexingStarted(self) -> None:
    """
    Calls Qt's 'void
    fulltextsearch::QHelpSearchIndexWriter::indexingStarted()'.

    Qt's own words:
    https://doc.qt.io/qt-6/fulltextsearch-qhelpsearchindexwriter.html
    """
    #  void fulltextsearch::QHelpSearchIndexWriter::indexingStarted()
    self.uglySide.call(
        'ritual_ZN14fulltextsearch22QHelpSearchIndexWriter15indexingStarted'
        'Ev',
    )

  def indexingFinished(self) -> None:
    """
    Calls Qt's 'void
    fulltextsearch::QHelpSearchIndexWriter::indexingFinished()'.

    Qt's own words:
    https://doc.qt.io/qt-6/fulltextsearch-qhelpsearchindexwriter.html
    """
    #  void fulltextsearch::QHelpSearchIndexWriter::indexingFinished()
    self.uglySide.call(
        'ritual_ZN14fulltextsearch22QHelpSearchIndexWriter16indexingFinishe'
        'dEv',
    )

  def run(self) -> None:
    """
    Calls Qt's 'void fulltextsearch::QHelpSearchIndexWriter::run()'.

    Qt's own words:
    https://doc.qt.io/qt-6/fulltextsearch-qhelpsearchindexwriter.html#run
    """
    #  void fulltextsearch::QHelpSearchIndexWriter::run()
    self.uglySide.call(
        'ritual_ZN14fulltextsearch22QHelpSearchIndexWriter3runEv',
    )
