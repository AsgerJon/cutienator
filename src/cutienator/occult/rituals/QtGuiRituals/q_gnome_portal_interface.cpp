//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qgnomeportalinterface_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/qglobal.h>
#include <QtGui/qtguiglobal.h>
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#if 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))
#if QT_CONFIG(dbus)
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qgnomeportalinterface_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QGnomePortalInterface that Python can take functions over in. Every QGnomePortalInterface
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQGnomePortalInterfaceCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQGnomePortalInterfaceCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGnomePortalInterfaceCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGnomePortalInterfaceCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGnomePortalInterfaceCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGnomePortalInterfaceCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGnomePortalInterfaceCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQGnomePortalInterface : public QGnomePortalInterface {
public:
  using QGnomePortalInterface::QGnomePortalInterface;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int handled = 0;
      CuteQGnomePortalInterfaceCall0 call = reinterpret_cast<CuteQGnomePortalInterfaceCall0>(taken[0]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQGnomePortalInterfaceCall1 call = reinterpret_cast<CuteQGnomePortalInterfaceCall1>(taken[1]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQGnomePortalInterfaceCall2 call = reinterpret_cast<CuteQGnomePortalInterfaceCall2>(taken[2]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQGnomePortalInterfaceCall3 call = reinterpret_cast<CuteQGnomePortalInterfaceCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQGnomePortalInterfaceCall4 call = reinterpret_cast<CuteQGnomePortalInterfaceCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int handled = 0;
      CuteQGnomePortalInterfaceCall5 call = reinterpret_cast<CuteQGnomePortalInterfaceCall5>(taken[5]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQGnomePortalInterfaceCall6 call = reinterpret_cast<CuteQGnomePortalInterfaceCall6>(taken[6]);
      call(this, &signal, &handled);
      if (handled) return;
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
    return cuteClassMeta ? cuteClassMeta : QGnomePortalInterface::metaObject();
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
    return QGnomePortalInterface::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QGnomePortalInterface::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK21QGnomePortalInterface10metaObjectEv(
    const QGnomePortalInterface *self) {
  return self->metaObject();
}

//  void *QGnomePortalInterface::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN21QGnomePortalInterface11qt_metacastEPKc(
    QGnomePortalInterface *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QGnomePortalInterface::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN21QGnomePortalInterface11qt_metacallEN11QMetaObject4CallEiPPv(
    QGnomePortalInterface *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QGnomePortalInterface::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN21QGnomePortalInterface2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QGnomePortalInterface::tr(s, c, n));
}

//  QGnomePortalInterface::QGnomePortalInterface(QObject *parent)
extern "C" Q_DECL_EXPORT
QGnomePortalInterface *ritual_ZN21QGnomePortalInterfaceC1EP7QObject(
    QObject *parent) {
  return new CuteQGnomePortalInterface(parent);
}

//  QGnomePortalInterface::~QGnomePortalInterface()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGnomePortalInterfaceD1Ev(QGnomePortalInterface *self) {
  delete self;
}

//  Qt::ColorScheme QGnomePortalInterface::colorScheme(Qt::ColorScheme
//      fallback) const
extern "C" Q_DECL_EXPORT
Qt::ColorScheme ritual_ZNK21QGnomePortalInterface11colorSchemeEN2Qt11ColorSchemeE(
    const QGnomePortalInterface *self,
    Qt::ColorScheme fallback) {
  return self->colorScheme(fallback);
}

//  Qt::ContrastPreference
//      QGnomePortalInterface::contrastPreference(Qt::ContrastPreference
//      fallback) const
extern "C" Q_DECL_EXPORT
Qt::ContrastPreference ritual_ZNK21QGnomePortalInterface18contrastPreferenceEN2Qt18ContrastPreferenceE(
    const QGnomePortalInterface *self,
    Qt::ContrastPreference fallback) {
  return self->contrastPreference(fallback);
}

//  Qt::MotionPreference
//      QGnomePortalInterface::motionPreference(Qt::MotionPreference
//      fallback) const
extern "C" Q_DECL_EXPORT
Qt::MotionPreference ritual_ZNK21QGnomePortalInterface16motionPreferenceEN2Qt16MotionPreferenceE(
    const QGnomePortalInterface *self,
    Qt::MotionPreference fallback) {
  return self->motionPreference(fallback);
}

//  void QGnomePortalInterface::querySettings()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGnomePortalInterface13querySettingsEv(
    QGnomePortalInterface *self) {
  self->querySettings();
}

//  void QGnomePortalInterface::updateColorScheme(Qt::ColorScheme
//      colorScheme)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGnomePortalInterface17updateColorSchemeEN2Qt11ColorSchemeE(
    QGnomePortalInterface *self,
    Qt::ColorScheme colorScheme) {
  self->updateColorScheme(colorScheme);
}

//  void QGnomePortalInterface::updateContrast(Qt::ContrastPreference
//      contrast)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGnomePortalInterface14updateContrastEN2Qt18ContrastPreferenceE(
    QGnomePortalInterface *self,
    Qt::ContrastPreference contrast) {
  self->updateContrast(contrast);
}

//  void QGnomePortalInterface::updateMotion(Qt::MotionPreference motion)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGnomePortalInterface12updateMotionEN2Qt16MotionPreferenceE(
    QGnomePortalInterface *self,
    Qt::MotionPreference motion) {
  self->updateMotion(motion);
}

