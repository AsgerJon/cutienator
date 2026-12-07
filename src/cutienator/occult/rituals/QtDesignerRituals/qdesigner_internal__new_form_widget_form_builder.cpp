//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_formbuilder_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/qdesigner_formbuilder_p.h>
#include <QtDesigner/private/deviceprofile_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qicon.h>
#include <QtGui/qpixmap.h>
#include <QtCore/qvariant.h>
#include <cstring>

//  Only a class built on qdesigner_internal::NewFormWidgetFormBuilder may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct Ownqdesigner_internal_NewFormWidgetFormBuilder : qdesigner_internal::NewFormWidgetFormBuilder {
  using qdesigner_internal::NewFormWidgetFormBuilder::createCustomWidgets;
};

//  A qdesigner_internal::NewFormWidgetFormBuilder that Python can take functions over in. Every qdesigner_internal::NewFormWidgetFormBuilder
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*Cuteqdesigner_internal_NewFormWidgetFormBuilderCall0)(const void *, DomCustomWidgets *, int *);
typedef void * (*Cuteqdesigner_internal_NewFormWidgetFormBuilderCall1)(const void *, DomWidget *, QWidget *, int *);
typedef void * (*Cuteqdesigner_internal_NewFormWidgetFormBuilderCall2)(const void *, DomUI *, QWidget *, int *);
typedef void * (*Cuteqdesigner_internal_NewFormWidgetFormBuilderCall3)(const void *, QWidget *, DomWidget *, bool, int *);
typedef void * (*Cuteqdesigner_internal_NewFormWidgetFormBuilderCall4)(const void *, DomWidget *, QWidget *, int *);
typedef void * (*Cuteqdesigner_internal_NewFormWidgetFormBuilderCall5)(const void *, DomLayout *, QLayout *, QWidget *, int *);
typedef void (*Cuteqdesigner_internal_NewFormWidgetFormBuilderCall6)(const void *, DomResources *, int *);
typedef void * (*Cuteqdesigner_internal_NewFormWidgetFormBuilderCall7)(const void *, const QString *, QWidget *, const QString *, int *);
typedef bool (*Cuteqdesigner_internal_NewFormWidgetFormBuilderCall8)(const void *, DomWidget *, QWidget *, QWidget *, int *);
typedef bool (*Cuteqdesigner_internal_NewFormWidgetFormBuilderCall9)(const void *, DomLayoutItem *, QLayoutItem *, QLayout *, int *);
typedef const QIcon * (*Cuteqdesigner_internal_NewFormWidgetFormBuilderCall10)(const void *, const QString *, const QString *, int *);
typedef const QPixmap * (*Cuteqdesigner_internal_NewFormWidgetFormBuilderCall11)(const void *, const QString *, const QString *, int *);
typedef void (*Cuteqdesigner_internal_NewFormWidgetFormBuilderCall12)(const void *, QObject *, const QList<DomProperty *> *, int *);
typedef void (*Cuteqdesigner_internal_NewFormWidgetFormBuilderCall13)(const void *, DomWidget *, QWidget *, QWidget *, int *);
typedef void * (*Cuteqdesigner_internal_NewFormWidgetFormBuilderCall14)(const void *, DomLayoutItem *, QLayout *, QWidget *, int *);
typedef void * (*Cuteqdesigner_internal_NewFormWidgetFormBuilderCall15)(const void *, DomAction *, QObject *, int *);
typedef void * (*Cuteqdesigner_internal_NewFormWidgetFormBuilderCall16)(const void *, DomActionGroup *, QObject *, int *);
typedef void * (*Cuteqdesigner_internal_NewFormWidgetFormBuilderCall17)(const void *, const QString *, QObject *, const QString *, int *);
typedef void (*Cuteqdesigner_internal_NewFormWidgetFormBuilderCall18)(const void *, DomConnections *, QWidget *, int *);
typedef void (*Cuteqdesigner_internal_NewFormWidgetFormBuilderCall19)(const void *, int *);
typedef void * (*Cuteqdesigner_internal_NewFormWidgetFormBuilderCall20)(const void *, QIODevice *, QWidget *, int *);
typedef void (*Cuteqdesigner_internal_NewFormWidgetFormBuilderCall21)(const void *, QIODevice *, QWidget *, int *);
typedef void (*Cuteqdesigner_internal_NewFormWidgetFormBuilderCall22)(const void *, QAction *, int *);
typedef void (*Cuteqdesigner_internal_NewFormWidgetFormBuilderCall23)(const void *, QWidget *, DomTabStops *, int *);
typedef void * (*Cuteqdesigner_internal_NewFormWidgetFormBuilderCall24)(const void *, QObject *, const QString *, int *);
typedef void * (*Cuteqdesigner_internal_NewFormWidgetFormBuilderCall25)(const void *, QObject *, const QString *, int *);
typedef void (*Cuteqdesigner_internal_NewFormWidgetFormBuilderCall26)(const void *, QWidget *, DomWidget *, DomWidget *, int *);
typedef void (*Cuteqdesigner_internal_NewFormWidgetFormBuilderCall27)(const void *, DomUI *, QWidget *, int *);
typedef void * (*Cuteqdesigner_internal_NewFormWidgetFormBuilderCall28)(const void *, QAction *, int *);
typedef void * (*Cuteqdesigner_internal_NewFormWidgetFormBuilderCall29)(const void *, QLayout *, DomLayout *, DomWidget *, int *);
typedef void * (*Cuteqdesigner_internal_NewFormWidgetFormBuilderCall30)(const void *, QLayoutItem *, DomLayout *, DomWidget *, int *);
typedef void * (*Cuteqdesigner_internal_NewFormWidgetFormBuilderCall31)(const void *, QSpacerItem *, DomLayout *, DomWidget *, int *);
typedef void * (*Cuteqdesigner_internal_NewFormWidgetFormBuilderCall32)(const void *, QAction *, int *);
typedef void * (*Cuteqdesigner_internal_NewFormWidgetFormBuilderCall33)(const void *, QActionGroup *, int *);
typedef void * (*Cuteqdesigner_internal_NewFormWidgetFormBuilderCall34)(const void *, int *);
typedef void * (*Cuteqdesigner_internal_NewFormWidgetFormBuilderCall35)(const void *, int *);
typedef void * (*Cuteqdesigner_internal_NewFormWidgetFormBuilderCall36)(const void *, int *);
typedef void * (*Cuteqdesigner_internal_NewFormWidgetFormBuilderCall37)(const void *, int *);
typedef const QList<DomProperty *> * (*Cuteqdesigner_internal_NewFormWidgetFormBuilderCall38)(const void *, QObject *, int *);
typedef bool (*Cuteqdesigner_internal_NewFormWidgetFormBuilderCall39)(const void *, QObject *, const QString *, int *);
typedef void * (*Cuteqdesigner_internal_NewFormWidgetFormBuilderCall40)(const void *, QObject *, const QString *, const QVariant *, int *);
class Cuteqdesigner_internal_NewFormWidgetFormBuilder : public qdesigner_internal::NewFormWidgetFormBuilder {
public:
  using qdesigner_internal::NewFormWidgetFormBuilder::NewFormWidgetFormBuilder;
  void *taken[41] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder19createCustomWidgetsEP16DomCustomWidgets")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18qdesigner_internal20QDesignerFormBuilder12createWidgetEP9DomWidgetP7QWidget")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder6createEP5DomUIP7QWidget")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder9createDomEP7QWidgetP9DomWidgetb")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder6createEP9DomWidgetP7QWidget")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder6createEP9DomLayoutP7QLayoutP7QWidget")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder15createResourcesEP12DomResources")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder12createWidgetERK7QStringP7QWidgetS2_")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder7addItemEP9DomWidgetP7QWidgetS3_")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder7addItemEP13DomLayoutItemP11QLayoutItemP7QLayout")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18qdesigner_internal20QDesignerFormBuilder10nameToIconERK7QStringS3_")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18qdesigner_internal20QDesignerFormBuilder12nameToPixmapERK7QStringS3_")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder15applyPropertiesEP7QObjectRK5QListIP11DomPropertyE")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder13loadExtraInfoEP9DomWidgetP7QWidgetS3_")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder6createEP13DomLayoutItemP7QLayoutP7QWidget")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder6createEP9DomActionP7QObject")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder6createEP14DomActionGroupP7QObject")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder12createLayoutERK7QStringP7QObjectS2_")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder17createConnectionsEP14DomConnectionsP7QWidget")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN12QFormBuilder19updateCustomWidgetsEv")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder4loadEP9QIODeviceP7QWidget")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder4saveEP9QIODeviceP7QWidget")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder13addMenuActionEP7QAction")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder13applyTabStopsEP7QWidgetP11DomTabStops")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder12createActionEP7QObjectRK7QString")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder17createActionGroupEP7QObjectRK7QString")) {
      taken[25] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder13saveExtraInfoEP7QWidgetP9DomWidgetS3_")) {
      taken[26] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder7saveDomEP5DomUIP7QWidget")) {
      taken[27] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder18createActionRefDomEP7QAction")) {
      taken[28] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder9createDomEP7QLayoutP9DomLayoutP9DomWidget")) {
      taken[29] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder9createDomEP11QLayoutItemP9DomLayoutP9DomWidget")) {
      taken[30] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder9createDomEP11QSpacerItemP9DomLayoutP9DomWidget")) {
      taken[31] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder9createDomEP7QAction")) {
      taken[32] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder9createDomEP12QActionGroup")) {
      taken[33] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder15saveConnectionsEv")) {
      taken[34] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder17saveCustomWidgetsEv")) {
      taken[35] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder12saveTabStopsEv")) {
      taken[36] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder13saveResourcesEv")) {
      taken[37] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder17computePropertiesEP7QObject")) {
      taken[38] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK20QAbstractFormBuilder13checkPropertyEP7QObjectRK7QString")) {
      taken[39] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder14createPropertyEP7QObjectRK7QStringRK8QVariant")) {
      taken[40] = call;
      return true;
    }
    return false;
  }

  //  void qdesigner_internal::NewFormWidgetFormBuilder::createCustomWidget
  //      s(DomCustomWidgets *a0)
  void createCustomWidgets(DomCustomWidgets *a0) override {
    if (taken[0]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_NewFormWidgetFormBuilderCall0 cuteCall = reinterpret_cast<Cuteqdesigner_internal_NewFormWidgetFormBuilderCall0>(taken[0]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    qdesigner_internal::NewFormWidgetFormBuilder::createCustomWidgets(a0);
  }

  //  QWidget
  //      *qdesigner_internal::QDesignerFormBuilder::createWidget(DomWidget
  //      *ui_widget, QWidget *parentWidget)
  QWidget *createWidget(
      DomWidget *ui_widget,
      QWidget *parentWidget) override {
    if (taken[1]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_NewFormWidgetFormBuilderCall1 cuteCall = reinterpret_cast<Cuteqdesigner_internal_NewFormWidgetFormBuilderCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, ui_widget, parentWidget, &cuteHandled);
      if (cuteHandled) return static_cast<QWidget *>(cuteGiven);
    }
    return qdesigner_internal::QDesignerFormBuilder::createWidget(ui_widget, parentWidget);
  }

  //  QWidget *qdesigner_internal::QDesignerFormBuilder::create(DomUI *ui,
  //      QWidget *parentWidget)
  QWidget *create(DomUI *ui, QWidget *parentWidget) override {
    if (taken[2]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_NewFormWidgetFormBuilderCall2 cuteCall = reinterpret_cast<Cuteqdesigner_internal_NewFormWidgetFormBuilderCall2>(taken[2]);
      void * cuteGiven = cuteCall(this, ui, parentWidget, &cuteHandled);
      if (cuteHandled) return static_cast<QWidget *>(cuteGiven);
    }
    return qdesigner_internal::QDesignerFormBuilder::create(ui, parentWidget);
  }

  //  DomWidget
  //      *qdesigner_internal::QDesignerFormBuilder::createDom(QWidget
  //      *widget, DomWidget *ui_parentWidget, bool recursive)
  DomWidget *createDom(
      QWidget *widget,
      DomWidget *ui_parentWidget,
      bool recursive) override {
    if (taken[3]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_NewFormWidgetFormBuilderCall3 cuteCall = reinterpret_cast<Cuteqdesigner_internal_NewFormWidgetFormBuilderCall3>(taken[3]);
      void * cuteGiven = cuteCall(this, widget, ui_parentWidget, recursive, &cuteHandled);
      if (cuteHandled) return static_cast<DomWidget *>(cuteGiven);
    }
    return qdesigner_internal::QDesignerFormBuilder::createDom(widget, ui_parentWidget, recursive);
  }

  //  QWidget *qdesigner_internal::QDesignerFormBuilder::create(DomWidget
  //      *ui_widget, QWidget *parentWidget)
  QWidget *create(DomWidget *ui_widget, QWidget *parentWidget) override {
    if (taken[4]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_NewFormWidgetFormBuilderCall4 cuteCall = reinterpret_cast<Cuteqdesigner_internal_NewFormWidgetFormBuilderCall4>(taken[4]);
      void * cuteGiven = cuteCall(this, ui_widget, parentWidget, &cuteHandled);
      if (cuteHandled) return static_cast<QWidget *>(cuteGiven);
    }
    return qdesigner_internal::QDesignerFormBuilder::create(ui_widget, parentWidget);
  }

  //  QLayout *qdesigner_internal::QDesignerFormBuilder::create(DomLayout
  //      *ui_layout, QLayout *layout, QWidget *parentWidget)
  QLayout *create(
      DomLayout *ui_layout,
      QLayout *layout,
      QWidget *parentWidget) override {
    if (taken[5]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_NewFormWidgetFormBuilderCall5 cuteCall = reinterpret_cast<Cuteqdesigner_internal_NewFormWidgetFormBuilderCall5>(taken[5]);
      void * cuteGiven = cuteCall(this, ui_layout, layout, parentWidget, &cuteHandled);
      if (cuteHandled) return static_cast<QLayout *>(cuteGiven);
    }
    return qdesigner_internal::QDesignerFormBuilder::create(ui_layout, layout, parentWidget);
  }

  //  void qdesigner_internal::QDesignerFormBuilder::createResources(DomRes
  //      ources *resources)
  void createResources(DomResources *resources) override {
    if (taken[6]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_NewFormWidgetFormBuilderCall6 cuteCall = reinterpret_cast<Cuteqdesigner_internal_NewFormWidgetFormBuilderCall6>(taken[6]);
      cuteCall(this, resources, &cuteHandled);
      if (cuteHandled) return;
    }
    qdesigner_internal::QDesignerFormBuilder::createResources(resources);
  }

  //  QWidget *qdesigner_internal::QDesignerFormBuilder::createWidget(const
  //      QString &widgetName, QWidget *parentWidget, const QString &name)
  QWidget *createWidget(
      const QString &widgetName,
      QWidget *parentWidget,
      const QString &name) override {
    if (taken[7]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_NewFormWidgetFormBuilderCall7 cuteCall = reinterpret_cast<Cuteqdesigner_internal_NewFormWidgetFormBuilderCall7>(taken[7]);
      void * cuteGiven = cuteCall(this, &widgetName, parentWidget, &name, &cuteHandled);
      if (cuteHandled) return static_cast<QWidget *>(cuteGiven);
    }
    return qdesigner_internal::QDesignerFormBuilder::createWidget(widgetName, parentWidget, name);
  }

  //  bool qdesigner_internal::QDesignerFormBuilder::addItem(DomWidget
  //      *ui_widget, QWidget *widget, QWidget *parentWidget)
  bool addItem(
      DomWidget *ui_widget,
      QWidget *widget,
      QWidget *parentWidget) override {
    if (taken[8]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_NewFormWidgetFormBuilderCall8 cuteCall = reinterpret_cast<Cuteqdesigner_internal_NewFormWidgetFormBuilderCall8>(taken[8]);
      bool cuteGiven = cuteCall(this, ui_widget, widget, parentWidget, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return qdesigner_internal::QDesignerFormBuilder::addItem(ui_widget, widget, parentWidget);
  }

  //  bool qdesigner_internal::QDesignerFormBuilder::addItem(DomLayoutItem
  //      *ui_item, QLayoutItem *item, QLayout *layout)
  bool addItem(
      DomLayoutItem *ui_item,
      QLayoutItem *item,
      QLayout *layout) override {
    if (taken[9]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_NewFormWidgetFormBuilderCall9 cuteCall = reinterpret_cast<Cuteqdesigner_internal_NewFormWidgetFormBuilderCall9>(taken[9]);
      bool cuteGiven = cuteCall(this, ui_item, item, layout, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return qdesigner_internal::QDesignerFormBuilder::addItem(ui_item, item, layout);
  }

  //  QIcon qdesigner_internal::QDesignerFormBuilder::nameToIcon(const
  //      QString &filePath, const QString &qrcPath)
  QIcon nameToIcon(
      const QString &filePath,
      const QString &qrcPath) override {
    if (taken[10]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_NewFormWidgetFormBuilderCall10 cuteCall = reinterpret_cast<Cuteqdesigner_internal_NewFormWidgetFormBuilderCall10>(taken[10]);
      const QIcon * cuteGiven = cuteCall(this, &filePath, &qrcPath, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return qdesigner_internal::QDesignerFormBuilder::nameToIcon(filePath, qrcPath);
  }

  //  QPixmap qdesigner_internal::QDesignerFormBuilder::nameToPixmap(const
  //      QString &filePath, const QString &qrcPath)
  QPixmap nameToPixmap(
      const QString &filePath,
      const QString &qrcPath) override {
    if (taken[11]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_NewFormWidgetFormBuilderCall11 cuteCall = reinterpret_cast<Cuteqdesigner_internal_NewFormWidgetFormBuilderCall11>(taken[11]);
      const QPixmap * cuteGiven = cuteCall(this, &filePath, &qrcPath, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return qdesigner_internal::QDesignerFormBuilder::nameToPixmap(filePath, qrcPath);
  }

  //  void
  //      qdesigner_internal::QDesignerFormBuilder::applyProperties(QObject
  //      *o, const QList<DomProperty *> &properties)
  void applyProperties(
      QObject *o,
      const QList<DomProperty *> &properties) override {
    if (taken[12]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_NewFormWidgetFormBuilderCall12 cuteCall = reinterpret_cast<Cuteqdesigner_internal_NewFormWidgetFormBuilderCall12>(taken[12]);
      cuteCall(this, o, &properties, &cuteHandled);
      if (cuteHandled) return;
    }
    qdesigner_internal::QDesignerFormBuilder::applyProperties(o, properties);
  }

  //  void
  //      qdesigner_internal::QDesignerFormBuilder::loadExtraInfo(DomWidget
  //      *ui_widget, QWidget *widget, QWidget *parentWidget)
  void loadExtraInfo(
      DomWidget *ui_widget,
      QWidget *widget,
      QWidget *parentWidget) override {
    if (taken[13]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_NewFormWidgetFormBuilderCall13 cuteCall = reinterpret_cast<Cuteqdesigner_internal_NewFormWidgetFormBuilderCall13>(taken[13]);
      cuteCall(this, ui_widget, widget, parentWidget, &cuteHandled);
      if (cuteHandled) return;
    }
    qdesigner_internal::QDesignerFormBuilder::loadExtraInfo(ui_widget, widget, parentWidget);
  }

  //  QLayoutItem *QFormBuilder::create(DomLayoutItem *ui_layoutItem,
  //      QLayout *layout, QWidget *parentWidget)
  QLayoutItem *create(
      DomLayoutItem *ui_layoutItem,
      QLayout *layout,
      QWidget *parentWidget) override {
    if (taken[14]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_NewFormWidgetFormBuilderCall14 cuteCall = reinterpret_cast<Cuteqdesigner_internal_NewFormWidgetFormBuilderCall14>(taken[14]);
      void * cuteGiven = cuteCall(this, ui_layoutItem, layout, parentWidget, &cuteHandled);
      if (cuteHandled) return static_cast<QLayoutItem *>(cuteGiven);
    }
    return QFormBuilder::create(ui_layoutItem, layout, parentWidget);
  }

  //  QAction *QFormBuilder::create(DomAction *ui_action, QObject *parent)
  QAction *create(DomAction *ui_action, QObject *parent) override {
    if (taken[15]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_NewFormWidgetFormBuilderCall15 cuteCall = reinterpret_cast<Cuteqdesigner_internal_NewFormWidgetFormBuilderCall15>(taken[15]);
      void * cuteGiven = cuteCall(this, ui_action, parent, &cuteHandled);
      if (cuteHandled) return static_cast<QAction *>(cuteGiven);
    }
    return QFormBuilder::create(ui_action, parent);
  }

  //  QActionGroup *QFormBuilder::create(DomActionGroup *ui_action_group,
  //      QObject *parent)
  QActionGroup *create(
      DomActionGroup *ui_action_group,
      QObject *parent) override {
    if (taken[16]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_NewFormWidgetFormBuilderCall16 cuteCall = reinterpret_cast<Cuteqdesigner_internal_NewFormWidgetFormBuilderCall16>(taken[16]);
      void * cuteGiven = cuteCall(this, ui_action_group, parent, &cuteHandled);
      if (cuteHandled) return static_cast<QActionGroup *>(cuteGiven);
    }
    return QFormBuilder::create(ui_action_group, parent);
  }

  //  QLayout *QFormBuilder::createLayout(const QString &layoutName,
  //      QObject *parent, const QString &name)
  QLayout *createLayout(
      const QString &layoutName,
      QObject *parent,
      const QString &name) override {
    if (taken[17]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_NewFormWidgetFormBuilderCall17 cuteCall = reinterpret_cast<Cuteqdesigner_internal_NewFormWidgetFormBuilderCall17>(taken[17]);
      void * cuteGiven = cuteCall(this, &layoutName, parent, &name, &cuteHandled);
      if (cuteHandled) return static_cast<QLayout *>(cuteGiven);
    }
    return QFormBuilder::createLayout(layoutName, parent, name);
  }

  //  void QFormBuilder::createConnections(DomConnections *connections,
  //      QWidget *widget)
  void createConnections(
      DomConnections *connections,
      QWidget *widget) override {
    if (taken[18]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_NewFormWidgetFormBuilderCall18 cuteCall = reinterpret_cast<Cuteqdesigner_internal_NewFormWidgetFormBuilderCall18>(taken[18]);
      cuteCall(this, connections, widget, &cuteHandled);
      if (cuteHandled) return;
    }
    QFormBuilder::createConnections(connections, widget);
  }

  //  void QFormBuilder::updateCustomWidgets()
  void updateCustomWidgets() override {
    if (taken[19]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_NewFormWidgetFormBuilderCall19 cuteCall = reinterpret_cast<Cuteqdesigner_internal_NewFormWidgetFormBuilderCall19>(taken[19]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QFormBuilder::updateCustomWidgets();
  }

  //  QWidget *QAbstractFormBuilder::load(QIODevice *dev, QWidget
  //      *parentWidget)
  QWidget *load(QIODevice *dev, QWidget *parentWidget) override {
    if (taken[20]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_NewFormWidgetFormBuilderCall20 cuteCall = reinterpret_cast<Cuteqdesigner_internal_NewFormWidgetFormBuilderCall20>(taken[20]);
      void * cuteGiven = cuteCall(this, dev, parentWidget, &cuteHandled);
      if (cuteHandled) return static_cast<QWidget *>(cuteGiven);
    }
    return QAbstractFormBuilder::load(dev, parentWidget);
  }

  //  void QAbstractFormBuilder::save(QIODevice *dev, QWidget *widget)
  void save(QIODevice *dev, QWidget *widget) override {
    if (taken[21]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_NewFormWidgetFormBuilderCall21 cuteCall = reinterpret_cast<Cuteqdesigner_internal_NewFormWidgetFormBuilderCall21>(taken[21]);
      cuteCall(this, dev, widget, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractFormBuilder::save(dev, widget);
  }

  //  void QAbstractFormBuilder::addMenuAction(QAction *action)
  void addMenuAction(QAction *action) override {
    if (taken[22]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_NewFormWidgetFormBuilderCall22 cuteCall = reinterpret_cast<Cuteqdesigner_internal_NewFormWidgetFormBuilderCall22>(taken[22]);
      cuteCall(this, action, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractFormBuilder::addMenuAction(action);
  }

  //  void QAbstractFormBuilder::applyTabStops(QWidget *widget, DomTabStops
  //      *tabStops)
  void applyTabStops(QWidget *widget, DomTabStops *tabStops) override {
    if (taken[23]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_NewFormWidgetFormBuilderCall23 cuteCall = reinterpret_cast<Cuteqdesigner_internal_NewFormWidgetFormBuilderCall23>(taken[23]);
      cuteCall(this, widget, tabStops, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractFormBuilder::applyTabStops(widget, tabStops);
  }

  //  QAction *QAbstractFormBuilder::createAction(QObject *parent, const
  //      QString &name)
  QAction *createAction(QObject *parent, const QString &name) override {
    if (taken[24]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_NewFormWidgetFormBuilderCall24 cuteCall = reinterpret_cast<Cuteqdesigner_internal_NewFormWidgetFormBuilderCall24>(taken[24]);
      void * cuteGiven = cuteCall(this, parent, &name, &cuteHandled);
      if (cuteHandled) return static_cast<QAction *>(cuteGiven);
    }
    return QAbstractFormBuilder::createAction(parent, name);
  }

  //  QActionGroup *QAbstractFormBuilder::createActionGroup(QObject
  //      *parent, const QString &name)
  QActionGroup *createActionGroup(
      QObject *parent,
      const QString &name) override {
    if (taken[25]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_NewFormWidgetFormBuilderCall25 cuteCall = reinterpret_cast<Cuteqdesigner_internal_NewFormWidgetFormBuilderCall25>(taken[25]);
      void * cuteGiven = cuteCall(this, parent, &name, &cuteHandled);
      if (cuteHandled) return static_cast<QActionGroup *>(cuteGiven);
    }
    return QAbstractFormBuilder::createActionGroup(parent, name);
  }

  //  void QAbstractFormBuilder::saveExtraInfo(QWidget *widget, DomWidget
  //      *ui_widget, DomWidget *ui_parentWidget)
  void saveExtraInfo(
      QWidget *widget,
      DomWidget *ui_widget,
      DomWidget *ui_parentWidget) override {
    if (taken[26]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_NewFormWidgetFormBuilderCall26 cuteCall = reinterpret_cast<Cuteqdesigner_internal_NewFormWidgetFormBuilderCall26>(taken[26]);
      cuteCall(this, widget, ui_widget, ui_parentWidget, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractFormBuilder::saveExtraInfo(widget, ui_widget, ui_parentWidget);
  }

  //  void QAbstractFormBuilder::saveDom(DomUI *ui, QWidget *widget)
  void saveDom(DomUI *ui, QWidget *widget) override {
    if (taken[27]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_NewFormWidgetFormBuilderCall27 cuteCall = reinterpret_cast<Cuteqdesigner_internal_NewFormWidgetFormBuilderCall27>(taken[27]);
      cuteCall(this, ui, widget, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractFormBuilder::saveDom(ui, widget);
  }

  //  DomActionRef *QAbstractFormBuilder::createActionRefDom(QAction
  //      *action)
  DomActionRef *createActionRefDom(QAction *action) override {
    if (taken[28]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_NewFormWidgetFormBuilderCall28 cuteCall = reinterpret_cast<Cuteqdesigner_internal_NewFormWidgetFormBuilderCall28>(taken[28]);
      void * cuteGiven = cuteCall(this, action, &cuteHandled);
      if (cuteHandled) return static_cast<DomActionRef *>(cuteGiven);
    }
    return QAbstractFormBuilder::createActionRefDom(action);
  }

  //  DomLayout *QAbstractFormBuilder::createDom(QLayout *layout, DomLayout
  //      *ui_layout, DomWidget *ui_parentWidget)
  DomLayout *createDom(
      QLayout *layout,
      DomLayout *ui_layout,
      DomWidget *ui_parentWidget) override {
    if (taken[29]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_NewFormWidgetFormBuilderCall29 cuteCall = reinterpret_cast<Cuteqdesigner_internal_NewFormWidgetFormBuilderCall29>(taken[29]);
      void * cuteGiven = cuteCall(this, layout, ui_layout, ui_parentWidget, &cuteHandled);
      if (cuteHandled) return static_cast<DomLayout *>(cuteGiven);
    }
    return QAbstractFormBuilder::createDom(layout, ui_layout, ui_parentWidget);
  }

  //  DomLayoutItem *QAbstractFormBuilder::createDom(QLayoutItem *item,
  //      DomLayout *ui_parentLayout, DomWidget *ui_parentWidget)
  DomLayoutItem *createDom(
      QLayoutItem *item,
      DomLayout *ui_parentLayout,
      DomWidget *ui_parentWidget) override {
    if (taken[30]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_NewFormWidgetFormBuilderCall30 cuteCall = reinterpret_cast<Cuteqdesigner_internal_NewFormWidgetFormBuilderCall30>(taken[30]);
      void * cuteGiven = cuteCall(this, item, ui_parentLayout, ui_parentWidget, &cuteHandled);
      if (cuteHandled) return static_cast<DomLayoutItem *>(cuteGiven);
    }
    return QAbstractFormBuilder::createDom(item, ui_parentLayout, ui_parentWidget);
  }

  //  DomSpacer *QAbstractFormBuilder::createDom(QSpacerItem *spacer,
  //      DomLayout *ui_parentLayout, DomWidget *ui_parentWidget)
  DomSpacer *createDom(
      QSpacerItem *spacer,
      DomLayout *ui_parentLayout,
      DomWidget *ui_parentWidget) override {
    if (taken[31]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_NewFormWidgetFormBuilderCall31 cuteCall = reinterpret_cast<Cuteqdesigner_internal_NewFormWidgetFormBuilderCall31>(taken[31]);
      void * cuteGiven = cuteCall(this, spacer, ui_parentLayout, ui_parentWidget, &cuteHandled);
      if (cuteHandled) return static_cast<DomSpacer *>(cuteGiven);
    }
    return QAbstractFormBuilder::createDom(spacer, ui_parentLayout, ui_parentWidget);
  }

  //  DomAction *QAbstractFormBuilder::createDom(QAction *action)
  DomAction *createDom(QAction *action) override {
    if (taken[32]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_NewFormWidgetFormBuilderCall32 cuteCall = reinterpret_cast<Cuteqdesigner_internal_NewFormWidgetFormBuilderCall32>(taken[32]);
      void * cuteGiven = cuteCall(this, action, &cuteHandled);
      if (cuteHandled) return static_cast<DomAction *>(cuteGiven);
    }
    return QAbstractFormBuilder::createDom(action);
  }

  //  DomActionGroup *QAbstractFormBuilder::createDom(QActionGroup
  //      *actionGroup)
  DomActionGroup *createDom(QActionGroup *actionGroup) override {
    if (taken[33]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_NewFormWidgetFormBuilderCall33 cuteCall = reinterpret_cast<Cuteqdesigner_internal_NewFormWidgetFormBuilderCall33>(taken[33]);
      void * cuteGiven = cuteCall(this, actionGroup, &cuteHandled);
      if (cuteHandled) return static_cast<DomActionGroup *>(cuteGiven);
    }
    return QAbstractFormBuilder::createDom(actionGroup);
  }

  //  DomConnections *QAbstractFormBuilder::saveConnections()
  DomConnections *saveConnections() override {
    if (taken[34]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_NewFormWidgetFormBuilderCall34 cuteCall = reinterpret_cast<Cuteqdesigner_internal_NewFormWidgetFormBuilderCall34>(taken[34]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<DomConnections *>(cuteGiven);
    }
    return QAbstractFormBuilder::saveConnections();
  }

  //  DomCustomWidgets *QAbstractFormBuilder::saveCustomWidgets()
  DomCustomWidgets *saveCustomWidgets() override {
    if (taken[35]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_NewFormWidgetFormBuilderCall35 cuteCall = reinterpret_cast<Cuteqdesigner_internal_NewFormWidgetFormBuilderCall35>(taken[35]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<DomCustomWidgets *>(cuteGiven);
    }
    return QAbstractFormBuilder::saveCustomWidgets();
  }

  //  DomTabStops *QAbstractFormBuilder::saveTabStops()
  DomTabStops *saveTabStops() override {
    if (taken[36]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_NewFormWidgetFormBuilderCall36 cuteCall = reinterpret_cast<Cuteqdesigner_internal_NewFormWidgetFormBuilderCall36>(taken[36]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<DomTabStops *>(cuteGiven);
    }
    return QAbstractFormBuilder::saveTabStops();
  }

  //  DomResources *QAbstractFormBuilder::saveResources()
  DomResources *saveResources() override {
    if (taken[37]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_NewFormWidgetFormBuilderCall37 cuteCall = reinterpret_cast<Cuteqdesigner_internal_NewFormWidgetFormBuilderCall37>(taken[37]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<DomResources *>(cuteGiven);
    }
    return QAbstractFormBuilder::saveResources();
  }

  //  QList<DomProperty *> QAbstractFormBuilder::computeProperties(QObject
  //      *obj)
  QList<DomProperty *> computeProperties(QObject *obj) override {
    if (taken[38]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_NewFormWidgetFormBuilderCall38 cuteCall = reinterpret_cast<Cuteqdesigner_internal_NewFormWidgetFormBuilderCall38>(taken[38]);
      const QList<DomProperty *> * cuteGiven = cuteCall(this, obj, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractFormBuilder::computeProperties(obj);
  }

  //  bool QAbstractFormBuilder::checkProperty(QObject *obj, const QString
  //      &prop) const
  bool checkProperty(QObject *obj, const QString &prop) const override {
    if (taken[39]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_NewFormWidgetFormBuilderCall39 cuteCall = reinterpret_cast<Cuteqdesigner_internal_NewFormWidgetFormBuilderCall39>(taken[39]);
      bool cuteGiven = cuteCall(this, obj, &prop, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractFormBuilder::checkProperty(obj, prop);
  }

  //  DomProperty *QAbstractFormBuilder::createProperty(QObject *object,
  //      const QString &propertyName, const QVariant &value)
  DomProperty *createProperty(
      QObject *object,
      const QString &propertyName,
      const QVariant &value) override {
    if (taken[40]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_NewFormWidgetFormBuilderCall40 cuteCall = reinterpret_cast<Cuteqdesigner_internal_NewFormWidgetFormBuilderCall40>(taken[40]);
      void * cuteGiven = cuteCall(this, object, &propertyName, &value, &cuteHandled);
      if (cuteHandled) return static_cast<DomProperty *>(cuteGiven);
    }
    return QAbstractFormBuilder::createProperty(object, propertyName, value);
  }
};

//  qdesigner_internal::NewFormWidgetFormBuilder::NewFormWidgetFormBuilder(QD
//      esignerFormEditorInterface *core, const DeviceProfile &deviceProfile)
extern "C" Q_DECL_EXPORT
qdesigner_internal::NewFormWidgetFormBuilder *ritual_ZN18qdesigner_internal24NewFormWidgetFormBuilderC1EP28QDesignerFormEditorInterfaceRKNS_13DeviceProfileE(
    QDesignerFormEditorInterface *core,
    const qdesigner_internal::DeviceProfile *deviceProfile) {
  return new Cuteqdesigner_internal_NewFormWidgetFormBuilder(
      core,
      *deviceProfile);
}

//  void qdesigner_internal::NewFormWidgetFormBuilder::createCustomWidgets(Do
//      mCustomWidgets *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal24NewFormWidgetFormBuilder19createCustomWidgetsEP16DomCustomWidgets(
    qdesigner_internal::NewFormWidgetFormBuilder *self,
    DomCustomWidgets *a0) {
  self->createCustomWidgets(a0);
}

//  a Python function taken by a
//      Cuteqdesigner_internal_NewFormWidgetFormBuilder, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_qdesigner_internal_NewFormWidgetFormBuilder(
    qdesigner_internal::NewFormWidgetFormBuilder *self,
    const char *key,
    void *call) {
  return static_cast<Cuteqdesigner_internal_NewFormWidgetFormBuilder *>(self)->take(key, call);
}

//  void qdesigner_internal::NewFormWidgetFormBuilder::createCustomWidgets(Do
//      mCustomWidgets *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal24NewFormWidgetFormBuilder19createCustomWidgetsEP16DomCustomWidgets(
    qdesigner_internal::NewFormWidgetFormBuilder *self,
    DomCustomWidgets *a0) {
  static_cast<Ownqdesigner_internal_NewFormWidgetFormBuilder *>(self)->Ownqdesigner_internal_NewFormWidgetFormBuilder::createCustomWidgets(
      a0);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::NewFormWidgetFormBuilder, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_NewFormWidgetFormBuilder() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::NewFormWidgetFormBuilder>());
}
