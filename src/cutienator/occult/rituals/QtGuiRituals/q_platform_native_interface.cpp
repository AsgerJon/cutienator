//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qplatformnativeinterface.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qplatformnativeinterface.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtGui/qcursor.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>

//  A QPlatformNativeInterface that Python can take functions over in. Every QPlatformNativeInterface
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQPlatformNativeInterfaceCall0)(const void *, const QByteArray *, int *);
typedef void * (*CuteQPlatformNativeInterfaceCall1)(const void *, const QByteArray *, QOpenGLContext *, int *);
typedef void * (*CuteQPlatformNativeInterfaceCall2)(const void *, const QByteArray *, QScreen *, int *);
typedef void * (*CuteQPlatformNativeInterfaceCall3)(const void *, const QByteArray *, QWindow *, int *);
typedef void * (*CuteQPlatformNativeInterfaceCall4)(const void *, const QByteArray *, QBackingStore *, int *);
#if !defined(QT_NO_CURSOR)
typedef void * (*CuteQPlatformNativeInterfaceCall5)(const void *, const QByteArray *, const QCursor *, int *);
#endif  // !defined(QT_NO_CURSOR)
typedef void * (*CuteQPlatformNativeInterfaceCall6)(const void *, const QByteArray *, int *);
typedef void * (*CuteQPlatformNativeInterfaceCall7)(const void *, const QByteArray *, int *);
typedef void * (*CuteQPlatformNativeInterfaceCall8)(const void *, const QByteArray *, int *);
typedef void * (*CuteQPlatformNativeInterfaceCall9)(const void *, const QByteArray *, int *);
typedef void * (*CuteQPlatformNativeInterfaceCall10)(const void *, const QByteArray *, int *);
typedef void * (*CuteQPlatformNativeInterfaceCall11)(const void *, const QByteArray *, int *);
typedef const QMap<QString, QVariant> * (*CuteQPlatformNativeInterfaceCall12)(const void *, QPlatformWindow *, int *);
typedef const QVariant * (*CuteQPlatformNativeInterfaceCall13)(const void *, QPlatformWindow *, const QString *, int *);
typedef const QVariant * (*CuteQPlatformNativeInterfaceCall14)(const void *, QPlatformWindow *, const QString *, const QVariant *, int *);
typedef void (*CuteQPlatformNativeInterfaceCall15)(const void *, QPlatformWindow *, const QString *, const QVariant *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQPlatformNativeInterfaceCall16)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQPlatformNativeInterfaceCall17)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPlatformNativeInterfaceCall18)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPlatformNativeInterfaceCall19)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPlatformNativeInterfaceCall20)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPlatformNativeInterfaceCall21)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPlatformNativeInterfaceCall22)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQPlatformNativeInterface : public QPlatformNativeInterface {
public:
  using QPlatformNativeInterface::QPlatformNativeInterface;
  void *taken[23] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN24QPlatformNativeInterface28nativeResourceForIntegrationERK10QByteArray")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24QPlatformNativeInterface24nativeResourceForContextERK10QByteArrayP14QOpenGLContext")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24QPlatformNativeInterface23nativeResourceForScreenERK10QByteArrayP7QScreen")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24QPlatformNativeInterface23nativeResourceForWindowERK10QByteArrayP7QWindow")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24QPlatformNativeInterface29nativeResourceForBackingStoreERK10QByteArrayP13QBackingStore")) {
      taken[4] = call;
      return true;
    }
