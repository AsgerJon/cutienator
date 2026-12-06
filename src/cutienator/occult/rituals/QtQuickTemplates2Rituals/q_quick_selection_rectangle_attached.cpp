//  Written by dev_tooling.RitualGenerator from the records of QtQuickTemplat
//  es2/6.12.0/QtQuickTemplates2/private/qquickselectionrectangle_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuickTemplates2/qtquicktemplates2exports.h>
#include <QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qtquicktemplates2global_p.h>
#if QT_CONFIG(quick_tableview)
#include <QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qtquicktemplates2global_p.h>
#include <QtQuickTemplates2/QtQuickTemplates2>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickselectionrectangle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  const QMetaObject *QQuickSelectionRectangleAttached::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK32QQuickSelectionRectangleAttached10metaObjectEv(
    const QQuickSelectionRectangleAttached *self) {
  return self->metaObject();
}

//  void *QQuickSelectionRectangleAttached::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN32QQuickSelectionRectangleAttached11qt_metacastEPKc(
    QQuickSelectionRectangleAttached *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickSelectionRectangleAttached::qt_metacall(QMetaObject::Call a0,
//      int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN32QQuickSelectionRectangleAttached11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickSelectionRectangleAttached *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickSelectionRectangleAttached::tr(const char *s, const char
//      *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN32QQuickSelectionRectangleAttached2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickSelectionRectangleAttached::tr(s, c, n));
}

//  QQuickSelectionRectangleAttached::QQuickSelectionRectangleAttached(QObjec
//      t *parent)
extern "C" Q_DECL_EXPORT
QQuickSelectionRectangleAttached *ritual_ZN32QQuickSelectionRectangleAttachedC1EP7QObject(
    QObject *parent) {
  return new QQuickSelectionRectangleAttached(parent);
}

//  QQuickSelectionRectangle *QQuickSelectionRectangleAttached::control()
//      const
extern "C" Q_DECL_EXPORT
QQuickSelectionRectangle *ritual_ZNK32QQuickSelectionRectangleAttached7controlEv(
    const QQuickSelectionRectangleAttached *self) {
  return self->control();
}

//  void
//      QQuickSelectionRectangleAttached::setControl(QQuickSelectionRectangle
//      *control)
extern "C" Q_DECL_EXPORT
void ritual_ZN32QQuickSelectionRectangleAttached10setControlEP24QQuickSelectionRectangle(
    QQuickSelectionRectangleAttached *self,
    QQuickSelectionRectangle *control) {
  self->setControl(control);
}

//  bool QQuickSelectionRectangleAttached::dragging() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK32QQuickSelectionRectangleAttached8draggingEv(
    const QQuickSelectionRectangleAttached *self) {
  return self->dragging();
}

//  void QQuickSelectionRectangleAttached::setDragging(bool dragging)
extern "C" Q_DECL_EXPORT
void ritual_ZN32QQuickSelectionRectangleAttached11setDraggingEb(
    QQuickSelectionRectangleAttached *self,
    bool dragging) {
  self->setDragging(dragging);
}

//  void QQuickSelectionRectangleAttached::controlChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QQuickSelectionRectangleAttached14controlChangedEv(
    QQuickSelectionRectangleAttached *self) {
  self->controlChanged();
}

//  void QQuickSelectionRectangleAttached::draggingChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QQuickSelectionRectangleAttached15draggingChangedEv(
    QQuickSelectionRectangleAttached *self) {
  self->draggingChanged();
}

#endif  // QT_CONFIG(quick_tableview)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(quick_tableview)

//  reads the data member bool QQuickSelectionRectangleAttached::m_dragging
extern "C" Q_DECL_EXPORT
bool ritual_get_32QQuickSelectionRectangleAttached10m_dragging(
    QQuickSelectionRectangleAttached *self) {
  return self->m_dragging;
}

//  writes the data member bool QQuickSelectionRectangleAttached::m_dragging
extern "C" Q_DECL_EXPORT
void ritual_set_32QQuickSelectionRectangleAttached10m_dragging(
    QQuickSelectionRectangleAttached *self,
    bool value) {
  self->m_dragging = value;
}

#endif  // QT_CONFIG(quick_tableview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(quick_tableview)

//  reads the data member QPointer<QQuickSelectionRectangle>
//      QQuickSelectionRectangleAttached::m_control
extern "C" Q_DECL_EXPORT
QQuickSelectionRectangle *ritual_get_32QQuickSelectionRectangleAttached9m_control(
    QQuickSelectionRectangleAttached *self) {
  return (self->m_control).data();
}

//  writes the data member QPointer<QQuickSelectionRectangle>
//      QQuickSelectionRectangleAttached::m_control
extern "C" Q_DECL_EXPORT
void ritual_set_32QQuickSelectionRectangleAttached9m_control(
    QQuickSelectionRectangleAttached *self,
    QQuickSelectionRectangle *value) {
  self->m_control = QPointer<QQuickSelectionRectangle>(value);
}

#endif  // QT_CONFIG(quick_tableview)
