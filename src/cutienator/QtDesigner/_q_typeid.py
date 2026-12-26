"""
Qt's macro 'Q_TYPEID', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-26, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from worktoy.waitaminute import TypeException

#  Each class of an extension Qt Designer knows, with the text its header
#  gives it in 'Q_DECLARE_EXTENSION_INTERFACE'.
_EXTENSION_IDS = {
    'QDesignerContainerExtension': 'org.qt-project.Qt.Designer.Container',
    'QDesignerDynamicPropertySheetExtension':
        'org.qt-project.Qt.Designer.DynamicPropertySheet',
    'QDesignerExtraInfoExtension':
        'org.qt-project.Qt.Designer.ExtraInfo.2',
    'QDesignerLanguageExtension': 'org.qt-project.Qt.Designer.Language.3',
    'QDesignerLayoutDecorationExtension':
        'org.qt-project.Qt.Designer.LayoutDecoration',
    'QDesignerMemberSheetExtension':
        'org.qt-project.Qt.Designer.MemberSheet',
    'QDesignerPropertySheetExtension':
        'org.qt-project.Qt.Designer.PropertySheet',
    'QDesignerTaskMenuExtension': 'org.qt-project.Qt.Designer.TaskMenu'}


def Q_TYPEID(kind: type) -> str:
  """
  Gives the text by which Qt Designer knows a class of extensions, as Qt's
  macro 'Q_TYPEID(IFace)': what a factory of extensions is registered with
  and asked for,

    manager.registerExtensions(factory, Q_TYPEID(QDesignerTaskMenuExtension))

  Qt's own words: https://doc.qt.io/qt-6/qabstractextensionmanager.html

  Parameters
  ----------

  kind : type
    One of the eight classes of extensions: QDesignerContainerExtension,
    QDesignerDynamicPropertySheetExtension, QDesignerExtraInfoExtension,
    QDesignerLanguageExtension, QDesignerLayoutDecorationExtension,
    QDesignerMemberSheetExtension, QDesignerPropertySheetExtension and
    QDesignerTaskMenuExtension; or a class of a program built on one.

  Returns
  -------

  str
    The text, as 'org.qt-project.Qt.Designer.TaskMenu'.

  Raises
  ------

  TypeException
    'kind' is no class.

  TypeError
    It is no class of extensions.
  """
  if not isinstance(kind, type):
    raise TypeException('kind', kind, type)
  for one in kind.__mro__:
    qtClass = vars(one).get('__qt_class__', None)
    if qtClass in _EXTENSION_IDS:
      return _EXTENSION_IDS[qtClass]
  infoSpec = """'%s' is no class of extensions. Qt Designer has eight: %s."""
  info = infoSpec % (kind.__name__, ', '.join(sorted(_EXTENSION_IDS)))
  raise TypeError(info)
