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

//  const QMetaObject *QWaylandTextInputManagerQuickExtension::metaObject()
//      const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK38QWaylandTextInputManagerQuickExtension10metaObjectEv(
    const QWaylandTextInputManagerQuickExtension *self) {
  return self->metaObject();
}

//  void *QWaylandTextInputManagerQuickExtension::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN38QWaylandTextInputManagerQuickExtension11qt_metacastEPKc(
    QWaylandTextInputManagerQuickExtension *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QWaylandTextInputManagerQuickExtension::qt_metacall(QMetaObject::Call
//      a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN38QWaylandTextInputManagerQuickExtension11qt_metacallEN11QMetaObject4CallEiPPv(
    QWaylandTextInputManagerQuickExtension *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QWaylandTextInputManagerQuickExtension::tr(const char *s, const
//      char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN38QWaylandTextInputManagerQuickExtension2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QWaylandTextInputManagerQuickExtension::tr(s, c, n));
}

//  QQmlListProperty<QObject> QWaylandTextInputManagerQuickExtension::data()
extern "C" Q_DECL_EXPORT
QQmlListProperty<QObject> *ritual_ZN38QWaylandTextInputManagerQuickExtension4dataEv(
    QWaylandTextInputManagerQuickExtension *self) {
  return new QQmlListProperty<QObject>(self->data());
}

//  void QWaylandTextInputManagerQuickExtension::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_ZN38QWaylandTextInputManagerQuickExtension10classBeginEv(
    QWaylandTextInputManagerQuickExtension *self) {
  self->classBegin();
}

//  void QWaylandTextInputManagerQuickExtension::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN38QWaylandTextInputManagerQuickExtension17componentCompleteEv(
    QWaylandTextInputManagerQuickExtension *self) {
  self->componentComplete();
}

//  QWaylandTextInputManagerQuickExtension as the QQmlParserStatus it is
//      built on
extern "C" Q_DECL_EXPORT
QQmlParserStatus *ritual_cast_QWaylandTextInputManagerQuickExtension_QQmlParserStatus(
    QWaylandTextInputManagerQuickExtension *self) {
  return static_cast<QQmlParserStatus *>(self);
}

//  void QWaylandTextInputManagerQuickExtension::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN38QWaylandTextInputManagerQuickExtension10classBeginEv(
    QWaylandTextInputManagerQuickExtension *self) {
  self->QWaylandTextInputManagerQuickExtension::classBegin();
}

//  void QWaylandTextInputManagerQuickExtension::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN38QWaylandTextInputManagerQuickExtension17componentCompleteEv(
    QWaylandTextInputManagerQuickExtension *self) {
  self->QWaylandTextInputManagerQuickExtension::componentComplete();
}

//  a QQmlListProperty<QObject> a ritual of
//      QWaylandTextInputManagerQuickExtension gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QWaylandTextInputManagerQuickExtension__QQmlListProperty_QObject(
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

//  QWaylandTextInputManagerQuickExtension::QWaylandTextInputManagerQuickExte
//      nsion()
extern "C" Q_DECL_EXPORT
QWaylandTextInputManagerQuickExtension *ritual_ZN38QWaylandTextInputManagerQuickExtensionC1Ev() {
  return new QWaylandTextInputManagerQuickExtension();
}

//  reads the data member QList<QObject *>
//      QWaylandTextInputManagerQuickExtension::m_objects
extern "C" Q_DECL_EXPORT
QList<QObject *> *ritual_get_38QWaylandTextInputManagerQuickExtension9m_objects(
    QWaylandTextInputManagerQuickExtension *self) {
  return &self->m_objects;
}

//  writes the data member QList<QObject *>
//      QWaylandTextInputManagerQuickExtension::m_objects
extern "C" Q_DECL_EXPORT
void ritual_set_38QWaylandTextInputManagerQuickExtension9m_objects(
    QWaylandTextInputManagerQuickExtension *self,
    const QList<QObject *> *value) {
  self->m_objects = *value;
}

#endif  // QT_CONFIG(wayland_compositor_quick)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(wayland_compositor_quick)

//  the QMetaType of QWaylandTextInputManagerQuickExtension, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWaylandTextInputManagerQuickExtension() {
  return new QMetaType(QMetaType::fromType<QWaylandTextInputManagerQuickExtension>());
}

//  the meta-object moc wrote for QWaylandTextInputManagerQuickExtension,
//      which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWaylandTextInputManagerQuickExtension() {
  return &QWaylandTextInputManagerQuickExtension::staticMetaObject;
}

#endif  // QT_CONFIG(wayland_compositor_quick)
