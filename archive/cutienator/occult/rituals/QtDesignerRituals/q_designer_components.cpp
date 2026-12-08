//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/qdesigner_components.h, Qt 6.12.0. Edited by hand on
//  2026-12-07: ritual_cute_components_initialize_plugins,
//  ritual_cute_components_plugins_lack,
//  ritual_cute_components_default_plugin_paths,
//  ritual_cute_components_create_action_editor and
//  ritual_cute_components_create_resource_editor, for the functions of
//  the same names of QDesignerComponents, the second saying what the
//  first would find missing; kept as they are when the finishing class
//  run patches this file.
#include <QtDesigner/QtDesigner>
#include <QtDesigner/qdesigner_components.h>

//  QDesignerComponents::~QDesignerComponents()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QDesignerComponentsD1Ev(QDesignerComponents *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QDesignerComponents::QDesignerComponents()
extern "C" Q_DECL_EXPORT
QDesignerComponents *ritual_ZN19QDesignerComponentsC1Ev() {
  return new QDesignerComponents();
}

//  QDesignerComponents::QDesignerComponents(const QDesignerComponents
//      &other)
extern "C" Q_DECL_EXPORT
QDesignerComponents *ritual_ZN19QDesignerComponentsC1ERKS_(
    const QDesignerComponents *other) {
  return new QDesignerComponents(*other);
}

//  Added by hand on 2026-12-07. Qt's library of QDesignerComponents,
//  libQt6DesignerComponents, is a part of Qt no ritual folder stands for,
//  so the target file of QtDesigner is not joined to it, and the linker
//  finds none of the functions of QDesignerComponents. Four of them only
//  call what QtDesigner's own library offers: their code is copied from
//  qttools/src/designer/src/components/lib/qdesigner_components.cpp as
//  Qt wrote it, each into the ritual that runs it. The others make
//  classes that only libQt6DesignerComponents has (FormEditor, WidgetBox,
//  PropertyEditor, ObjectInspector, TaskMenuComponent,
//  SignalSlotEditorWindow, and its resources), and have no ritual.
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/actioneditor_p.h>
#include <QtDesigner/private/pluginmanager_p.h>
#include <QtDesigner/private/qtresourceview_p.h>
#include <QtDesigner/private/widgetdatabase_p.h>
#include <QtDesigner/private/widgetfactory_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/abstractformeditor.h>
#include <QtDesigner/abstractintegration.h>
#include <QtDesigner/abstractlanguage.h>
#include <QtDesigner/qextensionmanager.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>

//  void QDesignerComponents::initializePlugins(QDesignerFormEditorInterface
//      *core)
//  Copied by hand on 2026-12-07 from qdesigner_components.cpp, line 77.
extern "C" Q_DECL_EXPORT
void ritual_cute_components_initialize_plugins(
    QDesignerFormEditorInterface *core) {
  QDesignerIntegration::initializePlugins(core);
}

//  Written by hand on 2026-12-07: what the code of initializePlugins
//  above would read without asking and find missing, as a number, so
//  that Python refuses the call before C++; 0 when nothing is missing.
//  Qt's code (QDesignerIntegrationPrivate::initializePlugins of
//  qttools/src/designer/src/lib/sdk/abstractintegration.cpp, line 551)
//  finds the widget database and the widget factory of the core by
//  qobject_cast to its own WidgetDataBase and WidgetFactory, and each of
//  those reads the core it was made with: WidgetDataBase::loadPlugins and
//  WidgetFactory::loadPlugins its plugin manager, and
//  WidgetDataBase::defaultPropertyValues its widget factory, which Qt
//  takes as a WidgetFactory, and its extension manager. That factory
//  then makes a widget of each item of the database, and for the
//  widgets of the plugins WidgetFactory::createCustomWidget reads the
//  widget database, the introspection and the extension manager of its
//  own core (widgetfactory.cpp of lib/shared, line 268); it has
//  plugins where it is the factory loaded here and its core's plugin
//  manager has custom widgets.
extern "C" Q_DECL_EXPORT
int ritual_cute_components_plugins_lack(
    QDesignerFormEditorInterface *core) {
  auto *base = qobject_cast<qdesigner_internal::WidgetDataBase *>(
      core->widgetDataBase());
  auto *factory = qobject_cast<qdesigner_internal::WidgetFactory *>(
      core->widgetFactory());
  if (base) {
    QDesignerFormEditorInterface *own = base->core();
    if (!own || !own->pluginManager())
      return 1;
    auto *maker = qobject_cast<qdesigner_internal::WidgetFactory *>(
        own->widgetFactory());
    if (!maker)
      return 2;
    if (!own->extensionManager())
      return 3;
    QDesignerFormEditorInterface *makers = maker->core();
    if (maker == factory && makers && makers->pluginManager()
        && !makers->pluginManager()->registeredCustomWidgets().isEmpty()
        && (!makers->widgetDataBase() || !makers->introspection()
            || !makers->extensionManager()))
      return 5;
  }
  if (factory) {
    QDesignerFormEditorInterface *own = factory->core();
    if (!own || !own->pluginManager())
      return 4;
  }
  return 0;
}

//  QStringList QDesignerComponents::defaultPluginPaths()
//  Copied by hand on 2026-12-07 from qdesigner_components.cpp, line 230.
extern "C" Q_DECL_EXPORT
QStringList *ritual_cute_components_default_plugin_paths() {
  return new QStringList(QDesignerPluginManager::defaultPluginPaths());
}

//  QDesignerActionEditorInterface *QDesignerComponents::createActionEditor(
//      QDesignerFormEditorInterface *core, QWidget *parent)
//  Copied by hand on 2026-12-07 from qdesigner_components.cpp, line 192.
extern "C" Q_DECL_EXPORT
QDesignerActionEditorInterface *ritual_cute_components_create_action_editor(
    QDesignerFormEditorInterface *core,
    QWidget *parent) {
  return new qdesigner_internal::ActionEditor(core, parent);
}

//  QWidget *QDesignerComponents::createResourceEditor(
//      QDesignerFormEditorInterface *core, QWidget *parent)
//  Copied by hand on 2026-12-07 from qdesigner_components.cpp, line 199.
extern "C" Q_DECL_EXPORT
QWidget *ritual_cute_components_create_resource_editor(
    QDesignerFormEditorInterface *core,
    QWidget *parent) {
  using namespace Qt::StringLiterals;
  if (QDesignerLanguageExtension *lang =
          qt_extension<QDesignerLanguageExtension*>(
              core->extensionManager(), core)) {
    QWidget *w = lang->createResourceBrowser(parent);
    if (w)
      return w;
  }
  QtResourceView *resourceView = new QtResourceView(core, parent);
  resourceView->setResourceModel(core->resourceModel());
  resourceView->setSettingsKey(u"ResourceBrowser"_s);
  //  Note for integrators: make sure you call createResourceEditor() after
  //  you instantiated your subclass of designer integration (designer
  //  doesn't do that since by default editing resources is enabled)
  const QDesignerIntegrationInterface *integration = core->integration();
  if (integration && !integration->hasFeature(
          QDesignerIntegrationInterface::ResourceEditorFeature))
    resourceView->setResourceEditingEnabled(false);
  return resourceView;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QDesignerComponents, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDesignerComponents() {
  return new QMetaType(QMetaType::fromType<QDesignerComponents>());
}
