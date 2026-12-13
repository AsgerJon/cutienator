"""
The 'cutienator.QtMqtt' package provides the cute classes of the part of
Qt named QtMqtt, under the name PySide6 has for it.

  from cutienator.QtMqtt import QMqttMessageStatusProperties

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
    'QMqttMessageStatusProperties',
    'QMqttUserProperties',
    'QMqttSubscriptionProperties',
    'QMqttUnsubscriptionProperties',
    'QMqttAuthenticationProperties',
    'QMqttConnectionProperties',
    'QMqttLastWillProperties',
    'QMqttPublishProperties',
    'QMqttStringPair',
    'QMqttServerConnectionProperties',
    'QMqttTopicName',
    'QMqttMessage',
    'QMqttTopicFilter',
    'QMqttClient',
    'QMqttSubscription',
    'QMqtt',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_mqtt_message_status_properties import QMqttMessageStatusProperties
  from ._q_mqtt_user_properties import QMqttUserProperties
  from ._q_mqtt_subscription_properties import QMqttSubscriptionProperties
  from ._q_mqtt_unsubscription_properties import (
      QMqttUnsubscriptionProperties)
  from ._q_mqtt_authentication_properties import (
      QMqttAuthenticationProperties)
  from ._q_mqtt_connection_properties import QMqttConnectionProperties
  from ._q_mqtt_last_will_properties import QMqttLastWillProperties
  from ._q_mqtt_publish_properties import QMqttPublishProperties
  from ._q_mqtt_string_pair import QMqttStringPair
  from ._q_mqtt_server_connection_properties import (
      QMqttServerConnectionProperties)
  from ._q_mqtt_topic_name import QMqttTopicName
  from ._q_mqtt_message import QMqttMessage
  from ._q_mqtt_topic_filter import QMqttTopicFilter
  from ._q_mqtt_client import QMqttClient
  from ._q_mqtt_subscription import QMqttSubscription
  from . import QMqtt
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = ''
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {
      'QMqttMessageStatusProperties': '_q_mqtt_message_status_properties',
      'QMqttUserProperties': '_q_mqtt_user_properties',
      'QMqttSubscriptionProperties': '_q_mqtt_subscription_properties',
      'QMqttUnsubscriptionProperties': '_q_mqtt_unsubscription_properties',
      'QMqttAuthenticationProperties': '_q_mqtt_authentication_properties',
      'QMqttConnectionProperties': '_q_mqtt_connection_properties',
      'QMqttLastWillProperties': '_q_mqtt_last_will_properties',
      'QMqttPublishProperties': '_q_mqtt_publish_properties',
      'QMqttStringPair': '_q_mqtt_string_pair',
      'QMqttServerConnectionProperties':
          '_q_mqtt_server_connection_properties',
      'QMqttTopicName': '_q_mqtt_topic_name',
      'QMqttMessage': '_q_mqtt_message',
      'QMqttTopicFilter': '_q_mqtt_topic_filter',
      'QMqttClient': '_q_mqtt_client',
      'QMqttSubscription': '_q_mqtt_subscription',
  }
  #  Where each enumerating class is, the same way, and each name Qt has for
  #  the combinations of one.
  __enumerating_files__ = {}
  #  The enumerating class of each member that C++ has as a name of this
  #  package itself, as 'Qt::AlignLeft' is the 'AlignLeft' of
  #  'Qt::AlignmentFlag'.
  __member_classes__ = {}
  #  The namespaces right inside this package, each a package of its own.
  __space_packages__ = (
      'QMqtt',
  )
  #  The same namespace in the other parts of Qt that write in it: a name
  #  this package does not hold is asked of theirs.
  __also_in__ = ()
  #  The name each class of the package goes by where it is not the name of
  #  its class statement, by its file and its qualified name, as a 'WAIT'
  #  names it; see 'MetaCute.getLateName'.
  __late_names__ = {}


  def __getattr__(name: str) -> Any:
    """
    Brings in a name of this package the first time it is asked for, as by
    'from cutienator.QtMqtt import QMqttMessageStatusProperties'. Python
    calls this for a name the package does not hold yet. A class is brought
    in with its file, which brings in the files that class needs and no
    others. A namespace is a package of its own. A member of an enumerating
    class is taken from that class: C++ has it as a name of the package
    itself. What this gives is kept here for the next time.

    Raises
    ------

    AttributeError
      The package has nothing of that name.
    """
    if name in __space_packages__:
      value = importlib.import_module('.%s' % name, __name__)
    elif name in __class_files__:
      fileName = __class_files__[name]
      module = importlib.import_module('.%s' % fileName, __name__)
      value = getattr(module, name)
    elif name in __enumerating_files__:
      fileName = __enumerating_files__[name]
      module = importlib.import_module('.%s' % fileName, __name__)
      value = getattr(module, name)
    elif name in __member_classes__:
      value = getattr(__getattr__(__member_classes__[name]), name)
    else:
      #  The same namespace in another part may hold it.
      for other in __also_in__:
        space = importlib.import_module(other, __name__)
        if name in space.__dir__():
          value = getattr(space, name)
          break
      else:
        infoSpec = """module '%s' has no attribute '%s'"""
        raise AttributeError(infoSpec % (__name__, name)) from None
    globals()[name] = value
    return value


  def __dir__() -> List[str]:
    """Names everything of the package, brought in or not."""
    return [*__all__]
