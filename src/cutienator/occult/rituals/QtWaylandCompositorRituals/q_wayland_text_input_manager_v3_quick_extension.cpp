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

//  const QMetaObject *QWaylandTextInputManagerV3QuickExtension::metaObject()
//      const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK40QWaylandTextInputManagerV3QuickExtension10metaObjectEv(
    const QWaylandTextInputManagerV3QuickExtension *self) {
  return self->metaObject();
}

//  void *QWaylandTextInputManagerV3QuickExtension::qt_metacast(const char
//      *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN40QWaylandTextInputManagerV3QuickExtension11qt_metacastEPKc(
    QWaylandTextInputManagerV3QuickExtension *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int
//      QWaylandTextInputManagerV3QuickExtension::qt_metacall(QMetaObject::Ca
//      ll a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN40QWaylandTextInputManagerV3QuickExtension11qt_metacallEN11QMetaObject4CallEiPPv(
    QWaylandTextInputManagerV3QuickExtension *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QWaylandTextInputManagerV3QuickExtension::tr(const char *s, const
//      char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN40QWaylandTextInputManagerV3QuickExtension2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QWaylandTextInputManagerV3QuickExtension::tr(s, c, n));
}

//  QQmlListProperty<QObject>
//      QWaylandTextInputManagerV3QuickExtension::data()
extern "C" Q_DECL_EXPORT
QQmlListProperty<QObject> *ritual_ZN40QWaylandTextInputManagerV3QuickExtension4dataEv(
    QWaylandTextInputManagerV3QuickExtension *self) {
  return new QQmlListProperty<QObject>(self->data());
}

//  void QWaylandTextInputManagerV3QuickExtension::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_ZN40QWaylandTextInputManagerV3QuickExtension10classBeginEv(
    QWaylandTextInputManagerV3QuickExtension *self) {
  self->classBegin();
}

//  void QWaylandTextInputManagerV3QuickExtension::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN40QWaylandTextInputManagerV3QuickExtension17componentCompleteEv(
    QWaylandTextInputManagerV3QuickExtension *self) {
  self->componentComplete();
}

//  QWaylandTextInputManagerV3QuickExtension as the QQmlParserStatus it is
//      built on
extern "C" Q_DECL_EXPORT
QQmlParserStatus *ritual_cast_QWaylandTextInputManagerV3QuickExtension_QQmlParserStatus(
    QWaylandTextInputManagerV3QuickExtension *self) {
  return static_cast<QQmlParserStatus *>(self);
}

//  void QWaylandTextInputManagerV3QuickExtension::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN40QWaylandTextInputManagerV3QuickExtension10classBeginEv(
    QWaylandTextInputManagerV3QuickExtension *self) {
  self->QWaylandTextInputManagerV3QuickExtension::classBegin();
}

//  void QWaylandTextInputManagerV3QuickExtension::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN40QWaylandTextInputManagerV3QuickExtension17componentCompleteEv(
    QWaylandTextInputManagerV3QuickExtension *self) {
  self->QWaylandTextInputManagerV3QuickExtension::componentComplete();
}

//  a QQmlListProperty<QObject> a ritual of
//      QWaylandTextInputManagerV3QuickExtension gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QWaylandTextInputManagerV3QuickExtension__QQmlListProperty_QObject(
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

//  QWaylandTextInputManagerV3QuickExtension::QWaylandTextInputManagerV3Quick
//      Extension()
extern "C" Q_DECL_EXPORT
QWaylandTextInputManagerV3QuickExtension *ritual_ZN40QWaylandTextInputManagerV3QuickExtensionC1Ev() {
  return new QWaylandTextInputManagerV3QuickExtension();
}

//  reads the data member QList<QObject *>
//      QWaylandTextInputManagerV3QuickExtension::m_objects
extern "C" Q_DECL_EXPORT
QList<QObject *> *ritual_get_40QWaylandTextInputManagerV3QuickExtension9m_objects(
    QWaylandTextInputManagerV3QuickExtension *self) {
  return &self->m_objects;
}

//  writes the data member QList<QObject *>
//      QWaylandTextInputManagerV3QuickExtension::m_objects
extern "C" Q_DECL_EXPORT
void ritual_set_40QWaylandTextInputManagerV3QuickExtension9m_objects(
    QWaylandTextInputManagerV3QuickExtension *self,
    const QList<QObject *> *value) {
  self->m_objects = *value;
}

#endif  // QT_CONFIG(wayland_compositor_quick)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(wayland_compositor_quick)

//  the QMetaType of QWaylandTextInputManagerV3QuickExtension, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWaylandTextInputManagerV3QuickExtension() {
  return new QMetaType(QMetaType::fromType<QWaylandTextInputManagerV3QuickExtension>());
}

//  the meta-object moc wrote for QWaylandTextInputManagerV3QuickExtension,
//      which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWaylandTextInputManagerV3QuickExtension() {
  return &QWaylandTextInputManagerV3QuickExtension::staticMetaObject;
}

#endif  // QT_CONFIG(wayland_compositor_quick)
