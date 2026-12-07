//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmljsast_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstringview.h>
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmljssourcelocation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlJS::AST::UiPublicMember::UiPublicMember(UiQualifiedId *memberType,
//      QStringView name)
extern "C" Q_DECL_EXPORT
QQmlJS::AST::UiPublicMember *ritual_ZN6QQmlJS3AST14UiPublicMemberC1EPNS0_13UiQualifiedIdE11QStringView(
    QQmlJS::MemoryPool *pool,
    QQmlJS::AST::UiQualifiedId *memberType,
    const QString *name) {
  return new (pool) QQmlJS::AST::UiPublicMember(
      memberType,
      QStringView(*name));
}

//  QQmlJS::AST::UiPublicMember::UiPublicMember(UiQualifiedId *memberType,
//      QStringView name, Statement *statement)
extern "C" Q_DECL_EXPORT
QQmlJS::AST::UiPublicMember *ritual_ZN6QQmlJS3AST14UiPublicMemberC1EPNS0_13UiQualifiedIdE11QStringViewPNS0_9StatementE(
    QQmlJS::MemoryPool *pool,
    QQmlJS::AST::UiQualifiedId *memberType,
    const QString *name,
    QQmlJS::AST::Statement *statement) {
  return new (pool) QQmlJS::AST::UiPublicMember(
      memberType,
      QStringView(*name),
      statement);
}

//  void QQmlJS::AST::UiPublicMember::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS3AST14UiPublicMember7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::UiPublicMember *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->accept0(visitor);
}

//  SourceLocation QQmlJS::AST::UiPublicMember::firstSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST14UiPublicMember19firstSourceLocationEv(
    const QQmlJS::AST::UiPublicMember *self) {
  return new QQmlJS::SourceLocation(self->firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::UiPublicMember::lastSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST14UiPublicMember18lastSourceLocationEv(
    const QQmlJS::AST::UiPublicMember *self) {
  return new QQmlJS::SourceLocation(self->lastSourceLocation());
}

//  SourceLocation QQmlJS::AST::UiPublicMember::defaultToken() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST14UiPublicMember12defaultTokenEv(
    const QQmlJS::AST::UiPublicMember *self) {
  return new QQmlJS::SourceLocation(self->defaultToken());
}

//  bool QQmlJS::AST::UiPublicMember::isDefaultMember() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QQmlJS3AST14UiPublicMember15isDefaultMemberEv(
    const QQmlJS::AST::UiPublicMember *self) {
  return self->isDefaultMember();
}

//  SourceLocation QQmlJS::AST::UiPublicMember::requiredToken() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST14UiPublicMember13requiredTokenEv(
    const QQmlJS::AST::UiPublicMember *self) {
  return new QQmlJS::SourceLocation(self->requiredToken());
}

//  bool QQmlJS::AST::UiPublicMember::isRequired() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QQmlJS3AST14UiPublicMember10isRequiredEv(
    const QQmlJS::AST::UiPublicMember *self) {
  return self->isRequired();
}

//  SourceLocation QQmlJS::AST::UiPublicMember::readonlyToken() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST14UiPublicMember13readonlyTokenEv(
    const QQmlJS::AST::UiPublicMember *self) {
  return new QQmlJS::SourceLocation(self->readonlyToken());
}

//  bool QQmlJS::AST::UiPublicMember::isReadonly() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QQmlJS3AST14UiPublicMember10isReadonlyEv(
    const QQmlJS::AST::UiPublicMember *self) {
  return self->isReadonly();
}

//  SourceLocation QQmlJS::AST::UiPublicMember::finalToken() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST14UiPublicMember10finalTokenEv(
    const QQmlJS::AST::UiPublicMember *self) {
  return new QQmlJS::SourceLocation(self->finalToken());
}

//  bool QQmlJS::AST::UiPublicMember::isFinal() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QQmlJS3AST14UiPublicMember7isFinalEv(
    const QQmlJS::AST::UiPublicMember *self) {
  return self->isFinal();
}

//  SourceLocation QQmlJS::AST::UiPublicMember::overrideToken() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST14UiPublicMember13overrideTokenEv(
    const QQmlJS::AST::UiPublicMember *self) {
  return new QQmlJS::SourceLocation(self->overrideToken());
}

//  bool QQmlJS::AST::UiPublicMember::isOverride() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QQmlJS3AST14UiPublicMember10isOverrideEv(
    const QQmlJS::AST::UiPublicMember *self) {
  return self->isOverride();
}

//  SourceLocation QQmlJS::AST::UiPublicMember::virtualToken() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST14UiPublicMember12virtualTokenEv(
    const QQmlJS::AST::UiPublicMember *self) {
  return new QQmlJS::SourceLocation(self->virtualToken());
}

