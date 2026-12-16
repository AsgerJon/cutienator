"""
QQuickWebEngineScriptCollection binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QQuickWebEngineScriptCollection
#  in 'QtWebEngineQuick/private/qquickwebenginescriptcollection_p.h', a
#  header ClassGenerator writes no class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from ..QtCore import QList, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtWebEngineCore import QWebEngineScript
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QWebEngineScript = WAIT['QWebEngineScript']


class QQuickWebEngineScriptCollection(QObject):
  """
  The cute side of Qt's QQuickWebEngineScriptCollection: the scripts a
  profile of Qt Quick's web engine runs in each page it loads. The profile
  hands its own out:

    script = QWebEngineScript()
    script.setName('greeting')
    script.setSourceCode('document.title = "Hello"')
    profile.userScripts().insert(script)

  It is built on the cute 'QObject', as Qt's QQuickWebEngineScriptCollection
  is built on Qt's QObject, and has everything that class has.

  An eldritch class: a program cannot make one by its name. Qt makes them,
  and 'QQuickWebEngineProfile.userScripts' hands them out. A 'WebEngineView'
  of QML has one of its own, for its pages alone, in its property
  'userScripts'.

  Qt's own words, for QML:
  https://doc.qt.io/qt-6/qml-qtwebengine-webenginescriptcollection.html

  What exists
  -----------

  Every function Qt's QQuickWebEngineScriptCollection offers a program, 8
  names in all: 'contains', 'find', 'collection', 'setCollection', 'insert',
  'remove', 'clear' and the signal 'collectionChanged'.

  What to expect
  --------------

  - Qt holds copies of the scripts: a QWebEngineScript changed after it was
    inserted changes nothing here.
  - Qt does not run a view's own scripts in every page, in QML alone too: of
    144 pages tried on 2026-12-16 it skipped one in 45, most of them where
    the script came right before the first page. The scripts of a profile ran
    in each of 144. What has to run belongs to the profile.
  - Qt removes the C++ object together with the profile or the view it
    belongs to. Every call on the cute object, and every use of it as an
    argument, then raises 'RuntimeError', and nothing reaches C++. Qt would
    go on using one that went before: 'deleteLater' raises 'RuntimeError'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickWebEngineScriptCollection'
  #  The signals Qt declares in QQuickWebEngineScriptCollection, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('collectionChanged',)

  #  A program may use a QQuickWebEngineScriptCollection and may not make one
  #  by its name. So calling the class raises 'EldritchError'; see
  #  'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Qt goes on using the C++ object and removes it itself: 'deleteLater' is
  #  refused. See 'CuteMixin.__removed_with__'.
  __removed_with__ = 'the profile or the view it belongs to'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QWebEngineScript)
  def contains(self, value: QWebEngineScript) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineScriptCollection::contains(const
    QWebEngineScript &value) const': whether a script equal to this one is
    here.

    Parameters
    ----------

    value : QWebEngineScript
      Passed on as a value: Qt reads the C++ QWebEngineScript, which stays
      Python's own.
    """
    #  bool QQuickWebEngineScriptCollection::contains(const QWebEngineScript
    #      &value) const
    return self.uglySide.call(
        'ritual_cute_quick_web_scripts_contains', self._valueOf(value),
    )

  @overload(str)
  def find(self, name: str) -> QList[QWebEngineScript]:
    """
    Calls Qt's 'QList<QWebEngineScript>
    QQuickWebEngineScriptCollection::find(const QString &name) const': the
    scripts of a name.

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QList[QWebEngineScript]
      A new cute list around the copy Qt gave back. Python owns it. Empty
      where no script has the name.
    """
    #  QList<QWebEngineScript> QQuickWebEngineScriptCollection::find(const
    #      QString &name) const
    address = self.uglySide.call('ritual_cute_quick_web_scripts_find', name)
    from ..QtWebEngineCore import QWebEngineScript
    return QList[QWebEngineScript]._cuteOwning(address)

  def collection(self) -> QList[QWebEngineScript]:
    """
    Calls Qt's 'QList<QWebEngineScript>
    QQuickWebEngineScriptCollection::collection() const', by the property of
    that name: all the scripts here.

    Returns
    -------

    QList[QWebEngineScript]
      A new cute list around the copy Qt gave back. Python owns it, so what
      is done to it changes nothing here; see 'setCollection' and 'insert'.
    """
    #  QList<QWebEngineScript> QQuickWebEngineScriptCollection::collection()
    #      const
    address = self.uglySide.call('ritual_cute_quick_web_scripts_collection')
    from ..QtWebEngineCore import QWebEngineScript
    return QList[QWebEngineScript]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QList[QWebEngineScript])
  def setCollection(self, scripts: QList[QWebEngineScript]) -> None:
    """
    Calls Qt's 'void QQuickWebEngineScriptCollection::setCollection(const
    QList<QWebEngineScript> &scripts)', by the property 'collection': these
    scripts take the place of all that are here.

    Parameters
    ----------

    scripts : QList[QWebEngineScript]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQuickWebEngineScriptCollection::setCollection(const
    #      QList<QWebEngineScript> &scripts)
    self.uglySide.call(
        'ritual_cute_quick_web_scripts_set_collection',
        self._valueOf(scripts),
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

  @overload(QWebEngineScript)
  def insert(self, script: QWebEngineScript) -> None:
    """
    Calls Qt's 'void QQuickWebEngineScriptCollection::insert(const
    QWebEngineScript &)': one more script, for the pages loaded from now on.

    Parameters
    ----------

    script : QWebEngineScript
      Passed on as a value: Qt takes a copy of the C++ QWebEngineScript,
      which stays Python's own.
    """
    #  void QQuickWebEngineScriptCollection::insert(const QWebEngineScript &)
    self.uglySide.call(
        'ritual_cute_quick_web_scripts_insert', self._valueOf(script),
    )

  @overload(QList[QWebEngineScript])
  def insert(self, list: QList[QWebEngineScript]) -> None:
    """
    Calls Qt's 'void QQuickWebEngineScriptCollection::insert(const
    QList<QWebEngineScript> &list)': several more scripts.

    Parameters
    ----------

    list : QList[QWebEngineScript]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQuickWebEngineScriptCollection::insert(const
    #      QList<QWebEngineScript> &list)
    self.uglySide.call(
        'ritual_cute_quick_web_scripts_insert_list', self._valueOf(list),
    )

  @overload(QWebEngineScript)
  def remove(self, script: QWebEngineScript) -> bool:
    """
    Calls Qt's 'bool QQuickWebEngineScriptCollection::remove(const
    QWebEngineScript &)'.

    Parameters
    ----------

    script : QWebEngineScript
      Passed on as a value: Qt reads the C++ QWebEngineScript, which stays
      Python's own.

    Returns
    -------

    bool
      Whether such a script was here.
    """
    #  bool QQuickWebEngineScriptCollection::remove(const QWebEngineScript &)
    return self.uglySide.call(
        'ritual_cute_quick_web_scripts_remove', self._valueOf(script),
    )

  def clear(self) -> None:
    """
    Calls Qt's 'void QQuickWebEngineScriptCollection::clear()': no script is
    here any more.
    """
    #  void QQuickWebEngineScriptCollection::clear()
    self.uglySide.call('ritual_cute_quick_web_scripts_clear')

  def collectionChanged(self) -> None:
    """
    Calls Qt's 'void QQuickWebEngineScriptCollection::collectionChanged()':
    the signal sent as 'setCollection', or 'collection' in QML, puts other
    scripts here. Qt does not send it for 'insert', 'remove' and 'clear'.
    """
    #  void QQuickWebEngineScriptCollection::collectionChanged()
    self.uglySide.call('ritual_cute_quick_web_scripts_collection_changed')
