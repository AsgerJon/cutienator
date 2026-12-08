"""
The 'cutienator.QtNfc' package provides the cute classes of the part of
Qt named QtNfc, under the name PySide6 has for it.

  from cutienator.QtNfc import QNdefNfcSmartPosterRecordPrivate, QNdefRecordPrivate

A class is brought in the first time it is asked for, with the files it
needs and no others. So bringing in the package costs nothing, and a
program pays for the classes it uses.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

__all__ = (
    'QNdefRecord',
    'QNdefMessage',
    'QNdefNfcIconRecord',
    'QNdefNfcTextRecord',
    'QNdefFilter',
    'QNdefNfcUriRecord',
    'QNdefNfcSmartPosterRecord',
    'QNearFieldTarget',
    'QNearFieldManager',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_ndef_record import QNdefRecord
  from ._q_ndef_message import QNdefMessage
  from ._q_ndef_nfc_icon_record import QNdefNfcIconRecord
  from ._q_ndef_nfc_text_record import QNdefNfcTextRecord
  from ._q_ndef_filter import QNdefFilter
  from ._q_ndef_nfc_uri_record import QNdefNfcUriRecord
  from ._q_ndef_nfc_smart_poster_record import QNdefNfcSmartPosterRecord
  from ._q_near_field_target import QNearFieldTarget
  from ._q_near_field_manager import QNearFieldManager
else:
  #  Where each class is: the file that is brought in the first
  #  time the class is asked for.
  __class_files__ = {
      'QNdefRecord': '_q_ndef_record',
      'QNdefMessage': '_q_ndef_message',
      'QNdefNfcIconRecord': '_q_ndef_nfc_icon_record',
      'QNdefNfcTextRecord': '_q_ndef_nfc_text_record',
      'QNdefFilter': '_q_ndef_filter',
      'QNdefNfcUriRecord': '_q_ndef_nfc_uri_record',
      'QNdefNfcSmartPosterRecord': '_q_ndef_nfc_smart_poster_record',
      'QNearFieldTarget': '_q_near_field_target',
      'QNearFieldManager': '_q_near_field_manager',
  }
  #  The name each class of the part goes by where it is not the
  #  name of its class statement, by its file and its qualified
  #  name, as a 'WAIT' names it; see 'MetaCute.getLateName'.
  __late_names__ = {
      ('_q_ndef_filter', 'QNdefFilter.Record'): 'QNdefFilter.Record',
      ('_q_near_field_target',
       'QNearFieldTarget.RequestId'):
          'QNearFieldTarget.RequestId',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a class of this part the first time it is asked for,
    as by 'from cutienator.QtNfc import QNearFieldManager'. Python calls
    this for a name the package does not hold yet. The file of the
    class is brought in, which brings in the files that class needs
    and no others, and the class is kept here for the next time.

    Raises
    ------

    AttributeError
      The part has no class of that name.
    """
    try:
      fileName = __class_files__[name]
    except KeyError:
      infoSpec = """module '%s' has no attribute '%s'"""
      raise AttributeError(infoSpec % (__name__, name)) from None
    module = importlib.import_module('.%s' % fileName, __name__)
    value = getattr(module, name)
    globals()[name] = value
    return value


  def __dir__() -> List[str]:
    """Names every class of the part, brought in or not."""
    return [*__all__]
