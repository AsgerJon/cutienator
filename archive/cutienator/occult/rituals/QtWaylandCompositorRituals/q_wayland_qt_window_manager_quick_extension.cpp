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

//  const QMetaObject *QWaylandQtWindowManagerQuickExtension::metaObject()
//      const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK37QWaylandQtWindowManagerQuickExtension10metaObjectEv(
    const QWaylandQtWindowManagerQuickExtension *self) {
  return self->metaObject();
}

//  void *QWaylandQtWindowManagerQuickExtension::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN37QWaylandQtWindowManagerQuickExtension11qt_metacastEPKc(
    QWaylandQtWindowManagerQuickExtension *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QWaylandQtWindowManagerQuickExtension::qt_metacall(QMetaObject::Call
//      a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN37QWaylandQtWindowManagerQuickExtension11qt_metacallEN11QMetaObject4CallEiPPv(
    QWaylandQtWindowManagerQuickExtension *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QWaylandQtWindowManagerQuickExtension::tr(const char *s, const
//      char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN37QWaylandQtWindowManagerQuickExtension2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QWaylandQtWindowManagerQuickExtension::tr(s, c, n));
}

//  QQmlListProperty<QObject> QWaylandQtWindowManagerQuickExtension::data()
extern "C" Q_DECL_EXPORT
QQmlListProperty<QObject> *ritual_ZN37QWaylandQtWindowManagerQuickExtension4dataEv(
    QWaylandQtWindowManagerQuickExtension *self) {
  return new QQmlListProperty<QObject>(self->data());
}

//  void QWaylandQtWindowManagerQuickExtension::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_ZN37QWaylandQtWindowManagerQuickExtension10classBeginEv(
    QWaylandQtWindowManagerQuickExtension *self) {
  self->classBegin();
}

//  void QWaylandQtWindowManagerQuickExtension::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN37QWaylandQtWindowManagerQuickExtension17componentCompleteEv(
    QWaylandQtWindowManagerQuickExtension *self) {
  self->componentComplete();
}

//  QWaylandQtWindowManagerQuickExtension as the QQmlParserStatus it is built
//      on
extern "C" Q_DECL_EXPORT
QQmlParserStatus *ritual_cast_QWaylandQtWindowManagerQuickExtension_QQmlParserStatus(
    QWaylandQtWindowManagerQuickExtension *self) {
  return static_cast<QQmlParserStatus *>(self);
}

//  void QWaylandQtWindowManagerQuickExtension::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN37QWaylandQtWindowManagerQuickExtension10classBeginEv(
    QWaylandQtWindowManagerQuickExtension *self) {
  self->QWaylandQtWindowManagerQuickExtension::classBegin();
}

//  void QWaylandQtWindowManagerQuickExtension::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN37QWaylandQtWindowManagerQuickExtension17componentCompleteEv(
    QWaylandQtWindowManagerQuickExtension *self) {
  self->QWaylandQtWindowManagerQuickExtension::componentComplete();
}

//  a QQmlListProperty<QObject> a ritual of
//      QWaylandQtWindowManagerQuickExtension gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QWaylandQtWindowManagerQuickExtension__QQmlListProperty_QObject(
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

//  QWaylandQtWindowManagerQuickExtension::QWaylandQtWindowManagerQuickExtens
//      ion()
extern "C" Q_DECL_EXPORT
QWaylandQtWindowManagerQuickExtension *ritual_ZN37QWaylandQtWindowManagerQuickExtensionC1Ev() {
  return new QWaylandQtWindowManagerQuickExtension();
}

//  reads the data member QList<QObject *>
//      QWaylandQtWindowManagerQuickExtension::m_objects
extern "C" Q_DECL_EXPORT
QList<QObject *> *ritual_get_37QWaylandQtWindowManagerQuickExtension9m_objects(
    QWaylandQtWindowManagerQuickExtension *self) {
  return &self->m_objects;
}

//  writes the data member QList<QObject *>
//      QWaylandQtWindowManagerQuickExtension::m_objects
extern "C" Q_DECL_EXPORT
void ritual_set_37QWaylandQtWindowManagerQuickExtension9m_objects(
    QWaylandQtWindowManagerQuickExtension *self,
    const QList<QObject *> *value) {
  self->m_objects = *value;
}

#endif  // QT_CONFIG(wayland_compositor_quick)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(wayland_compositor_quick)

//  the QMetaType of QWaylandQtWindowManagerQuickExtension, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWaylandQtWindowManagerQuickExtension() {
  return new QMetaType(QMetaType::fromType<QWaylandQtWindowManagerQuickExtension>());
}

//  the meta-object moc wrote for QWaylandQtWindowManagerQuickExtension,
//      which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWaylandQtWindowManagerQuickExtension() {
  return &QWaylandQtWindowManagerQuickExtension::staticMetaObject;
}

#endif  // QT_CONFIG(wayland_compositor_quick)