#if !defined(QT_NO_CURSOR)
    if (!std::strcmp(key, "_ZN24QPlatformNativeInterface23nativeResourceForCursorERK10QByteArrayRK7QCursor")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_CURSOR)
    if (!std::strcmp(key, "_ZN24QPlatformNativeInterface36nativeResourceFunctionForIntegrationERK10QByteArray")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24QPlatformNativeInterface32nativeResourceFunctionForContextERK10QByteArray")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24QPlatformNativeInterface31nativeResourceFunctionForScreenERK10QByteArray")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24QPlatformNativeInterface31nativeResourceFunctionForWindowERK10QByteArray")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24QPlatformNativeInterface37nativeResourceFunctionForBackingStoreERK10QByteArray")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK24QPlatformNativeInterface16platformFunctionERK10QByteArray")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK24QPlatformNativeInterface16windowPropertiesEP15QPlatformWindow")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK24QPlatformNativeInterface14windowPropertyEP15QPlatformWindowRK7QString")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK24QPlatformNativeInterface14windowPropertyEP15QPlatformWindowRK7QStringRK8QVariant")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24QPlatformNativeInterface17setWindowPropertyEP15QPlatformWindowRK7QStringRK8QVariant")) {
      taken[15] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[17] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[18] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[19] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[20] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[21] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[22] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void *QPlatformNativeInterface::nativeResourceForIntegration(const
  //      QByteArray &resource)
  void *nativeResourceForIntegration(const QByteArray &resource) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQPlatformNativeInterfaceCall0 cuteCall = reinterpret_cast<CuteQPlatformNativeInterfaceCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, &resource, &cuteHandled);
      if (cuteHandled) return static_cast<void *>(cuteGiven);
    }
    return QPlatformNativeInterface::nativeResourceForIntegration(resource);
  }

  //  void *QPlatformNativeInterface::nativeResourceForContext(const
  //      QByteArray &resource, QOpenGLContext *context)
  void *nativeResourceForContext(
      const QByteArray &resource,
      QOpenGLContext *context) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQPlatformNativeInterfaceCall1 cuteCall = reinterpret_cast<CuteQPlatformNativeInterfaceCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, &resource, context, &cuteHandled);
      if (cuteHandled) return static_cast<void *>(cuteGiven);
    }
    return QPlatformNativeInterface::nativeResourceForContext(resource, context);
  }

  //  void *QPlatformNativeInterface::nativeResourceForScreen(const
  //      QByteArray &resource, QScreen *screen)
  void *nativeResourceForScreen(
      const QByteArray &resource,
      QScreen *screen) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQPlatformNativeInterfaceCall2 cuteCall = reinterpret_cast<CuteQPlatformNativeInterfaceCall2>(taken[2]);
      void * cuteGiven = cuteCall(this, &resource, screen, &cuteHandled);
      if (cuteHandled) return static_cast<void *>(cuteGiven);
    }
    return QPlatformNativeInterface::nativeResourceForScreen(resource, screen);
  }

  //  void *QPlatformNativeInterface::nativeResourceForWindow(const
  //      QByteArray &resource, QWindow *window)
  void *nativeResourceForWindow(
      const QByteArray &resource,
      QWindow *window) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQPlatformNativeInterfaceCall3 cuteCall = reinterpret_cast<CuteQPlatformNativeInterfaceCall3>(taken[3]);
      void * cuteGiven = cuteCall(this, &resource, window, &cuteHandled);
      if (cuteHandled) return static_cast<void *>(cuteGiven);
    }
    return QPlatformNativeInterface::nativeResourceForWindow(resource, window);
  }

  //  void *QPlatformNativeInterface::nativeResourceForBackingStore(const
  //      QByteArray &resource, QBackingStore *backingStore)
  void *nativeResourceForBackingStore(
      const QByteArray &resource,
      QBackingStore *backingStore) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQPlatformNativeInterfaceCall4 cuteCall = reinterpret_cast<CuteQPlatformNativeInterfaceCall4>(taken[4]);
      void * cuteGiven = cuteCall(this, &resource, backingStore, &cuteHandled);
      if (cuteHandled) return static_cast<void *>(cuteGiven);
    }
    return QPlatformNativeInterface::nativeResourceForBackingStore(resource, backingStore);
  }

#if !defined(QT_NO_CURSOR)
  //  void *QPlatformNativeInterface::nativeResourceForCursor(const
  //      QByteArray &resource, const QCursor &cursor)
  void *nativeResourceForCursor(
      const QByteArray &resource,
      const QCursor &cursor) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQPlatformNativeInterfaceCall5 cuteCall = reinterpret_cast<CuteQPlatformNativeInterfaceCall5>(taken[5]);
      void * cuteGiven = cuteCall(this, &resource, &cursor, &cuteHandled);
      if (cuteHandled) return static_cast<void *>(cuteGiven);
    }
    return QPlatformNativeInterface::nativeResourceForCursor(resource, cursor);
  }
