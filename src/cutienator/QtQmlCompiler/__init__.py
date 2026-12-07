"""
The 'cutienator.QtQmlCompiler' package provides the cute classes of the
part of Qt named QtQmlCompiler, under the name PySide6 has for it.

  from cutienator.QtQmlCompiler import QQQmlJSDeprecation, QQmlJSAnnotation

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
    'QQQmlJSDeprecation',
    'QQmlJSAnnotation',
    'QQmlJSAotFunction',
    'QQmlJSDocumentEdit',
    'QQmlJSMetaSignalHandler',
    'QQmlJSTypeResolverDependencies',
    'Message',
    'QColorOutput',
    'QQmlJSCompileError',
    'IssueLocationWithContext',
    'QQmlJSFixSuggestion',
    'QQmlJSAOTIRBuilder',
    'QQmlJSLogger',
    'QQmlJSResourceFileMapper',
    'QQmlJSScope',
    'QQmlJSImporter',
    'QQmlJSMetaMethod',
    'QQmlJSMetaProperty',
    'QQmlJSRegisterContent',
    'QQmlJSImportVisitor',
    'QQmlJSTypeResolver',
    'QQmlJSMetaEnum',
    'QQmlJSMetaParameter',
    'QQmlJSMetaPropertyBinding',
    'QQmlJSAotCompiler',
    'QQmlJSCompilePass',
    'QQmlJSFunctionInitializer',
    'QQmlJSLookupSignaturesRecorder',
    'QQmlJSRegisterContentPool',
    'QQmlJSScopesById',
    'QQmlJSTypeDescriptionReader',
    'QQmlJSBasicBlocks',
    'QQmlJSCodeGenerator',
    'QQmlJSOptimizations',
    'QQmlJSShadowCheck',
    'QQmlJSStorageGeneralizer',
    'QQmlJSStorageInitializer',
    'QQmlJSTypePropagator',
    'QQmlJSUtils',
    'QQmlJSImporterFlag',
    'QQmlJSImporterFlags',
    'QQmlJSScopesByIdOption',
    'QQmlJSScopesByIdOptions',
    'ScriptBindingValueType',
    'QQmlJS',
    'QQmlSA',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_q_qml_j_s_deprecation import QQQmlJSDeprecation
  from ._q_qml_j_s_annotation import QQmlJSAnnotation
  from ._q_qml_j_s_aot_function import QQmlJSAotFunction
  from ._q_qml_j_s_document_edit import QQmlJSDocumentEdit
  from ._q_qml_j_s_meta_signal_handler import QQmlJSMetaSignalHandler
  from ._q_qml_j_s_type_resolver_dependencies import QQmlJSTypeResolverDependencies
  from ._message import Message
  from ._q_color_output import QColorOutput
  from ._q_qml_j_s_compile_error import QQmlJSCompileError
  from ._issue_location_with_context import IssueLocationWithContext
  from ._q_qml_j_s_fix_suggestion import QQmlJSFixSuggestion
  from ._q_qml_j_s_a_o_t_i_r_builder import QQmlJSAOTIRBuilder
  from ._q_qml_j_s_logger import QQmlJSLogger
  from ._q_qml_j_s_resource_file_mapper import QQmlJSResourceFileMapper
  from ._q_qml_j_s_scope import QQmlJSScope
  from ._q_qml_j_s_importer import QQmlJSImporter
  from ._q_qml_j_s_meta_method import QQmlJSMetaMethod
  from ._q_qml_j_s_meta_property import QQmlJSMetaProperty
  from ._q_qml_j_s_register_content import QQmlJSRegisterContent
  from ._q_qml_j_s_import_visitor import QQmlJSImportVisitor
  from ._q_qml_j_s_type_resolver import QQmlJSTypeResolver
  from ._q_qml_j_s_meta_enum import QQmlJSMetaEnum
  from ._q_qml_j_s_meta_parameter import QQmlJSMetaParameter
  from ._q_qml_j_s_meta_property_binding import QQmlJSMetaPropertyBinding
  from ._q_qml_j_s_aot_compiler import QQmlJSAotCompiler
  from ._q_qml_j_s_compile_pass import QQmlJSCompilePass
  from ._q_qml_j_s_function_initializer import QQmlJSFunctionInitializer
  from ._q_qml_j_s_lookup_signatures_recorder import QQmlJSLookupSignaturesRecorder
  from ._q_qml_j_s_register_content_pool import QQmlJSRegisterContentPool
  from ._q_qml_j_s_scopes_by_id import QQmlJSScopesById
  from ._q_qml_j_s_type_description_reader import QQmlJSTypeDescriptionReader
  from ._q_qml_j_s_basic_blocks import QQmlJSBasicBlocks
  from ._q_qml_j_s_code_generator import QQmlJSCodeGenerator
  from ._q_qml_j_s_optimizations import QQmlJSOptimizations
  from ._q_qml_j_s_shadow_check import QQmlJSShadowCheck
  from ._q_qml_j_s_storage_generalizer import QQmlJSStorageGeneralizer
  from ._q_qml_j_s_storage_initializer import QQmlJSStorageInitializer
  from ._q_qml_j_s_type_propagator import QQmlJSTypePropagator
  from ._q_qml_j_s_utils import QQmlJSUtils
  from ._top_enums import QQmlJSImporterFlag
  from ._top_enums import QQmlJSImporterFlags
  from ._top_enums import QQmlJSScopesByIdOption
  from ._top_enums import QQmlJSScopesByIdOptions
  from ._top_enums import ScriptBindingValueType
  from . import QQmlJS
  from . import QQmlSA
else:
  #  Where each class is: the file that is brought in the first
  #  time the class is asked for.
  __class_files__ = {
      'QQQmlJSDeprecation': '_q_q_qml_j_s_deprecation',
      'QQmlJSAnnotation': '_q_qml_j_s_annotation',
      'QQmlJSAotFunction': '_q_qml_j_s_aot_function',
      'QQmlJSDocumentEdit': '_q_qml_j_s_document_edit',
      'QQmlJSMetaSignalHandler': '_q_qml_j_s_meta_signal_handler',
      'QQmlJSTypeResolverDependencies': '_q_qml_j_s_type_resolver_dependencies',
      'Message': '_message',
      'QColorOutput': '_q_color_output',
      'QQmlJSCompileError': '_q_qml_j_s_compile_error',
      'IssueLocationWithContext': '_issue_location_with_context',
      'QQmlJSFixSuggestion': '_q_qml_j_s_fix_suggestion',
      'QQmlJSAOTIRBuilder': '_q_qml_j_s_a_o_t_i_r_builder',
      'QQmlJSLogger': '_q_qml_j_s_logger',
      'QQmlJSResourceFileMapper': '_q_qml_j_s_resource_file_mapper',
      'QQmlJSScope': '_q_qml_j_s_scope',
      'QQmlJSImporter': '_q_qml_j_s_importer',
      'QQmlJSMetaMethod': '_q_qml_j_s_meta_method',
      'QQmlJSMetaProperty': '_q_qml_j_s_meta_property',
      'QQmlJSRegisterContent': '_q_qml_j_s_register_content',
      'QQmlJSImportVisitor': '_q_qml_j_s_import_visitor',
      'QQmlJSTypeResolver': '_q_qml_j_s_type_resolver',
      'QQmlJSMetaEnum': '_q_qml_j_s_meta_enum',
      'QQmlJSMetaParameter': '_q_qml_j_s_meta_parameter',
      'QQmlJSMetaPropertyBinding': '_q_qml_j_s_meta_property_binding',
      'QQmlJSAotCompiler': '_q_qml_j_s_aot_compiler',
      'QQmlJSCompilePass': '_q_qml_j_s_compile_pass',
      'QQmlJSFunctionInitializer': '_q_qml_j_s_function_initializer',
      'QQmlJSLookupSignaturesRecorder': '_q_qml_j_s_lookup_signatures_recorder',
      'QQmlJSRegisterContentPool': '_q_qml_j_s_register_content_pool',
      'QQmlJSScopesById': '_q_qml_j_s_scopes_by_id',
      'QQmlJSTypeDescriptionReader': '_q_qml_j_s_type_description_reader',
      'QQmlJSBasicBlocks': '_q_qml_j_s_basic_blocks',
      'QQmlJSCodeGenerator': '_q_qml_j_s_code_generator',
      'QQmlJSOptimizations': '_q_qml_j_s_optimizations',
      'QQmlJSShadowCheck': '_q_qml_j_s_shadow_check',
      'QQmlJSStorageGeneralizer': '_q_qml_j_s_storage_generalizer',
      'QQmlJSStorageInitializer': '_q_qml_j_s_storage_initializer',
      'QQmlJSTypePropagator': '_q_qml_j_s_type_propagator',
      'QQmlJSUtils': '_q_qml_j_s_utils',
      'QQmlJSImporterFlag': '_top_enums',
      'QQmlJSImporterFlags': '_top_enums',
      'QQmlJSScopesByIdOption': '_top_enums',
      'QQmlJSScopesByIdOptions': '_top_enums',
      'ScriptBindingValueType': '_top_enums',
  }
  #  The namespaces of the part, each a package of its own.
  __space_packages__ = ('QQmlJS', 'QQmlSA',)
  #  The name each class of the part goes by where it is not the
  #  name of its class statement, by its file and its qualified
  #  name, as a 'WAIT' names it; see 'MetaCute.getLateName'.
  __late_names__ = {
      ('_q_qml_j_s__aot_stats', 'AotStats'): 'QQmlJS.AotStats',
      ('_q_qml_j_s__aot_stats_entry',
       'AotStatsEntry'):
          'QQmlJS.AotStatsEntry',
      ('_q_qml_j_s__aot_stats_reporter',
       'AotStatsReporter'):
          'QQmlJS.AotStatsReporter',
      ('_q_qml_j_s__aot_stats_reporter',
       'AotStatsReporter.Counters'):
          'QQmlJS.AotStatsReporter.Counters',
      ('_q_qml_j_s__contextual_type',
       'ContextualType'):
          'QQmlJS.ContextualType',
      ('_q_qml_j_s__contextual_types',
       'ContextualTypes'):
          'QQmlJS.ContextualTypes',
      ('_q_qml_j_s__export', 'Export'): 'QQmlJS.Export',
      ('_q_qml_j_s__file_selected_type',
       'FileSelectedType'):
          'QQmlJS.FileSelectedType',
      ('_q_qml_j_s__file_selector_info',
       'FileSelectorInfo'):
          'QQmlJS.FileSelectorInfo',
      ('_q_qml_j_s__import', 'Import'): 'QQmlJS.Import',
      ('_q_qml_j_s__logger_category',
       'LoggerCategory'):
          'QQmlJS.LoggerCategory',
      ('_q_qml_j_s__logger_category_private',
       'LoggerCategoryPrivate'):
          'QQmlJS.LoggerCategoryPrivate',
      ('_q_qml_j_s__q_qml_j_s_aot_compiler_stats',
       'QQmlJSAotCompilerStats'):
          'QQmlJS.QQmlJSAotCompilerStats',
      ('_q_qml_j_s_basic_blocks',
       'QQmlJSBasicBlocks.BasicBlocksValidationResult'):
          'QQmlJSBasicBlocks.BasicBlocksValidationResult',
      ('_q_qml_j_s_code_generator',
       'QQmlJSCodeGenerator.AccumulatorConverter'):
          'QQmlJSCodeGenerator.AccumulatorConverter',
      ('_q_qml_j_s_code_generator',
       'QQmlJSCodeGenerator.CodegenState'):
          'QQmlJSCodeGenerator.CodegenState',
      ('_q_qml_j_s_code_generator',
       'QQmlJSCodeGenerator.GeneratePragmaWarningBlock'):
          'QQmlJSCodeGenerator.GeneratePragmaWarningBlock',
      ('_q_qml_j_s_code_generator',
       'QQmlJSCodeGenerator.RegisterVariablesValue'):
          'QQmlJSCodeGenerator.RegisterVariablesValue',
      ('_q_qml_j_s_compile_pass',
       'QQmlJSCompilePass.BasicBlock'):
          'QQmlJSCompilePass.BasicBlock',
      ('_q_qml_j_s_compile_pass',
       'QQmlJSCompilePass.BlocksAndAnnotations'):
          'QQmlJSCompilePass.BlocksAndAnnotations',
      ('_q_qml_j_s_compile_pass',
       'QQmlJSCompilePass.Function'):
          'QQmlJSCompilePass.Function',
      ('_q_qml_j_s_compile_pass',
       'QQmlJSCompilePass.InstructionAnnotation'):
          'QQmlJSCompilePass.InstructionAnnotation',
      ('_q_qml_j_s_compile_pass',
       'QQmlJSCompilePass.ObjectOrArrayDefinition'):
          'QQmlJSCompilePass.ObjectOrArrayDefinition',
      ('_q_qml_j_s_compile_pass',
       'QQmlJSCompilePass.State'):
          'QQmlJSCompilePass.State',
      ('_q_qml_j_s_compile_pass',
       'QQmlJSCompilePass.VirtualRegister'):
          'QQmlJSCompilePass.VirtualRegister',
      ('_q_qml_j_s_import_visitor',
       'QQmlJSImportVisitor.PendingMethodTypeAnnotations'):
          'QQmlJSImportVisitor.PendingMethodTypeAnnotations',
      ('_q_qml_j_s_import_visitor',
       'QQmlJSImportVisitor.PendingPropertyObjectBinding'):
          'QQmlJSImportVisitor.PendingPropertyObjectBinding',
      ('_q_qml_j_s_import_visitor',
       'QQmlJSImportVisitor.PendingPropertyType'):
          'QQmlJSImportVisitor.PendingPropertyType',
      ('_q_qml_j_s_import_visitor',
       'QQmlJSImportVisitor.RequiredProperty'):
          'QQmlJSImportVisitor.RequiredProperty',
      ('_q_qml_j_s_import_visitor',
       'QQmlJSImportVisitor.UnfinishedBinding'):
          'QQmlJSImportVisitor.UnfinishedBinding',
      ('_q_qml_j_s_importer',
       'QQmlJSImporter.AvailableTypes'):
          'QQmlJSImporter.AvailableTypes',
      ('_q_qml_j_s_importer',
       'QQmlJSImporter.Import'):
          'QQmlJSImporter.Import',
      ('_q_qml_j_s_importer',
       'QQmlJSImporter.ImportVisitorPrerequisites'):
          'QQmlJSImporter.ImportVisitorPrerequisites',
      ('_q_qml_j_s_importer',
       'QQmlJSImporter.ImportedTypes'):
          'QQmlJSImporter.ImportedTypes',
      ('_q_qml_j_s_meta_property_binding',
       'QQmlJSMetaPropertyBinding.Content'):
          'QQmlJSMetaPropertyBinding.Content',
      ('_q_qml_j_s_meta_property_binding',
       'QQmlJSMetaPropertyBinding.Content.AttachedProperty'):
          'QQmlJSMetaPropertyBinding.Content.AttachedProperty',
      ('_q_qml_j_s_meta_property_binding',
       'QQmlJSMetaPropertyBinding.Content.BoolLiteral'):
          'QQmlJSMetaPropertyBinding.Content.BoolLiteral',
      ('_q_qml_j_s_meta_property_binding',
       'QQmlJSMetaPropertyBinding.Content.GroupProperty'):
          'QQmlJSMetaPropertyBinding.Content.GroupProperty',
      ('_q_qml_j_s_meta_property_binding',
       'QQmlJSMetaPropertyBinding.Content.Interceptor'):
          'QQmlJSMetaPropertyBinding.Content.Interceptor',
      ('_q_qml_j_s_meta_property_binding',
       'QQmlJSMetaPropertyBinding.Content.Null'):
          'QQmlJSMetaPropertyBinding.Content.Null',
      ('_q_qml_j_s_meta_property_binding',
       'QQmlJSMetaPropertyBinding.Content.NumberLiteral'):
          'QQmlJSMetaPropertyBinding.Content.NumberLiteral',
      ('_q_qml_j_s_meta_property_binding',
       'QQmlJSMetaPropertyBinding.Content.Object'):
          'QQmlJSMetaPropertyBinding.Content.Object',
      ('_q_qml_j_s_meta_property_binding',
       'QQmlJSMetaPropertyBinding.Content.RegexpLiteral'):
          'QQmlJSMetaPropertyBinding.Content.RegexpLiteral',
      ('_q_qml_j_s_meta_property_binding',
       'QQmlJSMetaPropertyBinding.Content.Script'):
          'QQmlJSMetaPropertyBinding.Content.Script',
      ('_q_qml_j_s_meta_property_binding',
       'QQmlJSMetaPropertyBinding.Content.StringLiteral'):
          'QQmlJSMetaPropertyBinding.Content.StringLiteral',
      ('_q_qml_j_s_meta_property_binding',
       'QQmlJSMetaPropertyBinding.Content.TranslationById'):
          'QQmlJSMetaPropertyBinding.Content.TranslationById',
      ('_q_qml_j_s_meta_property_binding',
       'QQmlJSMetaPropertyBinding.Content.TranslationString'):
          'QQmlJSMetaPropertyBinding.Content.TranslationString',
      ('_q_qml_j_s_meta_property_binding',
       'QQmlJSMetaPropertyBinding.Content.ValueSource'):
          'QQmlJSMetaPropertyBinding.Content.ValueSource',
      ('_q_qml_j_s_optimizations',
       'QQmlJSOptimizations.RegisterAccess'):
          'QQmlJSOptimizations.RegisterAccess',
      ('_q_qml_j_s_register_content_pool',
       'QQmlJSRegisterContentPool.Deleter'):
          'QQmlJSRegisterContentPool.Deleter',
      ('_q_qml_j_s_resource_file_mapper',
       'QQmlJSResourceFileMapper.Entry'):
          'QQmlJSResourceFileMapper.Entry',
      ('_q_qml_j_s_resource_file_mapper',
       'QQmlJSResourceFileMapper.Filter'):
          'QQmlJSResourceFileMapper.Filter',
      ('_q_qml_j_s_scope',
       'QQmlJSScope.AnnotatedScope'):
          'QQmlJSScope.AnnotatedScope',
      ('_q_qml_j_s_scope',
       'QQmlJSScope.JavaScriptIdentifier'):
          'QQmlJSScope.JavaScriptIdentifier',
      ('_q_qml_j_s_scope',
       'QQmlJSScope.QmlIRCompatibilityBindingData'):
          'QQmlJSScope.QmlIRCompatibilityBindingData',
      ('_q_qml_j_s_scopes_by_id',
       'QQmlJSScopesById.IdWithScope'):
          'QQmlJSScopesById.IdWithScope',
      ('_q_qml_j_s_shadow_check',
       'QQmlJSShadowCheck.ResettableStore'):
          'QQmlJSShadowCheck.ResettableStore',
      ('_q_qml_j_s_type_propagator',
       'QQmlJSTypePropagator.ExpectedRegisterState'):
          'QQmlJSTypePropagator.ExpectedRegisterState',
      ('_q_qml_j_s_type_propagator',
       'QQmlJSTypePropagator.PassState'):
          'QQmlJSTypePropagator.PassState',
      ('_q_qml_j_s_utils',
       'QQmlJSUtils.AliasResolutionVisitor'):
          'QQmlJSUtils.AliasResolutionVisitor',
      ('_q_qml_j_s_utils',
       'QQmlJSUtils.ResolvedAlias'):
          'QQmlJSUtils.ResolvedAlias',
      ('_q_qml_s_a__binding', 'Binding'): 'QQmlSA.Binding',
      ('_q_qml_s_a__binding', 'Binding.Bindings'): 'QQmlSA.Binding.Bindings',
      ('_q_qml_s_a__binding_private',
       'BindingPrivate'):
          'QQmlSA.BindingPrivate',
      ('_q_qml_s_a__bindings_private',
       'BindingsPrivate'):
          'QQmlSA.BindingsPrivate',
      ('_q_qml_s_a__document_edit', 'DocumentEdit'): 'QQmlSA.DocumentEdit',
      ('_q_qml_s_a__document_edit_private',
       'DocumentEditPrivate'):
          'QQmlSA.DocumentEditPrivate',
      ('_q_qml_s_a__element', 'Element'): 'QQmlSA.Element',
      ('_q_qml_s_a__element_pass', 'ElementPass'): 'QQmlSA.ElementPass',
      ('_q_qml_s_a__fix_suggestion',
       'FixSuggestion'):
          'QQmlSA.FixSuggestion',
      ('_q_qml_s_a__fix_suggestion_private',
       'FixSuggestionPrivate'):
          'QQmlSA.FixSuggestionPrivate',
      ('_q_qml_s_a__generic_pass', 'GenericPass'): 'QQmlSA.GenericPass',
      ('_q_qml_s_a__generic_property_pass',
       'GenericPropertyPass'):
          'QQmlSA.GenericPropertyPass',
      ('_q_qml_s_a__lint_plugin', 'LintPlugin'): 'QQmlSA.LintPlugin',
      ('_q_qml_s_a__logger_warning_id',
       'LoggerWarningId'):
          'QQmlSA.LoggerWarningId',
      ('_q_qml_s_a__method', 'Method'): 'QQmlSA.Method',
      ('_q_qml_s_a__method', 'Method.Methods'): 'QQmlSA.Method.Methods',
      ('_q_qml_s_a__method_private',
       'MethodPrivate'):
          'QQmlSA.MethodPrivate',
      ('_q_qml_s_a__methods_private',
       'MethodsPrivate'):
          'QQmlSA.MethodsPrivate',
      ('_q_qml_s_a__pass_manager', 'PassManager'): 'QQmlSA.PassManager',
      ('_q_qml_s_a__pass_manager_private',
       'PassManagerPrivate'):
          'QQmlSA.PassManagerPrivate',
      ('_q_qml_s_a__property', 'Property'): 'QQmlSA.Property',
      ('_q_qml_s_a__property_pass', 'PropertyPass'): 'QQmlSA.PropertyPass',
      ('_q_qml_s_a__property_pass_builder',
       'PropertyPassBuilder'):
          'QQmlSA.PropertyPassBuilder',
      ('_q_qml_s_a__property_pass_invocation',
       'PropertyPassInvocation'):
          'QQmlSA.PropertyPassInvocation',
      ('_q_qml_s_a__property_private',
       'PropertyPrivate'):
          'QQmlSA.PropertyPrivate',
      ('_q_qml_s_a__source_location',
       'SourceLocation'):
          'QQmlSA.SourceLocation',
      ('_q_qml_s_a__source_location_private',
       'SourceLocationPrivate'):
          'QQmlSA.SourceLocationPrivate',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a class of this part the first time it is asked for,
    as by 'from cutienator.QtQmlCompiler import ScriptBindingValueType'. Python calls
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
