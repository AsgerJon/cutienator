"""RemoteRun writes how a file of the project runs on another machine:
the project copied there by rsync, the file run there by ssh, the
machine an instance of Google Cloud started first where it is one."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import shlex
import shutil
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List, Optional

  from ._ide_settings import IdeSettings


class RemoteRun:
  """
  Run on a remote machine, as plain functions of the settings, see
  'IdeSettings', that give text or raise saying what is missing:

  'writeScript' gives a script of 'sh' that does it all, its steps told
  in the output, '[CutiePy] ...': with 'gcloudInstance', the instance is
  asked of 'gcloud' and started where it is stopped and 'gcloudStart'
  allows, its outside address the machine, 'remoteHost' the user there;
  without, 'remoteHost' is the address as ssh takes it. Then
  'remoteKeepAlive', where given, runs there once; the project is copied
  by rsync into 'remoteFolder', under its own name, what 'remoteExclude'
  names left out, and what is gone here deleted there; the file runs
  there by 'remotePython' as Run File runs it here, in the same folder
  of the copy, the folders of the copy on the path of imports. The
  script ends in ssh itself, so stopping the run stops ssh, and the
  program there with it: ssh asks for a terminal there, whose end hangs
  the program up. That terminal sends errors with the output, and its
  echo is turned off, so the lines typed are shown once.

  'remoteKeepAlive' runs again every minute while the program runs, as
  touching the file a dead hand watches. 'writeStop' gives the command
  that stops the instance after the run, with 'gcloudStop'.

  Only the project is copied: a folder of imports outside it, as the
  sources of another project, is not there; nor are the variables of
  the environment of the project.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def findTools(settings: IdeSettings) -> List[str]:
    """Gives the programs a run on a remote machine needs here."""
    tools = ['sh', 'ssh', 'rsync']
    if settings.get('gcloudInstance'):
      tools.append('gcloud')
    return tools

  @classmethod
  def checkTools(cls, settings: IdeSettings) -> None:
    """
    Raises where a program the run needs is not found here.

    Raises
    ------

    OSError
      A program is not on the path.
    """
    missing = [tool for tool in cls.findTools(settings)
               if shutil.which(tool) is None]
    if missing:
      raise OSError('A run on a remote machine needs %s here, and %s '
                    'not found on the path.' % (
                        ', '.join(cls.findTools(settings)),
                        ', '.join(missing) + (' is' if len(missing) == 1
                                              else ' are')))

  @staticmethod
  def findFolder(settings: IdeSettings, project: str) -> str:
    """
    Gives the folder there the project is copied into, under its own
    name: from home, or from the root where 'remoteFolder' begins with
    '/'.

    Raises
    ------

    ValueError
      'remoteFolder' is home itself or the root, which the copy would
      clear of what the project lacks.
    """
    base = settings.get('remoteFolder').strip()
    if base.startswith('~/'):
      base = base[2:]
    base = base.rstrip('/')
    if base in ('', '~', '.') and not settings.get(
        'remoteFolder').startswith('/'):
      raise ValueError('The folder there to copy the project into is not '
                       'set (Settings, Remote).')
    if not base and settings.get('remoteFolder').startswith('/'):
      raise ValueError("The folder there to copy the project into is the "
                       "root, '/'.")
    name = os.path.basename(os.path.normpath(project))
    return '%s/%s' % (base, name)

  @staticmethod
  def writePath(path: str) -> str:
    """Gives a path there as the shell there reads it: from home where
    it is not from the root."""
    if path.startswith('/'):
      return shlex.quote(path)
    return '"$HOME"/' + shlex.quote(path)

  @classmethod
  def mapPath(cls, local: str, project: str,
              folder: str) -> Optional[str]:
    """Gives where a path of the project lies in the copy there, as the
    shell there reads it, or None for a path outside the project."""
    relative = os.path.relpath(os.path.abspath(local),
                               os.path.abspath(project))
    if relative == os.pardir or relative.startswith(os.pardir + os.sep):
      return None
    if relative == os.curdir:
      return cls.writePath(folder)
    return cls.writePath('%s/%s' % (folder, relative.replace(os.sep, '/')))

  @classmethod
  def writeCommand(cls, settings: IdeSettings, project: str,
                   arguments: List[str], folder: str,
                   roots: List[str]) -> str:
    """
    Gives the command the shell there runs: into the folder of the copy
    the run is in, the folders of imports of the copy first on the path,
    the echo of the terminal off, the keeper of 'remoteKeepAlive' beside,
    and the program in its place.

    Raises
    ------

    ValueError
      The folder or a file of the run lies outside the project, or no
      Python there is set.
    """
    there = cls.findFolder(settings, project)
    place = cls.mapPath(folder, project, there)
    if place is None:
      raise ValueError('%s lies outside the project %s, and only the '
                       'project is copied.' % (folder, project))
    words = []
    for argument in arguments:
      if os.path.isabs(argument):
        mapped = cls.mapPath(argument, project, there)
        if mapped is None:
          raise ValueError('%s lies outside the project %s, and only the '
                           'project is copied.' % (argument, project))
        words.append(mapped)
      else:
        words.append(shlex.quote(argument))
    paths = []
    for root in roots:
      mapped = cls.mapPath(root, project, there)
      if mapped is not None and os.path.isdir(root) and (
          mapped not in paths):
        paths.append(mapped)
    python = settings.get('remotePython').strip()
    if not python:
      raise ValueError('No Python there is set (Settings, Remote).')
    if python.startswith('~/'):
      python = cls.writePath(python[2:])
    else:
      python = shlex.quote(python)
    lines = ['cd %s || exit 1' % place,
             'export %sPYTHONUNBUFFERED=1 PYTHONIOENCODING=utf-8' % (
                 'PYTHONPATH=%s"${PYTHONPATH:+:$PYTHONPATH}" ' % ':'.join(
                     paths) if paths else ''),
             'stty -echo -onlcr 2>/dev/null']
    keeper = settings.get('remoteKeepAlive').strip()
    if keeper:
      lines.append('( while kill -0 $$ 2>/dev/null; do %s; sleep 60; '
                   'done ) </dev/null >/dev/null 2>&1 &' % keeper)
    lines.append('exec %s' % ' '.join([python] + words))
    return '\n'.join(lines)

  @classmethod
  def findSsh(cls, settings: IdeSettings) -> List[str]:
    """
    Gives ssh with its options, those of the user first.

    Raises
    ------

    ValueError
      The options of the user do not split as a shell splits them.
    """
    return ['ssh', *shlex.split(settings.get('remoteSsh')),
            *cls.SSH_OPTIONS]

  @classmethod
  def describe(cls, settings: IdeSettings) -> str:
    """Names the machine of the runs, for the user."""
    instance = settings.get('gcloudInstance').strip()
    if instance:
      return 'the instance %s' % instance
    return settings.get('remoteHost').strip()

  @classmethod
  def _writeInstance(cls, settings: IdeSettings) -> List[str]:
    """Gives the lines of the script that start the instance where it
    is stopped, and find its address, as 'host'."""
    instance = settings.get('gcloudInstance').strip()
    zone = settings.get('gcloudZone').strip()
    named = shlex.quote(instance)
    asked = 'gcloud compute instances "$@" %s%s --quiet' % (
        named, ' --zone=%s' % shlex.quote(zone) if zone else '')
    if settings.get('gcloudStart'):
      start = ('say %s; gc start' % shlex.quote(
          'Starting the instance %s.' % instance))
    else:
      start = ('say %s"$state"%s; exit 1' % (
          shlex.quote('The instance %s is ' % instance), shlex.quote(
              ', and CutiePy is not to start it (Settings, Remote).')))
    tries, pause = cls.STATE_TRIES
    user = settings.get('remoteHost').strip()
    return [
        'gc() { %s; }' % asked,
        'tries=0',
        'while :; do',
        "  state=$(gc describe --format='get(status)')",
        '  case "$state" in',
        '    RUNNING) break ;;',
        '    TERMINATED|STOPPED) %s ;;' % start,
        '    SUSPENDED) say %s; exit 1 ;;' % shlex.quote(
            'The instance %s is suspended; CutiePy starts only a '
            'stopped one.' % instance),
        '  esac',
        '  tries=$((tries + 1))',
        '  if [ "$tries" -gt %d ]; then say %s"$state"; exit 1; fi' % (
            tries, shlex.quote('The instance %s is still ' % instance)),
        '  sleep %d' % pause,
        'done',
        "ip=$(gc describe --format="
        "'get(networkInterfaces[0].accessConfigs[0].natIP)')",
        'if [ -z "$ip" ]; then say %s; exit 1; fi' % shlex.quote(
            'The instance %s has no outside address.' % instance),
        'host=%s"$ip"' % (shlex.quote(user + '@') if user else ''),
    ]

  @classmethod
  def writeScript(cls, settings: IdeSettings, project: str,
                  arguments: List[str], folder: str, roots: List[str],
                  title: str) -> str:
    """
    Gives the script of 'sh' that runs a file on the remote machine,
    from the plan of Run File: the arguments of Python, the folder to
    run in, the folders of imports and a title. See the class.

    Raises
    ------

    ValueError
      The machine, the folder there or Python there is not set, or the
      run needs what lies outside the project.
    """
    instance = settings.get('gcloudInstance').strip()
    if not instance and not settings.get('remoteHost').strip():
      raise ValueError('No remote machine is set (Settings, Remote).')
    there = cls.findFolder(settings, project)
    command = cls.writeCommand(settings, project, arguments, folder, roots)
    ssh = cls.findSsh(settings)
    quoted = ' '.join(shlex.quote(word) for word in ssh)
    lines = ['set -e',
             'say() { printf \'[CutiePy] %s\\n\' "$*"; }',
             'remote() { %s "$@"; }' % quoted]
    if instance:
      lines += cls._writeInstance(settings)
      tries, pause = cls.SSH_TRIES
      lines += [
          'tries=0',
          'until remote "$host" true 2>/dev/null; do',
          '  tries=$((tries + 1))',
          '  if [ "$tries" -gt %d ]; then say %s"$host"; remote "$host" '
          'true; exit 1; fi' % (tries, shlex.quote(
              'No answer by ssh from ')),
          '  sleep %d' % pause,
          'done']
    else:
      lines.append('host=%s' % shlex.quote(
          settings.get('remoteHost').strip()))
    keeper = settings.get('remoteKeepAlive').strip()
    if keeper:
      lines.append('remote "$host" %s' % shlex.quote(keeper))
    excluded = ' '.join('--exclude=%s' % shlex.quote(pattern) for pattern in
                        shlex.split(settings.get('remoteExclude')))
    source = os.path.abspath(project).replace(os.sep, '/').rstrip('/')
    lines += [
        'say %s"$host":%s' % (shlex.quote('Copying the project to '),
                              shlex.quote(there)),
        'remote "$host" %s' % shlex.quote('mkdir -p %s' % cls.writePath(
            there)),
        'rsync -az --delete %s -e %s %s "$host":%s' % (
            excluded, shlex.quote(quoted), shlex.quote(source + '/'),
            shlex.quote(there + '/')),
        'say %s"$host"' % shlex.quote('Running %s on ' % title),
        'exec %s -tt "$host" %s' % (quoted, shlex.quote(command))]
    return '\n'.join(lines) + '\n'

  @staticmethod
  def writeStop(settings: IdeSettings) -> Optional[List[str]]:
    """Gives the command that stops the instance after a run, without
    waiting for it, or None where there is none to stop."""
    instance = settings.get('gcloudInstance').strip()
    if not instance or not settings.get('gcloudStop'):
      return None
    command = ['gcloud', 'compute', 'instances', 'stop', instance,
               '--async', '--quiet']
    zone = settings.get('gcloudZone').strip()
    if zone:
      command.append('--zone=%s' % zone)
    return command

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The options of ssh CutiePy gives, after those of the user, as ssh
  #  takes the first value of an option: no question asked, no word of
  #  its own, a connection that dies told within a minute.
  SSH_OPTIONS = ('-o', 'BatchMode=yes', '-o', 'ConnectTimeout=20',
                 '-o', 'ServerAliveInterval=15', '-o',
                 'ServerAliveCountMax=4', '-o', 'LogLevel=ERROR')
  #  How many times, and how many seconds apart, the state of the
  #  instance and then ssh are asked before CutiePy gives up.
  STATE_TRIES = (60, 5)
  SSH_TRIES = (40, 3)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables
