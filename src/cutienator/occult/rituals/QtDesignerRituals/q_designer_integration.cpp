//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/abstractintegration.h, Qt 6.12.0. Changes made here are lost.
#include <QtDesigner/abstractintegration.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QDesignerIntegration that Python can take functions over in. Every QDesignerIntegration
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef QString * (*CuteQDesignerIntegrationCall0)(const void *, int *);
typedef void (*CuteQDesignerIntegrationCall1)(const void *, const QString *, int *);
typedef bool (*CuteQDesignerIntegrationCall2)(const void *, int *);
typedef void (*CuteQDesignerIntegrationCall3)(const void *, bool, int *);
typedef int (*CuteQDesignerIntegrationCall4)(const void *, int *);
typedef void (*CuteQDesignerIntegrationCall5)(const void *, int, int *);
typedef int (*CuteQDesignerIntegrationCall6)(const void *, int *);
typedef void (*CuteQDesignerIntegrationCall7)(const void *, int, int *);
typedef void * (*CuteQDesignerIntegrationCall8)(const void *, QWidget *, int *);
typedef void * (*CuteQDesignerIntegrationCall9)(const void *, QWidget *, int *);
typedef QString * (*CuteQDesignerIntegrationCall10)(const void *, int *);
typedef void (*CuteQDesignerIntegrationCall11)(const void *, const QString *, const QVariant *, bool, int *);
typedef void (*CuteQDesignerIntegrationCall12)(const void *, const QString *, const QVariant *, int *);
typedef void (*CuteQDesignerIntegrationCall13)(const void *, const QString *, int *);
typedef void (*CuteQDesignerIntegrationCall14)(const void *, const QString *, const QVariant *, int *);
typedef void (*CuteQDesignerIntegrationCall15)(const void *, const QString *, int *);
typedef void (*CuteQDesignerIntegrationCall16)(const void *, QDesignerFormWindowInterface *, int *);
typedef void (*CuteQDesignerIntegrationCall17)(const void *, QDesignerFormWindowInterface *, int *);
typedef void (*CuteQDesignerIntegrationCall18)(const void *, int *);
typedef void (*CuteQDesignerIntegrationCall19)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDesignerIntegrationCall20)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDesignerIntegrationCall21)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerIntegrationCall22)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerIntegrationCall23)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerIntegrationCall24)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerIntegrationCall25)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerIntegrationCall26)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQDesignerIntegration : public QDesignerIntegration {
public:
  using QDesignerIntegration::QDesignerIntegration;
  void *taken[27] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK29QDesignerIntegrationInterface12headerSuffixEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN29QDesignerIntegrationInterface15setHeaderSuffixERK7QString")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK29QDesignerIntegrationInterface17isHeaderLowercaseEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN29QDesignerIntegrationInterface18setHeaderLowercaseEb")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK29QDesignerIntegrationInterface8featuresEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN29QDesignerIntegrationInterface11setFeaturesE6QFlagsINS_11FeatureFlagEE")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK29QDesignerIntegrationInterface28resourceFileWatcherBehaviourEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN29QDesignerIntegrationInterface31setResourceFileWatcherBehaviourENS_28ResourceFileWatcherBehaviourE")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK29QDesignerIntegrationInterface15containerWindowEP7QWidget")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN29QDesignerIntegrationInterface21createResourceBrowserEP7QWidget")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK29QDesignerIntegrationInterface13contextHelpIdEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN29QDesignerIntegrationInterface14updatePropertyERK7QStringRK8QVariantb")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN29QDesignerIntegrationInterface14updatePropertyERK7QStringRK8QVariant")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN29QDesignerIntegrationInterface13resetPropertyERK7QString")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN29QDesignerIntegrationInterface18addDynamicPropertyERK7QStringRK8QVariant")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN29QDesignerIntegrationInterface21removeDynamicPropertyERK7QString")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN29QDesignerIntegrationInterface22updateActiveFormWindowEP28QDesignerFormWindowInterface")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN29QDesignerIntegrationInterface15setupFormWindowEP28QDesignerFormWindowInterface")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN29QDesignerIntegrationInterface15updateSelectionEv")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN29QDesignerIntegrationInterface25updateCustomWidgetPluginsEv")) {
      taken[19] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[20] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[21] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[22] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[23] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[24] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[25] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[26] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  QString QDesignerIntegration::headerSuffix() const
  QString headerSuffix() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQDesignerIntegrationCall0 cuteCall = reinterpret_cast<CuteQDesignerIntegrationCall0>(taken[0]);
      QString * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QDesignerIntegration::headerSuffix();
  }

  //  void QDesignerIntegration::setHeaderSuffix(const QString
  //      &headerSuffix)
  void setHeaderSuffix(const QString &headerSuffix) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQDesignerIntegrationCall1 cuteCall = reinterpret_cast<CuteQDesignerIntegrationCall1>(taken[1]);
      cuteCall(this, &headerSuffix, &cuteHandled);
      if (cuteHandled) return;
    }
    QDesignerIntegration::setHeaderSuffix(headerSuffix);
  }

  //  bool QDesignerIntegration::isHeaderLowercase() const
  bool isHeaderLowercase() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQDesignerIntegrationCall2 cuteCall = reinterpret_cast<CuteQDesignerIntegrationCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QDesignerIntegration::isHeaderLowercase();
  }

  //  void QDesignerIntegration::setHeaderLowercase(bool headerLowerCase)
  void setHeaderLowercase(bool headerLowerCase) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQDesignerIntegrationCall3 cuteCall = reinterpret_cast<CuteQDesignerIntegrationCall3>(taken[3]);
      cuteCall(this, headerLowerCase, &cuteHandled);
      if (cuteHandled) return;
    }
    QDesignerIntegration::setHeaderLowercase(headerLowerCase);
  }

  //  Feature QDesignerIntegration::features() const
  QDesignerIntegrationInterface::Feature features() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQDesignerIntegrationCall4 cuteCall = reinterpret_cast<CuteQDesignerIntegrationCall4>(taken[4]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<QDesignerIntegrationInterface::FeatureFlag>::fromInt(cuteGiven);
    }
    return QDesignerIntegration::features();
  }

  //  void QDesignerIntegration::setFeatures(Feature f)
  void setFeatures(QDesignerIntegrationInterface::Feature f) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQDesignerIntegrationCall5 cuteCall = reinterpret_cast<CuteQDesignerIntegrationCall5>(taken[5]);
      cuteCall(this, static_cast<int>(f.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
    QDesignerIntegration::setFeatures(f);
  }

  //  ResourceFileWatcherBehaviour
  //      QDesignerIntegration::resourceFileWatcherBehaviour() const
  QDesignerIntegrationInterface::ResourceFileWatcherBehaviour resourceFileWatcherBehaviour() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQDesignerIntegrationCall6 cuteCall = reinterpret_cast<CuteQDesignerIntegrationCall6>(taken[6]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QDesignerIntegrationInterface::ResourceFileWatcherBehaviour>(cuteGiven);
    }
    return QDesignerIntegration::resourceFileWatcherBehaviour();
  }

  //  void QDesignerIntegration::setResourceFileWatcherBehaviour(ResourceFi
  //      leWatcherBehaviour behaviour)
  void setResourceFileWatcherBehaviour(
      QDesignerIntegrationInterface::ResourceFileWatcherBehaviour behaviour) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQDesignerIntegrationCall7 cuteCall = reinterpret_cast<CuteQDesignerIntegrationCall7>(taken[7]);
      cuteCall(this, static_cast<int>(behaviour), &cuteHandled);
      if (cuteHandled) return;
    }
    QDesignerIntegration::setResourceFileWatcherBehaviour(behaviour);
  }

  //  QWidget *QDesignerIntegration::containerWindow(QWidget *widget) const
  QWidget *containerWindow(QWidget *widget) const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQDesignerIntegrationCall8 cuteCall = reinterpret_cast<CuteQDesignerIntegrationCall8>(taken[8]);
      void * cuteGiven = cuteCall(this, widget, &cuteHandled);
      if (cuteHandled) return static_cast<QWidget *>(cuteGiven);
    }
    return QDesignerIntegration::containerWindow(widget);
  }

  //  QDesignerResourceBrowserInterface
  //      *QDesignerIntegration::createResourceBrowser(QWidget *parent)
  QDesignerResourceBrowserInterface *createResourceBrowser(
      QWidget *parent) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQDesignerIntegrationCall9 cuteCall = reinterpret_cast<CuteQDesignerIntegrationCall9>(taken[9]);
      void * cuteGiven = cuteCall(this, parent, &cuteHandled);
      if (cuteHandled) return static_cast<QDesignerResourceBrowserInterface *>(cuteGiven);
    }
    return QDesignerIntegration::createResourceBrowser(parent);
  }

  //  QString QDesignerIntegration::contextHelpId() const
  QString contextHelpId() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQDesignerIntegrationCall10 cuteCall = reinterpret_cast<CuteQDesignerIntegrationCall10>(taken[10]);
      QString * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QDesignerIntegration::contextHelpId();
  }

  //  void QDesignerIntegration::updateProperty(const QString &name, const
  //      QVariant &value, bool enableSubPropertyHandling)
  void updateProperty(
      const QString &name,
      const QVariant &value,
      bool enableSubPropertyHandling) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQDesignerIntegrationCall11 cuteCall = reinterpret_cast<CuteQDesignerIntegrationCall11>(taken[11]);
      cuteCall(this, &name, &value, enableSubPropertyHandling, &cuteHandled);
      if (cuteHandled) return;
    }
    QDesignerIntegration::updateProperty(name, value, enableSubPropertyHandling);
  }

  //  void QDesignerIntegration::updateProperty(const QString &name, const
  //      QVariant &value)
  void updateProperty(const QString &name, const QVariant &value) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQDesignerIntegrationCall12 cuteCall = reinterpret_cast<CuteQDesignerIntegrationCall12>(taken[12]);
      cuteCall(this, &name, &value, &cuteHandled);
      if (cuteHandled) return;
    }
    QDesignerIntegration::updateProperty(name, value);
  }

  //  void QDesignerIntegration::resetProperty(const QString &name)
  void resetProperty(const QString &name) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQDesignerIntegrationCall13 cuteCall = reinterpret_cast<CuteQDesignerIntegrationCall13>(taken[13]);
      cuteCall(this, &name, &cuteHandled);
      if (cuteHandled) return;
    }
    QDesignerIntegration::resetProperty(name);
  }

  //  void QDesignerIntegration::addDynamicProperty(const QString &name,
  //      const QVariant &value)
  void addDynamicProperty(
      const QString &name,
      const QVariant &value) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQDesignerIntegrationCall14 cuteCall = reinterpret_cast<CuteQDesignerIntegrationCall14>(taken[14]);
      cuteCall(this, &name, &value, &cuteHandled);
      if (cuteHandled) return;
    }
    QDesignerIntegration::addDynamicProperty(name, value);
  }

  //  void QDesignerIntegration::removeDynamicProperty(const QString &name)
  void removeDynamicProperty(const QString &name) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQDesignerIntegrationCall15 cuteCall = reinterpret_cast<CuteQDesignerIntegrationCall15>(taken[15]);
      cuteCall(this, &name, &cuteHandled);
      if (cuteHandled) return;
    }
    QDesignerIntegration::removeDynamicProperty(name);
  }

  //  void QDesignerIntegration::updateActiveFormWindow(QDesignerFormWindow
  //      Interface *formWindow)
  void updateActiveFormWindow(
      QDesignerFormWindowInterface *formWindow) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQDesignerIntegrationCall16 cuteCall = reinterpret_cast<CuteQDesignerIntegrationCall16>(taken[16]);
      cuteCall(this, formWindow, &cuteHandled);
      if (cuteHandled) return;
    }
    QDesignerIntegration::updateActiveFormWindow(formWindow);
  }

  //  void
  //      QDesignerIntegration::setupFormWindow(QDesignerFormWindowInterfac
  //      e *formWindow)
  void setupFormWindow(QDesignerFormWindowInterface *formWindow) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQDesignerIntegrationCall17 cuteCall = reinterpret_cast<CuteQDesignerIntegrationCall17>(taken[17]);
      cuteCall(this, formWindow, &cuteHandled);
      if (cuteHandled) return;
    }
    QDesignerIntegration::setupFormWindow(formWindow);
  }

  //  void QDesignerIntegration::updateSelection()
  void updateSelection() override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQDesignerIntegrationCall18 cuteCall = reinterpret_cast<CuteQDesignerIntegrationCall18>(taken[18]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QDesignerIntegration::updateSelection();
  }

  //  void QDesignerIntegration::updateCustomWidgetPlugins()
  void updateCustomWidgetPlugins() override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQDesignerIntegrationCall19 cuteCall = reinterpret_cast<CuteQDesignerIntegrationCall19>(taken[19]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QDesignerIntegration::updateCustomWidgetPlugins();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQDesignerIntegrationCall20 cuteCall = reinterpret_cast<CuteQDesignerIntegrationCall20>(taken[20]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQDesignerIntegrationCall21 cuteCall = reinterpret_cast<CuteQDesignerIntegrationCall21>(taken[21]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQDesignerIntegrationCall22 cuteCall = reinterpret_cast<CuteQDesignerIntegrationCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQDesignerIntegrationCall23 cuteCall = reinterpret_cast<CuteQDesignerIntegrationCall23>(taken[23]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQDesignerIntegrationCall24 cuteCall = reinterpret_cast<CuteQDesignerIntegrationCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQDesignerIntegrationCall25 cuteCall = reinterpret_cast<CuteQDesignerIntegrationCall25>(taken[25]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQDesignerIntegrationCall26 cuteCall = reinterpret_cast<CuteQDesignerIntegrationCall26>(taken[26]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  The extra method list of the class of Python this object is
  //  of: one for each class, made by ritual_cute_class_meta and
  //  handed over by ritual_cute_set_class_meta, with the function
  //  running its methods (cuteMetaInvoke of cute_slot_object). Qt
  //  asks 'metaObject()' for the list, as of every class moc
  //  wrote.
  const QMetaObject *cuteClassMeta = nullptr;
  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,
                        void **) = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QDesignerIntegration::metaObject();
  }

  //  Takes the extra method list (the index -0x43757465 is 'Cute'
  //  in ASCII) and its function, and hands that function each
  //  call of a method of the list by its number, with the list
  //  the method is in and its place there; every other call goes
  //  to Qt. The lists of the classes of Python a class is built
  //  on come before its own, as moc chains them. A list Python
  //  made has no 'static_metacall', where every one moc wrote has
  //  one: so no 'staticMetaObject' is named, which Qt does not
  //  offer for every class.
  int qt_metacall(QMetaObject::Call cuteKind, int cuteIndex,
                  void **cuteArguments) override {
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757465) {
      cuteClassMeta =
          static_cast<const QMetaObject *>(cuteArguments[0]);
      cuteMetaInvoke = reinterpret_cast<int (*)(
          QObject *, const QMetaObject *, int, void **)>(
          cuteArguments[1]);
      return 1;
    }
    if (cuteKind == QMetaObject::InvokeMetaMethod
        && cuteClassMeta && cuteMetaInvoke) {
      const QMetaObject *cuteOwner = cuteClassMeta;
      while (cuteOwner && cuteIndex < cuteOwner->methodOffset())
        cuteOwner = cuteOwner->superClass();
      if (cuteOwner && !cuteOwner->d.static_metacall)
        return cuteMetaInvoke(this, cuteOwner,
                              cuteIndex
                              - cuteOwner->methodOffset(),
                              cuteArguments);
    }
    return QDesignerIntegration::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QDesignerIntegration::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK20QDesignerIntegration10metaObjectEv(
    const QDesignerIntegration *self) {
  return self->metaObject();
}

//  void *QDesignerIntegration::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN20QDesignerIntegration11qt_metacastEPKc(
    QDesignerIntegration *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QDesignerIntegration::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN20QDesignerIntegration11qt_metacallEN11QMetaObject4CallEiPPv(
    QDesignerIntegration *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QDesignerIntegration::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN20QDesignerIntegration2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QDesignerIntegration::tr(s, c, n));
}

//  QDesignerIntegration::QDesignerIntegration(QDesignerFormEditorInterface
//      *core, QObject *parent)
extern "C" Q_DECL_EXPORT
QDesignerIntegration *ritual_ZN20QDesignerIntegrationC1EP28QDesignerFormEditorInterfaceP7QObject(
    QDesignerFormEditorInterface *core,
    QObject *parent) {
  return new CuteQDesignerIntegration(core, parent);
}

//  QDesignerIntegration::~QDesignerIntegration()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDesignerIntegrationD1Ev(QDesignerIntegration *self) {
  delete self;
}

//  QString QDesignerIntegration::headerSuffix() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK20QDesignerIntegration12headerSuffixEv(
    const QDesignerIntegration *self) {
  return new QString(self->headerSuffix());
}

//  void QDesignerIntegration::setHeaderSuffix(const QString &headerSuffix)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDesignerIntegration15setHeaderSuffixERK7QString(
    QDesignerIntegration *self,
    const QString *headerSuffix) {
  self->setHeaderSuffix(*headerSuffix);
}

//  bool QDesignerIntegration::isHeaderLowercase() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QDesignerIntegration17isHeaderLowercaseEv(
    const QDesignerIntegration *self) {
  return self->isHeaderLowercase();
}

//  void QDesignerIntegration::setHeaderLowercase(bool headerLowerCase)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDesignerIntegration18setHeaderLowercaseEb(
    QDesignerIntegration *self,
    bool headerLowerCase) {
  self->setHeaderLowercase(headerLowerCase);
}

//  Feature QDesignerIntegration::features() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK20QDesignerIntegration8featuresEv(
    const QDesignerIntegration *self) {
  return static_cast<int>(self->features().toInt());
}

//  void QDesignerIntegration::setFeatures(Feature f)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDesignerIntegration11setFeaturesE6QFlagsIN29QDesignerIntegrationInterface11FeatureFlagEE(
    QDesignerIntegration *self,
    int f) {
  self->setFeatures(
      QFlags<QDesignerIntegrationInterface::FeatureFlag>::fromInt(f));
}

//  ResourceFileWatcherBehaviour
//      QDesignerIntegration::resourceFileWatcherBehaviour() const
extern "C" Q_DECL_EXPORT
QDesignerIntegrationInterface::ResourceFileWatcherBehaviour ritual_ZNK20QDesignerIntegration28resourceFileWatcherBehaviourEv(
    const QDesignerIntegration *self) {
  return self->resourceFileWatcherBehaviour();
}

//  void QDesignerIntegration::setResourceFileWatcherBehaviour(ResourceFileWa
//      tcherBehaviour behaviour)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDesignerIntegration31setResourceFileWatcherBehaviourEN29QDesignerIntegrationInterface28ResourceFileWatcherBehaviourE(
    QDesignerIntegration *self,
    QDesignerIntegrationInterface::ResourceFileWatcherBehaviour behaviour) {
  self->setResourceFileWatcherBehaviour(behaviour);
}

//  QWidget *QDesignerIntegration::containerWindow(QWidget *widget) const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK20QDesignerIntegration15containerWindowEP7QWidget(
    const QDesignerIntegration *self,
    QWidget *widget) {
  return self->containerWindow(widget);
}

//  void QDesignerIntegration::initializePlugins(QDesignerFormEditorInterface
//      *formEditor)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDesignerIntegration17initializePluginsEP28QDesignerFormEditorInterface(
    QDesignerFormEditorInterface *formEditor) {
  QDesignerIntegration::initializePlugins(formEditor);
}

//  QDesignerResourceBrowserInterface
//      *QDesignerIntegration::createResourceBrowser(QWidget *parent)
extern "C" Q_DECL_EXPORT
QDesignerResourceBrowserInterface *ritual_ZN20QDesignerIntegration21createResourceBrowserEP7QWidget(
    QDesignerIntegration *self,
    QWidget *parent) {
  return self->createResourceBrowser(parent);
}