//  bool QQmlJS::AST::UiPublicMember::isVirtual() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QQmlJS3AST14UiPublicMember9isVirtualEv(
    const QQmlJS::AST::UiPublicMember *self) {
  return self->isVirtual();
}

//  void QQmlJS::AST::UiPublicMember::setAttributes(UiPropertyAttributes
//      *attributes)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS3AST14UiPublicMember13setAttributesEPNS0_20UiPropertyAttributesE(
    QQmlJS::AST::UiPublicMember *self,
    QQmlJS::AST::UiPropertyAttributes *attributes) {
  self->setAttributes(attributes);
}

//  SourceLocation QQmlJS::AST::UiPublicMember::propertyToken() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS3AST14UiPublicMember13propertyTokenEv(
    const QQmlJS::AST::UiPublicMember *self) {
  return new QQmlJS::SourceLocation(self->propertyToken());
}

//  void QQmlJS::AST::UiPublicMember::setPropertyToken(SourceLocation token)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS3AST14UiPublicMember16setPropertyTokenENS_14SourceLocationE(
    QQmlJS::AST::UiPublicMember *self,
    const QQmlJS::SourceLocation *token) {
  self->setPropertyToken(*token);
}

//  void QQmlJS::AST::UiPublicMember::accept0(BaseVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN6QQmlJS3AST14UiPublicMember7accept0EPNS0_11BaseVisitorE(
    QQmlJS::AST::UiPublicMember *self,
    QQmlJS::AST::BaseVisitor *visitor) {
  self->QQmlJS::AST::UiPublicMember::accept0(visitor);
}

//  SourceLocation QQmlJS::AST::UiPublicMember::firstSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST14UiPublicMember19firstSourceLocationEv(
    const QQmlJS::AST::UiPublicMember *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::UiPublicMember::firstSourceLocation());
}

//  SourceLocation QQmlJS::AST::UiPublicMember::lastSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_own_ZNK6QQmlJS3AST14UiPublicMember18lastSourceLocationEv(
    const QQmlJS::AST::UiPublicMember *self) {
  return new QQmlJS::SourceLocation(
      self->QQmlJS::AST::UiPublicMember::lastSourceLocation());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member bool QQmlJS::AST::UiPublicMember::hasAttributes
extern "C" Q_DECL_EXPORT
bool ritual_get_6QQmlJS3AST14UiPublicMember13hasAttributes(
    QQmlJS::AST::UiPublicMember *self) {
  return self->hasAttributes;
}

//  writes the data member bool QQmlJS::AST::UiPublicMember::hasAttributes
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST14UiPublicMember13hasAttributes(
    QQmlJS::AST::UiPublicMember *self,
    bool value) {
  self->hasAttributes = value;
}

//  reads the data member QStringView
//      QQmlJS::AST::UiPublicMember::typeModifier
extern "C" Q_DECL_EXPORT
QString *ritual_get_6QQmlJS3AST14UiPublicMember12typeModifier(
    QQmlJS::AST::UiPublicMember *self) {
  return new QString(self->typeModifier.toString());
}

//  writes the data member QStringView
//      QQmlJS::AST::UiPublicMember::typeModifier
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST14UiPublicMember12typeModifier(
    QQmlJS::AST::UiPublicMember *self,
    const QString *value) {
  self->typeModifier = QStringView(*value);
}

//  reads the data member UiQualifiedId *
//      QQmlJS::AST::UiPublicMember::memberType
extern "C" Q_DECL_EXPORT
QQmlJS::AST::UiQualifiedId *ritual_get_6QQmlJS3AST14UiPublicMember10memberType(
    QQmlJS::AST::UiPublicMember *self) {
  return self->memberType;
}

//  writes the data member UiQualifiedId *
//      QQmlJS::AST::UiPublicMember::memberType
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST14UiPublicMember10memberType(
    QQmlJS::AST::UiPublicMember *self,
    QQmlJS::AST::UiQualifiedId *value) {
  self->memberType = value;
}

//  reads the data member QStringView QQmlJS::AST::UiPublicMember::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_6QQmlJS3AST14UiPublicMember4name(
    QQmlJS::AST::UiPublicMember *self) {
  return new QString(self->name.toString());
}

//  writes the data member QStringView QQmlJS::AST::UiPublicMember::name
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST14UiPublicMember4name(
    QQmlJS::AST::UiPublicMember *self,
    const QString *value) {
  self->name = QStringView(*value);
}

//  reads the data member Statement * QQmlJS::AST::UiPublicMember::statement
extern "C" Q_DECL_EXPORT
QQmlJS::AST::Statement *ritual_get_6QQmlJS3AST14UiPublicMember9statement(
    QQmlJS::AST::UiPublicMember *self) {
  return self->statement;
}

