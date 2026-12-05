//  Written by hand on 2026-11-25 from
//  QtNfc/6.12.0/QtNfc/private/neard_helper_p.h, Qt 6.12.0, from Qt's
//  source (the Linux kit of Qt is built without neard and does not
//  have the header; Qt installs it as given here where it is built
//  with the feature 'neard'). Kept as it is when the generator runs
//  again.
//  Qt's library offers nothing of this class by name: only its
//  virtual functions are called, through the object ('metaObject'
//  included).
//  Not written: the constructor, 'tr', 'instance', 'dbusObjectManager'
//  (not inline), the signals and the private slots. The class declares
//  no destructor, so none is written.
//  Edited by hand on 2026-11-30 (the hand fix): the rituals the cute class
//  calls that this file lacked are added at its end, under the heading of
//  that day: written by dev_tooling.RitualGenerator, with its probe compiled
//  as the summon compiles the file, which its probe of every part at once
//  refused.
#include <QtNfc/qtnfcglobal.h>
#include <QtNfc/qtnfc-config.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if QT_CONFIG(neard)
#include <QtNfc/6.12.0/QtNfc/private/neard_helper_p.h>
#include <QtCore/qmetaobject.h>

//  const QMetaObject *NeardHelper::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK11NeardHelper10metaObjectEv(
    const NeardHelper *self) {
  return self->metaObject();
}

#endif  // QT_CONFIG(neard)

//  Added by dev_tooling.RitualGenerator on 2026-11-30 (the hand fix
//  of the classes its probe refused): the rituals the cute class
//  calls that this file did not have yet.

#if QT_CONFIG(neard)
#include <QtDBus/qdbusextratypes.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  void NeardHelper::tagFound(const QDBusObjectPath &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN11NeardHelper8tagFoundERK15QDBusObjectPath(
    NeardHelper *self,
    const QDBusObjectPath *a0) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "NeardHelper")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "tagFound(const QDBusObjectPath &)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "tagFound(const QDBusObjectPath &)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(a0)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void NeardHelper::tagRemoved(const QDBusObjectPath &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN11NeardHelper10tagRemovedERK15QDBusObjectPath(
    NeardHelper *self,
    const QDBusObjectPath *a0) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "NeardHelper")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "tagRemoved(const QDBusObjectPath &)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "tagRemoved(const QDBusObjectPath &)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(a0)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void NeardHelper::recordFound(const QDBusObjectPath &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN11NeardHelper11recordFoundERK15QDBusObjectPath(
    NeardHelper *self,
    const QDBusObjectPath *a0) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "NeardHelper")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "recordFound(const QDBusObjectPath &)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "recordFound(const QDBusObjectPath &)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(a0)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void NeardHelper::recordRemoved(const QDBusObjectPath &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN11NeardHelper13recordRemovedERK15QDBusObjectPath(
    NeardHelper *self,
    const QDBusObjectPath *a0) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "NeardHelper")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "recordRemoved(const QDBusObjectPath &)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "recordRemoved(const QDBusObjectPath &)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(a0)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void NeardHelper::interfacesRemoved(const QDBusObjectPath &a0, const
//      QStringList &a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN11NeardHelper17interfacesRemovedERK15QDBusObjectPathRK5QListI7QStringE(
    NeardHelper *self,
    const QDBusObjectPath *a0,
    const QList<QString> *a1) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "NeardHelper")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "interfacesRemoved(const QDBusObjectPath &,const QStringList &)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "interfacesRemoved(const QDBusObjectPath &,const QStringList &)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(a0)),
      const_cast<void *>(static_cast<const void *>(a1)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

#endif  // QT_CONFIG(neard)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(neard)

//  void *NeardHelper::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN11NeardHelper11qt_metacastEPKc(
    NeardHelper *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int NeardHelper::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN11NeardHelper11qt_metacallEN11QMetaObject4CallEiPPv(
    NeardHelper *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  void NeardHelper::interfacesAdded(const QDBusObjectPath &a0,
//      InterfaceList a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN11NeardHelper15interfacesAddedERK15QDBusObjectPath4QMapI7QStringS3_IS4_8QVariantEE(
    NeardHelper *self,
    const QDBusObjectPath *a0,
    const InterfaceList *a1) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "NeardHelper")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "interfacesAdded(const QDBusObjectPath &,InterfaceList)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "interfacesAdded(const QDBusObjectPath &,InterfaceList)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(a0)),
      const_cast<void *>(static_cast<const void *>(a1)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  reads the data member
//      QtNfcPrivate::OrgFreedesktopDBusObjectManagerInterface *
//      NeardHelper::m_dbusObjectManager
extern "C" Q_DECL_EXPORT
QtNfcPrivate::OrgFreedesktopDBusObjectManagerInterface *ritual_get_11NeardHelper19m_dbusObjectManager(
    NeardHelper *self) {
  return self->m_dbusObjectManager;
}

//  writes the data member
//      QtNfcPrivate::OrgFreedesktopDBusObjectManagerInterface *
//      NeardHelper::m_dbusObjectManager
extern "C" Q_DECL_EXPORT
void ritual_set_11NeardHelper19m_dbusObjectManager(
    NeardHelper *self,
    QtNfcPrivate::OrgFreedesktopDBusObjectManagerInterface *value) {
  self->m_dbusObjectManager = value;
}

#endif  // QT_CONFIG(neard)