#endif  // !defined(QT_NO_CURSOR)

  //  NativeResourceForIntegrationFunction
  //      QPlatformNativeInterface::nativeResourceFunctionForIntegration(co
  //      nst QByteArray &resource)
  QPlatformNativeInterface::NativeResourceForIntegrationFunction nativeResourceFunctionForIntegration(
      const QByteArray &resource) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQPlatformNativeInterfaceCall6 cuteCall = reinterpret_cast<CuteQPlatformNativeInterfaceCall6>(taken[6]);
      void * cuteGiven = cuteCall(this, &resource, &cuteHandled);
      if (cuteHandled) return reinterpret_cast<QPlatformNativeInterface::NativeResourceForIntegrationFunction>(cuteGiven);
    }
    return QPlatformNativeInterface::nativeResourceFunctionForIntegration(resource);
  }

  //  NativeResourceForContextFunction
  //      QPlatformNativeInterface::nativeResourceFunctionForContext(const
  //      QByteArray &resource)
  QPlatformNativeInterface::NativeResourceForContextFunction nativeResourceFunctionForContext(
      const QByteArray &resource) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQPlatformNativeInterfaceCall7 cuteCall = reinterpret_cast<CuteQPlatformNativeInterfaceCall7>(taken[7]);
      void * cuteGiven = cuteCall(this, &resource, &cuteHandled);
      if (cuteHandled) return reinterpret_cast<QPlatformNativeInterface::NativeResourceForContextFunction>(cuteGiven);
    }
    return QPlatformNativeInterface::nativeResourceFunctionForContext(resource);
  }

  //  NativeResourceForScreenFunction
  //      QPlatformNativeInterface::nativeResourceFunctionForScreen(const
  //      QByteArray &resource)
  QPlatformNativeInterface::NativeResourceForScreenFunction nativeResourceFunctionForScreen(
      const QByteArray &resource) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQPlatformNativeInterfaceCall8 cuteCall = reinterpret_cast<CuteQPlatformNativeInterfaceCall8>(taken[8]);
      void * cuteGiven = cuteCall(this, &resource, &cuteHandled);
      if (cuteHandled) return reinterpret_cast<QPlatformNativeInterface::NativeResourceForScreenFunction>(cuteGiven);
    }
    return QPlatformNativeInterface::nativeResourceFunctionForScreen(resource);
  }

  //  NativeResourceForWindowFunction
  //      QPlatformNativeInterface::nativeResourceFunctionForWindow(const
  //      QByteArray &resource)
  QPlatformNativeInterface::NativeResourceForWindowFunction nativeResourceFunctionForWindow(
      const QByteArray &resource) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQPlatformNativeInterfaceCall9 cuteCall = reinterpret_cast<CuteQPlatformNativeInterfaceCall9>(taken[9]);
      void * cuteGiven = cuteCall(this, &resource, &cuteHandled);
      if (cuteHandled) return reinterpret_cast<QPlatformNativeInterface::NativeResourceForWindowFunction>(cuteGiven);
    }
    return QPlatformNativeInterface::nativeResourceFunctionForWindow(resource);
  }

  //  NativeResourceForBackingStoreFunction
  //      QPlatformNativeInterface::nativeResourceFunctionForBackingStore(c
  //      onst QByteArray &resource)
  QPlatformNativeInterface::NativeResourceForBackingStoreFunction nativeResourceFunctionForBackingStore(
      const QByteArray &resource) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQPlatformNativeInterfaceCall10 cuteCall = reinterpret_cast<CuteQPlatformNativeInterfaceCall10>(taken[10]);
      void * cuteGiven = cuteCall(this, &resource, &cuteHandled);
      if (cuteHandled) return reinterpret_cast<QPlatformNativeInterface::NativeResourceForBackingStoreFunction>(cuteGiven);
    }
    return QPlatformNativeInterface::nativeResourceFunctionForBackingStore(resource);
  }

  //  QFunctionPointer QPlatformNativeInterface::platformFunction(const
  //      QByteArray &function) const
  QFunctionPointer platformFunction(
      const QByteArray &function) const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQPlatformNativeInterfaceCall11 cuteCall = reinterpret_cast<CuteQPlatformNativeInterfaceCall11>(taken[11]);
      void * cuteGiven = cuteCall(this, &function, &cuteHandled);
      if (cuteHandled) return reinterpret_cast<QFunctionPointer>(cuteGiven);
    }
    return QPlatformNativeInterface::platformFunction(function);
  }

  //  QVariantMap
  //      QPlatformNativeInterface::windowProperties(QPlatformWindow
  //      *window) const
  QVariantMap windowProperties(QPlatformWindow *window) const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQPlatformNativeInterfaceCall12 cuteCall = reinterpret_cast<CuteQPlatformNativeInterfaceCall12>(taken[12]);
      const QMap<QString, QVariant> * cuteGiven = cuteCall(this, window, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QPlatformNativeInterface::windowProperties(window);
  }

  //  QVariant QPlatformNativeInterface::windowProperty(QPlatformWindow
  //      *window, const QString &name) const
  QVariant windowProperty(
      QPlatformWindow *window,
      const QString &name) const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQPlatformNativeInterfaceCall13 cuteCall = reinterpret_cast<CuteQPlatformNativeInterfaceCall13>(taken[13]);
      const QVariant * cuteGiven = cuteCall(this, window, &name, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QPlatformNativeInterface::windowProperty(window, name);
  }

  //  QVariant QPlatformNativeInterface::windowProperty(QPlatformWindow
  //      *window, const QString &name, const QVariant &defaultValue) const
  QVariant windowProperty(
      QPlatformWindow *window,
      const QString &name,
      const QVariant &defaultValue) const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQPlatformNativeInterfaceCall14 cuteCall = reinterpret_cast<CuteQPlatformNativeInterfaceCall14>(taken[14]);
      const QVariant * cuteGiven = cuteCall(this, window, &name, &defaultValue, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QPlatformNativeInterface::windowProperty(window, name, defaultValue);
  }

  //  void QPlatformNativeInterface::setWindowProperty(QPlatformWindow
  //      *window, const QString &name, const QVariant &value)
  void setWindowProperty(
      QPlatformWindow *window,
      const QString &name,
      const QVariant &value) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQPlatformNativeInterfaceCall15 cuteCall = reinterpret_cast<CuteQPlatformNativeInterfaceCall15>(taken[15]);
      cuteCall(this, window, &name, &value, &cuteHandled);
      if (cuteHandled) return;
    }
    QPlatformNativeInterface::setWindowProperty(window, name, value);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQPlatformNativeInterfaceCall16 cuteCall = reinterpret_cast<CuteQPlatformNativeInterfaceCall16>(taken[16]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQPlatformNativeInterfaceCall17 cuteCall = reinterpret_cast<CuteQPlatformNativeInterfaceCall17>(taken[17]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQPlatformNativeInterfaceCall18 cuteCall = reinterpret_cast<CuteQPlatformNativeInterfaceCall18>(taken[18]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQPlatformNativeInterfaceCall19 cuteCall = reinterpret_cast<CuteQPlatformNativeInterfaceCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQPlatformNativeInterfaceCall20 cuteCall = reinterpret_cast<CuteQPlatformNativeInterfaceCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQPlatformNativeInterfaceCall21 cuteCall = reinterpret_cast<CuteQPlatformNativeInterfaceCall21>(taken[21]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQPlatformNativeInterfaceCall22 cuteCall = reinterpret_cast<CuteQPlatformNativeInterfaceCall22>(taken[22]);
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
    return cuteClassMeta ? cuteClassMeta : QPlatformNativeInterface::metaObject();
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
    return QPlatformNativeInterface::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QPlatformNativeInterface::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK24QPlatformNativeInterface10metaObjectEv(
    const QPlatformNativeInterface *self) {
  return self->metaObject();
}

//  void *QPlatformNativeInterface::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN24QPlatformNativeInterface11qt_metacastEPKc(
    QPlatformNativeInterface *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QPlatformNativeInterface::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN24QPlatformNativeInterface11qt_metacallEN11QMetaObject4CallEiPPv(
    QPlatformNativeInterface *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QPlatformNativeInterface::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN24QPlatformNativeInterface2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QPlatformNativeInterface::tr(s, c, n));
}

//  void *QPlatformNativeInterface::nativeResourceForIntegration(const
//      QByteArray &resource)
extern "C" Q_DECL_EXPORT
void *ritual_ZN24QPlatformNativeInterface28nativeResourceForIntegrationERK10QByteArray(
    QPlatformNativeInterface *self,
    const QByteArray *resource) {
  return self->nativeResourceForIntegration(*resource);
}

//  void *QPlatformNativeInterface::nativeResourceForContext(const QByteArray
//      &resource, QOpenGLContext *context)
extern "C" Q_DECL_EXPORT
void *ritual_ZN24QPlatformNativeInterface24nativeResourceForContextERK10QByteArrayP14QOpenGLContext(
    QPlatformNativeInterface *self,
    const QByteArray *resource,
    QOpenGLContext *context) {
  return self->nativeResourceForContext(*resource, context);
}

//  void *QPlatformNativeInterface::nativeResourceForScreen(const QByteArray
//      &resource, QScreen *screen)
extern "C" Q_DECL_EXPORT
void *ritual_ZN24QPlatformNativeInterface23nativeResourceForScreenERK10QByteArrayP7QScreen(
    QPlatformNativeInterface *self,
    const QByteArray *resource,
    QScreen *screen) {
  return self->nativeResourceForScreen(*resource, screen);
}

//  void *QPlatformNativeInterface::nativeResourceForWindow(const QByteArray
//      &resource, QWindow *window)
extern "C" Q_DECL_EXPORT
void *ritual_ZN24QPlatformNativeInterface23nativeResourceForWindowERK10QByteArrayP7QWindow(
    QPlatformNativeInterface *self,
    const QByteArray *resource,
    QWindow *window) {
  return self->nativeResourceForWindow(*resource, window);
}

//  void *QPlatformNativeInterface::nativeResourceForBackingStore(const
//      QByteArray &resource, QBackingStore *backingStore)
extern "C" Q_DECL_EXPORT
void *ritual_ZN24QPlatformNativeInterface29nativeResourceForBackingStoreERK10QByteArrayP13QBackingStore(
    QPlatformNativeInterface *self,
    const QByteArray *resource,
    QBackingStore *backingStore) {
  return self->nativeResourceForBackingStore(*resource, backingStore);
}

#if !defined(QT_NO_CURSOR)
//  void *QPlatformNativeInterface::nativeResourceForCursor(const QByteArray
//      &resource, const QCursor &cursor)
extern "C" Q_DECL_EXPORT
void *ritual_ZN24QPlatformNativeInterface23nativeResourceForCursorERK10QByteArrayRK7QCursor(
    QPlatformNativeInterface *self,
    const QByteArray *resource,
    const QCursor *cursor) {
  return self->nativeResourceForCursor(*resource, *cursor);
}
#endif  // !defined(QT_NO_CURSOR)

//  NativeResourceForIntegrationFunction
//      QPlatformNativeInterface::nativeResourceFunctionForIntegration(const
//      QByteArray &resource)
extern "C" Q_DECL_EXPORT
void *ritual_ZN24QPlatformNativeInterface36nativeResourceFunctionForIntegrationERK10QByteArray(
    QPlatformNativeInterface *self,
    const QByteArray *resource) {
  return reinterpret_cast<void *>(
      self->nativeResourceFunctionForIntegration(
          *resource));
}

//  NativeResourceForContextFunction
//      QPlatformNativeInterface::nativeResourceFunctionForContext(const
//      QByteArray &resource)
extern "C" Q_DECL_EXPORT
void *ritual_ZN24QPlatformNativeInterface32nativeResourceFunctionForContextERK10QByteArray(
    QPlatformNativeInterface *self,
    const QByteArray *resource) {
  return reinterpret_cast<void *>(
      self->nativeResourceFunctionForContext(
          *resource));
}

//  NativeResourceForScreenFunction
//      QPlatformNativeInterface::nativeResourceFunctionForScreen(const
//      QByteArray &resource)
extern "C" Q_DECL_EXPORT
void *ritual_ZN24QPlatformNativeInterface31nativeResourceFunctionForScreenERK10QByteArray(
    QPlatformNativeInterface *self,
    const QByteArray *resource) {
  return reinterpret_cast<void *>(
      self->nativeResourceFunctionForScreen(
          *resource));
}

//  NativeResourceForWindowFunction
//      QPlatformNativeInterface::nativeResourceFunctionForWindow(const
//      QByteArray &resource)
extern "C" Q_DECL_EXPORT
void *ritual_ZN24QPlatformNativeInterface31nativeResourceFunctionForWindowERK10QByteArray(
    QPlatformNativeInterface *self,
    const QByteArray *resource) {
  return reinterpret_cast<void *>(
      self->nativeResourceFunctionForWindow(
          *resource));
}

//  NativeResourceForBackingStoreFunction
//      QPlatformNativeInterface::nativeResourceFunctionForBackingStore(const
//      QByteArray &resource)
extern "C" Q_DECL_EXPORT
void *ritual_ZN24QPlatformNativeInterface37nativeResourceFunctionForBackingStoreERK10QByteArray(
    QPlatformNativeInterface *self,
    const QByteArray *resource) {
  return reinterpret_cast<void *>(
      self->nativeResourceFunctionForBackingStore(
          *resource));
}

//  QFunctionPointer QPlatformNativeInterface::platformFunction(const
//      QByteArray &function) const
extern "C" Q_DECL_EXPORT
void *ritual_ZNK24QPlatformNativeInterface16platformFunctionERK10QByteArray(
    const QPlatformNativeInterface *self,
    const QByteArray *function) {
  return reinterpret_cast<void *>(self->platformFunction(*function));
}

//  QVariantMap QPlatformNativeInterface::windowProperties(QPlatformWindow
//      *window) const
extern "C" Q_DECL_EXPORT
QMap<QString, QVariant> *ritual_ZNK24QPlatformNativeInterface16windowPropertiesEP15QPlatformWindow(
    const QPlatformNativeInterface *self,
    QPlatformWindow *window) {
  return new QMap<QString, QVariant>(self->windowProperties(window));
}

//  QVariant QPlatformNativeInterface::windowProperty(QPlatformWindow
//      *window, const QString &name) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK24QPlatformNativeInterface14windowPropertyEP15QPlatformWindowRK7QString(
    const QPlatformNativeInterface *self,
    QPlatformWindow *window,
    const QString *name) {
  return new QVariant(self->windowProperty(window, *name));
}

//  QVariant QPlatformNativeInterface::windowProperty(QPlatformWindow
//      *window, const QString &name, const QVariant &defaultValue) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK24QPlatformNativeInterface14windowPropertyEP15QPlatformWindowRK7QStringRK8QVariant(
    const QPlatformNativeInterface *self,
    QPlatformWindow *window,
    const QString *name,
    const QVariant *defaultValue) {
  return new QVariant(self->windowProperty(window, *name, *defaultValue));
}

//  void QPlatformNativeInterface::setWindowProperty(QPlatformWindow *window,
//      const QString &name, const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QPlatformNativeInterface17setWindowPropertyEP15QPlatformWindowRK7QStringRK8QVariant(
    QPlatformNativeInterface *self,
    QPlatformWindow *window,
    const QString *name,
    const QVariant *value) {
  self->setWindowProperty(window, *name, *value);
}

