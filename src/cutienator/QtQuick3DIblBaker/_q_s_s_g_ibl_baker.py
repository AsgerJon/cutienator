"""
QSSGIblBaker binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DIblBaker/6.12.0/QtQuick3DIblBaker/private/qssgiblbaker_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QSSGIblBaker to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QDir
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDir = WAIT['QDir']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGIblBaker(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGIblBaker: a plain Python object standing in front
  of one C++ QSSGIblBaker.

  C++ hands a QSSGIblBaker around as a copy, so every C++ QSSGIblBaker behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGIblBaker that has a ritual and that Python can
  call so far, 3 names in all: 'inputExtensions', 'outputExtension',
  'import_'. It can be made from Python, in 2 ways; see '__init__'. The data
  members of Qt's QSSGIblBaker that Python can read are attributes, 1 in all:
  'm_generatedFiles'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGIblBaker::~QSSGIblBaker()': the destructor: Python removes its
    C++ QSSGIblBaker by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 7 functions Qt declares: 1 not a gap.

  What to expect
  --------------

  - The C++ QSSGIblBaker is created at the first use, not by
    'QSSGIblBaker(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGIblBaker back gives a copy the ritual made for
    Python, in a new cute QSSGIblBaker.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGIblBaker'

  #  Qt's '~QSSGIblBaker()'. Naming it makes this a value class: Python owns
  #  every C++ QSSGIblBaker behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QSSGIblBakerD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGIblBaker, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_generatedFiles = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_generatedFiles.GET
  def _getM_generatedFiles(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QSSGIblBaker::m_generatedFiles' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGIblBaker. It keeps this object alive while it
    is held.
    """
    #  reads the data member QStringList QSSGIblBaker::m_generatedFiles
    address = self.uglySide.call(
        'ritual_get_12QSSGIblBaker16m_generatedFiles',
    )
    return QStringList._cuteInside(address, self)

  def inputExtensions(self) -> QStringList:
    """
    Calls Qt's 'const QStringList QSSGIblBaker::inputExtensions() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgiblbaker.html#inputExtensions

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QStringList QSSGIblBaker::inputExtensions() const
    address = self.uglySide.call(
        'ritual_ZNK12QSSGIblBaker15inputExtensionsEv',
    )
    return QStringList._cuteOwning(address)

  def outputExtension(self) -> str:
    """
    Calls Qt's 'const QString QSSGIblBaker::outputExtension() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgiblbaker.html#outputExtension

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  const QString QSSGIblBaker::outputExtension() const
    return self.uglySide.call('ritual_ZNK12QSSGIblBaker15outputExtensionEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_generatedFiles.SET
  def _setM_generatedFiles(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QSSGIblBaker::m_generatedFiles'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_generatedFiles', value, QStringList)
    #  writes the data member QStringList QSSGIblBaker::m_generatedFiles
    self.uglySide.call(
        'ritual_set_12QSSGIblBaker16m_generatedFiles', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGIblBaker:
    """
    Gives a new QSSGIblBaker made by Qt's copy constructor: a C++
    QSSGIblBaker of its own, which Python owns, holding what this one holds.
    """
    return QSSGIblBaker(self)

  def __deepcopy__(self, memo: dict) -> QSSGIblBaker:
    """As '__copy__': C++ copies a QSSGIblBaker whole."""
    return QSSGIblBaker(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSSGIblBaker::QSSGIblBaker()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgiblbaker.html#QSSGIblBaker
    """
    #  QSSGIblBaker::QSSGIblBaker()
    self._noteCreation(QSSGIblBaker, lambda: Rituals.callFrom(
        'QtQuick3DIblBaker', 'ritual_ZN12QSSGIblBakerC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGIblBaker) -> None:
    """
    Notes what was given, for Qt's 'QSSGIblBaker::QSSGIblBaker(const
    QSSGIblBaker &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgiblbaker.html#QSSGIblBaker

    Parameters
    ----------

    other : QSSGIblBaker
      Passed on as a value: Qt reads the C++ QSSGIblBaker, which stays
      Python's own.
    """
    #  QSSGIblBaker::QSSGIblBaker(const QSSGIblBaker &other)
    self._noteCreation(QSSGIblBaker, lambda: Rituals.callFrom(
        'QtQuick3DIblBaker', 'ritual_ZN12QSSGIblBakerC1ERKS_',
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

  @overload(str, QDir, int)
  @overload(str, QDir, NoneType)
  def import_(
      self,
      sourceFile: str,
      savePath: QDir,
      generatedFiles: Optional[int],
  ) -> str:
    """
    Calls Qt's 'const QString QSSGIblBaker::import(const QString &sourceFile,
    const QDir &savePath, QStringList *generatedFiles)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgiblbaker.html#import

    Parameters
    ----------

    sourceFile : str
      Passed on as it is: a QString is made of it for the call.

    savePath : QDir
      Passed on as a value: Qt reads the C++ QDir, which stays Python's own.

    generatedFiles : Optional[int]
      The address of a 'QStringList', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  const QString QSSGIblBaker::import(const QString &sourceFile, const
    #      QDir &savePath, QStringList *generatedFiles)
    return self.uglySide.call(
        'ritual_ZN12QSSGIblBaker6importERK7QStringRK4QDirP5QListIS0_E',
        sourceFile, self._valueOf(savePath), generatedFiles,
    )