//  QString QDesignerIntegration::contextHelpId() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK20QDesignerIntegration13contextHelpIdEv(
    const QDesignerIntegration *self) {
  return new QString(self->contextHelpId());
}

//  void QDesignerIntegration::updateProperty(const QString &name, const
//      QVariant &value, bool enableSubPropertyHandling)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDesignerIntegration14updatePropertyERK7QStringRK8QVariantb(
    QDesignerIntegration *self,
    const QString *name,
    const QVariant *value,
    bool enableSubPropertyHandling) {
  self->updateProperty(*name, *value, enableSubPropertyHandling);
}

//  void QDesignerIntegration::updateProperty(const QString &name, const
//      QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDesignerIntegration14updatePropertyERK7QStringRK8QVariant(
    QDesignerIntegration *self,
    const QString *name,
    const QVariant *value) {
  self->updateProperty(*name, *value);
}

//  void QDesignerIntegration::resetProperty(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDesignerIntegration13resetPropertyERK7QString(
    QDesignerIntegration *self,
    const QString *name) {
  self->resetProperty(*name);
}

//  void QDesignerIntegration::addDynamicProperty(const QString &name, const
//      QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDesignerIntegration18addDynamicPropertyERK7QStringRK8QVariant(
    QDesignerIntegration *self,
    const QString *name,
    const QVariant *value) {
  self->addDynamicProperty(*name, *value);
}