//  void QPlatformNativeInterface::windowPropertyChanged(QPlatformWindow
//      *window, const QString &propertyName)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QPlatformNativeInterface21windowPropertyChangedEP15QPlatformWindowRK7QString(
    QPlatformNativeInterface *self,
    QPlatformWindow *window,
    const QString *propertyName) {
  self->windowPropertyChanged(window, *propertyName);
}

//  a Python function taken by a CuteQPlatformNativeInterface, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPlatformNativeInterface(
    QPlatformNativeInterface *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPlatformNativeInterface *>(self)->take(key, call);
}

//  the method list moc wrote for QPlatformNativeInterface, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QPlatformNativeInterface() {
  return &QPlatformNativeInterface::staticMetaObject;
}

//  void *QPlatformNativeInterface::nativeResourceForIntegration(const
//      QByteArray &resource)
extern "C" Q_DECL_EXPORT
void *ritual_own_ZN24QPlatformNativeInterface28nativeResourceForIntegrationERK10QByteArray(
    QPlatformNativeInterface *self,
    const QByteArray *resource) {
  return self->QPlatformNativeInterface::nativeResourceForIntegration(
      *resource);
}

//  void *QPlatformNativeInterface::nativeResourceForContext(const QByteArray
//      &resource, QOpenGLContext *context)
extern "C" Q_DECL_EXPORT
void *ritual_own_ZN24QPlatformNativeInterface24nativeResourceForContextERK10QByteArrayP14QOpenGLContext(
    QPlatformNativeInterface *self,
    const QByteArray *resource,
    QOpenGLContext *context) {
  return self->QPlatformNativeInterface::nativeResourceForContext(
      *resource,
      context);
}

