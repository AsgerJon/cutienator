//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlboundsignal_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlboundsignal_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QQmlBoundSignalExpression::QQmlBoundSignalExpression(const QObject
//      *target, int index, const QQmlRefPointer<QQmlContextData> &ctxt,
//      QObject *scope, const QString &expression, const QString &fileName,
//      quint16 line, quint16 column, const QString &handlerName, const
//      QString &parameterString)
extern "C" Q_DECL_EXPORT
QQmlBoundSignalExpression *ritual_ZN25QQmlBoundSignalExpressionC1EPK7QObjectiRK14QQmlRefPointerI15QQmlContextDataEPS0_RK7QStringSB_ttSB_SB_(
    const QObject *target,
    int index,
    const QQmlRefPointer<QQmlContextData> *ctxt,
    QObject *scope,
    const QString *expression,
    const QString *fileName,
    quint16 line,
    quint16 column,
    const QString *handlerName,
    const QString *parameterString) {
  return new QQmlBoundSignalExpression(
      target,
      index,
      *ctxt,
      scope,
      *expression,
      *fileName,
      line,
      column,
      *handlerName,
      *parameterString);
}

//  QQmlBoundSignalExpression::QQmlBoundSignalExpression(const QObject
//      *target, int index, const QQmlRefPointer<QQmlContextData> &ctxt,
//      QObject *scopeObject, QV4::Function *function, QV4::ExecutionContext
//      *scope)
extern "C" Q_DECL_EXPORT
QQmlBoundSignalExpression *ritual_ZN25QQmlBoundSignalExpressionC1EPK7QObjectiRK14QQmlRefPointerI15QQmlContextDataEPS0_PN3QV48FunctionEPNS9_16ExecutionContextE(
    const QObject *target,
    int index,
    const QQmlRefPointer<QQmlContextData> *ctxt,
    QObject *scopeObject,
    QV4::Function *function,
    QV4::ExecutionContext *scope) {
  return new QQmlBoundSignalExpression(
      target,
      index,
      *ctxt,
      scopeObject,
      function,
      scope);
}

//  QString QQmlBoundSignalExpression::expressionIdentifier() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK25QQmlBoundSignalExpression20expressionIdentifierEv(
    const QQmlBoundSignalExpression *self) {
  return new QString(self->expressionIdentifier());
}

//  void QQmlBoundSignalExpression::expressionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQmlBoundSignalExpression17expressionChangedEv(
    QQmlBoundSignalExpression *self) {
  self->expressionChanged();
}

//  void QQmlBoundSignalExpression::evaluate(void **a)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQmlBoundSignalExpression8evaluateEPPv(
    QQmlBoundSignalExpression *self,
    void **a) {
  self->evaluate(a);
}

//  bool QQmlBoundSignalExpression::mustCaptureBindableProperty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QQmlBoundSignalExpression27mustCaptureBindablePropertyEv(
    const QQmlBoundSignalExpression *self) {
  return self->mustCaptureBindableProperty();
}

//  QString QQmlBoundSignalExpression::expression() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK25QQmlBoundSignalExpression10expressionEv(
    const QQmlBoundSignalExpression *self) {
  return new QString(self->expression());
}

//  const QObject *QQmlBoundSignalExpression::target() const
extern "C" Q_DECL_EXPORT
const QObject *ritual_ZNK25QQmlBoundSignalExpression6targetEv(
    const QQmlBoundSignalExpression *self) {
  return self->target();
}

//  QQmlBoundSignalExpression::~QQmlBoundSignalExpression()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQmlBoundSignalExpressionD1Ev(
    QQmlBoundSignalExpression *self) {
  delete self;
}

//  void QQmlBoundSignalExpression::init(const
//      QQmlRefPointer<QQmlContextData> &ctxt, QObject *scope)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQmlBoundSignalExpression4initERK14QQmlRefPointerI15QQmlContextDataEP7QObject(
    QQmlBoundSignalExpression *self,
    const QQmlRefPointer<QQmlContextData> *ctxt,
    QObject *scope) {
  self->init(*ctxt, scope);
}

//  bool QQmlBoundSignalExpression::expressionFunctionValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QQmlBoundSignalExpression23expressionFunctionValidEv(
    const QQmlBoundSignalExpression *self) {
  return self->expressionFunctionValid();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member int QQmlBoundSignalExpression::m_index
extern "C" Q_DECL_EXPORT
int ritual_get_25QQmlBoundSignalExpression7m_index(
    QQmlBoundSignalExpression *self) {
  return self->m_index;
}

//  writes the data member int QQmlBoundSignalExpression::m_index
extern "C" Q_DECL_EXPORT
void ritual_set_25QQmlBoundSignalExpression7m_index(
    QQmlBoundSignalExpression *self,
    int value) {
  self->m_index = value;
}

//  reads the data member const QObject * QQmlBoundSignalExpression::m_target
extern "C" Q_DECL_EXPORT
const QObject *ritual_get_25QQmlBoundSignalExpression8m_target(
    QQmlBoundSignalExpression *self) {
  return self->m_target;
}

//  writes the data member const QObject *
//      QQmlBoundSignalExpression::m_target
extern "C" Q_DECL_EXPORT
void ritual_set_25QQmlBoundSignalExpression8m_target(
    QQmlBoundSignalExpression *self,
    const QObject *value) {
  self->m_target = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlBoundSignalExpression, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlBoundSignalExpression() {
  return new QMetaType(QMetaType::fromType<QQmlBoundSignalExpression>());
}