//  void QDesignerIntegration::removeDynamicProperty(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDesignerIntegration21removeDynamicPropertyERK7QString(
    QDesignerIntegration *self,
    const QString *name) {
  self->removeDynamicProperty(*name);
}

//  void
//      QDesignerIntegration::updateActiveFormWindow(QDesignerFormWindowInter
//      face *formWindow)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDesignerIntegration22updateActiveFormWindowEP28QDesignerFormWindowInterface(
    QDesignerIntegration *self,
    QDesignerFormWindowInterface *formWindow) {
  self->updateActiveFormWindow(formWindow);
}

//  void QDesignerIntegration::setupFormWindow(QDesignerFormWindowInterface
//      *formWindow)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDesignerIntegration15setupFormWindowEP28QDesignerFormWindowInterface(
    QDesignerIntegration *self,
    QDesignerFormWindowInterface *formWindow) {
  self->setupFormWindow(formWindow);
}

//  void QDesignerIntegration::updateSelection()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDesignerIntegration15updateSelectionEv(
    QDesignerIntegration *self) {
  self->updateSelection();
}

//  void QDesignerIntegration::updateCustomWidgetPlugins()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDesignerIntegration25updateCustomWidgetPluginsEv(
    QDesignerIntegration *self) {
  self->updateCustomWidgetPlugins();
}

