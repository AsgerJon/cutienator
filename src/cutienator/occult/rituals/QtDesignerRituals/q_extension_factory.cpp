//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/default_extensionfactory.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtDesigner/QtDesigner>
#include <QtDesigner/default_extensionfactory.h>
#include <QtCore/qstring.h>

//  Only a class built on QExtensionFactory may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQExtensionFactory : QExtensionFactory {
  using QExtensionFactory::createExtension;
};

//  const QMetaObject *QExtensionFactory::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK17QExtensionFactory10metaObjectEv(
    const QExtensionFactory *self) {
  return self->metaObject();
}

//  void *QExtensionFactory::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN17QExtensionFactory11qt_metacastEPKc(
    QExtensionFactory *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QExtensionFactory::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QExtensionFactory11qt_metacallEN11QMetaObject4CallEiPPv(
    QExtensionFactory *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QExtensionFactory::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QExtensionFactory2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QExtensionFactory::tr(s, c, n));
}

//  QExtensionFactory::QExtensionFactory(QExtensionManager *parent)
extern "C" Q_DECL_EXPORT
QExtensionFactory *ritual_ZN17QExtensionFactoryC1EP17QExtensionManager(
    QExtensionManager *parent) {
  return new QExtensionFactory(parent);
}

//  QObject *QExtensionFactory::extension(QObject *object, const QString
//      &iid) const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK17QExtensionFactory9extensionEP7QObjectRK7QString(
    const QExtensionFactory *self,
    QObject *object,
    const QString *iid) {
  return self->extension(object, *iid);
}

//  QExtensionManager *QExtensionFactory::extensionManager() const
extern "C" Q_DECL_EXPORT
QExtensionManager *ritual_ZNK17QExtensionFactory16extensionManagerEv(
    const QExtensionFactory *self) {
  return self->extensionManager();
}

//  void QExtensionFactory::objectDestroyed(QObject *object)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QExtensionFactory15objectDestroyedEP7QObject(
    QExtensionFactory *self,
    QObject *object) {
  self->objectDestroyed(object);
}

//  QObject *QExtensionFactory::createExtension(QObject *object, const
//      QString &iid, QObject *parent) const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK17QExtensionFactory15createExtensionEP7QObjectRK7QStringS1_(
    const QExtensionFactory *self,
    QObject *object,
    const QString *iid,
    QObject *parent) {
  return self->createExtension(object, *iid, parent);
}

//  QExtensionFactory as the QAbstractExtensionFactory it is built on
extern "C" Q_DECL_EXPORT
QAbstractExtensionFactory *ritual_cast_QExtensionFactory_QAbstractExtensionFactory(
    QExtensionFactory *self) {
  return static_cast<QAbstractExtensionFactory *>(self);
}

//  QObject *QExtensionFactory::extension(QObject *object, const QString
//      &iid) const
extern "C" Q_DECL_EXPORT
QObject *ritual_own_ZNK17QExtensionFactory9extensionEP7QObjectRK7QString(
    const QExtensionFactory *self,
    QObject *object,
    const QString *iid) {
  return self->QExtensionFactory::extension(object, *iid);
}

//  QObject *QExtensionFactory::createExtension(QObject *object, const
//      QString &iid, QObject *parent) const
extern "C" Q_DECL_EXPORT
QObject *ritual_own_ZNK17QExtensionFactory15createExtensionEP7QObjectRK7QStringS1_(
    const QExtensionFactory *self,
    QObject *object,
    const QString *iid,
    QObject *parent) {
  return static_cast<const OwnQExtensionFactory *>(self)->OwnQExtensionFactory::createExtension(
      object,
      *iid,
      parent);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qobject.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member QHash<QObject *, bool>
//      QExtensionFactory::m_extended
extern "C" Q_DECL_EXPORT
QHash<QObject *, bool> *ritual_get_17QExtensionFactory10m_extended(
    QExtensionFactory *self) {
  return &self->m_extended;
}

//  writes the data member QHash<QObject *, bool>
//      QExtensionFactory::m_extended
extern "C" Q_DECL_EXPORT
void ritual_set_17QExtensionFactory10m_extended(
    QExtensionFactory *self,
    const QHash<QObject *, bool> *value) {
  self->m_extended = *value;
}