//  void *QPlatformNativeInterface::nativeResourceForScreen(const QByteArray
//      &resource, QScreen *screen)
extern "C" Q_DECL_EXPORT
void *ritual_own_ZN24QPlatformNativeInterface23nativeResourceForScreenERK10QByteArrayP7QScreen(
    QPlatformNativeInterface *self,
    const QByteArray *resource,
    QScreen *screen) {
  return self->QPlatformNativeInterface::nativeResourceForScreen(
      *resource,
      screen);
}

//  void *QPlatformNativeInterface::nativeResourceForWindow(const QByteArray
//      &resource, QWindow *window)
extern "C" Q_DECL_EXPORT
void *ritual_own_ZN24QPlatformNativeInterface23nativeResourceForWindowERK10QByteArrayP7QWindow(
    QPlatformNativeInterface *self,
    const QByteArray *resource,
    QWindow *window) {
  return self->QPlatformNativeInterface::nativeResourceForWindow(
      *resource,
      window);
}

//  void *QPlatformNativeInterface::nativeResourceForBackingStore(const
//      QByteArray &resource, QBackingStore *backingStore)
extern "C" Q_DECL_EXPORT
void *ritual_own_ZN24QPlatformNativeInterface29nativeResourceForBackingStoreERK10QByteArrayP13QBackingStore(
    QPlatformNativeInterface *self,
    const QByteArray *resource,
    QBackingStore *backingStore) {
  return self->QPlatformNativeInterface::nativeResourceForBackingStore(
      *resource,
      backingStore);
}