//  void QGnomePortalInterface::colorSchemeChanged(Qt::ColorScheme a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGnomePortalInterface18colorSchemeChangedEN2Qt11ColorSchemeE(
    QGnomePortalInterface *self,
    Qt::ColorScheme a0) {
  self->colorSchemeChanged(a0);
}

//  void QGnomePortalInterface::contrastChanged(Qt::ContrastPreference a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGnomePortalInterface15contrastChangedEN2Qt18ContrastPreferenceE(
    QGnomePortalInterface *self,
    Qt::ContrastPreference a0) {
  self->contrastChanged(a0);
}

//  void QGnomePortalInterface::motionChanged(Qt::MotionPreference a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGnomePortalInterface13motionChangedEN2Qt16MotionPreferenceE(
    QGnomePortalInterface *self,
    Qt::MotionPreference a0) {
  self->motionChanged(a0);
}

//  void QGnomePortalInterface::themeNameChanged(const QString &themeName)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGnomePortalInterface16themeNameChangedERK7QString(
    QGnomePortalInterface *self,
    const QString *themeName) {
  self->themeNameChanged(*themeName);
}

//  void QGnomePortalInterface::dbusSettingChanged(QDBusListener::Provider
//      a0, QDBusListener::Setting a1, const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGnomePortalInterface18dbusSettingChangedEN13QDBusListener8ProviderENS0_7SettingERK8QVariant(
    QGnomePortalInterface *self,
    QDBusListener::Provider a0,
    QDBusListener::Setting a1,
    const QVariant *value) {
  self->dbusSettingChanged(a0, a1, *value);
}

//  a Python function taken by a CuteQGnomePortalInterface, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGnomePortalInterface(
    QGnomePortalInterface *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGnomePortalInterface *>(self)->take(key, call);
}

//  the method list moc wrote for QGnomePortalInterface, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QGnomePortalInterface() {
  return &QGnomePortalInterface::staticMetaObject;
}

#endif  // QT_CONFIG(dbus)
#endif  // 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))
#if QT_CONFIG(dbus)

//  reads the data member uint QGnomePortalInterface::m_version
extern "C" Q_DECL_EXPORT
uint ritual_get_21QGnomePortalInterface9m_version(
    QGnomePortalInterface *self) {
  return self->m_version;
}

//  writes the data member uint QGnomePortalInterface::m_version
extern "C" Q_DECL_EXPORT
void ritual_set_21QGnomePortalInterface9m_version(
    QGnomePortalInterface *self,
    uint value) {
  self->m_version = value;
}

#endif  // QT_CONFIG(dbus)
#endif  // 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))
#if QT_CONFIG(dbus)

//  reads the data member std::optional<Qt::ColorScheme>
//      QGnomePortalInterface::m_colorScheme
extern "C" Q_DECL_EXPORT
long long *ritual_get_21QGnomePortalInterface13m_colorScheme(
    QGnomePortalInterface *self) {
  static thread_local long long held;
  return [](const std::optional<Qt::ColorScheme> &given) -> long long * {
    if (!given) return nullptr;
    held = static_cast<long long>(*given);
    return &held;
  }(self->m_colorScheme);
}

//  writes the data member std::optional<Qt::ColorScheme>
//      QGnomePortalInterface::m_colorScheme
extern "C" Q_DECL_EXPORT
void ritual_set_21QGnomePortalInterface13m_colorScheme(
    QGnomePortalInterface *self,
    const long long *value) {
  self->m_colorScheme = value ? std::optional<Qt::ColorScheme>(static_cast<Qt::ColorScheme>(*value)) : std::optional<Qt::ColorScheme>();
}

//  reads the data member std::optional<Qt::ContrastPreference>
//      QGnomePortalInterface::m_contrast
extern "C" Q_DECL_EXPORT
long long *ritual_get_21QGnomePortalInterface10m_contrast(
    QGnomePortalInterface *self) {
  static thread_local long long held;
  return [](const std::optional<Qt::ContrastPreference> &given) -> long long * {
    if (!given) return nullptr;
    held = static_cast<long long>(*given);
    return &held;
  }(self->m_contrast);
}

//  writes the data member std::optional<Qt::ContrastPreference>
//      QGnomePortalInterface::m_contrast
extern "C" Q_DECL_EXPORT
void ritual_set_21QGnomePortalInterface10m_contrast(
    QGnomePortalInterface *self,
    const long long *value) {
  self->m_contrast = value ? std::optional<Qt::ContrastPreference>(static_cast<Qt::ContrastPreference>(*value)) : std::optional<Qt::ContrastPreference>();
}

//  reads the data member std::optional<Qt::MotionPreference>
//      QGnomePortalInterface::m_motion
extern "C" Q_DECL_EXPORT
long long *ritual_get_21QGnomePortalInterface8m_motion(
    QGnomePortalInterface *self) {
  static thread_local long long held;
  return [](const std::optional<Qt::MotionPreference> &given) -> long long * {
    if (!given) return nullptr;
    held = static_cast<long long>(*given);
    return &held;
  }(self->m_motion);
}

//  writes the data member std::optional<Qt::MotionPreference>
//      QGnomePortalInterface::m_motion
extern "C" Q_DECL_EXPORT
void ritual_set_21QGnomePortalInterface8m_motion(
    QGnomePortalInterface *self,
    const long long *value) {
  self->m_motion = value ? std::optional<Qt::MotionPreference>(static_cast<Qt::MotionPreference>(*value)) : std::optional<Qt::MotionPreference>();
}

#endif  // QT_CONFIG(dbus)
#endif  // 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))
