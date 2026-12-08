//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qsimpleresource_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/qsimpleresource_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qbrush.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <cstring>

//  A qdesigner_internal::QSimpleResource that Python can take functions over in. Every qdesigner_internal::QSimpleResource
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*Cuteqdesigner_internal_QSimpleResourceCall0)(const void *, QIODevice *, QWidget *, int *);
typedef void (*Cuteqdesigner_internal_QSimpleResourceCall1)(const void *, QIODevice *, QWidget *, int *);
typedef void (*Cuteqdesigner_internal_QSimpleResourceCall2)(const void *, DomWidget *, QWidget *, QWidget *, int *);
typedef void * (*Cuteqdesigner_internal_QSimpleResourceCall3)(const void *, DomUI *, QWidget *, int *);
typedef void * (*Cuteqdesigner_internal_QSimpleResourceCall4)(const void *, DomWidget *, QWidget *, int *);
typedef void * (*Cuteqdesigner_internal_QSimpleResourceCall5)(const void *, DomLayout *, QLayout *, QWidget *, int *);
typedef void * (*Cuteqdesigner_internal_QSimpleResourceCall6)(const void *, DomLayoutItem *, QLayout *, QWidget *, int *);
typedef void * (*Cuteqdesigner_internal_QSimpleResourceCall7)(const void *, DomAction *, QObject *, int *);
typedef void * (*Cuteqdesigner_internal_QSimpleResourceCall8)(const void *, DomActionGroup *, QObject *, int *);
typedef void (*Cuteqdesigner_internal_QSimpleResourceCall9)(const void *, QAction *, int *);
typedef void (*Cuteqdesigner_internal_QSimpleResourceCall10)(const void *, QObject *, const QList<DomProperty *> *, int *);
typedef void (*Cuteqdesigner_internal_QSimpleResourceCall11)(const void *, QWidget *, DomTabStops *, int *);
typedef void * (*Cuteqdesigner_internal_QSimpleResourceCall12)(const void *, const QString *, QWidget *, const QString *, int *);
typedef void * (*Cuteqdesigner_internal_QSimpleResourceCall13)(const void *, const QString *, QObject *, const QString *, int *);
typedef void * (*Cuteqdesigner_internal_QSimpleResourceCall14)(const void *, QObject *, const QString *, int *);
typedef void * (*Cuteqdesigner_internal_QSimpleResourceCall15)(const void *, QObject *, const QString *, int *);
typedef void (*Cuteqdesigner_internal_QSimpleResourceCall16)(const void *, DomCustomWidgets *, int *);
typedef void (*Cuteqdesigner_internal_QSimpleResourceCall17)(const void *, DomConnections *, QWidget *, int *);
typedef void (*Cuteqdesigner_internal_QSimpleResourceCall18)(const void *, DomResources *, int *);
typedef bool (*Cuteqdesigner_internal_QSimpleResourceCall19)(const void *, DomLayoutItem *, QLayoutItem *, QLayout *, int *);
typedef bool (*Cuteqdesigner_internal_QSimpleResourceCall20)(const void *, DomWidget *, QWidget *, QWidget *, int *);
typedef void (*Cuteqdesigner_internal_QSimpleResourceCall21)(const void *, QWidget *, DomWidget *, DomWidget *, int *);
typedef void (*Cuteqdesigner_internal_QSimpleResourceCall22)(const void *, DomUI *, QWidget *, int *);
typedef void * (*Cuteqdesigner_internal_QSimpleResourceCall23)(const void *, QAction *, int *);
typedef void * (*Cuteqdesigner_internal_QSimpleResourceCall24)(const void *, QWidget *, DomWidget *, bool, int *);
typedef void * (*Cuteqdesigner_internal_QSimpleResourceCall25)(const void *, QLayout *, DomLayout *, DomWidget *, int *);
typedef void * (*Cuteqdesigner_internal_QSimpleResourceCall26)(const void *, QLayoutItem *, DomLayout *, DomWidget *, int *);
typedef void * (*Cuteqdesigner_internal_QSimpleResourceCall27)(const void *, QSpacerItem *, DomLayout *, DomWidget *, int *);
typedef void * (*Cuteqdesigner_internal_QSimpleResourceCall28)(const void *, QAction *, int *);
typedef void * (*Cuteqdesigner_internal_QSimpleResourceCall29)(const void *, QActionGroup *, int *);
typedef void * (*Cuteqdesigner_internal_QSimpleResourceCall30)(const void *, int *);
typedef void * (*Cuteqdesigner_internal_QSimpleResourceCall31)(const void *, int *);
typedef void * (*Cuteqdesigner_internal_QSimpleResourceCall32)(const void *, int *);
typedef void * (*Cuteqdesigner_internal_QSimpleResourceCall33)(const void *, int *);
typedef const QList<DomProperty *> * (*Cuteqdesigner_internal_QSimpleResourceCall34)(const void *, QObject *, int *);
typedef bool (*Cuteqdesigner_internal_QSimpleResourceCall35)(const void *, QObject *, const QString *, int *);
typedef void * (*Cuteqdesigner_internal_QSimpleResourceCall36)(const void *, QObject *, const QString *, const QVariant *, int *);
typedef void (*Cuteqdesigner_internal_QSimpleResourceCall37)(const void *, DomLayout *, QObject *, int *, int *, int *);
class Cuteqdesigner_internal_QSimpleResource : public qdesigner_internal::QSimpleResource {
public:
  using qdesigner_internal::QSimpleResource::QSimpleResource;
  void *taken[38] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder4loadEP9QIODeviceP7QWidget")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder4saveEP9QIODeviceP7QWidget")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder13loadExtraInfoEP9DomWidgetP7QWidgetS3_")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder6createEP5DomUIP7QWidget")) {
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
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder6createEP13DomLayoutItemP7QLayoutP7QWidget")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder6createEP9DomActionP7QObject")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder6createEP14DomActionGroupP7QObject")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder13addMenuActionEP7QAction")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder15applyPropertiesEP7QObjectRK5QListIP11DomPropertyE")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder13applyTabStopsEP7QWidgetP11DomTabStops")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder12createWidgetERK7QStringP7QWidgetS2_")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder12createLayoutERK7QStringP7QObjectS2_")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder12createActionEP7QObjectRK7QString")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder17createActionGroupEP7QObjectRK7QString")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder19createCustomWidgetsEP16DomCustomWidgets")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder17createConnectionsEP14DomConnectionsP7QWidget")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder15createResourcesEP12DomResources")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder7addItemEP13DomLayoutItemP11QLayoutItemP7QLayout")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder7addItemEP9DomWidgetP7QWidgetS3_")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder13saveExtraInfoEP7QWidgetP9DomWidgetS3_")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder7saveDomEP5DomUIP7QWidget")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder18createActionRefDomEP7QAction")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder9createDomEP7QWidgetP9DomWidgetb")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder9createDomEP7QLayoutP9DomLayoutP9DomWidget")) {
      taken[25] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder9createDomEP11QLayoutItemP9DomLayoutP9DomWidget")) {
      taken[26] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder9createDomEP11QSpacerItemP9DomLayoutP9DomWidget")) {
      taken[27] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder9createDomEP7QAction")) {
      taken[28] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder9createDomEP12QActionGroup")) {
      taken[29] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder15saveConnectionsEv")) {
      taken[30] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder17saveCustomWidgetsEv")) {
      taken[31] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder12saveTabStopsEv")) {
      taken[32] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder13saveResourcesEv")) {
      taken[33] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder17computePropertiesEP7QObject")) {
      taken[34] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK20QAbstractFormBuilder13checkPropertyEP7QObjectRK7QString")) {
      taken[35] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder14createPropertyEP7QObjectRK7QStringRK8QVariant")) {
      taken[36] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractFormBuilder10layoutInfoEP9DomLayoutP7QObjectPiS4_")) {
      taken[37] = call;
      return true;
    }
    return false;
  }

  //  QWidget *QAbstractFormBuilder::load(QIODevice *dev, QWidget
  //      *parentWidget)
  QWidget *load(QIODevice *dev, QWidget *parentWidget) override {
    if (taken[0]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QSimpleResourceCall0 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QSimpleResourceCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, dev, parentWidget, &cuteHandled);
      if (cuteHandled) return static_cast<QWidget *>(cuteGiven);
    }
    return QAbstractFormBuilder::load(dev, parentWidget);
  }

  //  void QAbstractFormBuilder::save(QIODevice *dev, QWidget *widget)
  void save(QIODevice *dev, QWidget *widget) override {
    if (taken[1]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QSimpleResourceCall1 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QSimpleResourceCall1>(taken[1]);
      cuteCall(this, dev, widget, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractFormBuilder::save(dev, widget);
  }

  //  void QAbstractFormBuilder::loadExtraInfo(DomWidget *ui_widget,
  //      QWidget *widget, QWidget *parentWidget)
  void loadExtraInfo(
      DomWidget *ui_widget,
      QWidget *widget,
      QWidget *parentWidget) override {
    if (taken[2]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QSimpleResourceCall2 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QSimpleResourceCall2>(taken[2]);
      cuteCall(this, ui_widget, widget, parentWidget, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractFormBuilder::loadExtraInfo(ui_widget, widget, parentWidget);
  }

  //  QWidget *QAbstractFormBuilder::create(DomUI *ui, QWidget
  //      *parentWidget)
  QWidget *create(DomUI *ui, QWidget *parentWidget) override {
    if (taken[3]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QSimpleResourceCall3 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QSimpleResourceCall3>(taken[3]);
      void * cuteGiven = cuteCall(this, ui, parentWidget, &cuteHandled);
      if (cuteHandled) return static_cast<QWidget *>(cuteGiven);
    }
    return QAbstractFormBuilder::create(ui, parentWidget);
  }

  //  QWidget *QAbstractFormBuilder::create(DomWidget *ui_widget, QWidget
  //      *parentWidget)
  QWidget *create(DomWidget *ui_widget, QWidget *parentWidget) override {
    if (taken[4]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QSimpleResourceCall4 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QSimpleResourceCall4>(taken[4]);
      void * cuteGiven = cuteCall(this, ui_widget, parentWidget, &cuteHandled);
      if (cuteHandled) return static_cast<QWidget *>(cuteGiven);
    }
    return QAbstractFormBuilder::create(ui_widget, parentWidget);
  }

  //  QLayout *QAbstractFormBuilder::create(DomLayout *ui_layout, QLayout
  //      *layout, QWidget *parentWidget)
  QLayout *create(
      DomLayout *ui_layout,
      QLayout *layout,
      QWidget *parentWidget) override {
    if (taken[5]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QSimpleResourceCall5 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QSimpleResourceCall5>(taken[5]);
      void * cuteGiven = cuteCall(this, ui_layout, layout, parentWidget, &cuteHandled);
      if (cuteHandled) return static_cast<QLayout *>(cuteGiven);
    }
    return QAbstractFormBuilder::create(ui_layout, layout, parentWidget);
  }

  //  QLayoutItem *QAbstractFormBuilder::create(DomLayoutItem
  //      *ui_layoutItem, QLayout *layout, QWidget *parentWidget)
  QLayoutItem *create(
      DomLayoutItem *ui_layoutItem,
      QLayout *layout,
      QWidget *parentWidget) override {
    if (taken[6]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QSimpleResourceCall6 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QSimpleResourceCall6>(taken[6]);
      void * cuteGiven = cuteCall(this, ui_layoutItem, layout, parentWidget, &cuteHandled);
      if (cuteHandled) return static_cast<QLayoutItem *>(cuteGiven);
    }
    return QAbstractFormBuilder::create(ui_layoutItem, layout, parentWidget);
  }

  //  QAction *QAbstractFormBuilder::create(DomAction *ui_action, QObject
  //      *parent)
  QAction *create(DomAction *ui_action, QObject *parent) override {
    if (taken[7]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QSimpleResourceCall7 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QSimpleResourceCall7>(taken[7]);
      void * cuteGiven = cuteCall(this, ui_action, parent, &cuteHandled);
      if (cuteHandled) return static_cast<QAction *>(cuteGiven);
    }
    return QAbstractFormBuilder::create(ui_action, parent);
  }

  //  QActionGroup *QAbstractFormBuilder::create(DomActionGroup
  //      *ui_action_group, QObject *parent)
  QActionGroup *create(
      DomActionGroup *ui_action_group,
      QObject *parent) override {
    if (taken[8]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QSimpleResourceCall8 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QSimpleResourceCall8>(taken[8]);
      void * cuteGiven = cuteCall(this, ui_action_group, parent, &cuteHandled);
      if (cuteHandled) return static_cast<QActionGroup *>(cuteGiven);
    }
    return QAbstractFormBuilder::create(ui_action_group, parent);
  }

  //  void QAbstractFormBuilder::addMenuAction(QAction *action)
  void addMenuAction(QAction *action) override {
    if (taken[9]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QSimpleResourceCall9 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QSimpleResourceCall9>(taken[9]);
      cuteCall(this, action, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractFormBuilder::addMenuAction(action);
  }

  //  void QAbstractFormBuilder::applyProperties(QObject *o, const
  //      QList<DomProperty *> &properties)
  void applyProperties(
      QObject *o,
      const QList<DomProperty *> &properties) override {
    if (taken[10]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QSimpleResourceCall10 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QSimpleResourceCall10>(taken[10]);
      cuteCall(this, o, &properties, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractFormBuilder::applyProperties(o, properties);
  }

  //  void QAbstractFormBuilder::applyTabStops(QWidget *widget, DomTabStops
  //      *tabStops)
  void applyTabStops(QWidget *widget, DomTabStops *tabStops) override {
    if (taken[11]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QSimpleResourceCall11 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QSimpleResourceCall11>(taken[11]);
      cuteCall(this, widget, tabStops, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractFormBuilder::applyTabStops(widget, tabStops);
  }

  //  QWidget *QAbstractFormBuilder::createWidget(const QString
  //      &widgetName, QWidget *parentWidget, const QString &name)
  QWidget *createWidget(
      const QString &widgetName,
      QWidget *parentWidget,
      const QString &name) override {
    if (taken[12]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QSimpleResourceCall12 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QSimpleResourceCall12>(taken[12]);
      void * cuteGiven = cuteCall(this, &widgetName, parentWidget, &name, &cuteHandled);
      if (cuteHandled) return static_cast<QWidget *>(cuteGiven);
    }
    return QAbstractFormBuilder::createWidget(widgetName, parentWidget, name);
  }

  //  QLayout *QAbstractFormBuilder::createLayout(const QString
  //      &layoutName, QObject *parent, const QString &name)
  QLayout *createLayout(
      const QString &layoutName,
      QObject *parent,
      const QString &name) override {
    if (taken[13]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QSimpleResourceCall13 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QSimpleResourceCall13>(taken[13]);
      void * cuteGiven = cuteCall(this, &layoutName, parent, &name, &cuteHandled);
      if (cuteHandled) return static_cast<QLayout *>(cuteGiven);
    }
    return QAbstractFormBuilder::createLayout(layoutName, parent, name);
  }

  //  QAction *QAbstractFormBuilder::createAction(QObject *parent, const
  //      QString &name)
  QAction *createAction(QObject *parent, const QString &name) override {
    if (taken[14]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QSimpleResourceCall14 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QSimpleResourceCall14>(taken[14]);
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
    if (taken[15]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QSimpleResourceCall15 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QSimpleResourceCall15>(taken[15]);
      void * cuteGiven = cuteCall(this, parent, &name, &cuteHandled);
      if (cuteHandled) return static_cast<QActionGroup *>(cuteGiven);
    }
    return QAbstractFormBuilder::createActionGroup(parent, name);
  }

  //  void QAbstractFormBuilder::createCustomWidgets(DomCustomWidgets *a0)
  void createCustomWidgets(DomCustomWidgets *a0) override {
    if (taken[16]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QSimpleResourceCall16 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QSimpleResourceCall16>(taken[16]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractFormBuilder::createCustomWidgets(a0);
  }

  //  void QAbstractFormBuilder::createConnections(DomConnections *a0,
  //      QWidget *a1)
  void createConnections(DomConnections *a0, QWidget *a1) override {
    if (taken[17]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QSimpleResourceCall17 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QSimpleResourceCall17>(taken[17]);
      cuteCall(this, a0, a1, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractFormBuilder::createConnections(a0, a1);
  }

  //  void QAbstractFormBuilder::createResources(DomResources *a0)
  void createResources(DomResources *a0) override {
    if (taken[18]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QSimpleResourceCall18 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QSimpleResourceCall18>(taken[18]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractFormBuilder::createResources(a0);
  }

  //  bool QAbstractFormBuilder::addItem(DomLayoutItem *ui_item,
  //      QLayoutItem *item, QLayout *layout)
  bool addItem(
      DomLayoutItem *ui_item,
      QLayoutItem *item,
      QLayout *layout) override {
    if (taken[19]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QSimpleResourceCall19 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QSimpleResourceCall19>(taken[19]);
      bool cuteGiven = cuteCall(this, ui_item, item, layout, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractFormBuilder::addItem(ui_item, item, layout);
  }

  //  bool QAbstractFormBuilder::addItem(DomWidget *ui_widget, QWidget
  //      *widget, QWidget *parentWidget)
  bool addItem(
      DomWidget *ui_widget,
      QWidget *widget,
      QWidget *parentWidget) override {
    if (taken[20]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QSimpleResourceCall20 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QSimpleResourceCall20>(taken[20]);
      bool cuteGiven = cuteCall(this, ui_widget, widget, parentWidget, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractFormBuilder::addItem(ui_widget, widget, parentWidget);
  }

  //  void QAbstractFormBuilder::saveExtraInfo(QWidget *widget, DomWidget
  //      *ui_widget, DomWidget *ui_parentWidget)
  void saveExtraInfo(
      QWidget *widget,
      DomWidget *ui_widget,
      DomWidget *ui_parentWidget) override {
    if (taken[21]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QSimpleResourceCall21 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QSimpleResourceCall21>(taken[21]);
      cuteCall(this, widget, ui_widget, ui_parentWidget, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractFormBuilder::saveExtraInfo(widget, ui_widget, ui_parentWidget);
  }

  //  void QAbstractFormBuilder::saveDom(DomUI *ui, QWidget *widget)
  void saveDom(DomUI *ui, QWidget *widget) override {
    if (taken[22]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QSimpleResourceCall22 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QSimpleResourceCall22>(taken[22]);
      cuteCall(this, ui, widget, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractFormBuilder::saveDom(ui, widget);
  }

  //  DomActionRef *QAbstractFormBuilder::createActionRefDom(QAction
  //      *action)
  DomActionRef *createActionRefDom(QAction *action) override {
    if (taken[23]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QSimpleResourceCall23 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QSimpleResourceCall23>(taken[23]);
      void * cuteGiven = cuteCall(this, action, &cuteHandled);
      if (cuteHandled) return static_cast<DomActionRef *>(cuteGiven);
    }
    return QAbstractFormBuilder::createActionRefDom(action);
  }

  //  DomWidget *QAbstractFormBuilder::createDom(QWidget *widget, DomWidget
  //      *ui_parentWidget, bool recursive)
  DomWidget *createDom(
      QWidget *widget,
      DomWidget *ui_parentWidget,
      bool recursive) override {
    if (taken[24]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QSimpleResourceCall24 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QSimpleResourceCall24>(taken[24]);
      void * cuteGiven = cuteCall(this, widget, ui_parentWidget, recursive, &cuteHandled);
      if (cuteHandled) return static_cast<DomWidget *>(cuteGiven);
    }
    return QAbstractFormBuilder::createDom(widget, ui_parentWidget, recursive);
  }

  //  DomLayout *QAbstractFormBuilder::createDom(QLayout *layout, DomLayout
  //      *ui_layout, DomWidget *ui_parentWidget)
  DomLayout *createDom(
      QLayout *layout,
      DomLayout *ui_layout,
      DomWidget *ui_parentWidget) override {
    if (taken[25]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QSimpleResourceCall25 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QSimpleResourceCall25>(taken[25]);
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
    if (taken[26]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QSimpleResourceCall26 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QSimpleResourceCall26>(taken[26]);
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
    if (taken[27]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QSimpleResourceCall27 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QSimpleResourceCall27>(taken[27]);
      void * cuteGiven = cuteCall(this, spacer, ui_parentLayout, ui_parentWidget, &cuteHandled);
      if (cuteHandled) return static_cast<DomSpacer *>(cuteGiven);
    }
    return QAbstractFormBuilder::createDom(spacer, ui_parentLayout, ui_parentWidget);
  }

  //  DomAction *QAbstractFormBuilder::createDom(QAction *action)
  DomAction *createDom(QAction *action) override {
    if (taken[28]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QSimpleResourceCall28 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QSimpleResourceCall28>(taken[28]);
      void * cuteGiven = cuteCall(this, action, &cuteHandled);
      if (cuteHandled) return static_cast<DomAction *>(cuteGiven);
    }
    return QAbstractFormBuilder::createDom(action);
  }

  //  DomActionGroup *QAbstractFormBuilder::createDom(QActionGroup
  //      *actionGroup)
  DomActionGroup *createDom(QActionGroup *actionGroup) override {
    if (taken[29]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QSimpleResourceCall29 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QSimpleResourceCall29>(taken[29]);
      void * cuteGiven = cuteCall(this, actionGroup, &cuteHandled);
      if (cuteHandled) return static_cast<DomActionGroup *>(cuteGiven);
    }
    return QAbstractFormBuilder::createDom(actionGroup);
  }

  //  DomConnections *QAbstractFormBuilder::saveConnections()
  DomConnections *saveConnections() override {
    if (taken[30]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QSimpleResourceCall30 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QSimpleResourceCall30>(taken[30]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<DomConnections *>(cuteGiven);
    }
    return QAbstractFormBuilder::saveConnections();
  }

  //  DomCustomWidgets *QAbstractFormBuilder::saveCustomWidgets()
  DomCustomWidgets *saveCustomWidgets() override {
    if (taken[31]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QSimpleResourceCall31 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QSimpleResourceCall31>(taken[31]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<DomCustomWidgets *>(cuteGiven);
    }
    return QAbstractFormBuilder::saveCustomWidgets();
  }

  //  DomTabStops *QAbstractFormBuilder::saveTabStops()
  DomTabStops *saveTabStops() override {
    if (taken[32]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QSimpleResourceCall32 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QSimpleResourceCall32>(taken[32]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<DomTabStops *>(cuteGiven);
    }
    return QAbstractFormBuilder::saveTabStops();
  }

  //  DomResources *QAbstractFormBuilder::saveResources()
  DomResources *saveResources() override {
    if (taken[33]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QSimpleResourceCall33 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QSimpleResourceCall33>(taken[33]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<DomResources *>(cuteGiven);
    }
    return QAbstractFormBuilder::saveResources();
  }

  //  QList<DomProperty *> QAbstractFormBuilder::computeProperties(QObject
  //      *obj)
  QList<DomProperty *> computeProperties(QObject *obj) override {
    if (taken[34]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QSimpleResourceCall34 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QSimpleResourceCall34>(taken[34]);
      const QList<DomProperty *> * cuteGiven = cuteCall(this, obj, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractFormBuilder::computeProperties(obj);
  }

  //  bool QAbstractFormBuilder::checkProperty(QObject *obj, const QString
  //      &prop) const
  bool checkProperty(QObject *obj, const QString &prop) const override {
    if (taken[35]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QSimpleResourceCall35 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QSimpleResourceCall35>(taken[35]);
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
    if (taken[36]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QSimpleResourceCall36 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QSimpleResourceCall36>(taken[36]);
      void * cuteGiven = cuteCall(this, object, &propertyName, &value, &cuteHandled);
      if (cuteHandled) return static_cast<DomProperty *>(cuteGiven);
    }
    return QAbstractFormBuilder::createProperty(object, propertyName, value);
  }

  //  void QAbstractFormBuilder::layoutInfo(DomLayout *layout, QObject
  //      *parent, int *margin, int *spacing)
  void layoutInfo(
      DomLayout *layout,
      QObject *parent,
      int *margin,
      int *spacing) override {
    if (taken[37]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QSimpleResourceCall37 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QSimpleResourceCall37>(taken[37]);
      cuteCall(this, layout, parent, margin, spacing, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractFormBuilder::layoutInfo(layout, parent, margin, spacing);
  }
};

//  qdesigner_internal::QSimpleResource::QSimpleResource(QDesignerFormEditorI
//      nterface *core)
extern "C" Q_DECL_EXPORT
qdesigner_internal::QSimpleResource *ritual_ZN18qdesigner_internal15QSimpleResourceC1EP28QDesignerFormEditorInterface(
    QDesignerFormEditorInterface *core) {
  return new Cuteqdesigner_internal_QSimpleResource(core);
}

//  qdesigner_internal::QSimpleResource::~QSimpleResource()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal15QSimpleResourceD1Ev(
    qdesigner_internal::QSimpleResource *self) {
  delete self;
}

//  QBrush qdesigner_internal::QSimpleResource::setupBrush(DomBrush *brush)
extern "C" Q_DECL_EXPORT
QBrush *ritual_ZN18qdesigner_internal15QSimpleResource10setupBrushEP8DomBrush(
    qdesigner_internal::QSimpleResource *self,
    DomBrush *brush) {
  return new QBrush(self->setupBrush(brush));
}

//  DomBrush *qdesigner_internal::QSimpleResource::saveBrush(const QBrush
//      &brush)
extern "C" Q_DECL_EXPORT
DomBrush *ritual_ZN18qdesigner_internal15QSimpleResource9saveBrushERK6QBrush(
    qdesigner_internal::QSimpleResource *self,
    const QBrush *brush) {
  return self->saveBrush(*brush);
}

//  QDesignerFormEditorInterface *qdesigner_internal::QSimpleResource::core()
//      const
extern "C" Q_DECL_EXPORT
QDesignerFormEditorInterface *ritual_ZNK18qdesigner_internal15QSimpleResource4coreEv(
    const qdesigner_internal::QSimpleResource *self) {
  return self->core();
}

//  void qdesigner_internal::QSimpleResource::addExtensionDataToDOM(QAbstract
//      FormBuilder *afb, QDesignerFormEditorInterface *core, DomWidget
//      *ui_widget, QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal15QSimpleResource21addExtensionDataToDOMEP20QAbstractFormBuilderP28QDesignerFormEditorInterfaceP9DomWidgetP7QWidget(
    QAbstractFormBuilder *afb,
    QDesignerFormEditorInterface *core,
    DomWidget *ui_widget,
    QWidget *widget) {
  qdesigner_internal::QSimpleResource::addExtensionDataToDOM(
      afb,
      core,
      ui_widget,
      widget);
}

//  void qdesigner_internal::QSimpleResource::applyExtensionDataFromDOM(QAbst
//      ractFormBuilder *afb, QDesignerFormEditorInterface *core, DomWidget
//      *ui_widget, QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal15QSimpleResource25applyExtensionDataFromDOMEP20QAbstractFormBuilderP28QDesignerFormEditorInterfaceP9DomWidgetP7QWidget(
    QAbstractFormBuilder *afb,
    QDesignerFormEditorInterface *core,
    DomWidget *ui_widget,
    QWidget *widget) {
  qdesigner_internal::QSimpleResource::applyExtensionDataFromDOM(
      afb,
      core,
      ui_widget,
      widget);
}

//  QString qdesigner_internal::QSimpleResource::customWidgetScript(QDesigner
//      FormEditorInterface *core, QObject *object)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18qdesigner_internal15QSimpleResource18customWidgetScriptEP28QDesignerFormEditorInterfaceP7QObject(
    QDesignerFormEditorInterface *core,
    QObject *object) {
  return new QString(
      qdesigner_internal::QSimpleResource::customWidgetScript(
          core,
          object));
}

//  QString qdesigner_internal::QSimpleResource::customWidgetScript(QDesigner
//      FormEditorInterface *core, const QString &className)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18qdesigner_internal15QSimpleResource18customWidgetScriptEP28QDesignerFormEditorInterfaceRK7QString(
    QDesignerFormEditorInterface *core,
    const QString *className) {
  return new QString(
      qdesigner_internal::QSimpleResource::customWidgetScript(
          core,
          *className));
}

//  bool qdesigner_internal::QSimpleResource::hasCustomWidgetScript(QDesigner
//      FormEditorInterface *core, QObject *object)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internal15QSimpleResource21hasCustomWidgetScriptEP28QDesignerFormEditorInterfaceP7QObject(
    QDesignerFormEditorInterface *core,
    QObject *object) {
  return qdesigner_internal::QSimpleResource::hasCustomWidgetScript(
      core,
      object);
}

//  void qdesigner_internal::QSimpleResource::handleDomCustomWidgets(const
//      QDesignerFormEditorInterface *core, const DomCustomWidgets
//      *dom_custom_widgets)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal15QSimpleResource22handleDomCustomWidgetsEPK28QDesignerFormEditorInterfacePK16DomCustomWidgets(
    const QDesignerFormEditorInterface *core,
    const DomCustomWidgets *dom_custom_widgets) {
  qdesigner_internal::QSimpleResource::handleDomCustomWidgets(
      core,
      dom_custom_widgets);
}

//  bool qdesigner_internal::QSimpleResource::addFakeMethods(const DomSlots
//      *domSlots, QStringList &fakeSlots, QStringList &fakeSignals)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internal15QSimpleResource14addFakeMethodsEPK8DomSlotsR5QListI7QStringES7_(
    const DomSlots *domSlots,
    QStringList *fakeSlots,
    QStringList *fakeSignals) {
  return qdesigner_internal::QSimpleResource::addFakeMethods(
      domSlots,
      *fakeSlots,
      *fakeSignals);
}

//  void qdesigner_internal::QSimpleResource::addCustomWidgetsToWidgetDatabas
//      e(const QDesignerFormEditorInterface *core, QList<DomCustomWidget *>
//      &custom_widget_list)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal15QSimpleResource32addCustomWidgetsToWidgetDatabaseEPK28QDesignerFormEditorInterfaceR5QListIP15DomCustomWidgetE(
    const QDesignerFormEditorInterface *core,
    QList<DomCustomWidget *> *custom_widget_list) {
  qdesigner_internal::QSimpleResource::addCustomWidgetsToWidgetDatabase(
      core,
      *custom_widget_list);
}

//  void
//      qdesigner_internal::QSimpleResource::addFakeMethodsToWidgetDataBase(c
//      onst DomCustomWidget *domCustomWidget, WidgetDataBaseItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal15QSimpleResource30addFakeMethodsToWidgetDataBaseEPK15DomCustomWidgetPNS_18WidgetDataBaseItemE(
    const DomCustomWidget *domCustomWidget,
    qdesigner_internal::WidgetDataBaseItem *item) {
  qdesigner_internal::QSimpleResource::addFakeMethodsToWidgetDataBase(
      domCustomWidget,
      item);
}

//  a Python function taken by a Cuteqdesigner_internal_QSimpleResource, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_qdesigner_internal_QSimpleResource(
    qdesigner_internal::QSimpleResource *self,
    const char *key,
    void *call) {
  return static_cast<Cuteqdesigner_internal_QSimpleResource *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QDesignerFormEditorInterface *
//      qdesigner_internal::QSimpleResource::m_core
extern "C" Q_DECL_EXPORT
QDesignerFormEditorInterface *ritual_get_18qdesigner_internal15QSimpleResource6m_core(
    qdesigner_internal::QSimpleResource *self) {
  return self->m_core;
}

//  writes the data member QDesignerFormEditorInterface *
//      qdesigner_internal::QSimpleResource::m_core
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal15QSimpleResource6m_core(
    qdesigner_internal::QSimpleResource *self,
    QDesignerFormEditorInterface *value) {
  self->m_core = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::QSimpleResource, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_QSimpleResource() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::QSimpleResource>());
}
