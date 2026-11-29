//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickevents_p_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickevents_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  const QMetaObject *QQuickCloseEvent::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK16QQuickCloseEvent10metaObjectEv(
    const QQuickCloseEvent *self) {
  return self->metaObject();
}

//  void *QQuickCloseEvent::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN16QQuickCloseEvent11qt_metacastEPKc(
    QQuickCloseEvent *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickCloseEvent::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN16QQuickCloseEvent11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickCloseEvent *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickCloseEvent::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16QQuickCloseEvent2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickCloseEvent::tr(s, c, n));
}

//  void QQuickCloseEvent::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickCloseEvent24qt_qmlMarker_uncreatableEv(
    QQuickCloseEvent *self) {
  self->qt_qmlMarker_uncreatable();
}

//  QQuickCloseEvent::QQuickCloseEvent()
extern "C" Q_DECL_EXPORT
QQuickCloseEvent *ritual_ZN16QQuickCloseEventC1Ev() {
  return new QQuickCloseEvent();
}

//  bool QQuickCloseEvent::isAccepted()
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QQuickCloseEvent10isAcceptedEv(QQuickCloseEvent *self) {
  return self->isAccepted();
}

//  void QQuickCloseEvent::setAccepted(bool accepted)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickCloseEvent11setAcceptedEb(
    QQuickCloseEvent *self,
    bool accepted) {
  self->setAccepted(accepted);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member bool QQuickCloseEvent::_accepted
extern "C" Q_DECL_EXPORT
bool ritual_get_16QQuickCloseEvent9_accepted(QQuickCloseEvent *self) {
  return self->_accepted;
}

//  writes the data member bool QQuickCloseEvent::_accepted
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickCloseEvent9_accepted(
    QQuickCloseEvent *self,
    bool value) {
  self->_accepted = value;
}
