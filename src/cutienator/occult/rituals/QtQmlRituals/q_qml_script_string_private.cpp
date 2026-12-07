//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlscriptstring_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlscriptstring_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/qqmlscriptstring.h>
#include <QtCore/qstring.h>

//  QQmlScriptStringPrivate::QQmlScriptStringPrivate()
extern "C" Q_DECL_EXPORT
QQmlScriptStringPrivate *ritual_ZN23QQmlScriptStringPrivateC1Ev() {
  return new QQmlScriptStringPrivate();
}

//  const QQmlScriptStringPrivate *QQmlScriptStringPrivate::get(const
//      QQmlScriptString &script)
extern "C" Q_DECL_EXPORT
const QQmlScriptStringPrivate *ritual_ZN23QQmlScriptStringPrivate3getERK16QQmlScriptString(
    const QQmlScriptString *script) {
  return QQmlScriptStringPrivate::get(*script);
}

//  QQmlScriptString QQmlScriptStringPrivate::create(const QString &script,
//      QQmlContext *context, QObject *scope)
extern "C" Q_DECL_EXPORT
QQmlScriptString *ritual_ZN23QQmlScriptStringPrivate6createERK7QStringP11QQmlContextP7QObject(
    const QString *script,
    QQmlContext *context,
    QObject *scope) {
  return new QQmlScriptString(
      QQmlScriptStringPrivate::create(
          *script,
          context,
          scope));
}

//  QQmlScriptStringPrivate::~QQmlScriptStringPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlScriptStringPrivateD1Ev(QQmlScriptStringPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlScriptStringPrivate::QQmlScriptStringPrivate(const
//      QQmlScriptStringPrivate &other)
extern "C" Q_DECL_EXPORT
QQmlScriptStringPrivate *ritual_ZN23QQmlScriptStringPrivateC1ERKS_(
    const QQmlScriptStringPrivate *other) {
  return new QQmlScriptStringPrivate(*other);
}

//  reads the data member QQmlContext * QQmlScriptStringPrivate::context
extern "C" Q_DECL_EXPORT
QQmlContext *ritual_get_23QQmlScriptStringPrivate7context(
    QQmlScriptStringPrivate *self) {
  return self->context;
}

//  writes the data member QQmlContext * QQmlScriptStringPrivate::context
extern "C" Q_DECL_EXPORT
void ritual_set_23QQmlScriptStringPrivate7context(
    QQmlScriptStringPrivate *self,
    QQmlContext *value) {
  self->context = value;
}

//  reads the data member QObject * QQmlScriptStringPrivate::scope
extern "C" Q_DECL_EXPORT
QObject *ritual_get_23QQmlScriptStringPrivate5scope(
    QQmlScriptStringPrivate *self) {
  return self->scope;
}

//  writes the data member QObject * QQmlScriptStringPrivate::scope
extern "C" Q_DECL_EXPORT
void ritual_set_23QQmlScriptStringPrivate5scope(
    QQmlScriptStringPrivate *self,
    QObject *value) {
  self->scope = value;
}

//  reads the data member QString QQmlScriptStringPrivate::script
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QQmlScriptStringPrivate6script(
    QQmlScriptStringPrivate *self) {
  return new QString(self->script);
}

//  writes the data member QString QQmlScriptStringPrivate::script
extern "C" Q_DECL_EXPORT
void ritual_set_23QQmlScriptStringPrivate6script(
    QQmlScriptStringPrivate *self,
    const QString *value) {
  self->script = *value;
}

//  reads the data member int QQmlScriptStringPrivate::bindingId
extern "C" Q_DECL_EXPORT
int ritual_get_23QQmlScriptStringPrivate9bindingId(
    QQmlScriptStringPrivate *self) {
  return self->bindingId;
}

//  writes the data member int QQmlScriptStringPrivate::bindingId
extern "C" Q_DECL_EXPORT
void ritual_set_23QQmlScriptStringPrivate9bindingId(
    QQmlScriptStringPrivate *self,
    int value) {
  self->bindingId = value;
}

//  reads the data member quint16 QQmlScriptStringPrivate::lineNumber
extern "C" Q_DECL_EXPORT
quint16 ritual_get_23QQmlScriptStringPrivate10lineNumber(
    QQmlScriptStringPrivate *self) {
  return self->lineNumber;
}

//  writes the data member quint16 QQmlScriptStringPrivate::lineNumber
extern "C" Q_DECL_EXPORT
void ritual_set_23QQmlScriptStringPrivate10lineNumber(
    QQmlScriptStringPrivate *self,
    quint16 value) {
  self->lineNumber = value;
}

//  reads the data member quint16 QQmlScriptStringPrivate::columnNumber
extern "C" Q_DECL_EXPORT
quint16 ritual_get_23QQmlScriptStringPrivate12columnNumber(
    QQmlScriptStringPrivate *self) {
  return self->columnNumber;
}

//  writes the data member quint16 QQmlScriptStringPrivate::columnNumber
extern "C" Q_DECL_EXPORT
void ritual_set_23QQmlScriptStringPrivate12columnNumber(
    QQmlScriptStringPrivate *self,
    quint16 value) {
  self->columnNumber = value;
}

//  reads the data member double QQmlScriptStringPrivate::numberValue
extern "C" Q_DECL_EXPORT
double ritual_get_23QQmlScriptStringPrivate11numberValue(
    QQmlScriptStringPrivate *self) {
  return self->numberValue;
}

//  writes the data member double QQmlScriptStringPrivate::numberValue
extern "C" Q_DECL_EXPORT
void ritual_set_23QQmlScriptStringPrivate11numberValue(
    QQmlScriptStringPrivate *self,
    double value) {
  self->numberValue = value;
}

//  reads the data member bool QQmlScriptStringPrivate::isStringLiteral
extern "C" Q_DECL_EXPORT
bool ritual_get_23QQmlScriptStringPrivate15isStringLiteral(
    QQmlScriptStringPrivate *self) {
  return self->isStringLiteral;
}

//  writes the data member bool QQmlScriptStringPrivate::isStringLiteral
extern "C" Q_DECL_EXPORT
void ritual_set_23QQmlScriptStringPrivate15isStringLiteral(
    QQmlScriptStringPrivate *self,
    bool value) {
  self->isStringLiteral = value;
}

//  reads the data member bool QQmlScriptStringPrivate::isNumberLiteral
extern "C" Q_DECL_EXPORT
bool ritual_get_23QQmlScriptStringPrivate15isNumberLiteral(
    QQmlScriptStringPrivate *self) {
  return self->isNumberLiteral;
}

//  writes the data member bool QQmlScriptStringPrivate::isNumberLiteral
extern "C" Q_DECL_EXPORT
void ritual_set_23QQmlScriptStringPrivate15isNumberLiteral(
    QQmlScriptStringPrivate *self,
    bool value) {
  self->isNumberLiteral = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlScriptStringPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlScriptStringPrivate() {
  return new QMetaType(QMetaType::fromType<QQmlScriptStringPrivate>());
}
