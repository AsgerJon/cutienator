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
//      *QWaylandQtTextInputMethodManagerQuickExtension::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK46QWaylandQtTextInputMethodManagerQuickExtension10metaObjectEv(
    const QWaylandQtTextInputMethodManagerQuickExtension *self) {
  return self->metaObject();
}

//  void *QWaylandQtTextInputMethodManagerQuickExtension::qt_metacast(const
//      char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN46QWaylandQtTextInputMethodManagerQuickExtension11qt_metacastEPKc(
    QWaylandQtTextInputMethodManagerQuickExtension *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QWaylandQtTextInputMethodManagerQuickExtension::qt_metacall(QMetaObje
//      ct::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN46QWaylandQtTextInputMethodManagerQuickExtension11qt_metacallEN11QMetaObject4CallEiPPv(
    QWaylandQtTextInputMethodManagerQuickExtension *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QWaylandQtTextInputMethodManagerQuickExtension::tr(const char *s,
//      const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN46QWaylandQtTextInputMethodManagerQuickExtension2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(
      QWaylandQtTextInputMethodManagerQuickExtension::tr(
          s,
          c,
          n));
}

//  QQmlListProperty<QObject>
//      QWaylandQtTextInputMethodManagerQuickExtension::data()
extern "C" Q_DECL_EXPORT
QQmlListProperty<QObject> *ritual_ZN46QWaylandQtTextInputMethodManagerQuickExtension4dataEv(
    QWaylandQtTextInputMethodManagerQuickExtension *self) {
  return new QQmlListProperty<QObject>(self->data());
}

//  void QWaylandQtTextInputMethodManagerQuickExtension::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_ZN46QWaylandQtTextInputMethodManagerQuickExtension10classBeginEv(
    QWaylandQtTextInputMethodManagerQuickExtension *self) {
  self->classBegin();
}

//  void QWaylandQtTextInputMethodManagerQuickExtension::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN46QWaylandQtTextInputMethodManagerQuickExtension17componentCompleteEv(
    QWaylandQtTextInputMethodManagerQuickExtension *self) {
  self->componentComplete();
}

//  QWaylandQtTextInputMethodManagerQuickExtension as the QQmlParserStatus it
//      is built on
extern "C" Q_DECL_EXPORT
QQmlParserStatus *ritual_cast_QWaylandQtTextInputMethodManagerQuickExtension_QQmlParserStatus(
    QWaylandQtTextInputMethodManagerQuickExtension *self) {
  return static_cast<QQmlParserStatus *>(self);
}

//  void QWaylandQtTextInputMethodManagerQuickExtension::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN46QWaylandQtTextInputMethodManagerQuickExtension10classBeginEv(
    QWaylandQtTextInputMethodManagerQuickExtension *self) {
  self->QWaylandQtTextInputMethodManagerQuickExtension::classBegin();
}

//  void QWaylandQtTextInputMethodManagerQuickExtension::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN46QWaylandQtTextInputMethodManagerQuickExtension17componentCompleteEv(
    QWaylandQtTextInputMethodManagerQuickExtension *self) {
  self->QWaylandQtTextInputMethodManagerQuickExtension::componentComplete();
}

//  a QQmlListProperty<QObject> a ritual of
//      QWaylandQtTextInputMethodManagerQuickExtension gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QWaylandQtTextInputMethodManagerQuickExtension__QQmlListProperty_QObject(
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

//  QWaylandQtTextInputMethodManagerQuickExtension::QWaylandQtTextInputMethod
//      ManagerQuickExtension()
extern "C" Q_DECL_EXPORT
QWaylandQtTextInputMethodManagerQuickExtension *ritual_ZN46QWaylandQtTextInputMethodManagerQuickExtensionC1Ev() {
  return new QWaylandQtTextInputMethodManagerQuickExtension();
}

//  reads the data member QList<QObject *>
//      QWaylandQtTextInputMethodManagerQuickExtension::m_objects
extern "C" Q_DECL_EXPORT
QList<QObject *> *ritual_get_46QWaylandQtTextInputMethodManagerQuickExtension9m_objects(
    QWaylandQtTextInputMethodManagerQuickExtension *self) {
  return &self->m_objects;
}

//  writes the data member QList<QObject *>
//      QWaylandQtTextInputMethodManagerQuickExtension::m_objects
extern "C" Q_DECL_EXPORT
void ritual_set_46QWaylandQtTextInputMethodManagerQuickExtension9m_objects(
    QWaylandQtTextInputMethodManagerQuickExtension *self,
    const QList<QObject *> *value) {
  self->m_objects = *value;
}

#endif  // QT_CONFIG(wayland_compositor_quick)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(wayland_compositor_quick)

//  the QMetaType of QWaylandQtTextInputMethodManagerQuickExtension, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWaylandQtTextInputMethodManagerQuickExtension() {
  return new QMetaType(QMetaType::fromType<QWaylandQtTextInputMethodManagerQuickExtension>());
}

//  the meta-object moc wrote for
//      QWaylandQtTextInputMethodManagerQuickExtension, which Qt marks
//      Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWaylandQtTextInputMethodManagerQuickExtension() {
  return &QWaylandQtTextInputMethodManagerQuickExtension::staticMetaObject;
}

#endif  // QT_CONFIG(wayland_compositor_quick)
