"""
QHelpSearchEngine binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtHelp/qhelpsearchengine.h, Qt 6.12.0. Changes made here are lost,
#  save 'hits', written by hand on 2026-12-07 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List, Never, Optional, Tuple

  from ..QtCore import QMetaObject
  from . import QHelpEngineCore, QHelpSearchQuery, QHelpSearchQueryWidget
  from . import QHelpSearchResult, QHelpSearchResultWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QHelpEngineCore = WAIT['QHelpEngineCore']
  QHelpSearchQuery = WAIT['QHelpSearchQuery']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QHelpSearchEngine(QObject):
  """
  The cute side of Qt's QHelpSearchEngine: a plain Python object standing in
  front of one C++ QHelpSearchEngine.

  It is built on the cute 'QObject', as Qt's QHelpSearchEngine is built on
  Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QHelpSearchEngine that has a ritual and that Python
  can call so far, 21 names in all: 'metaObject', 'tr', 'queryWidget',
  'resultWidget', 'hitsCount', 'hitCount', 'query', 'searchResultCount',
  'searchResults', 'searchInput', 'reindexDocumentation', 'cancelIndexing',
  'search', 'cancelSearching', 'scheduleIndexDocumentation',
  'indexingStarted', 'indexingFinished', 'searchingStarted',
  'searchingFinished', 'indexDocumentation', 'hits'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QHelpSearchEngine that Python can read are attributes, 1 in all: 'd'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QHelpSearchEngine::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QHelpSearchEngine::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QHelpSearchEngine::~QHelpSearchEngine()': the destructor: Python
    never removes a C++ QHelpSearchEngine.
  - Qt's 'writes the data member QHelpSearchEnginePrivate *
    QHelpSearchEngine::d': a data member of a type Python has no way to hand
    over yet.

  What has no ritual
  ------------------

  2 of the 28 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QHelpSearchEngine is created at the first use, not by
    'QHelpSearchEngine(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QHelpSearchEngine.
  - Qt tells when it has removed the C++ QHelpSearchEngine. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - 'hits' is written by hand: Qt's list of pairs is a list of Python of
    tuples, each the URL of a document and its title, as
    'engine.hits(0, 10)'.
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
    Calls Qt's 'QString QHelpSearchEngine::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qhelpsearchengine.html#tr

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
    #  QString QHelpSearchEngine::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtHelp', 'ritual_ZN17QHelpSearchEngine2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QHelpSearchEngine'
  #  The signals Qt declares in QHelpSearchEngine, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'indexingStarted', 'indexingFinished', 'searchingStarted',
      'searchingFinished',
  )

  #  A C++ QHelpSearchEngine Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QHelpSearchEngine'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QHelpSearchEngine, each read and written by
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
    Reads Qt's data member 'QHelpSearchEnginePrivate * QHelpSearchEngine::d'.
    """
    #  reads the data member QHelpSearchEnginePrivate * QHelpSearchEngine::d
    return self.uglySide.call('ritual_get_17QHelpSearchEngine1d')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QHelpSearchEngine::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qhelpsearchengine.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QHelpSearchEngine::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK17QHelpSearchEngine10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def hitsCount(self) -> int:
    """
    Calls Qt's 'int QHelpSearchEngine::hitsCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qhelpsearchengine.html#hitsCount
    """
    #  int QHelpSearchEngine::hitsCount() const
    return self.uglySide.call('ritual_ZNK17QHelpSearchEngine9hitsCountEv')

  def hitCount(self) -> int:
    """
    Calls Qt's 'int QHelpSearchEngine::hitCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qhelpsearchengine.html#hitCount
    """
    #  int QHelpSearchEngine::hitCount() const
    return self.uglySide.call('ritual_ZNK17QHelpSearchEngine8hitCountEv')

  def query(self) -> QList[QHelpSearchQuery]:
    """
    Calls Qt's 'QList<QHelpSearchQuery> QHelpSearchEngine::query() const'.

    Qt's own words: https://doc.qt.io/qt-6/qhelpsearchengine.html#query

    Returns
    -------

    QList[QHelpSearchQuery]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QHelpSearchQuery> QHelpSearchEngine::query() const
    address = self.uglySide.call('ritual_ZNK17QHelpSearchEngine5queryEv')
    from . import QHelpSearchQuery
    return QList[QHelpSearchQuery]._cuteOwning(address)

  def searchResultCount(self) -> int:
    """
    Calls Qt's 'int QHelpSearchEngine::searchResultCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhelpsearchengine.html#searchResultCount
    """
    #  int QHelpSearchEngine::searchResultCount() const
    return self.uglySide.call(
        'ritual_ZNK17QHelpSearchEngine17searchResultCountEv',
    )

  @overload(int, int)
  def searchResults(self, start: int, end: int) -> QList[QHelpSearchResult]:
    """
    Calls Qt's 'QList<QHelpSearchResult> QHelpSearchEngine::searchResults(int
    start, int end) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhelpsearchengine.html#searchResults

    Parameters
    ----------

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.

    Returns
    -------

    QList[QHelpSearchResult]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QHelpSearchResult> QHelpSearchEngine::searchResults(int start,
    #      int end) const
    address = self.uglySide.call(
        'ritual_ZNK17QHelpSearchEngine13searchResultsEii', start, end,
    )
    from . import QHelpSearchResult
    return QList[QHelpSearchResult]._cuteOwning(address)

  def searchInput(self) -> str:
    """
    Calls Qt's 'QString QHelpSearchEngine::searchInput() const'.

    Qt's own words: https://doc.qt.io/qt-6/qhelpsearchengine.html#searchInput

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QHelpSearchEngine::searchInput() const
    return self.uglySide.call('ritual_ZNK17QHelpSearchEngine11searchInputEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QHelpEngineCore)
  @overload(NoneType)
  @overload(QHelpEngineCore, QObject)
  @overload(QHelpEngineCore, NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      helpEngine: Optional[QHelpEngineCore],
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QHelpSearchEngine::QHelpSearchEngine(QHelpEngineCore *helpEngine,
    QObject *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhelpsearchengine.html#QHelpSearchEngine

    Parameters
    ----------

    helpEngine : Optional[QHelpEngineCore]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QHelpSearchEngine::QHelpSearchEngine(QHelpEngineCore *helpEngine,
    #      QObject *parent)
    self._noteCreation(QHelpSearchEngine, lambda: Rituals.callFrom(
        'QtHelp',
        'ritual_ZN17QHelpSearchEngineC1EP15QHelpEngineCoreP7QObject',
        self._addressOf(helpEngine), self._addressOf(parent, 'QObject'),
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

  def queryWidget(self) -> Optional[QHelpSearchQueryWidget]:
    """
    Calls Qt's 'QHelpSearchQueryWidget *QHelpSearchEngine::queryWidget()'.

    Qt's own words: https://doc.qt.io/qt-6/qhelpsearchengine.html#queryWidget

    Returns
    -------

    Optional[QHelpSearchQueryWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QHelpSearchQueryWidget *QHelpSearchEngine::queryWidget()
    address = self.uglySide.call(
        'ritual_ZN17QHelpSearchEngine11queryWidgetEv',
    )
    from . import QHelpSearchQueryWidget
    return QHelpSearchQueryWidget._cuteAt(address)

  def resultWidget(self) -> Optional[QHelpSearchResultWidget]:
    """
    Calls Qt's 'QHelpSearchResultWidget *QHelpSearchEngine::resultWidget()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhelpsearchengine.html#resultWidget

    Returns
    -------

    Optional[QHelpSearchResultWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QHelpSearchResultWidget *QHelpSearchEngine::resultWidget()
    address = self.uglySide.call(
        'ritual_ZN17QHelpSearchEngine12resultWidgetEv',
    )
    from . import QHelpSearchResultWidget
    return QHelpSearchResultWidget._cuteAt(address)

  def reindexDocumentation(self) -> None:
    """
    Calls Qt's 'void QHelpSearchEngine::reindexDocumentation()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhelpsearchengine.html#reindexDocumentation
    """
    #  void QHelpSearchEngine::reindexDocumentation()
    self.uglySide.call(
        'ritual_ZN17QHelpSearchEngine20reindexDocumentationEv',
    )

  def cancelIndexing(self) -> None:
    """
    Calls Qt's 'void QHelpSearchEngine::cancelIndexing()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhelpsearchengine.html#cancelIndexing
    """
    #  void QHelpSearchEngine::cancelIndexing()
    self.uglySide.call('ritual_ZN17QHelpSearchEngine14cancelIndexingEv')

  @overload(QList[QHelpSearchQuery])
  def search(self, queryList: QList[QHelpSearchQuery]) -> None:
    """
    Calls Qt's 'void QHelpSearchEngine::search(const QList<QHelpSearchQuery>
    &queryList)'.

    Qt's own words: https://doc.qt.io/qt-6/qhelpsearchengine.html#search

    Parameters
    ----------

    queryList : QList[QHelpSearchQuery]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QHelpSearchEngine::search(const QList<QHelpSearchQuery>
    #      &queryList)
    self.uglySide.call(
        'ritual_ZN17QHelpSearchEngine6searchERK5QListI16QHelpSearchQueryE',
        self._valueOf(queryList),
    )

  @overload(str)
  def search(self, searchInput: str) -> None:
    """
    Calls Qt's 'void QHelpSearchEngine::search(const QString &searchInput)'.

    Qt's own words: https://doc.qt.io/qt-6/qhelpsearchengine.html#search

    Parameters
    ----------

    searchInput : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QHelpSearchEngine::search(const QString &searchInput)
    self.uglySide.call(
        'ritual_ZN17QHelpSearchEngine6searchERK7QString', searchInput,
    )

  def cancelSearching(self) -> None:
    """
    Calls Qt's 'void QHelpSearchEngine::cancelSearching()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhelpsearchengine.html#cancelSearching
    """
    #  void QHelpSearchEngine::cancelSearching()
    self.uglySide.call('ritual_ZN17QHelpSearchEngine15cancelSearchingEv')

  def scheduleIndexDocumentation(self) -> None:
    """
    Calls Qt's 'void QHelpSearchEngine::scheduleIndexDocumentation()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhelpsearchengine.html#scheduleIndexDocumentation
    """
    #  void QHelpSearchEngine::scheduleIndexDocumentation()
    self.uglySide.call(
        'ritual_ZN17QHelpSearchEngine26scheduleIndexDocumentationEv',
    )

  def indexingStarted(self) -> None:
    """
    Calls Qt's 'void QHelpSearchEngine::indexingStarted()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhelpsearchengine.html#indexingStarted
    """
    #  void QHelpSearchEngine::indexingStarted()
    self.uglySide.call('ritual_ZN17QHelpSearchEngine15indexingStartedEv')

  def indexingFinished(self) -> None:
    """
    Calls Qt's 'void QHelpSearchEngine::indexingFinished()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhelpsearchengine.html#indexingFinished
    """
    #  void QHelpSearchEngine::indexingFinished()
    self.uglySide.call('ritual_ZN17QHelpSearchEngine16indexingFinishedEv')

  def searchingStarted(self) -> None:
    """
    Calls Qt's 'void QHelpSearchEngine::searchingStarted()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhelpsearchengine.html#searchingStarted
    """
    #  void QHelpSearchEngine::searchingStarted()
    self.uglySide.call('ritual_ZN17QHelpSearchEngine16searchingStartedEv')

  @overload(int)
  def searchingFinished(self, searchResultCount: int) -> None:
    """
    Calls Qt's 'void QHelpSearchEngine::searchingFinished(int
    searchResultCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhelpsearchengine.html#searchingFinished

    Parameters
    ----------

    searchResultCount : int
      Passed on as it is.
    """
    #  void QHelpSearchEngine::searchingFinished(int searchResultCount)
    self.uglySide.call(
        'ritual_ZN17QHelpSearchEngine17searchingFinishedEi',
        searchResultCount,
    )

  def indexDocumentation(self) -> None:
    """
    Calls Qt's 'void QHelpSearchEngine::indexDocumentation()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhelpsearchengine.html#indexDocumentation
    """
    #  void QHelpSearchEngine::indexDocumentation()
    self.uglySide.call('ritual_ZN17QHelpSearchEngine18indexDocumentationEv')

  @overload(int, int)
  def hits(self, start: int, end: int) -> List[Tuple[str, str]]:
    """
    Gives the hits of the last search from 'start' up to 'end', each the
    URL of a document and its title, as Qt's 'QList<SearchHit>
    QHelpSearchEngine::hits(int start, int end) const' gives them:
    '[("qthelp://org.qt-project.qtcore/doc/qobject.html", "QObject
    Class"), ...]'. Written by hand on 2026-12-07: Qt's SearchHit is
    'QPair<QString, QString>', and a list of pairs has no cute class, so a
    ritual written by hand gives the pairs as one QStringList, each URL
    followed by its title, which Python pairs up again.

    Qt deprecates the function since Qt 5.9, in favour of
    'searchResults', which gives a snippet of each document as well. It
    is kept, as Qt keeps it.

    Qt's own words: https://doc.qt.io/qt-6/qhelpsearchengine.html#hits

    Parameters
    ----------

    start : int
      The index of the first hit, from 0.

    end : int
      The index after the last hit. Qt gives no hit past the last one, and
      no hit at all where 'end' is not past 'start'.

    Returns
    -------

    List[Tuple[str, str]]
      A list of Python, of one tuple for each hit: the URL, as text, and
      the title. Empty where there was no search, or the search found
      nothing. Python's own: nothing of it stands for Qt's.

    Raises
    ------

    OverflowError
      'start' or 'end' does not fit in C++'s 'int'. Nothing reaches C++
      then.
    """
    from ..QtCore import QStringList
    for name, number in (('start', start), ('end', end)):
      if not -2 ** 31 <= number < 2 ** 31:
        infoSpec = """'%s' is %d, which does not fit in C++'s 'int', which
        Qt takes."""
        raise OverflowError(' '.join((infoSpec % (name, number)).split()))
    #  QList<SearchHit> QHelpSearchEngine::hits(int start, int end) const
    address = self.uglySide.call(
        'ritual_cute_help_search_engine_hits', start, end)
    flat = list(QStringList._cuteOwning(address))
    return list(zip(flat[0::2], flat[1::2]))
