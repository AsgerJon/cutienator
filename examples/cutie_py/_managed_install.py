"""ManagedInstall keeps the server of llama.cpp and the models CutiePy
downloads."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import hashlib
import os
import shutil
import stat
import sys
import tarfile
import threading
import urllib.request
import zipfile
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, Iterable, Optional, Tuple

  Pin = Tuple[str, str, int, str]
  Progress = Callable[[int, int], None]


class ManagedInstall:
  """
  The files of the language model CutiePy runs itself, in a folder of
  their own: 'llama', the server of each build unpacked; 'models', the
  models; 'downloads', what is being downloaded. A file is named by the
  start of its SHA-256 as well, so a new pin never takes a file of an
  old one for its own.

  A download streams into a file '.partial' beside where it goes, and
  is moved there only once its size and its SHA-256 are those of the
  pin; else it is refused and deleted. An archive is unpacked only of
  files, folders and links inside the folder it is unpacked to; any
  other entry is refused. Installing, pruning and deleting take turns,
  so neither cleanup takes a download in progress.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def findFolder() -> str:
    """Gives the folder of the downloads, among the caches of this user:
    '~/.cache/cutie_py/managed' on Linux, as XDG_CACHE_HOME says,
    '~/Library/Caches/cutie_py/managed' on macOS, and
    '%LOCALAPPDATA%\\cutie_py\\managed' on Windows."""
    if sys.platform in ('win32', 'cygwin'):
      base = os.environ.get('LOCALAPPDATA') or os.path.expanduser(
          os.path.join('~', 'AppData', 'Local'))
    elif sys.platform == 'darwin':
      base = os.path.expanduser(os.path.join('~', 'Library', 'Caches'))
    else:
      base = os.environ.get('XDG_CACHE_HOME') or os.path.expanduser(
          os.path.join('~', '.cache'))
    return os.path.join(base, 'cutie_py', 'managed')

  @staticmethod
  def _inside(root: str, name: str) -> str:
    """
    Gives the path an entry of an archive goes to inside a folder.

    Raises
    ------

    ValueError
      The entry would go outside the folder.
    """
    if os.path.isabs(name) or name.startswith(('/', '\\')):
      raise ValueError("The archive has an entry at '%s', outside the "
                       "folder it is unpacked to." % name)
    path = os.path.normpath(os.path.join(root, name))
    if os.path.commonpath([root, path]) != root:
      raise ValueError("The archive has an entry at '%s', outside the "
                       "folder it is unpacked to." % name)
    return path

  @staticmethod
  def _countBytes(path: str) -> int:
    """Gives the bytes of the files in a folder, 0 when there is none."""
    total = 0
    for folder, _, files in os.walk(path):
      for name in files:
        full = os.path.join(folder, name)
        if not os.path.islink(full):
          total += os.path.getsize(full)
    return total

  @classmethod
  def unpack(cls, archive: str, root: str) -> None:
    """
    Unpacks an archive, '.zip' or '.tar.gz', into a folder.

    Raises
    ------

    ValueError
      An entry would go outside the folder, or is neither a file, a
      folder nor a link inside it.
    """
    root = os.path.abspath(root)
    os.makedirs(root, exist_ok=True)
    if archive.endswith('.zip'):
      with zipfile.ZipFile(archive) as packed:
        for entry in packed.infolist():
          path = cls._inside(root, entry.filename)
          if entry.is_dir():
            os.makedirs(path, exist_ok=True)
            continue
          os.makedirs(os.path.dirname(path), exist_ok=True)
          with packed.open(entry) as source, open(path, 'wb') as target:
            shutil.copyfileobj(source, target)
      return
    with tarfile.open(archive, 'r:gz') as packed:
      for entry in packed.getmembers():
        path = cls._inside(root, entry.name)
        if entry.isdir():
          os.makedirs(path, exist_ok=True)
        elif entry.issym():
          cls._inside(root, os.path.join(os.path.dirname(entry.name),
                                         entry.linkname))
          os.makedirs(os.path.dirname(path), exist_ok=True)
          os.symlink(entry.linkname, path)
        elif entry.isfile():
          os.makedirs(os.path.dirname(path), exist_ok=True)
          with packed.extractfile(entry) as source, open(
              path, 'wb') as target:
            shutil.copyfileobj(source, target)
          if entry.mode & 0o111:
            os.chmod(path, os.stat(path).st_mode | stat.S_IXUSR
                     | stat.S_IXGRP | stat.S_IXOTH)
        else:
          raise ValueError("The archive has '%s', which is neither a "
                           "file, a folder nor a link." % entry.name)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  Bytes read at a time.
  CHUNK = 1 << 16
  #  Seconds a download may wait for the next bytes.
  TIMEOUT = 60

  #  Fallback Variables

  #  Private Variables
  __install_root__ = None
  __install_lock__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getRoot(self) -> str:
    """Gives the folder of the downloads, by default 'findFolder'."""
    if self.__install_root__ is None:
      self.__install_root__ = self.findFolder()
    return self.__install_root__

  def getLogPath(self, name: str = 'llama-server.log') -> str:
    """Gives the file a server writes what it does to, by its name: the
    completion's by default."""
    return os.path.join(self.getRoot(), 'logs', name)

  def getProgram(self, build: Pin, program: str) -> str:
    """Gives where the server of a build is, when it is unpacked."""
    return os.path.join(self.getRoot(), 'llama', self._folder(build),
                        *program.split('/'))

  def getModelPath(self, model: Pin) -> str:
    """Gives where a model is, when it is downloaded."""
    return os.path.join(self.getRoot(), 'models', self._name(model))

  def findInstalled(self, build: Pin, program: str, model: Pin
                    ) -> Optional[Tuple[str, str]]:
    """Gives the server and the model, when both are there, else
    None."""
    server, gguf = self.getProgram(build, program), self.getModelPath(model)
    if os.path.isfile(server) and os.path.isfile(gguf):
      return server, gguf
    return None

  def countPending(self, build: Pin, program: str, model: Pin) -> int:
    """Gives the bytes still to download for a server and a model."""
    total = 0
    if not os.path.isfile(self.getProgram(build, program)):
      total += build[2]
    if not os.path.isfile(self.getModelPath(model)):
      total += model[2]
    return total

  def countDownloaded(self) -> int:
    """Gives the bytes the servers and models downloaded take."""
    return sum(self._countBytes(os.path.join(self.getRoot(), name))
               for name in ('llama', 'models', 'downloads'))

  def _getLock(self) -> threading.Lock:
    """Gives the lock the installing and the cleanups take turns by."""
    if self.__install_lock__ is None:
      self.__install_lock__ = threading.Lock()
    return self.__install_lock__

  @staticmethod
  def _name(pin: Pin) -> str:
    """Gives the name a pinned file is kept under."""
    return '%s-%s' % (pin[3][:12], pin[1])

  @classmethod
  def _folder(cls, build: Pin) -> str:
    """Gives the name of the folder the archive of a server is unpacked
    to: its own, without '.zip' or '.tar.gz'."""
    name = cls._name(build)
    for ending in ('.tar.gz', '.zip'):
      if name.endswith(ending):
        return name[:-len(ending)]
    return name

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setRoot(self, root: str) -> None:
    """Sets the folder of the downloads."""
    self.__install_root__ = os.path.abspath(root)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def install(self, build: Pin, program: str, model: Pin,
              progress: Progress) -> Tuple[str, str]:
    """
    Downloads and unpacks what is missing of a server and a model, and
    gives where they are. 'progress' is told the bytes done and those
    to do after each piece; it may raise to stop the download, which is
    then deleted.

    Raises
    ------

    ValueError
      A download is not the size or the SHA-256 of its pin, the server
      came with an archive that is refused, or it has no program where
      the pin says.
    OSError
      A download could not be made, or broke off.
    """
    with self._getLock():
      total = self.countPending(build, program, model)
      done = 0
      server = self.getProgram(build, program)
      if not os.path.isfile(server):
        archive = os.path.join(self.getRoot(), 'downloads', build[1])
        self.download(build, archive,
                      lambda count: progress(done + count, total))
        done += build[2]
        folder = os.path.join(self.getRoot(), 'llama', self._folder(build))
        if os.path.isdir(folder):
          shutil.rmtree(folder)
        self.unpack(archive, folder)
        os.remove(archive)
        if not os.path.isfile(server):
          raise ValueError('%s has no %s.' % (build[1], program))
      gguf = self.getModelPath(model)
      if not os.path.isfile(gguf):
        self.download(model, gguf,
                      lambda count: progress(done + count, total))
      return server, gguf

  def download(self, pin: Pin, path: str,
               progress: Callable[[int], None]) -> None:
    """
    Downloads a pinned file to a path, telling 'progress' the bytes so
    far after each piece.

    Raises
    ------

    ValueError
      The download is not the size or the SHA-256 of the pin.
    OSError
      The download could not be made, or broke off.
    """
    url, name, size, sha256 = pin
    os.makedirs(os.path.dirname(path), exist_ok=True)
    partial = path + '.partial'
    digest, count = hashlib.sha256(), 0
    try:
      with urllib.request.urlopen(url, timeout=self.TIMEOUT) as answer:
        with open(partial, 'wb') as target:
          while True:
            piece = answer.read(self.CHUNK)
            if not piece:
              break
            count += len(piece)
            if count > size:
              raise ValueError('The download of %s is larger than the %d '
                               'bytes of its pin.' % (name, size))
            target.write(piece)
            digest.update(piece)
            progress(count)
      if count != size:
        raise ValueError('The download of %s is %d bytes; its pin says '
                         '%d.' % (name, count, size))
      if digest.hexdigest() != sha256:
        raise ValueError('The download of %s has the SHA-256 %s; its pin '
                         'says %s.' % (name, digest.hexdigest(), sha256))
      os.replace(partial, path)
    finally:
      if os.path.exists(partial):
        os.remove(partial)

  def prune(self, build: Pin, models: Iterable[Pin]) -> None:
    """Deletes each server but that of a build, each model but those
    given, and whatever downloads broken off left."""
    with self._getLock():
      self._deleteAllBut('llama', {self._folder(build)})
      self._deleteAllBut('models', {self._name(one) for one in models})
      self._deleteAllBut('downloads', set())

  def deleteAll(self) -> int:
    """Deletes every server and model downloaded, not the log, and gives
    the bytes freed; the server must not be running."""
    with self._getLock():
      freed = self.countDownloaded()
      for name in ('llama', 'models', 'downloads'):
        folder = os.path.join(self.getRoot(), name)
        if os.path.isdir(folder):
          shutil.rmtree(folder)
      return freed

  def _deleteAllBut(self, name: str, kept: set) -> None:
    """Deletes what is in a folder of the downloads but the names
    kept."""
    folder = os.path.join(self.getRoot(), name)
    if not os.path.isdir(folder):
      return
    for entry in os.listdir(folder):
      if entry in kept:
        continue
      path = os.path.join(folder, entry)
      if os.path.isdir(path) and not os.path.islink(path):
        shutil.rmtree(path)
      else:
        os.remove(path)
