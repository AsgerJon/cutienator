//  Written by dev_tooling.RitualGenerator from the records of QtWaylandCompo
//  sitor/6.12.0/QtWaylandCompositor/private/qwaylandcompositorquickextension
//  s_p.h, Qt 6.12.0. Changes made here are lost.
#include <QtWaylandCompositor/qtwaylandcompositorglobal.h>
#include <QtWaylandCompositor/private/qtwaylandcompositorglobal_p.h>
#if QT_CONFIG(wayland_compositor_quick)
#include <QtWaylandCompositor/private/qtwaylandcompositorglobal_p.h>
#include <QtWaylandCompositor/QtWaylandCompositor>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWaylandCompositor/private/qwaylandcompositorquickextensions_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtQml/QQmlListProperty>
#include <QtCore/QObject>

//  const QMetaObject
//      *QWaylandIdleInhibitManagerV1QuickExtension::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK42QWaylandIdleInhibitManagerV1QuickExtension10metaObjectEv(
    const QWaylandIdleInhibitManagerV1QuickExtension *self) {
  return self->metaObject();
}

//  void *QWaylandIdleInhibitManagerV1QuickExtension::qt_metacast(const char
//      *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN42QWaylandIdleInhibitManagerV1QuickExtension11qt_metacastEPKc(
    QWaylandIdleInhibitManagerV1QuickExtension *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int
//      QWaylandIdleInhibitManagerV1QuickExtension::qt_metacall(QMetaObject::
//      Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN42QWaylandIdleInhibitManagerV1QuickExtension11qt_metacallEN11QMetaObject4CallEiPPv(
    QWaylandIdleInhibitManagerV1QuickExtension *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QWaylandIdleInhibitManagerV1QuickExtension::tr(const char *s,
//      const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN42QWaylandIdleInhibitManagerV1QuickExtension2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(
      QWaylandIdleInhibitManagerV1QuickExtension::tr(
          s,
          c,
          n));
}

//  QQmlListProperty<QObject>
//      QWaylandIdleInhibitManagerV1QuickExtension::data()
extern "C" Q_DECL_EXPORT
QQmlListProperty<QObject> *ritual_ZN42QWaylandIdleInhibitManagerV1QuickExtension4dataEv(
    QWaylandIdleInhibitManagerV1QuickExtension *self) {
  return new QQmlListProperty<QObject>(self->data());
}

//  void QWaylandIdleInhibitManagerV1QuickExtension::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_ZN42QWaylandIdleInhibitManagerV1QuickExtension10classBeginEv(
    QWaylandIdleInhibitManagerV1QuickExtension *self) {
  self->classBegin();
}

//  void QWaylandIdleInhibitManagerV1QuickExtension::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN42QWaylandIdleInhibitManagerV1QuickExtension17componentCompleteEv(
    QWaylandIdleInhibitManagerV1QuickExtension *self) {
  self->componentComplete();
}

//  QWaylandIdleInhibitManagerV1QuickExtension as the QQmlParserStatus it is
//      built on
extern "C" Q_DECL_EXPORT
QQmlParserStatus *ritual_cast_QWaylandIdleInhibitManagerV1QuickExtension_QQmlParserStatus(
    QWaylandIdleInhibitManagerV1QuickExtension *self) {
  return static_cast<QQmlParserStatus *>(self);
}

//  void QWaylandIdleInhibitManagerV1QuickExtension::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN42QWaylandIdleInhibitManagerV1QuickExtension10classBeginEv(
    QWaylandIdleInhibitManagerV1QuickExtension *self) {
  self->QWaylandIdleInhibitManagerV1QuickExtension::classBegin();
}

//  void QWaylandIdleInhibitManagerV1QuickExtension::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN42QWaylandIdleInhibitManagerV1QuickExtension17componentCompleteEv(
    QWaylandIdleInhibitManagerV1QuickExtension *self) {
  self->QWaylandIdleInhibitManagerV1QuickExtension::componentComplete();
}

//  a QQmlListProperty<QObject> a ritual of
//      QWaylandIdleInhibitManagerV1QuickExtension gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QWaylandIdleInhibitManagerV1QuickExtension__QQmlListProperty_QObject(
    QQmlListProperty<QObject> *self) {
  delete self;
}

#endif  // QT_CONFIG(wayland_compositor_quick)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(wayland_compositor_quick)
#include <QtCore/qobject.h>
#include <QtCore/qlist.h>

//  QWaylandIdleInhibitManagerV1QuickExtension::QWaylandIdleInhibitManagerV1Q
//      uickExtension()
extern "C" Q_DECL_EXPORT
QWaylandIdleInhibitManagerV1QuickExtension *ritual_ZN42QWaylandIdleInhibitManagerV1QuickExtensionC1Ev() {
  return new QWaylandIdleInhibitManagerV1QuickExtension();
}

//  reads the data member QList<QObject *>
//      QWaylandIdleInhibitManagerV1QuickExtension::m_objects
extern "C" Q_DECL_EXPORT
QList<QObject *> *ritual_get_42QWaylandIdleInhibitManagerV1QuickExtension9m_objects(
    QWaylandIdleInhibitManagerV1QuickExtension *self) {
  return &self->m_objects;
}

//  writes the data member QList<QObject *>
//      QWaylandIdleInhibitManagerV1QuickExtension::m_objects
extern "C" Q_DECL_EXPORT
void ritual_set_42QWaylandIdleInhibitManagerV1QuickExtension9m_objects(
    QWaylandIdleInhibitManagerV1QuickExtension *self,
    const QList<QObject *> *value) {
  self->m_objects = *value;
}

#endif  // QT_CONFIG(wayland_compositor_quick)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(wayland_compositor_quick)

//  the QMetaType of QWaylandIdleInhibitManagerV1QuickExtension, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWaylandIdleInhibitManagerV1QuickExtension() {
  return new QMetaType(QMetaType::fromType<QWaylandIdleInhibitManagerV1QuickExtension>());
}

//  the meta-object moc wrote for QWaylandIdleInhibitManagerV1QuickExtension,
//      which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWaylandIdleInhibitManagerV1QuickExtension() {
  return &QWaylandIdleInhibitManagerV1QuickExtension::staticMetaObject;
}

#endif  // QT_CONFIG(wayland_compositor_quick)