//  a Python function taken by a CuteQDesignerIntegration, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDesignerIntegration(
    QDesignerIntegration *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDesignerIntegration *>(self)->take(key, call);
}

//  the method list moc wrote for QDesignerIntegration, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QDesignerIntegration() {
  return &QDesignerIntegration::staticMetaObject;
}

//  QString QDesignerIntegration::headerSuffix() const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK20QDesignerIntegration12headerSuffixEv(
    const QDesignerIntegration *self) {
  return new QString(self->QDesignerIntegration::headerSuffix());
}

//  void QDesignerIntegration::setHeaderSuffix(const QString &headerSuffix)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QDesignerIntegration15setHeaderSuffixERK7QString(
    QDesignerIntegration *self,
    const QString *headerSuffix) {
  self->QDesignerIntegration::setHeaderSuffix(*headerSuffix);
}

//  bool QDesignerIntegration::isHeaderLowercase() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK20QDesignerIntegration17isHeaderLowercaseEv(
    const QDesignerIntegration *self) {
  return self->QDesignerIntegration::isHeaderLowercase();
}

//  void QDesignerIntegration::setHeaderLowercase(bool headerLowerCase)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QDesignerIntegration18setHeaderLowercaseEb(
    QDesignerIntegration *self,
    bool headerLowerCase) {
  self->QDesignerIntegration::setHeaderLowercase(headerLowerCase);
}

//  Feature QDesignerIntegration::features() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK20QDesignerIntegration8featuresEv(
    const QDesignerIntegration *self) {
  return static_cast<int>(self->QDesignerIntegration::features().toInt());
}

//  void QDesignerIntegration::setFeatures(Feature f)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QDesignerIntegration11setFeaturesE6QFlagsIN29QDesignerIntegrationInterface11FeatureFlagEE(
    QDesignerIntegration *self,
    int f) {
  self->QDesignerIntegration::setFeatures(
      QFlags<QDesignerIntegrationInterface::FeatureFlag>::fromInt(f));
}

//  ResourceFileWatcherBehaviour
//      QDesignerIntegration::resourceFileWatcherBehaviour() const
extern "C" Q_DECL_EXPORT
QDesignerIntegrationInterface::ResourceFileWatcherBehaviour ritual_own_ZNK20QDesignerIntegration28resourceFileWatcherBehaviourEv(
    const QDesignerIntegration *self) {
  return self->QDesignerIntegration::resourceFileWatcherBehaviour();
}

