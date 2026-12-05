"""
QFileIconProviderPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qfileiconprovider_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QFileIconProviderPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtGui import QAbstractFileIconProviderPrivate
from . import QStyle

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QFileInfo
  from ..QtGui import QIcon
  from . import QFileIconProvider
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QFileIconProvider = WAIT['QFileIconProvider']
  QFileInfo = WAIT['QFileInfo']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QFileIconProviderPrivate(QAbstractFileIconProviderPrivate):
  """
  The cute side of Qt's QFileIconProviderPrivate: a plain Python object
  standing in front of one C++ QFileIconProviderPrivate.

  It is built on the cute 'QAbstractFileIconProviderPrivate', as Qt's
  QFileIconProviderPrivate is built on Qt's QAbstractFileIconProviderPrivate,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QFileIconProviderPrivate that has a ritual and that
  Python can call so far, 2 names in all: 'q_func', 'getIcon'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QFileIconProviderPrivate that Python can read are attributes, 15 in all:
  'homePath', 'file', 'fileLink', 'directory', 'directoryLink', 'harddisk',
  'floppy', 'cdrom', 'ram', 'network', 'computer', 'desktop', 'trashcan',
  'generic', 'home'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QFileIconProvider *QFileIconProviderPrivate::q_func() const':
    takes in Python what 'QFileIconProvider
    *QFileIconProviderPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QFileIconProviderPrivate is created at the first use, not by
    'QFileIconProviderPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QFileIconProviderPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFileIconProviderPrivate'

  #  What C++ makes a QFileIconProviderPrivate of, unasked, where a
  #  QFileIconProviderPrivate is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QFileIconProviderPrivate is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QFileIconProvider',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QFileIconProviderPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  homePath = Field()
  file = Field()
  fileLink = Field()
  directory = Field()
  directoryLink = Field()
  harddisk = Field()
  floppy = Field()
  cdrom = Field()
  ram = Field()
  network = Field()
  computer = Field()
  desktop = Field()
  trashcan = Field()
  generic = Field()
  home = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @homePath.GET
  def _getHomePath(self) -> str:
    """
    Reads Qt's data member 'QString QFileIconProviderPrivate::homePath'.
    """
    #  reads the data member const QString QFileIconProviderPrivate::homePath
    return self.uglySide.call(
        'ritual_get_24QFileIconProviderPrivate8homePath',
    )

  @file.GET
  def _getFile(self) -> QIcon:
    """
    Reads Qt's data member 'QIcon QFileIconProviderPrivate::file' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QFileIconProviderPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QIcon QFileIconProviderPrivate::file
    address = self.uglySide.call(
        'ritual_get_24QFileIconProviderPrivate4file',
    )
    from ..QtGui import QIcon
    return QIcon._cuteInside(address, self)

  @fileLink.GET
  def _getFileLink(self) -> QIcon:
    """
    Reads Qt's data member 'QIcon QFileIconProviderPrivate::fileLink' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QFileIconProviderPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QIcon QFileIconProviderPrivate::fileLink
    address = self.uglySide.call(
        'ritual_get_24QFileIconProviderPrivate8fileLink',
    )
    from ..QtGui import QIcon
    return QIcon._cuteInside(address, self)

  @directory.GET
  def _getDirectory(self) -> QIcon:
    """
    Reads Qt's data member 'QIcon QFileIconProviderPrivate::directory' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QFileIconProviderPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QIcon QFileIconProviderPrivate::directory
    address = self.uglySide.call(
        'ritual_get_24QFileIconProviderPrivate9directory',
    )
    from ..QtGui import QIcon
    return QIcon._cuteInside(address, self)

  @directoryLink.GET
  def _getDirectoryLink(self) -> QIcon:
    """
    Reads Qt's data member 'QIcon QFileIconProviderPrivate::directoryLink' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QFileIconProviderPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QIcon QFileIconProviderPrivate::directoryLink
    address = self.uglySide.call(
        'ritual_get_24QFileIconProviderPrivate13directoryLink',
    )
    from ..QtGui import QIcon
    return QIcon._cuteInside(address, self)

  @harddisk.GET
  def _getHarddisk(self) -> QIcon:
    """
    Reads Qt's data member 'QIcon QFileIconProviderPrivate::harddisk' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QFileIconProviderPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QIcon QFileIconProviderPrivate::harddisk
    address = self.uglySide.call(
        'ritual_get_24QFileIconProviderPrivate8harddisk',
    )
    from ..QtGui import QIcon
    return QIcon._cuteInside(address, self)

  @floppy.GET
  def _getFloppy(self) -> QIcon:
    """
    Reads Qt's data member 'QIcon QFileIconProviderPrivate::floppy' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QFileIconProviderPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QIcon QFileIconProviderPrivate::floppy
    address = self.uglySide.call(
        'ritual_get_24QFileIconProviderPrivate6floppy',
    )
    from ..QtGui import QIcon
    return QIcon._cuteInside(address, self)

  @cdrom.GET
  def _getCdrom(self) -> QIcon:
    """
    Reads Qt's data member 'QIcon QFileIconProviderPrivate::cdrom' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QFileIconProviderPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QIcon QFileIconProviderPrivate::cdrom
    address = self.uglySide.call(
        'ritual_get_24QFileIconProviderPrivate5cdrom',
    )
    from ..QtGui import QIcon
    return QIcon._cuteInside(address, self)

  @ram.GET
  def _getRam(self) -> QIcon:
    """
    Reads Qt's data member 'QIcon QFileIconProviderPrivate::ram' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QFileIconProviderPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QIcon QFileIconProviderPrivate::ram
    address = self.uglySide.call('ritual_get_24QFileIconProviderPrivate3ram')
    from ..QtGui import QIcon
    return QIcon._cuteInside(address, self)

  @network.GET
  def _getNetwork(self) -> QIcon:
    """
    Reads Qt's data member 'QIcon QFileIconProviderPrivate::network' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QFileIconProviderPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QIcon QFileIconProviderPrivate::network
    address = self.uglySide.call(
        'ritual_get_24QFileIconProviderPrivate7network',
    )
    from ..QtGui import QIcon
    return QIcon._cuteInside(address, self)

  @computer.GET
  def _getComputer(self) -> QIcon:
    """
    Reads Qt's data member 'QIcon QFileIconProviderPrivate::computer' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QFileIconProviderPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QIcon QFileIconProviderPrivate::computer
    address = self.uglySide.call(
        'ritual_get_24QFileIconProviderPrivate8computer',
    )
    from ..QtGui import QIcon
    return QIcon._cuteInside(address, self)

  @desktop.GET
  def _getDesktop(self) -> QIcon:
    """
    Reads Qt's data member 'QIcon QFileIconProviderPrivate::desktop' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QFileIconProviderPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QIcon QFileIconProviderPrivate::desktop
    address = self.uglySide.call(
        'ritual_get_24QFileIconProviderPrivate7desktop',
    )
    from ..QtGui import QIcon
    return QIcon._cuteInside(address, self)

  @trashcan.GET
  def _getTrashcan(self) -> QIcon:
    """
    Reads Qt's data member 'QIcon QFileIconProviderPrivate::trashcan' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QFileIconProviderPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QIcon QFileIconProviderPrivate::trashcan
    address = self.uglySide.call(
        'ritual_get_24QFileIconProviderPrivate8trashcan',
    )
    from ..QtGui import QIcon
    return QIcon._cuteInside(address, self)

  @generic.GET
  def _getGeneric(self) -> QIcon:
    """
    Reads Qt's data member 'QIcon QFileIconProviderPrivate::generic' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QFileIconProviderPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QIcon QFileIconProviderPrivate::generic
    address = self.uglySide.call(
        'ritual_get_24QFileIconProviderPrivate7generic',
    )
    from ..QtGui import QIcon
    return QIcon._cuteInside(address, self)

  @home.GET
  def _getHome(self) -> QIcon:
    """
    Reads Qt's data member 'QIcon QFileIconProviderPrivate::home' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QFileIconProviderPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QIcon QFileIconProviderPrivate::home
    address = self.uglySide.call(
        'ritual_get_24QFileIconProviderPrivate4home',
    )
    from ..QtGui import QIcon
    return QIcon._cuteInside(address, self)

  @overload(QStyle.StandardPixmap)
  def getIcon(self, name: QStyle.StandardPixmap) -> QIcon:
    """
    Calls Qt's 'QIcon
    QFileIconProviderPrivate::getIcon(QStyle::StandardPixmap name) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfileiconproviderprivate.html#getIcon

    Parameters
    ----------

    name : QStyle.StandardPixmap
      Passed on as its number.

    Returns
    -------

    QIcon
      A new cute QIcon around the copy Qt gave back. Python owns it.
    """
    #  QIcon QFileIconProviderPrivate::getIcon(QStyle::StandardPixmap name)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK24QFileIconProviderPrivate7getIconEN6QStyle14StandardPix'
        'mapE',
        name.value,
    )
    from ..QtGui import QIcon
    return QIcon._cuteOwning(address)

  @overload(QFileInfo)
  def getIcon(self, fi: QFileInfo) -> QIcon:
    """
    Calls Qt's 'QIcon QFileIconProviderPrivate::getIcon(const QFileInfo &fi)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfileiconproviderprivate.html#getIcon

    Parameters
    ----------

    fi : QFileInfo
      Passed on as a value: Qt reads the C++ QFileInfo, which stays Python's
      own.

    Returns
    -------

    QIcon
      A new cute QIcon around the copy Qt gave back. Python owns it.
    """
    #  QIcon QFileIconProviderPrivate::getIcon(const QFileInfo &fi) const
    address = self.uglySide.call(
        'ritual_ZNK24QFileIconProviderPrivate7getIconERK9QFileInfo',
        self._valueOf(fi),
    )
    from ..QtGui import QIcon
    return QIcon._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @file.SET
  def _setFile(self, value: QIcon) -> None:
    """
    Writes Qt's data member 'QIcon QFileIconProviderPrivate::file'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QIcon
    if not isinstance(value, QIcon):
      raise TypeException('file', value, QIcon)
    #  writes the data member QIcon QFileIconProviderPrivate::file
    self.uglySide.call(
        'ritual_set_24QFileIconProviderPrivate4file', self._valueOf(value),
    )

  @fileLink.SET
  def _setFileLink(self, value: QIcon) -> None:
    """
    Writes Qt's data member 'QIcon QFileIconProviderPrivate::fileLink'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QIcon
    if not isinstance(value, QIcon):
      raise TypeException('fileLink', value, QIcon)
    #  writes the data member QIcon QFileIconProviderPrivate::fileLink
    self.uglySide.call(
        'ritual_set_24QFileIconProviderPrivate8fileLink',
        self._valueOf(value),
    )

  @directory.SET
  def _setDirectory(self, value: QIcon) -> None:
    """
    Writes Qt's data member 'QIcon QFileIconProviderPrivate::directory'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QIcon
    if not isinstance(value, QIcon):
      raise TypeException('directory', value, QIcon)
    #  writes the data member QIcon QFileIconProviderPrivate::directory
    self.uglySide.call(
        'ritual_set_24QFileIconProviderPrivate9directory',
        self._valueOf(value),
    )

  @directoryLink.SET
  def _setDirectoryLink(self, value: QIcon) -> None:
    """
    Writes Qt's data member 'QIcon QFileIconProviderPrivate::directoryLink'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QIcon
    if not isinstance(value, QIcon):
      raise TypeException('directoryLink', value, QIcon)
    #  writes the data member QIcon QFileIconProviderPrivate::directoryLink
    self.uglySide.call(
        'ritual_set_24QFileIconProviderPrivate13directoryLink',
        self._valueOf(value),
    )

  @harddisk.SET
  def _setHarddisk(self, value: QIcon) -> None:
    """
    Writes Qt's data member 'QIcon QFileIconProviderPrivate::harddisk'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QIcon
    if not isinstance(value, QIcon):
      raise TypeException('harddisk', value, QIcon)
    #  writes the data member QIcon QFileIconProviderPrivate::harddisk
    self.uglySide.call(
        'ritual_set_24QFileIconProviderPrivate8harddisk',
        self._valueOf(value),
    )

  @floppy.SET
  def _setFloppy(self, value: QIcon) -> None:
    """
    Writes Qt's data member 'QIcon QFileIconProviderPrivate::floppy'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QIcon
    if not isinstance(value, QIcon):
      raise TypeException('floppy', value, QIcon)
    #  writes the data member QIcon QFileIconProviderPrivate::floppy
    self.uglySide.call(
        'ritual_set_24QFileIconProviderPrivate6floppy', self._valueOf(value),
    )

  @cdrom.SET
  def _setCdrom(self, value: QIcon) -> None:
    """
    Writes Qt's data member 'QIcon QFileIconProviderPrivate::cdrom'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QIcon
    if not isinstance(value, QIcon):
      raise TypeException('cdrom', value, QIcon)
    #  writes the data member QIcon QFileIconProviderPrivate::cdrom
    self.uglySide.call(
        'ritual_set_24QFileIconProviderPrivate5cdrom', self._valueOf(value),
    )

  @ram.SET
  def _setRam(self, value: QIcon) -> None:
    """
    Writes Qt's data member 'QIcon QFileIconProviderPrivate::ram'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QIcon
    if not isinstance(value, QIcon):
      raise TypeException('ram', value, QIcon)
    #  writes the data member QIcon QFileIconProviderPrivate::ram
    self.uglySide.call(
        'ritual_set_24QFileIconProviderPrivate3ram', self._valueOf(value),
    )

  @network.SET
  def _setNetwork(self, value: QIcon) -> None:
    """
    Writes Qt's data member 'QIcon QFileIconProviderPrivate::network'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QIcon
    if not isinstance(value, QIcon):
      raise TypeException('network', value, QIcon)
    #  writes the data member QIcon QFileIconProviderPrivate::network
    self.uglySide.call(
        'ritual_set_24QFileIconProviderPrivate7network',
        self._valueOf(value),
    )

  @computer.SET
  def _setComputer(self, value: QIcon) -> None:
    """
    Writes Qt's data member 'QIcon QFileIconProviderPrivate::computer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QIcon
    if not isinstance(value, QIcon):
      raise TypeException('computer', value, QIcon)
    #  writes the data member QIcon QFileIconProviderPrivate::computer
    self.uglySide.call(
        'ritual_set_24QFileIconProviderPrivate8computer',
        self._valueOf(value),
    )

  @desktop.SET
  def _setDesktop(self, value: QIcon) -> None:
    """
    Writes Qt's data member 'QIcon QFileIconProviderPrivate::desktop'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QIcon
    if not isinstance(value, QIcon):
      raise TypeException('desktop', value, QIcon)
    #  writes the data member QIcon QFileIconProviderPrivate::desktop
    self.uglySide.call(
        'ritual_set_24QFileIconProviderPrivate7desktop',
        self._valueOf(value),
    )

  @trashcan.SET
  def _setTrashcan(self, value: QIcon) -> None:
    """
    Writes Qt's data member 'QIcon QFileIconProviderPrivate::trashcan'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QIcon
    if not isinstance(value, QIcon):
      raise TypeException('trashcan', value, QIcon)
    #  writes the data member QIcon QFileIconProviderPrivate::trashcan
    self.uglySide.call(
        'ritual_set_24QFileIconProviderPrivate8trashcan',
        self._valueOf(value),
    )

  @generic.SET
  def _setGeneric(self, value: QIcon) -> None:
    """
    Writes Qt's data member 'QIcon QFileIconProviderPrivate::generic'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QIcon
    if not isinstance(value, QIcon):
      raise TypeException('generic', value, QIcon)
    #  writes the data member QIcon QFileIconProviderPrivate::generic
    self.uglySide.call(
        'ritual_set_24QFileIconProviderPrivate7generic',
        self._valueOf(value),
    )

  @home.SET
  def _setHome(self, value: QIcon) -> None:
    """
    Writes Qt's data member 'QIcon QFileIconProviderPrivate::home'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QIcon
    if not isinstance(value, QIcon):
      raise TypeException('home', value, QIcon)
    #  writes the data member QIcon QFileIconProviderPrivate::home
    self.uglySide.call(
        'ritual_set_24QFileIconProviderPrivate4home', self._valueOf(value),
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

  @overload(QFileIconProvider)
  @overload(NoneType)
  def __init__(self, q: Optional[QFileIconProvider]) -> None:
    """
    Notes what was given, for Qt's
    'QFileIconProviderPrivate::QFileIconProviderPrivate(QFileIconProvider
    *q)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qfileiconproviderprivate.html

    Parameters
    ----------

    q : Optional[QFileIconProvider]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QFileIconProviderPrivate::QFileIconProviderPrivate(QFileIconProvider
    #      *q)
    self._noteCreation(QFileIconProviderPrivate, lambda: Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN24QFileIconProviderPrivateC1EP17QFileIconProvider',
        self._addressOf(q),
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

  def q_func(self) -> Optional[QFileIconProvider]:
    """
    Calls Qt's 'QFileIconProvider *QFileIconProviderPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfileiconproviderprivate.html#q_func

    Returns
    -------

    Optional[QFileIconProvider]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QFileIconProvider *QFileIconProviderPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN24QFileIconProviderPrivate6q_funcEv',
    )
    from . import QFileIconProvider
    return QFileIconProvider._cuteAt(address)
