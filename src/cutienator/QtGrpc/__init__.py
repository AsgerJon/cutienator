"""
The 'cutienator.QtGrpc' package provides the cute classes of the part of
Qt named QtGrpc, under the name PySide6 has for it.

  from cutienator.QtGrpc import QGrpcInterceptorChain, QGrpcInterceptorChainPrivate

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
    'QtGrpc',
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
  from ._q_grpc_initial_metadata_interceptor import QGrpcInitialMetadataInterceptor
  from ._q_grpc_message_received_interceptor import QGrpcMessageReceivedInterceptor
  from ._q_grpc_start_interceptor import QGrpcStartInterceptor
  from ._q_grpc_trailing_metadata_interceptor import QGrpcTrailingMetadataInterceptor
  from ._q_grpc_write_message_interceptor import QGrpcWriteMessageInterceptor
  from ._q_grpc_writes_done_interceptor import QGrpcWritesDoneInterceptor
  from . import QtGrpc
else:
  #  Where each class is: the file that is brought in the first
  #  time the class is asked for.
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
      'QGrpcInitialMetadataInterceptor': '_q_grpc_initial_metadata_interceptor',
      'QGrpcMessageReceivedInterceptor': '_q_grpc_message_received_interceptor',
      'QGrpcStartInterceptor': '_q_grpc_start_interceptor',
      'QGrpcTrailingMetadataInterceptor': '_q_grpc_trailing_metadata_interceptor',
      'QGrpcWriteMessageInterceptor': '_q_grpc_write_message_interceptor',
      'QGrpcWritesDoneInterceptor': '_q_grpc_writes_done_interceptor',
  }
  #  The namespaces of the part, each a package of its own.
  __space_packages__ = ('QtGrpc',)
  #  The name each class of the part goes by where it is not the
  #  name of its class statement, by its file and its qualified
  #  name, as a 'WAIT' names it; see 'MetaCute.getLateName'.
  __late_names__ = {
      ('_qt_grpc__multi_value_t', 'MultiValue_t'): 'QtGrpc.MultiValue_t',
      ('_qt_grpc__rpc_descriptor', 'RpcDescriptor'): 'QtGrpc.RpcDescriptor',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a class of this part the first time it is asked for,
    as by 'from cutienator.QtGrpc import QGrpcWritesDoneInterceptor'. Python calls
    this for a name the package does not hold yet. The file of the
    class is brought in, which brings in the files that class needs
    and no others, and the class is kept here for the next time.

    Raises
    ------

    AttributeError
      The part has no class of that name.
    """
    if name in __space_packages__:
      value = importlib.import_module('.%s' % name, __name__)
      globals()[name] = value
      return value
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