#if !defined(QT_NO_CURSOR)
//  void *QPlatformNativeInterface::nativeResourceForCursor(const QByteArray
//      &resource, const QCursor &cursor)
extern "C" Q_DECL_EXPORT
void *ritual_own_ZN24QPlatformNativeInterface23nativeResourceForCursorERK10QByteArrayRK7QCursor(
    QPlatformNativeInterface *self,
    const QByteArray *resource,
    const QCursor *cursor) {
  return self->QPlatformNativeInterface::nativeResourceForCursor(
      *resource,
      *cursor);
}
#endif  // !defined(QT_NO_CURSOR)

//  QVariant QPlatformNativeInterface::windowProperty(QPlatformWindow
//      *window, const QString &name) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK24QPlatformNativeInterface14windowPropertyEP15QPlatformWindowRK7QString(
    const QPlatformNativeInterface *self,
    QPlatformWindow *window,
    const QString *name) {
  return new QVariant(
      self->QPlatformNativeInterface::windowProperty(
          window,
          *name));
}

//  QVariant QPlatformNativeInterface::windowProperty(QPlatformWindow
//      *window, const QString &name, const QVariant &defaultValue) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK24QPlatformNativeInterface14windowPropertyEP15QPlatformWindowRK7QStringRK8QVariant(
    const QPlatformNativeInterface *self,
    QPlatformWindow *window,
    const QString *name,
    const QVariant *defaultValue) {
  return new QVariant(
      self->QPlatformNativeInterface::windowProperty(
          window,
          *name,
          *defaultValue));
}

