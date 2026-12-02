"""AiRuntime runs the server of the language model CutiePy asks for
code, so that no server of the user's own is needed."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import atexit
import ctypes
import os
import re
import secrets
import signal
import socket
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request
import weakref
from typing import TYPE_CHECKING

from ._managed_install import ManagedInstall
from ._managed_pins import ManagedPins
from ._server_guard import ServerGuard

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, List, Optional, Tuple

  State = Tuple[str, str]


class AiRuntime:
  """
  Runs llama.cpp's 'llama-server' with a model of Qwen2.5-Coder on
  this machine, as comp1337 does in its managed mode
  (github.com/AsgerJon/comp1337): the server and the model are
  downloaded once, when the user asks, as 'ManagedPins' pin them and
  'ManagedInstall' keeps them; nothing is downloaded before.

  The server is started on a free port of the loopback, and stopped by
  'stop', when CutiePy closes. It is locked away from other users and
  programs of the machine and from pages in a browser: each start has
  a new random key of 256 bits, given in the environment as
  'LLAMA_API_KEY', not on the command line every user can read, and
  asked of each question but those of '/health'; the slots, which show
  the prompts, the page of chat and questions from other origins are
  turned off; and the variables of the environment 'LLAMA_' are
  dropped, as the server takes its options from them.

  Polled, from the thread of the window: 'poll' gives what it does,
  ('missing', how much is to download), ('downloading', how far),
  ('starting', what loads), ('ready', ''), or ('failed', why). Once
  ready, 'getServer' and 'getApiKey' say where and how to ask, and the
  model is asked by the name 'getModel' gives. Downloads and the wait
  for the server to load run in threads of their own, which touch
  nothing of Qt.

  On the GPU, the server has the whole context of the model. Without
  one, when 'setChoice' says not to use it or the server finds none,
  it runs light, on the processor, so the machine stays the user's:
  half its processors, below the user's other programs, a context of
  'LIGHT_CONTEXT' tokens, and smaller batches; see 'writeCommand' and
  'isLight'. Before it is started to use a GPU, it is asked once which
  devices it has, 'findDevices'; with none, it runs light.

  A server that fails to start is not started again until the model or
  the use of the GPU is changed, or it is downloaded again, so it fails
  once and loudly, not at each poll; one that stops after it served is
  told once and started again.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def findEndWithParent() -> Optional[Callable[[], None]]:
    """Gives, on Linux, the function the server runs first, as
    'preexec_fn', by which the kernel stops it, as 'terminate' does, when
    CutiePy ends, a crash too; elsewhere None. Linux ties this to the
    thread that starts the server: the GUI thread here, see 'poll'."""
    if not sys.platform.startswith('linux'):
      return None
    prctl = ctypes.CDLL(None, use_errno=True).prctl
    parent, stopping = os.getpid(), int(signal.SIGTERM)

    def endWithParent() -> None:
      """Asks the kernel for SIGTERM when the parent ends; ends at once
      where the parent ended before that was asked."""
      prctl(1, stopping)  # PR_SET_PDEATHSIG
      if os.getppid() != parent:
        os._exit(1)

    return endWithParent

  @staticmethod
  def _stopAtExit(held: weakref.ref) -> None:
    """Stops the server of a runtime still there as Python ends."""
    runtime = held()
    if runtime is not None:
      runtime.stop()

  @staticmethod
  def findPort() -> int:
    """Gives a port of the loopback no program listens on."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as probe:
      probe.bind(('127.0.0.1', 0))
      return probe.getsockname()[1]

  @staticmethod
  def writeEnvironment(inherited: Dict[str, str], key: str
                       ) -> Dict[str, str]:
    """Gives the environment of the server: that inherited, without the
    variables 'LLAMA_', and its key."""
    made = {name: value for name, value in inherited.items()
            if not name.upper().startswith('LLAMA_')}
    made['LLAMA_API_KEY'] = key
    return made

  @staticmethod
  def findThreads() -> int:
    """Gives the threads the server runs light with: half the processors
    CutiePy may use, at least one."""
    if hasattr(os, 'sched_getaffinity'):
      count = len(os.sched_getaffinity(0))
    else:
      count = os.cpu_count() or 2
    return max(1, count // 2)

  @staticmethod
  def readDevices(listed: str) -> List[str]:
    """
    Gives the devices for the model 'llama-server --list-devices' lists,
    as 'Vulkan0: ...' or 'MTL0: Apple M1', none where it says
    '(none)'.

    Raises
    ------

    ValueError
      What it printed is not a list of devices.
    """
    lines = listed.strip().split('\n')
    if 'Available devices:' not in lines:
      raise ValueError("llama-server listed no devices: %r" % listed[-400:])
    found = [line.strip() for line in lines[
        lines.index('Available devices:') + 1:] if line.strip()]
    return [] if found == ['(none)'] else found

  @classmethod
  def writeCommand(cls, server: str, gguf: str, model: str, port: int,
                   light: bool) -> List[str]:
    """
    Gives the command that starts the server of a model on a port of
    the loopback, with one slot and the cache of the prompt kept for the
    next question:

    On the GPU, each layer there, with the context of the model,
    'ManagedPins.CONTEXTS'. Light, on the processor: no layer on a GPU,
    'LIGHT_CONTEXT', half the processors, 'findThreads', and smaller
    batches, so the machine stays free for the user's work.
    """
    command = [server, '-m', gguf, '--alias', model,
               '--host', '127.0.0.1', '--port', str(port), '-np', '1']
    if light:
      threads = str(cls.findThreads())
      command += ['-c', str(cls.LIGHT_CONTEXT), '-ngl', '0',
                  '-t', threads, '-tb', threads, '-b', '512', '-ub', '512']
    else:
      command += ['-c', str(ManagedPins.CONTEXTS[model]), '-ngl', '999',
                  '-b', '1024', '-ub', '1024']
    return command + ['--cache-reuse', '256', '--no-slots', '--no-webui',
                      '--cors-origins', 'localhost']

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The program of the guard that stops the server when CutiePy ends.
  #  The seconds between two leaves to run on given to the guard, and
  #  the seconds of silence after which it stops the server.
  BEAT = 2.0
  SILENCE = 15.0
  GUARD_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            '_server_guard.py')
  #  Tokens of the context kept for the code at the cursor and the
  #  answer; the rest is for the library of what the user kept.
  RESERVE = 4096
  #  Tokens of the context when it runs light, on the processor: room
  #  for 12,000 letters of the library, read in seconds there.
  LIGHT_CONTEXT = 8192
  #  How much lower than the user's programs the server runs, on Linux
  #  and macOS; on Windows, below normal.
  NICE = 10
  #  Seconds the server may take to load its model.
  STARTUP = 180.0
  #  Seconds between the questions whether it is loaded.
  PROBE = 0.25
  #  Letters of the end of the log told when the server failed.
  TAIL = 400

  #  Fallback Variables

  #  Private Variables
  __runtime_install__ = None
  #  The name of the log of the server: the completion's, or another
  #  for a second server, as the chat's.
  __runtime_log__ = 'llama-server.log'
  __runtime_at_exit__ = False
  __runtime_guard__ = None
  __runtime_build__ = ''
  __runtime_model__ = 'qwen2.5-coder-1.5b'
  __runtime_gpu__ = True
  #  The devices the server of this machine has, once asked; see
  #  'findDevices'.
  __runtime_devices__ = None
  __runtime_lock__ = None
  __runtime_process__ = None
  __runtime_key__ = ''
  __runtime_port__ = 0
  __runtime_ready__ = False
  __runtime_count__ = 0
  __runtime_failure__ = None
  __download_thread__ = None
  __download_done__ = 0
  __download_total__ = 0
  __download_stop__ = False

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getInstall(self) -> ManagedInstall:
    """Gives what keeps the downloads, made at first use."""
    if self.__runtime_install__ is None:
      self.__runtime_install__ = ManagedInstall()
    return self.__runtime_install__

  def _getLogPath(self) -> str:
    """Gives the file the server writes what it does to."""
    return self.getInstall().getLogPath(self.__runtime_log__)

  def getModel(self) -> str:
    """Gives the name of the model chosen, as 'qwen2.5-coder-1.5b'."""
    return self.__runtime_model__

  def countHistoryRoom(self) -> int:
    """Gives the tokens of the library of what the user kept the context
    of the server has room for: its tokens but 'RESERVE'."""
    context = (self.LIGHT_CONTEXT if self.isLight()
               else ManagedPins.CONTEXTS[self.__runtime_model__])
    return context - self.RESERVE

  def isLight(self) -> bool:
    """Tells whether the model runs light, on the processor: when the
    GPU is not to be used, or the server has none, as 'findDevices'
    found; until it is asked, as when the GPU is to be used."""
    devices = self.__runtime_devices__
    return not self.__runtime_gpu__ or devices == []

  def findDevices(self, server: str) -> List[str]:
    """
    Gives the devices the server has for the model, as
    'llama-server --list-devices' lists them, asked once: a GPU, where
    there is one, none on the processor alone.

    Raises
    ------

    ValueError
      The server could not tell.
    """
    if self.__runtime_devices__ is None:
      try:
        done = subprocess.run(
            [server, '--list-devices'], stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=30,
            env=self.writeEnvironment(dict(os.environ), ''),
            creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
      except (OSError, subprocess.TimeoutExpired) as refusal:
        raise ValueError('llama-server could not list its devices: %s' % (
            refusal,))
      listed = done.stdout.decode('utf-8', 'replace')
      if done.returncode:
        raise ValueError('llama-server could not list its devices, code '
                         '%d: %s' % (done.returncode, listed[-400:]))
      self.__runtime_devices__ = self.readDevices(listed)
    return list(self.__runtime_devices__)

  def usesGpu(self) -> bool:
    """Tells whether the model runs on the GPU, where there is one."""
    return self.__runtime_gpu__

  def getServer(self) -> str:
    """Gives the address of the API of the server running, '' while none
    is ready."""
    if not self.__runtime_ready__:
      return ''
    return 'http://127.0.0.1:%d/v1' % self.__runtime_port__

  def getApiKey(self) -> str:
    """Gives the key the server asks of each question, '' while none is
    ready."""
    return self.__runtime_key__ if self.__runtime_ready__ else ''

  def isRunning(self) -> bool:
    """Tells whether a server was started and has not stopped."""
    process = self.__runtime_process__
    return process is not None and process.poll() is None

  def isDownloading(self) -> bool:
    """Tells whether a download runs."""
    thread = self.__download_thread__
    return thread is not None and thread.is_alive()

  def countPending(self, model: str = '') -> int:
    """Gives the bytes still to download for a model, by default the one
    chosen."""
    build, program = self._findBuild()
    return self.getInstall().countPending(build, program,
                                          self._findPin(model))

  def getDownloadShare(self) -> Tuple[int, int]:
    """Gives the bytes downloaded so far and the bytes of the whole
    download running; (0, 0) when none runs."""
    if not self.isDownloading():
      return 0, 0
    return self.__download_done__, self.__download_total__

  def countDownloaded(self) -> int:
    """Gives the bytes the servers and models downloaded take."""
    return self.getInstall().countDownloaded()

  def _getLock(self) -> threading.Lock:
    """Gives the lock of what the threads tell."""
    if self.__runtime_lock__ is None:
      self.__runtime_lock__ = threading.Lock()
    return self.__runtime_lock__

  def _findBuild(self) -> Tuple[Any, str]:
    """Gives the pin of the server for this machine and the path of its
    program."""
    return ManagedPins.findBuild(self.__runtime_build__)

  def _findPin(self, model: str = '') -> Any:
    """Gives the pin of a model, by default the one chosen."""
    return ManagedPins.findModel(model or self.__runtime_model__)[1]

  def _readTail(self) -> str:
    """Gives the end of the log of the server, on one line."""
    try:
      with open(self._getLogPath(), 'rb') as log:
        text = log.read().decode('utf-8', 'replace')
    except OSError:
      return '(no log yet)'
    return re.sub(r'\s+', ' ', text).strip()[-self.TAIL:]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setChoice(self, model: str, gpu: bool) -> None:
    """
    Sets the model to run and whether it runs on the GPU; a change stops
    the server, which starts again with the next 'poll', and forgets a
    failure.

    Raises
    ------

    ValueError
      There is no model of the name.
    """
    ManagedPins.findModel(model)
    if (model, bool(gpu)) == (self.__runtime_model__, self.__runtime_gpu__):
      return
    self.stop()
    self.__runtime_model__, self.__runtime_gpu__ = model, bool(gpu)
    self.__runtime_failure__ = None

  def setInstall(self, install: ManagedInstall) -> None:
    """Sets what keeps the downloads, shared by a second server with
    the first, so they share one lock."""
    self.__runtime_install__ = install

  def setLogName(self, name: str) -> None:
    """Sets the name of the log of the server, for a second server."""
    self.__runtime_log__ = name

  def setBuild(self, name: str) -> None:
    """Sets the build of the server, by its name in 'ManagedPins.BUILDS',
    '' for that of this machine."""
    self.__runtime_build__ = name

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def poll(self) -> State:
    """Gives what the server does, starting it when it is downloaded
    and does not run; see the class."""
    try:
      build, program = self._findBuild()
    except ValueError as refusal:
      return 'failed', str(refusal)
    install, pin = self.getInstall(), self._findPin()
    if self.isDownloading():
      done, total = self.__download_done__, self.__download_total__
      percent = 100 * done // total if total else 0
      return 'downloading', '%d%% of %d MB' % (percent,
                                               -(-total // 1000000))
    found = install.findInstalled(build, program, pin)
    failure = self.__runtime_failure__
    key = (found, self.__runtime_gpu__)
    if failure is not None and failure[0] in (None, key):
      return 'failed', failure[1]
    if found is None:
      pending = install.countPending(build, program, pin)
      return 'missing', '%d MB to download from github.com and ' \
                        'huggingface.co' % -(-pending // 1000000)
    process = self.__runtime_process__
    if process is not None and process.poll() is not None:
      served = self.__runtime_ready__
      self._forget()
      why = 'llama-server stopped with code %d' % process.returncode
      if served:
        return 'failed', '%s; it starts again. Log %s: %s' % (
            why, self._getLogPath(), self._readTail())
      self.__runtime_failure__ = (key, '%s while it loaded. Log %s: %s' % (
          why, self._getLogPath(), self._readTail()))
      return 'failed', self.__runtime_failure__[1]
    if process is None:
      if self.__runtime_gpu__:
        try:
          self.findDevices(found[0])
        except ValueError as refusal:
          self.__runtime_failure__ = (key, str(refusal))
          return 'failed', str(refusal)
      self._start(found, key)
    with self._getLock():
      failure = self.__runtime_failure__
    if failure is not None:
      return 'failed', failure[1]
    if not self.__runtime_ready__:
      return 'starting', 'Loading %s on port %d%s' % (
          self.__runtime_model__, self.__runtime_port__,
          ', light, on the processor' if self.isLight() else '')
    return 'ready', ''

  def download(self, model: str = '') -> None:
    """
    Downloads what a model needs, by default the one chosen, in a
    thread of its own; once done, the servers and models no pin of now
    uses are deleted, those of the other models kept, and a failure is
    forgotten.

    Raises
    ------

    RuntimeError
      A download runs already.
    ValueError
      There is no build of the server for this machine, or no model of
      the name.
    """
    if self.isDownloading():
      raise RuntimeError('A download of the language model runs already.')
    build, program = self._findBuild()
    pin = self._findPin(model)
    models = [self._findPin(name) for name in ManagedPins.findAllModels()]
    self.__runtime_failure__ = None
    self.__download_done__ = 0
    self.__download_total__ = self.getInstall().countPending(
        build, program, pin)
    self.__download_stop__ = False
    thread = threading.Thread(target=self._download,
                              args=(build, program, pin, models),
                              name='CutiePy download', daemon=True)
    self.__download_thread__ = thread
    thread.start()

  def cancelDownload(self) -> None:
    """Stops the download running, if any, and waits for it to end."""
    thread = self.__download_thread__
    if thread is None:
      return
    self.__download_stop__ = True
    thread.join()
    self.__download_thread__ = None

  def deleteDownloads(self) -> int:
    """Stops the server and any download, deletes all downloaded, and
    gives the bytes freed; the next 'poll' asks for the download
    again."""
    self.cancelDownload()
    self.stop()
    self.__runtime_failure__ = None
    return self.getInstall().deleteAll()

  def stop(self) -> None:
    """Stops the server, if it runs: asked first, killed after 5
    seconds."""
    process = self.__runtime_process__
    self._forget()
    if process is None or process.poll() is not None:
      return
    process.terminate()
    try:
      process.wait(5)
    except subprocess.TimeoutExpired:
      process.kill()
      process.wait()

  def _beat(self, guard: subprocess.Popen) -> None:
    """Gives the guard of a server leave to run on every 'BEAT'
    seconds, while that guard is the runtime's. A guard gone, killed or
    having stopped the server, leaves the server unwatched: it is
    stopped here, and the next 'poll' starts it again with a guard."""
    while True:
      time.sleep(self.BEAT)
      with self._getLock():
        if self.__runtime_guard__ is not guard:
          return
        try:
          guard.stdin.write(ServerGuard.BEAT + b'\n')
          guard.stdin.flush()
          continue
        except (OSError, ValueError):
          pass
      self.stop()
      return

  def _forget(self) -> None:
    """Forgets the server started; a thread waiting for it to load
    lets go."""
    with self._getLock():
      self.__runtime_count__ += 1
      self.__runtime_process__ = None
      self.__runtime_ready__ = False
      guard, self.__runtime_guard__ = self.__runtime_guard__, None
    if guard is not None:
      #  The server is stopped here, or stopped by itself: the guard
      #  ends without touching its number.
      try:
        guard.stdin.write(ServerGuard.DONE + b'\n')
        guard.stdin.close()
      except OSError:
        pass  # The guard is gone already.
      guard.wait()
      self.__runtime_key__ = ''

  def _start(self, found: Tuple[str, str], key: Any) -> None:
    """Starts the server of a model and a thread that waits for it to
    load."""
    server, gguf = found
    port, apiKey = self.findPort(), secrets.token_hex(32)
    log = self._getLogPath()
    os.makedirs(os.path.dirname(log), exist_ok=True)
    command = self.writeCommand(server, gguf, self.__runtime_model__, port,
                                self.isLight())
    #  Below the user's own programs, on every system.
    flags = (getattr(subprocess, 'CREATE_NO_WINDOW', 0)
             | getattr(subprocess, 'BELOW_NORMAL_PRIORITY_CLASS', 0))
    with open(log, 'wb') as output:
      process = subprocess.Popen(
          command, stdin=subprocess.DEVNULL, stdout=output,
          stderr=subprocess.STDOUT,
          env=self.writeEnvironment(dict(os.environ), apiKey),
          creationflags=flags, preexec_fn=self.findEndWithParent())
    #  The guard stops it when CutiePy ends, however it ends.
    guard = subprocess.Popen(
        [sys.executable, '-I', self.GUARD_PATH, str(process.pid),
         str(self.SILENCE)],
        stdin=subprocess.PIPE, stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
    #  Python ending without the window closed stops it too.
    if not self.__runtime_at_exit__:
      atexit.register(self._stopAtExit, weakref.ref(self))
      self.__runtime_at_exit__ = True
    if hasattr(os, 'setpriority'):
      try:
        os.setpriority(os.PRIO_PROCESS, process.pid, self.NICE)
      except ProcessLookupError:
        pass  # It stopped at once; the next 'poll' tells why.
    with self._getLock():
      self.__runtime_count__ += 1
      count = self.__runtime_count__
      self.__runtime_process__ = process
      self.__runtime_guard__ = guard
      self.__runtime_port__, self.__runtime_key__ = port, apiKey
      self.__runtime_ready__ = False
    threading.Thread(target=self._beat, args=(guard,),
                     name='CutiePy server leave', daemon=True).start()
    threading.Thread(target=self._await, args=(process, port, count, key),
                     name='CutiePy llama-server', daemon=True).start()

  def _await(self, process: Any, port: int, count: int, key: Any) -> None:
    """Asks the server whether it is loaded until it is, it stops, or
    'STARTUP' seconds pass, in a thread of its own; tells nothing when
    the server was forgotten meanwhile."""
    deadline = time.monotonic() + self.STARTUP
    url = 'http://127.0.0.1:%d/health' % port
    while process.poll() is None:
      if count != self.__runtime_count__:
        return
      try:
        with urllib.request.urlopen(url, timeout=2) as answer:
          loaded = answer.status == 200
      except (urllib.error.URLError, OSError):
        loaded = False
      if loaded:
        with self._getLock():
          if count == self.__runtime_count__:
            self.__runtime_ready__ = True
        return
      if time.monotonic() >= deadline:
        with self._getLock():
          if count != self.__runtime_count__:
            return
          self.__runtime_failure__ = (key, 'llama-server did not load '
                                      'in %d seconds. Log %s: %s' % (
              self.STARTUP, self._getLogPath(),
              self._readTail()))
        self.stop()
        return
      time.sleep(self.PROBE)

  def _download(self, build: Any, program: str, pin: Any,
                models: List[Any]) -> None:
    """Downloads in a thread of its own; a failure is kept for 'poll'
    to tell."""
    install = self.getInstall()

    def progress(done: int, total: int) -> None:
      """Keeps how far it is, and stops when asked to."""
      if self.__download_stop__:
        raise InterruptedError('The download was stopped.')
      self.__download_done__, self.__download_total__ = done, total

    try:
      install.install(build, program, pin, progress)
      install.prune(build, models)
    except InterruptedError:
      return
    except (OSError, ValueError) as refusal:
      self.__runtime_failure__ = (None, 'The download failed: %s' % (
          refusal,))
