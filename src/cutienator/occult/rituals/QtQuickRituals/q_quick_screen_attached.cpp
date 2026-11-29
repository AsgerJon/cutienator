//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickscreen_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickscreen_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  const QMetaObject *QQuickScreenAttached::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK20QQuickScreenAttached10metaObjectEv(
    const QQuickScreenAttached *self) {
  return self->metaObject();
}

//  void *QQuickScreenAttached::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN20QQuickScreenAttached11qt_metacastEPKc(
    QQuickScreenAttached *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickScreenAttached::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN20QQuickScreenAttached11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickScreenAttached *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickScreenAttached::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN20QQuickScreenAttached2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickScreenAttached::tr(s, c, n));
}

//  void QQuickScreenAttached::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickScreenAttached22qt_qmlMarker_anonymousEv(
    QQuickScreenAttached *self) {
  self->qt_qmlMarker_anonymous();
}

//  QQuickScreenAttached::QQuickScreenAttached(QObject *attachee)
extern "C" Q_DECL_EXPORT
QQuickScreenAttached *ritual_ZN20QQuickScreenAttachedC1EP7QObject(
    QObject *attachee) {
  return new QQuickScreenAttached(attachee);
}

//  int QQuickScreenAttached::angleBetween(int a, int b)
extern "C" Q_DECL_EXPORT
int ritual_ZN20QQuickScreenAttached12angleBetweenEii(
    QQuickScreenAttached *self,
    int a,
    int b) {
  return self->angleBetween(a, b);
}

//  void QQuickScreenAttached::windowChanged(QQuickWindow *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickScreenAttached13windowChangedEP12QQuickWindow(
    QQuickScreenAttached *self,
    QQuickWindow *a0) {
  self->windowChanged(a0);
}

//  void QQuickScreenAttached::screenChanged(QScreen *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickScreenAttached13screenChangedEP7QScreen(
    QQuickScreenAttached *self,
    QScreen *a0) {
  self->screenChanged(a0);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QQuickWindow * QQuickScreenAttached::m_window
extern "C" Q_DECL_EXPORT
QQuickWindow *ritual_get_20QQuickScreenAttached8m_window(
    QQuickScreenAttached *self) {
  return self->m_window;
}

//  writes the data member QQuickWindow * QQuickScreenAttached::m_window
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickScreenAttached8m_window(
    QQuickScreenAttached *self,
    QQuickWindow *value) {
  self->m_window = value;
}

//  reads the data member QQuickItem * QQuickScreenAttached::m_attachee
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_20QQuickScreenAttached10m_attachee(
    QQuickScreenAttached *self) {
  return self->m_attachee;
}

//  writes the data member QQuickItem * QQuickScreenAttached::m_attachee
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickScreenAttached10m_attachee(
    QQuickScreenAttached *self,
    QQuickItem *value) {
  self->m_attachee = value;
}