//  void QPlatformNativeInterface::setWindowProperty(QPlatformWindow *window,
//      const QString &name, const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24QPlatformNativeInterface17setWindowPropertyEP15QPlatformWindowRK7QStringRK8QVariant(
    QPlatformNativeInterface *self,
    QPlatformWindow *window,
    const QString *name,
    const QVariant *value) {
  self->QPlatformNativeInterface::setWindowProperty(window, *name, *value);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QPlatformNativeInterface::QPlatformNativeInterface()
extern "C" Q_DECL_EXPORT
QPlatformNativeInterface *ritual_ZN24QPlatformNativeInterfaceC1Ev() {
  return new CuteQPlatformNativeInterface();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QVariantMap QPlatformNativeInterface::windowProperties(QPlatformWindow
//      *window) const
extern "C" Q_DECL_EXPORT
QMap<QString, QVariant> *ritual_own_ZNK24QPlatformNativeInterface16windowPropertiesEP15QPlatformWindow(
    const QPlatformNativeInterface *self,
    QPlatformWindow *window) {
  return new QMap<QString, QVariant>(
      self->QPlatformNativeInterface::windowProperties(
          window));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  NativeResourceForIntegrationFunction
//      QPlatformNativeInterface::nativeResourceFunctionForIntegration(const
//      QByteArray &resource)
extern "C" Q_DECL_EXPORT
void *ritual_own_ZN24QPlatformNativeInterface36nativeResourceFunctionForIntegrationERK10QByteArray(
    QPlatformNativeInterface *self,
    const QByteArray *resource) {
  return reinterpret_cast<void *>(
      self->QPlatformNativeInterface::nativeResourceFunctionForIntegration(
          *resource));
}

//  NativeResourceForContextFunction
//      QPlatformNativeInterface::nativeResourceFunctionForContext(const
//      QByteArray &resource)
extern "C" Q_DECL_EXPORT
void *ritual_own_ZN24QPlatformNativeInterface32nativeResourceFunctionForContextERK10QByteArray(
    QPlatformNativeInterface *self,
    const QByteArray *resource) {
  return reinterpret_cast<void *>(
      self->QPlatformNativeInterface::nativeResourceFunctionForContext(
          *resource));
}

//  NativeResourceForScreenFunction
//      QPlatformNativeInterface::nativeResourceFunctionForScreen(const
//      QByteArray &resource)
extern "C" Q_DECL_EXPORT
void *ritual_own_ZN24QPlatformNativeInterface31nativeResourceFunctionForScreenERK10QByteArray(
    QPlatformNativeInterface *self,
    const QByteArray *resource) {
  return reinterpret_cast<void *>(
      self->QPlatformNativeInterface::nativeResourceFunctionForScreen(
          *resource));
}

//  NativeResourceForWindowFunction
//      QPlatformNativeInterface::nativeResourceFunctionForWindow(const
//      QByteArray &resource)
extern "C" Q_DECL_EXPORT
void *ritual_own_ZN24QPlatformNativeInterface31nativeResourceFunctionForWindowERK10QByteArray(
    QPlatformNativeInterface *self,
    const QByteArray *resource) {
  return reinterpret_cast<void *>(
      self->QPlatformNativeInterface::nativeResourceFunctionForWindow(
          *resource));
}

//  NativeResourceForBackingStoreFunction
//      QPlatformNativeInterface::nativeResourceFunctionForBackingStore(const
//      QByteArray &resource)
extern "C" Q_DECL_EXPORT
void *ritual_own_ZN24QPlatformNativeInterface37nativeResourceFunctionForBackingStoreERK10QByteArray(
    QPlatformNativeInterface *self,
    const QByteArray *resource) {
  return reinterpret_cast<void *>(
      self->QPlatformNativeInterface::nativeResourceFunctionForBackingStore(
          *resource));
}

//  QFunctionPointer QPlatformNativeInterface::platformFunction(const
//      QByteArray &function) const
extern "C" Q_DECL_EXPORT
void *ritual_own_ZNK24QPlatformNativeInterface16platformFunctionERK10QByteArray(
    const QPlatformNativeInterface *self,
    const QByteArray *function) {
  return reinterpret_cast<void *>(
      self->QPlatformNativeInterface::platformFunction(
          *function));
}
