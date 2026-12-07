//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4compileddata_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4compileddata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  void QV4::CompiledData::Binding::clearFlags()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV412CompiledData7Binding10clearFlagsEv(
    QV4::CompiledData::Binding *self) {
  self->clearFlags();
}

//  void QV4::CompiledData::Binding::setFlag(Flag flag)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV412CompiledData7Binding7setFlagENS1_4FlagE(
    QV4::CompiledData::Binding *self,
    QV4::CompiledData::Binding::Flag flag) {
  self->setFlag(flag);
}

//  bool QV4::CompiledData::Binding::hasFlag(Flag flag) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV412CompiledData7Binding7hasFlagENS1_4FlagE(
    const QV4::CompiledData::Binding *self,
    QV4::CompiledData::Binding::Flag flag) {
  return self->hasFlag(flag);
}

//  Flags QV4::CompiledData::Binding::flags() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK3QV412CompiledData7Binding5flagsEv(
    const QV4::CompiledData::Binding *self) {
  return static_cast<int>(self->flags().toInt());
}

//  void QV4::CompiledData::Binding::setType(Type type)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV412CompiledData7Binding7setTypeENS1_4TypeE(
    QV4::CompiledData::Binding *self,
    QV4::CompiledData::Binding::Type type) {
  self->setType(type);
}

//  Type QV4::CompiledData::Binding::type() const
extern "C" Q_DECL_EXPORT
QV4::CompiledData::Binding::Type ritual_ZNK3QV412CompiledData7Binding4typeEv(
    const QV4::CompiledData::Binding *self) {
  return self->type();
}

//  bool QV4::CompiledData::Binding::hasSignalHandlerBindingFlag() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV412CompiledData7Binding27hasSignalHandlerBindingFlagEv(
    const QV4::CompiledData::Binding *self) {
  return self->hasSignalHandlerBindingFlag();
}

//  bool QV4::CompiledData::Binding::isValueBinding() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV412CompiledData7Binding14isValueBindingEv(
    const QV4::CompiledData::Binding *self) {
  return self->isValueBinding();
}

//  bool QV4::CompiledData::Binding::isValueBindingNoAlias() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV412CompiledData7Binding21isValueBindingNoAliasEv(
    const QV4::CompiledData::Binding *self) {
  return self->isValueBindingNoAlias();
}

//  bool QV4::CompiledData::Binding::isValueBindingToAlias() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV412CompiledData7Binding21isValueBindingToAliasEv(
    const QV4::CompiledData::Binding *self) {
  return self->isValueBindingToAlias();
}

//  bool QV4::CompiledData::Binding::isSignalHandler() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV412CompiledData7Binding15isSignalHandlerEv(
    const QV4::CompiledData::Binding *self) {
  return self->isSignalHandler();
}

//  bool QV4::CompiledData::Binding::isAttachedProperty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV412CompiledData7Binding18isAttachedPropertyEv(
    const QV4::CompiledData::Binding *self) {
  return self->isAttachedProperty();
}

//  bool QV4::CompiledData::Binding::isGroupProperty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV412CompiledData7Binding15isGroupPropertyEv(
    const QV4::CompiledData::Binding *self) {
  return self->isGroupProperty();
}

//  bool QV4::CompiledData::Binding::isFunctionExpression() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV412CompiledData7Binding20isFunctionExpressionEv(
    const QV4::CompiledData::Binding *self) {
  return self->isFunctionExpression();
}

//  QString QV4::CompiledData::Binding::escapedString(const QString &string)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN3QV412CompiledData7Binding13escapedStringERK7QString(
    const QString *string) {
  return new QString(QV4::CompiledData::Binding::escapedString(*string));
}

//  bool QV4::CompiledData::Binding::isTranslationBinding() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV412CompiledData7Binding20isTranslationBindingEv(
    const QV4::CompiledData::Binding *self) {
  return self->isTranslationBinding();
}

//  bool QV4::CompiledData::Binding::evaluatesToString() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV412CompiledData7Binding17evaluatesToStringEv(
    const QV4::CompiledData::Binding *self) {
  return self->evaluatesToString();
}

//  bool QV4::CompiledData::Binding::isNumberBinding() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV412CompiledData7Binding15isNumberBindingEv(
    const QV4::CompiledData::Binding *self) {
  return self->isNumberBinding();
}

//  bool QV4::CompiledData::Binding::valueAsBoolean() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV412CompiledData7Binding14valueAsBooleanEv(
    const QV4::CompiledData::Binding *self) {
  return self->valueAsBoolean();
}

//  QV4::CompiledData::Binding::~Binding()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV412CompiledData7BindingD1Ev(
    QV4::CompiledData::Binding *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::CompiledData::Binding::Binding()
extern "C" Q_DECL_EXPORT
QV4::CompiledData::Binding *ritual_ZN3QV412CompiledData7BindingC1Ev() {
  return new QV4::CompiledData::Binding();
}

//  QV4::CompiledData::Binding::Binding(const QV4::CompiledData::Binding
//      &other)
extern "C" Q_DECL_EXPORT
QV4::CompiledData::Binding *ritual_ZN3QV412CompiledData7BindingC1ERKS1_(
    const QV4::CompiledData::Binding *other) {
  return new QV4::CompiledData::Binding(*other);
}

//  reads the data member Location QV4::CompiledData::Binding::location
extern "C" Q_DECL_EXPORT
QV4::CompiledData::Location *ritual_get_3QV412CompiledData7Binding8location(
    QV4::CompiledData::Binding *self) {
  return &self->location;
}

//  writes the data member Location QV4::CompiledData::Binding::location
extern "C" Q_DECL_EXPORT
void ritual_set_3QV412CompiledData7Binding8location(
    QV4::CompiledData::Binding *self,
    const QV4::CompiledData::Location *value) {
  self->location = *value;
}

//  reads the data member Location QV4::CompiledData::Binding::valueLocation
extern "C" Q_DECL_EXPORT
QV4::CompiledData::Location *ritual_get_3QV412CompiledData7Binding13valueLocation(
    QV4::CompiledData::Binding *self) {
  return &self->valueLocation;
}

//  writes the data member Location QV4::CompiledData::Binding::valueLocation
extern "C" Q_DECL_EXPORT
void ritual_set_3QV412CompiledData7Binding13valueLocation(
    QV4::CompiledData::Binding *self,
    const QV4::CompiledData::Location *value) {
  self->valueLocation = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::CompiledData::Binding, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_CompiledData_Binding() {
  return new QMetaType(QMetaType::fromType<QV4::CompiledData::Binding>());
}