//  writes the data member Statement * QQmlJS::AST::UiPublicMember::statement
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST14UiPublicMember9statement(
    QQmlJS::AST::UiPublicMember *self,
    QQmlJS::AST::Statement *value) {
  self->statement = value;
}

//  reads the data member UiObjectMember *
//      QQmlJS::AST::UiPublicMember::binding
extern "C" Q_DECL_EXPORT
QQmlJS::AST::UiObjectMember *ritual_get_6QQmlJS3AST14UiPublicMember7binding(
    QQmlJS::AST::UiPublicMember *self) {
  return self->binding;
}

//  writes the data member UiObjectMember *
//      QQmlJS::AST::UiPublicMember::binding
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST14UiPublicMember7binding(
    QQmlJS::AST::UiPublicMember *self,
    QQmlJS::AST::UiObjectMember *value) {
  self->binding = value;
}

//  reads the data member UiParameterList *
//      QQmlJS::AST::UiPublicMember::parameters
extern "C" Q_DECL_EXPORT
QQmlJS::AST::UiParameterList *ritual_get_6QQmlJS3AST14UiPublicMember10parameters(
    QQmlJS::AST::UiPublicMember *self) {
  return self->parameters;
}

//  writes the data member UiParameterList *
//      QQmlJS::AST::UiPublicMember::parameters
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST14UiPublicMember10parameters(
    QQmlJS::AST::UiPublicMember *self,
    QQmlJS::AST::UiParameterList *value) {
  self->parameters = value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::UiPublicMember::typeModifierToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST14UiPublicMember17typeModifierToken(
    QQmlJS::AST::UiPublicMember *self) {
  return &self->typeModifierToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::UiPublicMember::typeModifierToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST14UiPublicMember17typeModifierToken(
    QQmlJS::AST::UiPublicMember *self,
    const QQmlJS::SourceLocation *value) {
  self->typeModifierToken = *value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::UiPublicMember::typeToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST14UiPublicMember9typeToken(
    QQmlJS::AST::UiPublicMember *self) {
  return &self->typeToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::UiPublicMember::typeToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST14UiPublicMember9typeToken(
    QQmlJS::AST::UiPublicMember *self,
    const QQmlJS::SourceLocation *value) {
  self->typeToken = *value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::UiPublicMember::identifierToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST14UiPublicMember15identifierToken(
    QQmlJS::AST::UiPublicMember *self) {
  return &self->identifierToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::UiPublicMember::identifierToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST14UiPublicMember15identifierToken(
    QQmlJS::AST::UiPublicMember *self,
    const QQmlJS::SourceLocation *value) {
  self->identifierToken = *value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::UiPublicMember::colonToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST14UiPublicMember10colonToken(
    QQmlJS::AST::UiPublicMember *self) {
  return &self->colonToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::UiPublicMember::colonToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST14UiPublicMember10colonToken(
    QQmlJS::AST::UiPublicMember *self,
    const QQmlJS::SourceLocation *value) {
  self->colonToken = *value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::UiPublicMember::semicolonToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST14UiPublicMember14semicolonToken(
    QQmlJS::AST::UiPublicMember *self) {
  return &self->semicolonToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::UiPublicMember::semicolonToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST14UiPublicMember14semicolonToken(
    QQmlJS::AST::UiPublicMember *self,
    const QQmlJS::SourceLocation *value) {
  self->semicolonToken = *value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::UiPublicMember::lparenToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST14UiPublicMember11lparenToken(
    QQmlJS::AST::UiPublicMember *self) {
  return &self->lparenToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::UiPublicMember::lparenToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST14UiPublicMember11lparenToken(
    QQmlJS::AST::UiPublicMember *self,
    const QQmlJS::SourceLocation *value) {
  self->lparenToken = *value;
}

//  reads the data member SourceLocation
//      QQmlJS::AST::UiPublicMember::rparenToken
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST14UiPublicMember11rparenToken(
    QQmlJS::AST::UiPublicMember *self) {
  return &self->rparenToken;
}

//  writes the data member SourceLocation
//      QQmlJS::AST::UiPublicMember::rparenToken
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST14UiPublicMember11rparenToken(
    QQmlJS::AST::UiPublicMember *self,
    const QQmlJS::SourceLocation *value) {
  self->rparenToken = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJS::AST::UiPublicMember, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJS_AST_UiPublicMember() {
  return new QMetaType(QMetaType::fromType<QQmlJS::AST::UiPublicMember>());
}
