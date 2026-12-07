//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlboundsignal_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlboundsignal_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlBoundSignal::QQmlBoundSignal(QObject *target, int signal, QObject
//      *owner, QQmlEngine *engine)
extern "C" Q_DECL_EXPORT
QQmlBoundSignal *ritual_ZN15QQmlBoundSignalC1EP7QObjectiS1_P10QQmlEngine(
    QObject *target,
    int signal,
    QObject *owner,
    QQmlEngine *engine) {
  return new QQmlBoundSignal(target, signal, owner, engine);
}

//  QQmlBoundSignal::~QQmlBoundSignal()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlBoundSignalD1Ev(QQmlBoundSignal *self) {
  delete self;
}

//  void QQmlBoundSignal::removeFromObject()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlBoundSignal16removeFromObjectEv(QQmlBoundSignal *self) {
  self->removeFromObject();
}

//  QQmlBoundSignalExpression *QQmlBoundSignal::expression() const
extern "C" Q_DECL_EXPORT
QQmlBoundSignalExpression *ritual_ZNK15QQmlBoundSignal10expressionEv(
    const QQmlBoundSignal *self) {
  return self->expression();
}

//  void QQmlBoundSignal::takeExpression(QQmlBoundSignalExpression *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlBoundSignal14takeExpressionEP25QQmlBoundSignalExpression(
    QQmlBoundSignal *self,
    QQmlBoundSignalExpression *a0) {
  self->takeExpression(a0);
}

//  void QQmlBoundSignal::setEnabled(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlBoundSignal10setEnabledEb(
    QQmlBoundSignal *self,
    bool enabled) {
  self->setEnabled(enabled);
}

//  void QQmlBoundSignal::addToObject(QObject *owner)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlBoundSignal11addToObjectEP7QObject(
    QQmlBoundSignal *self,
    QObject *owner) {
  self->addToObject(owner);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlBoundSignal::QQmlBoundSignal(const QQmlBoundSignal &other)
extern "C" Q_DECL_EXPORT
QQmlBoundSignal *ritual_ZN15QQmlBoundSignalC1ERKS_(
    const QQmlBoundSignal *other) {
  return new QQmlBoundSignal(*other);
}

//  reads the data member QQmlBoundSignal ** QQmlBoundSignal::m_prevSignal
extern "C" Q_DECL_EXPORT
QQmlBoundSignal **ritual_get_15QQmlBoundSignal12m_prevSignal(
    QQmlBoundSignal *self) {
  return self->m_prevSignal;
}

//  writes the data member QQmlBoundSignal ** QQmlBoundSignal::m_prevSignal
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlBoundSignal12m_prevSignal(
    QQmlBoundSignal *self,
    QQmlBoundSignal **value) {
  self->m_prevSignal = value;
}

//  reads the data member QQmlBoundSignal * QQmlBoundSignal::m_nextSignal
extern "C" Q_DECL_EXPORT
QQmlBoundSignal *ritual_get_15QQmlBoundSignal12m_nextSignal(
    QQmlBoundSignal *self) {
  return self->m_nextSignal;
}

//  writes the data member QQmlBoundSignal * QQmlBoundSignal::m_nextSignal
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlBoundSignal12m_nextSignal(
    QQmlBoundSignal *self,
    QQmlBoundSignal *value) {
  self->m_nextSignal = value;
}

//  reads the data member bool QQmlBoundSignal::m_enabled
extern "C" Q_DECL_EXPORT
bool ritual_get_15QQmlBoundSignal9m_enabled(QQmlBoundSignal *self) {
  return self->m_enabled;
}

//  writes the data member bool QQmlBoundSignal::m_enabled
extern "C" Q_DECL_EXPORT
void ritual_set_15QQmlBoundSignal9m_enabled(
    QQmlBoundSignal *self,
    bool value) {
  self->m_enabled = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlBoundSignal, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlBoundSignal() {
  return new QMetaType(QMetaType::fromType<QQmlBoundSignal>());
}