//  void QDesignerIntegration::setResourceFileWatcherBehaviour(ResourceFileWa
//      tcherBehaviour behaviour)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QDesignerIntegration31setResourceFileWatcherBehaviourEN29QDesignerIntegrationInterface28ResourceFileWatcherBehaviourE(
    QDesignerIntegration *self,
    QDesignerIntegrationInterface::ResourceFileWatcherBehaviour behaviour) {
  self->QDesignerIntegration::setResourceFileWatcherBehaviour(behaviour);
}

//  QWidget *QDesignerIntegration::containerWindow(QWidget *widget) const
extern "C" Q_DECL_EXPORT
QWidget *ritual_own_ZNK20QDesignerIntegration15containerWindowEP7QWidget(
    const QDesignerIntegration *self,
    QWidget *widget) {
  return self->QDesignerIntegration::containerWindow(widget);
}

//  QDesignerResourceBrowserInterface
//      *QDesignerIntegration::createResourceBrowser(QWidget *parent)
extern "C" Q_DECL_EXPORT
QDesignerResourceBrowserInterface *ritual_own_ZN20QDesignerIntegration21createResourceBrowserEP7QWidget(
    QDesignerIntegration *self,
    QWidget *parent) {
  return self->QDesignerIntegration::createResourceBrowser(parent);
}

//  QString QDesignerIntegration::contextHelpId() const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK20QDesignerIntegration13contextHelpIdEv(
    const QDesignerIntegration *self) {
  return new QString(self->QDesignerIntegration::contextHelpId());
}

//  void QDesignerIntegration::updateProperty(const QString &name, const
//      QVariant &value, bool enableSubPropertyHandling)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QDesignerIntegration14updatePropertyERK7QStringRK8QVariantb(
    QDesignerIntegration *self,
    const QString *name,
    const QVariant *value,
    bool enableSubPropertyHandling) {
  self->QDesignerIntegration::updateProperty(
      *name,
      *value,
      enableSubPropertyHandling);
}

//  void QDesignerIntegration::updateProperty(const QString &name, const
//      QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QDesignerIntegration14updatePropertyERK7QStringRK8QVariant(
    QDesignerIntegration *self,
    const QString *name,
    const QVariant *value) {
  self->QDesignerIntegration::updateProperty(*name, *value);
}

//  void QDesignerIntegration::resetProperty(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QDesignerIntegration13resetPropertyERK7QString(
    QDesignerIntegration *self,
    const QString *name) {
  self->QDesignerIntegration::resetProperty(*name);
}

//  void QDesignerIntegration::addDynamicProperty(const QString &name, const
//      QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QDesignerIntegration18addDynamicPropertyERK7QStringRK8QVariant(
    QDesignerIntegration *self,
    const QString *name,
    const QVariant *value) {
  self->QDesignerIntegration::addDynamicProperty(*name, *value);
}

//  void QDesignerIntegration::removeDynamicProperty(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QDesignerIntegration21removeDynamicPropertyERK7QString(
    QDesignerIntegration *self,
    const QString *name) {
  self->QDesignerIntegration::removeDynamicProperty(*name);
}

//  void
//      QDesignerIntegration::updateActiveFormWindow(QDesignerFormWindowInter
//      face *formWindow)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QDesignerIntegration22updateActiveFormWindowEP28QDesignerFormWindowInterface(
    QDesignerIntegration *self,
    QDesignerFormWindowInterface *formWindow) {
  self->QDesignerIntegration::updateActiveFormWindow(formWindow);
}

//  void QDesignerIntegration::setupFormWindow(QDesignerFormWindowInterface
//      *formWindow)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QDesignerIntegration15setupFormWindowEP28QDesignerFormWindowInterface(
    QDesignerIntegration *self,
    QDesignerFormWindowInterface *formWindow) {
  self->QDesignerIntegration::setupFormWindow(formWindow);
}

//  void QDesignerIntegration::updateSelection()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QDesignerIntegration15updateSelectionEv(
    QDesignerIntegration *self) {
  self->QDesignerIntegration::updateSelection();
}

//  void QDesignerIntegration::updateCustomWidgetPlugins()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QDesignerIntegration25updateCustomWidgetPluginsEv(
    QDesignerIntegration *self) {
  self->QDesignerIntegration::updateCustomWidgetPlugins();
}
