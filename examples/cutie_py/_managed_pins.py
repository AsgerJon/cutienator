"""ManagedPins name the files of llama.cpp's server and the models Cute
IDE downloads to run a language model of its own."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import platform
import sys
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict, Tuple

  Pin = Tuple[str, str, int, str]


class ManagedPins:
  """
  The pins of the files CutiePy downloads when it runs the language
  model itself, the same as comp1337 pins
  (github.com/AsgerJon/comp1337): each is a 'Pin', its address, the
  name of the file, its size in bytes and its SHA-256, and a download
  that is not exactly that is refused.

  The server: one build of llama.cpp's 'llama-server', release
  'RELEASE', for each system and processor it has a build for, as
  'findBuild' gives it, with the path of the program inside the
  archive. The Vulkan builds of Linux and Windows fall back to the
  processor when no Vulkan device is present; those of macOS use Metal.

  The models: 'MODELS', base models of Qwen2.5-Coder, which fill in the
  middle, for the completion, and 'CHAT_MODELS', its instruct models,
  which answer in a conversation, for the panel AI Chat, by their name,
  each with its label, its repository on huggingface.co, the commit
  pinned, its file, size and SHA-256; and 'CONTEXTS', the tokens of
  context each is run with. All are Apache 2.0; 3B is left out for its
  license, for research only. Most are ggml-org's, llama.cpp's own;
  ggml-org has no 7B at Q4_K_M, so the base one is QuantFactory's and
  the instruct one Qwen's own, the SHA-256 holding each to the file
  pinned.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def findPlatform(system: str, machine: str) -> str:
    """
    Gives the name of the build for a system, as 'sys.platform' names
    it, and a processor, as 'platform.machine' does.

    Raises
    ------

    ValueError
      llama.cpp has no build pinned for the system and processor.
    """
    arch = machine.lower()
    if arch in ('aarch64', 'arm64'):
      arm = True
    elif arch in ('amd64', 'x86_64'):
      arm = False
    else:
      arm = None
    if arm is not None:
      if system.startswith('linux'):
        return 'linux-arm64' if arm else 'linux-x64'
      if system == 'darwin':
        return 'macos-arm64' if arm else 'macos-x64'
      if system in ('win32', 'cygwin'):
        return 'windows-arm64' if arm else 'windows-x64'
    raise ValueError(
        'CutiePy has no llama-server for %s on %s; run a server of '
        'your own and choose it in the settings, Ctrl+Alt+S.' % (
            system, machine))

  @classmethod
  def findBuild(cls, name: str = '') -> Tuple[Pin, str]:
    """
    Gives the pin of the archive of the server for a build, by default
    this machine's, and the path of the program inside it.

    Raises
    ------

    ValueError
      There is no build of the name, or none for this machine.
    """
    if not name:
      name = cls.findPlatform(sys.platform, platform.machine())
    if name not in cls.BUILDS:
      raise ValueError("There is no build '%s'; there are %s." % (
          name, ', '.join(sorted(cls.BUILDS))))
    variant, size, sha256 = cls.BUILDS[name]
    windows = name.startswith('windows')
    file = 'llama-%s-bin-%s.%s' % (cls.RELEASE, variant,
                                   'zip' if windows else 'tar.gz')
    program = ('llama-server.exe' if windows
               else 'llama-%s/llama-server' % cls.RELEASE)
    url = ('https://github.com/ggml-org/llama.cpp/releases/download/%s/%s'
           % (cls.RELEASE, file))
    return (url, file, size, sha256), program

  @classmethod
  def findAllModels(cls) -> Dict[str, Tuple[str, str, str, str, int, str]]:
    """Gives the models of the completion and of the chat, by name."""
    models = dict(cls.MODELS)
    models.update(cls.CHAT_MODELS)
    return models

  @classmethod
  def findModel(cls, name: str) -> Tuple[str, Pin]:
    """
    Gives the label and the pin of a model by its name.

    Raises
    ------

    ValueError
      There is no model of the name.
    """
    models = cls.findAllModels()
    if name not in models:
      raise ValueError("There is no model '%s' to download; there are "
                       "%s." % (name, ', '.join(models)))
    label, repository, revision, file, size, sha256 = models[name]
    url = 'https://huggingface.co/%s/resolve/%s/%s' % (
        repository, revision, file)
    return label, (url, file, size, sha256)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  RELEASE = 'b12370'
  BUILDS = {
      'linux-x64': (
          'ubuntu-vulkan-x64', 36185398,
          'f30b2f53d7bf21a1ed9bdd92c085b1108223110981a5cc89f46f09e8ad94dea6',
      ),
      'linux-arm64': (
          'ubuntu-vulkan-arm64', 29459747,
          'c5d2ee0705c43a387295444afcc166e50974ae746588f7fdbe4639198b400de3',
      ),
      'macos-arm64': (
          'macos-arm64', 16914515,
          '340369c8495e37342807198a4c6895b3253fea35c52a886ce313eb5b90d72edb',
      ),
      'macos-x64': (
          'macos-x64', 12664824,
          '5eacc27b7903ee962199f4f8b0140e97583a30b411c8feebeb7c4791789240c8',
      ),
      'windows-x64': (
          'win-vulkan-x64', 38113214,
          '74e67e5832f4c1e1a0af6a699c1f87ce1079d27e10a49896a617a061b4fb62c1',
      ),
      'windows-arm64': (
          'win-vulkan-arm64', 26041196,
          'df28c56e1cd67dd8d8d3d8e8ff176b873049b08e54bf96d7fa00bf5dfbf76a4a',
      ),
  }  # type: Dict[str, Tuple[str, int, str]]
  MODELS = {
      'qwen2.5-coder-0.5b': (
          'Qwen2.5-Coder 0.5B, 0.5 GB, recommended without a GPU',
          'ggml-org/Qwen2.5-Coder-0.5B-Q8_0-GGUF',
          '5788aee90e725673490be18f553d234feaa8303d',
          'qwen2.5-coder-0.5b-q8_0.gguf', 531068128,
          'd0f8cd6c49bab52a0abdbe47948518b1f4d9b1a8a2a6825099cea31cea10ac56',
      ),
      'qwen2.5-coder-1.5b': (
          'Qwen2.5-Coder 1.5B, 1.6 GB, for a GPU of 3 GB',
          'ggml-org/Qwen2.5-Coder-1.5B-Q8_0-GGUF',
          '8be1b8a895a84beea772817caaa71eba6b6e0d07',
          'qwen2.5-coder-1.5b-q8_0.gguf', 1646573056,
          '29871c94d15727a6e243f79a37113d4ae625a6215b5e800bf41a23af2da32832',
      ),
      'qwen2.5-coder-7b-q4': (
          'Qwen2.5-Coder 7B Q4_K_M, 4.7 GB, for a GPU of 6 GB',
          'QuantFactory/Qwen2.5-Coder-7B-GGUF',
          '16ba6b11abac189c8f28fa0ddfa5619c4243a0db',
          'Qwen2.5-Coder-7B.Q4_K_M.gguf', 4683073824,
          '06464f568e707c24e1decee3827a0fae01071734f054892a1f3ec071099f1794',
      ),
      'qwen2.5-coder-7b': (
          'Qwen2.5-Coder 7B, 8.1 GB, for a GPU of 10 GB',
          'ggml-org/Qwen2.5-Coder-7B-Q8_0-GGUF',
          'bca77e0a8c88fc224882bcc404170c3ef17efacc',
          'qwen2.5-coder-7b-q8_0.gguf', 8098525600,
          '0ef48dc94a3c551a6736ac2601de38413dc9aa9318534b16e8baee08290a4aaf',
      ),
  }  # type: Dict[str, Tuple[str, str, str, str, int, str]]
  CHAT_MODELS = {
      'qwen2.5-coder-1.5b-instruct': (
          'Qwen2.5-Coder 1.5B Instruct, 1.6 GB, for a GPU of 3 GB',
          'ggml-org/Qwen2.5-Coder-1.5B-Instruct-Q8_0-GGUF',
          '9a02a57656dad824ae12a0a2d625d85e9646cc84',
          'qwen2.5-coder-1.5b-instruct-q8_0.gguf', 1646573120,
          'f68863a5458c74a0d09ba3fef7c67fffcdc8b08d0acc65b06bcf2c9b61826979',
      ),
      'qwen2.5-coder-7b-instruct': (
          'Qwen2.5-Coder 7B Instruct Q4_K_M, 4.7 GB, for a GPU of 6 GB',
          'Qwen/Qwen2.5-Coder-7B-Instruct-GGUF',
          '13fb94bfda8c8cf22497dc57b78f391a9acb426a',
          'qwen2.5-coder-7b-instruct-q4_k_m.gguf', 4683073536,
          '509287f78cb4d4cf6b3843734733b914b2c158e43e22a7f4bf5e963800894d3c',
      ),
  }  # type: Dict[str, Tuple[str, str, str, str, int, str]]
  #  The model recommended without a GPU: on 8 processors of gcloud,
  #  light, it answered a key in 1.07 s, 1.5B in 2.33 s (2026-11-30).
  CPU_MODEL = 'qwen2.5-coder-0.5b'
  #  The tokens of context the server gives each model: their whole
  #  32k, but 16k for 7B, whose cache would not fit beside it in the
  #  memory of common GPUs.
  CONTEXTS = {
      'qwen2.5-coder-0.5b': 32768,
      'qwen2.5-coder-1.5b': 32768,
      'qwen2.5-coder-7b-q4': 16384,
      'qwen2.5-coder-7b': 16384,
      'qwen2.5-coder-1.5b-instruct': 32768,
      'qwen2.5-coder-7b-instruct': 16384,
  }  # type: Dict[str, int]

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables
