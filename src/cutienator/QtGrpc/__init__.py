"""
The 'cutienator.QtGrpc' package provides the cute classes of the part of
Qt named QtGrpc, under the name PySide6 has for it.

  from cutienator.QtGrpc import QGrpcInterceptorChain, QGrpcCallOptions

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
    'QGrpcInterceptorChain',
    'QGrpcCallOptions',
    'QGrpcStatus',
    'QGrpcSerializationFormat',
    'QGrpcChannelOptions',
    'QAbstractGrpcChannel',
    'QGrpcOperation',
    'QGrpcOperationContext',
    'QGrpcBidiStream',
    'QGrpcCallReply',
    'QGrpcClientBase',
    'QGrpcClientStream',
    'QGrpcHttp2Channel',
    'QGrpcInterceptionContext',
    'QGrpcServerStream',
    'QGrpcCancelInterceptor',
    'QGrpcFinishedInterceptor',
    'QGrpcInitialMetadataInterceptor',
    'QGrpcMessageReceivedInterceptor',
    'QGrpcStartInterceptor',
    'QGrpcTrailingMetadataInterceptor',
    'QGrpcWriteMessageInterceptor',
    'QGrpcWritesDoneInterceptor',
    'MultiValue_t',
    'RpcDescriptor',
    'CompressionAlgorithm',
    'CompressionAlgorithms',
    'InterceptorCapability',
    'InterceptorCapabilities',
    'RpcType',
    'SerializationFormat',
    'StatusCode',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_grpc_interceptor_chain import QGrpcInterceptorChain
  from ._q_grpc_call_options import QGrpcCallOptions
  from ._q_grpc_status import QGrpcStatus
  from ._q_grpc_serialization_format import QGrpcSerializationFormat
  from ._q_grpc_channel_options import QGrpcChannelOptions
  from ._q_abstract_grpc_channel import QAbstractGrpcChannel
  from ._q_grpc_operation import QGrpcOperation
  from ._q_grpc_operation_context import QGrpcOperationContext
  from ._q_grpc_bidi_stream import QGrpcBidiStream
  from ._q_grpc_call_reply import QGrpcCallReply
  from ._q_grpc_client_base import QGrpcClientBase
  from ._q_grpc_client_stream import QGrpcClientStream
  from ._q_grpc_http2_channel import QGrpcHttp2Channel
  from ._q_grpc_interception_context import QGrpcInterceptionContext
  from ._q_grpc_server_stream import QGrpcServerStream
  from ._q_grpc_cancel_interceptor import QGrpcCancelInterceptor
  from ._q_grpc_finished_interceptor import QGrpcFinishedInterceptor
  from ._q_grpc_initial_metadata_interceptor import (
      QGrpcInitialMetadataInterceptor)
  from ._q_grpc_message_received_interceptor import (
      QGrpcMessageReceivedInterceptor)
  from ._q_grpc_start_interceptor import QGrpcStartInterceptor
  from ._q_grpc_trailing_metadata_interceptor import (
      QGrpcTrailingMetadataInterceptor)
  from ._q_grpc_write_message_interceptor import QGrpcWriteMessageInterceptor
  from ._q_grpc_writes_done_interceptor import QGrpcWritesDoneInterceptor
  from ._multi_value_t import MultiValue_t
  from ._rpc_descriptor import RpcDescriptor
  from ._compression_algorithm import CompressionAlgorithm
  from ._compression_algorithm import CompressionAlgorithms
  from ._interceptor_capability import InterceptorCapability
  from ._interceptor_capability import InterceptorCapabilities
  from ._rpc_type import RpcType
  from ._serialization_format import SerializationFormat
  from ._status_code import StatusCode
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = 'QtGrpc'
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {
      'QGrpcInterceptorChain': '_q_grpc_interceptor_chain',
      'QGrpcCallOptions': '_q_grpc_call_options',
      'QGrpcStatus': '_q_grpc_status',
      'QGrpcSerializationFormat': '_q_grpc_serialization_format',
      'QGrpcChannelOptions': '_q_grpc_channel_options',
      'QAbstractGrpcChannel': '_q_abstract_grpc_channel',
      'QGrpcOperation': '_q_grpc_operation',
      'QGrpcOperationContext': '_q_grpc_operation_context',
      'QGrpcBidiStream': '_q_grpc_bidi_stream',
      'QGrpcCallReply': '_q_grpc_call_reply',
      'QGrpcClientBase': '_q_grpc_client_base',
      'QGrpcClientStream': '_q_grpc_client_stream',
      'QGrpcHttp2Channel': '_q_grpc_http2_channel',
      'QGrpcInterceptionContext': '_q_grpc_interception_context',
      'QGrpcServerStream': '_q_grpc_server_stream',
      'QGrpcCancelInterceptor': '_q_grpc_cancel_interceptor',
      'QGrpcFinishedInterceptor': '_q_grpc_finished_interceptor',
      'QGrpcInitialMetadataInterceptor':
          '_q_grpc_initial_metadata_interceptor',
      'QGrpcMessageReceivedInterceptor':
          '_q_grpc_message_received_interceptor',
      'QGrpcStartInterceptor': '_q_grpc_start_interceptor',
      'QGrpcTrailingMetadataInterceptor':
          '_q_grpc_trailing_metadata_interceptor',
      'QGrpcWriteMessageInterceptor': '_q_grpc_write_message_interceptor',
      'QGrpcWritesDoneInterceptor': '_q_grpc_writes_done_interceptor',
      'MultiValue_t': '_multi_value_t',
      'RpcDescriptor': '_rpc_descriptor',
  }
  #  Where each enumerating class is, the same way, and each name Qt has for
  #  the combinations of one.
  __enumerating_files__ = {
      'CompressionAlgorithm': '_compression_algorithm',
      'CompressionAlgorithms': '_compression_algorithm',
      'InterceptorCapability': '_interceptor_capability',
      'InterceptorCapabilities': '_interceptor_capability',
      'RpcType': '_rpc_type',
      'SerializationFormat': '_serialization_format',
      'StatusCode': '_status_code',
  }
  #  The enumerating class of each member that C++ has as a name of this
  #  package itself, as 'Qt::AlignLeft' is the 'AlignLeft' of
  #  'Qt::AlignmentFlag'.
  __member_classes__ = {}
  #  The namespaces right inside this package, each a package of its own.
  __space_packages__ = ()
  #  The same namespace in the other parts of Qt that write in it: a name
  #  this package does not hold is asked of theirs.
  __also_in__ = ()
  #  The name each class of the package goes by where it is not the name of
  #  its class statement, by its file and its qualified name, as a 'WAIT'
  #  names it; see 'MetaCute.getLateName'.
  __late_names__ = {
      ('_multi_value_t', 'MultiValue_t'): 'QtGrpc.MultiValue_t',
      ('_rpc_descriptor', 'RpcDescriptor'): 'QtGrpc.RpcDescriptor',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a name of this package the first time it is asked for, as by
    'from cutienator.QtGrpc import QGrpcInterceptorChain'. Python calls this
    for a name the package does not hold yet. A class is brought in with its
    file, which brings in the files that class needs and no others. A
    namespace is a package of its own. A member of an enumerating class is
    taken from that class: C++ has it as a name of the package itself. What
    this gives is kept here for the next time.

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
