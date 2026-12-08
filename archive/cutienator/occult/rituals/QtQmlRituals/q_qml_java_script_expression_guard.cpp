//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlengine_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlengine_p.h>
#include <QtQml/private/qqmljavascriptexpression_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlJavaScriptExpressionGuard::QQmlJavaScriptExpressionGuard(QQmlJavaScri
//      ptExpression *a0)
extern "C" Q_DECL_EXPORT
QQmlJavaScriptExpressionGuard *ritual_ZN29QQmlJavaScriptExpressionGuardC1EP24QQmlJavaScriptExpression(
    QQmlJavaScriptExpression *a0) {
  return new QQmlJavaScriptExpressionGuard(a0);
}

//  QQmlJavaScriptExpressionGuard
//      *QQmlJavaScriptExpressionGuard::New(QQmlJavaScriptExpression *e,
//      QQmlEngine *engine)
extern "C" Q_DECL_EXPORT
QQmlJavaScriptExpressionGuard *ritual_ZN29QQmlJavaScriptExpressionGuard3NewEP24QQmlJavaScriptExpressionP10QQmlEngine(
    QQmlJavaScriptExpression *e,
    QQmlEngine *engine) {
  return QQmlJavaScriptExpressionGuard::New(e, engine);
}

//  void QQmlJavaScriptExpressionGuard::Delete()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QQmlJavaScriptExpressionGuard6DeleteEv(
    QQmlJavaScriptExpressionGuard *self) {
  self->Delete();
}

//  QQmlJavaScriptExpressionGuard::~QQmlJavaScriptExpressionGuard()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QQmlJavaScriptExpressionGuardD1Ev(
    QQmlJavaScriptExpressionGuard *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlJavaScriptExpressionGuard::QQmlJavaScriptExpressionGuard(const
//      QQmlJavaScriptExpressionGuard &other)
extern "C" Q_DECL_EXPORT
QQmlJavaScriptExpressionGuard *ritual_ZN29QQmlJavaScriptExpressionGuardC1ERKS_(
    const QQmlJavaScriptExpressionGuard *other) {
  return new QQmlJavaScriptExpressionGuard(*other);
}

//  reads the data member QQmlJavaScriptExpression *
//      QQmlJavaScriptExpressionGuard::expression
extern "C" Q_DECL_EXPORT
QQmlJavaScriptExpression *ritual_get_29QQmlJavaScriptExpressionGuard10expression(
    QQmlJavaScriptExpressionGuard *self) {
  return self->expression;
}

//  writes the data member QQmlJavaScriptExpression *
//      QQmlJavaScriptExpressionGuard::expression
extern "C" Q_DECL_EXPORT
void ritual_set_29QQmlJavaScriptExpressionGuard10expression(
    QQmlJavaScriptExpressionGuard *self,
    QQmlJavaScriptExpression *value) {
  self->expression = value;
}

//  reads the data member QQmlJavaScriptExpressionGuard *
//      QQmlJavaScriptExpressionGuard::next
extern "C" Q_DECL_EXPORT
QQmlJavaScriptExpressionGuard *ritual_get_29QQmlJavaScriptExpressionGuard4next(
    QQmlJavaScriptExpressionGuard *self) {
  return self->next;
}

//  writes the data member QQmlJavaScriptExpressionGuard *
//      QQmlJavaScriptExpressionGuard::next
extern "C" Q_DECL_EXPORT
void ritual_set_29QQmlJavaScriptExpressionGuard4next(
    QQmlJavaScriptExpressionGuard *self,
    QQmlJavaScriptExpressionGuard *value) {
  self->next = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJavaScriptExpressionGuard, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJavaScriptExpressionGuard() {
  return new QMetaType(QMetaType::fromType<QQmlJavaScriptExpressionGuard>());
}
