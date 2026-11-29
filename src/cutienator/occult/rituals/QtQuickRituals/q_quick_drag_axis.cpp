//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickdragaxis_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickdragaxis_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  const QMetaObject *QQuickDragAxis::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK14QQuickDragAxis10metaObjectEv(
    const QQuickDragAxis *self) {
  return self->metaObject();
}

//  void *QQuickDragAxis::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN14QQuickDragAxis11qt_metacastEPKc(
    QQuickDragAxis *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickDragAxis::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN14QQuickDragAxis11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickDragAxis *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickDragAxis::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN14QQuickDragAxis2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickDragAxis::tr(s, c, n));
}

//  void QQuickDragAxis::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickDragAxis24qt_qmlMarker_uncreatableEv(
    QQuickDragAxis *self) {
  self->qt_qmlMarker_uncreatable();
}

//  QQuickDragAxis::QQuickDragAxis(QQuickPointerHandler *handler, const
//      QString &propertyName, qreal initValue)
extern "C" Q_DECL_EXPORT
QQuickDragAxis *ritual_ZN14QQuickDragAxisC1EP20QQuickPointerHandlerRK7QStringd(
    QQuickPointerHandler *handler,
    const QString *propertyName,
    qreal initValue) {
  return new QQuickDragAxis(handler, *propertyName, initValue);
}

//  qreal QQuickDragAxis::minimum() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK14QQuickDragAxis7minimumEv(const QQuickDragAxis *self) {
  return self->minimum();
}

//  void QQuickDragAxis::setMinimum(qreal minimum)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickDragAxis10setMinimumEd(
    QQuickDragAxis *self,
    qreal minimum) {
  self->setMinimum(minimum);
}

//  qreal QQuickDragAxis::maximum() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK14QQuickDragAxis7maximumEv(const QQuickDragAxis *self) {
  return self->maximum();
}

//  void QQuickDragAxis::setMaximum(qreal maximum)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickDragAxis10setMaximumEd(
    QQuickDragAxis *self,
    qreal maximum) {
  self->setMaximum(maximum);
}

//  bool QQuickDragAxis::enabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QQuickDragAxis7enabledEv(const QQuickDragAxis *self) {
  return self->enabled();
}

//  void QQuickDragAxis::setEnabled(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickDragAxis10setEnabledEb(
    QQuickDragAxis *self,
    bool enabled) {
  self->setEnabled(enabled);
}

//  qreal QQuickDragAxis::activeValue() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK14QQuickDragAxis11activeValueEv(const QQuickDragAxis *self) {
  return self->activeValue();
}

//  qreal QQuickDragAxis::persistentValue() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK14QQuickDragAxis15persistentValueEv(
    const QQuickDragAxis *self) {
  return self->persistentValue();
}

//  void QQuickDragAxis::onActiveChanged(bool active, qreal initActiveValue)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickDragAxis15onActiveChangedEbd(
    QQuickDragAxis *self,
    bool active,
    qreal initActiveValue) {
  self->onActiveChanged(active, initActiveValue);
}

//  void QQuickDragAxis::updateValue(qreal activeValue, qreal
//      accumulatedValue, qreal delta)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickDragAxis11updateValueEddd(
    QQuickDragAxis *self,
    qreal activeValue,
    qreal accumulatedValue,
    qreal delta) {
  self->updateValue(activeValue, accumulatedValue, delta);
}

//  void QQuickDragAxis::minimumChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickDragAxis14minimumChangedEv(QQuickDragAxis *self) {
  self->minimumChanged();
}

//  void QQuickDragAxis::maximumChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickDragAxis14maximumChangedEv(QQuickDragAxis *self) {
  self->maximumChanged();
}

//  void QQuickDragAxis::enabledChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickDragAxis14enabledChangedEv(QQuickDragAxis *self) {
  self->enabledChanged();
}

//  void QQuickDragAxis::activeValueChanged(qreal delta)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickDragAxis18activeValueChangedEd(
    QQuickDragAxis *self,
    qreal delta) {
  self->activeValueChanged(delta);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member qreal QQuickDragAxis::m_minimum
extern "C" Q_DECL_EXPORT
qreal ritual_get_14QQuickDragAxis9m_minimum(QQuickDragAxis *self) {
  return self->m_minimum;
}

//  writes the data member qreal QQuickDragAxis::m_minimum
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuickDragAxis9m_minimum(
    QQuickDragAxis *self,
    qreal value) {
  self->m_minimum = value;
}

//  reads the data member qreal QQuickDragAxis::m_maximum
extern "C" Q_DECL_EXPORT
qreal ritual_get_14QQuickDragAxis9m_maximum(QQuickDragAxis *self) {
  return self->m_maximum;
}

//  writes the data member qreal QQuickDragAxis::m_maximum
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuickDragAxis9m_maximum(
    QQuickDragAxis *self,
    qreal value) {
  self->m_maximum = value;
}

//  reads the data member qreal QQuickDragAxis::m_startValue
extern "C" Q_DECL_EXPORT
qreal ritual_get_14QQuickDragAxis12m_startValue(QQuickDragAxis *self) {
  return self->m_startValue;
}

//  writes the data member qreal QQuickDragAxis::m_startValue
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuickDragAxis12m_startValue(
    QQuickDragAxis *self,
    qreal value) {
  self->m_startValue = value;
}

//  reads the data member qreal QQuickDragAxis::m_activeValue
extern "C" Q_DECL_EXPORT
qreal ritual_get_14QQuickDragAxis13m_activeValue(QQuickDragAxis *self) {
  return self->m_activeValue;
}

//  writes the data member qreal QQuickDragAxis::m_activeValue
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuickDragAxis13m_activeValue(
    QQuickDragAxis *self,
    qreal value) {
  self->m_activeValue = value;
}

//  reads the data member qreal QQuickDragAxis::m_accumulatedValue
extern "C" Q_DECL_EXPORT
qreal ritual_get_14QQuickDragAxis18m_accumulatedValue(QQuickDragAxis *self) {
  return self->m_accumulatedValue;
}

//  writes the data member qreal QQuickDragAxis::m_accumulatedValue
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuickDragAxis18m_accumulatedValue(
    QQuickDragAxis *self,
    qreal value) {
  self->m_accumulatedValue = value;
}

//  reads the data member QString QQuickDragAxis::m_propertyName
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QQuickDragAxis14m_propertyName(QQuickDragAxis *self) {
  return new QString(self->m_propertyName);
}

//  writes the data member QString QQuickDragAxis::m_propertyName
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuickDragAxis14m_propertyName(
    QQuickDragAxis *self,
    const QString *value) {
  self->m_propertyName = *value;
}

//  reads the data member bool QQuickDragAxis::m_enabled
extern "C" Q_DECL_EXPORT
bool ritual_get_14QQuickDragAxis9m_enabled(QQuickDragAxis *self) {
  return self->m_enabled;
}

//  writes the data member bool QQuickDragAxis::m_enabled
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuickDragAxis9m_enabled(
    QQuickDragAxis *self,
    bool value) {
  self->m_enabled = value;
}
